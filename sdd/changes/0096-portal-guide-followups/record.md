# Change 0096 — Readable guide grids at every width and the width-test breadth

Implementer: oc7 (OpenCode). Reviewer and merger: a different agent. Branch
`fix/0096-portal-guide-followups` from `main` `311df87`. Web only: no manuscript, PDF or Word
edition changes, no version bump, tag or release, and no `STATUS.md` edit.

## Problem

The Owner found the `.portal-guide .feature-grid` still two columns on a phone on
`how-it-works.html` ("The tedious parts are automatic.") and `create.html` ("A working book, not a
blank page."). At 390 px each card was 165 px wide with the icon in its own column, so the title and
text shared about 80 px and broke almost one word per line; the cards were 365 to 477 px tall. At
320 px the text column was 45 px.

The cause was specificity: change `0094` set `.portal-guide .feature-grid` to two columns at every
width, and the phone rule `.feature-grid { grid-template-columns: minmax(0,1fr) }` (one class) could
not override it (two classes). The same phone rule stacked the icon beside the text in a
`auto minmax(0,1fr)` card grid, which starved the text further at 320 px.

The first revision of this change fixed 320 and 390 px but left the same class of problem above the
phone breakpoint. oc8's review of PR 162 found the four-step pipeline on `contribute` and
`publishing` kept four columns at 601–991 px: at 768 px each card was 116 px of text and 328 px
tall. Measuring every width showed the same failure elsewhere: at 992 px the guide feature cards
had 172 px of text, the edition strip and pipeline 127 px and the owner cards 170 px; at 1280 px the
edition strip and five-step pipeline still had 164 px. So the rule is now "every guide grid keeps at
least 200 px of text at every width from 320 to 1600 px", and the measurements below pin it.

Reviewer follow-ups from PR 161:

- **Optional 1 — test breadth.** The pinned width test covered 1280/1600 but not 992 (947 px); the
  chip test covered 320/390/1280; the FAQ measure was resolved from the page instead of also pinned
  to 612 px; the guide-nav anchors were asserted at 1280 only.
- **Optional 2 — CI citation.** The `0095` record cited the code head `5932289` and the docs commit
  `3a2c2b0`, not the reviewed head `772d44f` and its run.

## Decision

- Guide grids are one column below 600 px. From 600 px they use `auto-fit` tracks of at least the
  new `card-readable` token (`PORTAL_METRICS`, 15.25rem = 244 px): the 40 px card padding, the two
  1 px borders and 200 px of text. The token keeps the measure out of the stylesheet, which the
  design conformance test requires.
- The four owner cards keep two columns at the tablet widths so the last row stays populated, and
  auto-fit from 992 px (three columns at 992–1050 px, four from about 1052 px). The five-card
  edition strip and any pipeline longer than four steps use three columns from 992 px, so their last
  row stays populated instead of a four-plus-one row.
- On a phone, guide cards stack the mark above the title instead of using a mark column
  (`.portal-guide .feature`, `.portal-guide .edition`, `.portal-guide .pipeline > li` are block
  boxes; the mark keeps its `inset` gap). The text then spans the card. The owner cards have no mark
  and were already full width.
- The home page keeps its base `auto-fit`, its phone card layout and its markup: `index.html` is
  byte-identical to `311df87`. Only `.portal-guide`-scoped rules change.
- The browser test drives the guide grids on the four guide pages that have them at 320, 390, 600,
  768, 900, 991, 992, 1280 and 1600 px. It asserts at least 200 px of text on every card, and at 320
  and 390 px one column, text starting at the card's content edge (within 1 px) and a card no taller
  than 420 px.

## Measurement (Chromium, local build of the portal with Quarto 1.11.9)

Guide cards; text is the width of the title/text block, height the tallest card of that grid.
Before is `311df87`; after is this change.

| Width | Grid | Before text / height | After text / height |
| --- | --- | --- | --- |
| 320 | feature | 44.5 / 581.4 | 233 / 226.8 |
| 320 | edition strip | 189 / 139.1 | 233 / 179.1 |
| 320 | pipeline | 189 / 235.7 | 233 / 254.0 |
| 320 | owner | 231 / 186.8 | 231 / 186.8 |
| 390 | feature | 79.5 / 477.3 | 303 / 200.8 |
| 390 | edition strip | 259 / 117.4 | 303 / 157.4 |
| 390 | pipeline | 259 / 192.3 | 303 / 232.3 |
| 390 | owner | 301 / 139.1 | 301 / 139.1 |

At 320 px the card is 275 px wide and its content box 235 px, so 233 px is the full text column. At
390 px the card is 345 px and the text 303 px. Every page keeps
`document.documentElement.scrollWidth` equal to the viewport at 320, 390, 600, 601, 768, 900, 991,
992, 1050, 1100, 1280 and 1600 px.

Narrowest guide text column above the phone breakpoint (four-step pipeline in brackets where it
differs from the five-step one):

| Width | feature | edition strip | pipeline | owner |
| --- | --- | --- | --- | --- |
| 601 before → after | 205 → 205 | 118 → 205 | 118 → 205 | 203 → 203 |
| 768 before → after | 288.5 → 288.5 | 173.7 → 288.5 | 116.2 (4-step) / 173.7 (5-step) → 288.5 | 286.5 → 286.5 |
| 900 before → after | 354.5 → 217.7 | 217.7 → 217.7 | 149.2 → 217.7 | 352.5 → 352.5 |
| 991 before → after | 400 → 248 | 248 → 248 | 172 → 248 | 398 → 398 |
| 992 before → after | 172.2 → 248.3 | 126.6 → 248.3 | 126.6 → 248.3 | 170.2 → 246.3 |
| 1280 before → after | 219.2 → 219.2 | 164.2 → 311 | 164.2 (5-step) / 219.2 (4-step) → 311 / 219.2 | 217.2 → 217.2 |
| 1600 before → after | 219.2 → 219.2 | 164.2 → 311 | 164.2 → 311 | 217.2 → 217.2 |

The previous revision's 768 px claim ("edition and pipeline three columns") was wrong: the edition
strip and the five-step pipelines had 174 px of text and the four-step pipelines only 116 px. The
corrected state after this change is two columns at 768 px with 288.5 px of text for the feature
grid, the edition strip, the pipeline and the owner grid.

At 900 and 991 px the feature grid moves from two to three columns (text 217.7 and 248 px instead
of 354.5 and 400 px); the card text stays readable and the new minimum applies. The home `index`
feature cards keep their base text widths (189/259 px at 320/390) and the same first-row counts at
600/768/900/991/1280 px (1/3/4/4/4), and its `main` is 275/345/555/723/855/946/947/1055/1135 px at
320/390/600/768/900/991/992/1100/1280.

FAQ and Design were checked at the same widths: the FAQ is one column below 992 px and its answers
are at most the 612 px measure, and the Design page's tables and wrapping chips cause no horizontal
overflow. Neither grid had the starved-text problem, so only the guide grids and the phone card
layout change.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/design.py` | New `PORTAL_METRICS` token `card-readable` (15.25rem). |
| `tools/src/handbook_toolkit/render_data/portal/portal.css` | Guide grids: one column on a phone, auto-fit readable tracks from 600 px, two owner columns on a tablet, three edition-strip and long-pipeline columns from 992 px; guide cards stack the mark above the text at phone widths, home unchanged. |
| `tools/tests/test_portal.py` | New `test_every_guide_grid_keeps_a_readable_text_column`; width test pinned at 992/1280/1600; chip test at eight widths; FAQ measure pinned to 612 px; guide-nav anchors at 390 and 1280. |
| `sdd/changes/0095-guide-nav-targets-tests/record.md` | Adds the reviewed-head run `46241926479` of `772d44f` (oc8 Optional 2). |
| `CHANGELOG.md` | `[Unreleased]` `Fixed` entry. |
| `sdd/changes/0096-portal-guide-followups/record.md` | This record. |

## Tests

`test_every_guide_grid_keeps_a_readable_text_column` walks the feature grid, the edition strip, the
owner grid and the pipeline on `how-it-works`, `create`, `publishing` and `contribute` at 320, 390,
600, 768, 900, 991, 992, 1280 and 1600 px. For every card it asserts at least 200 px of text, and at
320 and 390 px also one first row, text starting at the card's content edge (border and padding
excluded, ±1 px) and a card at most 420 px tall. It also asserts the page does not overflow.

`test_home_and_every_guide_page_share_the_pinned_library_width` now pins `main` to 947 px at 992 px
and 1135 px at 1280 and 1600 px on `index`, `design` and the five guide pages.

`test_every_design_guide_nav_chip_is_a_44_pixel_target` now runs at 320, 390, 600, 768, 900, 991,
1280 and 1600 px.

`test_faq_answers_keep_the_body_measure_at_every_width` still compares every answer with the
page-resolved `--measure` and now also pins that measure to 612 px (±1 px).

`test_design_guide_nav_links_resolve_and_scroll_into_view` resolves every anchor and scrolls the
last one into view at 390 and 1280 px.

### Proof that the new test catches the bug

In a scratch worktree at `311df87` with only this test file copied in,
`test_every_guide_grid_keeps_a_readable_text_column` fails with 240 failures. The four-step pipeline
on `contribute` at 768 px fails with `116.25 not greater than or equal to 200`, as do the feature
cards at 320 px with `44.5 not greater than or equal to 200`. On the head it passes. The worktree
was removed afterwards; `git status` is clean.

## Commands and results

Run in the hub venv (`source …/hubvenv/bin/activate`, `pip install -e tools`), Python 3.12,
Quarto 1.11.9, Chromium from Playwright:

| Command | Result |
| --- | --- |
| `python -m unittest discover -s tools/tests -p 'test_portal.py' -v` | 40 tests in 126.975s, OK |
| `python -m unittest discover -s tools/tests -p 'test_design*.py'` | 38 tests, OK |
| `make check` | `Ran 689 tests in 1056.463s` — `OK`; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)` |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` (documentation links and currency included) |

The known `NativeMotionBrowserTests` flake from change `0093` did not reproduce, so no rerun was
needed.

CI evidence: the final head `f976708` passed run `46266935486`; all eight jobs succeeded (`checks`,
`publication-build`, the three `edition-preview` jobs, `quickstart`, `template-install` and
`wheel-install`). In `publication-build` the new grid test ran with `Ran 40 tests` and passed.

## Known gaps

- The measurements and the new test are Chromium-only, as every existing portal browser test is.
- At exactly 600 px the phone card rules still apply (`max-width: 600px`), so guide cards use the
  stacked mark layout in two auto-fit columns. That is readable (228.5 px of text) and covered by
  the 600 px assertion.
- The 15.25rem token assumes the 20 px `card-padding` and 1 px `rule` tokens; a future change to
  either would need the token updated with it.

## Screenshots

`/tmp/claude-1001/-home-ubuntu-github-handbooks-hub/7b4fb8a3-4711-43a8-8238-6b2394596453/scratchpad/0096-shots/`
holds `before/` and `after/` for `how-it-works` and `create` at 320 and 390 px and for
`publishing` and `contribute` at 768 px, light and dark.
