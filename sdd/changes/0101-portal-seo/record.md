# Change 0101 — Portal search metadata

Implementer: oc9 (OpenCode). Reviewer and merger: a different agent. Branch `feat/0101-portal-seo`
from `main` `2dbcab0`. Portal build, templates and tests only: no manuscript, PDF or Word edition
change, no version bump, tag or release, and no `STATUS.md` edit.

## Problem

An audit of the live portal (https://cesarcastrocuba.github.io/handbooks-hub/) found:

- `<meta name="description">` only on `design.html`; the home and the five guide pages had none, so a
  search result had to guess from the first paragraph.
- Open Graph carried only `og:title`, `og:description` (the page subtitle/tagline) and
  `og:site_name`: no `og:url`, no `og:type`, no image. `twitter:card` was `summary`.
- No Schema.org JSON-LD on any page.
- `sitemap.xml` listed the seven pages but without `lastmod` (change `0080` strips the render time).
- `robots.txt` already named the sitemap; Quarto writes it when `site-url` is set.

Book reading-site SEO (change `0099`, PR 166) is separate; its `book_seo.py` is not touched.

## Decision

### Descriptions and social card

- Each page carries its own `description` in its front matter, written from that page's content
  (length in characters): home 133, how-it-works 140, create 148, publishing 148, contribute 138,
  FAQ 128, design 65 (the existing one). All are below 160 and distinct. Quarto turns the front
  matter into `meta name="description"`, `og:description` and `twitter:description`.
- The site config now sets `image: og-image.png`, `image-alt` and
  `twitter-card: summary_large_image`; Quarto emits `og:image`, `og:image:alt`, the image width and
  height read from the file, `twitter:image`, `twitter:image:alt` and the card type.
- `portal_seo.py` (post-render) completes what Quarto does not emit: `og:url` from the page's
  canonical link and `og:type` = `website` on every page.

### Open Graph image

- `tools/src/handbook_toolkit/render_data/portal/og-image.png` is a committed 1200 × 630 RGB PNG
  (29,292 bytes): the cream canvas, the accent band and rule, "Handbook Hub" in Inter Bold, the
  tagline "Independent technical handbooks published as verified releases." and the site address.
- `tools/scripts/generate_portal_og_image.py` is its source. It reads the semantic colour tokens
  from `design/tokens.json` and the packaged Inter TTF, so it uses no third-party asset. Regenerate
  it after a brand or token change with
  `pip install -r tools/scripts/requirements-image.txt` and
  `python tools/scripts/generate_portal_og_image.py` (Pillow 11.3.0 is pinned there; the script
  only runs when a new image is needed).

### JSON-LD

- Home: `WebSite` (name, url, site description) and `ItemList` of the catalog's books, one
  `ListItem` per book with `position`, `name`, `url` and `description` taken verbatim from the
  catalog. No dates, authors or ratings are invented.
- Every inner page: `BreadcrumbList` with "Handbook Hub" and the page title, both pointing at the
  canonical URLs. The pages have no visible breadcrumb; this is metadata only.

### Sitemap and robots

- `portal_seo.add_sitemap_lastmod` reads `git log -1 --format=%cs` for each page's source and writes
  its date as `<lastmod>`. The page → source map is the page's own qmd; the home also considers
  `library.html`, `portal_markup.py` and `catalog/catalog.json`, and the design page also considers
  `portal_design.py`. It normalises the home entry to the canonical directory URL (Quarto writes
  `index.html`), adds any built page Quarto did not list, and leaves the date out when git cannot
  answer (a temp catalog or a history-less checkout).
- `.github/workflows/portal-pages.yml` now checks out with `fetch-depth: 0`, so the deployed build
  sees each page's last commit. Its `push` trigger also lists the portal sources (the portal qmd,
  css and asset directories, `portal*.py`, `design.py`/`design/**`, the image generator and the
  workflow itself), so a portal change deploys on merge instead of waiting for the daily rebuild.
- `portal_seo.write_robots` writes `User-agent: *`, `Allow: /` and the `Sitemap:` line
  deterministically (Quarto already wrote the same Sitemap line).

### Tests

`tools/tests/test_portal.py` gains two classes:

- `PortalSearchMetadataTests` (Quarto-gated, so it runs in `publication-build` like the other
  portal browser/HTML tests) builds the portal from a fixture catalog committed in a temporary git
  repository at `2020-01-02`, so the real build must write a date for every page, and asserts, for
  all seven
  pages: a unique non-empty description of at most 160 characters, matching OG/Twitter
  descriptions, `og:url` equal to the canonical link, `og:type=website`, the site name, the image
  URL and alt, `og:image:width=1200`/`height=630`, and `twitter:card=summary_large_image`. It also
  parses every JSON-LD block with `json.loads` (`@context`, `@type`), matches the home `ItemList`
  to the fixture catalog and each `BreadcrumbList` to the page, and asserts that the sitemap lists
  every top-level HTML page once with the canonical home URL and that every page has a `lastmod`,
  that
  `robots.txt` names the sitemap, and that the PNG on disk is 1200 × 630 (`IHDR`).
- `PortalSearchMetadataUnitTests` covers the sitemap helpers without Quarto: a temporary git
  repository with a dated commit gives that date as `lastmod`, and a sitemap without the home page
  gains it once as the canonical directory URL.

## Measurement

Live portal before (`dfb6357` deployment) vs the local build of this branch
(`python -m handbook_toolkit.portal catalog/catalog.json --output … --engine quarto`, Quarto
1.11.9), reading the HTML, `sitemap.xml`, `robots.txt` and `og-image.png`:

