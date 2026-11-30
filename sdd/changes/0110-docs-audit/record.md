# Change 0110 — Documentation audit of README and docs

Implementer: oc9 (OpenCode). Reviewer and merger: a different agent. Branch
`docs/0110-docs-audit` from `main` `93fce09`, merged with `main` `25117a5` (PR 176) and `369db70`
(PR 179, change `0107`). Documentation only: no policy, decision, workflow, toolkit or template
change, no version bump, tag or release, and no `STATUS.md` edit.

## Scope

Audit `README.md` and every file in `docs/` against the code at this commit, the workflows in
`.github/workflows/` and `template/book/.github/workflows/`, the template, the catalog and
`STATUS.md`/`docs/decisions.md`. `docs/decisions.md` is the decision source and was read but not
edited. Each file below lists what was wrong, the evidence that contradicts it, and the fix. The
audit also rewrote `docs/architecture.md`, which was dated 2026-11-06 and still described the
deliberately empty scaffold.

## Findings and fixes

### Stale or wrong claims

| File | Stale claim | Evidence | Fix |
| --- | --- | --- | --- |
| `README.md` | "Phases 1 to 5 complete; Phase 6 in progress" | `STATUS.md`: Phase 6 (`HUB-DEC-043`) is complete | "Phases 1 to 6 complete" |
| `README.md` | The portal sources were an "opt-in candidate behind the page-weight parity gate" | `portal-pages.yml` renders `--engine quarto`; `HUB-DEC-041`; `docs/portal.md` | The Quarto portal is deployed; legacy generator for rollback |
| `README.md` | Build needs only Quarto, Poppler and qpdf | `release.yml` passes `--require-page-numbers` and installs `libreoffice-writer`; `requirements-dev.txt` has `tinycss2` | Added LibreOffice Writer and `tinycss2` |
| `docs/architecture.md` | Dated 2026-11-06; "the scaffold deliberately does not contain a Quarto build pipeline … GitHub repository metadata, Pages configuration or release workflows" | `.github/workflows/` has CI, portal and catalog workflows; `template/book/.github/workflows/` has CI, release and initialize workflows; the toolkit builds seven-file releases | Rewrote the document (see below) |
| `docs/setup.md` | "The deployed single-page portal … building the opt-in Quarto candidate" | `portal-pages.yml` deploys `--engine quarto` (`HUB-DEC-041`) | Deployed portal is the Quarto website; legacy engine is rollback |
| `docs/setup.md` | "The profile … is not yet resolved from the installed package; an explicit `--profile` is required" | `build.py`/`profile_resources.load_profile` resolves the exact `book.yaml` pin; only `validate-manuscript` requires an explicit path | Scoped the limitation to `validate-manuscript` and documented `build-book` resolution |
| `docs/design.md` | "The current single-page portal remains deployed because the Quarto candidate is heavier" | `portal-pages.yml`; `HUB-DEC-041`; `docs/portal.md` | Quarto website is deployed; legacy generator is the rollback path |
| `docs/design.md` | "The same page is `design.html` in the opt-in portal website" | Same evidence | "deployed portal website" |
| `docs/editorial-contract.md` | "Until those validators exist, reviewers enforce this contract manually" | `tools/src/handbook_toolkit/cli.py` exposes `validate-manuscript`, `validate-book --full`, `validate-references`; `manuscript.py` implements the rules; `profiles/standard/profile.yaml` classifies every rule | Describes the shipped enforcement and the automated/assisted/manual split |
| `docs/operations-runbook.md` | Case 2 asks for "the 6 verified assets" | `publication-build.md` and `build.py` produce seven files; the release workflow publishes seven | "seven verified assets" |
| `docs/portal.md` | "The single-page generator's templates remain while it is deployed" | `HUB-DEC-041` deploys Quarto; the legacy engine is kept for rollback, not deployed | "remain in the toolkit for rollback" |
| `docs/publication-build.md` | "Opt-in prose cross-reference links (unreleased, change 0052)" and "glossary … (unreleased, change 0053)" | `CHANGELOG.md` ships both in toolkit `0.14.0` (changes `0052`/`0053`) | Marked as shipped in `0.14.0` |
| `docs/catalog-automation.md` | "The verifier is unauthenticated and can hit GitHub's shared rate limit" | `catalog-update.yml` and `portal-pages.yml` pass `GITHUB_TOKEN`; `catalog_verification` authenticates when set; the runbook says the same | The workflow is authenticated; only a local run without a token is anonymous |
| `docs/clean-clone.md` | Step 1 installs only Poppler | `clean-clone.yml` installs `qpdf` and `libreoffice-writer`, verifies qpdf ≥ 11 and requires `pdfinfo`, `pdftotext`, `qpdf` and `soffice` | Added qpdf, LibreOffice and the version checks |
| `docs/author-guide.md` | "Do not attach extra files" | `release.yml` packages the opt-in `release-assets` target as `book-extras.zip`/`EXTRAS-SHA256SUMS.txt` (change `0057`); `book-upgrade.md` documents it | Explains the validated opt-in extras pair |
| `docs/assumptions.md` | A-10 "No GitHub organization or repository names are fixed yet"; open questions still open | `STATUS.md` lists the hub, template, sample and Solutions Architecture repositories; `HUB-DEC-043` | Marked as the Phase 1 record and added current resolutions |
| `docs/implementation-plan.md` | "Phase 6 — Migration evaluation (deferred)", "migration deferred", `handbook-toolkit book check/build` as planned commands, "move the sample book to toolkit 0.5.0, then start Phase 5" | `HUB-DEC-043` approved a new repository; `cli.py` ships `validate-book`, `validate-references`, `build-book`; `STATUS.md` shows Phase 6 complete | Updated the phase overview, Phase 6 note, current/shipped command tables, decision row, next-actions pointer and Appendix A |
| `docs/template-distribution.md` | Export output list omitted `AGENTS.md`, `NOTICE.md` and `docs/figures.md` | `template/book/` contains all three; `export_template.py` reports 22 files | Listed the files |
| `docs/publication-contract.md` | "Pin Quarto, Pandoc, Python, Graphviz and Python dependencies" implied Graphviz is a hub dependency | The hub build does not use Graphviz; a book may use it for its own figures | Clarified Graphviz as book-side |
| `docs/book-upgrade.md` | The 0.17.0 example pointed at template 1.10.1 without saying what 1.10.2 changes | Template 1.10.2 only moves the toolkit pin to `0.17.0`; the workflows are unchanged | Stated the pin-only change |
| `docs/architecture.md` | Missing build stack and delivery flow | The repository ships Quarto, Typst, Pandoc, qpdf, Poppler, LibreOffice, Playwright and pinned Actions | Rewritten with both diagrams and the tables below |

