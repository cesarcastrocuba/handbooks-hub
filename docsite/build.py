"""The Handbook Hub site on the common template of the forge sites (``HUB-DEC-069``).

The pages come from four places:

* the catalog, ``catalog/catalog.json``: the home's shelves, the Library (one page per series, one
  per book, the worked cases) and the catalog fields, read from the schema of the pinned
  HandbookForge;
* the hub's own documents under ``docs/``, placed in the site's sections by :data:`MOVED`; the
  operations runbook is cut by its ``##`` headings into one guide per procedure;
* ``requirements.txt``, for the pinned toolkit;
* the repository's facts, for Project (``coreforge.projectsite``).

The short "moved to HandbookForge" notes under ``docs/`` and the internal planning documents stay
off the site (:data:`OFF_SITE`). ``python -m docsite fetch-project`` gathers the Project facts,
``build`` writes the Quarto project into ``_docsite``, ``check`` checks its links,
``quarto render _docsite`` renders it and the post-render step (``chrome.py``) adds the chrome.
"""

from __future__ import annotations

import json
import posixpath
import re
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from html import escape
from pathlib import Path
from typing import Any

from coreforge import projectsite as ps
from coreforge import quartosite as qs
from coreforge import sitebuild as sb
from coreforge.site import Link as LlmsLink
from coreforge.site import llms_txt, robots_txt
from coreforge.sitebuild import demote, header, page_description, slug

from docsite import explore

REPO = Path(__file__).resolve().parents[1]
DOCS = REPO / "docs"
OUT = REPO / "_docsite"
CATALOG = REPO / "catalog" / "catalog.json"
SITE_URL = "https://cesarcastrocuba.github.io/handbooks-hub/"
FORGE_URL = "https://cesarcastrocuba.github.io/handbookforge/"
DESIGNFORGE_LOOK = "https://cesarcastrocuba.github.io/designforge/look/index.html"
OWNER_REPO = "cesarcastrocuba/handbooks-hub"
REPOSITORY = f"https://github.com/{OWNER_REPO}"
RAW = f"https://raw.githubusercontent.com/{OWNER_REPO}/main/"
THEME = "_theme"
LAYER = "hub.css"
DESCRIPTION = (
    "The Handbook Hub: the library of open technical handbooks built with HandbookForge. Every "
    "listed release is verified, with its reading site and every edition."
)
RUNBOOK = "docs/operations-runbook.md"
OVERVIEW = "get-started/index.md"

PROJECT = ps.Project(
    repo="handbooks-hub",
    title="Handbook Hub",
    root=REPO,
    package="handbookforge",
    stack_page="../get-started/what-is-the-hub.md#how-it-fits",
)

ROOT_PAGES = {"README.md": OVERVIEW, "CONTRIBUTING.md": "contributing.md"}
GENERATED = {
    "docs/decisions.md": "project/decisions.qmd",
    "STATUS.md": "project/status.qmd",
    "CHANGELOG.md": "project/changelog.qmd",
    "SECURITY.md": "project/security.qmd",
    RUNBOOK: "guides/principles.qmd",
}
MOVED = {
    "catalog-automation.md": "guides/catalog-automation.md",
    "catalog-contract.md": "reference/catalog-contract.md",
    "portal.md": "reference/the-site.md",
}
INTERNAL = ("assumptions.md", "implementation-plan.md")
MOVED_NOTE = "moved to HandbookForge"


def _moved_note(path: Path) -> bool:
    """A short note that says the document moved to HandbookForge (``HUB-DEC-066``)."""
    text = path.read_text(encoding="utf-8")
    return MOVED_NOTE in text and len(text.splitlines()) < 15


OFF_SITE = tuple(
    sorted(
        {f"docs/{name}" for name in INTERNAL}
        | {f"docs/{p.name}" for p in DOCS.glob("*.md") if _moved_note(p)}
    )
)

Page = tuple[str, str, str]


# --------------------------------------------------------------------------- the catalog


def load_catalog(path: Path = CATALOG) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def books(catalog: dict[str, Any]) -> list[dict[str, Any]]:
    """The published books, by series and their place in it; books without a series last."""
    listed = [
        b
        for b in catalog.get("books", [])
        if b.get("status", "published") == "published"
    ]
    return sorted(
        listed,
        key=lambda b: (
            _series(b)[1] is None,
            _series(b)[1] or 0,
            _position(b),
            b["title"],
        ),
    )


def _series(book: dict[str, Any]) -> tuple[str, int | None]:
    info = book.get("series") or {}
    return str(info.get("id", "")), SERIES_ORDER.get(str(info.get("id", "")))


def _position(book: dict[str, Any]) -> int:
    return int((book.get("series") or {}).get("position", 99))


SERIES_ORDER = {"architecture": 1, "security": 2, "ai": 3, "data": 4, "cloud": 5}
"""The order of the series on the shelves: the architecture trilogy first, as in the library."""


@dataclass(frozen=True)
class Series:
    id: str
    title: str
    books: tuple[dict[str, Any], ...]

    @property
    def path(self) -> str:
        return f"library/{self.id}.qmd"


