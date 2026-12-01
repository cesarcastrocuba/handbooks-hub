# Change 0113 — Toolkit 0.17.1

Implementer: oc9 (OpenCode). Reviewer and merger: a different agent. Branch
`release/0113-toolkit-0.17.1` from `main` `081b43d`. Release preparation only: version files,
`CHANGELOG.md`, version statements and this record. No runtime code change, no tag, no template
release and no book repository.

## Included changes

Everything merged after `toolkit-v0.17.0` (tag `8b94672`) that belongs to this release:

| Change | PR / merge | What it adds |
| --- | --- | --- |
| `0104` | 177 / `c9e90e7` | Reading-site table focus: one scroll wrapper for float, callout and bare tables; `table-scrollers.js` sets `tabindex`/`role` only while a wrapper overflows and removes them at desktop; the script ships in the wheel. |
| `0112` | 185 / `f392c8f` | Test-only: the phone-table browser test waits for the script to mark the wrappers, removing the WebKit flake. No product change. |
| `0105` | 176 / `25117a5` | Hub catalog automation accepts several `slug=tag` pairs in one run and one `catalog/batch-<run-id>` branch. |
| `0106` | 180 / `c2f21ad` | The portal's collapsed navbar shows the GitHub icon in the top bar, with the 44 px target and the book tool. |
| `0107` | 179 / `369db70` | The portal guide visual system: transit lines, edition fan, automation split, annotated tree, home doors and ownership strip. |
| `0108` | 182 / `b054146` | The "Work with AI agents" portal guide page and its home card. |
| `0109` | 183 / `081b43d` | The "Under the hood" portal guide page with the stack, journey, ownership and trust boundaries. |
| `0111` | 181 / `7e4a16c` | The portal home feature band, guide-card thumbnails and grouped FAQ accordions. |
| `0110` | 178 / `be25626` | Documentation audit: corrected stale claims and rewrote `docs/architecture.md`. |

Two merges after the tag are outside the toolkit payload: template `1.10.2` (`0103`, PR 172,
`8a8ee4e`) pins the tagged `0.17.0`, and the `0100` record corrections (PR 173, `d3e5731`) are
documentation only. The catalog listing PR 174 (`93fce09`) changes the catalog, not the toolkit.

## Patch rationale

`0.17.1` is a patch because the only book-facing output change is the reading-site table focus
script of `0104` (with the test-only `0112`); the portal pages, catalog automation, documentation
and CI changes are hub-side. The `0104` record measured that the manuscript, PDF and Word editions
are unchanged, and `0112` changes a test only. No command, descriptor field, profile rule or payload
set changes.

## What books get

A book that pins `toolkit: "0.17.1"` gets the same reading site as `0.17.0` with one behavioural
change: table wrappers become a `tabindex="0"`/`role="region"` stop only while they overflow on a
phone, and callout and bare tables get the same wrapper, label, edge shadow and focus ring as
captioned tables. The PDF, Word, Markdown and source payloads are unchanged.

Books are **not** re-released for this patch. `HUB-DEC-047` records the Owner's decision of
2026-11-30 that the sample and the Solutions Architecture Handbook pick `0.17.1` up in their next
content edition; this change does not touch either book repository.

## Template

The template stays `1.10.2` and keeps pinning toolkit `0.17.0` in `template/book/book.yaml` and
`template/book/requirements.txt`; the agents page card also keeps "Pinned toolkit 0.17.0" because it
describes the template's pin. No template release is part of this change. The next template release
moves the pin to `0.17.1` and updates `tools/tests/test_template.py`, the template README and the hub
status statements.

## Files

