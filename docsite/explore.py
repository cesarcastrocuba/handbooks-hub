"""The Explore section of the library site (HF-DEC-022, hub change 0189).

The shared records of ``library/`` (sources, terms, products) joined with what each listed book
does with them: the sections that cite a record, the records its edition was built with
(``library.lock.json``) and its numbers (chapters, figures, tables, cases, videos).

``python -m docsite fetch-books`` reads each catalog book's latest release source
(``book-source.zip``, the same archive ``python -m docsite context`` reads) and writes
``_docsite/explore-books.json``; ``python -m docsite build`` reads that file. Nothing here is
written by hand or by a model: every count and link comes from the records and the released
sources.
"""

from __future__ import annotations

import calendar
import io
import json
import re
import subprocess
import tempfile
import urllib.parse
import zipfile
from collections.abc import Callable
from html import escape
from pathlib import Path, PurePosixPath
from typing import Any

import yaml

DATA = "explore-books.json"
SCHEMA = "1.0"
STANDARD_KINDS = ("law", "standard", "framework", "guideline", "specification")
KIND_NAMES = {
    "law": "Law",
    "standard": "Standard",
    "framework": "Framework",
    "guideline": "Guideline",
    "specification": "Specification",
    "book": "Book",
    "article": "Article",
    "report": "Report",
    "web": "Web page",
    "documentation": "Documentation",
    "talk": "Talk",
    "dataset": "Dataset",
}
NUMBER = re.compile(r"^(\d+(?:\.\d+)*|[A-Z](?:\.\d+)*)\.?\s")
TABLE_RULE = re.compile(r"^\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")
EXAMPLE_SOURCE = re.compile(r"^(book:[A-Z]+:[0-9A-Z]+(\.\d+)*|dictionary)$")
REGION = re.compile(r"^<!-- library:.*?^<!-- /library -->$", re.MULTILINE | re.DOTALL)

QUIET = frozenset({"url", "reviewed", "accessed", "areas", "full_name", "abbreviation", "synonyms", "example",
                   "note", "not_confused_with", "broader"})
"""Fields a book's text does not show: a change to them leaves no section to review. The dictionary
fields (areas to broader) appear only on the library's own term pages."""

TERM_LISTS = ("areas", "synonyms", "not_confused_with", "broader")
"""Term fields that hold a list; ``areas`` names keys of ``areas.yaml``, the others, ``synonyms`` aside, term keys."""

Page = tuple[str, str, str, str]
"""title, description, body, the file the page is read from."""


# --------------------------------------------------------------------------- reading the books


def _repository(reading_url: str) -> str:
    """``https://OWNER.github.io/REPO/`` -> ``https://github.com/OWNER/REPO``."""
    parsed = urllib.parse.urlparse(reading_url)
    owner = parsed.netloc.split(".")[0]
    return f"https://github.com/{owner}/{parsed.path.strip('/').split('/')[0]}"


