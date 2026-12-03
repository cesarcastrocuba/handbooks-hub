# Change 0136 — Usability audit: accessibility floor, navigation, offline HTML

Implementer: Claude. Reviewer: Codex (different agent). Branch `feat/0136-usability-audit`.
Owner decision `HUB-DEC-053` (2026-12-03).

Write set:

- `tools/src/handbook_toolkit/render_data/html/handbook.css`, `reading.css`, `reading-nav.js` and
  `search-palette.js`;
- `tools/src/handbook_toolkit/render_data/portal/portal.css`;
- `tools/src/handbook_toolkit/site_chrome.py`, `design.py` and `design/tokens.json`;
- `tools/scripts/visual_audit.py`;
- `tools/tests/test_site_chrome.py` and `test_visual_audit.py`;
- `docs/design.md`, `docs/decisions.md` and `CHANGELOG.md`;
- this record.

## Context

The Owner reviewed the published `v6.0.4` and `v0.6.3` reading sites and the portal and listed
several problems:

- the search text was oversized;
- the sidebar guide lines were unwanted;
- the hover in "In this chapter" was poor;
- the scrollbars were wide;
- every sidebar section stayed open;
- the phone and desktop chrome differed;
- the phone drawer links were framed;
- the Decision table showed a double closing line;
- search did not work in the downloaded HTML.

The Owner then asked for an exhaustive audit, because the template will also serve another project.

The coordinator ran axe-core 4.10.2 (WCAG 2.2 AA and best practice) and its own probes over the
live sites:

- 23 pages: the 9 portal pages, 10 Solutions Architecture pages and 4 sample pages;
- widths of 320, 390, 768, 1024 and 1440 px;
- light and dark themes;
- 161 runs in total.

The audit confirmed the Owner's points and found more:

- **Callout titles.** Contrast of 3.19 to 3.21:1 in light and 4.47:1 in dark. Quarto applies
  `opacity: 75%` to simple callout headers, so the token pairs, each checked at 4.5:1, rendered
  below the floor.
- **Section numbers.** Quarto's own grey gave 3.78:1.
- **Title-block labels.** Quarto's `opacity: .8` gave 3.54:1.
- **Pointer targets.** Below 24 px: the sidebar rows (16 px tall), the navbar tools (23×19), the
  phone title link (20 px), the heading anchors (15×15) and "Report an issue".
- **Small text.** Text from 10.9 to 11.5 px: the counts, the numbers, "CONTENTS", the track circles
  and the portal tags.
- **Phone menu.** Escape did not close the book's phone menu, and opening it left focus on the
  button.
- **Anchors on a phone.** An anchor jump left the heading under the 48 px phone bar.
- **Portal tables.** The Design page's tables scroll on a phone but were not keyboard-focusable.
- **Figures.** Figure images had no `alt`. axe reported the nine on Chapter 7; the Solutions
  Architecture manuscript has 131 figures and none sets `fig-alt`.
- **Offline HTML.** In the downloaded HTML, `fetch(search.json)` failed, and so did Quarto's ES
  module runtime (`quarto.js`), which browsers refuse from `file://`. Search and the table of
  contents levels were lost.
- **Long URLs.** In References, long URLs overflowed at 320 px.
- **Search matching.** Search matched inside words, so "adr" found "headroom".
- **Printing.** There was no print stylesheet for a browser print of a web page.
- **Phone drawer.** Long chapter titles ran past the edge of the drawer.

## Change

- **Contrast.**
  - Simple callout headers and title-block labels are back at full opacity.
  - Section numbers use `muted`.
  - The portal's "Hub owner approves" label mixes 20 % text into its accent.
- **Text floor.** New `text-min` metric (12 px); the sidebar counts and numbers, the guide heading,
  the track circles and the portal tags move to 12 px.
- **Targets.**
  - Sidebar rows and toggles are at least 24 px.
  - The navbar tools are 44 px with an overhang, so the navbar keeps its height.
  - The phone title link fills the bar's 44 px line.
  - The heading anchors and "Report an issue" are at least 24 px.
- **Navigation.**
  - Only the sidebar section that holds the current page is open; the cover opens the chapters
    (`site_chrome._collapse_section`).
  - No vertical guide lines in the book or portal sidebars.
  - Long titles wrap.
  - The phone drawer uses the canvas.
- **Phone menu.**
  - Opening moves focus to the current page's link.
  - Escape closes the menu and returns focus to the menu button, in the book and on the portal.
- **Drawer links.** Handbook Hub, Source and Downloads are plain accent links with a small
  Bootstrap icon, in two columns under the label; Source takes the GitHub icon.
