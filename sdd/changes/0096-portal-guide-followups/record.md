# Change 0096 — Guide card layout on phones and the width-test breadth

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

Reviewer follow-ups (oc8, PR 161):

- **Optional 1 — test breadth.** The pinned width test covered 1280/1600 but not 992 (947 px); the
  chip test covered 320/390/1280; the FAQ measure was resolved from the page instead of also pinned
  to 612 px; the guide-nav anchors were asserted at 1280 only.
- **Optional 2 — CI citation.** The `0095` record cited the code head `5932289` and the docs commit
  `3a2c2b0`, not the reviewed head `772d44f` and its run.

## Decision

- `.portal-guide .feature-grid` is one column below 600 px, two columns from 600 to 991.98 px and
  four from 992 px. The phone value is explicit (not the base `auto-fit`), so no width below the
  phone breakpoint can drift back to two columns. The home page keeps its base `auto-fit` and its
  phone card layout.
- On a phone, guide cards stack the mark above the title instead of using a mark column
  (`.portal-guide .feature`, `.portal-guide .edition`, `.portal-guide .pipeline > li` are block
  boxes; the mark keeps its `inset` gap). The text then spans the card. The owner cards have no mark
  and were already full width.
- The new browser test drives the guide grids on the four guide pages that have them, and pins one
  column, text starting at the card's content edge (within 1 px) and a card no taller than 420 px at
  320 and 390 px.

## Measurement (Chromium, local build of the portal with Quarto 1.11.9)

Guide cards; text is the width of the title/text block, height the tallest card of that grid:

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
`document.documentElement.scrollWidth` equal to the viewport at 320, 390, 600 and 768 px.

Unchanged: 600 px guide features stay two columns (270.5 px per card, text 228.5 px); 768 px stays
as before (feature 2 columns, 330.5 px, text 288.5 px; edition and pipeline three columns; owner
two); the home `index` feature cards keep their base text widths (189/259 px at 320/390) and the
same first-row counts at 600/768/900/991/1280 px.

FAQ and Design were checked at 320/390/600/768: the FAQ is one column and its answers are at most
the 612 px measure (275/345/555 px on the phone and tablet widths), and the Design page's tables and
wrapping chips cause no horizontal overflow (`scrollWidth` equals the viewport). Neither grid had
the two-column problem, so only the feature grid and the phone card layout change.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/render_data/portal/portal.css` | Guide feature grid: one column on a phone, two on a tablet, four from 992 px; guide cards stack the mark above the text at phone widths, home unchanged. |
| `tools/tests/test_portal.py` | New phone card test; width test pinned at 992/1280/1600; chip test at eight widths; FAQ measure pinned to 612 px; guide-nav anchors at 390 and 1280. |
| `sdd/changes/0095-guide-nav-targets-tests/record.md` | Adds the reviewed-head run `46241926479` of `772d44f` (oc8 Optional 2). |
| `CHANGELOG.md` | `[Unreleased]` `Fixed` entry. |
| `sdd/changes/0096-portal-guide-followups/record.md` | This record. |

## Tests

`test_guide_cards_use_one_column_and_full_width_text_at_phone_widths` walks the feature grid, the
edition strip, the owner grid and the pipeline on `how-it-works`, `create`, `publishing` and
`contribute` at 320 and 390 px. For every grid it asserts one computed column, and for every card
that the text block starts at the card's content edge (border and padding excluded, ±1 px) and that
the card is at most 420 px tall. It also asserts the page does not overflow.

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
`test_guide_cards_use_one_column_and_full_width_text_at_phone_widths` fails with 80 failures: the
feature grid reports two computed columns, the text offset is 44 px (mark column plus gap) and the
feature cards reach 581 px at 320 px. On the head it passes. The worktree was removed afterwards;
`git status` is clean.

## Commands and results

Run in the hub venv (`source …/hubvenv/bin/activate`, `pip install -e tools`), Python 3.12,
Quarto 1.11.9, Chromium from Playwright:

| Command | Result |
| --- | --- |
| `python -m unittest discover -s tools/tests -p 'test_portal.py' -v` | 40 tests in 157.459s, OK |
| `python -m unittest discover -s tools/tests -p 'test_design*.py'` | 38 tests, OK |
| `make check` | `Ran 689 tests in 1037.525s` — `OK`; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)` |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` (documentation links and currency included) |

The known `NativeMotionBrowserTests` flake from change `0093` did not reproduce, so no rerun was
needed.

CI evidence: the code head is `b339006`; run `46253639434` passed all eight jobs (`checks`,
`publication-build`, the three `edition-preview` jobs, `quickstart`, `template-install` and
`wheel-install`). In `publication-build` the new phone test and the widened width, measure, anchor
and chip tests ran with `Ran 40 tests` and all passed. The docs commit `96374b8` that records it
also passed run `46255301682`, with the same eight jobs.

## Known gaps

- The measurements and the new test are Chromium-only, as every existing portal browser test is.
- At exactly 600 px the phone card layout still applies (it is `max-width: 600px`), so guide feature
  cards are two columns with the mark above the title; the guide grid switches to two columns at the
  same width, which is why the cards are 270 px wide rather than 555 px. The layout is readable and
  tested at 320 and 390 px, the widths the Owner reported.

## Screenshots

`/tmp/claude-1001/-home-ubuntu-github-handbooks-hub/7b4fb8a3-4711-43a8-8238-6b2394596453/scratchpad/0096-shots/`
holds `before/` and `after/` for `how-it-works` and `create` at 320 and 390 px, light and dark.
