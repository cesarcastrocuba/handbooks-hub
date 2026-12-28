"""Explore, second part: tools, patterns and decisions, figures and tables, videos and audio, and
the library map (change 0191).

The reading side (``book_items``) runs in ``fetch-books`` on every catalog book's release source;
the page side reads ``_docsite/explore-books.json`` and ``library/products.yaml``. Nothing here is
written by hand: a page shows what the books publish.
"""

from __future__ import annotations

import json
import posixpath
import re
from html import escape
from urllib.parse import quote
from pathlib import Path
from typing import Any

from docsite import explore

Page = explore.Page
CATALOGUE = re.compile(r"(pattern|decision)", re.IGNORECASE)
KINDS = {"pattern": "Pattern", "anti-pattern": "Anti-pattern", "decision": "Decision"}
FIGURE = re.compile(r"^!\[(?P<caption>[^\]]*)\]\((?P<path>[^)\s]+)[^)]*\)\{#(?P<label>fig-[\w-]+)")
TABLE_CAPTION = re.compile(r"^:\s+(?P<caption>.+?)\s*(?:\{#(?P<label>tbl-[\w-]+)[^}]*\})?\s*$")
HEADING = re.compile(r"^(#{1,4}) (.+?)(?:\s+\{[^}]*\})?\s*$")
SECTION_REF = re.compile(r"\b(\d+(?:\.\d+)*|[A-Z]\.\d+(?:\.\d+)*)\b")
TAG = re.compile(r"/releases/download/v?([^/]+)/")


# --------------------------------------------------------------------------- reading the books


