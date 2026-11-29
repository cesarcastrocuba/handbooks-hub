# Change 0097 — Reading-site tables on phones

Implementer: oc9 (OpenCode). Reviewers: oc8 and oc7 (OpenCode). Branch `fix/0097-mobile-tables` from
`main` `311df87`. Web only: no manuscript, PDF or Word edition change, no version bump, tag or
release, and no `STATUS.md` edit.

## Review follow-up (oc7, delta review of PR 163 at `fb46b59`)

- **Minor 2 — `surface` rows (HUB-DEC-042).** The float wrapper of a table is now the phone scroll
  container, not the table, and the edge shadows are painted above the table as sticky strips. Body
  cells keep `background: var(--surface)` in light and dark, so the Owner's decision applies on
  phones without an exception. The computed cell colour and the shadow positions are verified below
  and asserted by the browser test.
- **Minor 1 — the PR body.** The Change and Evidence sections are rewritten to this head.
- **Optional 1 — 13 px.** Kept as the readability choice; the record now states what 12.5 px would
  fit and names the eight near-misses.
- **Optional 2 — the new token.** `web.table_phone_px` is recorded as an additive requirement of the
  packaged token document. Under `HUB-DEC-014` that document is a toolkit resource, not a book
  descriptor a book pins, so no schema bump or migration note is needed.
- **Optional 3/4/5.** The record cites the final head and its run; the break detector looks tables up
  by index instead of `nth-of-type`; the two long words that still split are in the known gaps.

## Problem

On a phone, 188 of the 416 tables of the Solutions Architecture reading site (`v6.0.1`) were wider
than the 345 px content column at 390 px, and 292 at 360 px. Worst cases measured on the live site in
Chromium: Table G.7 (5 columns, 607 px), 12.5 (542), 5.3 (539), 11.3 (532), 11.5 and 15.4 (518),
0.5 the RACI (9 columns, 508), 8.4 (505) and E.1 (496). The Owner asked for fewer scrolling tables;
unstriped tables remain an Owner preference and are untouched.

## Why each table was wider than the column

The only table rule for phones was `#quarto-document-content table { display: block; width: 100%;
overflow-x: auto; }`. The table cells carried:

- `font-size: var(--web-button-px)` (14 px) and `padding: 0.5rem 0.75rem` (8.8 px × 12 px);
- `table-layout: auto` (the initial value), no `white-space: nowrap`, `min-width` or fixed
  `table-layout` anywhere in the toolkit stylesheet;
- percentages in the emitted `<col style="width: N%">` from `table-layout.lua`, which are soft print
  weights under `table-layout: auto`.

The floor was each column's minimum content width: its longest unbreakable token plus the cell
padding. `display: block` left the internal table box at that minimum when it exceeded the block, so
every table wider than the column became a scroll container. An intermediate version lowered that
floor to one character with `overflow-wrap: anywhere`; oc8 rejected it because it split headers and
short words. This version keeps the min-content and lets such tables scroll.

## Decision

Below the existing 600 px breakpoint (`book-metric-36`), scoped to the book reading site
(`body:not(.portal-guide)`):

- Table text is 13 px from the new `web.table_phone_px` token (`tokens.json`; the schema rejects a
  value below 12.5 px). The desktop size stays 14 px. Cell padding is `0.4rem 0.2rem` (6.4 px ×
  3.2 px).
- `td` uses `overflow-wrap: break-word` and `hyphens: auto`: a word breaks only when it cannot fit a
  line, and hyphenates where the browser has a dictionary. `th` uses `overflow-wrap: normal`, so a
  header never breaks and the table grows instead.
- Every cell has a `5.25em` floor (`book-metric-41`). Under the site's border-box sizing that is
  68.25 px total, about 62 px of text at 13 px, enough for a normal word. A table with six or more
  columns (`:has(tr > :nth-child(6))`) gives its first column 7em (`book-metric-43`).
- **Surface rows.** A captioned table float's wrapper (`div[aria-describedby]` with a table child)
  is a one-cell grid and the phone scroll container; the table stays `display: table` and the body
  rows keep the `surface` fill required by `HUB-DEC-042`. The table itself remains the scroller only
  where no float wrapper exists (a table in a callout body or a bare table).
