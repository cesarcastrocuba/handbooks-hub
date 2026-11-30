# Change 0105 — Catalog update for several books at once

Implementer: oc9 (OpenCode). Reviewer and merger: a different agent. Branch
`feat/0105-catalog-batch` from `main` `93fce09`. No manuscript, PDF or Word change, no version bump,
tag or release, and no `STATUS.md` edit.

## Problem

`catalog-update.yml` took one `slug`/`tag` pair per run but then verified every listed release,
including that each live reading site serves the listed release's HTML. When two books are released
and redeployed at once, the first one-book run compares the other book's live site with its old
listing and fails with `remote asset exceeds its allowed byte limit` (runs 46413814098 and
46413818907). PR 174 worked around it by applying both releases locally and verifying the combined
catalog. Issue 175 asks for that batch path in the workflow; option 1 is preferred and option 2 (a
documented manual procedure) is the minimum.

## Decision

- The two inputs `slug` and `tag` are replaced by one `releases` input: one or more `slug=tag`
  pairs, separated by commas or whitespace. One pair is the old single-book run; several pairs are
  the batch. The change is documented in `docs/catalog-automation.md`,
  `docs/operations-runbook.md`, `README.md` and the `[Unreleased]` changelog. Workflow dispatch is
  manual, so no external caller depends on the old input names.
- Input parsing moves into `update_catalog.parse_releases`, so it is unit-testable without a
  workflow. It validates the whole batch before anything is applied: every pair is exactly
  `slug=tag`; the tag is an exact stable `vMAJOR.MINOR.PATCH` (`parse_tag`); the slug is an
  existing catalog book; and a slug appears at most once. One bad pair fails the run with no file
  written.
- A new `update_catalog.py plan` command prints one `slug<TAB>tag<TAB>source-repo` line per pair.
  The workflow uses it to resolve every source repository, then fetches each release object and
  applies each pair in order with the existing `apply` command. `apply` still validates the catalog
  before and after each change.
- `catalog_verification` and `make full` run once, on the combined catalog, as issue 175 requires.
  A pair that is already listed is a no-op, and the run pushes nothing when the combined catalog is
  unchanged.
- The publish job pushes one branch `catalog/batch-<run-id>` with a single commit that lists every
  pair. Branch names are no longer `catalog/<slug>-<tag>`; `README.md` and the recovery steps are
  updated. The existing safety checks stay: a real run only from `main`, the branch must not exist,
  only `catalog/catalog.json` may change, every action is pinned to a full commit, the global and
  `prepare` permissions stay `contents: read`, and `publish` keeps `contents: write` and
  `actions: write` only. `dry_run` keeps its `true` default.
- No expression is added inside a `run:` script; the batch is passed through the `RELEASES` env
  variable, as before. The workflow hardening tests still pass.

## Files

| File | Change |
| --- | --- |
| `tools/scripts/update_catalog.py` | `ReleaseRequest`, `parse_releases`, the `plan` command and its usage text. |
| `.github/workflows/catalog-update.yml` | One `releases` input; validate the batch, fetch each release, apply each pair, verify once; one `catalog/batch-<run-id>` branch and commit. |
| `tools/tests/test_update_catalog.py` | `ParseReleasesTests`, CLI `plan` tests and workflow tests for the batch input and the plan-before-apply order. |
| `docs/catalog-automation.md` | Batch input, examples, combined verification, branch naming and new rejection rules. |
| `docs/operations-runbook.md` | New section 3.3: the batch procedure and the manual fallback. |
| `README.md` | Branch naming `catalog/batch-<run-id>`. |
| `CHANGELOG.md` | `[Unreleased]` `Changed` entry. |
| `sdd/changes/0105-catalog-batch/record.md` | This record. |

## Commands and results

Run in the worktree venv (`.venv`, Python 3.12.3, `pip install -r requirements-dev.txt`).

| Command | Result |
| --- | --- |
| `python -m unittest discover -s tools/tests -p 'test_update_catalog.py' -v` | 54 tests, `OK` |
| `python tools/scripts/update_catalog.py plan --catalog catalog/catalog.json --releases 'solutions-architecture-handbook=v6.0.2, handbook-authoring-and-publishing=v0.6.1'` | Prints both pairs with their source repositories; exits 0 |
| `make check` | `Ran 732 tests in 2302.325s`, `OK (skipped=18)`; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)` |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` (documentation links and currency included) |

The known `NativeMotionBrowserTests` flake did not reproduce; no rerun was needed.

## CI evidence

The head `c310731` passed run `46442242721`; all eight jobs succeeded: `checks`, `publication-build`,
`quickstart`, `template-install`, `wheel-install` and the three `edition-preview` jobs.

## Dry-run evidence

Run `46442255853` on `feat/0105-catalog-batch` at head `c310731`, dispatched with
`releases='solutions-architecture-handbook=v6.0.2, handbook-authoring-and-publishing=v0.6.1'` and
`dry_run=true`. The `prepare` job succeeded: it resolved both pairs, reported
`no-op: solutions-architecture-handbook already lists v6.0.2` and
`no-op: handbook-authoring-and-publishing already lists v0.6.1`, then `release verification: OK`,
`make full` (`Ran 732 tests`, `OK (skipped=80)`, `VERIFY (full): 7 check(s), 0 problem(s)`) and
`Nothing was pushed (dry run: true)`. The `publish` job was skipped.

## Known gaps

- The batch order is the order given in `releases`; the combined result is independent of the order
  because each book is independent, but the printed messages follow the input order.
- The branch name uses `github.run_id`, so it is traceable to the run but not descriptive. The
  branch must not already exist, as before.
- A real (non-dry) batch run for the two current releases was not performed: both are already
  listed (`v6.0.2`, `v0.6.1`), so the dry run proves the no-op path only. The update path is covered
  by the unit tests and by the apply-per-pair design reused from the single-book workflow.
- The workflow is still manual-only; no cross-repository credential is stored.
