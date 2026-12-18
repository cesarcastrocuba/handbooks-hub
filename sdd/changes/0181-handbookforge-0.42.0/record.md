# Change 0181 — HandbookForge 0.42.0 (posters and section previews)

Status: **Approved** (Owner approvals 2026-12-18: the five poster models and the section preview,
"Sí, fusiona y publica"; the stack audit to green, "Dale caña con lo que no está hecho";
HandbookForge `HF-DEC-014`, DesignForge `DF-DEC-011` and `DF-DEC-012`, CoreForge `CF-DEC-016`).
Implementer: Claude (project thread). Reviewer: see the pull request.

## What changes

- `requirements.txt` pins HandbookForge `0.42.0` (`0281219`; DesignForge `0.14.0`, CoreForge
  `0.23.0` underneath), moved with `coreforge repin`. The workflow pins do not change.
- The CONTRIBUTING blocks follow the pins.

## Effect on readers

- None on the library pages themselves; the books' study pages built with 0.42.0 show posters and
  open the cited sections in a preview.

## Evidence

In the pull request: the commands run and the CI results.
