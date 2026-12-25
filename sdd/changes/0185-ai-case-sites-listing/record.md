# Change 0185 — List the cases of the other two AI books

Status: **Approved** (Owner card 2026-12-25, "Sí, fusionar y publicar": merge the twelve cases, publish
both sites and list them). Implementer: Claude (project thread). Reviewer: see the pull request.

## Change

- `catalog/catalog.json`: the first listing of the case sites `docforge-ai-systems-architecture`
  (companion of `ai-systems-architecture-handbook`) and `docforge-ai-software-engineering` (companion
  of `ai-software-engineering-handbook`), both at `v1.1.0`
  (`v1.0.0` was released the same day; `v1.1.0` adds the related cases in the library). Manual entries, because `catalog-update`
  only moves listed sites (`HUB-DEC-029`).
- `docs/catalog-contract.md` and `STATUS.md`: nine published case sites, one per listed book.

## Commands and results

See the pull request.

## Known gaps

- The links between the nine books and their case sites are a separate change.
