# Change 0097 — Reading-site tables on phones

Implementer: oc9 (OpenCode). Reviewer and merger: a different agent. Branch
`fix/0097-mobile-tables` from `main` `311df87`. Web only: no manuscript, PDF or Word edition change, no
version bump, tag or release, and no `STATUS.md` edit.

## Problem

On a phone, 188 of the 416 tables of the Solutions Architecture reading site (`v6.0.1`) are wider
than the 345 px content column at 390 px, and 292 at 360 px. The worst cases measured on the live
site in Chromium (390 × 844) were Table G.7 (5 columns, 607 px), 12.5 (542), 5.3 (539), 11.3 (532),
11.5 and 15.4 (518), 0.5 the RACI (9 columns, 508), 8.4 (505) and E.1 (496). The Owner asked for a
smaller table font on phones; unstriped tables remain an Owner preference and are untouched.

## Why each table is wider than the column

The only table rule for phones was `#quarto-document-content table { display: block; width: 100%;
overflow-x: auto; }` (`handbook.css`). The table cells carried:

- `font-size: var(--web-button-px)` (14 px) and `padding: 0.5rem 0.75rem` (8.8 px × 12 px); five
  columns therefore spent 120 px on horizontal padding alone.
- `table-layout: auto` (the initial value) and no `white-space: nowrap`, `min-width` or fixed
  `table-layout` anywhere in the toolkit stylesheet, so no rule forced a width.
- The percentages in the emitted `<col style="width: N%">` come from `table-layout.lua`. They are
  soft print weights: under `table-layout: auto` they distribute the available width but do not set
  a hard floor.
- The hard floor is the minimum content width of each column: the longest unbreakable token (a word
  or a code span) plus the cell padding. Because `display: block` leaves the internal table box at
  that minimum when it exceeds the block, every table wider than the column became a scroll
  container. G.7's 607 px were five minimum columns built from words such as "configuration",
  "misconfiguration" and "phishing-resistant".

So the width came from words that could not break plus the 12 px side padding, not from an authored
column width or a nowrap rule. A smaller font alone reduced that floor by only 7 %.

## Decision

Below the existing 600 px breakpoint (`book-metric-36`):

- Table text is 13 px from a new `web.table_phone_px` token (`tokens.json` and the design-token
  schema, which now rejects a value below 12.5 px). The desktop size (`--web-button-px`, 14 px) is
  untouched.
- Cell padding is `0.4rem 0.35rem` (6.4 px × 5.6 px), reusing the existing `book-metric-10` and
  `book-metric-34` values; the desktop padding is untouched.
- `overflow-wrap: anywhere` lowers each column's minimum to one character (with `hyphens: auto` as
  the nicer break where the browser has a hyphenation dictionary), so prose columns can shrink to
  the column.
- The emitted print column weights are left in place. They are percentages under
  `table-layout: auto` and do not set a floor; the measurement above showed that the floor is the
  longest unbreakable token, so no column width had to be removed. The change therefore uses no
  `!important` either, as `test_web_lists` requires.
- A cell floor of 4em (`book-metric-41`, 52 px at 13 px) keeps a column readable. Up to five
  columns fit the 345 px column; six or more keep the scroll.
- The new rules are scoped to `body:not(.portal-guide)`, so the portal's Design page keeps its
  released table preview; the shared phone rule (`display: block; overflow-x: auto`) still makes
  that preview a scroll container, as its browser test requires.
- The scroll fallback now shows a scroll-position shadow, in CSS only: the table paints two
  canvas-coloured cover gradients (`background-attachment: local`, so they scroll with the content)
  over two radial edge shadows (`scroll`, fixed to the viewport). On phones the body cells are
  transparent so the shadows show under the text; when the table fits, or when the reader reaches
  an end, the cover hides that edge's shadow. `overscroll-behavior-x: contain` and
  `scrollbar-width: thin` complete it.
