# Change 0122 — Chapter header

Implementer: oc9 (OpenCode). Reviewer and merger: a different agent. Branch
`feat/0122-chapter-header` from `main` `597399f`, merged with `main` three times (`0121` at
`8339ad9`, `0120` at `46b30a3`, `0123` at `6818256`). Reading-site HTML change; no manuscript, PDF,
Word or Markdown payload change, no profile or template version change, no version bump, tag or
release, and no `STATUS.md` edit.

## Context

The Owner approved the chapter header from the live reading-site sketch as decision `HUB-DEC-050`
(row recorded with change `0121`; this change does not add or edit it). The sketch shows a
breadcrumb above the title, chips under it, the section track under the chips in the text column and
the chapter's own "When to Use This Chapter" callout reused as a rail beside it. The numbers are
measured at build time, and the callout text must not be duplicated.

## Change

### Build transform

`reading_site.py` gains `chapter_header_html` and `add_chapter_headers`. `build.py` calls
`add_chapter_headers(workspace / "_output", groups)` right after `mark_table_scrollers`, once the
Quarto HTML is rendered. Only pages listed as chapters and appendices in the reading order are
transformed. The reading order's `front` group is removed from that list before numbering, so the
book's Front matter part keeps its markup and chapters still start at `Chapter 1 of M`. Chapters
receive `Chapters / Chapter N of M`; appendices receive `Appendices / Appendix X`, with the letter
taken from the page's position.

Counts come from the rendered page, never from the browser:

- body words of `<main>` divided by 230 words a minute, rounded, with a floor of one minute;
- level-2 `section` elements that carry an `id` and an `h2`, reported as `k sections`;
- level-2 headings whose title contains "Worked example", reported only when the count is at least
  one. The standard profile's `worked-example` anatomy uses the section title `Worked Example`, so
  the heading text is the marker the profile guarantees; a book that renames that section would not
  count it.

Reading time uses the rendered text, not the manuscript source: chapter 3 of the sample book gives
`22 min read`, while its 5,347 raw words would give 23 at the same rate. Headings, captions and code
tokens count and no medium is weighted differently.

The transform removes Quarto's own page breadcrumb inside the title block, because it repeats the new
breadcrumb and links to a chapter at the same level; the built breadcrumb is plain text with no
invented link targets. The title block itself is kept in place.

### Section track

The track lists every level-2 section as `<li><a href="#id"><i>number</i><span>title</span></a></li>`
inside an ordered list, so it is a list of real links that navigate without scripts. It sits under
the chips in the text column on wide screens, as in the sketch, with the rail beside it; below 860 px
the header stacks into one column and the track takes the full width. The header shows `In this
chapter` and a `number of last-number` position label. Each label is clamped to three lines with the
full title in its `title` attribute.

A chapter with more sections than fit scrolls the track inside its own box (`overflow-x: auto`), never
the page; appendix B with 15 sections uses that scroll on a desktop. The first link carries
`aria-current="step"` at build time and the script moves it as the reader scrolls.

### Rail from the existing callout

`_when_to_use` scans balanced `div` blocks for a callout whose text contains "when to use this
chapter", extracts its `<li>` text and removes the whole callout. The rail renders those items with
their own list; the callout is not copied. A chapter without that callout gets no rail, and no rail
text is authored by the toolkit.

### Styles and script

`handbook.css` adds the header, breadcrumb, chip, track and rail rules, using contract tokens only
(`muted`, `text`, `accent`, `accent-solid`, `on-solid`, the note/warning/tip callout accents,
`canvas`, `surface`, `border`). Three new metrics, `book-metric-47` (250 px rail), `book-metric-48`
(860 px stack) and `book-metric-49` (4.5 rem track step), keep the raw lengths out of the stylesheet.
The rail stacks under the intro at 860 px and below, and the track turns vertical at 600 px.

`render_data/html/chapter-header.js` is packaged in `RESOURCE_NAMES` and injected by
`build_staging.py` as `<script id="handbook-chapter-track">`. On scroll and resize it marks the
section passing a quarter of the viewport as `is-current`, sets its link to `aria-current="step"`,
marks the sections above it as done and updates the position label, coalescing work in
`requestAnimationFrame`. It adds no animation. Without the script the links still navigate; no count
or layout depends on it.

## Merges and the page transition

