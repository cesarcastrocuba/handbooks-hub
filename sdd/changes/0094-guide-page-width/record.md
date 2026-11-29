# Change 0094 — Portal guide pages as wide as the home page

Implementer: oc7 (OpenCode). Reviewer and merger: a different agent. Branch
`fix/0094-guide-page-width` from `main` `f61c31d`. Web only: no manuscript, PDF or Word edition
changes, no version bump, tag or release, and no `STATUS.md` edit.

## Review follow-up (oc8, PR 160)

- **Major:** the first revision made `.feature-grid` two columns below 992 px globally, which
  reflowed the home page's "What the platform does" cards at 601–991 px even though `index.html`
  stayed byte-identical. Every new grid rule is now scoped to `.portal-guide`, the home grid keeps
  its base `auto-fit`, and `test_home_feature_grid_keeps_the_base_columns` pins the base first-row
  counts (1/3/4/4/4 at 600/768/900/991/1280 px).
- **Minor 1:** FAQ answers are nested in `section.level2`, so the direct-child measure rule missed
  them below 992 px (807 px at 900 px). They are now capped at `var(--measure)` at every width.
- **Minor 2:** the first revision wrapped each Q&A in a fenced div. When that div is the first
  block after the title, Quarto's search indexer emits entries with an empty `section`, so the
  question titles disappeared. The questions are now plain level-2 sections inside one
  `.faq-grid` wrapper, preceded by a one-line lead; `search.json` has one titled entry per question
  with its own answer, and `test_faq_search_index_keeps_one_titled_entry_per_question` pins it.
- **Optional:** the Design page keeps the full width and gains a compact in-page navigation
  (`.guide-nav`) to its eight sections, instead of Quarto's contents sidebar.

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
  those two pages. The FAQ replaces it with a two-column Q&A flow from 992 px and the Design page
  gains a compact `.guide-nav` to its eight sections; the other guide pages never had a sidebar
  because their headings live in a raw HTML block.
- Readability: `.portal-guide #quarto-document-content > p` (except `.actions` and button
  paragraphs) is capped at the canonical `--measure` (68ch, `type.body.measure_ch`). Blocks keep the
  full column: edition strip, feature grid, owner grid, pipeline, file tree, cards, tables,
  callouts, code, buttons and action rows. The lead kept its own `max-width` declaration, but that
  rule never applied because the shared `handbook.css` `#quarto-document-content p` rule has higher
  specificity; the new id-scoped rule replaces it.
- The eight-feature grid on the guide pages is an explicit four-column grid from 992 px (two
  columns above the phone breakpoint) instead of `auto-fit`: at 1135 px `auto-fit` produced six
  columns and left the last two cards alone in a half-empty row. At tablet widths five-card strips
  use three columns and the four owner cards use two, so the last row stays populated; a four-step
  pipeline already fits four. Every new grid rule is scoped to `.portal-guide`, so the home page's
  `.feature-grid` keeps its base `auto-fit` and renders as on `f61c31d`.
- The FAQ answers are capped at `var(--measure)` at every width, and the page opens with a one-line
  lead. Each question stays a plain level-2 section inside the `.faq-grid` wrapper, so Quarto's
  search index keeps one entry per question with the question as its section title and its own
  answer text; the first block after the title must not be the wrapper, or the indexer emits empty
  section titles.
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
| `tools/src/handbook_toolkit/render_data/portal/faq.qmd` | Full layout, `toc: false`, lead, two-column `.faq-grid` with one level-2 section per question. |
| `tools/src/handbook_toolkit/render_data/portal/design.qmd` | Full layout, `toc: false`, `portal-guide`, compact `.guide-nav`. |
| `tools/src/handbook_toolkit/render_data/portal/portal.css` | Guide-scoped prose measure, feature grid, tablet strip columns, FAQ columns and answers, `.guide-nav`. |
| `tools/src/handbook_toolkit/design.py` | `PORTAL_METRICS`: `wide` = 992 px. |
| `tools/tests/test_portal.py` | Width test, home feature-grid test and FAQ search-index test. |
| `docs/portal.md`, `docs/design.md` | The guide and design pages use the library column with the body measure on prose. |
| `CHANGELOG.md` | `[Unreleased]` entry. |

## Tests

`test_portal.QuartoPortalTests.test_guide_pages_share_the_home_width_without_overflow` builds the
portal once, then in Chromium compares each page in `portal_quarto.PAGES` (`how-it-works`, `create`,
`publishing`, `contribute`, `faq`) with `index.html`: at 1280 px `main` widths must differ by at
most 1 px, and at 320, 390 and 1280 px `document.documentElement.scrollWidth` must not exceed the
viewport. `test_home_feature_grid_keeps_the_base_columns` pins the home page's first row of
`.feature-grid` to the base counts (1 at 600, 3 at 768, 4 at 900/991/1280), so a guide rule cannot
reflow the home page again. `test_faq_search_index_keeps_one_titled_entry_per_question` asserts that
the built `search.json` has one `faq.html#` entry per question, with the question as `section` and
its own answer as `text`. The existing browser tests still cover the 10 px button gap, the 44 px
targets and the navbar height.

## Commands and results

Run in the hub venv (`source …/hubvenv/bin/activate`, `pip install -e tools`), Python 3.12,
Quarto 1.11.9, Chromium from Playwright:

| Command | Result |
| --- | --- |
| `python -m unittest discover -s tools/tests -p 'test_portal.py' -v` | 35 tests, OK |
| `python -m unittest discover -s tools/tests -p 'test_design.py' -v` | 24 tests, OK |
| `make check` | `Ran 684 tests in 2591.211s` — `OK`; `VERIFY: 5 check(s), 0 problem(s)`; `site-check: 1 page(s), 3 asset(s), all 200` |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` (documentation links and currency included) |

The first `make check` run hit the known intermittent `NativeMotionBrowserTests` failure documented
in change `0093` (`'static' != 'relative'` plus a Playwright 30 s timeout in the same class); the
file then ran green (15 tests, OK) and the full suite passed on the next run. This change does not
touch `render_data/html/` or the reading site.

## Known gaps

- `faq` and `design` lose their per-page contents sidebar; the full library width is not possible
  with Quarto's right-hand TOC column at 1280 px. The FAQ keeps a two-column, scannable flow and the
  Design page a compact in-page navigation.
- The legacy rollback engine has no separate guide pages, so the same width does not apply; see
  the decision above.
- The layout is proven in Chromium only, as the existing portal browser tests are.

## Screenshots

`/tmp/claude-1001/-home-ubuntu-github-handbooks-hub/7b4fb8a3-4711-43a8-8238-6b2394596453/scratchpad/0094-shots/`
holds `before/<page>-1280.png` and `after/<page>-1280.png` for `how-it-works`, `create`,
`publishing`, `contribute`, `faq` and `design`, plus `after/<page>-1280-dark.png`.