def _cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _plain(text: str) -> str:
    text = re.sub(r"\[([^\]]*)\]\{[^}]*\}", r"\1", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return " ".join(text.replace("*", "").split())


def _refs(cell: str, sections: dict[str, dict[str, str]], reading_url: str) -> list[dict[str, str]]:
    found = []
    for number in SECTION_REF.findall(cell):
        known = sections.get(number)
        if known and known["url"] not in {f["url"] for f in found}:
            found.append({"number": number, "title": known["title"], "url": known["url"]})
    return found


def catalogue(root: Path, sections: dict[str, dict[str, str]], reading_url: str) -> list[dict[str, Any]]:
    """Patterns, anti-patterns and decisions from the book's catalogue appendices."""
    entries: list[dict[str, Any]] = []
    for path in sorted((root / "manuscript" / "appendices").glob("*.qmd")):
        if not CATALOGUE.search(path.stem):
            continue
        kind = ""
        last = 0
        for line in explore._visible(path.read_text(encoding="utf-8")):
            if not line.lstrip().startswith("|"):
                kind = ""
                continue
            cells = _cells(line)
            if explore.TABLE_RULE.match(line):
                continue
            head = cells[0].casefold()
            if head in {"pattern", "anti-pattern", "decision"} and not kind:
                kind = head
                last = len(cells) - 1 if re.match(r"(?i)sections?|see", cells[-1]) else -1
                continue
            if not kind or len(cells) < 2:
                continue
            where = _refs(cells[last], sections, reading_url) if last > 0 else []
            entries.append({"kind": kind, "name": _plain(cells[0]), "summary": _plain(cells[1]),
                            "sections": where, "appendix": reading_url + path.relative_to(root).with_suffix(".html").as_posix()})
    return entries


def figures_and_tables(root: Path, sections: dict[str, dict[str, str]], reading_url: str) -> dict[str, list[dict[str, Any]]]:
    """Numbered figures (with the address of their image on the reading site) and every table."""
    figures: list[dict[str, Any]] = []
    tables: list[dict[str, Any]] = []
    manuscript = root / "manuscript"
    for path in sorted((manuscript / "chapters").glob("*.qmd")) + sorted((manuscript / "appendices").glob("*.qmd")):
        relative = path.relative_to(root).as_posix()
        current = ""
        lines = explore._visible(explore.REGION.sub("", path.read_text(encoding="utf-8")))
        for i, line in enumerate(lines):
            heading = HEADING.match(line)
            if heading:
                current = heading[2].strip()
                continue
            place = explore._place(relative, current, sections, reading_url) if current else {}
            figure = FIGURE.match(line.strip())
            if figure:
                caption = figure["caption"]
                number = re.match(r"Figure ([\w.]+)\s*[—-]\s*", caption)
                image = posixpath.normpath(posixpath.join(posixpath.dirname(relative), figure["path"]))
                figures.append({"number": number[1] if number else "", "caption": caption[number.end():] if number else caption,
                                "image": reading_url + image, "place": place})
                continue
            if i and explore.TABLE_RULE.match(line) and lines[i - 1].lstrip().startswith("|"):
                # Every table the book's numbers count; its caption, if any, follows the table.
                columns = [c for c in (_plain(c) for c in _cells(lines[i - 1])) if c]
                tables.append({"caption": "", "columns": columns, "place": place})
                continue
            table = TABLE_CAPTION.match(line)
            before = next((lines[j] for j in range(i - 1, -1, -1) if lines[j].strip()), "")
            if table and before.lstrip().startswith("|") and tables and not tables[-1]["caption"]:
                tables[-1]["caption"] = _plain(table["caption"])
    return {"figures": figures, "tables": tables}


def media(root: Path) -> dict[str, Any]:
    """The book's English videos and podcast episodes, with the edition each was made from."""
    path = root / "media.lock.json"
    if not path.is_file():
        return {}
    lock = json.loads(path.read_text(encoding="utf-8"))
    items = []
    for video in lock.get("videos") or []:
        if video.get("language", "en") != "en":
            continue
        files = video.get("files") or {}
        tag = TAG.search(files.get("mp4") or files.get("mp3") or "")
        items.append({"title": str(video.get("title", "")), "seconds": float(video.get("seconds") or 0),
                      "mp4": files.get("mp4", ""), "mp3": files.get("mp3", ""), "poster": files.get("poster", ""), "made_from": tag[1] if tag else ""})
    return {"items": items, "links": lock.get("links") or {}}


def chapters(sections: dict[str, dict[str, str]]) -> list[dict[str, str]]:
    """The book's chapters and appendices, in reading order, from its section index."""
    def order(number: str) -> tuple[int, int]:
        return (0, int(number)) if number.isdigit() else (1, ord(number[0]))
    return [{"number": n, "title": s["title"], "url": s["url"]}
            for n, s in sorted(sections.items(), key=lambda item: order(item[0]))
            if n.isdigit() or (len(n) == 1 and n.isalpha())]


def book_items(root: Path, sections: dict[str, dict[str, str]], reading_url: str) -> dict[str, Any]:
    return {"chapters": chapters(sections), "catalogue": catalogue(root, sections, reading_url), **figures_and_tables(root, sections, reading_url),
            "media": media(root)}


# --------------------------------------------------------------------------- page parts


def _where(book: dict[str, Any], places: list[dict[str, str]]) -> str:
    links = ", ".join(f'<a href="{escape(p["url"])}">{escape(p["number"])}</a>' for p in places if p.get("url"))
    return f"{escape(explore._short(book))} {links}".strip()


def _select(ident: str, label: str, options: list[str]) -> str:
    opts = "".join(f'<option value="{escape(o)}">{escape(o)}</option>' for o in options)
    return (f'<label for="{ident}" class="visually-hidden">{label}</label>'
            f'<select id="{ident}" class="form-select form-select-sm explore-filter"><option value="">{label}: all</option>{opts}</select> ')


FILTER = ("<script>(()=>{const f=[...document.querySelectorAll('.explore-filter')];const run=()=>{"
          "for(const r of document.querySelectorAll('[data-book]')){r.hidden=f.some(s=>s.value&&r.dataset[s.id.split('-')[1]]!==s.value)}};"
          "f.forEach(s=>s.addEventListener('change',run));const q=new URLSearchParams(location.hash.slice(1)||location.search);"
          "f.forEach(s=>{const v=q.get(s.id.split('-')[1]);if(v&&[...s.options].some(o=>o.value===v)){s.value=v}});run()})()</script>")
"""Each list can be opened narrowed, as ``figures.html#book=Data%20Governance`` (the Library map links so)."""


def _filtered(page: str, book: dict[str, Any]) -> str:
    return f"{page}#book={quote(explore._short(book))}"


def _anchor(book: dict[str, Any]) -> str:
    return "book-" + str(book.get("key") or book["slug"]).lower()


def _covering(books: list[dict[str, Any]], field: str) -> str:
    names = [explore._short(b) for b in books if b.get(field)]
    if not names:
        return "No handbook publishes them yet."
    if len(names) == len(books):
        return f"All {len(books)} handbooks are covered."
    listed = names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]
    return f"Covered so far: {listed}; the other {len(books) - len(names)} handbooks have none yet."


