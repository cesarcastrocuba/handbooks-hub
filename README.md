# Handbook Hub

The library of open technical handbooks. The hub keeps the catalog of approved releases, deploys
the library site at <https://cesarcastrocuba.github.io/handbooks-hub/> and receives listing and withdrawal
requests. Each book repository owns its canonical manuscript and publishes its own reading site and
release downloads.

The books are built with [HandbookForge](https://github.com/cesarcastrocuba/handbookforge), the
toolkit, standard profile and template that were developed here until 2026-12-10
(`HUB-DEC-066`, change `0163`). Its guides for authors are on the
[HandbookForge site](https://cesarcastrocuba.github.io/handbookforge/); the library's old guide URLs
redirect there.

Current state: the library site is built by `docsite/` on the common template of the forge sites
(`HUB-DEC-069`), with the HandbookForge release pinned in [`requirements.txt`](requirements.txt). Current status is in [`STATUS.md`](STATUS.md); decisions are
in [`docs/decisions.md`](docs/decisions.md).

## What it does

- **Lists** approved releases in `catalog/catalog.json` and verifies their published bytes before
  each deployment (`catalog_verification`).
- **Deploys** the library site (`portal-pages`): a page per series and per book, guides, reference
  and Project pages, `llms.txt`, search and social metadata, and each book's card and chapter
  summaries under `context/` (change `0168`).
- **Moves** a listed book to a new release through `catalog-update`, which proposes a reviewed
  catalog change.
- **Receives** listing and withdrawal requests through the issue forms.

## Repository structure

| Path | Purpose |
| --- | --- |
| `catalog/catalog.json` | Approved release of each listed book |
| `catalog/xref-books.yaml` | Short keys (`SA`, `SW`, `EA`) that books use in cross-book references, such as `{SA:5.1}` |
| `requirements.txt` | The pinned HandbookForge release that verifies the catalog and installs the site template |
| `docsite/` | The library site's builder (`HUB-DEC-069`) |
| `scripts/update_catalog.py` | The catalog-update planner and applier |
| `tests/` | Tests of the catalog script, the issue forms and the portal workflow |
| `docs/` | Get started pages, catalog contract and automation, the library site, operations runbook and decisions |
| `sdd/` | Change records (specification-driven delivery), including the history of the toolkit up to 0.23.1 |
| `.github/workflows/` | `ci`, `catalog-update` and `portal-pages` |

Earlier toolkit tags (`toolkit-v*`) and the history of `tools/`, `profiles/` and `template/` stay in
this repository, so pins of older book editions keep installing.

## Quick start

Tested on Ubuntu 24.04 with Python 3.14, the version the shared stack sets (`CF-DEC-009`; see the stack block in [`CONTRIBUTING.md`](CONTRIBUTING.md)).

```bash
git clone https://github.com/cesarcastrocuba/handbooks-hub.git
cd handbooks-hub
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements-dev.txt
make check    # hub tests and fast validators
make full     # plus documentation links
```

Building the library site locally also needs Quarto `1.11.9`:

```bash
python3 -m docsite build
python3 -m docsite check
quarto render _docsite
```

## Typical workflows

| You want to | Start with |
| --- | --- |
| Read a published handbook | The [library](https://cesarcastrocuba.github.io/handbooks-hub/) or a book's reading site |
| Write a new book | The [HandbookForge site](https://cesarcastrocuba.github.io/handbookforge/) and the `handbooks-template` mirror |
| List a book or move it to a new release | [`docs/catalog-contract.md`](docs/catalog-contract.md), [`docs/catalog-automation.md`](docs/catalog-automation.md) |
| Withdraw a listing | [`docs/operations-runbook.md`](docs/operations-runbook.md) |
| Move the hub to a new HandbookForge release | A pull request that changes the pin in `requirements.txt` and passes `make full` |

## Documentation

[catalog contract](docs/catalog-contract.md) ·
[catalog automation](docs/catalog-automation.md) ·
[library site](docs/portal.md) ·
[operations runbook](docs/operations-runbook.md) ·
[decisions](docs/decisions.md) ·
[assumptions](docs/assumptions.md) ·
[change records](sdd/README.md) ·
[status](STATUS.md) ·
[changelog](CHANGELOG.md)

Toolkit, profile, template and contracts: [HandbookForge documentation](https://github.com/cesarcastrocuba/handbookforge/tree/main/docs).
The hub's earlier copies of those documents are short "moved" notes.

## Known limitations

- `catalog-update` cannot open its pull request: it pushes a `chore/catalog-batch-<run-id>` branch and the
  Owner opens and merges the pull request. The first listing of a book is always a manual pull
  request.

## Licensing

Documentation and editorial material are licensed under CC BY-SA 4.0 ([`LICENSE`](LICENSE)); software
under the MIT License ([`LICENSE-CODE`](LICENSE-CODE)). Scope and attribution are in
[`NOTICE.md`](NOTICE.md).

## Contributing

Read [`AGENTS.md`](AGENTS.md) first; it applies to every contributor, human or AI.
[`CONTRIBUTING.md`](CONTRIBUTING.md) describes the checks and the pull-request workflow.
