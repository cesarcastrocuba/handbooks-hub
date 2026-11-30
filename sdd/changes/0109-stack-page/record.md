# Change 0109 — Portal page "Under the hood"

Implementer: oc10 (OpenCode). Reviewer and merger: a different agent. Branch `feat/0109-stack-page`
from `main` `be25626` (the merge of change `0110`, docs audit). Portal content, styles and tests
only: no manuscript, PDF or Word edition change, no version bump, tag or release, and no `STATUS.md`
edit.

## Context

The portal's visual system from change `0107` (transit lines, role colours, ownership strip and the
tokens-only CSS) is the house style. The docs audit in change `0110` made `docs/architecture.md`
current at toolkit `0.17.0`, template `1.10.2` and the pins in its build-stack table. The portal had
no page that showed readers the actual stack, the delivery journey or the trust boundaries; this
page adds it without new claims, using the audited versions.

## Change

- New `render_data/portal/stack.qmd`, a guide page titled "Under the hood" with a distinct
  description and four sections:
  1. **The journey** — eight transit stations (book repository, pinned toolkit, checks, five
     editions, manifest and checksums, external site check, catalog, portal) with the role colours
     and icons from `0107`. It is one wide line of eight stations from 1100 px and a vertical
     timeline with 40 px dots and connectors below that.
  2. **The stack** — five groups (Writing, Building, Checking, Publishing, Design) with what each
     tool does and its real version: Quarto 1.11.9, Pandoc 3.10, Typst 0.15.1, Python 3.12 (the CI
     runtime; the toolkit requires 3.11 or later), handbook-toolkit 0.17.0, qpdf `11+` (the
     documented minimum; Ubuntu 24.04 ships 11.9.0), jsonschema and PyYAML `resolved` (CI resolves
     4.26.0 and 6.0.4 from their documented ranges), standard profile 1.1.0, Playwright 1.60.0,
     template 1.10.2, Pillow 11.3.0 and the runner `ubuntu-24.04`. Inter 4.1 and JetBrains Mono
     appear once, under Design, with their SIL OFL 1.1 licence. Services, platform packages and
     non-versioned entries carry a `service`, `platform`, `workflow` or `shared` tag, and a note
     explains exact, resolved and platform values.
  3. **Who owns what** — the existing four-zone ownership strip.
  4. **Trust boundaries** — five cards (untrusted data, exact supply chain, verifiable publication,
     no cross-repository credential, people review) in plain words.
  5. **For depth** — four links to `docs/architecture.md`, `docs/publication-contract.md`,
     `docs/book-upgrade.md` and `docs/template-distribution.md` on GitHub, plus two action buttons.
- The page is in `PAGES` (navbar Guides menu), has a home guide card, and therefore its own sitemap
  entry and per-page metadata.
- The new components use the `{{token}}` system and `PORTAL_METRICS` only: no literal colour or new
  library. The stack groups and trust cards are one column on phones, three columns from 880 px;
  the docs links are two columns from 600 px.
