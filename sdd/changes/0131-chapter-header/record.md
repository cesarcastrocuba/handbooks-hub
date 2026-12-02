# Change 0131 — Chapter header: one column, a quiet metadata line and a section card

Implementer: Claude. Reviewer: a different agent (Codex or Agy). Branch `feat/0131-chapter-header`,
stacked on `feat/0130-built-chrome` (change `0130`). This is step 4 of the design plan the Owner
approved on 2026-12-02 ("apruebo todo").

Write set:

- `tools/src/handbook_toolkit/reading_site.py`, `design.py` and `portal.py`;
- `render_data/html/handbook.css` and `render_data/portal/portal.css`;
- `chapter-desktop-after.png`;
- `tools/scripts/visual_audit.py`;
- `tools/tests/test_chapter_header.py`;
- `docs/design.md` and `CHANGELOG.md`;
- this record.

## Context

The 2026-12-02 design audit raised four findings on the chapter header (change `0122`):

- **C1.** "Use this chapter when" rendered at 24 px. It was an `h2`, and
  `#quarto-document-content h2` (specificity 1,0,1) beat `.handbook-chapter-rail-title` (0,1,0).
- **C2.** On a desktop the header put the intro and a 250 px rail side by side inside a 755 px main
  column. The horizontal track needed 512 px in a 465 px window, so the last step was masked, and
  the labels were clamped to three lines.
- **C3.** Three chips, each with a 2 px border, a tinted fill and its own accent, competed with the
  title.
- **C4.** The monospace face was used for interface numbers: the position label, the track
  numbers, the portal cover foot, the version line, the star count (in both `portal.py` and the Quarto portal `portal.css`) and the stack-page versions.

## Change

- **Layout (C2).** The header is one column: the breadcrumb, the title and the metadata line.
  Below it is one card with the section list on the left and the rail on the right. At 860 px and
  below the rail moves under the list. The list is vertical at every width, which is the phone
  layout of 0122, so labels wrap in full and the track never scrolls. The unused `track-step`
  metric is removed.
- **Metadata (C3).** One grey line, `n min read · k sections · w worked example`, with accent icons
  and no boxes. `_chip` becomes `_meta_item`.
- **Rail title (C1).** The rail title is a `p` label. Heading rules no longer reach it, and it stays
  out of the page outline. The rail keeps its named `complementary` role.
- **Numbers (C4).** The listed elements use the sans face with `tabular-nums`. The search palette's
  monospace is left to step 5 (D1).
- `visual_audit.py` removes C1, C2 and C4 from `KNOWN_GAPS`. C3 has no automated check; the
  browser test asserts that the metadata items have no border.

## Evidence

The sample `5e313fb` was built with this branch (`build-book --preview --version 0.6.3-preview
--no-optimize`) and the portal from `catalog/catalog.json`, then captured with `visual_audit.py
capture --strict`.

| Command | Result |
| --- | --- |
| Capture of this branch, first build | C1 and C2 pass. C4 failed on the Quarto portal's `.cover-foot`, which `portal.css` set in the monospace face. `portal.css` was fixed (cover foot, star count, stack versions). |
| Capture of change `0132` on top of this branch | C1, C2 and C4 pass, with every earlier check still passing |
| `unittest test_chapter_header` | 8 tests OK (Quarto and Playwright Chromium) |
| `unittest test_design_conformance test_design` | 39 tests OK |

`chapter-desktop-after.png` is the 1440 px chapter page. On a phone the card stacks: the list is
first and the rail is under it.

`make check` and `make full` were not run locally; the CI `checks` job runs them.

## Review fixes

Agy's review of PR 205 stopped at its quota, before a verdict. It had already noted three points, all fixed here:

- the write set did not list `portal.css` or `chapter-desktop-after.png`;
- the portal `.version` was not on tabular figures;
- a rail without a track (a chapter with no sections) kept its left border, or its top border when stacked, with nothing to separate. `.handbook-chapter-rail:only-child` now drops the border and the padding. `test_chapter_header` checks this at 1280 and 390 px.
