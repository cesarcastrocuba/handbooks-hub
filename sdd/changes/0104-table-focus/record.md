# Change 0104 — Phone-table focus stops and keyboard consistency

Implementer: oc10 (OpenCode). Reviewer and merger: a different agent. Branch `fix/0104-table-focus`
from `main` `93fce09`. Reading-site HTML, CSS, script and tests only: no manuscript, PDF or Word
edition change, no version bump, tag or release, and no `STATUS.md` edit. Follow-up of issue #169
(from oc8's review of PR 163, change `0097`).

## Problem

Change `0097` gave every captioned float table a scroll wrapper and marked it `tabindex="0"`
`role="region"` in the built HTML at every width. At desktop the wrapper does not scroll, so a
keyboard user met inert stops: 292 of them on the Solutions Architecture book, 11 on Appendix G
alone. The 121 callout tables and 3 bare tables kept the table scroll but had no wrapper role,
label, edge shadow or focus ring, so keyboard access was inconsistent. The WebKit last-column and
focus probes in the browser test ran only after the hyphenation assertions, so a WebKit regression
could be masked by an earlier failure.

## Decision

### One wrapper for every table

- The HTML post-processing puts the class `handbook-table-scroller` on every table wrapper. A
  captioned float table already has Quarto's `div[aria-describedby]`; a callout or bare table gets
  a new `<div class="handbook-table-scroller handbook-table-scroller--bare" aria-label="…">`
  around the table. Only top-level tables are wrapped; a table nested in a cell stays inside its
  outer table's wrapper.
- The label is the float caption, else the table's `<caption>`, else its first `<th>`, else
  `Table`.
- The float wrapper keeps the build-time `tabindex`, `role` and `aria-label` it had in `0097`, so a
  reader without JavaScript keeps today's keyboard access. The new wrapper gets only the label and
  class at build time: without JavaScript it adds no stop, and with JavaScript the script adds the
  stop only when the wrapper overflows. This avoids an invisible `display: contents` focus stop at
  desktop while preserving the released no-JS behaviour for both table kinds.
- The `--bare` wrapper is `display: contents` outside the phone breakpoint, so the desktop layout
  of a callout or bare table is unchanged; the phone block makes every wrapper a block scroll
  container with the `0097` table, cell, shadow and focus rules. One exception needed a rule:
  Quarto gives the last child of a callout body `padding-bottom: .5rem` and `margin-bottom: 0`, and
  the new wrapper makes the table that last child even when the table was not last in the released
  DOM. A scoped rule restores the released table box for a wrapper that is not the callout's last
  child; a wrapper that is last keeps Quarto's values. Measured: the sample ch02 table returns to
  its base 288.47 px height and 20 px margin, and the SA callout distribution is unchanged.

### The script

`render_data/html/table-scrollers.js` is staged in `handbook-render/html/` and inlined after the
body (`<script id="handbook-table-scrollers">`) by `_render_config`. On load and on every change it
walks `.handbook-table-scroller`:

- on a phone (`matchMedia('(max-width: 600px)')`) a wrapper whose `scrollWidth > clientWidth + 1`
  gets `tabindex="0"` and `role="region"`; otherwise both attributes are removed;
- above the phone breakpoint every stop is removed, fitting or not, because the wrapper does not
  scroll there;
- a `ResizeObserver` watches each wrapper and its table, a window `resize` listener and the media
  query's `change` event provide fallbacks.

`aria-label` stays on every wrapper. The script is inline because a relative `src` would be wrong
for pages at different depths and a root-absolute path would break project-page deployments.

### Tests

- `ReadingSiteTests.test_every_table_wrapper_becomes_a_named_keyboard_region` covers the
  post-processing: float, callout, captioned bare and nested tables, their labels, the `--bare`
  class and idempotence; a figure wrapper is untouched.
- `RenderResourceTests.test_package_data_globs_cover_every_render_resource` fails if any file
  under `render_data/` is not matched by a `package-data` glob; it names the new script explicitly.
- `PhoneTableBrowserTests.test_only_overflowing_table_wrappers_are_tab_stops` runs in Chromium,
  Firefox and WebKit with five wrappers (three float, one bare, one callout): at 1280 px no wrapper
  has `tabindex` or `role`; at 390 px exactly the four overflowing wrappers have both; a bare
  wrapper takes focus, ArrowRight scrolls it, and its last header is inside the wrapper after
  scrolling to the end; resizing 1280 → 390 adds the stops and 390 → 1280 removes them. The last
  column and focus checks run before any text-policy assertion, which addresses the issue's third,
  optional point independently of hyphenation.
- The existing surface, word, shadow and 768/1280 parity test now also asserts that the script
  removes the stop from a fitting wrapper at 768 and 1280.

## Review follow-up (oc8, Request changes at `609fd38`)

- **Major 1 — the script was missing from the wheel.** `tools/pyproject.toml` listed
  `render_data/html/*.css` and `*.svg` but not `*.js`, so an installed wheel could not stage
  `html/table-scrollers.js` and `stage_render_resources` failed before Quarto ran. The package data
  now includes `render_data/html/*.js`. Two guards were added: a unit test compares every file
  under `render_data/` with the `package-data` globs (it fails for any unlisted file), and the
  `wheel-install` job now (a) compares every `render_data/` file in the checkout with the built
  wheel and (b) installs the wheel in an isolated venv and stages every `RESOURCE_NAMES` entry,
  asserting `html/table-scrollers.js` is present. Locally the built wheel carried all 55 render
  files and the installed venv staged all 31 resources, including the 1,681-byte script.
- **Optional 2 — the observer could mark the wrong element.** The `ResizeObserver` observes each
  wrapper and its table; the callback now resolves
  `entry.target.closest('.handbook-table-scroller')` before marking, so a table resize re-marks its
  wrapper and never puts `tabindex`/`role` on the table. The three-engine test grows a fitting
  table to 600 px at 390 px, asserts the wrapper becomes the stop and the table has neither
  attribute; with the old callback the test fails (`None != '0'`).

## Measurement

### The two books

Base is the `edition-preview` artifacts of run `46414533311` (PR 174 at `f01d41b`, merged as
`origin/main` `93fce09`; its toolkit is origin/main's). Head is a local build of the same script
from this branch at the book repositories' current mains: sample `3220ba5`, Solutions Architecture
`c8e594c`. The head CI artifacts of run `46446455832` (head `3315459`, SA book `e6dccd0`) gave the
same payloads before the CSS-only desktop fix below.

| Book | Wrappers | Bare/callout | 1280 stops / roles | 390 overflowing | Focus + ArrowRight |
| --- | --- | --- | --- | --- | --- |
| Sample v0.6.0 | 33 | 31 | 0 / 0 | 0 (all fit) | — |
| Solutions Architecture 6.0.1 | 416 | 124 | 0 / 0 | 3 on Appendix G | 3, 20/20/21 px (Chromium/Firefox/WebKit) |

Every wrapper has a non-empty label. Appendix G at 1280 px in all three engines: 11 wrappers, 0
`tabindex`, 0 `role`. At 390 px: 3 wrappers overflow, all 3 have `tabindex="0"` and
`role="region"`, the first scrolls 20/20/21 px with ArrowRight, and returning to 1280 px leaves 0
stops. The sample ch02 page at 1280 px has 4 wrappers (3 bare), 0 stops; at 390 px all 4 fit, so
none is a stop. A bare or callout table that overflows at 390 px is covered by the fixture test
(no real book has one: all 124 SA and 31 sample bare wrappers fit at 390).

### Desktop parity

- Sample ch02: the four table positions, heights, `padding-bottom` and `margin-bottom` and the page
  height (7426 px) are identical between the base artifact and the final local head.
- Solutions Architecture: the callout tables compute 118 × (`8px` padding-bottom, `0` margin) and
  3 × (`0`, `20px`) in both the base artifact and the final local head, matching Quarto's
  last-child rule for the ones that were the callout's last child.
- The edition-preview screenshots of some pages differ at the byte level between base and head.
  The computed table and page geometry is identical on the pages measured, and the build reads the
  GitHub star counts at build time, so the navbar (and therefore every screenshot) can differ
  between two builds of the same commit; the earlier rounds recorded the same capture noise.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/reading_site.py` | `mark_table_scrollers_html`: class and label on every table wrapper; new `--bare` wrapper for callout and bare tables; float wrappers keep the build attributes. |
| `tools/src/handbook_toolkit/render_data/html/table-scrollers.js` | New script: phone overflow detection, `tabindex`/`role` add and remove, `ResizeObserver`, resize and media-query fallbacks. |
| `tools/src/handbook_toolkit/render_data/html/handbook.css` | Selectors generalized from `div[aria-describedby]` to `.handbook-table-scroller`; `--bare` is `display: contents` at desktop and the phone block makes it the scroll container. |
| `tools/src/handbook_toolkit/render_data/html/reading.css` | The focus ring selector names the wrapper class. |
| `tools/src/handbook_toolkit/render_resources.py` | Stages `html/table-scrollers.js`. |
| `tools/src/handbook_toolkit/build_staging.py` | Inlines the script after the body with the `handbook-table-scrollers` id. |
| `tools/src/handbook_toolkit/design.py` | `table_scrollers_js()` exposes the packaged script text. |
| `tools/tests/test_reading_site.py` | The wrapper unit test, the three-engine focus/resize test and the table-resize observer case. |
| `tools/tests/test_render_resources.py` | The `package-data` glob coverage test. |
| `tools/pyproject.toml` | `render_data/html/*.js` joins the package data. |
| `.github/workflows/ci.yml` | `wheel-install` checks every render file in the wheel and stages every `RESOURCE_NAMES` entry from the installed wheel. |
| `tools/tests/test_build.py` | The inline-script allowlist learns the `handbook-table-scrollers` id. |
| `CHANGELOG.md` | `[Unreleased]` `Changed` entry. |
| `sdd/changes/0104-table-focus/record.md` | This record. |

## Payloads and desktop parity

Base and head are the CI artifacts of runs `46414533311` and `46446455832` (same book commits:
sample `3220ba5`; SA `e6dccd0`). All four payloads are byte-identical base vs head in both books.
The local final-head build (sample `3220ba5`, SA `c8e594c`) produced the same bytes for the sample;
the SA local build used a different book commit (`c8e594c` vs `e6dccd0`), so its payloads differ
from the artifact pair for book-content reasons, not this change. The CSS-only desktop fix cannot
change a print payload.

| Book | `book.pdf` | `book.docx` | `book.md` | `book-source.zip` |
| --- | --- | --- | --- | --- |
| Sample | `bfdaa69d…f3109` | `cf0ff780…64204` | `d2831f7a…c065e` | `f2c9c000…dd31` |
| Solutions Architecture | `e86431ac…c0efd` | `d30aa9ef…8e317` | `5226f6c7…bed1e` | `02c3f5c9…1d8e3` |

The exact full values are in the PR body. The sample's local final-head payloads are
`bfdaa69d…`, `cf0ff780…`, `d2831f7a…` and `f2c9c000…` as well.

## Commands and results

| Command | Result |
| --- | --- |
| `make check` | `Ran 719 tests in 2472.413s` — one known `NativeMotionBrowserTests` flake (`'static' != 'relative'` in `test_motion_finishes_once_reduced_motion_is_static_and_progress_reaches_end`); the single test reran `OK`; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)` |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` (documentation links and currency included) |

## CI evidence

The head `06e1f52` (the merge of `origin/main` plus the reduced-motion test fix and the desktop
callout fix) passed run `46467879402`; all eight jobs succeeded (`checks`, `publication-build`, the
three `edition-preview` jobs, `quickstart`, `template-install` and `wheel-install`). The template
edition-preview job's first attempt failed with a transient
`Page.captureScreenshot: Unable to capture screenshot`; its rerun passed in 3m30s, and the failure
is not reproducible locally. The earlier run `46446455832` on `3315459` failed the dark 390 px
surface pixel because the reveal animation left the figure translucent; the reduced-motion fixture
fix removed that flake.

After oc8's Request changes, the review-fix head `ddf19bb` passed run `46481346895`; all eight jobs
succeeded, including `wheel-install` with the new wheel-content and installed-wheel staging
assertions. The `0104` code head is `ddf19bb`; a later record-only commit does not change a built
file.

## Known gaps

- Without JavaScript the new callout and bare wrappers add no stop, so those tables are not
  keyboard-reachable (they were not before this change either); the float wrappers keep the
  `0097` stops at every width, which is the released no-JS behaviour.
- Desktop tables that overflow keep the released `overflow: hidden` clip: the script removes every
  stop above 600 px because the wrapper does not scroll there, so such a table has no keyboard
  scroll at desktop. This change does not add desktop scrolling.
- The script repeats the 600 px breakpoint that the CSS block uses; a breakpoint change must update
  both.
- The script watches wrapper and table boxes with `ResizeObserver` and falls back to `resize` and
  the media-query change event. A content change that alters only `scrollWidth` while both boxes
  stay the same would need the next resize to re-mark it; the static site has no such mutation.
- Only top-level tables are wrapped. A table nested in a cell keeps the table's own phone scroll
  inside the outer wrapper; no current book has one.
- The wrapper adds a block box around callout and bare tables on phones; their desktop layout is
  unchanged through `display: contents`. A book that selects `table` as a direct child of a callout
  or prose block in its own CSS would see the wrapper in the tree.
- The inline script adds a small fixed size to every reading-site page (one copy per page); it is
  not a separate request.
