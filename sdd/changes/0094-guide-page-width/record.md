# Change 0094 — Portal guide pages as wide as the home page

Implementer: oc7 (OpenCode). Reviewer and merger: a different agent. Branch
`fix/0094-guide-page-width` from `main` `f61c31d`. Web only: no manuscript, PDF or Word edition
changes, no version bump, tag or release, and no `STATUS.md` edit.

## Problem

Measured on the live portal at 1280 and 1600 px, the home page `main` was 1135 px wide because
`index.qmd` sets `page-layout: full`, while `how-it-works`, `create`, `publishing`, `contribute`,
`faq` and `design` had no `page-layout` in their front matter, so Quarto rendered them as
`page-layout-article`: `main` was 805 px wide and centred. At 992 px the home page was 947 px and
the guide pages 617 px. The Owner asked for the guide pages to use the same width as the home page.

## Decision

- Every packaged portal page (`how-it-works.qmd`, `create.qmd`, `publishing.qmd`, `contribute.qmd`,
  `faq.qmd`, `design.qmd`) declares `page-layout: full` and carries the body class `portal-guide`.
  The pages are then the same `main.content.column-page` as the library, with the same left and
  right edges.
- `faq` and `design` also set `toc: false`. With a right-hand contents sidebar Quarto kept `main`
  at 897.5 px even under `page-layout: full`; the full width costs the per-page contents sidebar on
  those two pages. The FAQ replaces it with a two-column Q&A flow from 992 px, so the page remains
  scannable; the guide pages never had a sidebar because their headings live in a raw HTML block.
- Readability: `.portal-guide #quarto-document-content > p` (except `.actions` and button
  paragraphs) is capped at the canonical `--measure` (68ch, `type.body.measure_ch`). Blocks keep the
  full column: edition strip, feature grid, owner grid, pipeline, file tree, cards, tables,
  callouts, code, buttons and action rows. The lead kept its own `max-width` declaration, but that
  rule never applied because the shared `handbook.css` `#quarto-document-content p` rule has higher
  specificity; the new id-scoped rule replaces it.
- The eight-feature grid is an explicit four-column grid from 992 px (two columns above the phone
  breakpoint) instead of `auto-fit`: at 1135 px `auto-fit` produced six columns and left the last
  two cards alone in a half-empty row. At tablet widths five-card strips use three columns and the
  four owner cards use two, so the last row stays populated; a four-step pipeline already fits four.
- The legacy rollback engine (`build_portal(..., engine='legacy')`) renders one single-page catalog
  with the guides as sections; it has no separate guide pages and no Quarto page layout, so there is
  nothing to widen there. It is unchanged on purpose; its phone-width overflow was already fixed by
  change `0093`.

## Measurement (Chromium, `document.querySelector('main').getBoundingClientRect().width`)

Before (`main` article layout) and after (full layout), local build of `catalog/catalog.json` with
Quarto 1.11.9:

| Page | 992 before | 992 after | 1280 before | 1280 after | 1600 before | 1600 after |
| --- | --- | --- | --- | --- | --- | --- |
| `index` (reference) | 947 | 947 | 1135 | 1135 | 1135 | 1135 |
| `how-it-works` | 617 | 947 | 805 | 1135 | 805 | 1135 |
| `create` | 617 | 947 | 805 | 1135 | 805 | 1135 |
| `publishing` | 617 | 947 | 805 | 1135 | 805 | 1135 |
| `contribute` | 617 | 947 | 805 | 1135 | 805 | 1135 |
| `faq` | 617 | 947 | 805 | 1135 | 805 | 1135 |
| `design` | 617 | 947 | 805 | 1135 | 805 | 1135 |

Left and right edges after the change: 22.5/969.5 at 992 px, 72.5/1207.5 at 1280 px and
232.5/1367.5 at 1600 px, equal to `index`. At 320 and 390 px `document.documentElement.scrollWidth`
equals the viewport on every page; the button rows keep a 10 px gap and 44 px targets, and the FAQ
is one column.

Light and dark themes were inspected at 1280 px; both use the same grid and measure.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/render_data/portal/how-it-works.qmd` | `page-layout: full`, `body-classes: portal-guide`. |
| `tools/src/handbook_toolkit/render_data/portal/create.qmd` | Same. |
| `tools/src/handbook_toolkit/render_data/portal/publishing.qmd` | Same. |
| `tools/src/handbook_toolkit/render_data/portal/contribute.qmd` | Same. |
| `tools/src/handbook_toolkit/render_data/portal/faq.qmd` | Full layout, `toc: false`, two-column Q&A markup (`.faq-grid` / `.faq-item`). |
| `tools/src/handbook_toolkit/render_data/portal/design.qmd` | Full layout, `toc: false`, `portal-guide`. |
| `tools/src/handbook_toolkit/render_data/portal/portal.css` | Prose measure, four-column feature grid, tablet strip columns, FAQ columns. |
| `tools/src/handbook_toolkit/design.py` | `PORTAL_METRICS`: `wide` = 992 px; unused `feature-min` removed. |
| `tools/tests/test_portal.py` | `test_guide_pages_share_the_home_width_without_overflow`. |
| `docs/portal.md`, `docs/design.md` | The guide and design pages use the library column with the body measure on prose. |
| `CHANGELOG.md` | `[Unreleased]` entry. |

## Tests

`test_portal.QuartoPortalTests.test_guide_pages_share_the_home_width_without_overflow` builds the
portal once, then in Chromium compares each page in `portal_quarto.PAGES` (`how-it-works`, `create`,
`publishing`, `contribute`, `faq`) with `index.html`: at 1280 px `main` widths must differ by at
most 1 px, and at 320, 390 and 1280 px `document.documentElement.scrollWidth` must not exceed the
viewport. The existing browser tests still cover the 10 px button gap, the 44 px targets and the
navbar height.

## Commands and results

Run in the hub venv (`source …/hubvenv/bin/activate`, `pip install -e tools`), Python 3.12,
Quarto 1.11.9, Chromium from Playwright:

| Command | Result |
| --- | --- |
| `python -m unittest discover -s tools/tests -p 'test_portal.py' -v` | 33 tests, OK |
| `python -m unittest discover -s tools/tests -p 'test_design.py' -v` | 24 tests, OK |
| `make check` | `Ran 682 tests in 1500.446s` — `OK`; `VERIFY: 5 check(s), 0 problem(s)`; `site-check: 1 page(s), 3 asset(s), all 200` |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` (documentation links and currency included) |

## Known gaps

- `faq` and `design` lose their per-page contents sidebar; the full library width is not possible
  with Quarto's right-hand TOC column at 1280 px. The FAQ keeps a two-column, scannable flow.
- The legacy rollback engine has no separate guide pages, so the same width does not apply; see
  the decision above.
- The layout is proven in Chromium only, as the existing portal browser tests are.

## Screenshots

`/tmp/claude-1001/-home-ubuntu-github-handbooks-hub/7b4fb8a3-4711-43a8-8238-6b2394596453/scratchpad/0094-shots/`
holds `before/<page>-1280.png` and `after/<page>-1280.png` for `how-it-works`, `create`,
`publishing`, `contribute`, `faq` and `design`, plus `after/<page>-1280-dark.png`.
