# Change 0116 — Keep documentation and the portal current in every change

Implementer: OpenCode. Reviewer and merger: a different agent. Branch `feat/0116-docs-currency`
from `main` `2dc6c9e`, with `origin/main` merged at `eb2d18d` (PR 188, change `0115`) before
handoff. Write set: `AGENTS.md`, `.github/pull_request_template.md`, `sdd/README.md`,
`docs/decisions.md`, `CHANGELOG.md`, `tools/src/handbook_toolkit/doc_currency.py`,
`tools/tests/test_doc_currency.py` and this record.

## Context

The coordinator reported that no written rule required updating the documentation and the portal
when a change alters them, and that `doc_currency` only checked version statements in `README.md`
and `STATUS.md`. The Owner approved the proposal on 2026-12-01 with "Si por favor, dale caña"
(`HUB-DEC-049`). Change `0115` (template 1.10.3) merged while this change was in review; the merge
was absorbed and the conflicts in `CHANGELOG.md` and `docs/decisions.md` were resolved by keeping
both releases and both decisions (`HUB-DEC-048` then `HUB-DEC-049`).

## Change

- `AGENTS.md` (Content rules): one tool-neutral rule requiring a change that alters documented
  behaviour, a version or a workflow to update the documentation and portal pages that describe it
  in the same pull request, or to state in the change record why none is affected.
- `.github/pull_request_template.md`: checklist item "Documentation and portal pages updated, or not
  affected (reason in the record)."
- `sdd/README.md`: the Evidence step names the same expectation in one sentence and points to
  `AGENTS.md`.
- `tools/src/handbook_toolkit/doc_currency.py`: the version check now also reads
  `docs/architecture.md`, `docs/design.md`, `docs/portal.md` and `docs/setup.md` up to a history
  heading (`## Implemented`, `## History`, `## Changelog`, `## Release notes`), and the portal pages
  under `tools/src/handbook_toolkit/render_data/portal/*.qmd`. The portal statements use narrow
  patterns instead of a broad version match: the stack rows
  (`<b>handbook-toolkit</b><span class="stack-version">X.Y.Z</span>` and the `Template` row),
  `Pinned toolkit X.Y.Z`, `toolkit <code>X.Y.Z</code>` and `Template <code>X.Y.Z</code>`. Toolkit
  facts still come from `tools/pyproject.toml` (development) and the template pin in
  `template/book/book.yaml` (released); template facts come from the `template/book/README.md`
  heading; the template's own pinned toolkit is read from `template/book/book.yaml`. Each issue
  names the file, the line, the stated version and the expected version. Duplicate messages on one
  line are collapsed. This closes the Optional 4 of the PR 188 review: all three
  `handbook-toolkit` stack rows are checked, not only the template row.
- `tools/tests/test_doc_currency.py`: new cases cover a stale toolkit or template version in
  `docs/architecture.md` and in a portal page, current docs and portal pages, the template's pinned
  toolkit in the portal, and history sections and files being ignored.
- `docs/decisions.md`: `HUB-DEC-049` records the Owner decision; the merged log keeps
  `HUB-DEC-048` (template 1.10.3) immediately before it.
- `CHANGELOG.md`: `[Unreleased]` entry, followed by the `[1.10.3]` entry from `0115`.

## Documentation and portal pages this change affects

| Page | Effect |
| --- | --- |
| `AGENTS.md` | Gains the new rule. |
| `sdd/README.md` | Evidence step names the expectation. |
| `CHANGELOG.md` | `[Unreleased]` entry; the `[1.10.3]` entry from `0115` is kept above it. |
| `docs/decisions.md` | `HUB-DEC-049` row after `HUB-DEC-048`. |
| `docs/architecture.md`, `docs/design.md`, `docs/portal.md`, `docs/setup.md`, `tools/src/handbook_toolkit/render_data/portal/*.qmd` | Not edited by this change: they are now checked instead of changed, and after the `0115` merge they state toolkit `0.17.1` and template `1.10.3`. |
| `docs/adapter-contract.md`, `.github/copilot-instructions.md` | Not edited: both only point at `AGENTS.md` and add no workflow rule, so they stay consistent. |