def _extract(data: bytes, destination: Path) -> Path:
    """The text files of a source archive; returns the directory holding ``book.yaml``."""
    wanted = {".qmd", ".yml", ".yaml", ".md", ".json"}
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for info in archive.infolist():
            path = PurePosixPath(info.filename)
            if info.is_dir() or path.is_absolute() or ".." in path.parts or path.suffix not in wanted:
                continue
            target = destination.joinpath(*path.parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(archive.read(info))
    found = sorted(destination.rglob("book.yaml"), key=lambda p: len(p.parts))
    if not found:
        raise ValueError("the source archive has no book.yaml")
    return found[0].parent


def _visible(text: str) -> list[str]:
    """The lines of a manuscript file outside front matter and code fences."""
    lines, out, fenced = text.splitlines(), [], False
    start = 0
    if lines and lines[0].strip() == "---":
        start = next((i + 1 for i, line in enumerate(lines[1:], 1) if line.strip() == "---"), 0)
    for line in lines[start:]:
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
            continue
        if not fenced:
            out.append(line)
    return out


def book_numbers(root: Path, cases: int) -> dict[str, int]:
    """Chapters, appendices, sections, figures, tables, words, videos and cases of a book."""
    manuscript = root / "manuscript"
    chapters = sorted((manuscript / "chapters").glob("*.qmd"))
    appendices = sorted((manuscript / "appendices").glob("*.qmd"))
    sections = figures = tables = words = 0
    for path in chapters + appendices:
        lines = _visible(REGION.sub("", path.read_text(encoding="utf-8")))
        for i, line in enumerate(lines):
            if re.match(r"^#{2,4} ", line) and NUMBER.match(line.lstrip("# ")):
                sections += 1
            figures += len(re.findall(r"\{#fig-", line)) + line.startswith("#| label: fig-")
            if i and TABLE_RULE.match(line) and lines[i - 1].lstrip().startswith("|"):
                tables += 1
            words += len(re.findall(r"[A-Za-z0-9][\w'’-]*", line))
    videos = audio = seconds = 0
    lock = root / "media.lock.json"
    if lock.is_file():
        listed = [v for v in json.loads(lock.read_text(encoding="utf-8")).get("videos") or []
                  if v.get("language", "en") == "en"]
        videos = sum(1 for v in listed if (v.get("files") or {}).get("mp4"))
        audio = sum(1 for v in listed if (v.get("files") or {}).get("mp3"))
        seconds = int(sum(float(v.get("seconds") or 0) for v in listed))
    return {
        "chapters": len(chapters),
        "appendices": len(appendices),
        "sections": sections,
        "figures": figures,
        "tables": tables,
        "words": words,
        "cases": cases,
        "videos": videos,
        "audio": audio,
        "video_minutes": round(seconds / 60),
    }


def _sections(root: Path, reading_url: str) -> dict[str, dict[str, str]]:
    """Section number -> {url, title}, with the anchors the reading site gives them."""
    from handbookforge.crossbook import section_index

    try:
        index = section_index(root)["sections"]
    except Exception:  # noqa: BLE001 - a book without stable anchors still gets its numbers
        return {}
    return {
        number: {"url": reading_url + entry["page"] + "#" + entry["id"], "title": entry["title"]}
        for number, entry in index.items()
    }


def _place(file: str, section: str, sections: dict[str, dict[str, str]], reading_url: str) -> dict[str, str]:
    match = NUMBER.match(section + " ")
    number = match[1] if match else ""
    known = sections.get(number)
    if known:
        return {"number": number, "title": known["title"], "url": known["url"]}
    page = str(PurePosixPath(file).with_suffix(".html"))
    return {"number": number, "title": section, "url": reading_url + page}


def _term_pattern(name: str) -> re.Pattern[str]:
    """A term's name as it stands in prose: without a parenthesis, an acronym in its own case."""
    base = re.sub(r"\s*\(.*?\)\s*", " ", name).strip()
    flags = 0 if base.isupper() else re.IGNORECASE
    return re.compile(r"(?<![\w-])" + re.escape(base) + r"(?:s|es)?(?![\w-])", flags)


def term_uses(root: Path, terms: dict[str, dict[str, Any]], sections: dict[str, dict[str, str]],
              reading_url: str) -> dict[str, list[dict[str, str]]]:
    """Every numbered section of the chapters and appendices whose prose names a term."""
    patterns = {key: _term_pattern(str(record["term"])) for key, record in terms.items()}
    found: dict[str, list[dict[str, str]]] = {}
    manuscript = root / "manuscript"
    for path in sorted((manuscript / "chapters").glob("*.qmd")) + sorted((manuscript / "appendices").glob("*.qmd")):
        text = REGION.sub("", path.read_text(encoding="utf-8"))
        current = ""
        seen: set[tuple[str, str]] = set()
        for line in _visible(text):
            heading = re.match(r"^(#{1,4}) (.+?)(?:\s+\{[^}]*\})?\s*$", line)
            if heading:
                current = heading[2].strip()
                continue
            if not current or line.lstrip().startswith(("!", ":::", "<")):
                continue
            plain = re.sub(r"\[([^\]]*)\]\([^)]*\)|\[([^\]]*)\]\{[^}]*\}", lambda m: m[1] or m[2] or "", line)
            for key, pattern in patterns.items():
                if (key, current) not in seen and pattern.search(plain):
                    seen.add((key, current))
                    entry = _place(path.relative_to(root).as_posix(), current, sections, reading_url)
                    if entry["number"]:
                        found.setdefault(key, []).append(entry)
    return found


def read_book(root: Path, book: dict[str, Any], key: str, cases: list[dict[str, Any]],
              terms: dict[str, dict[str, Any]] | None = None) -> dict[str, Any]:
    """What the Explore pages need from one book's source."""
    from handbookforge import library

    reading_url = book["reading_url"]
    sections = _sections(root, reading_url)
    config = library.load_config(root)
    data: dict[str, Any] = {
        "slug": book["slug"],
        "key": key,
        "title": book["title"],
        "reading_url": reading_url,
        "numbers": book_numbers(root, len(cases)),
        "cases": cases,
        "library": config is not None,
    }
    from docsite import explore_more

    data.update(explore_more.book_items(root, sections, reading_url))
    if config is None:
        return data
    cites: dict[str, dict[str, list[dict[str, str]]]] = {kind: {} for kind in library.KINDS}
    for (kind, record), found in library.places(root).items():
        seen: set[str] = set()
        for place in found:
            entry = _place(place.file, place.section, sections, reading_url)
            if entry["url"] not in seen:
                seen.add(entry["url"])
                cites[kind].setdefault(record, []).append(entry)
    used = library.used_keys(root, config)
    defined: dict[str, list[dict[str, str]]] = {}
    for group in ((config.get("glossary") or {}).get("groups") or {}).values():
        for term, where in ((group or {}).get("terms") or {}).items():
            numbers = [n.strip() for n in str(where or "").split(",") if n.strip()]
            defined[term] = [
                {"number": n, "title": sections.get(n, {}).get("title", ""), "url": sections.get(n, {}).get("url", "")}
                for n in numbers
            ]
    data.update(
        cites=cites,
        used={kind: sorted(keys) for kind, keys in used.items()},
        defined=defined,
        uses=term_uses(root, {k: v for k, v in (terms or {}).items() if k in used["terms"]},
                       sections, reading_url),
        sections={n: s for n, s in sections.items() if n.count(".") <= 2},
        lock=library.read_lock(root),
    )
    return data


def _cases(site: dict[str, Any]) -> list[dict[str, Any]]:
    """The cases of a case site, each with the book sections it develops."""
    from handbookforge.crossbook import _fetch

    release = site.get("latest_release") or {}
    url = f"{site['repository']}/releases/download/{release.get('tag', '')}/cases-index.json"
    try:
        found = json.loads(_fetch(url).decode("utf-8")).get("cases") or []
    except Exception:  # noqa: BLE001 - an older case site without the index has no cases listed
        return []
    return [{"title": c.get("title", ""), "url": c.get("url", ""),
             "sections": list((c.get("source") or {}).get("sections") or [])} for c in found]


def fetch_books(out: Path, catalog: dict[str, Any], registry: Path,
                refs: dict[str, str] | None = None, log: Callable[[str], None] = print,
                library_folder: Path | None = None) -> dict[str, Any]:
    """Read every catalog book's release source and write ``out/explore-books.json``.

    ``refs`` maps a book's slug to a Git ref read instead of its release (a preview of an edition
    before it is listed); the published site always reads the releases.
    """
    from handbookforge.crossbook import _fetch, describe_book

    refs = refs or {}
    terms = load_records(library_folder)["terms"] if library_folder else {}
    keys = {str(entry.get("slug")): str(key) for key, entry in
            (yaml.safe_load(registry.read_text(encoding="utf-8")).get("books") or {}).items()
            if isinstance(entry, dict) and entry.get("slug")}
    cases: dict[str, list[dict[str, Any]]] = {}
    case_sites: dict[str, str] = {}
    for site in catalog.get("case_sites") or []:
        if site.get("status", "published") == "published":
            cases.setdefault(site["companion_of"], []).extend(_cases(site))
            case_sites.setdefault(site["companion_of"], str(site.get("site_url") or ""))
    books: list[dict[str, Any]] = []
    for book in catalog.get("books") or []:
        slug = book["slug"]
        release = book.get("latest_release") or {}
        if slug in refs:
            owner_repo = urllib.parse.urlparse(_repository(book["reading_url"])).path.strip("/")
            source = f"https://codeload.github.com/{owner_repo}/zip/{refs[slug]}"
            edition = "next edition (preview)"
        else:
            source = describe_book(keys.get(slug, slug), {"slug": slug}, catalog)["source"]
            edition = str(release.get("version", ""))
        with tempfile.TemporaryDirectory() as scratch:
            root = _extract(_fetch(source), Path(scratch))
            data = read_book(root, book, keys.get(slug, ""), cases.get(slug, []), terms)
        data.update(edition=edition, published=str(release.get("published_at", "")),
                    series=book.get("series") or {}, case_site=case_sites.get(slug, ""))
        books.append(data)
        log(f"explore: {slug} {edition}")
    document = {"schema_version": SCHEMA, "books": books}
    out.mkdir(parents=True, exist_ok=True)
    (out / DATA).write_text(json.dumps(document, indent=1, sort_keys=True), encoding="utf-8")
    return document


def load_books(out: Path) -> list[dict[str, Any]]:
    path = out / DATA
    return json.loads(path.read_text(encoding="utf-8"))["books"] if path.is_file() else []


def load_records(folder: Path) -> dict[str, dict[str, dict[str, Any]]]:
    records: dict[str, dict[str, dict[str, Any]]] = {}
    for kind in ("sources", "terms", "products", "areas"):
        path = folder / f"{kind}.yaml"
        document = yaml.safe_load(path.read_text(encoding="utf-8")) if path.is_file() else {}
        records[kind] = json.loads(json.dumps((document or {}).get(kind) or {}, default=str))
    return records


def term_problems(records: dict[str, Any]) -> list[str]:
    """The dictionary fields of every term: lists, keys that exist, example sources, review dates."""
    terms, areas, problems = records["terms"], records.get("areas") or {}, []
    for key, record in terms.items():
        where = f"terms.{key}"
        if not record.get("areas"):
            problems.append(f"{where}: needs areas")
        for field in TERM_LISTS:
            value = record.get(field, [])
            if not isinstance(value, list):
                problems.append(f"{where}: {field} must be a list")
                continue
            known = areas if field == "areas" else None if field == "synonyms" else terms
            problems += [f"{where}: {field} names unknown {item}" for item in value
                         if known is not None and item not in known]
        if key in record.get("broader", []) + record.get("not_confused_with", []):
            problems.append(f"{where}: names itself")
        example = record.get("example")
        if example is not None:
            if not (isinstance(example, dict) and example.get("text") and EXAMPLE_SOURCE.match(str(example.get("source", "")))):
                problems.append(f"{where}: example needs text and a source, book:KEY:N.M or dictionary")
        if "reviewed" in record and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(record["reviewed"])):
            problems.append(f"{where}: reviewed must be a date (YYYY-MM-DD)")
    return problems