| Item | Before | After |
| --- | --- | --- |
| Pages with `meta description` | 1 of 7 (design only) | 7 of 7, unique, 65–148 characters |
| `og:url` / `og:type` | absent / absent | present on 7 of 7, equal to the canonical link |
| `og:image` / `og:image:alt` / width / height | absent | `…/og-image.png`, alt text, 1200 × 630 on 7 of 7 |
| `twitter:card` | `summary` | `summary_large_image` on 7 of 7 |
| JSON-LD | none | `WebSite` + `ItemList` with 2 books on the home; `BreadcrumbList` on 6 pages |
| Sitemap URLs | 7, without `lastmod` | 7 canonical URLs (home = directory), `2026-11-29` on every page |
| `robots.txt` | Sitemap line (Quarto) | Sitemap line written by the build |

The final head build gives `2026-11-29` for all seven pages: the home's sources (`index.qmd`,
`library.html`, `portal_markup.py`, `catalog/catalog.json`) and each page's source were last
committed on `2026-11-29` (the baseline source map, not the render clock). The dates are the last
commit dates of the source files and move with future commits. `og-image.png` is 29,292 bytes and 1200 × 630 pixels.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/portal_seo.py` | New: `og:url`/`og:type`, JSON-LD, sitemap normalisation and `lastmod`, robots. |
| `tools/src/handbook_toolkit/portal_quarto.py` | Copies the image, sets the social-card config, calls the post-render metadata step. |
| `tools/src/handbook_toolkit/render_data/portal/*.qmd` | A `description` in the front matter of the home, the five guide pages and the FAQ. |
| `tools/src/handbook_toolkit/render_data/portal/og-image.png` | New committed 1200 × 630 image. |
| `tools/scripts/generate_portal_og_image.py` | The image's source: tokens and the packaged Inter TTF. |
| `tools/pyproject.toml` | Ships `render_data/portal/*.png` in the wheel. |
| `tools/tests/test_portal.py` | `PortalSearchMetadataTests` and `PortalSearchMetadataUnitTests`. |
| `.github/workflows/portal-pages.yml` | `fetch-depth: 0` and the portal source paths in the push trigger. |
| `tools/tests/test_portal_pages_workflow.py` | Pins the catalog and portal source paths in that trigger. |
| `tools/scripts/requirements-image.txt` | Pins Pillow 11.3.0 for the image generator. |
| `docs/operations-runbook.md` | The "Search engines" section (from PR 166) also describes the portal metadata. |
| `CHANGELOG.md` | `[Unreleased]` `Added` entry. |
| `sdd/changes/0101-portal-seo/record.md` | This record. |

`docs/operations-runbook.md` gained its "Search engines" section with PR 166, which merged before
this branch was rebased. The section now also names the portal metadata and the `portal-pages`
full-history checkout (change `0101`).

## Commands and results

Run in the hub venv, Python 3.12, Quarto 1.11.9:

| Command | Result |
| --- | --- |
| `python -m handbook_toolkit.portal catalog/catalog.json --output … --engine quarto` | built the portal; the HTML, sitemap, robots and image were inspected as in the table |
| `python -m unittest test_portal.PortalSearchMetadataTests test_portal.PortalSearchMetadataUnitTests -v` (in `tools/tests`) | 5 tests, OK |
| `make check` | `Ran 718 tests in 934.350s` — `OK`; `VERIFY: 5 check(s), 0 problem(s)`; `site-check: 1 page(s), 3 asset(s), all 200` |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` (documentation links and currency included) |

The known `NativeMotionBrowserTests` flake from change `0093` did not reproduce, so no rerun was
needed.

CI evidence: the code head is `2413e8d` (after the merge of `main` and the review follow-up); the
docs head `c08a798` passed run `46333254191` with all eight jobs (`checks`, `publication-build`,
the three `edition-preview` jobs, `quickstart`, `template-install` and `wheel-install`).
`publication-build` runs `test_portal.py`, so the new `PortalSearchMetadataTests` ran there.

## Known gaps

- Registering the three sites in Google Search Console is the Owner's action (the runbook records
  the URL-prefix procedure); this change only makes the portal pages and sitemap ready for it.
- `lastmod` is the source file's last commit date, not the build date, and it is omitted when the
  catalog is outside a git checkout (the design preview, a wheel-install smoke build or a fixture
  without history). `portal-pages` now fetches full history.
- The page → source map deliberately names each page's own qmd (plus the home's library sources and
  the design's generator): a change to shared code such as `portal.css` or `portal_quarto.py` can
  change a rendered page without moving its `lastmod`. Widening the map would make every page move
  together, which is less precise, so the narrower meaning of "page source" is intended.
- The sitemap XML mixes one-line and multi-line closing tags because it is written with
  `ElementTree`; it is valid, deterministic and accepted by crawlers.
- `og:url`/`og:type` and the JSON-LD are inserted only when absent. If Quarto later emits a JSON-LD
  block of its own, the home `WebSite` block (and the `BreadcrumbList` on an inner page) would be
  skipped; the tests would then fail on the missing type, so the conflict is visible.
- The Open Graph image is a committed artifact. A token or brand change needs the generator script
  run again; the tests check its size and that the card references it, not its pixels.
- The home `ItemList` contains the listed catalog facts only (name, reading URL, summary); no
  authors, release dates or ratings are emitted.
- The `BreadcrumbList` is metadata only; the pages do not show a breadcrumb.
