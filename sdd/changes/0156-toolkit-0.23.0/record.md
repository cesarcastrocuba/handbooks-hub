# Change 0156 — Toolkit 0.23.0

Implementer: Claude (project thread). Reviewer: see the pull request. Branch
`claude/project-thread-n8c4un` from `main` after PR 237. Decision: `HUB-DEC-063`.

## Change

- Version `0.23.0` in `tools/pyproject.toml`, `handbook_toolkit/__init__.py`, the portal stack page
  and the tests that state it (`test_build`, `test_cli`).
- `CHANGELOG.md` `[0.23.0]`: change `0155` (PR 237), the GitHub edition.
- README, architecture, design and implementation plan state `0.23.0` prepared.
- `STATUS.md` Toolkit row; `HUB-DEC-063` records the Owner's approval.
- No source change apart from the version strings. No PDF or Word builder changed.

## Commands and results

| Command | Result |
| --- | --- |
| `make verify-full` | 7 checks, 0 problems |
| `unittest` on `test_cli`, `test_doc_currency`, `test_portal` | OK |
| `test_build` | not run here (long); CI is the gate |

## Known gaps

- The tag `toolkit-v0.23.0` follows the merge; template `1.16.0` pins it in its own change.
