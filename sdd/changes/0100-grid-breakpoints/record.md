# Change 0100 — Scrollbar-safe guide-grid breakpoints and count-independent pipelines

Implementer: oc10 (OpenCode). Reviewer and merger: a different agent. Branch
`fix/0100-grid-breakpoints` from `main` `dfb6357`. CSS, portal markup and tests only: no manuscript,
PDF or Word edition changes, no version bump, tag or release, and no `STATUS.md` edit. Follow-up of
issue #165 (Minor 1 and Optional 2 of the PR 164 review).

## Problem

Change `0098` gave every guide grid an explicit column count, but two flaws remained:

1. `columns-three: 860px` and `columns-four: 1120px` are matched against the viewport including a
   classic scrollbar, while the grid lays out in the client width. A 15 px scrollbar costs 5 px per
   column at three columns and 3.75 px at four, more than the 4.33 px and 2.25 px margins the
   breakpoints left. In a headed browser window the narrowest card text was 199.33 px at 860–861 px
   and 198.5 px at 1120–1125 px, under the 200 px floor. Headless Chromium hides scrollbars, so the
   nine-width test could not see it.
2. `.pipeline:has(> :nth-child(5))` and its negation coupled the columns to the exact card count: a
   3-card pipeline was `2 + 1` at 600–1119 px, a 7-card one `3 + 3 + 1` at 860 px and up.

## Decision

### Breakpoints

- `PORTAL_METRICS` moves `columns-three` to 880 px and `columns-four` to 1140 px. With a 15 px
  scrollbar the narrowest text is then 206 px at 880 and 203.5 px at 1140 (205.5 px for the `create`
  feature cards and 4-step pipelines), so the floor no longer depends on the scrollbar being hidden.
  A 17 px Windows scrollbar costs 0.66 px more per three-column card and 0.5 px per four-column
  card, still above 200.
- No other breakpoint changes; `phone` stays at 600 px, so below and at 600 px the phone card rules
  and single-column five-card grids are unchanged.

### Pipelines

- Pipelines take their column count from an arity modifier in the markup, not from the number of
  children: `.pipeline--three`, `--four`, `--five`, `--six`, `--seven`.
- Layouts: three steps fill one row from 880 px; four go `2 × 2` from 600 and four in a row from
  1140; five go `3 + 2` from 880; six go `2 × 3` from 600 and `3 × 3` from 880; seven stay one
  column until 1140, then `4 + 3`. Every last row has at least two cards.
- An unlabelled pipeline falls back to one column, which cannot leave a lonely card, so an unknown
  card count degrades to a full-width stack instead of a broken last row.
- The four portal pipelines get `pipeline--five` (`how-it-works`, `create`, `publishing`) and
  `pipeline--four` (`publishing`, `contribute`). The structural test asserts each rendered
  pipeline's modifier matches its step count.

### Tests and records

- The guide-grid test runs 13 widths: the nine standard widths plus 860/880 and 1120/1140. For every
  multi-column grid it additionally asserts that the narrowest text minus `15 / columns` stays at
  least 200 px, which is the headed scrollbar result headless Chromium cannot measure.
- A new browser test clones real step cards into a real guide page for 3, 4, 5, 6 and 7 steps at the
  same 13 widths and asserts the last-row and text rules, including the 15 px reservation.
- The `0098` record's scrollbar claim and its "final head" line are corrected: the code/docs head is
  `64daea9`, and `7432482` / `b64f6bb` are docs-only.

## Measurement

Headed Chromium under Xvfb on Linux, where a 15 px classic scrollbar makes `clientWidth` 15 px
smaller than the viewport. Quarto 1.11.9, Playwright 1.60.0, light theme. `before` is `dfb6357`,
`after` is this change.

### The four boundary widths

