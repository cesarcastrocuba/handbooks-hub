# Change 0122 — Chapter header

Implementer: oc9 (OpenCode). Reviewer and merger: a different agent. Branch
`feat/0122-chapter-header` from `main` `597399f`. Reading-site HTML change; no manuscript, PDF, Word
or Markdown payload change, no profile or template version change, no version bump, tag or release,
and no `STATUS.md` edit.

## Context

The Owner approved the chapter header from the live reading-site sketch as decision `HUB-DEC-050`
(row recorded with change `0121`; this change does not add or edit it). The sketch shows a
breadcrumb above the title, three chips under it and a clickable section track, with the chapter's
own "When to Use This Chapter" callout reused beside the title. The numbers are measured at build
time, and the callout text must not be duplicated.

## Change

### Build transform

`reading_site.py` gains `chapter_header_html` and `add_chapter_headers`. `build.py` calls
`add_chapter_headers(workspace / "_output", groups)` right after `mark_table_scrollers`, once the
Quarto HTML is rendered. The transform runs only on the pages listed as chapters and appendices in
`groups`, so front matter, part pages and generated lists keep their current markup and get no
header. Chapters receive `Chapters / Chapter N of M`; appendices receive
`Appendices / Appendix X`, with the letter taken from the page's position.

Counts come from the rendered page, never from the browser:

- body words of `<main>` divided by 230 words a minute, rounded, with a floor of one minute;
- level-2 `section` elements that carry an `id` and an `h2`, reported as `k sections`;
- level-2 headings whose title contains "Worked example", reported only when the count is at least
  one.

The transform removes Quarto's own page breadcrumb inside the title block, because it repeats the
new breadcrumb and links to a chapter at the same level; the built breadcrumb is plain text with no
invented link targets. The title block itself is kept in place.

### Section track

The track lists every level-2 section as `<li><a href="#id"><i>number</i><span>title</span></a></li>`
inside an ordered list, so it is a list of real links that navigate without scripts. The header
shows `In this chapter` and a `number of last-number` position label. It sits under the title block
and the rail, at the full width of the reading column, because seven to fifteen real section titles
do not fit in the column that is left beside a 250 px rail. Each label is clamped to three lines with
the full title in its `title` attribute, so a long title never breaks the row; the page still shows
every section in the Contents sidebar.

### Rail from the existing callout

`_when_to_use` scans balanced `div` blocks for a callout whose text contains "when to use this
chapter", extracts its `<li>` text and removes the whole callout. The rail renders those items with
their own list; the callout is not copied. A chapter without that callout gets no rail, and no rail
text is authored by the toolkit.

### Styles and script

`handbook.css` adds the header, breadcrumb, chip, track and rail rules, using contract tokens only
(`muted`, `text`, `accent`, `accent-solid`, `on-solid`, the note/warning/tip callout accents,
`canvas`, `surface`, `border`). Two new metrics, `book-metric-47` (250 px rail) and `book-metric-48`
(860 px stack), keep the raw lengths out of the stylesheet. The rail stacks under the intro at 860 px
and below, and the track turns vertical at 600 px.

`render_data/html/chapter-header.js` is packaged in `RESOURCE_NAMES` and injected by
`build_staging.py` as `<script id="handbook-chapter-header">`. On scroll and resize it marks the
section passing a quarter of the viewport as `is-current`, the ones above as `is-done`, and updates
the position label, coalescing work in `requestAnimationFrame`. It adds no animation. Without the
script the links still navigate; no count or layout depends on it.

## Merge with change 0121

`origin/main` merged change `0121` (book sidebar and phone bars) at `8339ad9` while this pull request
was open. Both changes inject scripts in `build_staging.py`; the merge keeps one loop that injects
`handbook-reading-nav`, `handbook-search-palette`, `handbook-chapter-header` and
`handbook-theme-transition`, and `test_build.py` allows all four ids. The phone bar reads its title
from `#title-block-header .title`, which this change keeps in place inside the header, so the bar
shows `3 Architecture Decisions`. The screenshots and the sample build below come from the merged
tree: at 1280 px the header sits beside the sidebar's marks and progress line, and at 390 px it sits
below the phone bar and above the fixed Back/Next bar.

## Tests