def narrower(key: str, records: dict[str, Any]) -> list[str]:
    return sorted((k for k, r in records["terms"].items() if key in (r.get("broader") or [])),
                  key=lambda k: str(records["terms"][k]["term"]).casefold())


# --------------------------------------------------------------------------- page parts


def _md(text: Any) -> str:
    return " ".join(str(text).split()).replace("|", "\\|")


def _inline(text: str) -> str:
    """A citation's Markdown emphasis as HTML, for the filterable table."""
    return re.sub(r"\*([^*]+)\*", r"<em>\1</em>", escape(" ".join(str(text).split())))


def _name(record: dict[str, Any]) -> str:
    return str(record.get("label") or record.get("title") or record.get("citation", ""))


def _short(book: dict[str, Any]) -> str:
    return book["title"].replace(" Handbook", "")


def _book_link(book: dict[str, Any], here: str) -> str:
    depth = here.count("/")
    return f"[{_short(book)}]({'../' * depth}library/{book['slug']}.qmd)"


def _sections_list(book: dict[str, Any], entries: list[dict[str, str]], limit: int = 0) -> str:
    shown = entries[:limit] if limit else entries
    links = ", ".join(f"[{e['number'] or e['title']}]({e['url']} \"{_md(e['title'])}\")" for e in shown)
    more = (f" and {len(entries) - len(shown)} more (open the full list below)"
            if len(entries) > len(shown) else "")
    return links + more


def _all_sections(entries: list[dict[str, str]], limit: int) -> str:
    """Every section of a long list, grouped by chapter, in a block the reader opens."""
    if len(entries) <= limit:
        return ""
    groups: dict[str, list[dict[str, str]]] = {}
    for entry in entries:
        head = (entry["number"] or "").split(".")[0]
        groups.setdefault(head, []).append(entry)
    lines = [f"\n<details class=\"explore-all\"><summary>All {len(entries)} sections, by chapter</summary>\n\n"]
    for head, items in groups.items():
        name = f"Appendix {head}" if head.isalpha() else f"Chapter {head}"
        links = ", ".join(f"[{e['number']}]({e['url']} \"{_md(e['title'])}\")" for e in items)
        lines.append(f"- {name}: {links}\n")
    lines.append("\n</details>\n")
    return "".join(lines)


def _intro_note(text: str) -> str:
    return f'```{{=html}}\n<p class="lead">{text}</p>\n```\n\n'


def _source_page(key: str) -> str:
    return f"standards/{key}.qmd"


def _term_page(key: str) -> str:
    return f"dictionary/{key}.qmd"


def _citing(books: list[dict[str, Any]], kind: str, key: str) -> list[tuple[dict[str, Any], list[dict[str, str]]]]:
    return [(b, (b.get("cites") or {}).get(kind, {}).get(key, [])) for b in books
            if (b.get("cites") or {}).get(kind, {}).get(key)]


def _listing(books: list[dict[str, Any]], kind: str, key: str) -> list[dict[str, Any]]:
    return [b for b in books if key in ((b.get("used") or {}).get(kind) or [])]


# --------------------------------------------------------------------------- pages


def index_page(records: dict[str, Any], books: list[dict[str, Any]]) -> Page:
    sources, terms = records["sources"], records["terms"]
    standards = [k for k, r in sources.items() if r.get("kind") in STANDARD_KINDS]
    joined = [b for b in books if b.get("library")]
    doors = [
        ("dictionary.qmd", "Dictionary", f"{len(terms)} terms with their definition and the sections that use them."),
        ("standards.qmd", "Standards and laws", f"{len(standards)} standards, frameworks and laws, each with the sections that cite it."),
        ("references.qmd", "References", f"{len(sources)} works the handbooks cite, in one bibliography."),
        ("tools.qmd", "Tools", "Products named in the books' dated market tables, as examples."),
        ("patterns.qmd", "Patterns and decisions", "The books' catalogues of patterns, anti-patterns and decisions, joined."),
        ("figures.qmd", "Figures and tables", "A gallery of every figure and a list of every table."),
        ("media.qmd", "Videos and audio", "Chapter videos and podcast episodes, with the edition they were made from."),
        ("map.qmd", "Library map", "The series, their books, worked cases and numbers."),
        ("chapters.qmd", "Chapters", "Every chapter and appendix of the handbooks, linked to the reading site."),
        ("review-status.qmd", "Review status", "How current each book is against the shared records, and its numbers."),
    ]
    body = (
        "The handbooks share one set of records: each term, standard, law, publication and product "
        "is written once in the library and every book cites it by key. A record that changes "
        "shows at once which sections of which books need a look.\n\n"
        + "".join(f"- **[{title}]({path})**: {text}\n" for path, title, text in doors)
        + f"\n{len(joined)} of {len(books)} handbooks use the shared records so far; the others join at "
        "their next edition. Their numbers are counted from every released source.\n\n"
        + "## The library in numbers {#numbers}\n\n"
        + numbers_table(books, "explore/index.qmd")
    )
    return ("Explore", "The library's shared dictionary, standards, references and review status.",
            body, "library/")


