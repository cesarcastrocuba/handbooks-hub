# Change 0097 — Reading-site tables on phones

Implementer: oc9 (OpenCode); oc10 (OpenCode) took over the review round after `829e532`.
Reviewers: oc8 and oc7 (OpenCode). Branch `fix/0097-mobile-tables` from `main` `311df87`. Web only:
no manuscript, PDF or Word edition change, no version bump, tag or release, and no `STATUS.md` edit.

## Review follow-up (oc10, oc8's Request changes at `829e532`)

- **Critical — WebKit clipping and focus.** The phone table no longer hides its overflow. The
  captioned table keeps `display: table` and `overflow: visible`, so it takes its min-content width
  and the float wrapper scrolls in Chromium, Firefox and WebKit; every table's wrapper gets
  `tabindex="0"`, `role="region"` and the caption text as its `aria-label` in the reading-site HTML
  post-processing, so WebKit can focus it. G.7 at 390 px in WebKit: table 345 → 492.8 px, wrapper
  scroll 345 → 493 px, maximum `scrollLeft` 0 → 148, last header right 514.3 → 366.3 px inside the
  367.5 px wrapper, `tabindex` absent → `0`.
- **Major — shadows.** The scroll-timeline strips are gone. The wrapper paints the classic scroll
  shadows as four background layers (two surface covers attached `local`, two radial shadows
  attached `scroll`), and the phone body cells are transparent over the wrapper's `surface`. A
  fitting table shows no shadow at either edge; a wide table shows the shadow only on the side with
  hidden content at the start, middle and end. The pixel assertions pass in all three engines in
  light and dark.
- **Minor 1 — the 16 px gap.** The float wrapper is a formatting context, so the table's leading
  16 px margin no longer collapses out of the figure; the phone table now has `margin-block-start:
  0`. G.7 at 390: H2-bottom → table-top 32 → 16 px, figure height 1068.88 → 1052.88 px, table
  height unchanged at 1005.86 px.
- **Minor 2 — Firefox hyphenation.** Phone cells use `hyphens: manual`; only `overflow-wrap:
  break-word` remains for a word too long for any line, and `th` keeps `overflow-wrap: normal`.
  Firefox 150 now reports no short-word cell or header break in any fixture.
- **Minor 3 — record and body.** This record describes the cross-engine behaviour and names the
  engine next to every measurement; the PR body is updated to this head.
- **Optional — tests and CI.** `PhoneTableBrowserTests` runs in Chromium 148, Firefox 150 and
  WebKit 26.4 and asserts the last column is reachable, the wrapper is focusable and ArrowRight
  scrolls, both shadow states, the surface pixel, no short-word or header break, and 768/1280
  parity. `publication-build` installs the browsers in its phone-table step; the template
  edition-preview job installs them before it runs `test_reading_site.py`.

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
- `td` uses `overflow-wrap: break-word`; `th` uses `overflow-wrap: normal`, so a header never breaks
  and the table grows instead. Both use `hyphens: manual`, so no engine hyphenates a short word or a
  header; a long word still breaks only when it cannot fit a line.
- Every cell has a `5.25em` floor (`book-metric-41`). Under the site's border-box sizing that is
  68.25 px total, about 62 px of text at 13 px, enough for a normal word. A table with six or more
  columns (`:has(tr > :nth-child(6))`) gives its first column 7em (`book-metric-43`).
- **The scroll container.** A captioned table's float wrapper (`div[aria-describedby]` with a table
  child) is `display: block` with `overflow-x: auto`; the table inside is `display: table`,
  `width: 100%` and `overflow: visible`. The table can therefore grow past the wrapper in every
  engine and the wrapper scrolls; WebKit no longer keeps the table at 100 % and clips its columns.
  The table's `margin-block-start` is zeroed so the wrapper's formatting context does not add 16 px
  above the table, and its phone `border-radius` moves to the wrapper.
- **The shadows.** The wrapper paints the classic four-layer background over `--surface`: two
  surface-coloured covers at the left and right (`background-attachment: local`, so they scroll
  with the content) and two 14 px radial shadows at the edges (`background-attachment: scroll`, so
  they stay on the visible edge). A table that fits has both covers on the edges and shows no
  shadow; a wide table shows a shadow only where content continues. No animation and no scroll
  timeline is involved.
