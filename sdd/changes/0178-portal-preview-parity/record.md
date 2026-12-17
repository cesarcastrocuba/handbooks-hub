# Change 0178 — portal-preview runs what portal-pages runs

Status: **Approved** (Owner decision 2026-12-17, "Claro y documenta": every pull request runs the
build and checks its site's deployment runs; CoreForge `CF-DEC-015`, forge-platform `PLAT-DEC-010`).
Implementer: Claude (project thread). Reviewer: see the pull request.

## What changes

- The `portal-preview` job of `ci.yml` (a required check, the hub's `site_check` in the CoreForge
  registry) installs the same system packages as `portal-pages` and runs its catalog verification
  (`handbookforge.catalog_verification`) before building the library. Until now only the deployment
  verified the catalog, so a catalog entry that fails verification failed after the merge.

## Effect on readers

None: the deployed portal is built as before.

## Evidence

In the pull request: the commands run and the CI results.
