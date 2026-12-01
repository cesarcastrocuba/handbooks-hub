# Change 0116 — Keep documentation and the portal current in every change

Implementer: OpenCode. Reviewer and merger: a different agent. Branch `feat/0116-docs-currency`
from `main` `2dc6c9e`. Write set: `AGENTS.md`, `.github/pull_request_template.md`, `sdd/README.md`,
`docs/decisions.md`, `CHANGELOG.md`, `tools/src/handbook_toolkit/doc_currency.py`,
`tools/tests/test_doc_currency.py` and this record.

## Context

The coordinator reported that no written rule required updating the documentation and the portal
when a change alters them, and that `doc_currency` only checked version statements in `README.md`
and `STATUS.md`. The Owner approved the proposal on 2026-12-01 with "Si por favor, dale caña"
(`HUB-DEC-049`). Change `0115` (template 1.10.3) is in flight and owns the template bump, the docs
and portal page updates and `test_portal.py`; this change does not touch those files.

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
  line are collapsed.
- `tools/tests/test_doc_currency.py`: new cases cover a stale toolkit or template version in
  `docs/architecture.md` and in a portal page, current docs and portal pages, the template's pinned
  toolkit in the portal, and history sections and files being ignored.
- `docs/decisions.md`: `HUB-DEC-049` records the Owner decision (`048` is reserved for the in-flight
  change `0115`).
- `CHANGELOG.md`: `[Unreleased]` entry.

## Documentation and portal pages this change affects

| Page | Effect |
| --- | --- |
| `AGENTS.md` | Gains the new rule. |
| `sdd/README.md` | Evidence step names the expectation. |
| `CHANGELOG.md` | `[Unreleased]` entry. |
| `docs/decisions.md` | `HUB-DEC-049` row. |
| `docs/architecture.md`, `docs/design.md`, `docs/portal.md`, `docs/setup.md`, `tools/src/handbook_toolkit/render_data/portal/*.qmd` | Not edited: they are now checked instead of changed, and they already state the current toolkit `0.17.1` and template `1.10.2`. Change `0115` owns the template 1.10.3 update to these pages. |
| `docs/adapter-contract.md`, `.github/copilot-instructions.md` | Not edited: both only point at `AGENTS.md` and add no workflow rule, so they stay consistent. |

`STATUS.md` is not edited: this change alters no released version, catalog entry or platform state,
and its rows already describe toolkit `0.17.1` and template `1.10.2`.

## Commands run

All commands ran in `/home/ubuntu/github/hub-0116` with a dedicated virtual environment
(`python3 -m venv ...`, `pip install -r requirements-dev.txt`, `pip install -e tools`), Python
3.12.

| # | Command | Result |
| --- | --- | --- |
| 1 | `make check PYTHON=<venv>/bin/python` | 744 tests ran, `OK (skipped=23)` in 1468.111 s; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)`. This run started before the duplicate-message tweak in the checker and its test. |
| 2 | `python -m unittest test_doc_currency -v` (from `tools/tests`, `PYTHONPATH=tools/src:tools/tests`) on the final tree | `Ran 12 tests in 0.303s`, `OK`. |
| 3 | Temporary revert: `stack.qmd` `0.17.1` to `0.16.0` (three stack rows) and `docs/architecture.md:3` toolkit `0.17.1` to `0.16.0`, then `check_documentation_currency(Path('.'))` | `ok: False` with four issues, one per changed statement, for example `docs/architecture.md:3: states toolkit 0.16.0; tools/pyproject.toml and the template pin say 0.17.0 or 0.17.1` and `.../portal/stack.qmd:36: states toolkit 0.16.0; ...`. Both files were restored with `git checkout --` afterwards; `git status` shows no change to them. |
| 4 | `make verify-full PYTHON=<venv>/bin/python` | `VERIFY (full): 7 check(s), 0 problem(s)`, exit 0. It includes `documentation links: OK` and `documentation currency: OK`. |

The check passes on the unchanged real tree, including `docs/design.md:194`, which names
`toolkit 0.9.1` and `template 1.4.1` under `## Implemented`: the history section is exempt.

## Evidence

- Branch `feat/0116-docs-currency` from `origin/main` `2dc6c9e8f79dd325480bb02f576f6ff7b732e7e4`.
- `make check`: 744 tests, `OK (skipped=23)`, `VERIFY: 5 check(s), 0 problem(s)` (run 1 above).
- Focused `test_doc_currency`: 12 tests, `OK` (run 2 above).
- The temporary revert failed as intended and was restored (run 3 above).
- `make verify-full`: `VERIFY (full): 7 check(s), 0 problem(s)` (exit 0), including
  `documentation links: OK` and `documentation currency: OK`.

## Known gaps

- Change `0115` had not appeared on `origin` when this branch was prepared (`gh pr list --state
  merged --head release/0115-template-1.10.3` returned nothing), so the ordered merge and conflict
  resolution could not be performed. The check passes on the current `main` tree; it must be
  re-run after `0115` merges, when the template version becomes `1.10.3`.
- `HUB-DEC-048` is reserved for `0115`; the decision log therefore jumps from `047` to `049` until
  `0115` records its own decision.