- **Surface rows.** On phones the float table's body cells are transparent, so the body row reads as
  the wrapper's `--surface`; the header cells keep the accent fill and the row `border` rule stays.
  The pixel proof is below. Tables outside a float wrapper keep the table as the scroller and keep
  their `surface` cells.
- **Keyboard access.** The reading-site HTML post-processing adds `tabindex="0"`, `role="region"`
  and `aria-label="<caption>"` to every captioned table's wrapper (`reading_site.py`,
  `mark_table_scrollers`, called after the Quarto render). The existing `:focus-visible` ring then
  draws on the focused wrapper in all three engines. Tables without a float wrapper are unchanged.
- The portal guide pages keep their released preview; only `body:not(.portal-guide)` rules change.

No table, caption or check in the PDF and DOCX pipelines reads these web rules. The new token is
additive: `web.table_phone_px` joins the required list of the packaged `design-tokens.schema.json`
at schema `1.0`. That document is a toolkit resource, not a book descriptor a book pins
(`HUB-DEC-014`), and the packaged tokens are the only document validated through it, so no schema
bump or migration note applies.

## Measurement

Method: a Playwright script loaded every page of both reading-site artifact trees at 360 and 390 px
in Chromium 148.0.7778.0, Firefox 150.0.2 and WebKit 26.4. For each table it recorded the overflow
of its scroll container (`scrollWidth - clientWidth`, overflow when greater than 1 px; the larger of
the table and its float wrapper) and walked every letter run in every `td`/`th`, counting a word of
up to 12 letters whose client rects paint on more than one line box. Base is the
`edition-preview-*` artifacts of run `46241926479` (the same book commits, `145f0cb` sample and
`c8e594c` SA); after is the head artifact of run `46296197780` with the final stylesheets and
wrapper attributes.

Every page of both books, 360 and 390 px, base → after; the engine is named on every row:

| Book | Width | Engine | Tables | Overflow base → after | Short-word breaks base → after | Pages over the viewport |
| --- | --- | --- | --- | --- | --- | --- |
| Solutions Architecture v6.0.1 | 360 | Chromium | 416 | 292 → 61 | 3 → 0 | 0 |
| Solutions Architecture v6.0.1 | 360 | Firefox | 416 | 293 → 56 | 3 → 0 | 0 |
| Solutions Architecture v6.0.1 | 360 | WebKit | 416 | 295 → 57 | 3 → 0 | 0 |
| Solutions Architecture v6.0.1 | 390 | Chromium | 416 | 188 → 28 | 3 → 0 | 0 |
| Solutions Architecture v6.0.1 | 390 | Firefox | 416 | 190 → 26 | 3 → 0 | 0 |
| Solutions Architecture v6.0.1 | 390 | WebKit | 416 | 197 → 26 | 3 → 0 | 0 |
| Sample v0.6.0 | 360 | Chromium | 33 | 28 → 1 | 0 → 0 | 0 |
| Sample v0.6.0 | 360 | Firefox | 33 | 28 → 2 | 0 → 0 | 0 |
| Sample v0.6.0 | 360 | WebKit | 33 | 28 → 1 | 0 → 0 | 0 |
| Sample v0.6.0 | 390 | Chromium | 33 | 14 → 0 | 0 → 0 | 0 |
| Sample v0.6.0 | 390 | Firefox | 33 | 15 → 0 | 0 → 0 | 0 |
| Sample v0.6.0 | 390 | WebKit | 33 | 15 → 0 | 0 → 0 | 0 |

The base's three breaks ("Chapter" in Table 8.3, "Appendix" twice in Table 0.2) are gone in every
engine. After the fix the remaining overflow is the deliberate whole-word cost: at 390 px 28 tables
in Chromium, 26 in Firefox and 26 in WebKit; at 360 px 61, 56 and 57. Firefox and WebKit typeset
slightly narrower than Chromium, so a few tables fit there and two sample tables scroll in Firefox
at 360 px. No page exceeds the viewport in any engine.

