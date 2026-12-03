# Change 0140 — Toolkit 0.21.0

Implementer: Claude. Reviewer: a different agent (Codex). Branch `release/0140-toolkit-0.21.0` from
`main` `f195db9` (the merge of PR 216). Release preparation only: version files, `CHANGELOG.md`,
version statements, `HUB-DEC-057`, the `STATUS.md` rows of the 0.20.0 publication and this record.

## Decision

`HUB-DEC-057`: the Owner approved publishing change `0139` in one go ("todo a la vez").

## Included changes

| Change | PR / merge | What it adds |
| --- | --- | --- |
| `0139` | 216 / `f195db9` | Whole search marks and excerpts, phone table scrollers that hug their table, the cover opening the first sidebar section, less empty space at the end of pages, the compact book card (`HUB-DEC-056`). |

## Minor rationale

`0.21.0` is a minor release: reader-visible changes on the reading sites and the portal, and a removed
portal template (`tag.html`). No command, descriptor field, profile rule or print payload changes;
`git diff toolkit-v0.20.0 main -- tools/src` touches no DOCX, Typst, Lua or build module, so no
desktop Word check is needed.

## Status rows

`STATUS.md` now records the 0.20.0 publication: template `1.13.0` tagged (mirror `00b7a6f`), sample
`v0.6.4` (run 47139906578, `6ba45ee`) and Solutions Architecture `v6.0.5` (run 47140112562,
`225db7b`), catalog PR 215 (`8c43396`) and portal run 47159717693.

## Commands and results

| Command | Result |
| --- | --- |
| `python -m unittest test_cli test_doc_currency` (hub venv) | OK |
| `make verify-full` | `documentation currency: OK`; `VERIFY (full): 7 check(s), 0 problem(s)` |
| `git diff toolkit-v0.20.0 main --name-only -- tools/src` filtered for DOCX, Typst, Lua and build modules | No match |

## Known gaps

- The tag `toolkit-v0.21.0` follows the merge; template `1.14.0` follows in change `0141`.