- `docs/portal.md` now lists seven guide pages and names the new components.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/render_data/portal/stack.qmd` | The new page. |
| `tools/src/handbook_toolkit/render_data/portal/index.qmd` | The "Under the hood" guide card. |
| `tools/src/handbook_toolkit/render_data/portal/portal.css` | Journey, stack groups, trust cards and docs links. |
| `tools/src/handbook_toolkit/portal_quarto.py` | `stack` in `PAGES` (navbar and page build). |
| `tools/tests/test_portal.py` | The new page test; seven home cards; nine sitemap/metadata pages; `stack.qmd` in the lastmod fixture. |
| `.github/workflows/ci.yml` | The wheel-install portal staging assertion expects nine `.qmd` files. |
| `docs/portal.md` | Seven guide pages and the new components. |
| `CHANGELOG.md` | `[Unreleased]` `Added` entry. |
| `sdd/changes/0109-stack-page/record.md` | This record. |
| `sdd/changes/0109-stack-page/stack-{390,1280}-{light,dark}.png` | Full-page screenshots. |

## Review follow-up (oc8 and the coordinator, Request changes at `24f4f8a`)

- **Major 1 — the catalog station claimed a pull request.** `catalog-update.yml` never opens one: it
  pushes `catalog/batch-<run-id>`, dispatches `ci.yml` and prints a compare URL. The station now says
  the workflow verifies the bytes and pushes the branch, and a person opens the pull request.
- **Major 2 — `make check` does not validate manuscript structure.** The template `make check`
  validates the descriptor and reading order, then the cross-reference, label and local-image gate;
  the editorial profile and manuscript structure run in `build-book`. The station now says so.
- **Minor 3 — the file count.** The release has seven files including the manifest and
  `SHA256SUMS.txt`, not seven plus two. The station now says "seven verified files, including the
  manifest and SHA-256 checksums".
- **Minor 4 — pins versus resolved/platform values.** qpdf is labelled `11+` (the documented minimum;
  Ubuntu 24.04 ships 11.9.0), LibreOffice Writer is a `platform` tag, jsonschema and PyYAML are
  `resolved` tags with their CI values and documented ranges, and the Python row says it is the CI
  runtime. A note under the groups explains exact, resolved and platform labels.
- **Minor 5 — the Pinned toolkit station clipped at 1280 px.** The long `requirements.txt` token was
  replaced by "the requirements file", and the journey and stack code now use
  `white-space: normal; overflow-wrap: anywhere` so no station or card text can overflow its column.
  The browser test asserts `scrollWidth <= clientWidth + 1` for every journey station at 1280 px.
- **Coordinator — duplicated fonts.** Inter and JetBrains Mono were listed under both Writing and
  Design. Writing now keeps Quarto and Pandoc; both fonts appear once under Design, with their SIL
  OFL 1.1 licence.
- **Integration with PR 182 (`agents` page).** PR 182 merged first at `b054146`. The merge keeps
  both guide pages in `PAGES` and the home grid (seven guide pages, agents card with its thumbnail
  and the stack card), both `CHANGELOG` entries, the nine-page sitemap and the seven-page guide
  count in `docs/portal.md` and `tools/tests/test_portal.py`.

## Commands and results

| Command | Result |
| --- | --- |
| `python -m unittest test_portal.QuartoPortalTests test_portal.PortalSearchMetadataTests -v` (merged tree, before the review fixes) | `Ran 27 tests in 164.877s` — `OK` |
| `make check` (merged tree, before the review fixes) | `Ran 737 tests in 1047.661s` — `OK`; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)` |
| `python -m unittest test_portal test_design_conformance -v` (after the review fixes) | `Ran 65 tests in 190.474s` — `OK` |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` (documentation links and currency included) |

## Evidence

- **Journey:** eight stations; one column with the vertical connector below 1100 px, eight columns
  with the horizontal line at 1280 px; measured at 320, 390, 768 and 1280 px in light and dark. Every
  station's text fits its column at 1280 px (`scrollWidth <= clientWidth + 1`).
- **Layout:** no page overflow at 320, 390, 768 or 1280 px in either theme; the stack and trust
  groups are one column below 880 px and three columns from 880 px; the docs links are two columns
  from 600 px.
- **Content:** five stack groups; four owner zones; five trust cards; four documentation links; the
  page description is under the 160-character limit and is distinct from the other seven pages. The
  catalog station says the workflow pushes a branch and a person opens the pull request; `make check`
  validates the descriptor, reading order, labels, cross-references and local images while the
  editorial profile and manuscript structure run in `build-book`; the release has seven verified
  files including the manifest and checksums; Inter and JetBrains Mono appear once under Design.
- **Sitemap:** nine HTML pages and nine `lastmod` entries in the test fixture, including
  `stack.html` and `agents.html`.
- **Screenshots:** `stack-390-light.png`, `stack-390-dark.png`, `stack-1280-light.png` and
  `stack-1280-dark.png` re-shot after the review fixes.

## CI evidence

The review-fix and 0108-merge head `e1252d9` passed run `46521426511`; all eight jobs succeeded
(`checks`, `publication-build`, the three `edition-preview` jobs, `quickstart`, `template-install`
and `wheel-install`, whose portal staging assertion now expects nine `.qmd` files). The template
edition-preview job's first attempt hit the PR 177 WebKit table-observer flake
(`test_only_overflowing_table_wrappers_are_tab_stops`, four 390 px subtests `None != '0'`); its
rerun passed in 5m59s. The `0111` merge kept both `PORTAL_METRICS` additions and the guide-card
thumbnails; the `0108` merge kept both guide pages, the seven-card home grid and the nine-page
sitemap.

## Known gaps

- The versions are the audited pins of 2026-11-30. A toolkit, template, Quarto or dependency bump
  must update this page, `docs/architecture.md` and the tests together.
- The documentation links point at the `main` branch of the public hub, not at a released tag.
- The page is part of the Quarto portal; the legacy rollback generator (`--engine legacy`) does not
  render it, like the other guide pages.
- The wide journey needs 1100 px; between 601 and 1099 px it uses the vertical form, which is
  longer but readable and needs no horizontal scroll.
