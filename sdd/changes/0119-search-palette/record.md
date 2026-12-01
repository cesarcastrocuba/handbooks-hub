# Change 0119 — Search as a command palette

Implementer: oc9 (OpenCode). Reviewer and merger: a different agent. Branch
`feat/0119-search-palette` from `main` `ea62d46`. Reading-site and portal web change; no manuscript,
PDF, Word or Markdown payload change, no version bump, tag or release, and no `STATUS.md` edit.

## Context

The Owner asked for search like the reference site (reference only): `Ctrl`/`Cmd`+`K` and `/` open a
centred palette, results are grouped by kind with a header and count, matches are highlighted, each
result shows its title, where it lives and a one-line excerpt, and the footer shows the key hints and
total. It must work by keyboard, in both themes and on a phone.

## What Quarto 1.11.9 provides

The local Quarto schema (`/opt/quarto/share/schema/definitions.yml`) and
`share/projects/website/search/quarto-search.js` were read before deciding:

- `search` accepts `type: overlay|textbox`, `limit`, `collapse-after`, `show-item-context` and
  `keyboard-shortcut`; the shortcut list accepts single characters only.
- The autocomplete groups results by **document**, not by kind, and renders a single list with a
  "matching documents" header.
- `search.json` carries `objectID`, `href`, `title`, `section`, `text` and, for books, `crumbs`.
  Figures, tables, glossary entries and page fragments are not separate records in this index.

The palette therefore keeps Quarto's `search.json` as the only index and its `?q=` page-highlight
mechanism, sets the Quarto options (`type: overlay`, `limit: 50`, `collapse-after: 0`,
`show-item-context: parent`, no single-key shortcut) and adds a small shared panel that groups the
same records by kind and provides the requested keyboard, focus, footer and phone behaviour. The
Quarto autocomplete panel is not shown; no second index or search engine is added.

## Grouping

| Site | Group | Source |
| --- | --- | --- |
| Book | `Chapters and appendices` | Search records without a `#` fragment (chapter, appendix, front/back matter) |
| Book | `Sections` | Records with a `#` fragment and a `section` heading |
| Portal | `Pages` | Records without a `section` |
| Portal | `Sections` | Records with a `section` (Design sections and FAQ questions) |

Figures, tables and glossary entries are not grouped because Quarto 1.11.9 does not emit them as
search records; the record states this rather than inventing a group.

## Change

- `template/book/publishing/_quarto.yml`: `book.search` is the overlay configuration above.
- `tools/src/handbook_toolkit/build_staging.py`: every book gets the same search options unless it
  explicitly disables search, and the palette script is added after the body.
- `tools/src/handbook_toolkit/portal_quarto.py`: the portal website gets the same search options and
  the inline palette script.
- `tools/src/handbook_toolkit/render_resources.py`: `html/search-palette.js` is a packaged resource,
  so the reading site and the wheel include it.
- `render_data/html/search-palette.js`: fetches `search.json`, ranks by title/section/text, groups by
  kind, highlights the query in title, context and excerpt, appends `?q=` to links, and implements
  `Ctrl`/`Cmd`+`K`, `/`, arrows, Home/End, Enter, Esc, Tab focus trap and focus restoration.
- `render_data/html/handbook.css`: the shared palette surface, group headers, results, highlight,
  footer, both-theme tokens, visible focus and the 600 px full-screen layout.
- `docs/design.md` and `docs/portal.md`: the palette, grouping and phone behaviour.
- `CHANGELOG.md`: `[Unreleased]` `Added` entry.

## Tests

- `test_search_palette.py` builds a real Quarto book with the packaged CSS and script and asserts in
  Chromium, Firefox and WebKit that `Ctrl+K` opens the palette, "alpha" produces
  `Chapters and appendices` and `Sections` groups with marks and non-empty title/context/excerpt,
  Escape closes, and Enter navigates with `?q=alpha`. A 390 px dark run asserts the full-screen
  dialog, the input at the top and no page overflow.
- `test_portal.py::...::test_search_palette_groups_highlights_and_traps_focus` repeats the portal
  flow in Chromium (the only engine installed before the portal test file runs in `publication-build`),
  checks the `Sections`/`Pages` groups and total, arrow movement, Escape focus restoration and Enter
  navigation, and at 390 px in both themes checks the full-screen dialog, no overflow and the active
  title/excerpt and mark contrast (≥ 4.5:1).
- `test_build.py` keeps the packaged `handbook-search-palette` script id in its allow-list and
  asserts the built page contains the overlay search configuration and the script.
