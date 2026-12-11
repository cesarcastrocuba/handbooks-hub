# Change 0167 — The architecture trilogy as a series, and HandbookForge 0.27.0

Status: **Proposed** (the Owner chose series in the catalog and the portal on 2026-12-10, item 3 of
the HandbookForge plan; the title and order shown on the cards wait for the Owner's look).
Implementer: Claude (project thread). Reviewer: see the pull request. Branch `feat/catalog-series`.

## What changes

- `requirements.txt` pins HandbookForge `0.27.0` (`v0.27.0`): catalog schema `1.3` with series
  (`HF-DEC-005`) and the forge commands (`HF-DEC-004`).
- `catalog/catalog.json` moves to schema `1.3` and names the series `architecture`, titled
  "Architecture trilogy": the *Enterprise Architecture Handbook* (1), the *Solutions Architecture
  Handbook* (2) and the *Software Architecture Handbook* (3), from the enterprise view down to one
  system, the order of the cross-references (upward for context, downward for implementation).
- `docs/catalog-contract.md` documents the series field; STATUS and CHANGELOG say so.

## Effect on readers

The library shows the three handbooks together in that order, each card with a line
"Architecture trilogy · Book N of 3" above its title. No release, link or download changes.

## Evidence

In the pull request: the commands run and the CI results.