- **Edge shadows.** The wrapper paints two 14 px sticky strips above the table, one per edge. Their
  opacity follows the wrapper's scroll position through a CSS scroll timeline
  (`animation-timeline: scroll(nearest inline)`): the right strip is visible at the start and fades
  out at the last pixel, the left strip fades in after the first pixel. No JavaScript, and no
  `!important`.
- `overscroll-behavior-x: contain`, a thin scrollbar and a `:focus-visible` ring on the wrapper
  complete the phone treatment. The portal guide pages keep their released preview

No table, caption or check in the PDF and DOCX pipelines reads these web rules. The new token is
additive: `web.table_phone_px` joins the required list of the packaged `design-tokens.schema.json`
at schema `1.0`. That document is a toolkit resource, not a book descriptor that a book pins
(`HUB-DEC-014`), and the packaged tokens are the only document validated through it, so no schema
bump or migration note applies.

## Measurement

Method: a Playwright (Chromium) script loaded every page of the deployed Solutions Architecture
sitemap (39 pages, 416 tables) and every page of the deployed sample (`v0.6.0`, 33 tables) at 360 and
390 px, before and with the final generated stylesheets. For each table it recorded the overflow of
its scroll container (`scrollWidth - clientWidth`, overflow when greater than 1 px: the wrapper in a
float, the table elsewhere).

For mid-word breaks it walked every text node in every `td` and `th`, matched runs of letters, and
built a `Range` over each run of up to 12 letters. A word counts as broken when the range's client
rects have more than one distinct `top`, i.e. its letters paint on more than one line box. Matching
letter runs only (not hyphens) means a break at an existing hyphen in a compound such as
"event-driven" is not a mid-word break. Ranges do not cross inline element boundaries, so runs inside
a link are measured on their own.

| Book | Width | Tables | Overflow before | Overflow after | Short-word breaks before | After |
| --- | --- | --- | --- | --- | --- | --- |
| Solutions Architecture `v6.0.1` | 360 | 416 | 292 | 61 | 3 | 0 |
| Solutions Architecture `v6.0.1` | 390 | 416 | 188 | 28 | 3 | 0 |
| Sample `v0.6.0` | 360 | 33 | 28 | 1 | 0 | 0 |
| Sample `v0.6.0` | 390 | 33 | 14 | 0 | 0 | 0 |

The three base breaks are real and pre-existing: "Chapter" in Table 8.3 and "Appendix" twice in
Table 0.2 both split in the released build. The head has none.

The named worst cases at 390 px:

| Table | Columns | Before | After |
| --- | --- | --- | --- |
| G.7 | 5 | 607 px | 496 px (scrolls) |
| 12.5 | 5 | 542 px | 436 px (scrolls) |
| 5.3 | 5 | 539 px | 430 px (scrolls) |
| 11.3 | 4 | 532 px | 431 px (scrolls) |
| 0.5 RACI | 9 | 508 px | 637 px (scrolls) |

All words and headers in those tables are whole; the scroll reveals the remaining columns.

The 28 remaining tables at 390 px are 21 four-column, 6 five-column and the 9-column RACI. Their
longest unbreakable words per column add up to more than 343 px at 13 px: for example 11.3 carries
identifiers such as `PAYMENT_PENDING`, and G.7's columns need "misconfiguration", "authentication"
and "phishing-resistant" to stay whole. Breaking them is what the review rejects, so they keep the
scroll with the edge shadows. At 360 px the same tables plus seven three-column tables scroll (61 in
total), because their words need more than the 315 px column.

A five-column table of normal-length words still fits at 390 px: 5 × 5.25em = 341.25 px inside the
343 px column. At 360 px it scrolls, which the test asserts as expected.

**Why 13 px and not 12.5 px.** At 12.5 px (the schema minimum) 20 of the 416 tables would scroll at
390 px instead of 28. The eight that the extra 0.5 px costs are near misses: 17.11 (4 px over),
17.1 (5), 6.2 (7), 0.1 (9), 12.12 (10), 16.1 (11), 18.4 (13) and 16.8 (14). The table text stays at
13 px because the smaller size buys eight tables at the price of the Owner's readability request.