def series_of(catalog: dict[str, Any]) -> list[Series]:
    groups: dict[str, list[dict[str, Any]]] = {}
    titles: dict[str, str] = {}
    for book in books(catalog):
        info = book.get("series") or {}
        key = str(info.get("id") or "other")
        titles.setdefault(key, str(info.get("title") or "Other handbooks"))
        groups.setdefault(key, []).append(book)
    return [Series(key, titles[key], tuple(members)) for key, members in groups.items()]


def book_path(book: dict[str, Any]) -> str:
    return f"library/{book['slug']}.qmd"


def cases_for(catalog: dict[str, Any], book: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        c
        for c in catalog.get("case_sites", [])
        if c.get("companion_of") == book["slug"]
        and c.get("status", "published") == "published"
    ]


def _html(path: str, here: str) -> str:
    """The address of the site page ``path`` from the page ``here``."""
    return (
        posixpath.relpath(path, posixpath.dirname(here) or ".").rsplit(".", 1)[0]
        + ".html"
    )


def book_card(book: dict[str, Any], hue: int, here: str) -> str:
    from designforge.quartosite import cover_hue, shelf_card

    series = book.get("series") or {}
    release = book.get("latest_release") or {}
    position = series.get("position")
    page = _html(book_path(book), here)
    links = [("Read", book["reading_url"]), ("Editions", page)]
    if release.get("url"):
        links.append((f"Release {release.get('version', '')}".strip(), release["url"]))
    return shelf_card(
        href=page,
        kicker=f"Book {position}" if position else "Handbook",
        title=book["title"].replace(" Handbook", ""),
        heading=book["title"],
        chips=[series.get("title", ""), f"v{release.get('version', '')}"],
        text_line=book.get("summary", ""),
        links=links,
        colour=cover_hue(hue),
    )


def shelves(catalog: dict[str, Any], here: str, *, level: int = 2) -> str:
    """One shelf per series, each under its heading, linking the series page."""
    from designforge.quartosite import shelf

    parts = []
    for hue, series in enumerate(series_of(catalog)):
        mark = "#" * level
        parts.append(f"\n{mark} {series.title} {{#{slug(series.title)}}}\n\n")
        parts.append(
            f"[The series]({_html(series.path, here).rsplit('.', 1)[0]}.qmd)\n\n"
        )
        parts.append(
            sb.html_block(shelf(book_card(b, hue, here) for b in series.books))
        )
    return "".join(parts)


# --------------------------------------------------------------------------- the runbook, cut


def headings(source: str) -> list[tuple[str, str]]:
    """The ``##`` headings of ``source`` with their text up to the next one; the text before the
    first is ``("", intro)``."""
    text = (REPO / source).read_text(encoding="utf-8")
    found: list[tuple[str, list[str]]] = [("", [])]
    fence = ""
    for line in text.splitlines(keepends=True)[1:]:
        match = re.match(r"\s*(`{3,}|~{3,})", line)
        if match:
            fence = "" if fence and line.strip() == fence else (fence or match.group(1))
        heading = None if fence else re.match(r"## (.+)", line)
        if heading:
            found.append((heading.group(1).strip(), []))
            continue
        found[-1][1].append(line)
    return [(title, "".join(body)) for title, body in found]


@dataclass(frozen=True)
class Cut:
    """A guide cut from the operations runbook: its site path, title and the heading it holds;
    ``intro`` adds the text before the runbook's first heading."""

    path: str
    title: str
    heading: str
    icon: str
    intro: bool = False


CUTS = (
    Cut(
        "guides/principles.qmd",
        "Principles and governance",
        "1. Principles and governance",
        "compass",
        True,
    ),
    Cut(
        "guides/toolkit-upgrade.qmd",
        "Upgrade a book's toolkit",
        "2. Procedure: Toolkit and profile upgrade in a book",
        "arrow-up-circle",
    ),
    Cut(
        "guides/rollback.qmd",
        "Roll back a hub change",
        "3. Procedure: Rollback of a bad hub change or catalog entry",
        "arrow-counterclockwise",
    ),
    Cut(
        "guides/withdrawal.qmd",
        "Withdraw a release",
        "4. Procedure: Release withdrawal",
        "x-octagon",
    ),
    Cut(
        "guides/incident-response.qmd",
        "Respond to an incident",
        "5. Procedure: Incident response",
        "exclamation-triangle",
    ),
)
PLACES = {slug(cut.heading): cut.path for cut in CUTS}


def target(path: str, anchor: str) -> tuple[str | None, str] | None:
    """A link to the runbook goes to the guide cut from that heading."""
    if path == RUNBOOK:
        if anchor in PLACES:
            return (PLACES[anchor], "")
        return (CUTS[0].path, anchor)
    return None


def special(relative: str) -> str | None:
    return MOVED.get(relative)


# --------------------------------------------------------------------------- page lists

