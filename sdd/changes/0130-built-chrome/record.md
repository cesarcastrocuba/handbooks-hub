# Change 0130 — Reading chrome written at build time

Implementer: Claude. Reviewer: a different agent (Codex or Agy). Branch `feat/0130-built-chrome`,
stacked on `feat/0129-design-scale` (change `0129`). This is step 3 of the design plan the Owner
approved on 2026-12-02 ("apruebo todo").

Write set:

- `tools/src/handbook_toolkit/site_chrome.py` (new), `build.py` and `portal_quarto.py`;
- `render_data/html/reading-nav.js`, `reading.css` and `search-palette.js`;
- `tools/scripts/visual_audit.py`;
- `tools/tests/test_site_chrome.py` (new), `test_reading_site.py`, `test_portal.py`,
  `test_chapter_header.py` and `test_visual_audit.py`;
- `tools/tests/test_build.py` and `tools/scripts/portal_preview.py` (CI follow-up);
- `docs/design.md`, `docs/portal.md` and `CHANGELOG.md`;
- this record.

## Context

The 2026-12-02 design audit found that the phone bars, sidebar option A and the guide rail were
built by `reading-nav.js` after the page had painted:

- **A1.** Without JavaScript a phone page showed Quarto's header and no phone bar.
- **A2.** During a page transition the bars were part of the root snapshot, so the content group
  slid over them, and the old bars vanished before the new ones were built.
- **A3.** Without JavaScript the book sidebar had no marks, counts or progress.
- **A4.** On a phone the Handbook Hub link existed only in the hidden Quarto header.
- **A5.** The portal home had a different phone bar from the guides and the books, and one page had
  no search button.
- **E2.** The first sidebar entry repeated the book title.

## Change

- **`site_chrome.py`.** It writes the shared phone markup at build time:
  - the top bar (menu, title link, search, theme) and the progress line, placed right after
    Quarto's header so the skip link stays first;
  - the bottom bar (Back, `Next: <title>`) at the end of the body;
  - sidebar option A on book pages: section marks and counts, zero-padded numbers,
    `aria-current="page"`, read dots, the progress block and the navbar links at the top of the
    drawer; the cover entry is dropped (E2);
  - on the portal, the guide rail with the current page's sections, or only a drawer on the home.

  Each transform works on Quarto's generated markup, is idempotent and leaves an unknown page
  unchanged. `build.py` runs it over the book site after the chapter headers; `portal_quarto.py`
  runs it over the portal and no longer embeds the guide JSON for the script.
- **CSS decides.** The bars are `display: none` by default and shown by one
  `@media (max-width: 768px)` block keyed on `body:has(#handbook-phone-bar)`. The
  `html.handbook-phone` class and its script are gone.
- **`reading-nav.js`** keeps only state: read marks and counts, the guide drawer (toggle, Escape,
  backdrop), the section spy, the scroll-hidden bottom bar and the progress line. It starts on
  `DOMContentLoaded`, because the bottom bar follows the script in the document. Quarto rewrites
  in-page `#id` links to absolute URLs at runtime, so section links are matched by path and hash.
- **Transition (A2).** Each bar is a view-transition group of its own with no animation; the old
  snapshot is hidden and the new one shown in place. Probing the pseudo-elements showed that at
  `pagereveal` the parser had not yet reached the bottom bar, so it missed the snapshot and was
  covered by the old root until the transition ended. A
  `<link rel="expect" href="#handbook-phone-nav" blocking="render">` with
  `media="(prefers-reduced-motion: no-preference)"` holds the first render until the bar is parsed.
  Change `0046` had removed an earlier render-blocking link together with the transitions;
  `test_portal` now allows exactly this one.
- **Sidebar numbers** use the sans face with tabular figures instead of the monospace face.
- **Search.** The palette also opens from `[data-handbook-search]`.
- `visual_audit.py` removes A1–A5 and E2 from `KNOWN_GAPS`, and A2 now also requires the
  render-blocking link.

## Evidence

The sample `5e313fb` was built with this branch (`build-book --preview --version 0.6.3-preview
--no-optimize`) and the portal from `catalog/catalog.json`, then captured with the stricter audit
of change `0127` (`47360a9`).

| Command | Result |
| --- | --- |
| `visual_audit.py capture --strict` | exit 0. A1, A2, A3, A4, both A5, B2, E2 and G pass; the 7 remaining known gaps (B1, C1, C2, C4, three D1) fail as listed |
| A2 detail | names `handbook-topbar` and `handbook-bottombar`, no duplicate names, `navRenderBlocked: true`, both transitions reach `ready` |
| A5 detail | every page's bar is `menu, title, search, theme` |
| A4 detail | on each book phone page the hub link becomes visible and on top after the menu opens |
| `unittest test_site_chrome test_visual_audit` | 24 tests OK |
| `unittest test_reading_site.SidebarAndPhoneBrowserTests test_chapter_header` | 18 tests OK (Quarto and Playwright Chromium) |
| `unittest test_portal.QuartoPortalTests` | 32 tests OK |

`transition-phone-after.png` is the 390 px contact sheet: the top bar and the bottom bar stay in
place in every frame and only the content fades and slides. Before the render-blocking link, the
bottom bar was missing from the first frame of the transition until it ended; a pseudo-element
probe showed `#handbook-phone-nav` did not exist yet when `pagereveal` fired.

`make check` and `make full` were not run locally; the CI `checks` job runs them.

## Review fixes

Codex's review of `5f4f3d3` (Request changes) found:

- **Major 1.** At exactly 768 px the phone controls were active but `.handbook-guide-drawer-only` was `display: none`, because the desktop rule used `min-width: 768px`. That rule now starts at `guide-tablet-min` (769 px), so the phone and desktop ranges no longer overlap.
- **Major 2.** The closed drawer stayed in the focus order: Tab from the phone theme control went into the off-screen guide list. The same was true on the guide pages before this change. Now the closed drawer is `visibility: hidden` at phone widths, so it is out of the focus order and the accessibility tree. With motion allowed, it is hidden only after it has slid out.
- **Minor.** `docs/portal.md` now describes the post-render chrome transform instead of "No rendered HTML is edited".

New test `test_portal.QuartoPortalTests.test_phone_drawer_opens_up_to_768_px_and_is_out_of_focus_when_closed` covers the home and a guide at 390 and 768 px. It checks:

- six Tabs from the theme control never enter the closed drawer;
- the menu opens it at x = 0;
- a link inside it takes focus;
- Escape closes it, returns focus to the menu and hides it again.

The test fails on the previous CSS (4 of 4 subtests) and passes with the fix.

The first version of this fix delayed the hide with a literal `0s` duration, which the design
conformance test rejects (Agy, during the PR 205 review). The delay is now
`visibility {{motion-normal-ms}} step-end`: the drawer stays visible for the slide-out and is hidden
at its end, and `test_design_conformance` passes.

CI on `6a23365` failed in two jobs, and both are fixed:

- `publication-build`: `test_build` still asserted that no page has a `rel="expect"` link, which was the rule from change `0046`. It now requires exactly one link, to `#handbook-phone-nav`, with `blocking="render"` and the motion media guard, on every page with the bottom bar. Pages without the bar still have none. It passes locally in 80 s.
- `edition-preview (template)`: `portal_preview.py` clicked the phone-bar search button at desktop widths too. The bar is now in the markup at every width and hidden by CSS, so the click timed out. The script now takes the visible button (`:visible`) and falls back to the Quarto search. A local run exits 0.
