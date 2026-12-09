# Change 0160 — Release workflows: SIGPIPE fix

Implementer: Claude (project thread). Reviewer: see the pull request. Decision: `HUB-DEC-064`
(unchanged).

## Problem

The first `toolkit-release` run (48327636924, `version=0.23.0`, `sha=7bbb285`) failed in its check
step with exit code 141 and created nothing. `git show "$TARGET:file" | sed … | head -1` under
`set -o pipefail`: `head` exits after one line and `git show` dies with SIGPIPE. The template
workflow has the same pattern.

## Change

- `.github/workflows/toolkit-release.yml` and `template/book/.github/workflows/template-release.yml`
  write each file at the commit to `$RUNNER_TEMP`, then read it with `sed -n '/re/{s//…/p;q}'` and
  `awk` on the file. No pipe from `git show` remains.

## Commands and results

| Command | Result |
| --- | --- |
| The fixed check commands run locally under `set -euo pipefail` against `7bbb285` and `template/book` | `0.23.0 0.23.0`, 13 lines of notes, `1.16.0`, `0.23.0`; exit 0 |
| `python -m unittest tools.tests.test_toolkit_release_workflow tools.tests.test_template.TemplateWorkflowTests tools.tests.test_workflow_pins` | OK |