GET_STARTED: list[tuple[str, list[Page]]] = [
    ("", [(OVERVIEW, "Overview", "signpost")]),
    (
        "First steps",
        [
            (
                "get-started/what-is-the-hub.md",
                "What is the Handbook Hub",
                "info-circle",
            ),
            (
                "get-started/how-a-book-is-listed.md",
                "How a book is listed",
                "diagram-3",
            ),
            ("get-started/request-a-listing.md", "Request a listing", "envelope-plus"),
            (
                "get-started/read-and-verify.md",
                "Read and verify a download",
                "shield-check",
            ),
        ],
    ),
    ("Help", [("get-started/faq.md", "Questions and answers", "question-circle")]),
]
GUIDES: list[tuple[str, list[Page]]] = [
    (
        "The catalog",
        [("guides/catalog-automation.md", "Catalog automation", "arrow-repeat")],
    ),
    ("Operations runbook", [(cut.path, cut.title, cut.icon) for cut in CUTS]),
]
REFERENCE: list[Page] = [
    ("reference/catalog-contract.md", "Catalog contract", "file-earmark-check"),
    ("reference/catalog-fields.qmd", "Catalog fields", "list-check"),
    ("reference/the-site.md", "The library site", "window"),
    ("reference/toolkit.qmd", "The pinned toolkit", "tools"),
    (ps.DEPENDENCIES, "Dependencies and versions", "diagram-3"),
]


EXPLORE: list[Page] = [
    ("explore/index.qmd", "Overview", "compass"),
    ("explore/dictionary.qmd", "Dictionary", "alphabet"),
    ("explore/standards.qmd", "Standards and laws", "bank"),
    ("explore/references.qmd", "References", "bookmarks"),
    ("explore/tools.qmd", "Tools", "tools"),
    ("explore/patterns.qmd", "Patterns and decisions", "diagram-3"),
    ("explore/figures.qmd", "Figures and tables", "images"),
    ("explore/media.qmd", "Videos and audio", "play-btn"),
    ("explore/map.qmd", "Library map", "map"),
    ("explore/review-status.qmd", "Review status", "clipboard-check"),
]
EXPLORE_PAGES = (*(p for p, _, _ in EXPLORE), "explore/tables.qmd", "explore/chapters.qmd", "project/review-work.qmd")
LIBRARY = REPO / "library"


def library_pages(catalog: dict[str, Any]) -> list[tuple[str, list[Page]]]:
    groups: list[tuple[str, list[Page]]] = [
        ("", [("library/index.qmd", "All handbooks", "collection")])
    ]
    for series in series_of(catalog):
        pages: list[Page] = [(series.path, "The series", "bookshelf")]
        pages += [
            (book_path(b), b["title"].replace(" Handbook", ""), "book")
            for b in series.books
        ]
        groups.append((series.title, pages))
    groups.append(("Cases", [("library/cases.qmd", "Worked cases", "briefcase")]))
    return groups


def generated_pages(catalog: dict[str, Any]) -> frozenset[str]:
    project = {
        f"project/{n}.qmd"
        for n in (
            "status",
            "roadmap",
            "releases",
            "changelog",
            "decisions",
            "security",
            "licences",
        )
    }
    library = {p for _, pages in library_pages(catalog) for p, _, _ in pages}
    return frozenset(
        {
            *(c.path for c in CUTS),
            "reference/catalog-fields.qmd",
            "reference/toolkit.qmd",
            ps.DEPENDENCIES,
            *EXPLORE_PAGES,
        }
        | project
        | library
    )


def docs_site(catalog: dict[str, Any]) -> sb.Docs:
    return sb.Docs(
        root=REPO,
        repository=REPOSITORY,
        root_pages=ROOT_PAGES,
        generated=GENERATED,
        generated_pages=generated_pages(catalog),
        internal=OFF_SITE,
        special=special,
    )


# --------------------------------------------------------------------------- page parts


def docs_page(title: str, body: str, source: str, *, raw: str) -> str:
    """A docs page: the header, the metadata line, the body, the tools."""
    from designforge.quartosite import last_changed, page_meta, page_tools

    meta = page_meta(RAW + source, raw, last_changed(REPO, source))
    tools = page_tools(REPOSITORY, source, title)
    return (
        header(title, page_description(body))
        + sb.html_block(meta)
        + "\n"
        + body.strip()
        + "\n\n"
        + sb.html_block(tools)
    )


def generated_page(title: str, description: str, body: str, source: str = "") -> str:
    """A page drawn from data: the header, where it comes from, the body."""
    where = (
        f'<p class="site-generated-note">Read from <a href="{REPOSITORY}/blob/main/{source}">'
        f"<code>{escape(source)}</code></a> when the site is built.</p>"
        if source
        else ""
    )
    return (
        header(title, description)
        + (sb.html_block(where) + "\n" if where else "")
        + body.strip()
        + "\n"
    )


def cut_page(cut: Cut, site: sb.Docs) -> str:
    raw = (headings(RUNBOOK)[0][1] if cut.intro else "") + demote(
        dict(headings(RUNBOOK))[cut.heading]
    )
    body = site.rewrite(raw, RUNBOOK, cut.path, target)

    def local(match: re.Match[str]) -> str:
        # A link to another procedure of the runbook goes to the guide that now holds it.
        page = PLACES.get(match.group(2))
        if page is None or page == cut.path:
            return match.group(0)
        return f"[{match.group(1)}]({posixpath.relpath(page, posixpath.dirname(cut.path))})"

    body = re.sub(r"\[([^\]]+)\]\(#([^)]+)\)", local, body)
    return docs_page(cut.title, body, RUNBOOK, raw=raw)