NUMBER_COLUMNS = (
    ("chapters", "Chapters"),
    ("sections", "Sections"),
    ("figures", "Figures"),
    ("tables", "Tables"),
    ("cases", "Worked cases"),
    ("videos", "Videos"),
    ("audio", "Audio"),
)


def totals(books: list[dict[str, Any]]) -> dict[str, int]:
    keys = list(dict.fromkeys([k for k, _ in NUMBER_COLUMNS] + ["words", "appendices", "video_minutes"]))
    return {k: sum(int((b.get("numbers") or {}).get(k, 0)) for b in books) for k in keys}


def numbers_table(books: list[dict[str, Any]], here: str) -> str:
    if not books:
        return "The numbers appear once the books are read.\n"
    head = "| Handbook | Edition | " + " | ".join(t for _, t in NUMBER_COLUMNS) + " | Words |\n"
    head += "| :--- | :--- | " + " | ".join("---:" for _ in NUMBER_COLUMNS) + " | ---: |\n"
    rows = "".join(
        f"| {_book_link(b, here)} | {b.get('edition', '')} | "
        + " | ".join(f"{int((b.get('numbers') or {}).get(k, 0)):,}" for k, _ in NUMBER_COLUMNS)
        + f" | {int((b.get('numbers') or {}).get('words', 0)):,} |\n"
        for b in books
    )
    total = totals(books)
    rows += (f"| **All {len(books)} handbooks** | | "
             + " | ".join(f"**{total[k]:,}**" for k, _ in NUMBER_COLUMNS)
             + f" | **{total['words']:,}** |\n")
    note = ("\nSections are the numbered headings of chapters and appendices; tables count every table "
            "in them except the generated lists. Worked cases are the cases of the book's case sites; "
            "videos and audio are the chapter videos and podcast episodes its latest release lists, wherever their files are kept.\n")
    return head + rows + note


def book_numbers_section(book: dict[str, Any] | None) -> str:
    """The "In numbers" part of a book's library page."""
    if not book:
        return ""
    n = book.get("numbers") or {}
    rows = [
        ("Chapters", f"{n.get('chapters', 0)} and {n.get('appendices', 0)} appendices"),
        ("Numbered sections", f"{n.get('sections', 0):,}"),
        ("Figures", f"{n.get('figures', 0):,}"),
        ("Tables", f"{n.get('tables', 0):,}"),
        ("Words", f"about {n.get('words', 0):,}"),
        ("Worked cases", f"{n.get('cases', 0)}"),
        ("Chapter videos", f"{n.get('videos', 0)} ({n.get('video_minutes', 0)} min)" if n.get("videos") else "none yet"),
        ("Podcast episodes", f"{n.get('audio', 0)}" if n.get("audio") else "none yet"),
    ]
    table = "| | |\n| --- | --- |\n" + "".join(f"| {k} | {v} |\n" for k, v in rows)
    edition = str(book.get("edition", ""))
    origin = f"release {edition}" if edition[:1].isdigit() else "the next edition, as a preview"
    return (f"\n## In numbers {{#in-numbers}}\n\nCounted from the source of {origin}.\n\n{table}\n[Review status](../explore/review-status.qmd) shows how "
            "current the book is against the library's shared records.\n")


def coverage(books: list[dict[str, Any]]) -> str:
    """Which handbooks the shared records come from so far, read from the books' data."""
    joined = [_short(b) for b in books if b.get("library")]
    if not joined:
        return "No handbook uses the shared records yet."
    names = joined[0] if len(joined) == 1 else ", ".join(joined[:-1]) + " and " + joined[-1]
    rest = len(books) - len(joined)
    return (f"So far the records come from {names}" + (f"; the other {rest} handbooks join at their next edition." if rest else ".")
            )


def dictionary_page(records: dict[str, Any], books: list[dict[str, Any]] = ()) -> Page:
    names = list(records["terms"].items())
    for key, record in records["terms"].items():
        for other in [record.get("full_name"), record.get("abbreviation"), *(record.get("synonyms") or [])]:
            if other:
                names.append((key, {"term": other, "alias_of": record["term"]}))
    terms = sorted(names, key=lambda item: str(item[1]["term"]).casefold())
    letters: dict[str, list[tuple[str, dict[str, Any]]]] = {}
    for key, record in terms:
        first = str(record["term"])[:1].upper()
        letters.setdefault(first if first.isalpha() else "#", []).append((key, record))
    jump = " · ".join(f"[{letter}](#letter-{letter.lower() if letter != '#' else 'other'})" for letter in letters)
    parts = [
        f"{len(records['terms'])} terms, each defined once in the library and linked to the section that "
        "defines it and every section that uses it. Definitions are in English. " + coverage(list(books)) + "\n\n",
        f"{jump}\n",
        _by_area(records),
    ]
    for letter, entries in letters.items():
        anchor = letter.lower() if letter != "#" else "other"
        parts.append(f"\n## {letter} {{#letter-{anchor}}}\n\n")
        for k, r in entries:
            if r.get("alias_of"):
                parts.append(f"- {_md(r['term'])}: see [{_md(r['alias_of'])}]({_term_page(k)})\n")
            else:
                parts.append(f"- [{_md(r['term'])}]({_term_page(k)}): {_md(r['definition'])}\n")
    return ("Dictionary", "The terms of the handbooks, each defined once, with the sections that define and use it.",
            "".join(parts), "library/terms.yaml")


