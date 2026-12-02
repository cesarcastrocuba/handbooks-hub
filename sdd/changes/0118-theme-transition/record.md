# Change 0118 — Circular light/dark theme transition

Implementer: oc7 (OpenCode). Reviewer and merger: a different agent. Branch
`feat/0118-theme-transition` from `main` `ea62d46`. Web only: no manuscript, PDF or Word edition
change, no version bump, tag or release, and no `STATUS.md` edit. Portal and reading-site HTML, CSS,
one packaged script and tests. `HUB-DEC-049` applies: `docs/design.md` and `docs/portal.md` are
updated in this change.

## Context

The Owner asked on 2026-12-01 for the theme toggle to reveal the new scheme in a circle growing from
the button, as on the reference site, using our own code. `HUB-DEC-042` removed cross-document page
transitions, so only the theme change may animate. Change `0081` established that a light-theme
raster figure sits on `--canvas` with `mix-blend-mode: multiply`; the reveal must not flash white
around that figure.

Both surfaces use Quarto's `.quarto-color-scheme-toggle` button, whose inline `onclick` calls
`window.quartoToggleColorScheme()`. That function toggles the two stylesheets, the body
`quarto-light`/`quarto-dark` class, the button's `aria-checked`/`alternate` state and the
`quarto-color-scheme` preference. The new code wraps that function instead of replacing it.

## Change

### The script

`tools/src/handbook_toolkit/render_data/html/theme-transition.js` listens for `click` on the
document in the capture phase. When the target is inside a `.quarto-color-scheme-toggle` and Quarto's
toggle function exists, it prevents the inline handler, calls `document.startViewTransition` with
Quarto's toggle as the update callback, and animates `::view-transition-new(root)` from
`circle(0px at X Y)` to `circle(R at X Y)`, where X/Y is the button centre and R reaches the farthest
viewport corner. The animation is 450 ms `ease-in-out`. It runs once per toggle; a second click while
the reveal is running is ignored. Enter and Space on the focused button generate the same click and
take the same path.

If `prefers-reduced-motion: reduce` matches, `document.startViewTransition` is missing, or the call
throws, the script calls `window.quartoToggleColorScheme()` directly and the switch is instant. The
stored preference, icon and both stylesheets remain Quarto's.

### The stylesheet

`reading.css` adds, inside the existing `prefers-reduced-motion: no-preference` guard:

```css
::view-transition-old(root), ::view-transition-new(root) { animation: none; mix-blend-mode: normal; }
```

The old and new snapshots do not cross-fade or blend; only the circle on the new snapshot moves. The
portal loads the same stylesheet. There is no `@view-transition` navigation rule, so no page
transition returns. The cream figure keeps its `--canvas` background from change `0081`; the test
samples it mid-reveal and finds the cream or dark canvas, never white.

### Packaging and inclusion

- The script is in `RESOURCE_NAMES` and is staged from the installed wheel like
  `table-scrollers.js`. The wheel-install CI step asserts it exists in the staged package.
- The book build appends it as `<script id="handbook-theme-transition">` after
  `<script id="handbook-table-scrollers">`.