def _cell(value: Any) -> str:
    return " ".join(str(value).split()).replace("|", "\\|")


# --------------------------------------------------------------------------- library pages

ROLES = {
    "pdf": "PDF",
    "docx": "Word",
    "epub": "EPUB",
    "html": "HTML archive",
    "markdown": "Markdown",
    "source": "Sources",
}


def library_index(catalog: dict[str, Any]) -> str:
    listed = books(catalog)
    intro = (
        f"{len(listed)} handbooks in {len(series_of(catalog))} series. Each is an independent "
        "repository built with HandbookForge; the library lists its latest approved release, checked "
        "online before every deployment. A book's page lists every edition with its checksums.\n"
    )
    here = "library/index.qmd"
    return generated_page(
        "All handbooks",
        "Every handbook in the library, by series, with its latest verified release.",
        intro + shelves(catalog, here),
        "catalog/catalog.json",
    )


def series_page(catalog: dict[str, Any], series: Series, hue: int) -> str:
    from designforge.quartosite import shelf

    intro = (
        f"The {len(series.books)} handbooks of the {series.title}, in reading order. Each one links "
        "the others where they meet, with keyed cross-book references.\n\n"
    )
    rows = (
        "| # | Handbook | Latest release | Published |\n| --- | --- | --- | --- |\n"
        + "".join(
            f"| {_position(b)} | [{_cell(b['title'])}]({b['slug']}.qmd) | "
            f"[{(b.get('latest_release') or {}).get('version', '')}]({(b.get('latest_release') or {}).get('url', '')}) | "
            f"{(b.get('latest_release') or {}).get('published_at', '')} |\n"
            for b in series.books
        )
    )
    cards = sb.html_block(shelf(book_card(b, hue, series.path) for b in series.books))
    return generated_page(
        series.title,
        f"The {series.title}: {', '.join(b['title'] for b in series.books)}.",
        intro + cards + "\n\n## At a glance {#at-a-glance}\n\n" + rows,
        "catalog/catalog.json",
    )


def book_page(
    catalog: dict[str, Any],
    book: dict[str, Any],
    hue: int,
    counted: dict[str, Any] | None = None,
) -> str:
    from designforge.quartosite import shelf

    release = book.get("latest_release") or {}
    series = book.get("series") or {}
    here = book_path(book)
    card = sb.html_block(shelf([book_card(book, hue, here)]))
    facts = [
        ("Authors", ", ".join(book.get("authors") or [])),
        ("Latest release", f"[{release.get('tag', '')}]({release.get('url', '')})"),
        ("Published", release.get("published_at", "")),
        ("Categories", ", ".join(book.get("categories") or [])),
    ]
    if series:
        facts.insert(
            0,
            (
                "Series",
                f"[{series.get('title', '')}]({series.get('id', '')}.qmd), book {series.get('position', '')}",
            ),
        )
    table = "| | |\n| --- | --- |\n" + "".join(
        f"| {k} | {v} |\n" for k, v in facts if v
    )
    read = [
        f"- [Reading site]({book['reading_url']}): search, light and dark themes, every device."
    ]
    if book.get("github_edition"):
        read.append(
            f"- [GitHub edition]({book['github_edition']}): the Markdown GitHub renders."
        )
    assets = release.get("assets") or {}
    downloads = "| Edition | File |\n| --- | --- |\n" + "".join(
        f"| {ROLES.get(role, role)} | [{posixpath.basename(url)}]({url}) |\n"
        for role, url in assets.items()
    )
    extras = release.get("extras") or {}
    verify = (
        f"The release publishes its [manifest]({release.get('manifest_url', '')}) and "
        f"[checksums]({release.get('checksums_url', '')}); "
        "[read and verify a download](../get-started/read-and-verify.md) shows how to check a file. "
        "The library checked every linked file against them before this site was deployed.\n"
    )
    if extras:
        verify += (
            "\nThe release also carries extras: "
            + ", ".join(f"[{posixpath.basename(u)}]({u})" for u in extras.values())
            + ".\n"
        )
    cases = cases_for(catalog, book)
    case_text = ""
    if cases:
        case_text = "\n## Worked cases {#worked-cases}\n\n" + "".join(
            f"- [{_cell(c['title'])}]({c['site_url']}), release "
            f"[{(c.get('latest_release') or {}).get('version', '')}]({(c.get('latest_release') or {}).get('url', '')}): "
            "the book's worked examples as complete document sets built with DocForge.\n"
            for c in cases
        )
    body = (
        card
        + "\n\n"
        + table
        + "\n## Read {#read}\n\n"
        + "\n".join(read)
        + "\n\n## Download {#download}\n\n"
        + (downloads if assets else "The release page lists the files.\n")
        + "\n## Verify {#verify}\n\n"
        + verify
        + case_text
        + explore.book_numbers_section(counted)
    )
    return generated_page(
        book["title"], book.get("summary", ""), body, "catalog/catalog.json"
    )


