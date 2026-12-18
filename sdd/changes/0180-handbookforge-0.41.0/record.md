# Change 0180 — HandbookForge 0.41.0 (phone menu on the right, CoreForge 0.23.0)

Status: **Approved** (Owner approval 2026-12-18: "Dale caña con lo que no está hecho" — the
stack audit to green, the phone menu opening on the right; DesignForge `DF-DEC-010`, CoreForge
`CF-DEC-016`).
Implementer: Claude (project thread). Reviewer: see the pull request.

## What changes

- `requirements.txt` pins HandbookForge `0.41.0` (`1dbde8b`; DesignForge `0.13.2`, DiagramForge
  `0.7.0` and CoreForge `0.23.0` underneath).
- The `code` and `hygiene` workflows call CoreForge `0.23.0` reusable workflows (moved with
  `coreforge repin`).
- The CONTRIBUTING blocks follow the pins.

## Effect on readers

- On a phone, the menu button is the last item of the top bar and its panel opens from the right,
  as on every other Quarto site of the family. The panel lists the library's links and the Forges.

## Evidence

In the pull request: the commands run and the CI results.