### Missing important facts

- `docs/architecture.md` now records the repositories (hub, template mirror, two books and the
  frozen private reference), components, exact build stack, CI jobs, release workflow, Pages
  deployment and external verification, catalog update, portal build (stars and SEO) and trust
  boundaries. It contains one mermaid context diagram and one delivery-flow diagram.
- `docs/clean-clone.md` now cites the later successful matrix run `44915766650` (594 tests, 0 skips)
  in addition to the Phase 5 run.
- `README.md` now has explicit `docs/architecture.md` and build-dependency rows.

### Broken links

A script resolved every relative Markdown link in `README.md` and `docs/*.md`: **0 missing targets**.
`make verify-full` later ran the repository documentation-link and currency checks with 0 problems.

## Files

| File | Change |
| --- | --- |
| `README.md` | Current phase, portal row, build/test dependencies, architecture row. |
| `docs/architecture.md` | Full rewrite: context diagram, repositories, components, build stack, delivery flow, CI, release, Pages, catalog, portal, trust boundaries. |
| `docs/setup.md` | Render toolchain, profile resolution, seven-file build and deployed Quarto portal. |
| `docs/design.md` | Current status, deployed portal surface and rollback wording. |
| `docs/editorial-contract.md` | Shipped mechanical enforcement and rule classifications. |
| `docs/operations-runbook.md` | Seven assets in the roll-forward case. |
| `docs/portal.md` | Legacy generator kept for rollback, not deployed. |
| `docs/publication-build.md` | LibreOffice requirement and shipped feature headings. |
| `docs/catalog-automation.md` | Authenticated verification and the local-token recovery. |
| `docs/clean-clone.md` | qpdf/LibreOffice prerequisites and later matrix evidence. |
| `docs/author-guide.md` | Opt-in book-owned extras. |
| `docs/assumptions.md` | Phase 1 scope note and resolved questions. |
| `docs/implementation-plan.md` | Current phase status, shipped commands, Appendix A rows. |
| `docs/template-distribution.md` | Complete export file list. |
| `docs/publication-contract.md` | Graphviz is book-side. |
| `docs/book-upgrade.md` | Template 1.10.2 pin-only clarification. |
| `CHANGELOG.md` | `[Unreleased]` entry. |
| `sdd/changes/0110-docs-audit/record.md` | This record. |