def cases_page(catalog: dict[str, Any]) -> str:
    from designforge.quartosite import cover_hue, shelf, shelf_card

    titles = {b["slug"]: b for b in catalog.get("books", [])}
    cards = []
    for hue, case in enumerate(catalog.get("case_sites", [])):
        if case.get("status", "published") != "published":
            continue
        book = titles.get(case.get("companion_of", ""), {})
        release = case.get("latest_release") or {}
        links = [("Open", case["site_url"]), ("Source", case["repository"])]
        if book:
            links.append(("The book", f"{book['slug']}.html"))
        cards.append(
            shelf_card(
                href=case["site_url"],
                kicker="Cases",
                title=case["title"].replace(" cases", ""),
                heading=case["title"],
                chips=[
                    book.get("title", "").replace(" Handbook", ""),
                    f"v{release.get('version', '')}",
                ],
                text_line="Worked examples of the book as complete, validated document sets built with DocForge.",
                links=links,
                colour=cover_hue(hue),
            )
        )
    intro = (
        "Each worked-case site is a DocForge repository that accompanies one handbook: the book's worked "
        "examples written out as complete documents (decision records, designs, plans), validated and "
        "released like the books.\n\n"
    )
    return generated_page(
        "Worked cases",
        "The worked-case sites that accompany the handbooks, from the catalog.",
        intro + sb.html_block(shelf(cards)),
        "catalog/catalog.json",
    )


# --------------------------------------------------------------------------- reference pages


def catalog_fields_page() -> str:
    from importlib import resources

    schema = json.loads(
        resources.files("handbookforge")
        .joinpath("schemas/catalog.schema.json")
        .read_text(encoding="utf-8")
    )

    def rule(spec: dict[str, Any]) -> str:
        parts = []
        if "enum" in spec:
            parts.append("one of " + ", ".join(f"`{v}`" for v in spec["enum"]))
        if "pattern" in spec:
            parts.append(f"pattern `{spec['pattern']}`")
        if "format" in spec:
            parts.append(f"format `{spec['format']}`")
        if "maxLength" in spec:
            parts.append(f"at most {spec['maxLength']} characters")
        items = spec.get("items") or {}
        if "enum" in items:
            parts.append("each one of " + ", ".join(f"`{v}`" for v in items["enum"]))
        return "; ".join(parts)

    def rows(spec: dict[str, Any], prefix: str) -> list[str]:
        required = set(spec.get("required", []))
        out = []
        for name, sub in (spec.get("properties") or {}).items():
            field = f"{prefix}{name}"
            kind = sub.get("type", "object" if "properties" in sub else "")
            out.append(
                f"| `{field}` | {_cell(kind)} | {'yes' if name in required else 'no'} | "
                f"{_cell(rule(sub))} | {_cell(sub.get('description', ''))} |"
            )
            if "properties" in sub:
                out += rows(sub, field + ".")
        return out

    head = (
        "| Field | Type | Required | Rule | Notes |\n| --- | --- | --- | --- | --- |\n"
    )
    props = schema["properties"]
    body = (
        "Every field of a catalog entry and its rule, read from `catalog.schema.json` of the pinned "
        "HandbookForge release; the [catalog contract](catalog-contract.md) explains why each rule "
        "exists.\n\n## Books {#books}\n\n"
        + head
        + "\n".join(rows(props["books"]["items"], ""))
        + "\n\n## Case sites {#case-sites}\n\n"
        + head
        + "\n".join(rows(props["case_sites"]["items"], ""))
        + "\n"
    )
    return generated_page(
        "Catalog fields",
        "The fields of a catalog entry and their rules, from the catalog schema.",
        body,
        "requirements.txt",
    )


def pinned_toolkit() -> tuple[str, str]:
    """The HandbookForge version and commit pinned in ``requirements.txt``."""
    text = (REPO / "requirements.txt").read_text(encoding="utf-8")
    commit = re.search(r"handbookforge\.git@([0-9a-f]{40})", text)
    version = re.search(r"HandbookForge v(\d+\.\d+\.\d+)", text)
    return (
        version.group(1) if version else "unknown",
        commit.group(1) if commit else "",
    )


def toolkit_page() -> str:
    from handbookforge import __version__

    version, commit = pinned_toolkit()
    rows = [
        (
            "Pinned in `requirements.txt`",
            f"HandbookForge {version}"
            + (
                f" ([`{commit[:7]}`](https://github.com/cesarcastrocuba/handbookforge/commit/{commit}))"
                if commit
                else ""
            ),
        ),
        ("Installed in this build", __version__),
        (
            "Release notes",
            f"[v{version}](https://github.com/cesarcastrocuba/handbookforge/releases/tag/v{version})",
        ),
    ]
    body = (
        "The hub installs one HandbookForge release, pinned by commit (`HUB-DEC-066`). It verifies the "
        "catalog (`catalog_verification`), checks the repository (`handbookforge --root . verify`) and "
        "writes each book's card and chapter summaries for `llms.txt` (`handbookforge context library`). "
        "Moving the hub to a new release is a pull request that changes the pin and passes `make full`.\n\n"
        "| | |\n| --- | --- |\n"
        + "".join(f"| {k} | {v} |\n" for k, v in rows)
        + f"\nThe toolkit's own documentation is on the [HandbookForge site]({FORGE_URL}).\n"
    )
    return generated_page(
        "The pinned toolkit",
        "The HandbookForge release the hub installs.",
        body,
        "requirements.txt",
    )


