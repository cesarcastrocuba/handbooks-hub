# Change 0146 — Toolkit 0.22.1

Implementer: Claude (hub coordinator). Reviewer: Codex. Branch `release/0146-toolkit-0.22.1` from
`main` `8dbcaca`. Decision: `HUB-DEC-060`.

## Change

- Version `0.22.1` in `tools/pyproject.toml`, `handbook_toolkit/__init__.py`, the portal stack page
  and the tests that state it (`test_build`, `test_cli`).
- `CHANGELOG.md` `[0.22.1]`: change `0145` (PR 224, merge `8dbcaca`).
- README, architecture, design and implementation plan state `0.22.1` prepared and template
  `1.15.0` tagged.
- `STATUS.md` Toolkit row; `HUB-DEC-060` records the Owner's "Dale caña".
- No source change apart from the version strings. No PDF or Word builder changed.

## Commands and results

| Command | Result |
| --- | --- |
| `python -m unittest test_doc_currency test_cli test_build` (hub venv) | 56 tests OK |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` |

## Known gaps

- The tag `toolkit-v0.22.1` follows the merge; template `1.15.1` and the book editions follow it
  (`HUB-DEC-060`).
