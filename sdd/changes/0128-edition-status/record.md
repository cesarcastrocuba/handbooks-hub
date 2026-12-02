# Change 0128 — The cover states the kind of build

Implementer: Claude. Reviewer: a different agent (Codex or Agy). Branch `fix/0128-edition-status`
from `origin/main` `31d5830`.

Write set:

- `tools/src/handbook_toolkit/reading_site.py` and `tools/tests/test_reading_site.py`;
- `docs/book-upgrade.md` and `CHANGELOG.md`;
- this record.

## Context

Finding E1 of the 2026-12-02 design audit, step 7 of the plan the Owner approved ("apruebo todo").
The published covers read:

- SA `v6.0.3`: "Edition 6.0.3 · December 2026 · Prepared — not released";
- sample `v0.6.2`: "Edition 0.6.2 · December 2026 · Prepared — not published".

Both editions are published. The cover printed `status` from `publishing/metadata.yaml`. The books
keep "Prepared" in that field until the Owner tags the edition (SA `DEC-018`, `DEC-021` and
`DEC-024`; sample `DEC-033`), and `release.yml` builds the edition before the tag exists. Every
release therefore published "not released".

## Change

`cover_status(version, preview)` decides the cover's status from the build:

| Build | Cover status |
| --- | --- |
| `--preview` | "Preview — not a released edition" (unchanged) |
| Release build, `X.Y.Z-rc.N` | "Release candidate" |
| Release build, stable `X.Y.Z` | "Released edition" |

The metadata `status` stays a book-owned record and no longer reaches the cover. It never reached
the PDF, Word or Markdown editions, so those payloads are unchanged.

`docs/book-upgrade.md` ("Reading experience in 0.10.0") now says the cover states the kind of build.

## Evidence

| Command | Result |
| --- | --- |
| `python -m unittest test_reading_site.ReadingSiteTests` | 13 tests OK, including the new `test_the_cover_states_the_build_not_the_metadata_status` |

`make check` and `make full` results are in the pull request. The books show "Released edition"
from their first edition built with toolkit `0.19.0`. No book change is needed.
