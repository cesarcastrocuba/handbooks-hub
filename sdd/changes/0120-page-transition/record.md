# Change 0120 — Content-only page transition

Implementer: oc7 (OpenCode). Reviewer and merger: a different agent. Branch
`feat/0120-page-transition` from `main` `cc70843`. Web only: no manuscript, PDF or Word edition
change, no version bump, tag or release, and no `STATUS.md` edit. Includes the PR 192 review
follow-ups on the 0118 theme transition. `HUB-DEC-049` applies: `docs/design.md` and `docs/portal.md`
are updated here.

## Context

`HUB-DEC-042` removed the old page transition because it animated the whole page. After comparing
None, Fade 150 ms and Fade and slide in a live sketch, the Owner chose **Fade and slide** and recorded
`HUB-DEC-050` (change `0121`, referenced here without a second decision entry). The header, sidebar
and margin TOC must stay still; only the main content area fades and slides.

The PR 192 review also asked for five follow-ups on the 0118 theme transition: reset the `switching`
guard when `startViewTransition` throws (with a test), assert the theme script id in the built book
HTML, correct the book screenshot sentence, state that Firefox now runs the reveal, and scope the
"only custom scripts" sentence to the reading site.

## Change

### Cross-document transition

`reading.css` now contains, inside `prefers-reduced-motion: no-preference`:

- `@view-transition { navigation: auto; }`;
- `#quarto-document-content { view-transition-name: handbook-content; }`;
- old content: 150 ms `ease` out to `opacity: 0` and `translateY(6px)`;
- new content: 220 ms `ease` in from `opacity: 0` and `translateY(-6px)`;
- `::view-transition-old(root), ::view-transition-new(root) { animation: none; mix-blend-mode: normal; }`.

The root snapshot stays still, so the header, sidebar and margin TOC do not crossfade. Only the named
content group moves. The book sidebar (`#quarto-sidebar`) and the fixed phone bars (`#handbook-phone-bar`
and `#handbook-phone-nav`) are layout siblings outside `#quarto-document-content`, so they have no
`view-transition-name` and stay still; the book test checks both widths after a transition. A `prefers-reduced-motion: reduce` block sets
`@view-transition { navigation: none; }`, so the navigation is plain. Browsers without
cross-document View Transitions ignore the rule and navigate normally. The 150/220 ms and `ease`
values are `page_out_ms`, `page_in_ms` and `page_easing` motion tokens.

`page-transition.js` is a small packaged script that listens for `pageswap`. Quarto canonicalizes
some in-page hash links (`index.html#figure` becomes `/#figure`), which the browser treats as a
cross-document navigation. When the old and new URLs have the same origin, the same path (ignoring
a trailing `/index.html`) and search and differ only by hash, the script calls
`viewTransition.skipTransition()`; there is no animation for a hash link. The browser keeps its
normal navigation and scroll behavior.

### Theme reveal compatibility

The 0118 theme reveal is a same-document root transition. While it runs, the script adds
`handbook-theme-transition` to `<html>`; CSS sets `view-transition-name: none` on the content for that
class, so the content remains in the root snapshot and the circular clip reveals it. The class is
removed when the transition finishes. If `startViewTransition` throws, the guard is reset and the
theme is applied instantly, so the next click still works.

### Packaging, inclusion and tests

- `theme-transition.js` and `page-transition.js` ship in `RESOURCE_NAMES`; the wheel-install CI step
  asserts both are staged.
- Book HTML includes both scripts after `handbook-table-scrollers`; the portal appends both to
  `include-after-body` on every page.
- The tests use a loopback HTTP server so `localStorage` and real URLs behave as in the site. The
  existing native-motion browser test now waits for the scroll reveal to start instead of assuming
  30 ms, which keeps it stable under the longer full-suite load.
