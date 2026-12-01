# Change 0121 — Book sidebar (option A) and phone reading bars

Implementer: OpenCode. Reviewer and merger: a different agent. Branch
`feat/0121-sidebar-phone-bars` from `origin/main` `ea62d46`. Write set:
`tools/src/handbook_toolkit/render_data/html/reading-nav.js` (new),
`tools/src/handbook_toolkit/render_data/html/reading.css`,
`tools/src/handbook_toolkit/design.py`, `tools/src/handbook_toolkit/render_resources.py`,
`tools/src/handbook_toolkit/build_staging.py`, `tools/tests/test_reading_site.py`,
`tools/tests/test_build.py`, `tools/tests/test_render_resources.py`, `docs/design.md`,
`docs/decisions.md`, `CHANGELOG.md` and this record.

## Context

The Owner reviewed the reading-site sketches and chose sidebar option A, the content-only "Fade and
slide" page transition, the chapter header and the phone bars (`HUB-DEC-050`, quote "1. transición
con deslizamiento 2. opción a 3. 4 y 5 con los cambios"). This change implements the sidebar and the
phone bars; changes `0120` (transition) and `0122` (chapter header) implement the other two and
reference the same decision. Changes `0118` (theme reveal) and `0119` (search palette, PR 191) were
in flight in the same `render_data/html` area; this change keeps its script in a new file and its CSS
in a delimited section, and reuses Quarto's controls so it does not duplicate them.

## Change

Part 1, book sidebar option A (`reading-nav.js`, only when the page has the book `nav-sidebar` body
class; the portal sidebar is untouched):

- Each top-level `_quarto.yml` section keeps its real structure and gets a callout-palette mark in
  token order (`note`, `tip`, `warning`, `important`, `review`) and a count: a plain count for front
  matter, `read/total` for chapters and a letter range for appendices (letters come from Quarto's
  chapter numbers, with a positional A–Z fallback). Section lists get the sketch's indented rule.
- Chapter and appendix numbers use the monospace face before the title. The current page gets a tint,
  accent text and a 3 px inset accent bar. A ring on the right marks every page and fills green when
  read.
- A page is read when the reader reaches 90% of its height. Read paths are stored in `localStorage`
  under `handbook-read:<site path>`, every access is wrapped in `try`/`catch`, and nothing leaves the
  browser. Without storage the sidebar renders with empty rings and no errors from this script.
- A `Progress n / total` line with a thin green bar closes the sidebar. Visual counts and marks carry
  `visually-hidden` text, and Quarto's collapse buttons and keyboard behaviour are unchanged.

Part 2, phone bars at 768 px and below:

- A fixed top bar reuses Quarto's own `.quarto-btn-toggle`, `.quarto-search-button` and
  `.quarto-color-scheme-toggle` (moved, not cloned), with the current page title in an ellipsis span.
  The theme control gets a drawn half-circle because Quarto only paints its icon inside its navbar
  and sidebar containers.
- A 2 px fixed reading-progress line follows the page scroll; the body and the offcanvas sidebar
  clear both bars, and safe-area insets apply.
- A fixed bottom bar links Back and `Next: <title>` from Quarto's `.page-navigation`, with 44 px
  targets. It hides while scrolling down and returns on scroll up or at the end.
