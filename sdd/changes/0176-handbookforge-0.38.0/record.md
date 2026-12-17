# Change 0176 — HandbookForge 0.38.0 (study products, browse, EPUB)

Status: **Approved** (Owner decision 2026-12-17: study products for the books; merge and release
with green CI, then pin the release in the hub).
Implementer: Claude (project thread). Reviewer: see the pull request.

## What changes

- `requirements.txt` pins HandbookForge `0.38.0` (`HF-DEC-010` study data and pages, `HF-DEC-011`
  EPUB edition; DesignForge `0.10.0`, DiagramForge `0.6.0`, CoreForge `0.19.0` underneath, so the
  workflow pins do not change).
- `scripts/update_catalog.py` lists an edition's `browse_url` (its reading site's `browse/` page,
  the first 30 pages of the PDF) when the release carries `book.epub`: both arrive with editions
  built by HandbookForge `0.38.0` or later. The EPUB itself becomes an `assets.epub` link like the
  other payloads. A listed release never changes, so `browse_url` counts as a link, as `assets`
  and `extras` do.
- The CONTRIBUTING blocks follow the pins.

## Effect on readers

Library cards gain a **Browse** button and an EPUB download for editions published with
HandbookForge `0.38.0` or later. Earlier editions are unchanged.

## Evidence

In the pull request: the commands run and the CI results.
