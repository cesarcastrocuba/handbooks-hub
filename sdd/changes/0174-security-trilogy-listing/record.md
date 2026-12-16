# Change 0174 — List the security trilogy (Security Architecture, Secure Software Delivery, Detection and Incident Response 1.0.0)

Implementer: Claude (project thread). Reviewer: the Owner or an independent agent, on the pull request.
Branch `feat/security-trilogy-listing` from `main`. Decision `HUB-DEC-067` (Owner, 2026-12-16).

## Change

- `catalog/catalog.json`: the first listing of `security-architecture-handbook`,
  `secure-software-delivery-handbook` and `detection-response-handbook`, each at `v1.0.0`, in the
  new series "Security trilogy" (`security`, positions 1 to 3) and the category `security`. This is
  a manual catalog pull request, because `catalog-update` only moves listed books (`HUB-DEC-029`).
  Entries stay sorted by slug; every entry has its authors, download links, release URLs and
  GitHub edition. Catalog summaries are shortened to 160 characters for the portal's meta
  descriptions; the books' own `book.yaml` summaries are longer and are aligned at their next
  edition.
- `catalog/xref-books.yaml`: keys `SEC`, `SSD` and `DIR` resolve to the three slugs, so the books
  can cite each other with keyed references (`{SEC:6.2}`) from their next edition.
- `STATUS.md`, `docs/decisions.md` (`HUB-DEC-067`) and `docs/catalog-contract.md` (six approved
  books in two series).

## Book releases

| Book | Tag | Release run | Assets |
| --- | --- | --- | --- |
| Security Architecture | `v1.0.0` | 49741357754 | 7 |
| Secure Software Delivery | `v1.0.0` | 49741360823 | 7 |
| Detection and Incident Response | `v1.0.0` | 49741364315 | 7 |

Each run built the editions on HandbookForge `0.36.0`, verified every byte, deployed the reading
site and verified the deployed site.

## Commands and results

See the pull request for the commands run and their results.

## Known gaps

- The portal shows the new books only after `portal-pages` deploys from `main` after the merge.
- `catalog_verification` against the live sites is not run from the cloud session (no access to
  `github.io`); CI and the portal workflow verify the published bytes.