| Viewport | Client | Before: narrowest text | After: narrowest text | After layout |
| --- | --- | --- | --- | --- |
| 860 | 845 | **199.33** (5-card 3 columns) | **325** (5-card 1 column) | below the 3-column breakpoint |
| 880 | 865 | 206 (5-card 3 + 2) | 206 (5-card 3 + 2) | new 3-column breakpoint |
| 1120 | 1105 | **198.5** (owner 4 columns) | **286** (4-card 2 × 2) | below the 4-column breakpoint |
| 1140 | 1125 | 203.5 (4-card 4 columns) | 203.5 (4-card 4 columns) | new 4-column breakpoint |

### The nine standard widths (headed, 15 px scrollbar)

| 320 | 390 | 600 | 768 | 900 | 991 | 992 | 1280 | 1600 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 216 | 286 | 219 | 279 | 212.66 | 243 | 243.33 | 217.25 | 217.25 |

Every guide grid at every width has a populated last row (no multi-column grid ends with one card),
no page overflows, and the narrowest text is at least 200 px. The same widths were already above the
floor before this change; only the four boundary widths moved.

### Pipeline card counts (headed, 15 px scrollbar)

A cell is `columns / row counts / narrowest text in px`.

| Steps | 320 | 600 | 880 | 1140 | 1280 |
| --- | --- | --- | --- | --- | --- |
| 3 | 1 / 1+1+1 / 218 | 1 / 1×3 / 498 | 3 / 3 / 206 | 3 / 3 / 292.66 | 3 / 3 / 311 |
| 4 | 1 / 1×4 / 218 | 2 / 2+2 / 221 | 2 / 2+2 / 337 | 4 / 4 / 205.5 | 4 / 4 / 219.25 |
| 5 | 1 / 1×5 / 218 | 1 / 1×5 / 498 | 3 / 3+2 / 206 | 3 / 3+2 / 292.66 | 3 / 3+2 / 311 |
| 6 | 1 / 1×6 / 218 | 2 / 2+2+2 / 221 | 3 / 3+3 / 206 | 3 / 3+3 / 292.66 | 3 / 3+3 / 311 |
| 7 | 1 / 1×7 / 218 | 1 / 1×7 / 498 | 1 / 1×7 / 730 | 4 / 4+3 / 205.5 | 4 / 4+3 / 219.25 |

At 860 a five-step pipeline is one column and at 1120 a four-step pipeline is `2 × 2` — the
counts below the moved breakpoints. These differ from the base, which had three columns at 860
and four at 1120 (the `Before` column above and `portal.css` at `dfb6357`); the full run covers
all 13 widths.