# --------------------------------------------------------------------------- home


def _mixed(catalog: dict[str, Any]) -> list[dict[str, Any]]:
    """The books taken one per series in turn, so the hero's covers show every series."""
    rows = [list(series.books) for series in series_of(catalog)]
    return [
        row[i]
        for i in range(max(map(len, rows), default=0))
        for row in rows
        if i < len(row)
    ]


def home_page(catalog: dict[str, Any], read: Sequence[dict[str, Any]] = ()) -> str:
    from designforge.quartosite import (
        Cover,
        Door,
        cover_hue,
        doors,
        front_matter,
        site_hero,
    )

    listed = books(catalog)
    cases = [
        c
        for c in catalog.get("case_sites", [])
        if c.get("status", "published") == "published"
    ]
    editions = max(
        (len((b.get("latest_release") or {}).get("assets") or {}) for b in listed),
        default=0,
    )
    covers = [
        Cover(
            str((b.get("series") or {}).get("title", "Handbook")).split()[0],
            b["title"].replace(" Handbook", "").split(" and ")[0],
            f"v{(b.get('latest_release') or {}).get('version', '')}",
            cover_hue(i),
        )
        for i, b in enumerate(_mixed(catalog)[:3])
    ]
    top = site_hero(
        pill=f"{len(listed)} handbooks · {len(series_of(catalog))} series · {len(cases)} worked-case sites",
        title="Knowledge worth keeping.",
        accent="Handbooks worth sharing.",
        lede="Open technical handbooks, each released from its own repository and verified before it is "
        "listed: read them on the web or download every edition.",
        actions=[
            ("Explore the library", "library/index.html"),
            ("Publish your handbook", FORGE_URL + "get-started/quickstart.html"),
        ],
        facts=[
            (str(len(listed)), "handbooks"),
            (str(editions), "editions per release"),
            ("SHA-256", "every file verified"),
        ],
        covers=covers,
    )
    routes = doors(
        [
            Door(
                "library/index.html",
                "Readers",
                "Read a handbook",
                "Every book, edition and checksum.",
                "The library",
                "chapter",
            ),
            Door(
                "get-started/request-a-listing.html",
                "Authors",
                "List your handbook",
                "Released and verified, then listed.",
                "Request a listing",
                "pencil",
            ),
            Door(
                "get-started/how-a-book-is-listed.html",
                "Maintainers",
                "Run the library",
                "Catalog, checks and the runbook.",
                "How it works",
                "people",
            ),
        ]
    )
    return "\n".join(
        [
            front_matter(
                "Handbook Hub", DESCRIPTION, body_classes="portal-home site-portal"
            ),
            sb.html_block(top + routes),
            "\n## The library {#library}\n",
            shelves(catalog, "index.qmd", level=3),
            explore.home_line(list(read)),
        ]
    )


# --------------------------------------------------------------------------- sections and config


def _have(path: str) -> bool:
    if f"docs/{path}" in OFF_SITE:
        return False
    return (
        path.endswith(".qmd")
        or (DOCS / path).is_file()
        or path in ROOT_PAGES.values()
        or path in MOVED.values()
        or path == ps.DEPENDENCIES
    )


def _links(pages: Sequence[Page]) -> tuple[qs.Link, ...]:
    return tuple(qs.Link(path, text, icon) for path, text, icon in pages if _have(path))


def sections(catalog: dict[str, Any]) -> list[qs.Section]:
    library = qs.Section(
        "Library",
        "collection",
        tuple(
            qs.Group(title, _links(pages)) for title, pages in library_pages(catalog)
        ),
    )
    get_started = qs.Section(
        "Get started",
        "rocket-takeoff",
        tuple(qs.Group(title, _links(pages)) for title, pages in GET_STARTED),
    )
    guides = qs.Section(
        "Guides",
        "book",
        tuple(qs.Group(title, _links(pages)) for title, pages in GUIDES),
    )
    explore_section = qs.Section(
        "Explore", "compass", (qs.Group("", _links(EXPLORE)),)
    )
    reference = qs.Section(
        "Reference", "journal-code", (qs.Group("", _links(REFERENCE)),)
    )
    project = qs.project_section(lambda p: p if _have(p) else None)
    project = qs.Section(
        project.text,
        project.icon,
        project.groups
        + (
            qs.Group(
                "Library upkeep",
                (qs.Link("project/review-work.qmd", "Sections to review", "list-check"),),
            ),
        ),
    )
    return [get_started, library, explore_section, guides, reference, project]


