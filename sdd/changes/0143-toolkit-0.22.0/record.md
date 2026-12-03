# Change 0143 — Toolkit 0.22.0

Implementer: Claude (hub coordinator). Reviewer: Codex. Branch `release/0143-toolkit-0.22.0` from
`main` `d1d9545`. Decision: `HUB-DEC-059`.

## Change

- Version `0.22.0` in `tools/pyproject.toml`, `handbook_toolkit/__init__.py`, the portal stack page
  and the tests that state it (`test_build`, `test_cli`).
- `CHANGELOG.md` `[0.22.0]`: change `0142` (PR 220, merge `d1d9545`, `HUB-DEC-058`).
- README, architecture, design and implementation plan state `0.22.0` prepared and template
  `1.14.0` tagged.
- `STATUS.md` Toolkit row; `HUB-DEC-059` records the Owner's "ok para todo".
- No source change apart from the version strings. No PDF or Word builder changed.

## Commands and results

| Command | Result |
| --- | --- |
| `python -m unittest test_doc_currency test_cli test_build` (hub venv) | 56 tests OK |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` |

## Known gaps

- The tag `toolkit-v0.22.0` follows the merge; template `1.15.0` and the book editions follow it
  (`HUB-DEC-059`).
