# Change 0162 — Toolkit 0.23.1

Implementer: Claude (project thread). Reviewer: see the pull request. Branch
`claude/project-thread-440fq0`, in the same pull request as change `0161`. Decision: `HUB-DEC-065`.

## Change

- Version `0.23.1` in `tools/pyproject.toml`, `handbook_toolkit/__init__.py`, the portal stack page
  and the tests that state it (`test_build`, `test_cli`).
- `CHANGELOG.md` `[0.23.1]`: changes `0158`, `0160` and `0161`.
- README, architecture, design, implementation plan and `STATUS.md` state `0.23.1` prepared and
  `0.23.0` tagged.
- No source change apart from the version strings and change `0161`.

## Commands and results

| Command | Result |
| --- | --- |
| `make verify-full` | 7 checks, 0 problems |
| `test_build` | not run here (long); CI is the gate |

## Known gaps

- The tag `toolkit-v0.23.1` follows the merge, through the `toolkit-release` workflow.