- The Quarto portal appends the same script to `include-after-body` on every page. The inline script
  keeps the portal and books identical and avoids a URL that breaks on a project-pages path.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/render_data/html/theme-transition.js` | New toggle wrapper, view transition and circle reveal. |
| `tools/src/handbook_toolkit/render_data/html/reading.css` | Root view-transition snapshot rules inside the reduced-motion guard. |
| `tools/src/handbook_toolkit/design.py` | `theme_transition_js()` loader. |
| `tools/src/handbook_toolkit/render_resources.py` | Ship the new script in the staged package. |
| `tools/src/handbook_toolkit/build_staging.py` | Include the script in book reading sites. |
| `tools/src/handbook_toolkit/portal_quarto.py` | Include the script in the portal. |
| `tools/tests/test_reading_site.py` | Theme browser tests, figure pixel test, motion assertions. |
| `tools/tests/test_portal.py` | Portal theme toggle, reduced motion, persistence and keyboard test. |
| `tools/tests/test_build.py` | Accept and assert the new script in the built book HTML. |
| `tools/tests/test_render_resources.py` | Assert the script is packaged. |
| `tools/tests/support.py` | Loopback HTTP server helper for real localStorage and URL behavior. |
| `.github/workflows/ci.yml` | Wheel-install check covers the script. |
| `docs/design.md` | Motion section describes the only view transition and the instant fallbacks. |
| `docs/portal.md` | Theme and motion row describes the circular reveal. |
| `CHANGELOG.md` | `[Unreleased]` `Added` entry. |
| `sdd/changes/0118-theme-transition/record.md` | This record. |
| `sdd/changes/0118-theme-transition/portal-1280-mid.png` | Portal mid-reveal, light to dark. |
| `sdd/changes/0118-theme-transition/book-390-mid.png` | Reading site mid-reveal, dark to light, with the cream figure. |

## Tests

`QuartoPortalTests.test_theme_toggle_reveals_a_circle_and_keeps_quarto_state` serves the built portal
over loopback HTTP in Chromium at 1280 px and asserts:

- the initial light state, then one `startViewTransition` call and a dark body with
  `aria-checked="true"` after a click;
- `localStorage` stores `alternate` and a reload keeps the dark scheme and checked icon;
- Enter and Space on the focused toggle switch the scheme and call the transition again;
- a reduced-motion context switches to dark with zero `startViewTransition` calls;
- in Firefox, with the View Transition API removed to test the fallback, the click switches
  immediately and the API is absent.

`ThemeTransitionBrowserTests` builds a small Quarto reading-site fixture with the packaged theme,
reading CSS and script, and serves it over loopback HTTP:

- Chromium at 390 px: click calls the transition, switches to dark, persists through reload and
  responds to Enter and Space; reduced motion switches with zero calls.
- The figure pixel test samples a 1 × 1 screenshot inside the cream figure 120 ms into the reveal
  and asserts the pixel is the cream or dark canvas within 8 levels, so no white flash is painted.

Playwright 1.60.0's Firefox reports `document.startViewTransition`, so Firefox would take the
animated path in a real browser. The portal test removes the API in Firefox to exercise the instant
fallback the owner asked for; this is recorded as a gap, not invented browser behavior.

## Commands and results

Run in `/home/ubuntu/github/hub-0118` with `/home/ubuntu/hub0118-venv` (editable `tools`, Playwright
1.60.0, Chromium, Firefox and WebKit, Python 3.12, Quarto 1.11.9):

| Command | Result |
| --- | --- |
| Theme browser tests, run 1 (`test_portal…theme_toggle…` plus `ThemeTransitionBrowserTests`) | 3 tests, `OK` (65.285 s) |
| Theme browser tests, run 2 | 3 tests, `OK` (70.946 s) |
| Theme browser tests, run 3 | 3 tests, `OK` (80.383 s) |
| Theme browser tests, run 4 | 3 tests, `OK` (54.578 s) |
| Theme browser tests, run 5 | 3 tests, `OK` (74.332 s) |
| `make check` | 748 tests, `OK` (2532.015 s), plus `verify`: 5 checks, 0 problems |
| `make verify-full` | 7 checks, 0 problems |

No full book build was run. The book screenshot and the figure test use a small Quarto fixture built
from the packaged theme, CSS and script, not a released book.

## Evidence

- `portal-1280-mid.png` shows the circle edge crossing the portal page, with the old cream scheme
  outside and the new dark scheme inside.
- `book-390-mid.png` shows the same reveal on the reading site at 390 px; in that frame the figure
  sits outside the circle and stays on the cream canvas. The separate pixel test samples the figure
  while the reveal is running.
- The reveal starts from the toggle button's centre because the script reads its
  `getBoundingClientRect()` at click time; the radius reaches the farthest viewport corner.
- The stored preference is Quarto's `quarto-color-scheme` key; the test reads and reloads it over
  HTTP, not `file://`, so the real persistence path is exercised.
- The motion guard still passes: every animation is inside `prefers-reduced-motion: no-preference`,
  and no `@view-transition` navigation rule exists.

## Known gaps

- Firefox in Playwright 1.60.0 supports View Transitions, so the “instant in Firefox” assertion
  exercises that branch by removing the API. The real Firefox behavior is the animated path, like
  Chromium; a non-supporting browser takes the instant path tested there.
- The reading-site screenshot is a focused fixture, not a released book page, to avoid a full book
  build; it uses the same packaged stylesheet and script as a book.
- Browser assertions run in Chromium (theme), Firefox (fallback) and WebKit is not part of the theme
  tests; WebKit has no dedicated assertion in this change.
