# Change 0159 — Template release workflow

Implementer: Claude (project thread). Reviewer: see the pull request. Branch
`claude/project-thread-n8c4un`, in the same pull request as changes `0157` and `0158`.
Decision: `HUB-DEC-064`.

## Change

- `template/book/.github/workflows/template-release.yml`: manual (`workflow_dispatch`) from
  `main`, inputs `version`, `sha` and `dry_run` (default `true`). The job runs only when
  `github.event.repository.is_template` is true, so it acts in `handbooks-template` and does nothing
  in a book created from it. It checks that the commit is on `main`, that `README.md` says
  `# Book template X.Y.Z` and that `template-vX.Y.Z` does not exist, then runs
  `gh release create` with a short note naming the pinned toolkit and linking the hub changelog.
- `tools/tests/test_template.py`: four template workflows; the new workflow's trigger, guard,
  permissions, checks and dry run.
- `template/book/README.md` workflow table; `docs/template-distribution.md` (procedure and
  verification) and `docs/operations-runbook.md`; `CHANGELOG.md` `[1.16.0]`; `HUB-DEC-064`.

## Commands and results

| Command | Result |
| --- | --- |
| `python -m unittest tools.tests.test_template.TemplateWorkflowTests tools.tests.test_workflow_pins tools.tests.test_doc_currency` | 42 tests OK |
| Workflow run in `handbooks-template` | Not run: it exists there only after the 1.16.0 mirror export |

## Known gaps

- Books already on template 1.16.0 (sample, SA, SW, EA) do not carry the file; it would do nothing
  there anyway.