`origin/main` merged change `0121` (book sidebar and phone bars) at `8339ad9`, change `0120`
(content-only page transition) at `46b30a3` and change `0123` (portal guide sidebar) at `6818256`
while this pull request was open. `0123` shares `reading.css` and `reading-nav.js` with the book site;
it merges cleanly and changes no chapter-header rule, and the browser fixture loads the merged files. All three changes
inject scripts in `build_staging.py`; the merge keeps one loop that injects `handbook-reading-nav`,
`handbook-search-palette`, `handbook-chapter-track`, `handbook-theme-transition` and
`handbook-page-transition`, and `test_build.py` allows all five ids. The phone bar reads its title
from `#title-block-header .title`, which this change keeps in place inside the header, so the bar
shows `3 Architecture Decisions`.

The page transition names `#quarto-document-content` with `view-transition-name: handbook-content`.
The header is inserted inside that element and none of its rules create another view-transition name,
so the header fades and slides with the content on cross-page navigation, as the sketch intends; the
browser test asserts the header's closest `#quarto-document-content` ancestor. Static content, the
sidebar and the phone bars stay still.

Screenshots and the sample build below come from the tree with both merges: at 1280 px the header sits
beside the sidebar's marks and progress line, and at 390 px it sits below the phone bar and above the
fixed Back/Next bar.

## Tests

- `tools/tests/test_chapter_header.py` runs seven unit tests: the counts (`2 min read`, `3 sections`,
  `1 worked example`), the breadcrumb, the rail items appearing once with the callout removed, no rail
  and no worked chip when the callout and the heading are absent, the appendix breadcrumb and letter,
  front matter staying untouched, a Front matter part listed under `chapters` staying untouched with
  the following chapter numbered `1 of 1` and carrying `aria-current="step"`, and a second pass
  keeping one header.
- One browser test renders a real Quarto book with `handbook.css`, `reading.css`, the header script
  and the `0121` sidebar/phone script. At 1280 px it checks the header, four track items, worked chip
  and two rail items, that the page keeps no callout, that clicking the second track link navigates
  to `#second-topic`, that scrolling marks it current and moves `aria-current` to it, that the header
  is inside `#quarto-document-content`, and that the track ends before the rail starts and the page
  does not overflow. At 390 px it checks one column, the phone bar and Back/Next bar and no overflow;
  at 320 px it checks the same bars and `scrollWidth` 320. Playwright is installed in this worktree,
  so the browser test ran; it skips only where Playwright is absent.
- `test_build.py` asserts the pilot page carries the chapter header, `Chapter 1 of 1` and
  `0 sections`, and keeps `handbook-chapter-track` and the other packaged ids in the allow-list.
- `test_design_conformance.py` passes with the new CSS; it scans for raw colours and dimensions.

## Review follow-up (PR 195)

Review of `771609753c7a4b1324db7d78f424ecc19955a25a` requested changes. Responses:

1. **Front matter.** The artifact at that commit does not carry header markup on the two named pages:
   in `book-html.zip`, `grep -c 'class="handbook-chapter-head"'` returns 0 for
   `manuscript/front-matter/document-control.html` and `manuscript/front-matter/introduction.html`,
   and the CI build of the same commit has 30 headers, exactly 19 chapters plus 11 appendices. The
   `handbook-chapter-head` text the review matched is the injected script id
   `handbook-chapter-header`, which starts with the class name; `Chapters` is the sidebar group label.
   The underlying risk is real for a book whose reading order repeats front matter under `chapters`,
   so the transform now removes the reading order's `front` entries from both the transform and the
   chapter numbering, a test covers a Front matter part listed under `chapters`, and the script id is
   renamed `handbook-chapter-track` so no class name appears as a substring on every page. The
   rebuilt sample book has 0 headers on its three front-matter pages, on back matter and references.
2. **Reading time.** Kept the rendered-text count: `22 min read` for chapter 3, and stated the
   method and the 22-versus-23 difference in the record and `docs/design.md`.
3. **Track placement.** Restored the sketch: the track is under the chips in the text column with the
   rail on the right at 1280 px (track right edge 715, rail left edge 735), and it takes the full
   width only when the header stacks below 860 px. A 15-section appendix scrolls inside the track box.
4. **Current step.** The first link carries `aria-current="step"` at build time and the scroll-spy
   moves it; the browser test asserts exactly one such link after scrolling.
5. **Reproducible command.** The record now uses the full commit
   `c8e594cca4636f510e0d96087c28981d2580cdd0`.
6. **Phone bars in the fixture.** The browser fixture now loads `reading.css` and `reading-nav.js` and
   asserts the `0121` phone bar and Back/Next bar at 390 and 320 px; a 320 px screenshot is added.
7. **IntersectionObserver.** The script keeps the scroll/`requestAnimationFrame` chooser: it recomputes
   from the actual section positions on resize and needs no per-section observers; it is recorded here.
