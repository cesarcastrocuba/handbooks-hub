# Change 0134 — Toolkit 0.19.0

Implementer: Claude. Reviewer: a different agent (Codex or Agy). Branch `release/0134-toolkit-0.19.0`
from `main` `c3caec5` (the merge of PR 207). Release preparation only: version files, `CHANGELOG.md`,
version statements and this record. No runtime code change, no tag, no template release and no book
repository.

The Owner asked on 2026-12-02 to publish the toolkit and the books ("Publica el toolkit y libros por
favor para que se actualice todo").

## Included changes

Everything merged after `toolkit-v0.18.0` (`76e6cbd`):

| Change | PR / merge | What it adds |
| --- | --- | --- |
| `0127` | 201 / `8f5801b` | `tools/scripts/visual_audit.py`: the design-contract capture and checks, run with `--strict` by the sample `edition-preview`. A hub script, not book payload. |
| `0128` | 202 / `621eb9b` | The reading-site cover states the kind of build: "Released edition", "Pre-release edition" or "Preview build — not a released edition". |
| `0129` | 203 / `afa9b37` | The shared scale of space, text, weight and layer properties; role-named metrics; Inter SemiBold (web only). |
| `0130` | 204 / `7152c8d` | The reading chrome written at build time (`site_chrome.py`): phone bars in the markup and in the view transition, the guide drawer on the portal home, a closed drawer out of the focus order. |
| `0131` | 205 / `ade0cd0` | The one-column chapter header with a section card. |
| `0132` | 206 / `81b25fd` | The search palette on the shared scale. |
| `0133` | 207 / `c3caec5` | The portal home title on the guides' scale, the unused hero tokens removed, star counts from 10. |

## Minor rationale

`0.19.0` is a minor release. It changes what readers see on the reading sites and the portal, adds a
packaged web font, and removes three unused portal tokens (`hero_min_rem`, `hero_max_rem` and
`hero_fluid_vw`) from the token contract. It adds no command, descriptor field, profile rule or print
payload change.

## What books get

A book that pins `toolkit: "0.19.0"` gets:

- the phone bars and the sidebar marks in the built HTML, so they show without JavaScript and stay
  in place during page-to-page transitions;
- the one-column chapter header with the section card;
- the search palette at body size with whole-word highlights;
- a cover that names the kind of build.

The PDF and Word builders are not touched: `build.py` adds only the HTML chrome step, and the new face
is staged as WOFF2 only. The sample DOCX built by PR 207's CI (`edition-preview-sample`,
run 46972380425) differs from the published `v0.6.2` DOCX in three places of `word/document.xml`:
the edition table's version (`0.6.2-preview`), its status line (the preview wording) and the two
column widths that follow that text. `styles.xml` and `settings.xml` are identical. No desktop Word
check is needed. Change `0129` recorded the PDF fonts and text as identical.

## Template

The template stays `1.11.0` and pins `0.18.0` until its own release, which needs the tag's commit.
`agents.qmd`, `docs/book-upgrade.md` and the template pins keep `0.18.0`, because they describe the
template's pin.

## Files

| File | Change |
| --- | --- |
| `tools/pyproject.toml`, `tools/src/handbook_toolkit/__init__.py` | Version `0.19.0`. |
| `tools/tests/test_build.py`, `tools/tests/test_cli.py` | Fixture pin and version output `0.19.0`. |
| `CHANGELOG.md` | `[0.19.0] - 2026-12-02` with the release summary; `[Unreleased]` is empty. |
| `STATUS.md`, `README.md` | `0.19.0` prepared, tag pending. |
| `docs/architecture.md`, `docs/design.md`, `docs/implementation-plan.md` | Current toolkit `0.19.0`, tag pending. |
| `tools/src/handbook_toolkit/render_data/portal/stack.qmd` | The three toolkit rows name `0.19.0`. |
| this record | |

## Commands and results

| Command | Result |
| --- | --- |
| `python -m unittest test_cli test_doc_currency` (hub venv) | OK |
| `make verify-full` | `documentation currency: OK`; `VERIFY (full): 7 check(s), 0 problem(s)` |
| `unzip` and `diff` of `word/document.xml`, `styles.xml` and `settings.xml`: published sample `v0.6.2` against the PR 207 CI preview DOCX | Three differences, all in the edition table (see above) |

`make check` on this tree was not run locally. The same code passed it at `4f916cc` (807 tests, OK),
and the CI `checks` job runs `make check` and `make full` on this branch.

## Known gaps

- The tag `toolkit-v0.19.0` follows the merge, with the Owner's approval.
- Template `1.12.0` and the book editions (Solutions Architecture `6.0.4`, sample `0.6.3`) follow
  the tag, in their own changes.
