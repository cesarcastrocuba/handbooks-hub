# Change 0193 — List the Enterprise Cloud Strategy Handbook 1.0.1 and its case site, and four case-site patches

Status: **Approved** (Owner, 2026-12-28 23:45Z: write and publish the cloud trilogy with its cases and cross-links without further approval).
Implementer: Claude (project thread). Reviewer: see the pull request.
Branch `feat/catalog-cloud-strategy` from `main`.

## Change

- `catalog/catalog.json`: the first listing of `enterprise-cloud-strategy-handbook` at `v1.0.1`, in the
  new series "Cloud trilogy" (`cloud`, position 1), and of the case site
  `docforge-enterprise-cloud-strategy` at `v1.0.0`. The same batch moves four case sites to the patch
  releases that add back-links to the data trilogy: `docforge-enterprise-architecture` `v1.2.4`,
  `docforge-security-architecture` `v1.4.6`, `docforge-data-architecture` `v1.0.2` and
  `docforge-data-governance` `v1.0.2`. Books and case sites are sorted by slug.
- `catalog/xref-books.yaml`: key `ECS`.
- `docsite/build.py`: the cloud trilogy is the fifth shelf (`SERIES_ORDER`).
- `STATUS.md`.

The library records the book cites came first, in change `0192` (pull request 327).

## Releases

| Repository | Tag | Assets |
| --- | --- | --- |
| handbook-enterprise-cloud-strategy | `v1.0.1` | 8 |
| docforge-enterprise-cloud-strategy | `v1.0.0` | 209 |
| docforge-enterprise-architecture | `v1.2.4` | 529 |
| docforge-security-architecture | `v1.4.6` | 478 |
| docforge-data-architecture | `v1.0.2` | 240 |
| docforge-data-governance | `v1.0.2` | 235 |

## Evidence

- `pytest -q tests`: 96 passed.
- `make verify`: 3 checks, 0 problems (after sorting books and case sites by slug).
- `catalog_verification` against the live sites runs in CI (`portal-preview`).
