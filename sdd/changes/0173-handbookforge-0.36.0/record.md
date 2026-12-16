# Change 0173 — HandbookForge 0.36.0 (shared site look)

Status: **Approved** (Owner decision 2026-12-15: one shared look for the platform, the library
portal and the product sites from DesignForge's site components; publish HandbookForge 0.36.0 and
pin it in the hub, the template and the books).
Implementer: Claude (project thread). Reviewer: see the pull request.

## What changes

- `requirements.txt` pins HandbookForge `0.36.0` (`bb6df58`, DesignForge `0.9.1`, CoreForge
  `0.19.0` underneath, so the workflow pins do not change).
- The CONTRIBUTING blocks follow the pins.
- `.coverage`, a local coverage database committed by mistake in change `0172`, is removed and
  ignored.

## Effect on readers

The library portal opens with DesignForge's shared full-width hero; the main paths are door cards
and the guide links are shared site cards, as on the platform and the product sites. The catalog,
the URLs and the book pages are unchanged.

## Evidence

In the pull request: the commands run and the CI results.
