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
reference the same decision. Change `0118` (theme reveal, PR 192) merged as `cc70843` while PR 193 was in CI; change `0119`
(search palette, PR 191) merged as `597399f` during the review. `origin/main` was merged and the
shared injection list keeps all four scripts (`table-scrollers`, `search-palette`,
`theme-transition`, `reading-nav`). The phone search button now opens the `0119` palette when its
script is present and falls back to Quarto search otherwise. This change keeps its script in a new
file and its CSS in a delimited section, and reuses Quarto's controls so it does not duplicate them.

## Change

Part 1, book sidebar option A (`reading-nav.js`, only when the page has the book `nav-sidebar` body
class; the portal sidebar is untouched):

- Each top-level `_quarto.yml` section keeps its real structure and gets a callout-palette mark in
  token order (`note`, `tip`, `warning`, `important`, `review`) and a count: a plain count for front
  matter, `read/total` for chapters and a letter range for appendices (letters come from Quarto's
  appendix numbers, with a positional A–Z fallback). Section lists get the sketch's indented rule.
- Chapter and appendix numbers use the monospace face before the title and numeric chapters are
  zero-padded to two digits (`01`, `02`, as the sketch shows). The current page gets a tint, accent
  text and a 3 px inset accent bar. A ring on the right marks every page and fills green when read.
- A page is read when the reader has scrolled 90% of the scrollable range, and a page that already
  fits the viewport is marked on load. Read paths are stored in `localStorage` under
  `handbook-read:<site path>`, every access is wrapped in `try`/`catch`, and nothing leaves the
  browser. A direct load of `/` is normalised to `/index.html` so the index link carries the mark.
  Without storage the sidebar renders with empty rings and no errors from this script.
- A `Progress n / total` line with a thin green bar closes the sidebar. Visual counts and marks carry
  `visually-hidden` text, and Quarto's collapse buttons and keyboard behaviour are unchanged.

Part 2, phone bars at 768 px and below:

- A fixed top bar reuses Quarto's own `.quarto-btn-toggle`, `.quarto-search-button` and
  `.quarto-color-scheme-toggle` (moved, not cloned), with the current page title in an ellipsis span.
  Search requests the `0119` palette when `handbook-search-palette` is present, by activating
  Quarto's `#quarto-search` opener that the palette listens for, and falls back to Quarto search.
  The theme control gets a drawn half-circle because Quarto only paints its icon inside its navbar
  and sidebar containers.
- A 2 px fixed reading-progress line follows the page scroll; the body and the offcanvas sidebar
  clear both bars, and safe-area insets apply.
- A fixed bottom bar links Back and `Next: <title>` from Quarto's `.page-navigation`, with 44 px
  targets and the chapter number removed from the title. It hides while scrolling down and returns
  on scroll up or at the end; while hidden it is `inert` and `aria-hidden`, so its links leave the
  tab order.
- The original Quarto header and page navigation are hidden only while the phone bar class is on
  `<html>`; desktop is unchanged. The bottom-bar transition sits inside
  `prefers-reduced-motion: no-preference`.

## Review findings