- The scroll container keeps keyboard focus: `reading.css` adds the table to its `:focus-visible`
  ring selector, and browsers make an overflow container focusable. No `tabindex` was added: the
  built HTML must stay byte-identical (scope item 2), and adding it to every table would add
  hundreds of tab stops on desktop.

No table, caption or check in the PDF and DOCX pipelines reads these web rules.

## Measurement

Method: a Playwright script (Chromium) loaded every page of the deployed Solutions Architecture
sitemap (39 pages) and every page of a local build of the sample (`handbook-sample-01` `145f0cb`,
built with this toolkit and Quarto 1.11.9) at 360 and 390 px. For each `table` inside
`#quarto-document-content` it recorded `scrollWidth - clientWidth`, the computed font size and cell
padding. A table counts as overflowing when the difference is greater than 1 px.

| Book | Width | Tables | Overflow before | Overflow after |
| --- | --- | --- | --- | --- |
| Solutions Architecture `v6.0.1` | 360 | 416 | 292 | 1 |
| Solutions Architecture `v6.0.1` | 390 | 416 | 188 | 1 |
| Sample `145f0cb` (local build) | 360 | 33 | 28 | 0 |
| Sample `145f0cb` (local build) | 390 | 33 | 14 | 0 |

The named worst cases at 390 px:

| Table | Columns | Before | After |
| --- | --- | --- | --- |
| G.7 | 5 | 607 px | 343 px (fits) |
| 12.5 | 5 | 542 px | 343 px (fits) |
| 5.3 | 5 | 539 px | 343 px (fits) |
| 0.5 RACI | 9 | 508 px | 468 px (scrolls) |

The single remaining overflow in every run is Table 0.5, the RACI in
`front-matter/solutions-architect-role.html`: nine columns (Activity, SA, EA, SWA, PO, TL, SecA, SRE,
DPO) with a 4em floor are 468 px wide against 343 px at 390 and 313 px at 360. Nine columns cannot
be readable on a phone, so it keeps the scroll; the shadow shows the remaining edge and the table is
the keyboard-focusable scroll container. Every table font in the built site is 13 px; no page
overflows horizontally.

Before/after screenshots at 390 and 360 px are in `0097-shots/`: the "before" images are the live
site, the "after" images the same pages with the final generated stylesheets (the stylesheets the
local build of the Solutions Architecture book ships). `G.7-390-{before,after}.png`,
`12.5-390-{before,after}.png`, `5.3-390-{before,after}.png`, `0.5-390-{before,after}.png` (and the
360 px set). `0.5-390-after-end.png` shows the RACI scrolled to its last column: the right shadow is
gone and the left one appears.

### Desktop, PDF and Word are unchanged

- Only the `@media (max-width: 600px)` block of `handbook.css` changed; nothing above 600 px
  matches. The new token is web-only (`web.table_phone_px`), so no Typst or DOCX value reads it.
- A local build of the sample with the `main` toolkit and with this branch differs only in three
  CSS files (`design-tokens.css`, `handbook.css`, `reading.css`); every HTML page, manifest and
  script is byte-identical (`diff -rq`).
- `book.docx` and `book.pdf` of the two local sample builds are byte-identical:
  `de6b3ea9…cb5dec` (DOCX) and `653f70b6…33b2c8` (PDF), from the same commit and epoch.
