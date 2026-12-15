# Change 0172 — HandbookForge 0.35.0 and CoreForge 0.19.0

Status: **Approved** (Owner decisions 2026-12-14 and 2026-12-15: testing phases 1 to 3 merged and
released with green CI; HandbookForge 0.35.0 to unblock the hub, the books and the template).
Implementer: Claude (project thread). Reviewer: see the pull request.

## What changes

- The workflow pins move to CoreForge `0.19.0` (`c4ab4f0`: security tests, blocking architecture
  and coverage checks, forge-platform `PLAT-DEC-007`); the code tier measures coverage of
  `scripts` (floor 95 %).
- `requirements.txt` pins HandbookForge `0.35.0` (`43e9173`), which installs CoreForge `0.19.0`.
  HandbookForge `0.34.0` could install a CoreForge `0.16.0` package without
  `coreforge.site.HeadTag` and fail at import.
- The CONTRIBUTING blocks follow the registry.

## Effect on readers

None: the portal is built by the same steps.

## Evidence

In the pull request: the commands run and the CI results.