# --------------------------------------------------------------------------- pages


def tools_page(records: dict[str, Any], books: list[dict[str, Any]]) -> Page:
    products = records.get("products") or {}
    groups: dict[str, list[tuple[str, dict[str, Any]]]] = {}
    for key, record in sorted(products.items(), key=lambda item: str(item[1]["name"]).casefold()):
        groups.setdefault(str(record.get("category") or "other"), []).append((key, record))
    parts = [
        "The handbooks are product-agnostic. Where a section shows what the market offers, it names "
        "products in a dated table of examples, never as a recommendation. Each product named there is "
        "one record here, with its licence, its status and the date it was last checked, so a project "
        "that is archived or renamed shows in every table that names it. "
        + explore.coverage(books) + "\n\n"
    ]
    for category, entries in sorted(groups.items()):
        parts.append(f"\n## {category.replace('-', ' ').capitalize()} {{#{category}}}\n\n"
                     "| Product | Licence | Status | Last checked | Named in |\n| :--- | :--- | :--- | :--- | :--- |\n")
        for key, record in entries:
            cited = "; ".join(f"{explore._short(b)} " + ", ".join(f"[{p['number']}]({p['url']})" for p in places)
                              for b, places in explore._citing(books, "products", key))
            parts.append(f"| [{explore._md(record['name'])}]({record['url']}) | {explore._md(record.get('licence', ''))} | "
                         f"{explore._md(record.get('status', 'active'))} | {explore._md(record.get('reviewed', '')).replace('-', chr(0x2011))} | {cited} |\n")
    if not groups:
        parts.append("No product records yet.\n")
    return ("Tools", "Products named in the handbooks' dated market tables: examples, not recommendations.",
            "".join(parts), "library/products.yaml")


def patterns_page(books: list[dict[str, Any]]) -> Page:
    merged: dict[tuple[str, str], dict[str, Any]] = {}
    for book in books:
        for entry in book.get("catalogue") or []:
            item = merged.setdefault((entry["kind"], entry["name"].casefold()),
                                     {"kind": entry["kind"], "name": entry["name"], "summary": entry["summary"], "where": []})
            item["where"].append((book, entry))
    counts = {k: sum(1 for (kind, _) in merged if kind == k) for k in KINDS}
    shared = sum(1 for item in merged.values() if len({id(b) for b, _ in item["where"]}) > 1)
    rows = []
    for item in sorted(merged.values(), key=lambda i: (list(KINDS).index(i["kind"]), i["name"].casefold())):
        names = sorted({explore._short(b) for b, _ in item["where"]})
        where = "; ".join(_where(b, e["sections"]) if e["sections"] else
                          f'<a href="{escape(e["appendix"])}">{escape(explore._short(b))}</a>' for b, e in item["where"])
        rows.append(f'<tr data-book="{escape("|".join(names))}" data-kind="{item["kind"]}"><td>{escape(item["name"])}</td>'
                    f'<td>{KINDS[item["kind"]]}</td><td>{escape(item["summary"])}</td><td>{where}</td></tr>')
    names = sorted({explore._short(b) for b in books if b.get("catalogue")})
    table = (_select("filter-kind", "Kind", list(KINDS.values())) + _select("filter-book", "Handbook", names)
             + '<div class="table-responsive"><table class="table explore-table"><thead><tr><th>Name</th><th>Kind</th>'
             f'<th>In brief</th><th>Where</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>\n'
             + FILTER.replace("r.dataset[s.id.split('-')[1]]!==s.value",
                              "(s.id==='filter-book'?!r.dataset.book.split('|').includes(s.value):r.dataset.kind!==s.value.toLowerCase())"))
    body = (
        "Each handbook closes with catalogues that collect what its chapters teach in a reusable form. "
        "A **pattern** is a solution to a recurring problem that has worked in a known context, with known "
        "consequences. An **anti-pattern** is a course that looks reasonable at first and leads to the same "
        "trouble again and again; use it in reviews as a question (\"are we doing this?\"). A **decision** is "
        "a choice that comes back in every organization, with the options the cited section compares; it is "
        "the starting point of a decision record.\n\n"
        f"The catalogue appendices of the handbooks, joined: {counts['pattern']} patterns, "
        f"{counts['anti-pattern']} anti-patterns and {counts['decision']} recurring decisions, each linked "
        f"to the section that explains it. {shared} names appear in more than one book. "
        + _covering(books, "catalogue") + "\n\n```{=html}\n" + table + "\n```\n"
    )
    return ("Patterns and decisions", "Patterns, anti-patterns and recurring decisions from the handbooks' catalogues.",
            body, "")


