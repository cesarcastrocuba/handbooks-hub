# Change 0098 — Guide grids without lonely last-row cards

Implementer: oc7 (OpenCode). Reviewer and merger: a different agent. Branch
`fix/0098-guide-grid-rows` from `main` `eea37fc`. Web only: no manuscript, PDF or Word edition
changes, no version bump, tag or release, and no `STATUS.md` edit.

## Problem

Change `0096` made every guide card keep at least 200 px of text by letting the guide grids
auto-fit tracks of at least `card-readable` (244 px). That floor fixed the narrow text, but with
pure auto-fit the last row lost its population:

- the four owner cards on `how-it-works` were 3 + 1 at 992 px (the fourth card alone);
- the four feature cards on `create` and the four-step pipelines on `publishing` and `contribute`
  were 3 + 1 at 900, 991 and 992 px;
- the five-card edition strip on `how-it-works` and the five-card pipelines were 2 + 2 + 1 at 600
  and 768 px.

The text floor held (all those cards had 217 to 248 px of text), but the goal of change `0094` —
a populated last row — was lost. The auto-fit column count changes at widths that do not line up
with the card count, so no single track floor can keep both rules.

## Decision

- Guide grids use an explicit column count per grid and per breakpoint instead of auto-fit:
  - four-card grids (the owner cards, the `create` feature cards and every four-step pipeline) go
    one column, then 2 × 2 from 600 px, then four in a row from 1120 px;
  - five-card grids (the edition strip and every five-step pipeline) go one column, then 3 + 2 from
    860 px; five in one row is not used because five cards of at least 242 px plus four 14 px gaps
    need 1266 px of grid, more than the 1087 px column, and would leave 174 px of text;
  - the eight-feature grid goes one column, two from 600 px, and four in a row from 1120 px, so
    every row is populated and the rows stay equal.
- `PORTAL_METRICS` gains `columns-three` (860 px) and `columns-four` (1120 px); change `0100`
  later moved them to 880 and 1140 px for scrollbar safety (see its record). The `card-readable`
  token from `0096` is removed: the explicit counts replace its only use. Neither breakpoint is an
  exact 200 px threshold: at 860 px a three-column grid gives 204.33 px of text and at 1120 px a
  four-column grid 204.25 px, which leaves a small margin above the floor (the exact thresholds
  are about 847 and 1103 px).
- At 600 and 768 px a five-card grid uses one full-width column (513 and 633 px of text). Two
  columns would strand the fifth card (2 + 2 + 1) and three columns would leave 133.67 and
  189.67 px of text, below the floor. The floor wins, as the task requires, and this is the
  trade-off recorded below.
- The phone rules are unchanged: below and at 600 px the guide cards stack the mark above the text.
  The home page keeps its base `auto-fit` rule and its markup; only `.portal-guide`-scoped rules
  change.
- The guide-grid browser test now asserts both rules at 320, 390, 600, 768, 900, 991, 992, 1280 and
  1600 px: every card has at least 200 px of text, and a grid with more than one column never ends
  with a single card. The phone assertions (one column, full-width text, height at most 420 px)
  stay at 320 and 390 px.

## Measurement (Chromium, local build of the portal with Quarto 1.11.9)

Rows and the narrowest text column of each grid, before `eea37fc` and after this change. A cell is
`row counts / text width in px`.

### Five-card edition strip and pipelines