### Surface fill and shadows (HUB-DEC-042)

At 360 and 390 px, in light and dark, on the live pages of G.7 and the RACI and in the browser test:

| Scheme | `tbody td` computed background | `::before` / `::after` at start | At the end |
| --- | --- | --- | --- |
| light | `rgb(255, 253, 248)` (`surface`) | `0` / `1` | `1` / `0` |
| dark | `rgb(28, 37, 38)` (`surface`) | `0` / `1` | `1` / `0` |

The wrapper scrolls by 153 px (G.7) and 294 px (RACI) at 390 px and by 183/324 px at 360, so the
shadow strips track a real scroll position. `0.5-390-after-mid.png` shows both edges shaded while
scrolled, `0.5-390-after-end.png` only the left one.

Before/after screenshots at 390 and 360 px are in `0097-shots/`: the "before" images are the live
site, the "after" images the same pages with the final generated stylesheets.
`G.7-390-{before,after}.png`, `12.5-390-{before,after}.png`, `5.3-390-{before,after}.png`,
`0.5-390-{before,after}.png` (and the 360 px set), plus the RACI mid and end shots.

### Desktop, PDF and Word are unchanged

- Only the `@media (max-width: 600px)` block of `handbook.css` changed. Nothing above 600 px
  matches; the new token is web-only, so no Typst or DOCX value reads it.
- The byte-identity claim is kept to the sample. In the compared CI artifacts the sample HTML tree
  is byte-identical apart from `design-tokens.css`, `handbook.css` and `reading.css`. The Solutions
  Architecture pages also differ only in those files in the artifacts compared here, but an earlier
  comparison by the reviewer found regenerated Bootstrap theme hashes, so this record makes no
  identity claim for that book. At 768 and 1280 px its computed table and page styles are identical
  (font 14 px, `display: table`, `overflow-x: hidden`, no shadow, `8.8px 12px` header padding,
  surface cells).
- PDF and DOCX are byte-identical between the base and head CI artifacts in both books, confirmed by
  the SHA-256 values below (recomputed from the downloaded artifacts, not copied):
  sample `book.pdf` `aedf1adb67c3f0799022988ec98cf91cdc3b1f1fdd56bc2eaa07a92307499bd4`,
  `book.docx` `1105f257d9ef4699f194df651a49de48298416936aa9112d7bc6b3fc0971587b`;
  Solutions Architecture `book.pdf`
  `b59b09d948442b2a99b80282f72cf8964f3af0daaa23b87d876bbe7913611ea1`, `book.docx`
  `9bb29165dd4a3d24fd5816b0f7c32ad9a08fd3d26f37194752c1ae9e75d28bba`. They come from the base run
  `46241926479` and the head run `46294552290`, whose four values are the same.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/render_data/html/handbook.css` | The phone block: 13 px font, tighter padding, `break-word` and hyphenation on cells, no break in headers, the cell floor, the 7em first column, the float wrapper as the scroll container with surface cells and scroll-driven sticky edge shadows, scoped to the book site. |
| `tools/src/handbook_toolkit/render_data/html/reading.css` | The table and the float scroll wrapper join the existing `:focus-visible` ring selector. |
| `tools/src/handbook_toolkit/design/tokens.json` | `web.table_phone_px: 13`. |
| `tools/src/handbook_toolkit/schemas/design-tokens.schema.json` | Requires `table_phone_px`, between 12.5 and 24 px. |
| `tools/src/handbook_toolkit/design.py` | `book-metric-41: 5.25em` (cell floor), `book-metric-42: 14px` (shadow strip), `book-metric-43: 7em` (wide-table first column). |
| `tools/tests/test_reading_site.py` | `PhoneTableBrowserTests`: surface rows in light and dark at 360/390, whole words, the wrapper's scroll and shadow opacities at start/mid/end, the 7em first column, keyboard focus and 768/1280 parity. |
| `.github/workflows/ci.yml` | `publication-build` runs `PhoneTableBrowserTests` in a dedicated required step. |
| `CHANGELOG.md` | `[Unreleased]` entry. |
| `sdd/changes/0097-mobile-tables/record.md` | This record. |

## Tests

`PhoneTableBrowserTests` builds a page from the generated design tokens, `book_layout_css()` and
`reading_css()`, exactly the stylesheets the reading site serves, with float wrappers like the
reading site's, and drives it in Chromium:

- at 390 and 360 px, in light and dark, every fixture table has a 13 px font, `td` uses
  `overflow-wrap: break-word`, `th` uses `overflow-wrap: normal`, no cell or header word of up to 12
  letters paints on two line boxes, body cells compute to the `surface` colour of the scheme, header
  cells keep the accent fill, and the page itself does not overflow;
- a five-column table of normal-length words fits at 390 px, the prose five-column table scrolls in
  its wrapper (`display: grid`, `overflow-x: auto`);
- the wide table's wrapper scrolls, the sticky strips are 0/1 at the start, 1/1 in the middle and
  1/0 at the end, and two Tab presses focus the wrapper with a solid focus ring;
- at 768 and 1280 px the table keeps the released values: 14 px font, `display: table`,
  `overflow-x: hidden`, no shadow background, `8.8px 12px` header padding, the surface cell
  background and a block wrapper.

The `overflow-wrap: anywhere` policy produced 131 short-word breaks at 390 px in the same
measurement (172 at 360 px), so the break assertions fail on it; the base stylesheet fails the
short-word fit at 390 px.

## Commands and results

Run in the hub venv, Python 3.12, Quarto 1.11.9, Playwright 1.60 Chromium:

| Command | Result |
| --- | --- |
| `python -m unittest test_reading_site.PhoneTableBrowserTests -v` (in `tools/tests`) | OK |
| `make check` | `Ran 689 tests in 863.671s` — `OK`; `VERIFY: 5 check(s), 0 problem(s)`; `site-check: 1 page(s), 3 asset(s), all 200` |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` (documentation links and currency included) |

