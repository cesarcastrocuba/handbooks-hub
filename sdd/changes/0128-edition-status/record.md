# Change 0128 — The cover states the kind of build

Implementer: Claude. Reviewer: a different agent (Codex or Agy). Branch `fix/0128-edition-status`
from `origin/main` `31d5830`.

Write set:

- `tools/src/handbook_toolkit/reading_site.py` and `tools/tests/test_reading_site.py`;
- `docs/book-upgrade.md` and `CHANGELOG.md`;
- this record.

## Context

Finding E1 of the 2026-12-02 design audit, step 7 of the plan the Owner approved ("apruebo todo").
The audit's checks and findings are recorded by change `0127` (hub PR 201,
`sdd/changes/0127-visual-audit/record.md`).
The published covers read:

- SA `v6.0.3`: "Edition 6.0.3 · December 2026 · Prepared — not released";
- sample `v0.6.2`: "Edition 0.6.2 · December 2026 · Prepared — not published".

Both editions are published. The cover printed `status` from `publishing/metadata.yaml`. The books
keep "Prepared" in that field until the Owner tags the edition (SA `DEC-018`, `DEC-021` and
`DEC-024`; in the sample, `publishing/metadata.yaml` line 6 and the release records
`sdd/changes/0005-release-v0.6.0`, `0006-release-v0.6.1` and `0007-release-v0.6.2`), and
`release.yml` builds the edition before the tag exists. Every
release therefore published "not released".

## Change

`cover_status(version, preview)` decides the cover's status from the build:

| Build | Cover status |
| --- | --- |
| `--preview` | "Preview — not a released edition" (unchanged) |
| Release build, prerelease suffix (`X.Y.Z-rc.N`, `0.1.0-preview` in a section pilot) | "Pre-release edition", as `print_layout.edition_fields` already prints in the PDF and Word |
| Release build, stable `X.Y.Z` | "Released edition" |

The metadata `status` stays a book-owned record and no longer reaches the cover. It never reached
the PDF, Word or Markdown editions, so those payloads are unchanged.

`docs/book-upgrade.md` ("Reading experience in 0.10.0") now says the cover states the kind of build.

Other documentation is unaffected: `render_data/portal/create.qmd` and `template/book/README.md`
describe `status` as a field the book edits in `publishing/metadata.yaml`, which stays true. The
field is still read and kept; only the cover stops printing it. The template README moves with
the template's next toolkit pin, not in this change.

## Evidence

| Command | Result |
| --- | --- |
| `python -m unittest test_reading_site.ReadingSiteTests` | 13 tests OK; `test_the_cover_states_the_build_not_the_metadata_status` writes the cover for a stable, an `-rc.1`, a section-pilot `-preview` and a preview build |

`make check` and `make full` were not run locally. The CI run for the first HEAD `50ff110`
(run `46948303277`) passed every job, including `checks`, which runs them. The books show
"Released edition" from their first edition built with the toolkit release that includes this
change. No book change is needed.