def footer() -> str:
    from designforge.sitechrome import family_footer

    version, _ = pinned_toolkit()
    fonts = (
        '<a href="https://github.com/rsms/inter/blob/master/LICENSE.txt">Inter OFL</a>, '
        '<a href="https://github.com/JetBrains/JetBrainsMono/blob/master/OFL.txt">JetBrains Mono OFL</a>'
    )
    links = [
        f"HandbookForge {escape(version)}",
        "Content: CC BY-SA 4.0",
        "Code: MIT",
        f"Fonts: {fonts}",
        f'<a href="{FORGE_URL}">HandbookForge</a>',
        f'<a href="{REPOSITORY}">Source</a>',
        f'<a href="{REPOSITORY}/issues">Report an issue</a>',
    ]
    return (
        '<strong class="footer-lead">Handbook Hub: the library of open technical handbooks.</strong><br>'
        + " · ".join(links)
        + family_footer(SITE_URL)
    )


def site_config(catalog: dict[str, Any], facts: dict[str, Any]) -> str:
    from designforge.quartosite import theme_format, theme_resources
    from designforge.sitechrome import family_menu, source_item

    html = theme_format(THEME, layer_name=LAYER)
    html.update(ps.giscus(PROJECT, facts))
    site = qs.Site(
        title="Handbook Hub",
        url=SITE_URL,
        description=DESCRIPTION,
        repository=REPOSITORY,
        favicon=f"{THEME}/favicon.svg",
        social_image=f"{THEME}/og-image.png",
        footer=footer(),
        post_render=("chrome.py",),
    )
    config = qs.quarto_config(
        site,
        sections(catalog),
        html=html,
        after=[family_menu(), source_item(REPOSITORY)],
        resources=[*theme_resources(THEME), "robots.txt", "llms.txt", *redirects()],
    )
    return qs.to_yaml(config)


# --------------------------------------------------------------------------- old addresses

FORGE_GUIDES = {
    "how-it-works.html": "get-started/how-it-works.html",
    "create.html": "get-started/quickstart.html",
    "stack.html": "get-started/under-the-hood.html",
    "faq.html": "get-started/faq.html",
    "agents.html": "guides/agents.html",
    "publishing.html": "guides/publishing.html",
    "contribute.html": "guides/contribute.html",
}
"""The library's guide pages before the template, now on the HandbookForge site."""


def redirects() -> dict[str, str]:
    pages = sb.redirect_pages(
        FORGE_URL, {old: (new, {}) for old, new in FORGE_GUIDES.items()}
    )
    pages.update(
        sb.redirect_pages(
            DESIGNFORGE_LOOK.rsplit("/", 1)[0] + "/",
            {"design.html": ("index.html", {})},
        )
    )
    return pages


# --------------------------------------------------------------------------- the build

LAYER_CSS = """/* The Handbook Hub's layer on the template. */
.site-generated-note { color: var(--muted); font-size: var(--web-small-px); }
"""
CHROME = sb.chrome_script("docsite.build")
NOT_FOUND = sb.not_found_page("Handbook Hub")


def _has_hero(html: str) -> bool:
    return "portal-home" not in html


def apply_chrome(site: Path) -> int:
    from designforge.quartosite import apply_chrome as chrome

    pages = int(chrome(Path(site), hero=_has_hero))
    explore.apply_detail_chrome(Path(site))
    return pages


def llms(catalog: dict[str, Any], context: frozenset[str] = frozenset()) -> str:
    """``llms.txt``: every book (its Markdown edition when listed), then the site's pages; with
    ``context``, the book card and chapter summaries published under ``context/<slug>/``."""
    base = SITE_URL.rstrip("/")

    def link(path: str, text: str) -> LlmsLink:
        return LlmsLink(text, f"{base}/{path.rsplit('.', 1)[0]}.html")

    def links(groups: list[tuple[str, list[Page]]]) -> list[LlmsLink]:
        return [link(p, t) for _, pages in groups for p, t, _ in pages if _have(p)]

    handbooks = []
    for book in books(catalog):
        release = book.get("latest_release") or {}
        markdown = (release.get("assets") or {}).get("markdown")
        handbooks.append(
            LlmsLink(
                book["title"],
                markdown or book["reading_url"],
                f"{book.get('summary', '')} Version {release.get('version', '')}.",
            )
        )
    summaries = []
    for book in books(catalog):
        if book["slug"] in context:
            folder = f"{SITE_URL}context/{book['slug']}/"
            summaries.append(
                LlmsLink(
                    f"{book['title']}: book card",
                    folder + "book-card.md",
                    "one page: scope, audience, chapters and terms.",
                )
            )
            summaries.append(
                LlmsLink(
                    f"{book['title']}: chapter summaries",
                    folder + "chapter-summaries.md",
                    "introduction, when to use, key takeaway, sections with anchors and terms per chapter.",
                )
            )
    return llms_txt(
        "Handbook Hub",
        DESCRIPTION,
        [
            ("Handbooks", handbooks),
            *([("Context", summaries)] if summaries else []),
            ("Library", links(library_pages(catalog))),
            ("Start", links(GET_STARTED)),
            ("Guides", links(GUIDES)),
            ("Reference", [link(p, t) for p, t, _ in REFERENCE if _have(p)]),
            (
                "Optional",
                [LlmsLink("HandbookForge", FORGE_URL), LlmsLink("Source", REPOSITORY)],
            ),
        ],
    )