The known `NativeMotionBrowserTests` flake from change `0093` did not reproduce, so no rerun was
needed.

CI evidence of the final reviewed head: the code head is `95bde99`; run `46294552290` passed all
eight jobs (`checks`, `publication-build`, the three `edition-preview` jobs, `quickstart`,
`template-install` and `wheel-install`). The `publication-build` log shows the required
`Run the phone-table browser tests` step passing `PhoneTableBrowserTests` (`Ran 1 test ... ok`).

## Known gaps

- The browser measurement and the tests are Chromium-only, like every existing reading-site browser
  test. Playwright's Linux Chromium has no hyphenation dictionary, so the screenshots show whole
  words where a phone browser would hyphenate a word too long for its column; a hyphenated break is
  not a split.
- Two words still split, in the base and in the head: `Internationalization` and
  `Pseudonymization` on the analytic-index page at 390 px, where 116 px of word meets 102.6 px of
  cell content. A column about 14 px wider would have fitted them; they are over 12 letters, so the
  short-word measurement excludes them. This change does not regress them and does not claim to fix
  them.
- Fitting the phone column is now a property of the words: a four- or five-column table of long
  technical words scrolls, 28 of 416 at 390 px. That is the deliberate cost of keeping words and
  headers whole; the base scrolled 188.
- Tables without a float wrapper (121 in callout bodies and 3 bare tables) keep the table itself as
  the scroll container, so they get the scroll but not the sticky edge shadows; the native scrollbar
  remains. The 292 captioned float tables get the shadows.
- The shadows use CSS scroll-driven animations (`animation-timeline: scroll()`). Browsers without
  them keep the right strip visible and the left hidden (the static defaults) plus the native
  scrollbar, so the cue is conservative rather than wrong.
- The 5.25em floor and the 7em first column are border-box measurements under the site's
  `box-sizing: border-box`. A consumer that overrides the box model would change the fit.
- Keyboard focus of the scroll container relies on the browser treating a scrollable element as
  focusable (current Chromium, Firefox and Safari do). Adding `tabindex` would change the built
  HTML, which this change keeps CSS-only.
- `:has()` (the float wrapper, the 7em first column) needs Chromium 105+, Safari 15.4+ or Firefox
  121+; without it the phone rules fall back to the table scroll (base behaviour) and the 5.25em
  first column.
- The edge shadow uses `color-mix()` (Chromium 111+, Safari 16.2+, Firefox 113+).
