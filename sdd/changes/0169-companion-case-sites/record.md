# Change 0169 — Worked-case sites as book companions, and HandbookForge 0.31.0

Status: **Approved** (Owner decision 2026-12-12: books link to their DocForge case sites,
automated by reusing the cross-book reference tooling, phases 1 and 2; `HF-DEC-007` in
HandbookForge). Implementer: Claude (project thread). Reviewer: see the pull request.

## What changes

- `catalog/xref-books.yaml` gets `companions`: the worked-case site of each architecture handbook
  (SA, SW, EA), with its title, site and repository. `tests/test_xref_registry.py` checks that each
  companion belongs to a registered book and that its index resolves to the site's latest release
  asset `cases-index.json`.
- `portal-pages` and the `ci` preview build the portal with `--registry catalog/xref-books.yaml`:
  each book's card gets a **Worked cases** link to its site (phase 1, no book edition).
- `requirements.txt` pins HandbookForge `0.31.0`, which reads the registry's companions in the
  portal and in `xref lock` (phase 2: each book's next edition links every worked example to its
  case, from its lock).
- The catalog contract documents the companions; CHANGELOG and STATUS say so.

## Effect on readers

The SA, SW and EA cards on the library page get a "Worked cases" link. Nothing else changes on the
portal; no release, catalog entry or download changes.

## Evidence

In the pull request: the commands run and the CI results.