The named worst cases at 390 px, after the fix:

| Table | Engine | Table box | Scroller client / scroll | Short-word breaks |
| --- | --- | --- | --- | --- |
| G.7 | Chromium | 497.88 px | 345 / 498 px | 0 |
| G.7 | Firefox | 493 px | 345 / 493 px | 0 |
| G.7 | WebKit | 492.78 px | 345 / 493 px | 0 |
| 12.5 | Chromium | 437.75 px | 345 / 438 px | 0 |
| 12.5 | Firefox | 433.82 px | 345 / 434 px | 0 |
| 12.5 | WebKit | 433.64 px | 345 / 434 px | 0 |
| 5.3 | Chromium | 431.88 px | 345 / 432 px | 0 |
| 5.3 | Firefox | 428.2 px | 345 / 428 px | 0 |
| 5.3 | WebKit | 428 px | 345 / 428 px | 0 |
| 0.5 RACI | Chromium | 639 px | 345 / 639 px | 0 |
| 0.5 RACI | Firefox | 639 px | 345 / 639 px | 0 |
| 0.5 RACI | WebKit | 639 px | 345 / 639 px | 0 |
| G.1 (fits) | Chromium | 345 px | 345 / 345 px | 0 |
| G.1 (fits) | Firefox | 345 px | 345 / 345 px | 0 |
| G.1 (fits) | WebKit | 345 px | 345 / 345 px | 0 |

All five tables keep whole words and headers in all three engines; the four wide tables keep their
scroll. A five-column table of normal-length words still fits at 390 px (5 × 5.25em = 341.25 px);
at 360 px it scrolls, which the test asserts.

### WebKit clipping before and after (Table G.7, 390 px)

| Property | `829e532` | this head |
| --- | --- | --- |
| table width | 345 px | 492.8 px |
| table `scrollWidth` | 491 px | 491 px |
| wrapper client / scroll | 345 / 345 px | 345 / 493 px |
| maximum `scrollLeft` | 0 | 148 px |
| last header right | 514.3 px (outside the 367.5 px wrapper) | 366.3 px (inside) |
| wrapper `tabindex` | absent | `0` |

Chromium and Firefox already scrolled this table at `829e532`; the after column is the same in all
three engines.

### Shadows and surface pixels

`PhoneTableBrowserTests` samples a 1 × 1 screenshot pixel at both wrapper edges with the table
hidden, in light and dark, at 390 and 360 px, in all three engines: a fitting table reads `surface`
at both edges; the wide table reads `surface` on the visible side and a shaded pixel on the hidden
side at the start (right), middle (both) and end (left). A body cell's pixel in the fitting table
reads the `surface` colour (`rgb(255, 253, 248)` light, `rgb(28, 37, 38)` dark).

### The 16 px gap

At 390 px on G.7, the H2 bottom to the table top is 16 px on this head and 32 px on `829e532`; the
figure height drops from 1068.88 to 1052.88 px while the table height stays 1005.86 px. This
restores the `fb46b59` spacing.

### Desktop, PDF and Word are unchanged

- Only the `@media (max-width: 600px)` block of `handbook.css` changed. Nothing above 600 px
  matches; the new token is web-only, so no Typst or DOCX value reads it.
- The `PhoneTableBrowserTests` 768/1280 block still asserts 14 px font, `display: table`,
  `overflow-x: hidden`, no shadow background, `8.8px 12px` header padding and the surface cell.
