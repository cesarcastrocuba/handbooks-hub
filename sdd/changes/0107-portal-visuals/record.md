# Change 0107 — Portal visual system

Implementer: oc8 (OpenCode). Reviewer and merger: a different agent. Branch
`feat/0107-portal-visuals` from `main` `93fce09`, rebased onto `25117a5` (the merge of PR 176)
and updated after review. Web only: no manuscript, PDF or Word edition change, no version bump, tag
or release, and no `STATUS.md` edit.

## Problem

The guide pages and the home page were built from the same card grammar: a grid of equal boxes
with a mark, a title and a paragraph. The Owner approved six sketches that replace that grammar
with a visual system:

1. a transit line from manuscript to library;
2. a manuscript that fans out into five editions;
3. a "You do / The platform does" split;
4. an annotated, real starter-repository tree;
5. three home doors for reading, writing and helping;
6. a four-zone ownership strip.

The task also requires the transit line on every step sequence, and strict phone behaviour at 360
and 390 px: a vertical timeline, no overlap or clipping, dots at most 40 px and icons at most 18 px,
in light and dark themes.

## Decision

- Port the six components into the existing `{{token}}` system. Every colour comes from a design
  token; every size comes from `PORTAL_METRICS`. No literal `#RRGGBB` colour, new library, external
  asset or hard-coded pixel value is added to the packaged CSS.
- Use one shared transit component, `.pipeline` with the existing `pipeline--four` and
  `pipeline--five` arity modifiers, rather than a second parallel component. The role classes colour each station and
  its label; the line uses the same role palette as a fixed gradient:
  Author `--callout-note-accent`, Automatic `--callout-tip-accent`, Reviewer
  `--callout-warning-accent`, Owner `--accent`, and policy statuses `--muted`. Each role also sets a
  tint so the role label reads as a chip without a private colour.
- Apply the transit line to all five sequences: `how-it-works` (5), `create` (5), `publishing`
  (5 and 4) and `contribute` (4). The step titles, order and facts are unchanged.
- Keep the semantic structure: `ol` for step sequences, `ul` for editions, ownership, checklists
  and doors, `ol` for the numbered tree notes. Decorative SVG carries `aria-hidden="true"` and
  `focusable="false"`.
- Keep the real starter files and the eight feature facts. The tree lists `book.yaml`,
  `manuscript/book.yml`, `manuscript/chapters/01-example.qmd`, `publishing/_quarto.yml`,
  `publishing/metadata.yaml`, `requirements.txt`, `Makefile`, `docs/` and
  `.github/workflows/`; the notes name `ci.yml`, `release.yml` and `initialize-book.yml`. The split
  repeats the existing automatic facts and adds only the "You do" side already stated in the
  pages: write the chapters, ask a reviewer, press release.
- Keep `index.qmd`'s eight feature cards unchanged and add the three doors under the hero. The
  doors link to `#library`, `create.html` and `contribute.html`; their copy comes from the existing
  pages ("Open a handbook…", "Start from the template…", "Fix a typo…").
- Remove the retired `.owner-grid`, `.owner`, `.edition-strip`, `.edition` and `.file-tree` rules
  only after checking that no page, design specimen or test still uses them. `.feature-grid` stays
  because the home page still uses it.
- Phone rules: below 600 px the transit line becomes one column, the connector runs between
  stations, the dot is 40 px and the icon 18 px. The edition fan, split, tree, owner strip and doors
  become one column, and the tree keeps its own horizontal scroll only if the code line is wider
  than the screen. Door drawings follow the 300:120 viewBox at phone widths, so none is cropped, and
  every stacked ownership zone keeps its coloured top band as the separator.
- No motion is added, so the reduced-motion guard is trivially satisfied; the components render
  identically with `prefers-reduced-motion: reduce`. No page transitions are added.

## Components and facts

| Component | Page | Content source |
| --- | --- | --- |
| Transit line | `how-it-works`, `create`, `publishing` (two), `contribute` | Existing step titles and texts; roles added from the step meta labels. |
| Edition fan | `how-it-works` | The five existing edition cards; source is `manuscript/chapters/01-example.qmd`. |
| Automation split | `how-it-works` | The eight existing feature facts, plus the "People decide" note. |
| Annotated tree | `create` | Real `template/book` paths and the existing workflow names. |
| Home doors | `index` | Library, create and contribute pages; no new claim. |
| Ownership strip | `how-it-works` | The four existing owner cards, with their existing owner labels. |

