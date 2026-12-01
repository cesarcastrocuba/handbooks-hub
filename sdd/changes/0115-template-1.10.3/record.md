# Change 0115 — Template 1.10.3

Implementer: oc9 (OpenCode). Reviewer and merger: a different agent. Branch
`release/0115-template-1.10.3` from `main` `2dc6c9e`. Release preparation only: template pin and
version statements, portal pages that describe the template pin, documentation and this record. No
toolkit code change, no tag and no mirror push.

## Context

Toolkit `0.17.1` is tagged at `e491dce` (`toolkit-v0.17.1`). Template `1.10.2` still pins `0.17.0`,
so a book created from it today would not get the `0.17.1` reading-site table-focus fix. The Owner
approved template `1.10.3` and its tag in `HUB-DEC-048`; existing books keep `HUB-DEC-047` and pick
`0.17.1` up in their next content edition.

## Change

- `template/book/book.yaml`: `toolkit: "0.17.1"`.
- `template/book/requirements.txt`: VCS pin `e491dcec26289a3ec4abf3b46a984fa1cfa75b3d` and the
  `toolkit-v0.17.1` comment.
- `template/book/README.md`: heading `# Book template 1.10.3` and the toolkit pin.
- `tools/tests/test_template.py`: the two `0.17.1` assertions.
- `agents.qmd`: the template-pin card and the versions note say `0.17.1`.
- `stack.qmd`: the live Template row says `1.10.3`.
- `tools/tests/test_portal.py`: the agents card and stack Template row are asserted against
  `template/book/book.yaml` and the template README heading, so a later bump cannot miss them.
- `README.md`, `STATUS.md`, `docs/architecture.md`, `docs/design.md`,
  `docs/implementation-plan.md`: template `1.10.3` and the prepared/tag-pending wording.
- `docs/book-upgrade.md`: new example "toolkit 0.17.0 to 0.17.1".
- `docs/decisions.md`: `HUB-DEC-048` (Approved).
- `CHANGELOG.md`: `[1.10.3] - 2026-12-01`.

## What books get

A book copied from template `1.10.3` pins toolkit `0.17.1` and gets the reading-site table focus
script: a wrapper is a `tabindex="0"`/`role="region"` stop only while it overflows on a phone, and
callout and bare tables get the same wrapper, label, edge shadow and focus ring as captioned tables
(change `0104`). The PDF, Word, Markdown and source payloads are unchanged, so the upgrade needs no
desktop Word check (`sdd/changes/0104-table-focus/record.md`). Existing books keep their current
edition and move the pin in their next content edition (`HUB-DEC-047`).

## Files

| File | Change |
| --- | --- |
| `template/book/book.yaml` | `toolkit: "0.17.1"`. |
| `template/book/requirements.txt` | Pin `e491dcec26289a3ec4abf3b46a984fa1cfa75b3d`, comment `toolkit-v0.17.1`. |
| `template/book/README.md` | Template `1.10.3`, toolkit `0.17.1`. |
| `tools/tests/test_template.py` | The two toolkit-pin assertions. |
| `tools/src/handbook_toolkit/render_data/portal/agents.qmd` | Template-pin card and note say `0.17.1`. |
| `tools/src/handbook_toolkit/render_data/portal/stack.qmd` | Template row says `1.10.3`. |
| `tools/tests/test_portal.py` | Agents pin and stack template version asserted against the template files. |
| `README.md` | Template row `1.10.3`. |
| `STATUS.md` | Template row: `1.10.3` prepared, tag approved 2026-12-01 (`HUB-DEC-048`), mirror/tag after merge. |
| `docs/architecture.md`, `docs/design.md`, `docs/implementation-plan.md` | Template `1.10.3`. |
| `docs/book-upgrade.md` | Example "toolkit 0.17.0 to 0.17.1". |
| `docs/decisions.md` | `HUB-DEC-048`. |
| `CHANGELOG.md` | `[1.10.3] - 2026-12-01`. |
| `sdd/changes/0115-template-1.10.3/record.md` | This record. |

## Commands and results

Run in the worktree venv (`.venv`, Python 3.12.3, editable `tools`, Playwright 1.60.0, Chromium,
Quarto 1.11.9).

| Command | Result |
| --- | --- |
| `make check` | `Ran 740 tests in 1673.921s`, `OK`; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)` |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` (documentation links and currency included) |
| `python3 tools/scripts/export_template.py --output /tmp/opencode/export-0115` | `exported 22 files`; `book.yaml` has `toolkit: "0.17.1"`, `requirements.txt` pins `e491dcec26289a3ec4abf3b46a984fa1cfa75b3d`, `README.md` heading is `# Book template 1.10.3` |

No full book build was run; CI `template-install` and `edition-preview (template)` cover it.

## Owner gates and the mirror

The toolkit tag `toolkit-v0.17.1` is already approved and pushed at `e491dce`; this release adds no
toolkit change.

1. The Owner approved template `1.10.3` and the tag `template-v1.10.3` on 2026-12-01
   (`HUB-DEC-048`).
2. After the merge, the coordinator publishes the generated mirror
   `cesarcastrocuba/handbooks-template` from a clean hub clone at the reviewed commit, following
   `docs/template-distribution.md`: `export_template.py` → `diff -r` must print nothing → commit
   "chore(template): publish template 1.10.3" → push `main` → tag `template-v1.10.3` → push the tag.
   These are Owner/coordinator steps outside this pull request; the mirror is never edited directly.
3. Existing books are not re-released; they move to `0.17.1` in their next content edition
   (`HUB-DEC-047`).

## CI evidence

The release head `2d17690` passed run `46629612540`; all eight jobs succeeded (`checks`,
`publication-build`, `quickstart`, `template-install`, `wheel-install` and the three
`edition-preview` jobs). The last commit adds only this evidence and changes no built file.

## Mirror and tag

The coordinator exported the merged template, published the mirror
`cesarcastrocuba/handbooks-template` at commit `89fd6b3` and created `template-v1.10.3` (tag object
`1ef9808`) on 2026-12-01, after the Owner's approval (`HUB-DEC-048`). `git ls-remote` on the mirror
returns the tag object and the peeled commit `89fd6b31a27127606a25841ae16ed27ff9344a8d`. The hub
documentation update is change `0117`.

## Known gaps

- The mirror push and tag were completed by the coordinator after the merge (tag object `1ef9808`,
  mirror commit `89fd6b3`); the release pull request itself did not push the mirror.
- Existing book repositories keep their current pin and edition (`HUB-DEC-047`).
- The template version is not stored in a machine-readable field; the test uses the
  `# Book template X.Y.Z` heading of `template/book/README.md`, which is the documentation-currency
  source.