def build_site(
    out: Path = OUT, log: Callable[[str], None] = print, catalog_path: Path = CATALOG
) -> dict[str, int]:
    from designforge.design import favicon_svg
    from designforge.quartosite import write_theme
    from importlib import resources

    out = Path(out)
    catalog = load_catalog(catalog_path)
    social = resources.files("handbookforge").joinpath(
        "render_data/portal/og-image.png"
    )
    with resources.as_file(social) as image:
        write_theme(out / THEME, layer=LAYER_CSS, layer_name=LAYER, images=[image])
    (out / THEME / "favicon.svg").write_text(favicon_svg(), encoding="utf-8")
    site = docs_site(catalog)
    pages: dict[str, str] = {}
    for path, target_path in site.pages():
        raw = (REPO / path).read_text(encoding="utf-8")
        title, _, _ = sb.split_sections(raw)
        body = re.sub(r"\A#\s+.+?\n+", "", raw)
        if path == "README.md":
            title = "Overview"
        pages[target_path] = docs_page(
            title or "Handbook Hub",
            site.rewrite(body, path, target_path, target),
            path,
            raw=raw,
        )
    for cut in CUTS:
        pages[cut.path] = cut_page(cut, site)
    pages["library/index.qmd"] = library_index(catalog)
    read = explore.load_books(out)
    by_slug = {b["slug"]: b for b in read}
    for hue, series in enumerate(series_of(catalog)):
        pages[series.path] = series_page(catalog, series, hue)
        for book in series.books:
            pages[book_path(book)] = book_page(
                catalog, book, hue, by_slug.get(book["slug"])
            )
    records = explore.load_records(LIBRARY)
    for path, (title, description, body, source) in explore.pages(
        records, read, REPO
    ).items():
        if path.startswith("explore/dictionary/"):
            # A term opens on its definition; where the page comes from goes to its foot.
            body += (
                '\n```{=html}\n<p class="site-generated-note">Read from <a href="'
                f'{REPOSITORY}/blob/main/{source}"><code>{escape(source)}</code></a> when the site '
                "is built.</p>\n```\n"
            )
            source = ""
        pages[path] = generated_page(title, description, body, source)
    pages["library/cases.qmd"] = cases_page(catalog)
    pages["reference/catalog-fields.qmd"] = catalog_fields_page()
    pages["reference/toolkit.qmd"] = toolkit_page()
    pages["index.qmd"] = home_page(catalog, read)
    pages["404.qmd"] = NOT_FOUND
    project = {
        p.relative_to(out).as_posix(): text
        for p, text in ps.project_pages(PROJECT, out).items()
    }
    version, _ = pinned_toolkit()
    project["project/status.qmd"] = project["project/status.qmd"].replace(
        f"| Version in `main` | {ps.version(PROJECT)} |",
        f"| Toolkit pinned | HandbookForge {version} |",
    )
    project[ps.DEPENDENCIES] = project[ps.DEPENDENCIES].replace(
        "Everything on this page is read",
        f"The hub installs one package, HandbookForge {version} ([the pinned toolkit](toolkit.qmd)); "
        "the forges and packages below come with it.\n\nEverything on this page is read",
        1,
    )
    for name, source in (("decisions", "docs/decisions.md"), ("licences", "README.md")):
        key = f"project/{name}.qmd"
        project[key] = site.rewrite(project[key], source, key, target)
    pages.update(project)
    pages.update(redirects())
    pages["_quarto.yml"] = site_config(catalog, ps.load_facts(out))
    pages["chrome.py"] = CHROME
    pages["robots.txt"] = robots_txt(SITE_URL)
    pages["llms.txt"] = llms(catalog)
    count = sb.write_files(out, pages)
    log(f"Wrote {count} files in {out}")
    return {"pages": count}


def check_site(out: Path = OUT) -> list[str]:
    """Every relative link of the generated pages resolves, and every procedure of the runbook is
    on a page."""
    problems = sb.check_links(Path(out))
    for heading, _ in headings(RUNBOOK)[1:]:
        if slug(heading) not in PLACES:
            problems.append(f"{RUNBOOK}: the heading {heading!r} is on no page")
    return problems


REGISTRY = REPO / "catalog" / "xref-books.yaml"


def add_context(site: Path, catalog_path: Path = CATALOG) -> list[str]:
    """Each book's card and chapter summaries, read from its latest release's sources, under
    ``context/`` of the rendered site, listed in its ``llms.txt`` (``HF-DEC-006``)."""
    from handbookforge.context import library_context

    site = Path(site)
    slugs = library_context(str(catalog_path), str(REGISTRY), site / "context")
    (site / "llms.txt").write_text(
        llms(load_catalog(catalog_path), frozenset(slugs)), encoding="utf-8"
    )
    return slugs


def fetch_books(
    out: Path = OUT, catalog_path: Path = CATALOG, refs: dict[str, str] | None = None
) -> dict[str, Any]:
    """Each listed book's numbers and shared-record citations, read from its release source,
    for the Explore pages (hub change 0189)."""
    return explore.fetch_books(
        out, load_catalog(catalog_path), REGISTRY, refs, library_folder=LIBRARY
    )


def fetch_project(out: Path = OUT) -> dict[str, Any]:
    return dict(ps.fetch_project(PROJECT, out))
