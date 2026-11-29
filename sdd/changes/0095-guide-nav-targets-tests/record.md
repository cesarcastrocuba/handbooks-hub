# Change 0095 — Guide-nav touch targets and the missing width tests

Implementer: oc7 (OpenCode). Reviewer and merger: a different agent. Branch
`fix/0095-guide-nav-targets-tests` from `main` `ee347f5`. Web only: no manuscript, PDF or Word
edition changes, no version bump, tag or release, and no `STATUS.md` edit.

## Review follow-up (oc8, delta review of PR 160)

- **Optional 1 — the guide-nav chips use the 24 px `target`.** The Design page's `.guide-nav` chips
  now use the same `action-height` token (44 px) as the portal action buttons and the navbar star
  link, for both their height and their minimum width.
- **Optional 2 — test coverage gaps.** The guide-width test compared each guide with the site's own
  `index` instead of a pinned home width; the FAQ measure, the Design page anchors and the chip
  sizes had no browser test. Four new tests close those gaps; see `Tests`.

## Problem

PR 160 (change `0094`) added the compact `.guide-nav` on the Design page with `min-height:
{{target}}` (24 px). That meets WCAG 2.5.8's 24 px minimum but not the 44 px the portal uses for its
primary touch controls, and the reviewer's manual measurements of the home `main` width, the FAQ
measure, the anchors and the chip size were not asserted by any test.

## Decision

- `.guide-nav a` uses `min-height: {{action-height}}` and `min-width: {{action-height}}` with
  `justify-content: center`. `action-height` is the existing `PORTAL_METRICS` entry (44 px) already
  used by `.btn`, the format links, the star link and the expanded navbar; no magic number and no
  new token is introduced. Short chips keep a square minimum, the label still supplies the width.
- The chips keep `flex-wrap: wrap` and the existing 6 px gap, so they wrap into more rows instead of
  overflowing at phone widths. No other page has a `.guide-nav`.
- The four new browser tests belong to `QuartoPortalTests`, so they are Quarto-gated and
  Playwright-gated like the existing ones, and run in `publication-build`.

## Measurement (Chromium, local build of `catalog.json` with Quarto 1.11.9)

`main` width in px on the head:

| Width | `index` | `design` | five guide pages |
| --- | --- | --- | --- |
| 320 | 275 | 275 | 275 each |
| 390 | 345 | 345 | 345 each |
| 1280 | 1135 | 1135 | 1135 each |
| 1600 | 1135 | 1135 | 1135 each |

`document.documentElement.scrollWidth` equals the viewport (320, 390, 1280, 1600) on every page.
The chips measure 52 px wide and 44 px high at 320, 390, 600, 768, 900, 991, 1280 and 1600 px (the
widest label, "Colour roles", sets the 52 px); they wrap at 320 and 390 without horizontal overflow.
At 1600 px the chips stay on one row.

FAQ answer paragraphs, with `--measure` resolved by a hidden `p` probe: the variable is 612 px
(68ch) at every width; answers measure 275, 345, 555, 612, 612, 612 px at 320, 390, 600, 768, 900,
991 and 529.5 px in the two columns at 1280 and 1600.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/render_data/portal/portal.css` | `.guide-nav a` uses `action-height` for `min-height` and `min-width`, centred. |
| `tools/tests/test_portal.py` | Four new browser tests: pinned home/guide width, FAQ measure, Design anchors and scroll, chip size and overflow. |
| `CHANGELOG.md` | `[Unreleased]` entry. |
| `sdd/changes/0095-guide-nav-targets-tests/record.md` | This record. |

`design.py` is unchanged: `action-height` already exists in `PORTAL_METRICS` and the generated
Design page and token tests stay as they are.

## Tests

`test_home_and_every_guide_page_share_the_pinned_library_width` walks `index`, `design` and the five
guide pages at 1280 and 1600 px and asserts `main` is 1135 px (± 1 px) on each, so the home width is
pinned instead of being used as a self-reference.

`test_faq_answers_keep_the_body_measure_at_every_width` resolves `--measure` in the page (a hidden
`p` with `width: var(--measure)`) and asserts every `.faq-grid > section.level2 > p` is at most that
measure at 600, 768, 900, 991 and 1280 px.

`test_design_guide_nav_links_resolve_and_scroll_into_view` asserts the Design page has its eight
chips, every `href` starts with `#` and names an element id that exists, then clicks the last chip
and waits until its section is inside the viewport with `scrollY > 0`.

`test_every_design_guide_nav_chip_is_a_44_pixel_target` asserts every chip is at least 44 × 44 px at
320, 390 and 1280 px and that the page does not overflow.

### Proof that the new tests catch regressions

- **Chip size:** in a scratch worktree at `ee347f5` with only this test file copied in, the test
  fails at all three widths for every chip: `26.59375 not greater than or equal to 44`. On the head it
  passes (44 px high).
- **Pinned width:** appending `main.content { width: 900px !important }` for widths ≥ 1280 px makes
  the test fail on all seven pages at 1280 and 1600 px with `900 != 1135 within 1 delta`.
- **FAQ measure:** appending `#quarto-document-content .faq-grid > section.level2 > p { max-width:
  none !important }` makes the test fail at 768, 900 and 991 px with 675, 807 and 898 px against the
  612.5 px limit; the two desktop widths still pass because the columns hold the measure.
- **Anchors:** changing the "Contrast" chip to `#missing-section` makes the anchor test fail on
  `document.getElementById`; restoring the link passes. The scroll assertion is exercised by the
  same test on every run.

All temporary probes were reverted before the commits; the delivered `portal.css` and `design.qmd`
contain only the intended change.

## Commands and results

Run in the hub venv (`source …/hubvenv/bin/activate`, `pip install -e tools`), Python 3.12,
Quarto 1.11.9, Chromium from Playwright:

| Command | Result |
| --- | --- |
| `python -m unittest discover -s tools/tests -p 'test_portal.py' -v` | 39 tests in 172.317s, OK |
| `python -m unittest discover -s tools/tests -p 'test_design*.py' -v` | 38 tests, OK |
| `make check` | `Ran 688 tests in 1200.131s` — `OK`; `VERIFY: 5 check(s), 0 problem(s)`; `site-check: 1 page(s), 3 asset(s), all 200` |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` (documentation links and currency included) |

The known `NativeMotionBrowserTests` flake from change `0093` did not reproduce, so no rerun was
needed.

CI evidence: the reviewed code head is `5932289`; run `46238935035` passed all eight jobs (`checks`,
`publication-build`, the three `edition-preview` jobs, `quickstart`, `template-install` and
`wheel-install`). The docs-only citation commit `3a2c2b0` also passed run `46240613534`, with the
same eight jobs. The reviewed head `772d44f` passed run `46241926479`, again with the same eight
jobs (review follow-up, oc8 Optional 2).

## Known gaps

- The measurements and the new tests are Chromium-only, as every existing portal browser test is.
- The Design page still has no per-page contents sidebar (`toc: false`, change `0094`); the chips
  remain its in-page reference, now at the portal's touch-target size.
