# Change 0154 — Documentation generated from the code: README, codebase guide, onboarding, glossary

Implementer: Claude (project thread). Reviewer: the Owner or an independent agent, on the pull request.
Branch `docs/codebase-guide` from `main`. Requested by the Owner on 2026-12-09: rebuild the hub's
entry documentation from the implementation, without deleting or rewriting governance records.

## Change

- `README.md` is rewritten from the code: purpose, why the hub exists, what the toolkit does, the
  technology stack, the repository structure, the quick start, typical workflows, a full
  documentation index and the confirmed limitations. It states only the toolkit and template
  versions, which the documentation-currency check ties to their sources, and names no book release.
- New `docs/codebase-guide.md`: the parts of the repository, the CLI subcommands and the modules
  behind them, the `build-book` flow step by step, the configuration files and environment
  variables the toolkit reads, the tests, the extension points and a reading order.
- New `docs/onboarding.md`: prerequisites, setup, checks, a local build, the work flow, debugging
  tips, conventions observed in the code, first tasks and common pitfalls.
- New `docs/glossary.md`: platform, edition, profile, catalog and governance terms and abbreviations.
- `docs/architecture.md`: the context diagram lists the four book repositories, not two.

Kept as they are, because they are normative or history: `AGENTS.md`, `STATUS.md`,
`docs/decisions.md`, `docs/implementation-plan.md`, `docs/assumptions.md`, the contracts, the change
records and `CHANGELOG.md`. Every statement in the new documents was checked against the source
(`cli.py`, `build.py`, `build_types.py`, `repository.py`, `doc_currency.py`, the environment
variables read with `os.environ`, the workflows and the Makefiles).

## Commands and results

| Command | Result |
| --- | --- |
| `make verify-full PYTHON=.venv/bin/python` | `VERIFY (full): 7 check(s), 0 problem(s)` |
| `unittest` on `test_repository`, `test_docs_commands`, `test_doc_currency`, `test_portal`, `test_template` | all OK (portal and template skips need Quarto) |
| `make test` | not run here; CI is the gate |

## Known gaps

- The other guides (`setup.md`, `publication-build.md`, `operations-runbook.md` and the contracts)
  were not rewritten; the currency and link checks cover their versions and links.
