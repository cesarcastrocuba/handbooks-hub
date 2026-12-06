# Change 0151 — Toolkit 0.22.2

Implementer: Claude (DocForge coordinator). Reviewer: see the pull request. Branch
`release/0151-toolkit-0.22.2` from `main` `f515854`. Decision: `HUB-DEC-061`.

## Change

- Version `0.22.2` in `tools/pyproject.toml`, `handbook_toolkit/__init__.py`, the portal stack page
  and the tests that state it (`test_build`, `test_cli`).
- `CHANGELOG.md` `[0.22.2]`: change `0150` (PR 231, merge `f515854`).
- README, architecture, design and implementation plan state `0.22.2` prepared and template
  `1.15.1` tagged.
- `STATUS.md` Toolkit row; `HUB-DEC-061` records the Owner's approval.
- No source change apart from the version strings. No PDF or Word builder changed.

## Commands and results

| Command | Result |
| --- | --- |
| `python -m unittest test_doc_currency test_cli test_build` (hub venv) | 56 tests OK |

## Known gaps

- The tag `toolkit-v0.22.2` follows the merge. The template and the book editions pick it up in
  their own changes; DocForge pins it in its own repository.