GALLERY_STYLE = (
    "<style>.explore-gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(18rem,1fr));gap:1.25rem;margin-top:1rem}"
    ".explore-figure{margin:0}.explore-figure img{width:100%;aspect-ratio:16/9;object-fit:contain;"
    "border:1px solid rgba(127,127,127,.35);border-radius:8px;padding:.4rem}"
    ".explore-figure figcaption{font-size:.85rem;margin-top:.4rem;line-height:1.35}"
    ".explore-frame{position:relative}.explore-zoom{position:absolute;right:.5rem;bottom:.5rem;color:#0b3d3f;"
    "border:1px solid rgba(127,127,127,.4);border-radius:6px;background:rgba(255,255,255,.9);padding:.15rem .45rem;line-height:1}"
    ".explore-dialog{max-width:96vw;max-height:94vh;border:0;border-radius:10px;padding:1rem;background:var(--bs-body-bg);color:var(--bs-body-color)}"
    ".explore-dialog img{max-width:92vw;max-height:80vh;display:block;margin:auto}.explore-dialog p{white-space:pre-line;margin:.75rem 0 0}"
    ".explore-dialog::backdrop{background:rgba(0,0,0,.6)}.explore-close{float:right;border:0;background:none;font-size:1.2rem}"
    ".explore-where{display:block;opacity:.75}.explore-filter{display:inline-block;width:auto;margin:0 .5rem .75rem 0}</style>"
)


ZOOM = (
    '<dialog class="explore-dialog" aria-label="Figure"><form method="dialog"><button class="explore-close" aria-label="Close">'
    '<i class="bi bi-x-lg" aria-hidden="true"></i></button></form><img alt=""><p></p></dialog>'
    "<script>(()=>{const d=document.querySelector('.explore-dialog');document.addEventListener('click',e=>{"
    "const b=e.target.closest('.explore-zoom');if(!b)return;const f=b.closest('figure');const i=f.querySelector('img');"
    "d.querySelector('img').src=i.src;d.querySelector('img').alt=i.alt;d.querySelector('p').textContent="
    "f.querySelector('figcaption').innerText;d.showModal()});d.addEventListener('click',e=>{if(e.target===d)d.close()})})()</script>"
)


def figures_page(books: list[dict[str, Any]]) -> Page:
    cards = []
    for book in books:
        for figure in book.get("figures") or []:
            place = figure.get("place") or {}
            link = place.get("url") or book["reading_url"]
            cards.append(
                f'<figure class="explore-figure" data-book="{escape(explore._short(book))}"><div class="explore-frame"><a href="{escape(link)}">'
                f'<img src="{escape(figure["image"])}" alt="{escape(figure["caption"])}" loading="lazy" decoding="async"></a>'
                f'<button type="button" class="explore-zoom" aria-label="Enlarge figure {escape(figure["number"])}" title="Enlarge">'
                '<i class="bi bi-arrows-fullscreen" aria-hidden="true"></i></button></div>'
                f'<figcaption><strong>Figure {escape(figure["number"])}</strong> {escape(figure["caption"])}'
                f' <span class="explore-where">{escape(explore._short(book))}, {escape(place.get("number", ""))}</span></figcaption></figure>')
    names = [explore._short(b) for b in books if b.get("figures")]
    body = (
        f"{len(cards):,} numbered figures of the handbooks, each linked to the section it belongs to. Choose "
        "a handbook to narrow the gallery; the [tables](tables.qmd) have a list of their own. "
        + _covering(books, "figures") + "\n\n```{=html}\n" + GALLERY_STYLE + _select("filter-book", "Handbook", names)
        + f'<div class="explore-gallery">{"".join(cards)}</div>\n' + ZOOM + FILTER + "\n```\n"
    )
    return ("Figures and tables", "A gallery of the handbooks' figures, each linked to its section.", body, "")


