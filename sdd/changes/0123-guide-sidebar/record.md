# Change 0123 — Guide sidebar and phone bars on the portal help pages

Implementer: OpenCode. Reviewer and merger: a different agent. Branch
`feat/0123-guide-sidebar` from `origin/main` `8339ad9` (change `0121` merged). Write set:
`tools/src/handbook_toolkit/portal_quarto.py`,
`tools/src/handbook_toolkit/render_data/html/reading-nav.js`,
`tools/src/handbook_toolkit/render_data/html/reading.css`,
`tools/src/handbook_toolkit/design.py`, `tools/tests/test_portal.py`, `tools/scripts/portal_preview.py`, `docs/portal.md`,
`docs/design.md`, `docs/decisions.md`, `CHANGELOG.md` and this record.

## Context

The Owner asked, in Spanish, whether the sidebar would also work when reading the help sections
("Pero la barra lateral no funcionará a la hora de ver las secciones de ayuda?"). The eight portal
guide pages had no sidebar and no table of contents, only the navbar "Guides" menu. `HUB-DEC-050`
already records sidebar option A; its row gains one sentence for the guide pages rather than a new
decision. Change `0121` shipped the book rail and phone bars; this change reuses that script and
stylesheet instead of copying them. Change `0120` (content-only page transition) merged as `46b30a3`
while PR 196 was in CI; only `portal_quarto.py` conflicted, and the combined injection keeps
`search-palette`, `theme-transition`, `page-transition` and `reading-nav`.

Scope is the guide pages only: `how-it-works`, `create`, `agents`, `publishing`, `contribute`,
`stack`, `design` and `faq`. The library home and the catalog pages are unchanged.

## Change

- `portal_quarto.py` holds one `GUIDE_GROUPS` structure (and a flattened `GUIDE_ORDER`):
  "Get started" (How the platform works, Create your handbook, Work with AI agents), "Publish and
  contribute" (Publishing and withdrawal, Contribute to a handbook) and "Reference" (Under the hood,
  Design contract, Questions and answers). Each guide page receives the same structure as an inline
  `<script id="handbook-guide-data" type="application/json">`, so the script needs no fetch.
- `reading-nav.js` now handles two modes without forking the phone bars. A book page still enhances
  `#quarto-sidebar`; a guide page builds `<nav id="handbook-guide-sidebar">` from the data, with one
  callout mark and page count per group, the current page tinted with an accent inset bar, and its
  level-2 headings as sub-links with a scroll-spy. FAQ headings inside `.faq-anchor` sections are
  skipped, so only the topic titles appear, not every question. Guide mode adds no read rings,
  storage or progress line. It starts on `DOMContentLoaded`, after Quarto's anchors, and reuses a
  parent section id or a unique id so the Design page never gets a duplicate `#type-scale`.
- The page transition names only `#quarto-document-content`, so the guide rail and the phone bars
  stay still while the text area fades and slides; the integration test navigates guide to guide and
  asserts the rail does not move.
- The phone top and bottom bars are the `0121` ones: menu, title, palette search and theme in the
  top bar, and Back/`Next: <title>` in the fixed bottom bar following `GUIDE_ORDER`. The guide menu
  opens the rail offcanvas with a backdrop; Escape closes it. The portal navbar is hidden while the
  phone bar is active, like the book header.
- CSS keeps the book's dimensions in `READING_METRICS` and generalises the option-A selectors from
  `#quarto-sidebar.handbook-nav` to `.handbook-nav`, so book and guide rails share marks, counts,
  selection and link styles. A guide-only grid places a 240 px sticky rail beside the page; below
  768 px the rail becomes a fixed 280 px offcanvas. The portal hero and band layouts keep their
  width, and both schemes use the existing tokens.
- `docs/design.md` and `docs/portal.md` describe the guide rail; `CHANGELOG.md` has the Added entry;
  `HUB-DEC-050` gains the one-sentence extension.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/portal_quarto.py` | `GUIDE_GROUPS`/`GUIDE_ORDER`, inline guide data, `reading-nav.js` in the portal scripts. |
| `tools/src/handbook_toolkit/render_data/html/reading-nav.js` | Guide mode sharing the phone-bar code; FAQ topic filter. |
| `tools/src/handbook_toolkit/render_data/html/reading.css` | Shared `.handbook-nav` selectors and the guide rail/offcanvas styles. |
| `tools/src/handbook_toolkit/design.py` | `READING_METRICS` values for the rail. |
| `tools/tests/test_portal.py` | Sidebar groups/current/sections/scroll-spy, no book marks, absent on the library, FAQ topics, phone bars and guide order. |
| `tools/scripts/portal_preview.py` | Clicks the visible phone search control (or `#quarto-search` on desktop) so the preview parity step follows the new navigation. |
| `docs/portal.md`, `docs/design.md` | Describe the guide navigation. |
| `docs/decisions.md` | One sentence appended to `HUB-DEC-050`. |
| `CHANGELOG.md` | `[Unreleased]` Added entry. |
| `sdd/changes/0123-guide-sidebar/*.png` | Light and dark screenshots at 1280 and 390, plus the open phone rail. |

