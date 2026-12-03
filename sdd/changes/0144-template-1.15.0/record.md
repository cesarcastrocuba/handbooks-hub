# Change 0144 — Template 1.15.0

Implementer: Claude (hub coordinator). Reviewer: Codex. Branch `release/0144-template-1.15.0` from
`main` `15146e1`. Decision: `HUB-DEC-059`.

## Change

- `template/book/book.yaml` `toolkit: "0.22.0"`; `requirements.txt` pins
  `15146e18a77bb97f4b2927de0c8cc356c35bb617` (`toolkit-v0.22.0`); template README `1.15.0`.
- Portal pages (`agents.qmd`, `stack.qmd`) and the tests that state the pins.
- README, architecture, design, implementation plan, `docs/book-upgrade.md` (0.21.0 to 0.22.0),
  CHANGELOG `[1.15.0]`, STATUS Toolkit (tagged) and Template rows.
- No other template file changes.

## Commands and results

| Command | Result |
| --- | --- |
| `python -m unittest test_doc_currency test_cli test_template` (hub venv) | OK |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` |

## Known gaps

- The tag `template-v1.15.0` and the mirror export follow the merge; the book editions follow
  (`HUB-DEC-059`).