def _by_area(records: dict[str, Any]) -> str:
    """One folded list per area that has terms; an area with none is left out."""
    parts = []
    for area, info in (records.get("areas") or {}).items():
        keys = sorted((k for k, r in records["terms"].items() if area in (r.get("areas") or [])),
                      key=lambda k: str(records["terms"][k]["term"]).casefold())
        if keys:
            links = ", ".join(f"[{_md(records['terms'][k]['term'])}]({_term_page(k)})" for k in keys)
            parts.append(f'<details class="explore-all"><summary>{escape(str(info["title"]))} ({len(keys)})</summary>\n\n{links}\n\n</details>\n\n')
    return "\n**By area**\n\n" + "".join(parts) if parts else ""


def _defining(record: dict[str, Any], books: list[dict[str, Any]], records: dict[str, Any]) -> str:
    source = str(record.get("source") or "")
    if source.startswith("book:"):
        _, key, number = (source.split(":") + ["", ""])[:3]
        for book in books:
            if book.get("key") == key:
                section = (book.get("sections") or {}).get(number)
                if section:
                    return f"{_short(book)}, section [{_md(section['title'])}]({section['url']})"
                return f"{_short(book)}, section {number}"
        return f"{key} {number}"
    if source in records["sources"]:
        return _md(records["sources"][source]["citation"])
    return ""


def _within(number: str, roots: list[str]) -> bool:
    return any(number == r or number.startswith(r + ".") for r in roots)


def related_terms(key: str, records: dict[str, Any]) -> list[str]:
    """Terms this definition names, and terms whose definition names this one."""
    terms = records["terms"]
    mine = str(terms[key]["definition"])
    own = _term_pattern(str(terms[key]["term"]))
    found = []
    for other, record in sorted(terms.items(), key=lambda item: str(item[1]["term"]).casefold()):
        if other == key:
            continue
        if _term_pattern(str(record["term"])).search(mine) or own.search(str(record["definition"])):
            found.append(other)
    return found


def _date(iso: str) -> str:
    year, month, day = (int(x) for x in iso.split("-"))
    return f"{day} {calendar.month_name[month]} {year}"


def _term_link(key: str, records: dict[str, Any]) -> str:
    return f"[{_md(records['terms'][key]['term'])}]({key}.qmd)"


def _term_facts(key: str, record: dict[str, Any], records: dict[str, Any]) -> str:
    """Names and areas, as one short list under the definition."""
    facts = []
    if record.get("full_name"):
        facts.append(f"Stands for: {_md(record['full_name'])}")
    if record.get("abbreviation"):
        facts.append(f"Abbreviation: {_md(record['abbreviation'])}")
    if record.get("synonyms"):
        facts.append("Also called: " + ", ".join(_md(x) for x in record["synonyms"]))
    areas = records.get("areas") or {}
    if record.get("areas"):
        facts.append("Area: " + ", ".join(_md(areas[a]["title"]) for a in record["areas"] if a in areas))
    return "\n" + " · ".join(facts) + "\n" if facts else ""


def _term_guidance(key: str, record: dict[str, Any], records: dict[str, Any], books: list[dict[str, Any]]) -> str:
    """Example, what not to confuse it with, broader and narrower terms."""
    parts = []
    example = record.get("example")
    if example:
        origin = str(example.get("source"))
        place = (_defining({"source": origin}, books, records) if origin.startswith("book:")
                 else "written for the dictionary")
        parts.append(f"\n## Example {{#example}}\n\n> {_md(example['text'])}\n\nFrom: {place}.\n")
    confused = record.get("not_confused_with") or []
    if record.get("note") or confused:
        parts.append("\n## Not to be confused with {#note}\n\n")
        if record.get("note"):
            parts.append(f"{_md(record['note'])}\n")
        if confused:
            parts.append("\nSee " + ", ".join(_term_link(c, records) for c in confused) + ".\n")
    broader, below = record.get("broader") or [], narrower(key, records)
    if broader or below:
        parts.append("\n## Broader and narrower terms {#hierarchy}\n\n")
        if broader:
            parts.append("- Broader: " + ", ".join(_term_link(b, records) for b in broader) + "\n")
        if below:
            parts.append("- Narrower: " + ", ".join(_term_link(n, records) for n in below) + "\n")
    return "".join(parts)


def term_page(key: str, record: dict[str, Any], records: dict[str, Any], books: list[dict[str, Any]]) -> Page:
    here = "explore/" + _term_page(key)
    lines: list[str] = [f"## Definition {{#definition}}\n\n> {_md(record['definition'])}\n\n"]
    defining = _defining(record, books, records)
    if defining:
        lines.append(f"Source: {defining}.\n")
    defined = [(b, b["defined"][key]) for b in books if key in (b.get("defined") or {})]
    source = str(record.get("source") or "")
    first = source.split(":")[2] if source.startswith("book:") and source.count(":") >= 2 else ""
    also = []
    for b, entries in defined:
        rest = [e for e in entries if not (b.get("key") and source.startswith(f"book:{b['key']}:") and e["number"] == first)]
        if rest:
            links = ", ".join(f"[{e['number']}]({e['url']} \"{_md(e['title'])}\")" if e["url"] else e["number"] for e in rest)
            also.append(f"{_short(b)}, {'section' if len(rest) == 1 else 'sections'} {links}")
    if also:
        lines.append("\nAlso defined in " + "; ".join(also) + ".\n")
    lines.append(_term_facts(key, record, records))
    lines.append(_term_guidance(key, record, records, books))
    used = [(b, (b.get("uses") or {}).get(key, [])) for b in books if (b.get("uses") or {}).get(key)]
    cited = _citing(books, "terms", key)
    if used or cited:
        total = sum(len(e) for _, e in used) or sum(len(e) for _, e in cited)
        lines.append(f"\n## Where the books use it {{#used}}\n\n{total} section{'s' if total != 1 else ''} name it.\n\n")
        for b, entries in used or cited:
            lines.append(f"- {_book_link(b, here)}: {_sections_list(b, entries, 24)}\n")
            lines.append(_all_sections(entries, 24))
    cases = []
    for b, entries in used:
        numbers = [e["number"] for e in entries]
        for case in b.get("cases") or []:
            if any(_within(n, case["sections"]) for n in numbers) and case["url"] not in {c[1] for c in cases}:
                cases.append((case["title"], case["url"], ", ".join(case["sections"])))
    if cases:
        lines.append("\n## Worked cases {#cases}\n\nCases that develop a section where the term is used.\n\n")
        lines += [f"- [{_md(t)}]({u}) (develops {s})\n" for t, u, s in cases]
    external = []
    for b, entries in defined:
        roots = [e["number"] for e in entries]
        for source, places in ((b.get("cites") or {}).get("sources") or {}).items():
            if any(_within(p["number"], roots) for p in places) and source not in external:
                external.append(source)
    if external:
        lines.append("\n## Sources cited where it is defined {#sources}\n\n")
        for source in external:
            rec = records["sources"].get(source) or {}
            if rec.get("kind") in STANDARD_KINDS:
                lines.append(f"- [{_md(_name(rec))}](../{_source_page(source)})"
                             + (f" ([official page]({rec['url']}))" if rec.get("url") else "") + "\n")
            else:
                lines.append(f"- {_md(rec.get('citation', source))}" + (f" [Link]({rec['url']})" if rec.get("url") else "") + "\n")
    shown = set(record.get("not_confused_with") or []) | set(record.get("broader") or []) | set(narrower(key, records))
    related = [r for r in related_terms(key, records) if r not in shown]
    if related:
        lines.append("\n## Related terms {#related}\n\n" + ", ".join(
            f"[{_md(records['terms'][r]['term'])}]({r}.qmd)" for r in related) + "\n")
    reviewed = str(record.get("reviewed") or "")
    lines.append(f"\nLast reviewed against its defining section: {_date(reviewed)}.\n" if reviewed
                 else "\nThe example, note and broader terms of this entry are not written yet.\n")
    lines.append("\n[All terms](../dictionary.qmd)\n")
    # The hero names what the page is; the definition is said once, in its block.
    return (str(record["term"]), "A term of the library's dictionary: its definition, where it comes from and where the handbooks use it.",
            "".join(lines), "library/terms.yaml")


