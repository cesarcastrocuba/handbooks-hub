# Change 0179 — HandbookForge 0.40.0 (the common top bar, trilogies in one row)

Status: **Approved** (Owner approvals 2026-12-17: the site audit's P0 fixes, the common top bar
"ok al mapa de sitio ... alinea por favor para esta noche", the trilogy rows "si dale caña" and
"todas las fusiones aprobadas"; DesignForge `DF-DEC-009`, HandbookForge `HF-DEC-013`, Forge
Platform `PLAT-DEC-012`).
Implementer: Claude (project thread). Reviewer: see the pull request.

## What changes

- `requirements.txt` pins HandbookForge `0.40.0` (`dc82c22`; DesignForge `0.12.1` and CoreForge
  `0.21.0` underneath). The workflow pins do not change.
- The CONTRIBUTING blocks follow the pins.

## Effect on readers

- The library's top bar: Get started (HandbookForge's "Create your handbook"), Project (releases,
  decisions, status, changelog, contributing, security), Forges (every site of the family) and
  Source. The navbar stays in place when scrolling. The footer ends with the family line and names
  the publisher "Handbook Hub".
- Each trilogy is one row of three cards (Sort by "Series", the default); a title or date sort
  shows one grid.
- A `404.html` page, outside the sitemap.

## Evidence

In the pull request: the commands run and the CI results.