- **Desktop icons.** The navbar's theme and search icons use the phone bar's 18 px line icons and
  its half-moon theme mark. The text links take the drawer's icons (`navbar_icons`).
- **One repository link** (`HUB-DEC-054`). The navbar's "Source" link carries the build-time star
  count ("★ N" from 10 stars) and replaces both the "★ Star" link and Quarto's "Source Code" GitHub
  icon. On the portal, "Source" points to the hub repository. Catalog cards merge "Source and
  issues" and "Star" the same way.
- **Library home.** `title-block-style: none` and a hero section: headline, lede, two actions,
  three facts from the catalog (`hero_facts`), and up to three catalog covers (`shelf`, decorative,
  `aria-hidden`). Three paths with 24 px line icons replace the illustrated doors. Guide cards
  have no thumbnails. Cards get a "Read handbook" button, a "Download" row and one link line
  (GitHub, Release, Manifest, Checksums). The cover kicker no longer breaks "ARCHITECTURE" (the
  12 px tag size of this change had pushed it past the cover width); phone-size cards hide it.
- **Library tools.** Author, search and sort render from `TOOLS_MIN_BOOKS` (6) listed books;
  `filter.js` works without them.
- **Sidebar marks.** Unread pages show no ring; read pages show a 14 px green check. Section counts
  are right-aligned in a 3ch column.
- **Chapter card.** The track and rail use `minmax(0, 1fr) minmax(250px, 1fr)`.
- **One header tone.** The desktop navbar takes the phone bar's surface tone instead of the canvas.
- **One tool order.** The phone bar shows theme, then search, as the desktop navbar does; search
  sits at the right edge on both.
- **Search palette.**
  - Input and result titles use the body size.
  - The magnifier is an SVG icon.
  - The focus ring is drawn once around the field.
  - Matches start at a word.
- **"In this chapter".** The hover underlines the title and rings its number; the row underline
  animation no longer applies. Both columns use the caption size.
- **Decision tables.** A table that closes a callout has no inner bottom padding, so the closing line
  is drawn once.
- **Diagrams in dark mode.** A raster figure in either theme keeps the canvas behind it, so the
  isolated reveal group cannot show black or white.
- **Scrollbars.** The side panels and the search results get a thin bar (muted thumb, over 3:1, with
  the gutter reserved). The page keeps the browser's own scrollbar.
- **Anchors.** On a phone, `scroll-padding-top` stops an anchor jump below the bar.
- **Offline.**
  - The build writes `search-index.js` next to `search.json`, and the palette loads it when the
    page is opened from `file:`.
  - The build bundles `quarto.js` and the modules it imports into `quarto-offline.js`, a classic
    script. A loader after the module tag runs it only on `file:`.
  - An unknown runtime shape makes the bundler skip rather than ship a broken bundle.
- **Figure alternatives.** An image in a captioned figure without `alt` gets its caption, without the
  "Figure n:" label.
- **Printing.** A browser print of a web page shows only the reading column.
- **References.** Long URLs wrap.
- **CI audit.** `visual_audit.py` gains checks `H1`–`H6`:
  - **H1:** contrast, using the real opacity and background stack;
  - **H2:** text at least 12 px;
  - **H3:** targets at least 24 px, exempting links inside a sentence;
  - **H4:** figure alternatives;
  - **H5:** drawer focus and Escape;
  - **H6:** an anchor jump lands below the phone bar.

  `--strict` fails on any of them.

The DOCX and PDF builders are unchanged. Word tables keep square corners (`HUB-DEC-053`).

## Evidence

| Command | Result |
| --- | --- |
| `edition_preview.py --repo handbook-sample-01` (local, this branch) | built; 18 HTML pages |
| `python -m handbook_toolkit.portal catalog/catalog.json --engine quarto` | built |
| `visual_audit.py capture --strict` (that sample site and portal) | exit 0; all 22 checks pass |
| same audit before the last fixes | `H1` (callout and title labels), `H2` (portal tags) and `H3` (anchors, phone title, "Report an issue") failed, as expected |
| `unittest test_site_chrome test_design_conformance test_visual_audit` | OK |
| `make check` | see the pull request |

Known gaps:

- The 131 Solutions Architecture figures get their caption as a fallback; written alternatives
  (`fig-alt`) are a book change.
- The heading-level jumps (`h2` to `h4`) on Solutions Architecture Document Control and on the
  sample title page are book content.
- SVG figures with their own light background stay light in dark mode, like a printed figure card.