def standards_page(records: dict[str, Any], books: list[dict[str, Any]]) -> Page:
    rows = []
    entries = sorted(
        ((k, r) for k, r in records["sources"].items() if r.get("kind") in STANDARD_KINDS),
        key=lambda item: (STANDARD_KINDS.index(item[1]["kind"]), _name(item[1]).casefold()),
    )
    for key, record in entries:
        cited = sum(len(e) for _, e in _citing(books, "sources", key))
        listing = len({b["slug"] for b in _listing(books, "sources", key)} | {b["slug"] for b, _ in _citing(books, "sources", key)})
        status = str(record.get("status", "current")).capitalize()
        rows.append(
            f"| [{_md(_name(record))}]({_source_page(key)}) | {KIND_NAMES.get(record['kind'], record['kind'])} | "
            f"{_md(record.get('edition') or record.get('year') or '')} | {status} | {cited} | {listing} |\n"
        )
    counts = {kind: sum(1 for _, r in entries if r["kind"] == kind) for kind in STANDARD_KINDS}
    summary = ", ".join(f"{n} {KIND_NAMES[k].lower()}{'s' if n != 1 else ''}" for k, n in counts.items() if n)
    body = (
        f"{len(entries)} entries: {summary}. Each is written once, with its edition and status; every "
        "section that cites it is listed on its page, so a new edition or a change in the law shows at "
        "once where the books need a look. The books describe each one in their own words; no text "
        "of a standard is reproduced. " + coverage(books) + "\n\n"
        "| Standard or law | Kind | Edition | Status | Sections citing it | Books |\n"
        "| :--- | :--- | :--- | :--- | ---: | ---: |\n" + "".join(rows)
    )
    return ("Standards and laws", "The standards, frameworks and laws the handbooks cite, with its edition, status and citing sections.",
            body, "library/sources.yaml")


def source_page(key: str, record: dict[str, Any], books: list[dict[str, Any]]) -> Page:
    here = "explore/" + _source_page(key)
    facts = [
        ("Kind", KIND_NAMES.get(record["kind"], record["kind"])),
        ("Edition", _md(record.get("edition") or record.get("year") or "")),
        ("Status", str(record.get("status", "current")).capitalize()),
        ("Also known as", ", ".join(_md(a) for a in record.get("aliases") or [])),
        ("Official page", f"[{urllib.parse.urlparse(record['url']).netloc}]({record['url']})" if record.get("url") else ""),
        ("Reference", _md(record["citation"])),
    ]
    if record.get("superseded_by"):
        facts.append(("Superseded by", f"[{record['superseded_by']}]({record['superseded_by']}.qmd)"))
    table = "| | |\n| --- | --- |\n" + "".join(f"| {k} | {v} |\n" for k, v in facts if v)
    cited = _citing(books, "sources", key)
    listing = _listing(books, "sources", key)
    parts = [table]
    total = sum(len(e) for _, e in cited)
    parts.append("\n## Where the books cite it {#cited}\n\n")
    if cited:
        parts.append(f"{total} section{'s' if total != 1 else ''} in {len(cited)} handbook{'s' if len(cited) != 1 else ''}.\n\n")
        parts += [f"- {_book_link(b, here)}: {_sections_list(b, entries)}\n" for b, entries in cited]
    else:
        parts.append("No section cites it by key yet.\n")
    if listing:
        parts.append("\nIn the references of " + ", ".join(_book_link(b, here) for b in listing) + ".\n")
    parts.append("\n[All standards and laws](../standards.qmd)\n")
    return (_name(record), f"{KIND_NAMES.get(record['kind'], '')}: edition, status and every handbook section that cites it.",
            "".join(parts), "library/sources.yaml")


def references_page(records: dict[str, Any], books: list[dict[str, Any]]) -> Page:
    entries = sorted(records["sources"].items(), key=lambda item: str(item[1]["citation"]).casefold())
    kinds = sorted({r["kind"] for _, r in entries}, key=lambda k: KIND_NAMES.get(k, k))
    options = "".join(f'<option value="{k}">{escape(KIND_NAMES.get(k, k))}</option>' for k in kinds)
    rows = []
    for key, record in entries:
        users = {b["slug"] for b in _listing(books, "sources", key)} | {b["slug"] for b, _ in _citing(books, "sources", key)}
        cite = _inline(record["citation"])
        if record.get("kind") in STANDARD_KINDS:
            cite += f' <a href="standards/{key}.html">Details</a>'
        elif record.get("url"):
            cite += f' <a href="{escape(record["url"])}">Link</a>'
        rows.append(f'<tr data-kind="{record["kind"]}"><td>{cite}</td>'
                    f'<td>{escape(KIND_NAMES.get(record["kind"], record["kind"]))}</td><td>{len(users)}</td></tr>')
    table = (
        '<p><label for="ref-kind">Type</label> <select id="ref-kind" class="form-select d-inline-block w-auto">'
        f'<option value="">All types ({len(entries)})</option>{options}</select></p>\n'
        '<div class="table-responsive"><table class="table"><thead><tr><th>Reference</th><th>Type</th>'
        f'<th>Books</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>\n'
        "<script>(()=>{const s=document.getElementById('ref-kind');s.addEventListener('change',()=>{"
        "for(const r of document.querySelectorAll('tr[data-kind]'))r.hidden=!!s.value&&r.dataset.kind!==s.value})})()</script>"
    )
    body = (
        f"One bibliography for the library: {len(entries)} works, each written once and cited by "
        "key, so a corrected reference is corrected in every book at its next edition. " + coverage(books)
        + " Choose a type to narrow the list.\n\n```{=html}\n" + table + "\n```\n"
    )
    return ("References", "The shared bibliography of the handbooks, filterable by type.", body, "library/sources.yaml")