- A full local build of the Solutions Architecture book with this toolkit (`6.0.1-preview`,
  `c8e594c`) passed, including its Word pagination and table-fit passes (410/416 page-sized tables
  kept together, the same value the print pipeline reported before this change).

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/render_data/html/handbook.css` | The phone block: 13 px font, tighter padding, wrapping and hyphenation, the cell floor, the scroll shadows and the focus-visible outline, scoped to the book reading site. |
| `tools/src/handbook_toolkit/render_data/html/reading.css` | The reading-site table joins the existing `:focus-visible` ring selector. |
| `tools/src/handbook_toolkit/design/tokens.json` | `web.table_phone_px: 13`. |
| `tools/src/handbook_toolkit/schemas/design-tokens.schema.json` | Requires `table_phone_px`, between 12.5 and 24 px. |
| `tools/src/handbook_toolkit/design.py` | `book-metric-41: 4em`, the phone cell floor; `book-metric-42: 14px`, the edge-shadow width. |
| `tools/tests/test_reading_site.py` | `PhoneTableBrowserTests`: a five-column table fits at 390 px with a font of at least 12.5 px; a nine-column table keeps the scroll and takes keyboard focus; at 1280 px the released table styles are unchanged. |
| `CHANGELOG.md` | `[Unreleased]` entry. |
| `sdd/changes/0097-mobile-tables/record.md` | This record. |

## Tests

`PhoneTableBrowserTests` builds a page from the generated design tokens, `book_layout_css()` and
`reading_css()`, exactly the stylesheets the reading site serves, and drives it in Chromium. It
asserts:

- at 390 px a five-column prose table has `scrollWidth == clientWidth`, the page itself does not
  overflow, the computed font is at least 12.5 px and the cells use `overflow-wrap: anywhere`, and
  the table carries the edge-shadow backgrounds;
- a nine-column table keeps `scrollWidth > clientWidth` and reaches `document.activeElement` with
  one Tab press;
- at 1280 px the table keeps the released desktop values: 14 px font, `display: table`,
  `overflow-x: hidden`, no shadow backgrounds, `8.8px 12px` header padding and the surface cell
  background.

The test skips when Playwright is not installed, like the existing portal browser tests, so `make
check` in the `checks` job and the browser jobs both behave as before.

## Commands and results

Run in the hub venv, Python 3.12, Quarto 1.11.9, Playwright 1.60 Chromium:

| Command | Result |
| --- | --- |
| `python -m unittest discover -s tools/tests -p 'test_design.py' -v` | 24 tests, OK |
| `python -m unittest discover -s tools/tests -p 'test_reading_site.py' -v` | 16 tests, OK |
| `handbook-toolkit build-book` for the sample, before and after the branch | both builds OK; HTML differs only in the three CSS files; DOCX and PDF SHA-256 equal |
| `handbook-toolkit build-book` for Solutions Architecture (`6.0.1-preview`, `c8e594c`) | OK; local site measures 1/416 overflowing tables at 360 and 390 px |
| `make check` | `Ran 689 tests in 1148.754s` — `OK`; `VERIFY: 5 check(s), 0 problem(s)`; `site-check: 1 page(s), 3 asset(s), all 200` |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` (documentation links and currency included) |

The known `NativeMotionBrowserTests` flake from change `0093` did not reproduce, so no rerun was
needed. An earlier `make check` before those fixes failed three contracts; they are fixed in the
delivered files and the final run above is clean: raw CSS dimensions in the new block (design
conformance), a `!important` on the column override (removed because the measurement showed the
percentages do not set a floor), and the portal's design-preview table (the new rules are now scoped
to the book reading site so the portal keeps its released table).

CI evidence of the final reviewed head: the code head is `128b689`; run `46259470600` passed all
eight jobs (`checks`, `publication-build`, the three `edition-preview` jobs, `quickstart`,
`template-install` and `wheel-install`). The documentation head `79fb2ce` also passed all eight jobs
in run `46261368113`.

## Known gaps

- The browser measurement and the new test are Chromium-only, like every existing reading-site
  browser test. Playwright's Linux Chromium has no hyphenation dictionary, so the screenshots show
  raw word breaks where a phone browser hyphenates.
- Fitting five prose columns in 345 px means columns of roughly 52 px of text; long words therefore
  break or hyphenate. That is the deliberate trade-off against 188 horizontal scrolls, and the
  Owner's suggested smaller font is used at its readable floor (13 px, not below 12.5 px).
- Keyboard focus of the scroll container relies on the browser treating an overflow element as
  focusable (current Chromium, Firefox and Safari do). Adding `tabindex` would change the built
  HTML, which this change must keep CSS-only.
- The edge shadow uses `color-mix()` (Chromium 111+, Safari 16.2+, Firefox 113+); older browsers
  still get the native scrollbar and the scroll container.