def tables_page(books: list[dict[str, Any]]) -> Page:
    rows = []
    for book in books:
        for table in book.get("tables") or []:
            place = table.get("place") or {}
            where = f'<a href="{escape(place["url"])}">{escape(place.get("number") or place.get("title", ""))}</a>' if place.get("url") else ""
            name = (escape(table["caption"]) if table.get("caption") else
                    '<span class="explore-where">Columns: ' + escape(" · ".join(table.get("columns") or [])) + "</span>")
            rows.append(f'<tr data-book="{escape(explore._short(book))}"><td>{name}</td>'
                        f'<td>{escape(explore._short(book))}</td><td>{where}</td></tr>')
    names = [explore._short(b) for b in books if b.get("tables")]
    body = (
        f"{len(rows):,} tables of the handbooks, each linked to its section. A table without a caption is "
        "shown by its columns. "
        + _covering(books, "tables") + "\n\n```{=html}\n" + _select("filter-book", "Handbook", names)
        + '<div class="table-responsive"><table class="table explore-table"><thead><tr><th>Table</th><th>Handbook</th>'
        f'<th>Section</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>\n' + FILTER + "\n```\n"
    )
    return ("Tables", "Every table of the handbooks, linked to its section.", body, "")


def _minutes(seconds: float) -> str:
    return f"{round(seconds / 60)} min" if seconds >= 60 else f"{round(seconds)} s"


def _episode(title: str) -> str:
    """"X Handbook: chapter 1, Title" reads "Chapter 1, Title" under its book."""
    rest = title.split(": ", 1)[-1]
    return rest[:1].upper() + rest[1:]


EPISODE_STYLE = (
    "<style>.explore-episodes{display:grid;grid-template-columns:repeat(auto-fill,minmax(14rem,1fr));gap:1rem;margin:.5rem 0 1.5rem}"
    ".explore-episode{border:1px solid rgba(127,127,127,.3);border-radius:10px;overflow:hidden;background:var(--bs-body-bg)}"
    ".explore-episode .explore-poster{position:relative;display:block;width:100%;border:0;padding:0;background:#0b3d3f;aspect-ratio:16/9}"
    ".explore-poster img{width:100%;height:100%;object-fit:cover;display:block}"
    ".explore-poster .bi{position:absolute;inset:0;margin:auto;width:3rem;height:3rem;font-size:2rem;color:#fff;"
    "background:rgba(0,0,0,.45);border-radius:50%;display:flex;align-items:center;justify-content:center}"
    ".explore-episode-body{padding:.6rem .75rem .75rem;font-size:.9rem;line-height:1.35}"
    ".explore-episode-meta{display:flex;gap:.75rem;margin-top:.4rem;align-items:center;font-size:.85rem}"
    ".explore-episode-meta button{border:1px solid rgba(127,127,127,.4);border-radius:999px;background:none;padding:.1rem .6rem}"
    ".explore-dialog{max-width:96vw;border:0;border-radius:10px;padding:1rem;background:var(--bs-body-bg);color:var(--bs-body-color)}.explore-dialog video{max-width:90vw;max-height:78vh;display:block}"
    ".explore-dialog audio{width:min(36rem,86vw);display:block;margin-top:.5rem}.explore-dialog::backdrop{background:rgba(0,0,0,.6)}"
    ".explore-close{float:right;border:0;background:none;font-size:1.2rem}</style>"
)
PLAYER = (
    '<dialog class="explore-dialog explore-player" aria-label="Episode"><form method="dialog"><button class="explore-close" '
    'aria-label="Close"><i class="bi bi-x-lg" aria-hidden="true"></i></button></form><p class="explore-player-title"></p>'
    '<div class="explore-player-media"></div></dialog>'
    "<script>(()=>{const d=document.querySelector('.explore-player');const m=d.querySelector('.explore-player-media');"
    "document.addEventListener('click',e=>{const b=e.target.closest('[data-play]');if(!b)return;const kind=b.dataset.kind;"
    "const el=document.createElement(kind);el.controls=true;el.autoplay=true;el.preload='none';el.src=b.dataset.play;"
    "if(kind==='video'&&b.dataset.poster)el.poster=b.dataset.poster;m.replaceChildren(el);"
    "d.querySelector('.explore-player-title').textContent=b.dataset.title;d.showModal()});"
    "d.addEventListener('close',()=>m.replaceChildren())})()</script>"
)


