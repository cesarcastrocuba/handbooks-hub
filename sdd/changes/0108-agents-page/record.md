# Change 0108 — Portal page "Work with AI agents"

Implementer: oc9 (OpenCode). Reviewer and merger: a different agent. Branch
`feat/0108-agents-page` from `main` `369db70` (the merge of PR 179, change `0107`). Web only: no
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
    one chapter in scope and running `make check`, plus a four-item `.checklist`.
- `PAGES` in `portal_quarto.py` gains `agents`, so the Guides menu, staging and sitemap include it.
  `index.qmd` gains a sixth `.guide-card`; `create.qmd` gains a "Work with AI agents" action.
- The page carries a unique `description` (143 characters), so the change `0101` metadata mechanism
  writes its `meta`/Open Graph description and breadcrumb JSON-LD automatically.
- No CSS or `PORTAL_METRICS` change: every component and class is reused from `0107`, so colours,
  spacing, phone rules and the reduced-motion guard stay in one place.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/render_data/portal/agents.qmd` | New guide page with the four sections. |
| `tools/src/handbook_toolkit/portal_quarto.py` | `PAGES` includes `agents`. |
| `tools/src/handbook_toolkit/render_data/portal/index.qmd` | Sixth guide card. |
| `tools/src/handbook_toolkit/render_data/portal/create.qmd` | Action link to `agents.html`. |
| `tools/tests/test_portal.py` | Guide-card count and set, agent page content, relay and prompt, SEO page count, sitemap set and lastmod count, fixture sources and width/overflow coverage. |
| `.github/workflows/ci.yml` | The `wheel-install` staged-site assertion expects the eighth packaged `.qmd` page. |
| `CHANGELOG.md` | `[Unreleased]` `Added` entry. |
| `sdd/changes/0108-agents-page/record.md` | This record. |
| `sdd/changes/0108-agents-page/agents-390-light.png` etc. | Four full-page screenshots. |

## Tests

- `test_agents_page_covers_the_toolbox_record_relay_and_first_prompt` checks the six feature cards
  and titles, the three `Required` plus one `Optional` and the two conditional tags, the four SDD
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

## Commands and results

Run in the worktree venv (`.venv`, Python 3.12.3, editable `tools`, Playwright 1.60.0, Chromium,
Quarto 1.11.9).

| Command | Result |
| --- | --- |
| `python -m unittest discover -s tools/tests -p 'test_portal.py' -v` | 48 tests, `OK` (152.382 s) on the merged head; 47 tests, `OK` (149.845 s) before merging PR 180 |
| `python -m handbook_toolkit.portal catalog/catalog.json --output /tmp/opencode/0108-site --engine quarto` | Built the site; `agents.html` present |
| `make check` | `Ran 734 tests`, `OK` on the merged head (`733` before merging PR 180); `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)` |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` (documentation links and currency included) |

## Evidence and measurements

Full-page Chromium screenshots, light and dark:

| Width | Light | Dark |
| --- | --- | --- |
| 390 | `agents-390-light.png` | `agents-390-dark.png` |
| 1280 | `agents-1280-light.png` | `agents-1280-dark.png` |

Measured on the built site with `reduced_motion='reduce'`:

| Width | Scheme | `scrollWidth` | Page height | Stop dot | Feature cards | Prompt box |
| --- | --- | --- | --- | --- | --- | --- |
| 390 | light/dark | 390 | 4969 px | 40 × 40 px | 6, one column | 345 px wide, scrolls to 644 px inside |
| 1280 | light/dark | 1280 | 2659 px | 60 × 60 px | 6, one row | 1087 px wide, no internal scroll |

The six status tags are 23 px high; the two conditional cards carry "Required to start" and
"Local build". The page has no horizontal overflow at either width, and the long code prompt scrolls
inside its own box rather than widening the page.

## CI follow-up

The first CI run (`46492379687`) failed the `wheel-install` job: its staged-site assertion still
expected 7 packaged `.qmd` files, now 8 with `agents.qmd`. The assertion is updated; the other seven
jobs passed on that run. The fixed head `19ab5d4` passed run `46496608495` with all eight jobs
(`checks`, `publication-build`, `quickstart`, `template-install`, `wheel-install` and the three
`edition-preview` jobs). The last commit adds only this evidence and changes no built file.

## Known gaps

- The browser assertions run in Chromium only, as the rest of the portal suite does.
- The page is static guidance, not an executable agent workflow; the prompt is a starting point, and
  the reader still opens the branch and reviews the result.
- The screenshots are full-page captures of `agents.html` only; the home card and the create action
  are covered by tests but not separately captured.
- CI results are recorded in the pull request; the local commands above are the pre-handoff evidence.
