# Change 0166 — Cross-book reference registry and HandbookForge 0.26.0

Status: **Approved** (`HF-DEC-002`, `HF-DEC-003`; the Owner approved the cross-book reference plan
and the rename on 2026-12-10 and asked on 2026-12-10 to carry on with the approved plan overnight
with green CI). Implementer: Claude (project thread). Reviewer: see the pull request. Branch
`feat/xref-registry`.

## What changes

- `catalog/xref-books.yaml` (new): the book registry for cross-book references. `SA`, `SW` and `EA`
  name the slugs of the three architecture handbooks. `tests/test_xref_registry.py` checks that it
  loads with HandbookForge's loader, that every key names a listed slug and that no listed book has
  two keys.
- `requirements.txt` pins HandbookForge `0.26.0` (`v0.26.0` at `5a0bf66`) under its new name
  `handbookforge`. The Makefile, `ci`, `portal-pages`, `catalog-update`, `scripts/update_catalog.py`
  and the workflow tests use the `handbookforge` module; the old `handbook_toolkit` name still works
  until HandbookForge `1.0.0`.
- Documentation: STATUS, README, CONTRIBUTING, the catalog contract (new registry section), the
  catalog automation notes, the runbook and the listing form use the new names.

## Effect on readers

None in the portal content beyond the HandbookForge 0.26.0 portal: the library home no longer
repeats the platform explanation (it links the HandbookForge site), and its old anchors still exist.
No catalog entry changes.

## Evidence

In the pull request: the commands run and the CI results.
