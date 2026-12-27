# Change 0186 — List the data trilogy (Data Governance, Data Architecture, Data Engineering 1.0.0) and its case sites

Status: **Approved** (Owner, 2026-12-27 01:12Z: publish version 1 as it is). Decision `HUB-DEC-071`.
Implementer: Claude (project thread). Reviewer: see the pull request.
Branch `feat/data-trilogy-listing` from `main`.

## Change

- `catalog/catalog.json`: the first listing of `data-governance-handbook`, `data-architecture-handbook`
  and `data-engineering-handbook`, each at `v1.0.0`, in the new series "Data trilogy" (`data`,
  positions 1 to 3), and of the case sites `docforge-data-governance`, `docforge-data-architecture`
  and `docforge-data-engineering` at `v1.0.0`. Manual catalog pull request, because `catalog-update`
  only moves listed books (`HUB-DEC-029`). The books' `latest_release` was filled by
  `scripts/update_catalog.py apply` from each GitHub release object.
- `catalog/xref-books.yaml`: keys `DG`, `DA` and `DE`.
- `docsite/build.py`: the data trilogy is the fourth shelf.
- `STATUS.md`, `docs/decisions.md` (`HUB-DEC-071`) and `docs/catalog-contract.md`.

## Releases

| Repository | Tag | Assets |
| --- | --- | --- |
| handbook-data-governance | `v1.0.0` | 8 |
| handbook-data-architecture | `v1.0.0` | 8 |
| handbook-data-engineering | `v1.0.0` | 8 |
| docforge-data-governance | `v1.0.0` | 235 |
| docforge-data-architecture | `v1.0.0` | 240 |
| docforge-data-engineering | `v1.0.0` | 251 |

## Known gaps

- Final independent review grades were below the 9 target: books 8.5 (DG), 8.4 (DA), 8.5 (DE); case
  sites 8.5 (DG), 8.35 (DA), 8.6 (DE). Fixes made after the last round were not re-graded. The Owner
  chose to publish version 1 and improve in later editions.
- `catalog_verification` against the live sites runs in CI and in the portal workflow.

## Toolkit pin

`portal-preview` failed on three architecture books whose releases now carry MediaForge videos (`HF-DEC-021`). HandbookForge `0.52.2` (PR 98, Owner "Arregla", 2026-12-27 16:34Z) makes the release check accept those files; `requirements.txt` and `CONTRIBUTING.md` now pin `v0.52.2` (`07a291f`). `make full`: 4 checks, 0 problems.

The same batch moves the three architecture books to the editions their live sites now serve (with the MediaForge videos): Enterprise Architecture `v1.10.1`, Software Architecture `v1.10.1`, Solutions Architecture `v6.13.1` (`scripts/update_catalog.py apply`). `make full`: 4 checks, 0 problems.
