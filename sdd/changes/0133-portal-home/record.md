# Change 0133 — Portal home on the guides' title scale; quiet star counts

Implementer: Claude. Reviewer: a different agent (Codex or Agy). Branch `feat/0133-portal-home`,
stacked on `feat/0132-search-palette` (change `0132`). This is step 6 of the design plan the Owner
approved on 2026-12-02 ("apruebo todo").

Write set:

- `render_data/portal/portal.css`;
- `design/tokens.json` and `schemas/design-tokens.schema.json`;
- `stars.py`;
- `tools/scripts/visual_audit.py`;
- `tools/tests/test_stars.py` and `test_portal.py`;
- `docs/design.md`, `docs/operations-runbook.md`, `docs/book-upgrade.md` and `CHANGELOG.md`;
- `sdd/changes/0129-design-scale/record.md` (review follow-up);
- this record.

## Context

- **B1.** The portal home and the guides looked like different sites. The home title used its own
  `clamp(1.75rem, 3.2vw, 2.5rem)` at weight 700, which measured 40 px against the guides' 48 px at
  weight 600. The rail and the phone bars were aligned by change `0130`; the title scale was the
  remaining difference.
- **B3.** "★ Star · 0" showed on every page. The audit's fix: show only the link while the count is
  low, with a configurable threshold.

## Change

- **B1.** The home title keeps only its 22 ch measure (`hero_measure_ch`). Its size and weight now
  come from the same page-title rules as the guides and the books: 48 px at weight 600 on a desktop
  and 32 px on a phone. The three hero size tokens (`hero_min_rem`, `hero_max_rem`,
  `hero_fluid_vw`) had no other user, so they are removed from `tokens.json` and the schema.
- **B3.** `stars.shown()` drops a count below `stars.minimum_shown()`. The threshold is 10 by
  default; `HANDBOOK_STAR_MIN` overrides it, a negative value counts as 0 and a non-number keeps
  10. The navbar text, the card link and the accessible name all use the shown count, so a link
  below the threshold reads "★ Star" and its name has no number. This refines `HUB-DEC-046` (the
  star link with its count) under the Owner's approval of the audit plan; the count is still read
  and refreshed as before.
- `KNOWN_GAPS` is now empty: `--strict` fails on any contract check.

## Evidence

| Command | Result |
| --- | --- |
| `visual_audit.py capture --strict` (portal from this branch, book site of `0132`) | exit 0; all 16 checks pass; no known gaps |
| B1 detail | home and guide titles are both 48 px / 600 on a desktop and 32 px / 600 on a phone |
| `unittest test_stars test_design test_design_conformance test_visual_audit` | 65 tests OK |
| `unittest test_reference_docx test_table_fit test_web_lists test_numbering_parity` | OK (the token change reaches no DOCX or Typst output) |

The book site is unchanged by this step: local builds read no star count.

`make check` and `make full` were not run locally on this branch; the CI `checks` job runs them.

## Follow-up from the PR 203 review

Agy approved PR 203 with two Minor findings, fixed here so that PR 203 keeps its approved head:

- `CHANGELOG.md` now limits the `--z-*` sentence to `handbook.css` and `reading.css`. The portal's
  `z-index: 0` and `1` in `portal.css` stack a track under its chips inside one component; they are
  not page layers.
- The 0129 record gives the unit-test count before (51) and after (58) the rebase onto PR 201.