| Page | Grid | State | 600 | 768 | 900 | 991 | 992 | 1280 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `how-it-works` | `.edition-strip` | before | 2+2+1 / 228.5 | 2+2+1 / 288.5 | 3+2 / 217.66 | 3+2 / 248 | 3+2 / 248.33 | 3+2 / 311 |
| | | after | 1+1+1+1+1 / 513 | 1+1+1+1+1 / 633 | 3+2 / 217.66 | 3+2 / 248 | 3+2 / 248.33 | 3+2 / 311 |
| `how-it-works` | `.pipeline` | before | 2+2+1 / 228.5 | 2+2+1 / 288.5 | 3+2 / 217.66 | 3+2 / 248 | 3+2 / 248.33 | 3+2 / 311 |
| | | after | 1+1+1+1+1 / 513 | 1+1+1+1+1 / 633 | 3+2 / 217.66 | 3+2 / 248 | 3+2 / 248.33 | 3+2 / 311 |
| `create` | `.pipeline` | before | 2+2+1 / 228.5 | 2+2+1 / 288.5 | 3+2 / 217.66 | 3+2 / 248 | 3+2 / 248.33 | 3+2 / 311 |
| | | after | 1+1+1+1+1 / 513 | 1+1+1+1+1 / 633 | 3+2 / 217.66 | 3+2 / 248 | 3+2 / 248.33 | 3+2 / 311 |
| `publishing` | `.pipeline` | before | 2+2+1 / 228.5 | 2+2+1 / 288.5 | 3+2 / 217.66 | 3+2 / 248 | 3+2 / 248.33 | 3+2 / 311 |
| | | after | 1+1+1+1+1 / 513 | 1+1+1+1+1 / 633 | 3+2 / 217.66 | 3+2 / 248 | 3+2 / 248.33 | 3+2 / 311 |

### Four-card owner, feature and pipeline grids

| Page | Grid | State | 600 | 768 | 900 | 991 | 992 | 1280 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `how-it-works` | `.owner-grid` | before | 2+2 / 226.5 | 2+2 / 286.5 | 2+2 / 352.5 | 2+2 / 398 | 3+1 / 246.33 | 4 / 217.25 |
| | | after | 2+2 / 226.5 | 2+2 / 286.5 | 2+2 / 352.5 | 2+2 / 398 | 2+2 / 398.5 | 4 / 217.25 |
| `create` | `.feature-grid` | before | 2+2 / 228.5 | 2+2 / 288.5 | 3+1 / 217.66 | 3+1 / 248 | 3+1 / 248.33 | 4 / 219.25 |
| | | after | 2+2 / 228.5 | 2+2 / 288.5 | 2+2 / 354.5 | 2+2 / 400 | 2+2 / 400.5 | 4 / 219.25 |
| `publishing` | `.pipeline` (second) | before | 2+2 / 228.5 | 2+2 / 288.5 | 3+1 / 217.66 | 3+1 / 248 | 3+1 / 248.33 | 4 / 219.25 |
| | | after | 2+2 / 228.5 | 2+2 / 288.5 | 2+2 / 354.5 | 2+2 / 400 | 2+2 / 400.5 | 4 / 219.25 |
| `contribute` | `.pipeline` | before | 2+2 / 228.5 | 2+2 / 288.5 | 3+1 / 217.66 | 3+1 / 248 | 3+1 / 248.33 | 4 / 219.25 |
| | | after | 2+2 / 228.5 | 2+2 / 288.5 | 2+2 / 354.5 | 2+2 / 400 | 2+2 / 400.5 | 4 / 219.25 |

### Eight-feature grid

| Page | Grid | State | 600 | 768 | 900 | 991 | 992 | 1280 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `how-it-works` | `.feature-grid` | before | 2+2+2+2 / 228.5 | 2+2+2+2 / 288.5 | 3+3+2 / 217.66 | 3+3+2 / 248 | 3+3+2 / 248.33 | 4+4 / 219.25 |
| | | after | 2+2+2+2 / 228.5 | 2+2+2+2 / 288.5 | 2+2+2+2 / 354.5 | 2+2+2+2 / 400 | 2+2+2+2 / 400.5 | 4+4 / 219.25 |

At 320 and 390 px every guide grid stays one column with the same text widths as `eea37fc` (231 to
303 px); at 1600 px the layout equals 1280 px. No page overflows the viewport at any measured width.

