# Change 0111 — Home feature band, guide thumbnails and grouped FAQ

Implementer: oc7 (OpenCode). Reviewer and merger: a different agent. Branch
`feat/0111-home-faq-visuals` from `main` `c2f21ad`. Web only: no manuscript, PDF or Word edition
change, no toolkit or template version bump, no tag or release, and no `STATUS.md` edit.

## Problem

Change `0107` replaced the guide-page card grids with a visual system, but the home page still
showed the four platform facts as four plain cards and the five guides as text-only cards. The FAQ
was one flat two-column list of seven questions, with no visible grouping. The Owner asked for:

1. the four "What the platform does" facts in one illustrated band, each with a small drawing;
2. a small drawing on each guide card, taken from the page it opens;
3. the seven questions grouped by Reading, Writing, Publishing, AI and formats, and Licensing, with
   an icon per group and each answer in a native accordion.

The facts, questions, answers, links and anchors must not change, and the seven questions must keep
one search entry each.

## Decision

- Keep the semantic list and the existing `.feature-grid` class, and add a `.feature-band` wrapper
  class for the visual band. The band uses two tracks from 601 px, a 2 × 2 tablet layout, and four
  tracks from 900 px. The earlier auto-fit gave three tracks at 768 px and left the fourth fact
  alone beside two painted empty tracks; the band now fills both rows. The gap and the outer border
  paint the separators from `--border`; each cell loses its own border and radius. No fact changes.
- Use four existing or new inline icons in the feature marks, one per fact: `chapter` for the
  manuscript and its editions, `check` for the checks, `shield` for verification and `door` for the
  open, free platform. `chapter` and `door` are added to `portal_markup.ICONS`; the other two were
  already used by the guide pages. Every icon is decorative and `aria-hidden`.
- Give each of the five existing guide cards a `.guide-thumb` box with one inline SVG miniature of
  that page's main picture: the manuscript and edition grid (`how-it-works`), the folder and pages
  (`create`), the release line with the approval check (`publishing`), the two contributors
  (`contribute`) and the question bubbles (`faq`). Only the five existing cards are changed; no card
  or link is added. The thumbnails are decorative (`aria-hidden="true"`, `focusable="false"`), so
  the card keeps its single accessible name, title, description and arrow.
- Group the FAQ into five `.faq-topic` groups with `role="group"` and `aria-labelledby` pointing at
  the visible group heading. The group headings are real `h2` elements with a small `note`-coloured
  icon: Reading (`editions`), Writing (`pencil`), Publishing (`check`), AI and formats (`spark`) and
  Licensing (`shield`). `spark` is a new inline icon; the former `#` read as a keyboard key, not as
  AI.
- Each answer is a native `<details class="faq-item">` with the question as its `<summary>`. No
  JavaScript and no scripted accordion is added. The plus/minus marker is a CSS pseudo-element; the
  closed state is the default.
- At 992 px and wider the five groups form a two-column grid with one `gap` used for both axes, and
  the three-question Publishing group spans both columns with `grid-column: 1 / -1`. The single gap
  separates every adjacent pair, including Reading and Publishing; the earlier column flow let those
  two borders touch. Below 992 px the groups stack in one column with the same gap.
- Keep one markdown `##` heading per question, visually hidden with `.faq-anchor`, so the existing
  question IDs and Quarto's one-search-entry-per-question index keep working. Quarto indexes
  rendered headings, not `<summary>` text, and a heading placed in raw HTML is not an indexed
  heading; a markdown heading is therefore the only supported way to keep the seven entries. The
  visible control is the summary with the same question text. The hidden heading is clipped rather
  than removed, so the anchor still resolves and a screen reader reads the question heading before
  the identical collapsed control.
- Keep every answer, question and link word for word. The only text change is the removal of the
  old generic section wrapper. The set of seven search entries is unchanged and none is added,
  removed or retitled, but their order now follows the five groups and each entry's text repeats the
  question because both the hidden heading and the summary are indexed. This wording and order
  change is recorded here; the duplicate text is the same tradeoff as the screen-reader
  announcement.

## Components and content

| Component | Page | Content source |
| --- | --- | --- |
| Illustrated feature band | `index` | The four existing facts and their existing descriptions. |
| Guide-card thumbnails | `index` | The five existing guide cards and destinations. |
| Grouped FAQ | `faq` | The seven existing questions and answers, in their previous reading order. |