- PDF and DOCX are byte-identical between the base and head CI artifacts in both books; the hashes
  are recomputed from the artifacts of the final run below.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/render_data/html/handbook.css` | The phone block: the wrapper as the scroller with the table at `overflow: visible`, classic background shadows, transparent body cells over surface, `hyphens: manual`, the zero top margin, the cell floor and 7em first column, the wrapper focus ring. |
| `tools/src/handbook_toolkit/reading_site.py` | `mark_table_scrollers_html` / `mark_table_scrollers`: `tabindex`, `role="region"` and the caption `aria-label` on every captioned table's wrapper. |
| `tools/src/handbook_toolkit/build.py` | Calls `mark_table_scrollers` after the Quarto HTML render. |
| `tools/src/handbook_toolkit/design/tokens.json` | `web.table_phone_px: 13`. |
| `tools/src/handbook_toolkit/schemas/design-tokens.schema.json` | Requires `table_phone_px`, between 12.5 and 24 px. |
| `tools/src/handbook_toolkit/design.py` | `book-metric-41: 5.25em`, `book-metric-42: 14px`, `book-metric-43: 7em`. |
| `tools/tests/test_reading_site.py` | The three-engine `PhoneTableBrowserTests`; the wrapper post-processing unit test. |
| `.github/workflows/ci.yml` | `publication-build` installs Firefox and WebKit in its phone-table step; the template edition-preview job installs them before `test_reading_site.py`. |
| `CHANGELOG.md` | `[Unreleased]` entry. |
| `sdd/changes/0097-mobile-tables/record.md` | This record. |

## Tests

`PhoneTableBrowserTests` builds a page from the generated design tokens, `book_layout_css()` and
`reading_css()`, exactly the stylesheets the reading site serves, with float wrappers like the
reading site's, and drives it in Chromium, Firefox and WebKit:

- at 390 and 360 px, in light and dark, every fixture table has a 13 px font, `display: table`,
  `td` with `overflow-wrap: break-word` and `th` with `overflow-wrap: normal`, `hyphens: manual`,
  transparent body cells over the wrapper surface, and no word of up to 12 letters paints on two
  line boxes in a cell or a header; the page itself does not overflow;
- a five-column table of normal-length words fits at 390 px and the prose five-column table scrolls
  in its wrapper; the last header of the wide table is inside the wrapper after scrolling to the
  end;
- the wrapper has `tabindex="0"`, `role="region"` and the caption label; it takes focus, shows the
  solid focus ring and ArrowRight moves `scrollLeft`;
- with the table hidden, both wrapper edges are `surface` for the fitting table; for the wide table
  the right edge is shaded at the start, both at the middle and the left at the end;
- at 768 and 1280 px the table keeps the released values: 14 px font, `display: table`,
  `overflow-x: hidden`, no shadow background, `8.8px 12px` header padding, the surface cell
  background, and the wrapper stays a block without the phone background.

`ReadingSiteTests.test_captioned_table_wrappers_become_named_keyboard_regions` checks the
post-processing: a table wrapper gets the attributes with the caption text, a figure wrapper does
not, and a second pass changes nothing.

### Proof that the tests catch the defects

- **WebKit clipping, `829e532`.** With the old `handbook.css` in WebKit 26.4 at 390 px, G.7's
  wrapper has client/scroll 345/345, `scrollLeft` stays 0, the last header ends at 514.3 px against
  the 367.5 px wrapper and the wrapper has no `tabindex`; the test's last-column and focus
  assertions fail. With this head the wrapper scrolls to 148 px and focuses, and the test passes.
- **Hyphenation and shadow policy.** With the `829e532` stylesheet the test also fails on
  `hyphens: auto` (manual expected) and on the old shadow strips; both are asserted.
- **Short-word policy.** `overflow-wrap: anywhere` produced 131 short-word breaks at 390 px (172 at
  360 px) in the earlier measurement, so the break assertions fail on it; the base stylesheet fails
  the short-word fit at 390 px.

## Commands and results

Run in the hub venv, Python 3.12, Quarto 1.11.9, Playwright 1.60 (Chromium 148, Firefox 150, WebKit
26.4):

| Command | Result |
| --- | --- |
| `python -m unittest test_reading_site.PhoneTableBrowserTests -v` (in `tools/tests`) | `Ran 1 test in 35.607s` — `OK` |
| `make check` | `Ran 690 tests in 1861.165s` — `OK`; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)` |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` (documentation links and currency included) |

NativeMotionBrowserTests: passed all three browser tests; the known flake from change `0093` did not reproduce, so no rerun was needed.

## CI evidence

The code head `2b925fa` passed run `46312120351`; all eight jobs succeeded (`checks`,
`publication-build`, the three `edition-preview` jobs, `quickstart`, `template-install` and
`wheel-install`). In `publication-build` job `141500638246`, the dedicated step installed Firefox
and WebKit and ran the three-engine test:

```
test_phone_tables_keep_surface_rows_whole_words_and_the_scroll_shadow (...) ... ok
Ran 1 test in 18.075s
OK
```

The template edition-preview job also installed the two browsers and ran `test_reading_site.py`
successfully. The final PR head after this record's docs commit is docs-only; the code
head is `2b925fa`. The built sample HTML carries the wrapper attributes, e.g.
`<div aria-describedby="tbl-0-1-caption-…" tabindex="0" role="region" aria-label="Table 0.1:
Task-Based Reading Routes">`.

