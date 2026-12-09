# Change 0158 — Toolkit release workflow

Implementer: Claude (project thread). Reviewer: see the pull request. Branch
`claude/project-thread-n8c4un`, in the same pull request as change `0157`. Decision: `HUB-DEC-064`.

## Change

- `.github/workflows/toolkit-release.yml`: manual (`workflow_dispatch`) from `main`, inputs
  `version`, `sha` (full commit, default head of `main`) and `dry_run` (default `true`). It checks
  that the commit is on `main`, that `tools/pyproject.toml` and `handbook_toolkit.__version__` name
  the version, that `CHANGELOG.md` has its section and that `toolkit-vX.Y.Z` does not exist, then
  runs `gh release create` with that section as the notes. Only the job has `contents: write`.
- `tools/tests/test_toolkit_release_workflow.py`: manual trigger, permissions, main-only guard,
  checks before the release, dry run creates nothing, no `--force`.
- `docs/operations-runbook.md` "Toolkit release"; workflow lists in README, architecture and
  codebase guide; `CHANGELOG.md` `[Unreleased]`; `docs/decisions.md` `HUB-DEC-064`.

## Commands and results

| Command | Result |
| --- | --- |
| `python -m unittest tools.tests.test_toolkit_release_workflow tools.tests.test_workflow_pins tools.tests.test_workflow_system_dependencies` | 11 tests OK |
| The changelog `awk` extraction run against `7bbb285` for `0.23.0` | Prints the `[0.23.0]` section |
| Workflow run on GitHub | Not run: it can only be dispatched after the merge |

## Known gaps

- The template tag lives in `handbooks-template`; the workflow token cannot write there.
- First use after the merge: `toolkit-v0.23.0` at `7bbb285c507274f32ec2dbfaca16f191687f571e`
  (approved by `HUB-DEC-063`).