8. **Flattened rail.** Rail items remain text-only, as recorded under Known gaps.
9. **Worked-example marker.** The heading text is used because the standard profile fixes that section
   title (`worked-example`, title `Worked Example`); no stronger built marker exists in the HTML.
10. **Final CI.** This record cites the final CI run in the pull request rather than a local run that
    predates the merges.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/reading_site.py` | Header transform, counts, track and rail extraction. |
| `tools/src/handbook_toolkit/build.py` | Calls `add_chapter_headers` after the HTML render. |
| `tools/src/handbook_toolkit/build_staging.py` | Injects the header script with the other packaged scripts. |
| `tools/src/handbook_toolkit/render_resources.py` | Packages and stages `chapter-header.js`. |
| `tools/src/handbook_toolkit/render_data/html/chapter-header.js` | Current/done and `aria-current` track marking. |
| `tools/src/handbook_toolkit/render_data/html/handbook.css` | Header, chip, track and rail styles. |
| `tools/src/handbook_toolkit/design.py` | Metrics 47, 48 and 49. |
| `tools/tests/test_chapter_header.py` | Unit and Chromium browser tests with the 0121 bars. |
| `tools/tests/test_build.py` | Built-page and script-id assertions. |
| `docs/design.md`, `CHANGELOG.md` | Documentation and `[Unreleased]` entry. |
| `sdd/changes/0122-chapter-header/*.png` | Screenshots of the Solutions Architecture chapter 3. |

## Commands and results

Run in the worktree venv (`.venv`, Python 3.12.3, Playwright with Chromium, Firefox and WebKit,
Quarto 1.11.9).

| Command | Result |
| --- | --- |
| `python -m unittest test_chapter_header` | 8 tests, `OK`, including the Chromium browser test with the `0121` bars |
| `python -m unittest test_chapter_header test_reading_site` | 37 tests, `OK`, on the tree with all three merges |
| `python -m unittest test_chapter_header test_reading_site test_design_conformance test_render_resources test_build.BuildTests.test_builds_verified_seven_file_directory_and_source_comment` | 63 tests, `OK` (135.3 s), on the tree with all three merges |
| `make check` (tree with all three merges) | `Ran 775 tests in 1166.819s`, `OK`; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)` |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` |
| `PYTHONPATH=tools/src python -m handbook_toolkit build-book --repo ../handbook-solutions-architecture --commit c8e594cca4636f510e0d96087c28981d2580cdd0 --output /tmp/opencode/sa-0122 --preview --version 6.0.1-preview --mode chapter` | exit 0, `/tmp/opencode/sa-0122: OK`; 30 headers (19 chapters, 11 appendices), 0 on front matter, back matter and references |

## Screenshots

Captured from the sample Solutions Architecture build (`c8e594cca4636f510e0d96087c28981d2580cdd0`,
this branch's toolkit, `--mode chapter --preview --version 6.0.1-preview`) of
`manuscript/chapters/ch03-architecture-decisions.html`: `chapter3-1280-light.png`,
`chapter3-1280-dark.png`, `chapter3-390-light.png`, `chapter3-390-dark.png` and
`chapter3-320-light.png`. They come from the tree with the `0121` and `0120` merges, so the 1280 px
views show the `0121` sidebar marks and the 390/320 px views show its phone bar and Back/Next bar.

The page shows `Chapters / Chapter 3 of 19`, `22 min read`, `7 sections`, `1 worked example`, seven
track items and four rail items, with one `aria-current="step"` link. `scrollWidth` equals the
viewport width at 1280, 390 and 320 px, no page error was logged, and at 1280 px the track ends at
715 px while the rail starts at 735 px. The same build gives `Appendices / Appendix B` with 15 track
items, and zero headers on the three front-matter pages, back matter, references and the analytic
index.

## Known gaps

- A chapter with more sections than fit scrolls the track inside its own box instead of wrapping it;
  appendix B (15 sections) does this on a desktop. Each label is clamped to three lines and keeps the
  full title as a tooltip.
- Quarto's own page breadcrumb is removed on chapter and appendix pages; the built crumb is plain
  text and does not link back to the Chapters page, so no link target is invented.
- Reading time is rendered body words divided by 230; it includes headings, captions and code tokens
  and does not weight tables or figures. Chapter 3 reads 22 minutes where the sketch's raw word count
  gives 23.
- Rail items are flattened to text, so inline links or emphasis inside the original callout list are
  not preserved.
- The worked-example chip keys on the profile's section title text; a book that renames that section
  loses the chip.
- The scroll-spy uses scroll and `requestAnimationFrame` rather than `IntersectionObserver`.
- The browser test runs in Chromium; Firefox and WebKit are not exercised for this header.