The home page is unchanged: a built diff of `eea37fc` against this head is only `portal.css`, and
`index.html` is byte-identical. Its feature grid keeps its base `auto-fit` and its first-row counts
at 600, 768, 900, 991 and 1280 px (`test_home_feature_grid_keeps_the_base_columns`).

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/render_data/portal/portal.css` | Guide grids use explicit column counts (one/2/3/4) instead of auto-fit; home unchanged. |
| `tools/src/handbook_toolkit/design.py` | `PORTAL_METRICS`: removes `card-readable`, adds `columns-three` (860 px) and `columns-four` (1120 px). |
| `tools/tests/test_portal.py` | The guide-grid test now asserts, at every width, the 200 px text floor and that no multi-column grid ends with a single card. |
| `sdd/changes/0096-portal-guide-followups/record.md` | Names the final head `f976708` and run `46266935486` (scope item 3). |
| `CHANGELOG.md` | `[Unreleased]` `Fixed` entry. |
| `sdd/changes/0098-guide-grid-rows/record.md` | This record. |

## Tests

`test_every_guide_grid_keeps_a_readable_text_column` walks the feature grid, the edition strip, the
owner grid and the pipeline on `how-it-works`, `create`, `publishing` and `contribute` at 320, 390,
600, 768, 900, 991, 992, 1280 and 1600 px. It reads each grid's computed column count and the cards
per row, then asserts:

- every card's title and text are at least 200 px wide;
- when the grid has more than one column, the last row has more than one card;
- at 320 and 390 px: one column, one card per row, text starting at the card's content edge
  (within 1 px) and a card no taller than 420 px;
- the page does not overflow.

### Proof that the new test catches the bug

In a scratch worktree at `eea37fc` with only this test file copied in and the worktree's toolkit
installed editable, `test_every_guide_grid_keeps_a_readable_text_column` fails with **18**
failures:

- 8 failures from `2 columns leave a single card in the last row: [2, 2, 1]` — the five-card
  edition strip and pipelines at 600 and 768 px;
- 10 failures from `3 columns leave a single card in the last row: [3, 1]` — the `create` feature
  grid and the four-step pipelines at 900/991/992 px, and the owner grid at 992 px.

On this head the test passes. The worktree was removed and the hub venv reinstalled editable
afterwards; `git status` is clean.

## Commands and results

Run in the hub venv (`source …/hubvenv/bin/activate`, `pip install -e tools`), Python 3.12,
Quarto 1.11.9, Chromium from Playwright:

| Command | Result |
| --- | --- |
| `python -m unittest discover -s tools/tests -p 'test_portal.py' -v` | 40 tests in 161.751s, OK |
| `make check` | `Ran 689 tests in 1082.055s` — `OK`; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)` |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` (documentation links and currency included) |

The known `NativeMotionBrowserTests` flake from change `0093` did not reproduce, so no rerun was
needed.

CI evidence: the code/docs head `64daea9` passed run `46274801440`; all eight jobs succeeded
(`checks`, `publication-build`, the three `edition-preview` jobs, `quickstart`, `template-install`
and `wheel-install`). The later commits `7432482` and `b64f6bb` are docs-only and change no built
file. In `publication-build` the extended `test_every_guide_grid_keeps_a_readable_text_column`
passed with `Ran 40 tests`.

## Known gaps

- The measurements and the test are Chromium-only, as every existing portal browser test is.
- At 600 to 859 px the five-card grids are one full-width column: two columns would strand the
  fifth card and three columns would leave 134 to 190 px of text. This is the deliberate trade-off
  required by preferring the 200 px text floor.
- The explicit breakpoints sit slightly after the exact 200 px thresholds (about 847 px for three
  columns and 1103 px for four), so a 13 to 17 px band uses fewer columns than could fit. The margin
  did not cover a 15 px classic scrollbar: at 860 and 1120 px the narrowest card text fell to
  199.33 and 198.5 px in a headed browser window. Change `0100` moved the breakpoints to 880 and
  1140 px (206 and 203.5 px with the scrollbar); this record keeps the measurements of `0098`.
- At exactly 600 px the phone card rules still apply (`max-width: 600px`), so four-card grids use
  the stacked mark layout in two columns (226.5 to 228.5 px of text), while five-card grids are one
  column.
- The 200 px floor is asserted as a literal in the test, not a token; the measurement subtracts the
  card padding and borders from the live card geometry, so a change to `card-padding` or `rule`
  cannot silently shrink the text without failing the test.

## Screenshots

`/tmp/claude-1001/-home-ubuntu-github-handbooks-hub/7b4fb8a3-4711-43a8-8238-6b2394596453/scratchpad/0098-shots/`
holds `before/<page>-<width>-<scheme>.png` and `after/<page>-<width>-<scheme>.png` for
`how-it-works`, `create`, `publishing` and `contribute` at 600, 768, 900, 992 and 1280 px, in light
and dark (40 images per directory, full page).
