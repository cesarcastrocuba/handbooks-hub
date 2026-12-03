# Change 0141 — Template 1.14.0

Implementer: Claude. Reviewer: a different agent (Codex). Branch `release/0141-template-1.14.0` from
`main` `745a099` (the merge of PR 217, tagged `toolkit-v0.21.0`).

## Decision

`HUB-DEC-057` ("todo a la vez").

## Change

- `template/book/book.yaml` declares `toolkit: "0.21.0"`; `requirements.txt` pins `745a09992be9c187b6b6a5e5e26c0b097a1d395e`
  (`toolkit-v0.21.0`); the template README names `1.14.0` and `0.21.0`. No other template file changes.
- Portal `agents.qmd` and `stack.qmd`, `test_template.py` and `test_portal.py` follow the pin.
- `docs/book-upgrade.md` adds the `0.20.0` to `0.21.0` steps; STATUS, README and docs record the tag.
- PR 217 review, Minor finding: the `STATUS.md` Portal row still described star links and five edition
  buttons; it now describes the change `0139` card.

## Commands and results

| Command | Result |
| --- | --- |
| `python -m unittest test_doc_currency test_cli test_template` (hub venv) | OK |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` |

## Known gaps

- The tag `template-v1.14.0` and the mirror export follow the merge (`HUB-DEC-057`).