`docs/adapter-contract.md`, `docs/artifact-inspection.md`, `docs/catalog-contract.md`,
`docs/decisions.md`, `docs/profile-distribution.md`, `docs/publication-integrity.md`,
`docs/reference-validation.md` and `docs/shared-rendering.md` were checked and needed no change:
the adapter 12-line limit matches `test_adapters.py` and `.github/copilot-instructions.md` exists;
the profile snapshots `0.2.0`, `1.0.0` and `1.1.0` exist; the manifest and reference descriptions
match the modules. `decisions.md` is the decision source and was not edited.

## Commands and results

Run in the worktree venv (`.venv`, Python 3.12.3, `pip install -r requirements-dev.txt`).

| Command | Result |
| --- | --- |
| Relative-link script over `README.md` and `docs/*.md` | 0 missing targets |
| `make check` | `Ran 733 tests in 939.284s`, `OK (skipped=19)`; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)` |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` (documentation links and currency included) |

The known `NativeMotionBrowserTests` flake did not reproduce; no rerun was needed. Both commands ran
again after `origin/main` (PR 176 then PR 179, change `0107`) was merged into the branch; the count
rose from 718 to 733 tests because of the new tests from changes `0105` and `0107`.

## Review follow-up (oc8, PR 178)

Review of `8400b79` requested four items; all are addressed in the follow-up commit:

1. **Major — batch catalog update.** `docs/architecture.md` now describes the `releases` input with
   one or more `slug=tag` pairs, applies each pair, verifies the combined catalog once and pushes
   `catalog/batch-<run-id>`. The delivery diagram says "Update latest_release for each pair", and the
   workflow list no longer calls the job single-book.
2. **Minor — `tinycss2`.** `docs/setup.md` now lists `tinycss2` with `fonttools` and `brotli` for the
   font, archive and reading-site CSS tests.
3. **Minor — page-weight figure.** `docs/design.md` cites `HUB-DEC-041` and the change `0033`
   evidence without restating a conflicting byte count. `docs/portal.md` was corrected from
   2,425,994 to the measured **2,426,150** bytes in the same evidence.
4. **Optional — change `0107`.** `docs/design.md` and `docs/portal.md` name the transit line, edition
   fan, automation split, annotated tree, home doors and ownership strip as change `0107` components
   that reuse the tokens and `PORTAL_METRICS`.

The branch also merged `origin/main` at `369db70`; `CHANGELOG.md` keeps the `0105`, `0107` and `0110`
`[Unreleased]` entries.

## CI evidence

The head `d9028c9` (review fixes on top of `e264e6d`) passed run `46480768631`; all eight jobs
succeeded: `checks`, `publication-build`, `quickstart`, `template-install`, `wheel-install` and the
three `edition-preview` jobs (template, sample and Solutions Architecture). The docs content is in
`0610e31`/`b0cc2a7` and `d9028c9`; the final commit adds only this evidence to the record and changes
no built file.

## Known gaps

- The audit judges documentation against this commit. The branch is merged with `origin/main` after
  PRs 176 and 179, so the catalog documentation keeps the batch `releases` input from change `0105`
  and the guide/portal wording names the change `0107` components.
- `STATUS.md` was not edited (task rule), even though its catalog versions (`v0.6.0`, `v6.0.1`)
  predate the merged catalog (`v0.6.1`, `v6.0.2`, PR 174); the catalog contract and architecture point
  to the catalog as the machine-readable source.
- The architecture pictures are mermaid source checked by inspection, not rendered by a diagram
  linter.
- Visual claims in `docs/design.md` are inherited from the design contract and its tests; this audit
  did not re-measure rendered pages.