- `test_design_conformance.py` passes with the new CSS (tokens only, no raw dimensions or colours).

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/render_data/html/search-palette.js` | Palette script over `search.json`. |
| `tools/src/handbook_toolkit/render_data/html/handbook.css` | Shared palette styles and phone layout. |
| `tools/src/handbook_toolkit/design.py` | Three palette metrics (46 rem, 70 vh, 100 dvh). |
| `tools/src/handbook_toolkit/build_staging.py` | Book search options and script include. |
| `tools/src/handbook_toolkit/portal_quarto.py` | Portal search options and script include. |
| `tools/src/handbook_toolkit/render_resources.py` | Package and stage the script. |
| `template/book/publishing/_quarto.yml` | Template search options. |
| `tools/tests/test_search_palette.py` | Book asset and three-engine browser tests. |
| `tools/tests/test_portal.py` | Portal three-engine browser test. |
| `tools/tests/test_build.py` | Script id and overlay-config assertions. |
| `.github/workflows/ci.yml` | Runs the three-engine search palette test after the browsers install. |
| `tools/scripts/portal_preview.py` | The edition preview opens the palette input instead of Quarto's autocomplete input. |
| `docs/design.md`, `docs/portal.md` | Palette documentation. |
| `CHANGELOG.md` | `[Unreleased]` entry. |
| `sdd/changes/0119-search-palette/*.png` | Screenshots. |

## Commands and results

Run in the worktree venv (`.venv`, Python 3.12.3, editable `tools`, Playwright 1.60.0, Chromium,
Firefox and WebKit, Quarto 1.11.9).

| Command | Result |
| --- | --- |
| `python -m unittest test_search_palette test_portal.QuartoPortalTests.test_search_palette_groups_highlights_and_traps_focus` | 3 tests, `OK` (76.428 s) after the review fixes |
| `python -m unittest test_build` | 35 tests, `OK` (554.719 s) |
| `python -m unittest test_design_conformance test_search_palette` | 16 tests, `OK` (21.054 s) |
| `make check` | `Ran 748 tests in 2245.043s`, `OK`; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)` (review-fix head) |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` |

No full book build was run; `edition-preview` covers the books.

## Screenshots

Viewport captures with the palette open after searching `format`, at 1280 and 390 px in light and
dark: `search-1280-light.png`, `search-1280-dark.png`, `search-390-light.png`,
`search-390-dark.png`. The 390 px dialog fills the 390 × 844 viewport; the input is at the top; the
page reports `scrollWidth` 390.

## Review follow-up (PR 191)

- **Major 1 — keys handled twice.** `onPaletteKey` is attached only to the palette root; the input
  no longer has its own listener. The handler ignores arrows and Enter unless the input is the
  target, so Enter on the close button still closes. The portal test now asserts that one
  `ArrowDown` selects exactly the second result, one `ArrowUp` returns to the first, and `Tab`
  moves from the input to the close button (Shift+Tab returns).
- **Minor 2 — repeated HTML parsing.** `loadIndex` normalises title, section, text and crumbs once
  into `paletteTitle`, `paletteSection`, `paletteText` and `paletteCrumbs`; scoring, excerpts,
  grouping and sorting read those cached strings, so a keystroke no longer re-parses every record.
- **Minor 3 — Home/End caret.** Plain `Home`/`End` now keep their text-input caret behaviour; the
  result list uses `Ctrl`/`Cmd`+`Home`/`End`. The portal test asserts Home and End move the caret
  to 0 and 6 without changing the active result.

## Merge with change 0118

`origin/main` at `cc70843` (change 0118, theme transition) was merged on top of the review fixes.
Both features are kept: `search-palette.js` and `theme-transition.js` are both resource names, both
are injected after the body in books and portal, both CI steps run, and the changelog and design
entries sit side by side. The palette and theme browser tests pass together (4 tests, `OK`, 82.096 s),
and `make check` reports 751 tests, `OK` (2381.917 s). The known `NativeMotionBrowserTests` flake
reproduced once in the first run and passed on rerun.

## CI evidence

The final CI run is recorded in the pull request. The task asked not to push CI-evidence-only
commits after the pull request is open, so this record does not add a later commit for it.

## Known gaps

- Figures, tables and glossary entries are not search records in Quarto 1.11.9, so they cannot be a
  group without a second index.
- The panel replaces Quarto's autocomplete panel but not its index or `?q=` page highlighting; the
  Quarto search button and both shortcuts route to the palette.
- The focus trap covers the input and close button; results are reached with the arrow keys, as in
  the reference palette, not with Tab.
- Ranking is a simple title/section/text token score, not Fuse's fuzzy score; a query must match every
  token. `limit` is 50.
- The portal browser test runs in Chromium; the book palette test runs in Chromium, Firefox and
  WebKit. The `publication-build` workflow runs the book test after installing all three browsers.
  No separate Safari hardware was used.
