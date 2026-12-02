# Change 0124 — Toolkit 0.18.0

Implementer: oc10 (OpenCode) prepared every file and ran the checks; OpenCode then ran out of credit, so the coordinator (Claude Code) committed the prepared tree and opened the pull request without changing its content apart from the evidence below. Reviewer: a different agent. Merger: the coordinator after that review. Branch
`release/0124-toolkit-0.18.0` from `main` `73a6ebe`. Release preparation only: version files,
`CHANGELOG.md`, version statements and this record. No runtime code change, no tag, no template
release and no book repository.

## Included changes

Everything merged after `toolkit-v0.17.1` (`e491dce`) that belongs to this release:

| Change | PR / merge | What it adds |
| --- | --- | --- |
| `0116` | 189 / `df35a1f` | Documentation-currency checker extended to the current-state docs and portal pages; the `AGENTS.md` rule, PR checklist and `sdd/README.md` expectation. The check runs in `verify --full`. |
| `0118` | 192 / `cc70843` | Theme reveal in a 450 ms circle from Quarto's toggle on the portal and reading sites, with reduced-motion and no-View-Transitions fallbacks. |
| `0119` | 191 / `597399f` | Command-palette search on the reading sites and the portal over Quarto's `search.json`, grouped results, matched-term highlight and a phone layout. |
| `0120` | 194 / `46b30a3` | Content-only page transition: 150 ms out and 220 ms in on `#quarto-document-content`; header, sidebar and margin TOC stay still. |
| `0121` | 193 / `8339ad9` | Book sidebar option A (marks, counts, monospace numbers, current highlight, read rings, progress) and the phone top/bottom bars. |
| `0122` | 195 / `73a6ebe` | Built chapter header (breadcrumb, reading-time and section chips, section track, chapter-summary rail). |
| `0123` | 196 / `6818256` | Guide sidebar on the portal help pages, with groups, current page, level-2 scroll-spy and the phone bars in guide order. |

Outside the toolkit payload:

- `0114` (PR 187, `2dc6c9e`) and `0117` (PR 190, `ea62d46`) are record-only tag/documentation
  merges.
- `0115` (PR 188, `eb2d18d`) is the template `1.10.3` release that pins the tagged `0.17.1`; it
  changes the template and its documentation, not the toolkit. The template stays `1.10.3` and
  keeps pinning `0.17.1` in this change.

## Minor rationale

`0.18.0` is a minor release because it adds reader-facing features to the book reading site and the
portal: the theme reveal, the search palette, sidebar option A with read marks and phone bars, the
content-only page transition, the chapter header and the guide sidebar. It adds scripts and styles
but no command, descriptor field, profile rule or payload set change. The documentation-currency
check is a hub-side validator improvement. `0.17.1` was a patch because its only book-facing output
change was the table-focus script.

## What books get

A book that pins `toolkit: "0.18.0"` gets the reading-site changes above:

- a circular theme reveal when View Transitions are available (with reduced-motion and fallback
  paths);
- the command-palette search over its `search.json`;
- sidebar option A: the book's real parts with callout marks, front/chapter/appendix counts,
  monospace numbers, the current-page tint and inset bar, read rings after 90% of the scrollable
  range, and the progress line. Read paths stay in the reader's `localStorage`; without storage the
  sidebar renders without marks;
- the phone top bar (menu, title, palette search, theme), the 2 px progress line and the fixed
  Back/`Next` bar;
- the content-only page transition while the header and sidebar stay still;
- the built chapter header with reading time, section count, section track and the chapter-summary
  rail.

No print or Markdown builder changes. The payload evidence is recorded change by change:

| Change | PDF | Word | Markdown | Source |
| --- | --- | --- | --- | --- |
| `0118` | No change (record: web only) | No change (record: web only) | Not measured | Not measured |
| `0119` | No change (record) | No change (record) | No change (record) | Not measured |
| `0120` | No change (record: web only) | No change (record: web only) | Not measured | Not measured |
| `0121` | Not measured | Not measured | Not measured | Not measured |
| `0122` | No change (record) | No change (record) | No change (record) | Not measured |
| `0123` | Not applicable: portal only | Not applicable: portal only | Not applicable: portal only | Not applicable: portal only |

`0121` and `0123` add reading-site/portal HTML, CSS and JavaScript and touch no builder path; their
records did not measure the print, Markdown or source payloads separately, so those cells say
"not measured" rather than claiming a measurement. No Word check is needed because every included
change is HTML-only.