Recomputed from the downloaded base (`46241926479`) and final-head (`46312120351`) artifacts, the
PDF and DOCX payloads are byte-identical base vs head in both books: sample `book.pdf`
`aedf1adb67c3f0799022988ec98cf91cdc3b1f1fdd56bc2eaa07a92307499bd4`, `book.docx`
`1105f257d9ef4699f194df651a49de48298416936aa9112d7bc6b3fc0971587b`; SA `book.pdf`
`b59b09d948442b2a99b80282f72cf8964f3af0daaa23b87d876bbe7913611ea1`, `book.docx`
`9bb29165dd4a3d24fd5816b0f7c32ad9a08fd3d26f37194752c1ae9e75d28bba`.

After the branch merged `origin/main` (`9cd0e59`, PR 166), the merge head `f1bd596` passed run
`46322331888`; all eight jobs succeeded. The merge keeps both imports in `build.py`
(`mark_table_scrollers`, `prepare_reading_site`, `restore_first_source`, `site_url` and
`collect_book_seo_context`) with no other resolution change, and `ci.yml` keeps `test_seo` in the
publication-build file list and both phone-table steps. The code head is therefore the merge
`f1bd596`; the citation above names the pre-merge code head `2b925fa`.


## Known gaps

- The measurement and tests cover the three engines on Linux; iOS Safari uses the same WebKit engine
  but a different viewport and system font stack.
- The scroll shadows are background layers, so the shadow is painted behind the transparent cells;
  a consumer that gives its own opaque cell background hides the cue but keeps the scroll.
- Tables without a float wrapper (121 in callout bodies and 3 bare tables) keep the table itself as
  the scroller, so they get the scroll but not the classic edge shadows and no wrapper role; the
  native scrollbar remains. The 292 captioned float tables get both.
- The post-processing adds `tabindex="0"` and `role="region"` to every captioned table wrapper at
  every width, including desktop, where the wrapper does not scroll. This is the simple, static
  choice the review accepted; it adds a focus stop and a landmark per captioned table.
- `:has()` (the float wrapper, the 7em first column) needs Chromium 105+, Safari 15.4+ or Firefox
  121+; without it the phone rules fall back to the table scroll and the 5.25em first column.
- The shadow uses `color-mix()` (Chromium 111+, Safari 16.2+, Firefox 113+).
- The 5.25em floor and the 7em first column are border-box measurements under the site's
  `box-sizing: border-box`. A consumer that overrides the box model would change the fit.
- Two long words still split, in base and head: `Internationalization` and `Pseudonymization` on the
  analytic-index page at 390 px (116 px of word against 102.6 px of content); they are over 12
  letters, so the short-word measurement excludes them, and a 13 px wider column would have fit
  them.
- At 12.5 px (the schema minimum) 20 of 416 tables would scroll at 390 px instead of 28; 13 px is
  the readability choice. The eight near-misses are 17.11 (4 px over), 17.1 (5), 6.2 (7), 0.1 (9),
  12.12 (10), 16.1 (11), 18.4 (13) and 16.8 (14).

## Screenshots

G.7, 12.5, 5.3, 0.5 and G.1 at 390 px per engine (`oc10-chromium-…`, `oc10-firefox-…`,
`oc10-webkit-…`) are in `0097-shots/`, with the earlier 360/390 before/after sets.