def _episode_card(item: dict[str, Any]) -> str:
    title = escape(_episode(item["title"]))
    poster = f'<img src="{escape(item["poster"])}" alt="" loading="lazy" decoding="async" onerror="this.remove()">' if item.get("poster") else ""
    play = (f'<button type="button" class="explore-poster" data-play="{escape(item["mp4"])}" data-kind="video" '
            f'data-poster="{escape(item.get("poster", ""))}" data-title="{title}" aria-label="Play the video: {title}">'
            f'{poster}<i class="bi bi-play-fill" aria-hidden="true"></i></button>') if item.get("mp4") else ""
    listen = (f'<button type="button" data-play="{escape(item["mp3"])}" data-kind="audio" data-title="{title}">'
              '<i class="bi bi-headphones" aria-hidden="true"></i> Listen</button>') if item.get("mp3") else ""
    return (f'<article class="explore-episode">{play}<div class="explore-episode-body">{title}'
            f'<div class="explore-episode-meta"><span>{_minutes(item["seconds"])}</span>{listen}</div></div></article>')


def media_page(books: list[dict[str, Any]]) -> Page:
    from docsite.build import SERIES_ORDER

    with_media = sorted((b for b in books if (b.get("media") or {}).get("items")),
                        key=lambda b: (SERIES_ORDER.get(str((b.get("series") or {}).get("id", "")), 99),
                                       int((b.get("series") or {}).get("position") or 99)))
    rows, details = [], []
    for book in with_media:
        items = book["media"]["items"]
        links = book["media"].get("links") or {}
        made = sorted({i["made_from"] for i in items if i["made_from"]})
        podcast = " · ".join(f"[{name}]({url})" for name, url in (("Spotify", links.get("spotify")), ("Feed", links.get("feed"))) if url)
        rows.append(f"| [{explore._md(explore._short(book))}]({book['reading_url']}) | {sum(1 for i in items if i['mp4'])} | "
                    f"{sum(1 for i in items if i['mp3'])} | {_minutes(sum(i['seconds'] for i in items))} | "
                    f"{', '.join(made)} | {explore._md(book.get('edition', ''))} | {podcast} |\n")
        cards = "".join(_episode_card(i) for i in items)
        details.append(f"\n## {explore._md(explore._short(book))} {{#{_anchor(book)}}}\n\n```{{=html}}\n"
                       f'<div class="explore-episodes">{cards}</div>\n```\n')
    videos = sum(sum(1 for i in b["media"]["items"] if i["mp4"]) for b in with_media)
    audio = sum(sum(1 for i in b["media"]["items"] if i["mp3"]) for b in with_media)
    body = (
        f"{videos} narrated videos and {audio} audio episodes: one per chapter and an overview of each book, "
        "with the same narration as a podcast. *Made from* is the edition each was produced from; when it is "
        "older than the current edition, the chapter may have changed since. "
        + _covering(books, "media") + "\n\n"
        "| Handbook | Videos | Audio | Length | Made from | Current edition | Podcast |\n"
        "| :--- | ---: | ---: | ---: | :--- | :--- | :--- |\n" + "".join(rows)
        + "\n```{=html}\n" + EPISODE_STYLE + PLAYER + "\n```\n" + "".join(details)
    )
    return ("Videos and audio", "The handbooks' chapter videos and podcast episodes, with the edition they were made from.",
            body, "")