def changes(book: dict[str, Any], records: dict[str, Any]) -> list[dict[str, Any]]:
    """The records a book's edition was built with that changed in the library since."""
    lock = book.get("lock") or {}
    found = []
    for kind in ("sources", "terms", "products", "areas"):
        for key, old in sorted((lock.get(kind) or {}).items()):
            new = records[kind].get(key)
            fields = ["removed"] if new is None else sorted(
                f for f in set(old) | set(new) if f not in QUIET and old.get(f) != new.get(f))
            if fields:
                found.append({"kind": kind, "key": key, "fields": fields,
                              "places": (book.get("cites") or {}).get(kind, {}).get(key, [])})
    return found


def _commit_date(repo: Path, commit: str) -> str:
    try:
        result = subprocess.run(["git", "-C", str(repo), "show", "-s", "--format=%cs", commit],
                                capture_output=True, text=True, check=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return ""
    return result.stdout.strip()


def review_page(records: dict[str, Any], books: list[dict[str, Any]], repo: Path) -> Page:
    here = "explore/review-status.qmd"
    rows, waiting = [], []
    for book in books:
        if not book.get("library"):
            waiting.append(book)
            continue
        lock = book.get("lock") or {}
        used = sum(len(lock.get(kind) or {}) for kind in ("sources", "terms", "products"))
        changed = changes(book, records)
        synced = _commit_date(repo, str(lock.get("commit", ""))) or book.get("published", "")
        state = (f"[{len(changed)} to review](../project/review-work.qmd#{book['slug']})" if changed else "Up to date")
        rows.append(f"| {_book_link(book, here)} | {book.get('edition', '')} | {synced} | {used} | {state} |\n")
    table = (
        "| Handbook | Edition | Records checked | Records used | State |\n"
        "| :--- | :--- | :--- | ---: | :--- |\n" + "".join(rows)
        if rows else "No handbook uses the shared records yet.\n"
    )
    later = ""
    if waiting:
        later = ("\nThe other handbooks join at their next edition: "
                 + ", ".join(f"{_book_link(b, here)} ({b.get('edition', '')}, {b.get('published', '')})" for b in waiting)
                 + ".\n")
    body = (
        "How current each handbook is. A book's edition records the version of every shared record it "
        "was built with; when a record changes in the library (a new edition of a standard, an amended "
        "law, a corrected reference, an archived product), the book shows the sections to review "
        "before its next edition.\n\n" + table
        + "\n*Records checked* is the date of the library records the edition was built with. "
        "[Sections to review](../project/review-work.qmd) lists, for the maintainers, every section "
        "affected by a change.\n" + later
        + "\n## The books in numbers {#numbers}\n\n" + numbers_table(books, here)
    )
    return ("Review status", "How current each handbook is against the library's shared records, and its numbers.",
            body, "library/")


def work_page(records: dict[str, Any], books: list[dict[str, Any]]) -> Page:
    parts = [
        "The maintainers' list: every record that changed in the library since the edition of a book "
        "that uses it, with the sections that cite it. Readers see the state on "
        "[Review status](../explore/review-status.qmd). In a book, "
        "`handbookforge library status` prints the same list with file and line.\n\n"
    ]
    any_change = False
    for book in books:
        if not book.get("library"):
            continue
        found = changes(book, records)
        parts.append(f"\n## {_short(book)} {{#{book['slug']}}}\n\n")
        if not found:
            parts.append(f"Nothing to review: every record edition {book.get('edition', '')} uses is unchanged.\n")
            continue
        any_change = True
        parts.append("| Record | What changed | Sections |\n| :--- | :--- | :--- |\n")
        for change in found:
            record = records[change["kind"]].get(change["key"]) or {}
            name = record.get("term") or record.get("name") or _name(record) or change["key"]
            parts.append(f"| {_md(name)} ({change['kind'][:-1]}) | {', '.join(change['fields'])} | "
                         f"{_sections_list(book, change['places']) or 'generated lists only'} |\n")
    if not any_change:
        parts.insert(1, "Nothing to review today.\n")
    return ("Sections to review", "Sections of the handbooks to review after a shared record changed.",
            "".join(parts), "library/")


ABOUT: dict[str, tuple[str, str]] = {
    "explore/index.qmd": ("The doors to everything the handbooks share: terms, standards, references, tools, "
                          "catalogues, figures, media and the map, with the library in numbers.",
                          "the library's records and every book's released source"),
    "explore/dictionary.qmd": ("Every term of the handbooks, defined once, with its source and the sections that use it.",
                               "`library/terms.yaml` and the books' glossaries and prose"),
    "explore/standards.qmd": ("The standards, frameworks, laws and guidelines the handbooks cite, with edition, status "
                              "and citing sections.", "`library/sources.yaml` and the books' citations"),
    "explore/references.qmd": ("One bibliography for the library, filterable by type.", "`library/sources.yaml`"),
    "explore/review-status.qmd": ("How current each book is against the shared records: what changed since its "
                                  "edition and where to look.", "each book's library lock and the shared records"),
    "explore/tools.qmd": ("The products the books name in dated market tables: examples, never recommendations.",
                          "`library/products.yaml` and the books' product citations"),
    "explore/patterns.qmd": ("Reusable knowledge from the books' catalogues: patterns, anti-patterns and recurring "
                             "decisions, each linked to the section that explains it.", "the books' catalogue appendices"),
    "explore/figures.qmd": ("Every numbered figure of the handbooks, linked to its section; enlarge one with the "
                            "button in its corner.", "the books' manuscripts, with images from each reading site"),
    "explore/tables.qmd": ("Every table of the handbooks, by caption or columns, linked to its section.",
                           "the books' manuscripts"),
    "explore/media.qmd": ("The chapter videos and podcast episodes, playable here, with the edition each was made from.",
                          "each book's media lock (`media.lock.json`)"),
    "explore/map.qmd": ("How the series and books fit together; each number opens its list for that book.",
                        "the catalog and every book's released source"),
    "explore/chapters.qmd": ("Every chapter and appendix of the handbooks, linked to the reading site.",
                             "each book's section index"),
}
"""What each Explore page is and where its data comes from: the same block opens every page."""


def about(path: str) -> str:
    if path.startswith("explore/dictionary/"):
        what, source = ("One entry of the dictionary: definition, source, example, related terms and where the "
                        "books use it.", "`library/terms.yaml` and the books' text")
    elif path.startswith("explore/standards/"):
        what, source = ("One standard, framework, law or guideline: its edition, status, official page and the "
                        "sections that cite it.", "`library/sources.yaml` and the books' citations")
    elif path in ABOUT:
        what, source = ABOUT[path]
    else:
        return ""
    return (f'::: {{.callout-note appearance="simple" icon="false" title="About this page"}}\n'
            f"{what} Read from {source} each time the site is built.\n:::\n\n")


def pages(records: dict[str, Any], books: list[dict[str, Any]], repo: Path) -> dict[str, Page]:
    """Every Explore page by its site path."""
    out: dict[str, Page] = {
        "explore/index.qmd": index_page(records, books),
        "explore/dictionary.qmd": dictionary_page(records, books),
        "explore/standards.qmd": standards_page(records, books),
        "explore/references.qmd": references_page(records, books),
        "explore/review-status.qmd": review_page(records, books, repo),
        "project/review-work.qmd": work_page(records, books),
    }
    from docsite import explore_more

    out.update(explore_more.pages(records, books))
    for key, record in records["terms"].items():
        out["explore/" + _term_page(key)] = term_page(key, record, records, books)
    for key, record in records["sources"].items():
        if record.get("kind") in STANDARD_KINDS:
            out["explore/" + _source_page(key)] = source_page(key, record, books)
    return {path: (title, description, about(path) + body, source) for path, (title, description, body, source) in out.items()}


def home_line(books: list[dict[str, Any]]) -> str:
    """The library's totals for the home page."""
    if not books:
        return ""
    t = totals(books)
    return (f"\n{len(books)} handbooks, {t['chapters']:,} chapters, {t['sections']:,} numbered sections, "
            f"{t['figures']:,} figures, {t['tables']:,} tables, {t['cases']} worked cases, "
            f"{t['videos']} chapter videos and {t['audio']} podcast episodes: [the library in numbers](explore/index.qmd#numbers).\n")



# --------------------------------------------------------------------------- chrome of detail pages

DETAIL = {"standards": ("standards.html", "Standards and laws"), "dictionary": ("dictionary.html", "Dictionary")}
_CRUMBS = re.compile(r'<nav class="site-crumbs" aria-label="Breadcrumb">.*?</nav>', re.S)
_SECTION = re.compile(
    r'(<button type="button" class="[^"]*?)( collapsed)?(" data-bs-toggle="collapse" '
    r'data-bs-target="#(quarto-sidebar-section-\d+)"[^>]*?aria-expanded=")false(">\s*'
    r'<span class="handbook-nav-mark"[^>]*></span><span class="menu-text"[^>]*>Explore</span>)')


def detail_chrome(html: str, kind: str, name: str) -> str:
    """A term or standard page: the breadcrumb passes through Explore and its list, and the left
    menu opens Explore with the list marked and this entry under it. Idempotent."""
    if "explore-current" in html:
        return html
    parent, label = DETAIL[kind]
    title = re.search(r'<span aria-current="page">(.*?)</span>', html, re.S)
    text = title.group(1) if title else escape(name)
    crumbs = (f'<nav class="site-crumbs" aria-label="Breadcrumb"><a href="../../index.html">Home</a>'
              f'<a href="../index.html">Explore</a><a href="../{parent}">{label}</a>'
              f'<span aria-current="page">{text}</span></nav>')
    html = _CRUMBS.sub(lambda _: crumbs, html, count=1)
    section = _SECTION.search(html)
    if section:
        html = html[:section.start()] + section.group(1) + section.group(3) + "true" + section.group(5) + html[section.end():]
        ident = section.group(4)
        html = re.sub(rf'(<ul id="{ident}"[^>]*class="collapse list-unstyled sidebar-section depth1) ?"',
                      r'\1 show"', html, count=1)
    link = f'<a href="../../explore/{parent}" class="sidebar-item-text sidebar-link">'
    at = html.find(link)
    if at >= 0:
        html = html[:at] + link.replace("sidebar-link", "sidebar-link active") + html[at + len(link):]
        end = html.find("</li>", at)
        current = (f'<ul class="list-unstyled sidebar-section depth2 explore-current"><li class="sidebar-item">'
                   f'<div class="sidebar-item-container"><a href="{name}.html" class="sidebar-item-text '
                   f'sidebar-link handbook-nav-practice active" aria-current="page"><span class="menu-text">{text}</span></a>'
                   f'</div></li></ul>\n')
        html = html[:end] + current + html[end:]
    return html


LISTS = ("dictionary", "standards", "references", "review-status", "tools", "patterns", "figures", "tables",
         "media", "map", "chapters")


def list_chrome(html: str) -> str:
    """A list page of Explore: the breadcrumb passes through Explore, like its entries."""
    match = _CRUMBS.search(html)
    if not match or 'href="index.html">Explore</a>' in match.group(0):
        return html
    crumbs = match.group(0).replace('<a href="../index.html">Home</a>',
                                    '<a href="../index.html">Home</a><a href="index.html">Explore</a>', 1)
    return html[:match.start()] + crumbs + html[match.end():]


def apply_detail_chrome(site: Path) -> int:
    count = 0
    for name in LISTS:
        page = site / "explore" / f"{name}.html"
        if page.is_file():
            text = page.read_text(encoding="utf-8")
            new = list_chrome(text)
            if new != text:
                page.write_text(new, encoding="utf-8")
                count += 1
    for kind in DETAIL:
        for page in sorted((site / "explore" / kind).glob("*.html")):
            text = page.read_text(encoding="utf-8")
            new = detail_chrome(text, kind, page.stem)
            if new != text:
                page.write_text(new, encoding="utf-8")
                count += 1
    return count
