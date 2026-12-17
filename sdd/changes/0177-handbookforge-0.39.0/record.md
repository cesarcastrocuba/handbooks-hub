# Change 0177 — HandbookForge 0.39.0 (no browse page)

Status: **Approved** (Owner decision 2026-12-17, card "Sí, quitar y publicar": the viewer only for a
book's inner parts; DesignForge `DF-DEC-008`, HandbookForge `HF-DEC-012`).
Implementer: Claude (project thread). Reviewer: see the pull request.

## What changes

- `requirements.txt` pins HandbookForge `0.39.0` (DesignForge `0.11.0` underneath; CoreForge
  `0.19.0` unchanged, so the workflow pins do not change).
- `scripts/update_catalog.py` no longer writes `latest_release.browse_url`: HandbookForge `0.39.0`
  writes no `browse/` page and catalog schema `1.4` no longer has the field. An edition's EPUB stays
  an `assets.epub` link. No listed edition carried `browse_url`, so the catalog itself is unchanged.
- The CONTRIBUTING blocks follow the pins.

## Effect on readers

No Browse button on the library cards; "Read handbook" opens the book's own web pages, and the PDF
and EPUB stay downloads.

## Evidence

In the pull request: the commands run and the CI results.