## Documentation and portal pages this change affects

The portal guide pages themselves gain the rail and phone bars; `docs/portal.md` and
`docs/design.md` describe them; `CHANGELOG.md` and `docs/decisions.md` record the change. The
library home, the catalog pages and the portal theme are unchanged.

## Commands run

All Python commands used a dedicated virtual environment (`python3 -m venv ...`,
`pip install -r requirements-dev.txt`, `pip install -e tools`, `playwright==1.60.0`), Python 3.12.

| # | Command | Result |
| --- | --- | --- |
| 1 | `python -m unittest test_portal.QuartoPortalTests.test_guide_sidebar_has_groups_current_sections_and_no_book_marks test_portal.QuartoPortalTests.test_guide_phone_bars_follow_the_guide_order -v` | `Ran 2 tests in 23.235s`, `OK` on the final code. |
| 1b | `python -m unittest test_portal.QuartoPortalTests.test_guide_pages_share_the_home_width_without_overflow test_portal.QuartoPortalTests.test_home_and_every_guide_page_share_the_pinned_library_width test_portal.QuartoPortalTests.test_stack_page_is_mobile_first_and_links_the_docs test_portal.QuartoPortalTests.test_browser_scale_targets_focus_and_uniform_scrollable_tables` | `Ran 4 tests in 46.592s`, `OK`; the pinned-width test now covers the library page and the guide pages are covered by the shared page-width test. |
| 2 | `python -m unittest test_reading_site.SidebarAndPhoneBrowserTests` after the shared refactor | `Ran 9 tests in 63.477s`, `OK`. |
| 3 | `make check PYTHON=<venv>/bin/python` | `Ran 767 tests in 1180.173s`, `OK`; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)`. |
| 4 | `make verify-full PYTHON=<venv>/bin/python` | `VERIFY (full): 7 check(s), 0 problem(s)`, exit 0; `documentation links: OK` and `documentation currency: OK`. |
| 5 | `python tools/scripts/portal_preview.py --catalog catalog/catalog.json --output /tmp/opencode/portal-preview-0123c` | exit 0; link, llms, edition, search, category, sorting, keyboard and mobile browser checks pass. The page-weight row reports `401417 → 2917537 bytes: FAIL` by design because the deployed default stays legacy until parity; that row does not fail the command. |
| 6 | `python -m unittest test_portal.QuartoPortalTests.test_content_only_page_transition_names_the_content test_portal.QuartoPortalTests.test_guide_sidebar_has_groups_current_sections_and_no_book_marks test_portal.QuartoPortalTests.test_guide_phone_bars_follow_the_guide_order -v` after merging `0120` | `Ran 3 tests in 27.833s`, `OK`; the transition names only the content, and the guide rail keeps its x position across a guide-to-guide navigation. |

Manual Playwright checks on the staged portal: group counts `3`, `2`, `3`; current item on every
guide; agents sections four with the first active and `One relay, three checks.` active after
scrolling; FAQ sections `Reading`, `Writing`, `Publishing`, `AI and formats`, `Licensing`; no sidebar
on `index.html`; no horizontal scroll at 320, 390 and 1280 px; phone `Next: Publishing and
withdrawal` on `agents`, Back on the same page; rail opens and Escape closes it.

## Evidence

- Branch `feat/0123-guide-sidebar` from `origin/main` `8339ad9`.
- Portal guide tests: 2 tests, `OK` (run 1 above); book sidebar regression: 9 tests, `OK` (run 2).
- Screenshots: `guide-1280-light.png`, `guide-1280-dark.png`, `guide-390-light.png`,
  `guide-390-dark.png`, `guide-sidebar-390-light.png`, `guide-sidebar-390-dark.png`, from the staged
  portal with the packaged scripts and the token light/dark body classes.
- Measurements: desktop rail 240 px plus 32 px gap inside a 1320 px grid, leaving a 988 px content
  column at 1280 and a 700 px column at 992; the home and library keep their pinned 1135 px column.
  Phone rail 280 px wide, `height: calc(100dvh - 50px)`; top bar 48 px, progress line 2 px, bottom
  bar 57 px. The stack journey keeps eight columns at 1280 (no clipped step text).
- `make check`: 767 tests, `OK`, `VERIFY: 5 check(s), 0 problem(s)` (run 3 above).
- `make verify-full`: `VERIFY (full): 7 check(s), 0 problem(s)` (run 4 above).
- `portal_preview.py`: exit 0, including the guide search at desktop and phone (run 5 above). The
  page-weight row intentionally reports the legacy default as FAIL.
- Content-only transition: 3 tests, `OK`; the guide rail has `viewTransitionName: none` and does not
  move between guides, and the phone bar has no transition name (run 6 above).

## Known gaps

- The phone guide bar hides the portal navbar, so the Library/Design links are not repeated in it;
  the rail and browser navigation remain. A later change can add a compact library link if the Owner
  wants it.
- No full book build was run; the book regression is the browser suite and CI.
- The `design_only` portal preview (a single generated Design page as `index.qmd`) has no guide rail;
  it is a preview surface, not a published guide.
