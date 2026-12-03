# Change 0137 — Toolkit 0.20.0

Implementer: Claude. Reviewer: a different agent (Codex). Branch `release/0137-toolkit-0.20.0` from
`main` `7b44ba3` (the merge of PR 211). Release preparation only: version files, `CHANGELOG.md`,
version statements, `HUB-DEC-055` and this record. No runtime code change, no tag, no template
release and no book repository.

## Decision

`HUB-DEC-055`: on 2026-12-03 the Owner approved the three proposed steps ("Sí 1,2,3"): toolkit
`0.20.0` and template `1.13.0`, the sample `v0.6.4` and Solutions Architecture `v6.0.5` editions,
then the catalog and the portal.

## Included changes

Everything merged after `toolkit-v0.19.0` (`1b13cf3`):

| Change | PR / merge | What it adds |
| --- | --- | --- |
| `0136` | 211 / `7b44ba3` | The usability and accessibility floor from the audit of the published sites (`HUB-DEC-053`) and the Owner's second review (`HUB-DEC-054`). |

PR 210 (`fa50edd`) is a catalog update and changes no toolkit file.

## Minor rationale

`0.20.0` is a minor release. It changes what readers see on the reading sites and the portal and
changes the portal tokens in `design.py` (door and guide-thumbnail tokens removed; hero, shelf and
path tokens added). It adds no command, descriptor field, profile rule or print payload change.

## What books get

A book that pins `toolkit: "0.20.0"` gets, on its reading site:

- contrast, text size and target fixes, Escape and focus in the phone menu, anchors below the phone
  bar, and long URLs that wrap;
- an HTML edition that works from disk, with search;
- one "Source" link to its repository with the GitHub icon and the star count from 10, instead of a
  separate star link and GitHub tool;
- icons on the desktop navbar links, the light navbar tone of the phone bar, and the same theme and
  search order on both bars;
- read checks and aligned counts in the sidebar, and a balanced chapter card.

The PDF and Word builders are not touched (`git diff toolkit-v0.19.0 main -- tools/src` changes no
DOCX, Typst, Lua or build module).

## Print parity evidence

The sample edition built by PR 211's final CI run (47128084242, artifact `edition-preview-sample`)
against the published sample `v0.6.3` assets:

| Part | Result |
| --- | --- |
| `word/styles.xml`, `word/settings.xml` | Identical |
| `word/document.xml` | Three differences, all in the edition table: the version (`0.6.3-preview`), the status line (the preview wording) and the two column widths that follow that text |
| PDF | 62 pages each. `pdftotext -layout` differs on the cover (the version line and the centring of the lines around it) and in the edition table on page 6 (the same preview text and its column widths) |

No desktop Word check is needed.

## Files

| File | Change |
| --- | --- |
| `tools/pyproject.toml`, `tools/src/handbook_toolkit/__init__.py` | Version `0.20.0`. |
| `tools/tests/test_build.py`, `tools/tests/test_cli.py` | Fixture pin and version output `0.20.0`. |
| `CHANGELOG.md` | `[0.20.0] - 2026-12-03` above the `0136` entries; `[Unreleased]` is empty. |
| `STATUS.md`, `README.md` | `0.20.0` prepared, tag pending; template `1.12.0` tagged. |
| `docs/architecture.md`, `docs/design.md`, `docs/implementation-plan.md` | Current toolkit `0.20.0`, tag pending. |
| `docs/decisions.md` | `HUB-DEC-055`. |
| `tools/src/handbook_toolkit/render_data/portal/stack.qmd` | The three toolkit rows name `0.20.0`. |
| this record | |

## Template

The template stays `1.12.0` and pins `0.19.0` until change `0138`, which needs the tag's commit.

## Commands and results

| Command | Result |
| --- | --- |
| `python -m unittest test_cli test_doc_currency` (hub venv) | OK (21 tests) |
| `make verify-full` | `documentation currency: OK`; `VERIFY (full): 7 check(s), 0 problem(s)` |
| `unzip` and `cmp` of `word/document.xml`, `styles.xml` and `settings.xml`; `pdftotext -layout` and `pdfinfo` of both PDFs | See *Print parity evidence* |

`make check` on this tree was not run locally. The same code passed the full CI of PR 211 at
`90d3509`, and the CI `checks` job runs `make check` and `make full` on this branch.

## Known gaps

- The tag `toolkit-v0.20.0` follows the merge (approved by `HUB-DEC-055`).