Whether the books take a new edition for `0.18.0` is an **Owner decision pending**. The coordinator
recommends new editions because readers see the change; `HUB-DEC-047` covered only the invisible
table-focus fix and does not decide this release. This change does not write a decision and does not
touch either book repository.

## Template

The template stays `1.10.3`. It pins toolkit `0.17.1` in `template/book/book.yaml` and
`template/book/requirements.txt` (`e491dcec26289a3ec4abf3b46a984fa1cfa75b3d`), and the agents page
card and versions note keep "Pinned toolkit 0.17.1" because they describe the template's pin. The
next template release moves that pin to `0.18.0` and updates `tools/tests/test_template.py`, the
template README and the hub status statements. No template release is part of this change.

## Files

| File | Change |
| --- | --- |
| `tools/pyproject.toml` | `version = "0.18.0"`. |
| `tools/src/handbook_toolkit/__init__.py` | `__version__ = "0.18.0"`. |
| `tools/tests/test_build.py` | The build fixture's toolkit pin and its replace strings move to `0.18.0`. |
| `tools/tests/test_cli.py` | The `version` output reads `handbook-toolkit 0.18.0`. |
| `CHANGELOG.md` | `[Unreleased]` moves to `[0.18.0] - 2026-12-02`, with the release summary and the missing `0123` entry; `[Unreleased]` stays empty. |
| `STATUS.md` | `Updated: 2026-12-02`; toolkit row starts with `0.18.0` prepared and awaiting the Owner's tag, then keeps the `0.17.1` history. |
| `README.md` | Status line: `0.18.0` prepared and awaiting its tag. |
| `docs/architecture.md` | Date, scope, context node and build-stack row move to `0.18.0` (release prepared; tag pending). |
| `docs/design.md` | Current toolkit statement moves to `0.18.0` (release prepared; tag pending). |
| `docs/implementation-plan.md` | Contract summary and Appendix A name `0.18.0`. |
| `tools/src/handbook_toolkit/render_data/portal/stack.qmd` | The three live "Under the hood" toolkit rows name `0.18.0`. |
| `sdd/changes/0124-toolkit-0.18.0/record.md` | This record. |

The template pins, `agents.qmd`, `test_template.py`, the agents assertion in `test_portal.py` and
`docs/book-upgrade.md` stay at `0.17.1`; they describe the template pin, not the current toolkit.
`docs/decisions.md` is not edited: this release writes no decision and the book edition is pending.

## Commands and results

All Python commands use a dedicated worktree venv (`python3 -m venv`, `requirements-dev.txt`,
`pip install -e tools`, Playwright 1.60.0), Python 3.12.

| Command | Result |
| --- | --- |
| `handbook-toolkit version` | `handbook-toolkit 0.18.0` |
| `python -m unittest test_cli -v` | `Ran 9 tests in 0.491s`, `OK`. |
| `python -m unittest test_doc_currency test_template` | `Ran 42 tests in 133.920s`, `OK`; the version statements and the unchanged template pin both pass. |
| `make check` | `Ran 775 tests in 1967.697s`, `OK`; `VERIFY: 5 check(s), 0 problem(s)`. |
| `make verify-full` | `documentation links: OK`, `documentation currency: OK`, `VERIFY (full): 7 check(s), 0 problem(s)`. |

No full book build was run; CI `edition-preview` covers the books.

## Evidence

- Branch `release/0124-toolkit-0.18.0` from `origin/main` `73a6ebe` (change `0122` merged; `0123` at
  `6818256`, toolkit tag `toolkit-v0.17.1` at `e491dce`).
- `handbook-toolkit version`: `handbook-toolkit 0.18.0`.
- `test_cli`: 9 tests, `OK`; `test_doc_currency` + `test_template`: 42 tests, `OK` (133.920 s).
- `make check`: 775 tests, `OK`; verify 5 checks, 0 problems.
- `make verify-full`: 7 checks, 0 problems.
- The docs and portal version statements that `doc_currency` reads are the toolkit development
  `0.18.0` and the template pin `0.17.1`; the template-facing statements stay `0.17.1`.

## Known gaps

- The tag `toolkit-v0.18.0` and the Owner's approval are outside this change; the status statements
  say the tag is pending.
- The template remains on `1.10.3` and pins `0.17.1` until its own release.
- The sample and Solutions Architecture books are not touched; whether they take a `0.18.0` edition
  is an Owner decision pending.
- The print, Markdown and source payloads were not measured for `0121` and `0123` (see the table);
  their write sets contain no builder path.
