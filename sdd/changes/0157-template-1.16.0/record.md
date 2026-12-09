# Change 0157 — Template 1.16.0

Implementer: Claude (project thread). Reviewer: see the pull request. Branch
`claude/project-thread-n8c4un` from `main` after PR 238 (`7bbb285`). Decision: `HUB-DEC-063`.

## Change

- `template/book/book.yaml`, `requirements.txt` and `README.md` pin toolkit `0.23.0`
  (`7bbb285c507274f32ec2dbfaca16f191687f571e`); template version `1.16.0`. The release workflow
  and README changes of change `0155` (GitHub edition, `read` branch) ship with it.
- Portal pages that state the pins (`agents.qmd`, `stack.qmd`) and their tests (`test_portal`,
  `test_template`).
- `docs/book-upgrade.md` example 0.22.x to 0.23.0; README, architecture, design, implementation
  plan, `CHANGELOG.md` `[1.16.0]` and `STATUS.md` (toolkit and template rows).
- No PDF or Word builder changed.

## Commands and results

| Command | Result |
| --- | --- |
| `python -m unittest tools.tests.test_doc_currency tools.tests.test_portal tools.tests.test_export_template` | OK |
| `python -m unittest tools.tests.test_template` | 2 failures from missing `qpdf` in the cloud container; CI installs it |
| Full suite (`make check`) | Run by CI on the pull request (owner decision on long runs) |

## Known gaps

- `toolkit-v0.23.0` is created by the `toolkit-release` workflow of change `0158` after the merge;
  `template-v1.16.0` in `handbooks-template` still needs the Owner: cloud sessions cannot push tags.
  The mirror commit to `handbooks-template` follows the merge.