- The page-transition tests inspect `pagereveal`, `document.getAnimations()` for the named content
  group and the computed `view-transition-name` of the content, header, sidebar, margin TOC and
  phone bars. They also compare the header/sidebar/TOC/bar boxes before and after the navigation,
  assert no `::view-transition-group(root)` animation and sample the cream figure during the book
  navigation. The theme tests inspect the same-document class and the content's `none` name during
  the reveal.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/render_data/html/reading.css` | Content-only `@view-transition`, fade/slide keyframes, root no-animation and reduce override. |
| `tools/src/handbook_toolkit/render_data/html/page-transition.js` | Skips the transition for Quarto-canonicalized same-page hash links. |
| `tools/src/handbook_toolkit/render_data/html/theme-transition.js` | Theme class around the same-document reveal; reset the guard when `startViewTransition` throws. |
| `tools/src/handbook_toolkit/design/tokens.json`, `schemas/design-tokens.schema.json` | `page_out_ms`, `page_in_ms`, `page_easing`. |
| `tools/src/handbook_toolkit/design.py` | `page_transition_js()` loader. |
| `tools/src/handbook_toolkit/render_resources.py`, `build_staging.py`, `portal_quarto.py` | Package and include both scripts. |
| `tools/tests/test_reading_site.py` | Page/theme browser tests, hash and throwing-API tests, figure and motion assertions, and the sidebar/phone-bar transition assertion. |
| `tools/tests/test_portal.py` | Portal page-transition and theme tests; local asset assertion. |
| `tools/tests/test_build.py` | Both script ids in the built book HTML. |
| `tools/tests/test_render_resources.py`, `.github/workflows/ci.yml` | Wheel coverage for the new script. |
| `tools/tests/support.py` | Loopback HTTP server helper. |
| `docs/design.md`, `docs/portal.md` | HUB-DEC-050 motion and portal text; script scoping. |
| `CHANGELOG.md` | `[Unreleased]` `Changed` entry. |
| `sdd/changes/0120-page-transition/record.md` | This record. |
| `sdd/changes/0120-page-transition/book-1280-mid.png`, `book-390-mid.png` | Mid-transition frames. |
| `sdd/changes/0118-theme-transition/record.md` | Corrected screenshot sentence (Minor 4). |

## Commands and results

Run in `/home/ubuntu/github/hub-0120` with `/home/ubuntu/hub0120-venv` (editable `tools`, Playwright
1.60.0, Chromium, Firefox and WebKit, Python 3.12, Quarto 1.11.9):

| Command | Result |
| --- | --- |
| Page-transition tests, 5 consecutive runs (portal content test, book content/theme test, hash test) | all `OK` |
| Theme reveal tests, 3 consecutive runs (portal and book) | all `OK` |
| `make check` (final tree) | 765 tests, `OK` (1231.475 s), plus `verify`: 5 checks, 0 problems |
| `make verify-full` (final tree) | 7 checks, 0 problems |

No full book build was run. `publication-build` installs Firefox before the portal theme test in
CI; the local runs used the same Playwright version and all three engines.

## Evidence

- `book-1280-mid.png` and `book-390-mid.png` are captured from a real Quarto book fixture with the
  sidebar, margin TOC and phone bars, during a same-origin `three` to `references` navigation. The
  capture slows the view-transition playback to keep the frame mid-animation; the sidebar, TOC and
  fixed bars remain in place while old and new content cross-fade and slide.
- The Chromium book test sees `pagereveal` with a view transition, a `handbook-page-out` animation
  of 150 ms on `::view-transition-old(handbook-content)`, no old/new root snapshots and no
  `::view-transition-group(root)` animation. The static stylesheet assertion covers the 220 ms
  `handbook-page-in` keyframe and the root group rule. The cream figure sample is on the book page
  during the navigation, not on a website fixture.
- The content computed name is `handbook-content`; the navbar/header computed name is `none`.
- Reduced motion navigates with `pagereveal` reporting no view transition and no animations.
  Firefox completes the same navigation without the cross-document transition.
- The hash test follows `#figure`, which Quarto canonicalizes to `/#figure`; the transition is
  skipped and the page still reaches the hash.
- The sidebar/phone test navigates at 1280 px and 390 px: the content keeps `handbook-content`, the
  header, sidebar, margin TOC and both fixed bars report `none`, their boxes are unchanged before
  and after the navigation, the old content animation is present, and the bars remain. The theme
  tests confirm the class, the content `none` name and the theme switch after a page navigation.

## Known gaps

- Playwright 1.60 Firefox has same-document View Transitions, so the 0118 theme reveal runs there;
  it has no cross-document View Transitions, so page navigation is plain. Docs now say this.
- Quarto's hash canonicalization still performs its normal navigation to `/#hash`; the script
  suppresses only the transition, not the underlying navigation.
- The book screenshots are a real Quarto book fixture with the packaged theme, sidebar, margin TOC
  and phone bars, not a released book page, to avoid a full book build.
- The runtime new-content animation is not always visible in `document.getAnimations()` during
  capture; the test asserts the old animation and the CSS keyframe/duration, which is deterministic.
