# Change 0106 — GitHub icon in the portal's top bar on phones

The portal's collapsed navbar showed no repository link outside the hamburger menu: the only GitHub
item was the star menu entry from `hub_star_item()`. The book reading sites show the GitHub icon in
Quarto's top-bar tools, outside the collapsed menu, and keep the star item in the menu.

## Decision

- The portal site config now declares a Quarto `navbar.tools` item with `icon: github`, the hub
  repository URL, the text "Handbook Hub on GitHub" and the accessible name
  "Handbook Hub source code on GitHub". Quarto renders it with the same `navtools.ejs` template and
  the same `a.quarto-navigation-tool` markup that produces the book reading site's top-bar source
  icon, so the placement, light/dark colour and behaviour are the same.
- `portal.css` gives that anchor a 44 × 44 px target and the navbar text/accent colours. It selects
  only anchors in `.quarto-navbar-tools`, so the colour-scheme toggle keeps its existing size.
- The existing `hub_star_item()` stays last in the navbar menu with its count on desktop and in the
  opened phone menu. There is no second GitHub link in the menu: the top bar has one icon and the
  menu has one star item, the same arrangement the books use.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/portal_quarto.py` | Adds the `navbar.tools` GitHub item to the portal config. |
| `tools/src/handbook_toolkit/render_data/portal/portal.css` | 44 px target and theme colours for the top-bar GitHub anchor. |
| `tools/tests/test_portal.py` | Playwright test at 390 and 1280 px, light and dark. |
| `sdd/changes/0106-portal-github-icon/record.md` | This record. |
| `sdd/changes/0106-portal-github-icon/screenshots/` | The four captured navbars. |
| `CHANGELOG.md` | `[Unreleased]` entry. |

## Evidence

The test `test_navbar_github_icon_is_visible_on_a_phone_and_matches_the_books` builds the portal and
checks, at 390 and 1280 px in both schemes:

- exactly one `#quarto-header .quarto-navbar-tools a.quarto-navigation-tool` links to
  `https://github.com/cesarcastrocuba/handbooks-hub`;
- it is visible, is 44 × 44 px, has the accessible name "Handbook Hub source code on GitHub", and is
  not inside `#navbarCollapse`;
- the star item is hidden at 390 until the hamburger is opened and is visible at 1280;
- the navbar menu has exactly one star link and the top bar exactly one GitHub icon, so no second
  GitHub item appears beside the star on desktop.

Manual build (Quarto 1.11.9, Chromium 148): the icon is visible at 390 px without opening the menu
and at 1280 px beside the star menu item. Its colour is `rgb(29, 42, 44)` in light and
`rgb(235, 230, 218)` in dark, the portal text colours.

### Screenshots

| Width | Light | Dark |
| --- | --- | --- |
| 390 px | ![390 light](screenshots/navbar-390-light.png) | ![390 dark](screenshots/navbar-390-dark.png) |
| 1280 px | ![1280 light](screenshots/navbar-1280-light.png) | ![1280 dark](screenshots/navbar-1280-dark.png) |

## Commands and results

| Command | Result |
| --- | --- |
| `python -m handbook_toolkit.portal catalog/catalog.json --output … --engine quarto` | built the portal; screenshots inspected |
| `python -m unittest test_portal.QuartoPortalTests.test_navbar_github_icon_is_visible_on_a_phone_and_matches_the_books -v` | `Ran 1 test in 14.687s` — OK |
| `make check` | `Ran 719 tests in 1296.582s` — OK; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)` |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` |

The branch head `e09e901` (code `02f605f` plus the main merge) passed CI run `46464020464`; all eight jobs succeeded (`checks`, `publication-build`, the three `edition-preview` jobs, `quickstart`, `template-install` and `wheel-install`). `publication-build` ran the portal tests. This evidence commit is documentation only.


## Known gaps

- The portal icon target is 44 px as the Owner requested; the book reading sites' Quarto source icon
  remains its existing 23 × 19 px target. Changing the books is outside this portal change.
- The accessible name is the portal-specific "Handbook Hub source code on GitHub"; the visible
  content is the GitHub glyph only, and the tooltip text is "Handbook Hub on GitHub".