The home page is unchanged: `index.html` is byte-identical to `dfb6357` when both builds use the
same catalog and star counts, and the built diff is `portal.css` plus the four guide HTML files that
carry the new pipeline modifiers. FAQ and Design are byte-identical. The absolute hash is not a
reproducible constant: the portal reads the GitHub star counts at build time, so two builds of the
same commit can hash differently; the identity claim is the base/head comparison, not a fixed
value.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/design.py` | `PORTAL_METRICS`: `columns-three` 880 px, `columns-four` 1140 px. |
| `tools/src/handbook_toolkit/render_data/portal/portal.css` | New breakpoints; pipeline columns from the arity modifier instead of `:has(:nth-child(5))`. |
| `tools/src/handbook_toolkit/render_data/portal/*.qmd` | `pipeline--four` / `pipeline--five` on the four guide pages. |
| `tools/tests/test_portal.py` | 13 widths, 15 px scrollbar reservation, parametrised 3–7 step pipeline test, modifier/arity structure check. |
| `sdd/changes/0098-guide-grid-rows/record.md` | Corrected scrollbar claim and final-head line. |
| `sdd/changes/0100-grid-breakpoints/record.md` | This record. |
| `CHANGELOG.md` | `[Unreleased]` `Fixed` entry (change `0100`, issue 165). |

## Tests

`test_every_guide_grid_keeps_a_readable_text_column` now walks 320, 390, 600, 768, 860, 880, 900,
991, 992, 1120, 1140, 1280 and 1600 px. For every grid it asserts the 200 px floor, the 15 px
scrollbar reservation on multi-column grids, the populated last row, the phone rules at 320/390 px,
and no overflow. `test_every_pipeline_card_count_keeps_its_last_row_populated` clones real step
cards into a real guide page for 3–7 steps at the same 13 widths and applies the same rules.
`test_guide_pages_show_actions_steps_and_features` now checks class lists and asserts that each
rendered pipeline's `pipeline--<arity>` matches its `<li>` count.

### Proof that the tests catch the defects

- On `dfb6357` with only the head test file copied in, `test_every_guide_grid_keeps_a_readable_text_column`
  fails **5** times: four at 860 px (`199.328125 not greater than or equal to 200` for the edition
  strip and the pipelines on `how-it-works`, `create` and `publishing`) and one at 1120 px
  (`198.5 not greater than or equal to 200` for the owner grid). On this head it passes.
- Adding `.pipeline--three` to the two-column rule makes the new pipeline test fail **3** times
  (`600`, `768`, `860`: `3 cards on 2 columns leave a single card in the last row: [2, 1]`); the
  rule was restored and `git status` is clean.
- The headed run above is the real-browser proof; the test's `15 / columns` reservation reproduces
  it deterministically in headless Chromium.

## Commands and results

Run in the shared hub venv (`source …/hubvenv/bin/activate`, `pip install -e tools`), Python 3.12,
Quarto 1.11.9, Chromium from Playwright:

| Command | Result |
| --- | --- |
| `python -m unittest discover -s tools/tests -p 'test_portal.py' -v` | `Ran 41 tests in 121.699s` — `OK` |
| `make check` | `Ran 690 tests in 858.319s` — `OK`; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)` |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` (documentation links and currency included) |

The known `NativeMotionBrowserTests` flake from change `0093` did not reproduce, so no rerun was
needed.

## CI evidence

The reviewed head `63da405` passed run `46296538784`; all eight jobs succeeded (`checks`,
`publication-build`, the three `edition-preview` jobs, `quickstart`, `template-install` and
`wheel-install`). In `publication-build` job `141451696043`:

```
test_every_guide_grid_keeps_a_readable_text_column (test_portal.QuartoPortalTests.…) ... ok
test_every_pipeline_card_count_keeps_its_last_row_populated (test_portal.QuartoPortalTests.…) ... ok
Ran 41 tests in 55.168s
OK
```

The earlier docs commit `ddecc14` (run `46294894645`) also passed; the review followed that run and
`63da405` is the reviewed head. The record-correction commit is docs-only and changes no built
file.

## Known gaps

- The measurements and the tests are Chromium-only, as every portal browser test is. The scrollbar
  proof is a headed Chromium run on X11 with a 15 px scrollbar; Windows can use 17 px, which still
  clears the floor (205.3 px at 880, 203 px at 1140).
- At 601–879 px a 3-step pipeline is one column and at 601–1139 px a 7-step pipeline is one column:
  two columns would leave `2 + 1` and `2 + 2 + 2 + 1`, three columns `3 + 3 + 1`. This is the price
  of the 200 px floor and the populated-last-row rule; no current guide page has 3 or 7 steps.
- The 15 px scrollbar reservation is a literal in the test, like the 200 px floor; the measurement
  subtracts the live card padding and borders, so a token change cannot silently shrink the text.
- An unlabelled pipeline is one column by design. A page that adds a pipeline must set its arity
  modifier; the structural test catches a missing modifier on the pages that exist.
- The structural check accepts a duplicated, conflicting modifier such as
  `pipeline--four pipeline--five`: it only asserts that the modifier matching the step count is
  present. The guide-grid browser test would expose the wrong layout on an existing page (at 900 px
  a four-step pipeline would take the `--five` three-column rule and leave `3 + 1`), but no test
  asserts that a pipeline carries exactly one modifier.
- The moved breakpoint bands are covered by the `15 / columns` reservation rather than a second
  headed browser run in CI; a change to the 15 px assumption would need the headed run repeated.