The five thumbnails are drawings, not screenshots: no external image, font or library is added, and
every colour comes from a design token.

## Measurements (Chromium, local Quarto build)

At 360, 390, 768 and 1280 px, in light and dark, `document.documentElement.scrollWidth` equals the
viewport width on both pages; there is no horizontal page overflow.

| Item | 360 | 390 | 768 | 1280 |
| --- | --- | --- | --- | --- |
| Feature band columns | 1 | 1 | 2 | 4 |
| Feature icon | 18 × 18 | 18 × 18 | 18 × 18 | 18 × 18 |
| Guide thumbnail box | 56 × 44 | 56 × 44 | 56 × 44 | 56 × 44 |
| FAQ group icon | 18 × 18 | 18 × 18 | 18 × 18 | 18 × 18 |
| FAQ summary height | 67.4 | 55 | 55 | 55 |
| FAQ columns | 1 | 1 | 1 | 2 |

The 360 px summary is taller because "Which formats does a handbook have?" wraps to two lines; both
values are above the 44 px target. At 768 px the four feature cells are 336 px wide in two rows,
with no empty track. There are five guide thumbnails, five FAQ groups and seven `details` elements
at every width. The seven question IDs are the same seven slugs as before. At 1280 px the FAQ grid
reports `display: grid`, two tracks and a 28 px row and column gap; the Publishing group starts at
column 1 and ends at column -1.

Contrast, from `design.load_tokens()` and `design.contrast_ratio`:

| Pair | Light | Dark |
| --- | --- | --- |
| Heading on surface | 14.55 | 12.57 |
| Muted answer on surface | 5.91 | 7.0 |
| Group-icon accent on note tint | 7.02 | 8.45 |
| Feature icon on accent solid | 7.65 | 5.28 |