def map_page(books: list[dict[str, Any]]) -> Page:
    from docsite.build import SERIES_ORDER  # the shelves' order, kept in one place

    series: dict[str, list[dict[str, Any]]] = {}
    order: dict[str, int] = {}
    for book in sorted(books, key=lambda b: int((b.get("series") or {}).get("position") or 99)):
        info = book.get("series") or {}
        title = str(info.get("title") or "Other handbooks")
        series.setdefault(title, []).append(book)
        order[title] = SERIES_ORDER.get(str(info.get("id", "")), 99)
    parts = ["```{=html}\n<style>.explore-map table{width:100%}.explore-map th{font-size:.85rem;white-space:nowrap}"
             ".explore-map th:first-child,.explore-map td:first-child{width:30%;white-space:normal}"
             ".explore-map td{white-space:nowrap}.explore-map td:first-child a{white-space:normal}</style>\n```\n\n",
             "How the handbooks fit together: each series descends from the enterprise to the code, and "
             "every book has its worked cases, its numbers and its place in the shared records. "
             f"All {len(books)} handbooks of the catalog are shown. *Catalogue* counts the patterns, anti-patterns "
             "and decisions of the book's appendices. Each number opens its list, narrowed to the book; *Systematized* says whether the book already cites the "
             "library's shared records (terms, standards, sources, products) instead of keeping its own copies; the others join at their next edition.\n"]
    for title in sorted(series, key=lambda t: order[t]):
        parts.append(f"\n## {explore._md(title)}\n\n::: {{.explore-map}}\n\n| Handbook | Edition | Chapters | Figures | Tables | Videos | "
                     "Catalogue | Cases | Systematized |\n| :--- | :--- | ---: | ---: | ---: | ---: | ---: | :--- | :--- |\n")
        for book in series[title]:
            n = book.get("numbers") or {}
            def to(value: Any, page: str) -> str:
                return f"[{value}]({page})" if value else str(value or 0)
            cases = f"[{n.get('cases', 0)}]({book['case_site']})" if book.get("case_site") else str(n.get("cases", 0))
            parts.append(f"| [{explore._md(explore._short(book))}]({book['reading_url']}) | {explore._md(book.get('edition', ''))} | "
                         f"{to(n.get('chapters', 0), 'chapters.qmd#' + _anchor(book))} | {to(n.get('figures', 0), _filtered('figures.qmd', book))} | "
                         f"{to(n.get('tables', 0), _filtered('tables.qmd', book))} | {to(n.get('videos', 0), 'media.qmd#' + _anchor(book))} | "
                         f"{to(len(book.get('catalogue') or []), _filtered('patterns.qmd', book))} | {cases} | {'Yes' if book.get('library') else 'Not yet'} |\n")
        parts.append("\n:::\n")
    return ("Library map", "How the handbooks, their series, worked cases and shared records fit together.", "".join(parts), "")


def chapters_page(books: list[dict[str, Any]]) -> Page:
    from docsite.build import SERIES_ORDER

    ordered = sorted(books, key=lambda b: (SERIES_ORDER.get(str((b.get("series") or {}).get("id", "")), 99),
                                           int((b.get("series") or {}).get("position") or 99)))
    parts = [f"The chapters and appendices of the {len(books)} handbooks, read from each book's section index, "
             "so a renamed or added chapter shows here at the next release. " + _covering(books, "chapters") + "\n"]
    for book in ordered:
        entries = book.get("chapters") or []
        if not entries:
            continue
        parts.append(f"\n## {explore._md(explore._short(book))} {{#{_anchor(book)}}}\n\n")
        parts += [f"- [{explore._md(e['title'])}]({e['url']})\n" for e in entries]
    return ("Chapters", "Every chapter and appendix of the handbooks, linked to the reading site.", "".join(parts), "")


def pages(records: dict[str, Any], books: list[dict[str, Any]]) -> dict[str, Page]:
    return {
        "explore/tools.qmd": tools_page(records, books),
        "explore/patterns.qmd": patterns_page(books),
        "explore/figures.qmd": figures_page(books),
        "explore/tables.qmd": tables_page(books),
        "explore/media.qmd": media_page(books),
        "explore/map.qmd": map_page(books),
        "explore/chapters.qmd": chapters_page(books),
    }