## Measurements (Chromium, local Quarto build)

All pages at 360, 390, 768 and 1280 px in light and dark: `document.documentElement.scrollWidth`
equals the viewport width; there is no horizontal page overflow.

Transit geometry at 390 px (same at 360 px except the single column is 315 px):

| Page | Columns | Dot | Icon | Station overlap |
| --- | --- | --- | --- | --- |
| `how-it-works` | 1 × 345 px | 40 px | 18 px | none |
| `create` | 1 × 345 px | 40 px | 18 px | none |
| `publishing` | 1 × 345 px | 40 px | 18 px | none |
| `contribute` | 1 × 345 px | 40 px | 18 px | none |

At 768 px the five-step lines use five tracks of 123.8 px and the four-step line four tracks of
158.25 px. At 1280 px they use 206.2 px and 261.25 px respectively. The step text, title and meta
never exceed their own column (`scrollWidth <= clientWidth + 1`).

The "You do" card is content-height instead of stretching to the platform list: 155.1 px against
457.3 px at 1280, and 198.4 px against 609.1 px at 768. At 360 and 390 px the minimum door height is
207.8 px and 219.8 px; at 768 px it is 241.8 px and at 1280 px 222.2 px. All are above the 44 px
target. At phone widths the door drawing box is 315 × 126 px at 360 and 345 × 138 px at 390, the
300:120 viewBox ratio, so the whole drawing shows. All four ownership zones report a 6 px coloured
top border at 360 and 390 px.

