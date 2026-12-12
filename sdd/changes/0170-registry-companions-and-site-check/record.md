# Change 0170 — Companions from CoreForge's registry, CoreForge site-check, HandbookForge 0.33.0

Status: **Approved** (Owner decision 2026-12-12: the 2026-12-12 extraction plan's open items and
wave 2, merged with green CI). Implementer: Claude (project thread). Reviewer: see the pull request.

## What changes

- `catalog/xref-books.yaml` drops its `companions` list: HandbookForge 0.33.0 finds each book's
  worked-case sites in CoreForge's repository registry (`companion_of`, CoreForge 0.15.0), so the
  hub no longer repeats their titles and addresses. `tests/test_xref_registry.py` still checks
  that SA, SW and EA each get their site and its release index.
- `portal-pages` checks the deployed portal with `python3 -m coreforge site-check` (HandbookForge
  0.32.0 removed its `site_check` forwarder); the operations runbook says the same.
- `requirements.txt` pins HandbookForge `0.33.0` (the Quarto theme staged by DesignForge 0.7.0's
  `designforge.quarto`, byte-identical output); the stack pins follow the registry.

## Effect on readers

The cards' "Worked cases" links stay; their hover title reads the registry's site title
("Solutions architecture cases" and so on). Nothing else on the portal changes.

## Evidence

In the pull request: the commands run and the CI results.