| File | Change |
| --- | --- |
| `tools/pyproject.toml` | `version = "0.17.1"`. |
| `tools/src/handbook_toolkit/__init__.py` | `__version__ = "0.17.1"`. |
| `tools/tests/test_build.py` | The build fixture's toolkit pin and its replace strings move to `0.17.1`. |
| `tools/tests/test_cli.py` | The `version` output reads `handbook-toolkit 0.17.1`. |
| `CHANGELOG.md` | Everything under `[Unreleased]` moves to `[0.17.1] - 2026-11-30`, with the release summary; `[Unreleased]` stays empty. The stale "sixth home guide card" wording now says one of the seven cards. |
| `STATUS.md` | Toolkit row: `0.17.1` merged, awaiting the Owner's tag; the existing `0.17.0` history is kept. |
| `README.md` | Status line: `0.17.1` merged and awaiting its tag. |
| `docs/architecture.md` | Toolkit scope, context node and build-stack row move to `0.17.1` (tag pending). |
| `docs/design.md` | Current toolkit statement moves to `0.17.1` (release prepared; tag pending). |
| `docs/implementation-plan.md` | Contract summary and Appendix A name `0.17.1`. |
| `docs/decisions.md` | `HUB-DEC-047`: the books are not re-released only for the table-focus fix, they pick `0.17.1` up in their next content edition, and the Owner approved the tag after review and merge. |
| `tools/src/handbook_toolkit/render_data/portal/stack.qmd` | The three live "Under the hood" toolkit rows name `0.17.1`. |
| `tools/tests/test_portal.py` | The stack page test asserts every toolkit row equals `handbook_toolkit.__version__`. |
| `sdd/changes/0113-toolkit-0.17.1/record.md` | This record. |

## Commands and results

Run in the worktree venv (`.venv`, Python 3.12.3, editable `tools`, Playwright 1.60.0, Chromium,
Quarto 1.11.9).

| Command | Result |
| --- | --- |
| `handbook-toolkit version` | `handbook-toolkit 0.17.1` |
| `python -m unittest discover -s tools/tests -p 'test_cli.py' -v` | 9 tests, `OK` (0.549 s) |
| `make check` | `Ran 739 tests in 1715.794s`, `OK`; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)` (before the review fixes) |
| `python -m unittest test_cli test_build test_portal` (review head) | 95 tests, `OK` (704.146 s) |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` (documentation links and currency included, after the review fixes) |

No full book build was run; CI `edition-preview` covers the books.

## CI evidence

The release head `0c81923` (review fixes) passed run `46577729991`; all eight jobs succeeded
(`checks`, `publication-build`, `quickstart`, `template-install`, `wheel-install` and the three
`edition-preview` jobs). The earlier release head `73b4ebc` had also passed run `46541003950`. The
last commit adds only this evidence and changes no built file.

## Review follow-up (oc8, PR 186)

- **Major 1 — stack page version.** The three `handbook-toolkit` rows of `stack.qmd` now read
  `0.17.1`, and `test_stack_page_is_mobile_first_and_links_the_docs` asserts each row equals
  `handbook_toolkit.__version__`, so the next bump cannot miss it. A grep of `render_data/portal`
  leaves only the agents page's `0.17.0` card, which is the template pin and stays.
- **Major 2 — Owner decision recorded.** `docs/decisions.md` gains `HUB-DEC-047` (Approved) with the
  Owner's words and the no-book-re-release decision; `STATUS.md`, `CHANGELOG.md` and this record cite
  it instead of an unrecorded "Owner decision".
- **Minor 3 — prepared, not merged.** `STATUS.md` and `README.md` say `0.17.1` is prepared; the
  coordinator updates them to "merged and tagged" after the tag.

## Known gaps

- The template and the agents page keep the `0.17.0` pin until the next template release.
- The two book repositories are not re-released; they stay on `0.17.0` until their next content
  edition (`HUB-DEC-047`).
- The tag `toolkit-v0.17.1` and any Owner approval are outside this change; the status statements
  say the tag is pending.
- The `0104` browser evidence covers the reading site; no new PDF, Word or Markdown measurement was
  needed because the change does not touch those builders.

## Tag

The annotated tag `toolkit-v0.17.1` is object `a059696abe3ca415f530a800ee167efa94e1adf5`, created by
the coordinator after the Owner's approval (`HUB-DEC-047`) on 2026-12-01, and points at the merge
commit `e491dcec26289a3ec4abf3b46a984fa1cfa75b3d` (PR 186). Verified with
`git ls-remote origin 'refs/tags/toolkit-v0.17.1*'`, which reported the tag object and the peeled
commit, and with `git cat-file -p toolkit-v0.17.1`.

The Files table above describes the release preparation, when the tag was still pending; this
section records the later tag. No version file, built payload or book repository changed with it.