`STATUS.md` is not edited: this change alters no released version, catalog entry or platform state,
and the merged `STATUS.md` already describes toolkit `0.17.1` and template `1.10.3`.

## Commands run

All commands ran in `/home/ubuntu/github/hub-0116` with a dedicated virtual environment
(`python3 -m venv ...`, `pip install -r requirements-dev.txt`, `pip install -e tools`), Python
3.12.

| # | Command | Result |
| --- | --- | --- |
| 1 | `make check PYTHON=<venv>/bin/python` (before the `0115` merge) | 744 tests ran, `OK (skipped=23)` in 1468.111 s; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)`. |
| 2 | `python -m unittest test_doc_currency -v` (from `tools/tests`, `PYTHONPATH=tools/src:tools/tests`) | `Ran 12 tests in 0.303s`, `OK`. |
| 3 | First revert experiment: `stack.qmd` `0.17.1` to `0.16.0` (three stack rows) and `docs/architecture.md:3` toolkit `0.17.1` to `0.16.0`, then `check_documentation_currency(Path('.'))` | `ok: False` with four issues, for example `docs/architecture.md:3: states toolkit 0.16.0; tools/pyproject.toml and the template pin say 0.17.0 or 0.17.1`. Both files were restored with `git checkout --`. |
| 4 | `make verify-full PYTHON=<venv>/bin/python` (before the `0115` merge) | `VERIFY (full): 7 check(s), 0 problem(s)`, exit 0. |
| 5 | `git merge origin/main` | Merged `eb2d18d`; conflicts in `CHANGELOG.md` and `docs/decisions.md`, resolved by keeping both entries. |
| 6 | `check_documentation_currency(Path('.'))` on the merged tree | `ok: True`, no issues. |
| 7 | Second revert experiment on the merged tree: stack `Template` row `1.10.3` to `1.10.2` and agents `Pinned toolkit 0.17.1` to `0.17.0` | `ok: False` with `tools/.../portal/agents.qmd:20: states the template's pinned toolkit 0.17.0; template/book/book.yaml says 0.17.1` and `tools/.../portal/stack.qmd:60: states template 1.10.2; template/book/README.md says 1.10.3`. Both files restored. |
| 8 | `python -m unittest test_doc_currency test_portal test_template` (from `tools/tests`) | `Ran 94 tests in 175.606s`, `OK (skipped=17)`. |
| 9 | `make verify-full PYTHON=<venv>/bin/python` on the merged tree | `VERIFY (full): 7 check(s), 0 problem(s)`, exit 0; `documentation links: OK` and `documentation currency: OK`. |

The check passes on the unchanged real tree, including `docs/design.md:194`, which names
`toolkit 0.9.1` and `template 1.4.1` under `## Implemented`: the history section is exempt.

## Evidence

- Branch `feat/0116-docs-currency` from `origin/main` `2dc6c9e8f79dd325480bb02f576f6ff7b732e7e4`;
  `origin/main` `eb2d18d` (PR 188) merged into it.
- `make check` before the merge: 744 tests, `OK (skipped=23)`, `VERIFY: 5 check(s), 0 problem(s)`
  (run 1 above).
- Focused `test_doc_currency`: 12 tests, `OK` (run 2 above).
- Both revert experiments failed as intended and were restored (runs 3 and 7 above).
- Focused `test_doc_currency`, `test_portal` and `test_template` on the merged tree: 94 tests,
  `OK (skipped=17)` (run 8 above).
- Merged-tree `check_documentation_currency`: `ok: True` (run 6 above).
- `make verify-full` on the merged tree: `VERIFY (full): 7 check(s), 0 problem(s)` (exit 0),
  including `documentation links: OK` and `documentation currency: OK`.

## Known gaps

- No full book build: the instruction forbids one, and `make verify-full` does not replace a book's
  own artifact gate. Pull-request CI runs the full unit suite and the edition previews.
- `test_portal.py` did not conflict; the `0115` version-claim test and the new `doc_currency` portal
  checks cover different statements and both pass.
