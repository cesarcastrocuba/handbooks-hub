# Change 0147 — Template 1.15.1

Implementer: Claude (hub coordinator). Reviewer: Codex. Branch `release/0147-template-1.15.1` from
`main` `e6b83b6`. Decision: `HUB-DEC-060`.

## Change

- `template/book/book.yaml`, `requirements.txt` and `README.md` pin toolkit `0.22.1`
  (`toolkit-v0.22.1` at `e6b83b6322ad88dfcc1a643716eca992d68c9524`); template version `1.15.1`.
- Portal pages that state the pins (`agents.qmd`, `stack.qmd`) and their tests (`test_portal`,
  `test_template`).
- `docs/book-upgrade.md` example 0.22.0 to 0.22.1; README, architecture, design, implementation plan,
  `CHANGELOG.md` `[1.15.1]` and `STATUS.md` (toolkit tag and template rows).
- No other template file changes. No PDF or Word builder changed.

## Commands and results

| Command | Result |
| --- | --- |
| `python -m unittest test_template test_portal test_doc_currency` (hub venv) | 101 tests OK (a first run failed on `STATUS.md` code spans for the previous versions; fixed) |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` |

## Known gaps

- The tag `template-v1.15.1` and the mirror commit follow the merge (`HUB-DEC-060`).