- The original Quarto header and page navigation are hidden only while the phone bar class is on
  `<html>`; desktop is unchanged. The bottom-bar transition sits inside
  `prefers-reduced-motion: no-preference`.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/render_data/html/reading-nav.js` | New sidebar and phone-bar script. |
| `tools/src/handbook_toolkit/render_data/html/reading.css` | Delimited sidebar and phone-bar section, all sizes through `READING_METRICS`. |
| `tools/src/handbook_toolkit/design.py` | `READING_METRICS` values for the new styles. |
| `tools/src/handbook_toolkit/render_resources.py` | Stages `reading-nav.js` in the wheel and build workspace. |
| `tools/src/handbook_toolkit/build_staging.py` | Injects the script as `handbook-reading-nav` after the body. |
| `tools/tests/test_reading_site.py` | Five Playwright tests: marks/counts/current, read persistence, blocked storage, phone bars at 320/390/768, desktop unchanged. |
| `tools/tests/test_build.py`, `tools/tests/test_render_resources.py` | Accept and require the new script. |
| `docs/design.md` | New "Book navigation and phone bars" section. |
| `docs/decisions.md` | `HUB-DEC-050` covering changes `0120`, `0121` and `0122`. |
| `CHANGELOG.md` | `[Unreleased]` Added entry. |
| `sdd/changes/0121-sidebar-phone-bars/*.png` | Light and dark screenshots at 1280 and 390, plus the open phone sidebar. |

`docs/portal.md` is not edited: it describes the portal, not the book reading site. `STATUS.md` is
not edited: this is unreleased toolkit work and changes no released version or catalog entry.

## Documentation and portal pages this change affects

`docs/design.md` gains the rules; `CHANGELOG.md` records the feature; `docs/decisions.md` records
`HUB-DEC-050`. The portal pages do not describe the book sidebar or phone bars, so none changes.

## Commands run

All Python commands used a dedicated virtual environment (`python3 -m venv ...`,
`pip install -r requirements-dev.txt`, `pip install -e tools`, `playwright==1.60.0`), Python 3.12.

| # | Command | Result |
| --- | --- | --- |
| 1 | `python -m unittest test_reading_site.SidebarAndPhoneBrowserTests -v` | `Ran 5 tests in 60.968s`, `OK`. |
| 2 | `python -m unittest test_reading_site test_design_conformance test_render_resources` | `Ran 44 tests in 184.386s`, `OK`. |
| 3 | `make check PYTHON=<venv>/bin/python` | `Ran 750 tests in 2089.032s`, `OK`; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)`. |
| 4 | `python -m unittest test_reading_site.SidebarAndPhoneBrowserTests test_design_conformance` after the final two-line tweak (90% of the scrollable range; sidebar bottom padding) | `Ran 19 tests in 61.969s`, `OK`. |
| 5 | `make verify-full PYTHON=<venv>/bin/python` | `VERIFY (full): 7 check(s), 0 problem(s)`, exit 0; `documentation links: OK` and `documentation currency: OK`. |

Manual Playwright checks during development, from the same fixture: sections/counts `2`, `0/3`,
`A–B`; scrolling to the end made `1/3` and `1 / 9` and persisted after reload; 320, 390 and 768 px
had `scrollWidth == innerWidth`; the bottom bar hid at `scrollY=300` and returned at the top and the
end; the offcanvas sidebar opened at `top: 50px` with height `794px` in an 844 px viewport; the theme
button changed the Quarto scheme; the search button opened Quarto's search.

## Evidence

- Branch `feat/0121-sidebar-phone-bars` from `origin/main` `ea62d46` (template 1.10.3, toolkit
  `0.17.1`, change `0116` merged).
- Five browser tests and 44 focused tests pass (runs 1 and 2 above).
- `make check`: 750 tests, `OK`, `VERIFY: 5 check(s), 0 problem(s)` (run 3 above). This run started
  before the final tweak: the read threshold is 90% of the scrollable range and the offcanvas
  sidebar clears the bottom bar. The focused browser and conformance tests re-ran after it (run 4).
- `make verify-full`: `VERIFY (full): 7 check(s), 0 problem(s)`, exit 0 (run 5 above).
- Screenshots: `sidebar-1280-light.png`, `sidebar-1280-dark.png`, `phone-390-light.png`,
  `phone-390-dark.png`, `phone-sidebar-390-light.png`, `phone-sidebar-390-dark.png`.
- Measurements: top bar 48 px plus safe area; progress line 2 px; bottom bar 57 px including padding;
  sidebar offcanvas `top: 50px`, height `794px` at 390×844.

## Known gaps

- No full book build: the instruction allows at most one and prefers the CI edition preview. The
  screenshots come from a temporary book fixture rendered with the packaged theme and script, not
  from a released book edition.
- Changes `0118` and `0119` had not merged when the branch was prepared; `0119` owns
  `test_reading_site.py`, `build_staging.py`, `render_resources.py` and `reading.css`, so `main` must
  be merged and the tests re-run before handoff if either lands first. The phone search button calls
  Quarto's own search control, so it opens the `0119` palette once merged.
- The sidebar progress and read marks count pages in the sidebar; a page reachable only from the
  page navigation but absent from the sidebar would not be counted.