- `tools/tests/test_chapter_header.py` runs six unit tests on a fixture page that already carries the
  packaged script: the counts (`2 min read`, `3 sections`, `1 worked example`), the breadcrumb, the
  rail items appearing once with the callout removed, no rail and no worked chip when the callout and
  the heading are absent, the appendix breadcrumb and letter, front matter staying untouched, and a
  second pass keeping one header. One browser test renders a real Quarto book in Chromium and checks
  at 1280 px that the header, four track items, worked chip and two rail items exist, that the page
  keeps no callout, that clicking the second track link navigates to `#second-topic`, that scrolling
  marks it current, and that the page does not overflow; then at 390 px that the header is one column
  with no overflow, and at 320 px that `scrollWidth` stays at 320. Playwright is installed in this
  worktree, so the browser test ran; it skips only where Playwright is absent.
- `test_build.py` asserts the pilot page carries the chapter header, `Chapter 1 of 1` and
  `0 sections`, and keeps `handbook-chapter-header` in the packaged-script allow-list.
- `test_design_conformance.py` passes with the new CSS; it scans for raw colours and dimensions.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/reading_site.py` | Header transform, counts, track and rail extraction. |
| `tools/src/handbook_toolkit/build.py` | Calls `add_chapter_headers` after the HTML render. |
| `tools/src/handbook_toolkit/build_staging.py` | Injects the header script. |
| `tools/src/handbook_toolkit/render_resources.py` | Packages and stages `chapter-header.js`. |
| `tools/src/handbook_toolkit/render_data/html/chapter-header.js` | Current/done track marking. |
| `tools/src/handbook_toolkit/render_data/html/handbook.css` | Header, chip, track and rail styles. |
| `tools/src/handbook_toolkit/design.py` | Metrics 47 and 48. |
| `tools/tests/test_chapter_header.py` | Unit and Chromium browser tests. |
| `tools/tests/test_build.py` | Built-page and script-id assertions. |
| `docs/design.md`, `CHANGELOG.md` | Documentation and `[Unreleased]` entry. |
| `sdd/changes/0122-chapter-header/*.png` | Screenshots of the Solutions Architecture chapter 3. |

## Commands and results

Run in the worktree venv (`.venv`, Python 3.12.3, Playwright with Chromium, Firefox and WebKit,
Quarto 1.11.9).

| Command | Result |
| --- | --- |
| `python -m unittest test_chapter_header` | 7 tests, `OK` (6.2 s), including the Chromium browser test after the review of the track layout |
| `python -m unittest test_design_conformance test_chapter_header` | 21 tests, `OK` |
| `python -m unittest test_build.BuildTests.test_builds_verified_seven_file_directory_and_source_comment` | 1 test, `OK` (30.2 s) |
| `make check` (before the `0121` merge) | `Ran 758 tests in 2070.639s`, `OK`; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)` |
| `python -m unittest test_chapter_header test_reading_site` (merged tree) | 36 tests, `OK` (122.6 s) |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` |
| `PYTHONPATH=tools/src python -m handbook_toolkit build-book --repo ../handbook-solutions-architecture --commit c8e594c --output /tmp/opencode/sa-0122 --preview --version 6.0.1-preview --mode chapter` | exit 0, `/tmp/opencode/sa-0122: OK`; 19 chapters and 11 appendices checked, 0 problems |

## Screenshots

Captured from the sample Solutions Architecture build (`c8e594c`, this branch's toolkit,
`--mode chapter --preview --version 6.0.1-preview`) of
`manuscript/chapters/ch03-architecture-decisions.html`, at 1280 and 390 px in light and dark:
`chapter3-1280-light.png`, `chapter3-1280-dark.png`, `chapter3-390-light.png`,
`chapter3-390-dark.png`. They are captured from the build of the merged tree, so the 1280 px views
show the `0121` sidebar marks and the 390 px views show its phone bar and Back/Next bar. The page
shows `Chapters / Chapter 3 of 19`, `22 min read`, `7 sections`,
`1 worked example`, seven track items and four rail items; `scrollWidth` equals the viewport width at
1280, 390 and 320 px and no page error was logged. The same build gives `Appendices / Appendix B`
with 15 track items on appendix B, and front matter and the analytic index have no header.

## Known gaps

- The track sits under the rail instead of beside the title: seven to fifteen real section titles do
  not fit in the column left by a 250 px rail. Each label is clamped to three lines and keeps the
  full title as a tooltip.
- Quarto's own page breadcrumb is removed on chapter and appendix pages; the built crumb is plain
  text and does not link back to the Chapters page, so no link target is invented.
- Reading time is body words divided by 230, measured on the rendered page; it includes headings,
  captions and code tokens and does not weight tables or figures.
- Rail items are flattened to text, so inline links or emphasis inside the original callout list are
  not preserved.
- The browser test runs in Chromium; Firefox and WebKit are not exercised for this header.
