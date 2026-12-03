# Change 0138 — Template 1.13.0

Implementer: Claude. Reviewer: a different agent (Codex). Branch `release/0138-template-1.13.0` from
`main` `3c2c872` (the merge of PR 213, tagged `toolkit-v0.20.0`).

## Decision

`HUB-DEC-055`: on 2026-12-03 the Owner approved the toolkit and template releases, the two book
editions, and the catalog and portal ("Sí 1,2,3").

## Change

- `template/book/book.yaml` declares `toolkit: "0.20.0"`; `template/book/requirements.txt` pins
  `3c2c87287e5f689f82c27c51f4594712e04e114a` (`toolkit-v0.20.0`); the template README names
  `1.13.0` and `0.20.0`. No other template file changes.
- The portal `agents.qmd` names the template pin `0.20.0`; `stack.qmd` names template `1.13.0`.
- `test_template.py` and the agents assertion in `test_portal.py` follow the pin.
- `docs/book-upgrade.md` adds the `0.19.0` to `0.20.0` upgrade steps.
- `STATUS.md`, `README.md`, `docs/architecture.md`, `docs/design.md` and
  `docs/implementation-plan.md` record the `toolkit-v0.20.0` tag and template `1.13.0` prepared.
- `CHANGELOG.md` adds the template entry.
- PR 213 review, Minor finding: `STATUS.md` still named sample `v0.6.2` and Solutions Architecture
  `v6.0.3` as current. The sample, book, CI, catalog, publication and portal rows now name `v0.6.3`
  (run 46995364830, sample PR 37, `7b11bdf`) and `v6.0.4` (run 46995387712, book PR 47, `ef754c7`),
  both listed by catalog PR 210 (`fa50edd`).

- PR 214 review, Minor finding: the GitHub repositories row in `STATUS.md` named `template-v1.11.0` as
  the mirror tag; it now names `template-v1.12.0` at `924fb4e`.

## Known gaps

- The tag `template-v1.13.0` and the mirror export follow the merge (approved by `HUB-DEC-055`).
- The book editions follow in their own repositories.

## Commands and results

| Command | Result |
| --- | --- |
| `python -m unittest test_doc_currency test_cli test_template` (hub venv) | OK (51 tests). The first run flagged the template 1.12.0 history in `STATUS.md`, which wrote its pin in a code span; it now writes the old version without one. |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` |

`make check` was not run locally; the CI `checks` job runs it on this branch.
