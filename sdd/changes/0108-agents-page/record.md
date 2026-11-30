# Change 0108 — Portal page "Work with AI agents"

Implementer: oc9 (OpenCode). Reviewer and merger: a different agent. Branch
`feat/0108-agents-page` from `main` `369db70` (the merge of PR 179, change `0107`), merged with `main` `7e4a16c` (PR 181, change `0111`). Web only: no
manuscript, PDF or Word edition change, no version bump, tag or release, and no `STATUS.md` edit.

## Context

Change `0107` replaced the guide pages' card grids with a visual system: transit lines, an edition
fan, an automation split, an annotated starter tree, home doors and an ownership strip. The Owner
approved a new guide page explaining how to work with an AI coding agent. It must reuse that system,
stay vendor-neutral and cite only repository facts.

## Change

- New page `render_data/portal/agents.qmd`, in the `portal-guide` layout and the 0107 components:
  - **Your toolbox:** six small `.feature-grid`/`.feature` object cards for Git and GitHub, any
    editor, the template, Quarto `1.11.9`, the pinned toolkit `0.17.0` and an optional AI coding
    agent. Each card carries a `.tag` that says whether it is required; versions are the real pins
    from `template/book/README.md` and `docs/setup.md` (profile `1.1.0` from `book.yaml`).
  - **A small change record:** a `.repo-tree` folder (`sdd/changes/<id>/`) that fills with
    `proposal.md`, `spec.md`, `tasks.md` and `evidence.md`, with four `.tree-notes` taken from
    `sdd/README.md`. A `.tree-note` states when a record is not needed (typo, formatting or
    dependency bump).
  - **Roles, not products:** a four-station `.pipeline--four transit` relay: Implementer → a
    different Reviewer → Owner approves → Owner merges and releases. It states that nobody reviews
    or merges their own work, that `AGENTS.md` is the single tool-neutral instruction file, that
    adapters are thin pointers (`docs/adapter-contract.md`), and that each book has its own
    `AGENTS.md` (`template/book/AGENTS.md`). Tools appear only as labelled examples ("for example
    Claude Code, Codex or OpenCode").
  - **Your first session:** a copyable prompt to add one chapter, pointing at `AGENTS.md`, keeping
    one chapter in scope and running `make check`, plus a four-item `.checklist`. The prompt is a
    focusable `.prompt-code` surface so a keyboard reader can scroll it on a phone.
- `PAGES` in `portal_quarto.py` gains `agents`, so the Guides menu, staging and sitemap include it.
  `index.qmd` gains a sixth `.guide-card` with a `.guide-thumb` matching the PR 181 thumbnails;
  `create.qmd` gains a "Work with AI agents" action.
- The page carries a unique `description` (143 characters), so the change `0101` metadata mechanism
  writes its `meta`/Open Graph description and breadcrumb JSON-LD automatically.
- No `PORTAL_METRICS` change: the layout components and classes are reused from `0107`, and one
  portal-only `.prompt-code` surface uses the existing `--code`, `--border` and `--text` tokens so
  the prompt reads as a code block in both themes.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/render_data/portal/agents.qmd` | New guide page with the four sections. |
| `tools/src/handbook_toolkit/portal_quarto.py` | `PAGES` includes `agents`. |
| `tools/src/handbook_toolkit/render_data/portal/index.qmd` | Sixth guide card with a `.guide-thumb` in the PR 181 thumbnail layout. |
| `tools/src/handbook_toolkit/render_data/portal/portal.css` | `.prompt-code` code surface, scroll and visible focus. |
| `tools/src/handbook_toolkit/render_data/portal/create.qmd` | Action link to `agents.html`. |
| `tools/tests/test_portal.py` | Guide-card count and set, agent page content, relay and prompt, SEO page count, sitemap set and lastmod count, fixture sources and width/overflow coverage. |
| `.github/workflows/ci.yml` | The `wheel-install` staged-site assertion expects the eighth packaged `.qmd` page. |
| `CHANGELOG.md` | `[Unreleased]` `Added` entry. |
| `sdd/changes/0108-agents-page/record.md` | This record. |
| `sdd/changes/0108-agents-page/agents-390-light.png` etc. | Four full-page screenshots. |

## Tests

- `test_agents_page_covers_the_toolbox_record_relay_and_first_prompt` checks the six feature cards
  and titles, the four `Required` plus one `Optional` and `Local build` tags, the four SDD
  files in order, the four tree notes, the relay titles, the self-review rule, the three
  `AGENTS.md`/adapter links, the labelled tool examples, the prompt contents and the four checklist
  items (each one check box plus one text span), plus the navbar, home-card and create links.
- `test_guide_pages_show_actions_steps_and_features` now includes `agents` and its classes.
- `test_guide_visuals_reflow_without_overflow_and_keep_timelines_vertical_on_phones` includes
  `agents` at 360, 390, 768 and 1280 px in light and dark; it asserts no page overflow, the theme
  canvas, the four station titles, one column and non-overlapping stations at 360/390, the 40 px dot
  and 18 px icon caps, unclipped title/text/meta and the role colours.
- `test_home_guides_are_whole_card_links` expects six cards including `agents.html`.
- `test_every_page_has_a_unique_description_and_social_card` expects eight pages (the page
  descriptions stay unique and at most 160 characters).
- `test_sitemap_covers_the_site_and_the_image_matches_the_card` expects `agents.html` in the sitemap
  and eight lastmod dates.
- `test_buttons_never_touch_and_the_cover_navigates_in_the_browser` includes `agents`.
- `test_agents_prompt_is_a_readable_code_block_and_focusable` checks, at 390 and 1280 px in both
  themes, that `pre.prompt-code` has a solid border, padding, a code surface, `overflow-x: auto`,
  `tabindex="0"`, a 3 px visible focus outline and a text/background contrast of at least 4.5:1, and
  that at 390 px it scrolls inside its own box without widening the page.
- `test_home_feature_band_guide_thumbnails_and_faq_groups` now expects six guide cards and an
  `.guide-thumb` on the agents card.

## Commands and results

Run in the worktree venv (`.venv`, Python 3.12.3, editable `tools`, Playwright 1.60.0, Chromium,
Quarto 1.11.9).

| Command | Result |
| --- | --- |
| `python -m unittest discover -s tools/tests -p 'test_portal.py' -v` | 50 tests, `OK` (177.295 s) on the merged head; 48 tests, `OK` (152.382 s) before merging PR 181 |
| `python -m handbook_toolkit.portal catalog/catalog.json --output /tmp/opencode/0108-site --engine quarto` | Built the site; `agents.html` present |
| `make check` | `Ran 734 tests`, `OK` before the PR 181 merge; the review follow-up is scoped to the portal tests |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` after the review edits (documentation links and currency included) |

## Evidence and measurements

Full-page Chromium screenshots, light and dark:

| Width | Light | Dark |
| --- | --- | --- |
| 390 | `agents-390-light.png` | `agents-390-dark.png` |
| 1280 | `agents-1280-light.png` | `agents-1280-dark.png` |

Measured on the built site with `reduced_motion='reduce'`:

| Width | Scheme | `scrollWidth` | Page height | Stop dot | Feature cards | Prompt box |
| --- | --- | --- | --- | --- | --- | --- |
| 390 | light/dark | 390 | 5054 px | 40 × 40 px | 6, one column | 343 px client, 578 px scroll inside |
| 1280 | light/dark | 1280 | 2694 px | 60 × 60 px | 6, one row | 1085 px, no internal scroll |

The prompt uses `#F1F3F5` with `#1D2A2C` text in light and `#1B2426` with `#EBE6DA` text in dark,
a 1 px solid border and 12 × 14 px padding. Every toolbox badge is on the same line as its mark:
four `Required`, one `Local build` and one `Optional`. The page has no horizontal overflow at either
width, and the long code prompt scrolls inside its own box rather than widening the page.

## CI follow-up

The first CI run (`46492379687`) failed the `wheel-install` job: its staged-site assertion still
expected 7 packaged `.qmd` files, now 8 with `agents.qmd`. The assertion is updated; the other seven
jobs passed on that run. The fixed head `19ab5d4` passed run `46496608495` with all eight jobs
(`checks`, `publication-build`, `quickstart`, `template-install`, `wheel-install` and the three
`edition-preview` jobs).

On the review-fix head `5ed796a`, run `46506966989` passed after one rerun. The first
`publication-build` attempt failed in WebKit on
`test_reading_site.PhoneTableBrowserTests.test_only_overflowing_table_wrappers_are_tab_stops`
(`None != '0'`), a timing assertion in the reading-site table script unrelated to the portal page;
the other seven jobs passed, and the rerun of the failed job passed. The last commit adds only this
evidence and changes no built file.

## Review follow-up (oc8 and coordinator, PR 182)

- **Major — uncited capability claim.** The note no longer says any tool can read the files. It lists
  "for example Claude Code, Codex or OpenCode" and states that the repository does not depend on any
  of them; the adapter contract is the cited source for how a tool reads `AGENTS.md`.
- **Major — conflict after PR 181.** The branch merged `main` `7e4a16c`; the agents guide card now
  has a `.guide-thumb` in the PR 181 layout, and the PR 181 tests expect six cards. The feature band
  and door changes from PR 181 are kept.
- **Major — prompt readability.** The prompt is now a `.prompt-code` code surface with the `--code`
  token, a border, padding, internal horizontal scroll and a visible focus ring. The new browser test
  asserts the text/background contrast in both themes.
- **Minor — badge position.** "Required to start" became "Required", so all six badges sit beside
  their mark on one line.
- **Minor — keyboard scroll.** The prompt has `tabindex="0"`, `role="region"` and a 3 px focus
  outline, and the prompt test checks both.
- **Minor — closure sentence.** It now says the record is closed when the owner merges it **and** the
  evidence names the reviewed commit.
- **Minor — per-book AGENTS.md.** It now says "the book's editorial rules and a pointer to its
  approved brief".

## Known gaps

- The browser assertions run in Chromium only, as the rest of the portal suite does.
- The page is static guidance, not an executable agent workflow; the prompt is a starting point, and
  the reader still opens the branch and reviews the result.
- The screenshots are full-page captures of `agents.html` only; the home card and the create action
  are covered by tests but not separately captured.
- CI results are recorded in the pull request; the local commands above are the pre-handoff evidence.