The oc8 review of `794b75a` requested changes; all were addressed before handoff: `origin/main`
merged (including `0118` and `0119`); the fixture uses a real `appendices:` section and the screenshots were retaken; the built
page asserts `id="handbook-reading-nav"`; the moved theme toggle has a switching-fixture test; short
pages are marked on load; `docs/design.md` keeps the 2026-12-01 date; numeric chapter numbers are
zero-padded; the hidden bottom bar is `inert`; the next title drops its number; the docs say 90% of
the scrollable range; the tests reuse `support.serve_directory`; one no-preference case checks the
bar transition; and a direct `/` load marks the index link.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/render_data/html/reading-nav.js` | New sidebar and phone-bar script. |
| `tools/src/handbook_toolkit/render_data/html/reading.css` | Delimited sidebar and phone-bar section, all sizes through `READING_METRICS`. |
| `tools/src/handbook_toolkit/design.py` | `READING_METRICS` values for the new styles. |
| `tools/src/handbook_toolkit/render_resources.py` | Stages `reading-nav.js` in the wheel and build workspace. |
| `tools/src/handbook_toolkit/build_staging.py` | Injects the script as `handbook-reading-nav` after the body. |
| `tools/tests/test_reading_site.py` | Nine Playwright tests: marks/counts/real appendices/zero padding/current, read persistence, short page, root URL, blocked storage, phone bars at 320/390/768 with inert, moved theme toggle, phone search opening the `0119` palette, desktop unchanged. |
| `tools/tests/test_build.py`, `tools/tests/test_render_resources.py` | Accept and assert the new script in the built book and the packaged resources. |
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
| 1 | `python -m unittest test_reading_site.SidebarAndPhoneBrowserTests` on the final code | `Ran 9 tests in 36.343s`, `OK`. |
| 2 | `make check PYTHON=<venv>/bin/python` on the merged tree and final code | `Ran 760 tests in 1995.708s`, `OK`; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)`. |
| 3 | `make verify-full PYTHON=<venv>/bin/python` | `VERIFY (full): 7 check(s), 0 problem(s)`, exit 0; `documentation links: OK` and `documentation currency: OK`. |
| 4 | `git merge origin/main` after PR 192 (`0118`) and PR 191 (`0119`) merged | Merged `cc70843` and `597399f`; conflicts in `CHANGELOG.md`, `build_staging.py`, `render_resources.py`, `test_build.py` (and `test_render_resources.py` for `0118`), resolved by keeping all four scripts: `table-scrollers`, `search-palette`, `theme-transition`, `reading-nav`. |
| 5 | `python -m unittest test_search_palette` on the merged tree | `Ran 2 tests in 15.838s`, `OK`; the phone search test alone ran in 54.422 s. |


Manual Playwright checks during development, from the same fixture: sections/counts `2`, `0/3`,
`A–C`; scrolling to the end made `1/3` and `1 / 10` and persisted after reload; 320, 390 and 768 px
had `scrollWidth == innerWidth`; the bottom bar hid at `scrollY=300`, became `inert`, and returned at
the top and the end; the offcanvas sidebar opened at `top: 50px` with height `794px` in an 844 px
viewport; the moved theme button switched the body to `quarto-dark`; the phone search button
opened the `0119` palette with its input focused and Escape closed it.

## Evidence

- Branch `feat/0121-sidebar-phone-bars` from `origin/main` `ea62d46` (template 1.10.3, toolkit
  `0.17.1`, change `0116` merged).
- Nine browser tests pass on the final code (run 1 above).
- `make check`: 760 tests, `OK`, `VERIFY: 5 check(s), 0 problem(s)` (run 2 above).
- `make verify-full`: `VERIFY (full): 7 check(s), 0 problem(s)`, exit 0 (run 3 above).
- `origin/main` `cc70843` (PR 192, change `0118`) merged; the combined tree keeps both scripts and
  passes the focused tests (runs 4 and 5 above).
- Screenshots: `sidebar-1280-light.png`, `sidebar-1280-dark.png`, `phone-390-light.png`,
  `phone-390-dark.png`, `phone-sidebar-390-light.png`, `phone-sidebar-390-dark.png`. They come from
  a book fixture with real `appendices:` (`A`, `B`, `C`) and the packaged light/dark token classes;
  the theme-switch assertion uses a separate fixture with `darkly` as the dark theme, because two
  identical `cosmo` themes do not change the body class.
- Measurements: top bar 48 px plus safe area; progress line 2 px; bottom bar 57 px including padding;
  sidebar offcanvas `top: 50px`, height `794px` at 390×844.

## Known gaps

- No full book build: the instruction allows at most one and prefers the CI edition preview. The
  screenshots come from a temporary book fixture rendered with the packaged theme and script, not
  from a released book edition.
- `0118` (`cc70843`) and `0119` (`597399f`) are absorbed; all four scripts are injected. The phone
  search button opens the `0119` palette when its script is present and falls back to Quarto search.
- The sidebar progress and read marks count pages in the sidebar; a page reachable only from the
  page navigation but absent from the sidebar would not be counted.