The decorative guide drawings use the same token palette as the 0107 components; they carry no text
and therefore no text-contrast requirement.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/render_data/portal/index.qmd` | Feature band wrapper and four feature icons; one thumbnail per guide card. |
| `tools/src/handbook_toolkit/render_data/portal/faq.qmd` | Five topic groups, group headings and icons, native details/summary, hidden question headings. |
| `tools/src/handbook_toolkit/render_data/portal/portal.css` | Feature-band separators, guide thumbnail grid, FAQ group card, summary marker and phone rules. |
| `tools/src/handbook_toolkit/portal_markup.py` | `chapter`, `door` and `spark` inline icons. |
| `tools/src/handbook_toolkit/design.py` | `guide-thumb`, `guide-thumb-height` and `band-wide` metrics. |
| `tools/tests/test_portal.py` | New browser test for the band, thumbnails and groups; 768 px band and FAQ column assertions; updated FAQ body-measure and search-order expectations. |
| `CHANGELOG.md` | `[Unreleased]` `Changed` entry. |
| `sdd/changes/0111-home-faq-visuals/record.md` | This record. |
| `sdd/changes/0111-home-faq-visuals/*.png` | Band, guide and FAQ screenshots at 390, 768 and 1280 px, light and dark. |

## Screenshots

Captured from the built portal at 390, 768 and 1280 px, in light and dark. The FAQ capture opens
the first answer so both the summary and the answer styling are visible, and it is a crop of
`.faq-grid` so the sticky navbar is not in the image.

| Component | 390 light | 390 dark | 768 light | 768 dark | 1280 light | 1280 dark |
| --- | --- | --- | --- | --- | --- | --- |
| Feature band | `features-390-light.png` | `features-390-dark.png` | `features-768-light.png` | `features-768-dark.png` | `features-1280-light.png` | `features-1280-dark.png` |
| Guide thumbnails | `guides-390-light.png` | `guides-390-dark.png` | `guides-768-light.png` | `guides-768-dark.png` | `guides-1280-light.png` | `guides-1280-dark.png` |
| Grouped FAQ | `faq-390-light.png` | `faq-390-dark.png` | `faq-768-light.png` | `faq-768-dark.png` | `faq-1280-light.png` | `faq-1280-dark.png` |

## Tests

`test_home_feature_band_guide_thumbnails_and_faq_groups` opens `index` and `faq` at 360, 390, 768
and 1280 px in light and dark. It asserts:

- no page overflow at any width;
- four feature cells in the band with the existing titles in order, and each mark icon at most
  18 px;
- at 768 px the band has two tracks and the fourth cell sits in the second row, in the second
  column; at 1280 px it has four tracks;
- five guide cards with the existing titles in order, each with one decorative thumbnail SVG and
  `aria-hidden="true"`;
- five FAQ groups with the expected visible titles and an icon at most 18 px;
- at 1280 px the FAQ grid has two tracks and the Publishing group spans both, the horizontal gap
  between Reading and Writing equals the computed column gap, and the vertical gap between Reading
  and Publishing equals the computed row gap; below 1280 px the vertical gap between the first two
  groups equals the row gap;
- seven closed `details.faq-item` elements, each with a non-empty summary and answer, and one
  element for each of the seven old question IDs;
- the first summary opens on click and its answer becomes visible.

`test_faq_answers_keep_the_body_measure_at_every_width` now opens the `details` elements before
measuring the answer paragraphs. `test_faq_search_index_keeps_one_titled_entry_per_question` keeps
the same seven questions and now expects the grouped order (Reading, Writing, Publishing, AI,
Licensing). `test_home_feature_band_columns` (renamed from `test_home_feature_grid_keeps_the_base_columns`)
now expects `{600:1, 768:2, 900:4, 991:4, 1280:4}`, because the band uses a 2 × 2 tablet layout to
avoid the empty third track. `test_home_guides_are_whole_card_links` still checks the five
whole-card links and their title, description and arrow spans.

## Review follow-up

Review of `63967a7` requested one Major and three Minors; the delta review of `5a29b0a` added one
more Minor. All are fixed in the follow-up commits.

1. **Major, tablet band.** At 768 px the inherited three-track grid put the fourth fact beside two
   painted empty tracks. The band now uses two tracks between 601 and 899 px and four from 900 px,
   producing a 2 × 2 tablet band with no empty cell. The browser test now covers 768 px and asserts
   two tracks plus the second-row placement; `features-768-*.png` was added.
2. **Minor, search wording.** The record now states that the seven search entries are the same set
   but appear in group order and repeat the question in their text, instead of claiming the order
   was unchanged.
3. **Minor, FAQ desktop gaps.** The wide FAQ is a two-column grid and the three-question Publishing
   group spans both columns. The short groups no longer leave empty row space, and Licensing is no
   longer alone in its own row. The test checks the two tracks and the spanning group at 1280 px.
4. **Minor, AI icon.** The AI and formats group now uses the new `spark` icon instead of `hash`, so
   it no longer reads as a keyboard key.
5. **Minor (delta review), consistent group gap.** After the first follow-up the wide FAQ used a
   columns flow, and the Reading and Publishing borders touched at 1280 px. The wide FAQ is back to
   a grid with one `gap` for both axes, and Publishing spans with `grid-column: 1 / -1`. The test
   measures the Reading-to-Publishing vertical gap and the Reading-to-Writing horizontal gap
   against the computed row and column gap; the FAQ screenshots were re-shot.

The optional `aria-hidden="true"` experiment was run and rejected: Quarto copies a heading's
attributes to the generated section wrapper, so the attribute also hid the question's `details`
element from assistive technology. The heading stays clipped but exposed, and the duplication is
kept as the documented tradeoff.

## Commands and results

Run in the hub venv (`source /home/ubuntu/hub0111-venv/bin/activate`, editable `tools`, Playwright
1.60.0, Python 3.12, Quarto 1.11.9), Chromium:

| Command | Result |
| --- | --- |
| `python -m handbook_toolkit.portal catalog/catalog.json --output /tmp/opencode/r0111 --engine quarto` | portal built |
| `python -m unittest test_portal test_design_conformance` (final tree) | 62 tests, `OK` (169.014 s) |
| `make check` (first commit `63967a7`) | 734 tests, `OK` (975.912 s), plus `verify`: 5 checks, 0 problems |
| `make verify-full` (final tree) | 7 checks, 0 problems |

The follow-up did not rebuild a book. The branch was then merged with `main` `c9e90e7` so the pull
request is up to date, and the portal tests and `verify-full` were rerun on the merged tree. CI runs
the full repository checks and the book previews on the pull request head.

Known gaps: the browser assertions run in Chromium only, as the rest of the portal suite does. The
screenshots are component crops, not full-page captures; the pages themselves were checked for
overflow at every required width. The hidden question headings duplicate the summary text for
screen readers, which is the price of keeping Quarto's search entries and the old anchors; the
`aria-hidden` alternative was tested and rejected because it hides the answer too. The FAQ uses a
plain grid `gap`; no masonry or column-span feature is required.
