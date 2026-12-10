# Change 0165 — The sample handbook leaves the catalog

Status: **Approved** (`HUB-DEC-066`: the Owner decided on 2026-12-10 that the sample handbook is
HandbookForge's example and leaves the library through a manual withdrawal pull request).
Implementer: Claude (project thread). Reviewer: see the pull request. Branch
`claude/project-thread-zqf88z`.

## What changes

- `catalog/catalog.json`: the `handbook-authoring-and-publishing` entry is removed. The catalog lists
  the three architecture handbooks.
- `docs/catalog-contract.md`, `STATUS.md` and `CHANGELOG.md` say so.

## Effect on readers

The library home no longer shows the sample card, and `llms.txt` no longer lists its `book.md`. The
sample's reading site, its `read` branch and every published release (latest `v0.7.0`, released on
2026-12-10 after the Owner's approval) stay available; the HandbookForge site shows it on its
Examples page.

## Evidence

In the pull request: the commands run and the CI results.
