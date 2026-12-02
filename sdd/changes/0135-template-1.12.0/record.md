# Change 0135 — Template 1.12.0

Implementer: Claude. Reviewer: a different agent. Branch `release/0135-template-1.12.0` from `main`
`1b13cf3` (the merge of PR 208, tagged `toolkit-v0.19.0`).

## Decision

`HUB-DEC-052`: on 2026-12-02 the Owner asked to publish the toolkit and the books ("Publica el toolkit y
libros por favor para que se actualice todo"). This change records that decision and prepares the
template that pins the new toolkit.

## Change

- `template/book/book.yaml` declares `toolkit: "0.19.0"`; `template/book/requirements.txt` pins
  `1b13cf321a15efd18ae80182e4185727611d3b33` (`toolkit-v0.19.0`); the template README names
  `1.12.0` and `0.19.0`. No other template file changes.
- The portal `agents.qmd` names the template pin `0.19.0`; `stack.qmd` names template `1.12.0`.
- `test_template.py` and the agents assertion in `test_portal.py` follow the pin.
- `docs/book-upgrade.md` adds the `0.18.0` to `0.19.0` upgrade steps.
- `STATUS.md`, `README.md`, `docs/architecture.md`, `docs/design.md` and
  `docs/implementation-plan.md` record the `toolkit-v0.19.0` tag and template `1.12.0` prepared.
- `docs/decisions.md` adds `HUB-DEC-052`; `CHANGELOG.md` adds the template entry.

## Known gaps

- The tag `template-v1.12.0` and the mirror export follow the merge (approved by `HUB-DEC-052`).
- The book editions follow in their own repositories.

## Commands and results

| Command | Result |
| --- | --- |
| `python -m unittest test_doc_currency test_cli` | OK. The first run flagged `STATUS.md` history that used the current-statement form; that history now writes the old versions without code spans. |
| `python -m unittest test_template` | OK |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` |