Contrast, from `design.load_tokens()` and `design.contrast_ratio`: role label and tree-marker
colours on their tints are 5.48 (note), 5.03 (tip) and 4.57 (warning) in light, and 7.22, 7.96 and
8.14 in dark. Muted body text on the canvas is 5.34 in light and 7.87 in dark. The file badges use
the same accent-on-tint pairs. The ownership labels on their 5% zone tint are 4.56 or higher in
light and 6.5 or higher in dark. No text-bearing element introduces a colour outside the palette.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/render_data/portal/how-it-works.qmd` | Edition fan, automation split, ownership strip and five-station transit line. |
| `tools/src/handbook_toolkit/render_data/portal/create.qmd` | Five-station transit line and annotated real starter tree. |
| `tools/src/handbook_toolkit/render_data/portal/publishing.qmd` | Five- and four-station transit lines. |
| `tools/src/handbook_toolkit/render_data/portal/contribute.qmd` | Four-station transit line. |
| `tools/src/handbook_toolkit/render_data/portal/index.qmd` | Three Read/Write/Help doors under the hero. |
| `tools/src/handbook_toolkit/render_data/portal/portal.css` | Component layout, role colours from tokens, phone rules and the phone timeline. |
| `tools/src/handbook_toolkit/design.py` | `PORTAL_METRICS` gains the new component geometry. |
| `tools/tests/test_portal.py` | Updated guide expectations and new browser tests for overflow, timeline, sizes, roles and doors. |
| `CHANGELOG.md` | `[Unreleased]` `Changed` entry. |
| `sdd/changes/0107-portal-visuals/record.md` | This record. |
| `sdd/changes/0107-portal-visuals/*.png` | Component screenshots at 390 and 1280 px, light and dark. |

## Screenshots

Each component was captured from the built portal at 390 and 1280 px, in light and dark.

| Component | 390 light | 390 dark | 1280 light | 1280 dark |
| --- | --- | --- | --- | --- |
| Transit, `how-it-works` | `how-it-works-transit-390-light.png` | `how-it-works-transit-390-dark.png` | `how-it-works-transit-1280-light.png` | `how-it-works-transit-1280-dark.png` |
| Edition fan | `how-it-works-editions-390-light.png` | `how-it-works-editions-390-dark.png` | `how-it-works-editions-1280-light.png` | `how-it-works-editions-1280-dark.png` |
| Automation split | `how-it-works-automatic-390-light.png` | `how-it-works-automatic-390-dark.png` | `how-it-works-automatic-1280-light.png` | `how-it-works-automatic-1280-dark.png` |
| Ownership strip | `how-it-works-owners-390-light.png` | `how-it-works-owners-390-dark.png` | `how-it-works-owners-1280-light.png` | `how-it-works-owners-1280-dark.png` |
| Starter tree | `create-tree-390-light.png` | `create-tree-390-dark.png` | `create-tree-1280-light.png` | `create-tree-1280-dark.png` |
| Transit, `create` | `create-transit-390-light.png` | `create-transit-390-dark.png` | `create-transit-1280-light.png` | `create-transit-1280-dark.png` |
| Transit, `publishing` | `publishing-transit-390-light.png` | `publishing-transit-390-dark.png` | `publishing-transit-1280-light.png` | `publishing-transit-1280-dark.png` |
| Transit, withdrawal | `withdrawal-transit-390-light.png` | `withdrawal-transit-390-dark.png` | `withdrawal-transit-1280-light.png` | `withdrawal-transit-1280-dark.png` |
| Transit, `contribute` | `contribute-transit-390-light.png` | `contribute-transit-390-dark.png` | `contribute-transit-1280-light.png` | `contribute-transit-1280-dark.png` |
| Home doors | `home-doors-390-light.png` | `home-doors-390-dark.png` | `home-doors-1280-light.png` | `home-doors-1280-dark.png` |

## Tests

`test_guide_visuals_reflow_without_overflow_and_keep_timelines_vertical_on_phones` opens
`index`, `how-it-works`, `create`, `publishing` and `contribute` at 360, 390, 768 and 1280 px in
light and dark. It asserts:

- the page does not overflow and the body background matches the theme token;
- each step sequence has the expected titles in order;
- at 360 and 390 px the sequence has one column, stations do not overlap, the dot is at most 40 px,
  the icon at most 18 px, and title, text and meta do not clip;
- every role label uses its token colour in both themes.

`test_home_doors_lead_to_library_create_and_help` checks the three doors at the same widths and
themes: their hrefs, 44 px targets, an opaque background, the hidden SVG and no overflow. At phone
widths it also checks that each drawing box keeps the 300:120 viewBox ratio.

The guide test additionally keeps the "You do" card shorter than the platform list when the split
is side by side, and checks that every stacked ownership zone has a coloured top border.

`test_guide_pages_show_actions_steps_and_features` now expects the six component classes, keeps the
step-count arity check and still rejects an unexpanded `{{icon:...}}`.

## Review follow-up

Review of `3eb3592` requested three Minors. All three are fixed in the follow-up commit:

1. The automation split now aligns its columns at the start, so the three-item "You do" card is
   content-height instead of a large empty tinted area.
2. The phone door drawing box now follows the SVG viewBox ratio instead of a fixed 90 px height;
   the book, page and pencil are no longer cropped at 360/390 px.
3. The phone ownership rule no longer replaces the coloured top border with a dashed separator;
   all four zones keep their `--c` band when stacked.

The automation-split, ownership-strip and home-door screenshots were re-shot at 390 and 1280 px in
light and dark. The other six groups are unchanged.

## Commands and results

Run in the hub venv (`source …/hubvenv-0107/bin/activate`, editable `tools`, Playwright 1.60.0,
Python 3.12, Quarto 1.11.9), Chromium:

| Command | Result |
| --- | --- |
| `make check` (head `ae0b29a`, before the review fixes) | 732 tests, `OK` (1291.366 s), plus `verify`: 5 checks, 0 problems |
| `make verify-full` (final review-fix tree) | 7 checks, 0 problems |
| `python -m unittest test_portal test_design_conformance` (after the review fixes) | 60 tests, `OK` (145.749 s) |

Known gap: the browser assertions run in Chromium only, as the rest of the portal test suite does.
The screenshots are component crops, not full-page captures; the full pages were checked for
overflow at every required width but are not committed. The full `make check` was not rerun after
the three CSS-only review fixes, as the handoff instruction scoped the rerun to the portal tests;
CI runs `make check` on the final head. The pull-request CI run is recorded in the pull request.
