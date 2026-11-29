# Change 0099 — Book search and social metadata

Implementer: oc8 (OpenCode). Reviewer and merger: a different agent. Branch `feat/0099-book-seo`,
rebased on `main` `dfb6357`. Toolkit and documentation only: no manuscript content, PDF, Word or
Markdown edition change, no version bump, tag or release, and no `STATUS.md` edit.

ag1 (Antigravity) started this change and ran out of quota after leaving uncommitted edits in this
worktree. oc8 inspected them critically, kept the sound parts (the metadata module shape), rewrote
the build wiring, page titles, sitemap handling and tests, and re-measured every number below.

## Problem

Measured on the deployed reading sites:

- Every one of the 39 Solutions Architecture pages carries the same `meta description` and
  `og:description`: the book summary. The sample has the same defect on all 18 pages.
- `og:image` on those pages was whichever diagram the page happened to contain, and absent on pages
  with none; `twitter:card` was `summary`; there was no JSON-LD.
- `sitemap.xml` had `<loc>` only, no `<lastmod>`.
- A `robots.txt` inside a project subpath is not read by crawlers (see Known gaps).

## Decision

The toolkit enriches the reading site at build time and leaves every other edition byte-identical:

- **Per-page description.** An explicit `description:` in the page front matter wins. Otherwise the
  first real prose paragraph is converted to plain text (skipping callouts, captions, lists, tables,
  images, headings and raw HTML) and trimmed at a word boundary to at most 160 characters with `…`.
  A page with no prose uses its first table caption, then its first list item, then the book
  summary; it never falls back to a bare page-title restatement. The book home keeps the catalog
  summary; generated list, controls and index pages get a specific fallback.
- **Share image.** An explicitly configured `cover_image` (or Quarto `book.cover-image`) is staged
  as the share image. Otherwise the build renders a deterministic 1200 × 630 PNG card from the
  packaged Inter fonts and design tokens. The page head gets `og:image`, `og:image:width`,
  `og:image:height`, `og:image:alt` and `twitter:card=summary_large_image`.
- **Open Graph and JSON-LD.** `og:type` is `book` on the home and `article` on every other page;
  `og:site_name` and `og:locale` are always set, and `og:url` joins the existing canonical URL.
  The home gets Schema.org `Book`; every other page gets `Chapter` (chapters and appendices) or
  `WebPage`, with `isPartOf` the Book and a `BreadcrumbList`. Appendices keep `Chapter`, because
  Schema.org has no appendix type and they are numbered book parts with a position in the reading
  order; the BreadcrumbList carries the "Appendix X —" label. `publisher` and `datePublished`
  appear only when the book metadata provides them, never from the build clock or a commit;
  `author`, `inLanguage`, `license`, `url`, `bookEdition` and `version` come from book metadata.
  JSON-LD is serialized with `<`, `>`, `&`, U+2028 and U+2029 escaped inside the `<script>` block.
- **Sitemap.** Quarto's render-time `<lastmod>` is replaced with the last git commit time of each
  page's source file at the build commit, falling back to `SOURCE_DATE_EPOCH`; `downloads.html` and
  `llms.html` are added when present. The home `<loc>` is the canonical trailing-slash URL, and a
  root `index.qmd` moved to `handbook-source-index.qmd` still uses its original git path. The
  result stays byte-reproducible.
- **Only the head changes.** The enricher edits tags between `<head>` and `</head>` and appends the
  card and sitemap stamps; the body, CSS and packaged print/Markdown/source payloads are untouched.

## Files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/book_seo.py` | New module: description extraction, share card, Open Graph, JSON-LD and sitemap `lastmod`. |
| `tools/src/handbook_toolkit/build.py` | Captures canonical source text before build mutations and passes the SEO context to the HTML payload. |
| `tools/src/handbook_toolkit/build_html.py` | Applies book SEO to the staged site before archiving `book-html.zip`; keeps `omit_sitemap_times` as the fallback when no context is supplied. |
| `tools/tests/test_seo.py` | New unit and real-build tests for descriptions, JSON-LD, head-only enrichment and sitemap timestamps. |
| `tools/tests/test_artifact_optimize.py` | The reproducibility test now expects a `<lastmod>` instead of asserting its absence. |
| `.github/workflows/ci.yml` | `publication-build` runs `test_seo` with the other Quarto-gated files; both `edition-preview` checkouts use `fetch-depth: 0` so preview sitemaps get per-source `lastmod`. |
| `docs/operations-runbook.md` | "Search engines" section: Owner registers the three pages properties and submits each sitemap; explains the subpath `robots.txt` limitation. |
| `docs/publication-build.md` | The requirements state that a build needs git history for the sitemap `lastmod`. |
| `CHANGELOG.md` | `[Unreleased]` entry. |
| `sdd/changes/0099-book-seo/record.md` | This record. |

## Measurement

The handbook head reading site was built locally with this branch's toolkit (`0.16.2`, Quarto
1.11.9) from a clean checkout of `cesarcastrocuba/handbook-solutions-architecture` at `main`
`c8e594cca4636f510e0d96087c28981d2580cdd0`. The before reading site is the base edition-preview
artifact of run `46241926479` for the same book commit (the base toolkit has no SEO code), and the
live `v6.0.1` site shows the same single description. The sample
`cesarcastrocuba/handbook-sample-01` at `v0.6.0` `145f0cb` was built locally with both toolkits,
each with `--no-optimize`, so the payload comparison isolates the SEO change.

| Book | Pages | Distinct descriptions before | Distinct descriptions after | Pages ≤ 160 characters after |
| --- | --- | --- | --- | --- |
| Solutions Architecture | 39 | 1 | 39 | 39 |
| Sample | 18 | 1 | 18 | 18 |

The "before" site described every page with the book summary (the same value recorded in the audit
and still served by the live sites). After the change every page has its own description. Five
examples from the Solutions Architecture build:

| Page | Description |
| --- | --- |
| Chapter 1 | Requirements are the inputs that justify every architectural decision. A Solutions Architect must separate business outcomes, functional behavior, quality… |
| Chapter 5 | Architecture documentation answers stakeholder concerns with the smallest coherent set of views, and keeps those views true while the system changes. A diagram… |
| Chapter 12 | Cloud architecture is a set of reliability, security and economic decisions, not a diagram of managed services. The shared responsibility model must be mapped… |
| Appendix A | Context and scope. The system accepts an order, reserves inventory, authorizes payment and notifies the customer. Actors are the customer, checkout API, Order… |
| Document Control | Section and chapter numbers in this history follow the current numbering, so each reference leads to the content it describes. |

Description sources in the 39-page Solutions Architecture build: 34 canonical manuscript pages use
their first prose paragraph (including Document Control), Appendix E uses its only table caption
("Cross-artifact consistency matrix"), the generated Tables, Figures and analytic Index pages use
their specific fallbacks, and the home uses the catalog summary. No page uses a title restatement.
The 18-page sample uses prose on all 15 canonical pages; its Tables and Figures pages use the
generated fallbacks and its home the catalog summary.

Every `<meta name="description">`, `og:description` and `twitter:description` value was decoded and
measured: the longest is exactly 160 characters (Chapters 3 and 5 and the References page in the
sample; several pages in the handbook). The enriched handbook build has 77 JSON-LD blocks in 39
pages: one `Book` on the home, 30 `Chapter` and 8 `WebPage` entities, and 38 `BreadcrumbList` blocks;
every block parses with `json.loads`, and the sample has 35 blocks in 18 pages. `datePublished` is
absent from both books because neither metadata file declares a published date; an unreleased
edition never gets a build- or commit-derived date. The generated card is a real
1200 × 630 PNG (42,371 bytes for the handbook, 51,083 for the sample). The meta `og:image` URL points
at `handbook-render/html/social-card.png` and its declared width and height match the file.

`<lastmod>` values track the source history, not the build clock: Chapter 1 is
`2026-11-21T20:19:15Z` (its last commit), Appendix J `2026-11-22T23:00:34Z`, and Document Control
`2026-11-27T16:42:16Z`; the home, generated lists and index use the newest commit among their
sources. A fixture sitemap stamped twice is byte-identical, and the build test asserts that the
sitemap of two independent builds is identical.

The enricher changes only the head plus the sitemap and card; the PDF, DOCX and Markdown payloads and
the visible `<body>` markup are not touched. A unit test asserts the text from `</head>` onward is
byte-identical, and the build test compares two archives byte for byte.

### Commands and payload hashes

The handbook head site was built with the default optimized path; the sample pair used
`--no-optimize` for both toolkits:

```bash
python -m handbook_toolkit --root "$BOOK" build-book --repo "$BOOK" \
  --commit "$COMMIT" --output "$OUT"
PYTHONPATH=/tmp/opencode/base-0099/tools/src python -m handbook_toolkit --root "$BOOK" \
  build-book --repo "$BOOK" --commit "$COMMIT" --output "$OUT" --no-optimize
gh run download 46241926479 -R cesarcastrocuba/handbooks-hub \
  -n edition-preview-solutions-architecture -D "$BASE_ARTIFACT"
```

For the sample, the base and head builds produced identical SHA-256 values for every non-HTML
payload: `book.pdf` `8de0cfbf376b78fe287032ef8046942000e86c118b328ea6c3b32b9c794e295f`, `book.docx`
`31857d85324865a1db44fb58e658b26e2b6d7364506bb49423c47d4fe4d414a3`, `book.md`
`073094fa660150707717db49430268c4964f34b4c4ab9b44270edffc13155251` and `book-source.zip`
`4a5eb5a0955084e477452013a7a6b88714e6cef4decd9d59464d47284f0d8cd0`. The HTML archives differ only
in the 18 page heads, `sitemap.xml` and the new `handbook-render/html/social-card.png`; every
`</head>`-onward body is byte-identical.

## Tests

`tools/tests/test_seo.py` adds 21 tests:

- Description extraction: explicit front matter wins, callouts/lists/tables/captions are skipped,
  a table-only page uses its caption, a list-only page uses its first item, an empty page uses the
  book summary (never a title restatement), generated-page fallbacks, the 160-character word-boundary
  trim, and locale fallbacks.
- JSON-LD: `Book` without an invented publisher, publisher only from metadata, `datePublished` only
  from an explicit metadata date (absent otherwise), `Chapter` with `isPartOf` and `BreadcrumbList`,
  and safe serialization of `<`, `>` and `&`.
- Head enrichment: stale description/OG/JSON-LD tags are replaced, the body from `</head>` onward is
  byte-identical, image dimensions and alt are emitted, and `twitter:card` falls back to `summary`
  without a card.
- Sitemap: per-source git timestamps, the root-index alias mapped back to `index.qmd`, the canonical
  trailing-slash home `<loc>`, `downloads.html` inclusion, `llms.txt` exclusion, fallback epoch, and
  byte stability across two stamps.
- Real build: distinct descriptions on every page, each ≤ 160 characters, `og:type` book/article,
  `og:url` equal to the canonical link, image dimensions 1200 × 630, publisher absent without
  metadata, `datePublished` absent for an unreleased edition, and a second build with metadata date
  and publisher that emits both exactly; identical card and sitemap bytes across two builds, and one
  `<lastmod>` per URL.

```
$ python3 -m unittest discover -s tools/tests -p "test_seo.py"
Ran 21 tests in 152.126s
OK
```

`test_artifact_optimize.ArtifactOptimizeTests.test_build_book_reproducible_bytes` now passes with the
new `<lastmod>`; it asserts every payload of two builds has the same SHA-256.

```
$ make check
Ran 710 tests in 1849.268s
OK (skipped=16)
site-check: 1 page(s), 3 asset(s), all 200
VERIFY: 5 check(s), 0 problem(s)

$ make verify-full
VERIFY (full): 7 check(s), 0 problem(s)
```

The 16 skips are the Playwright browser tests (portal and reading site); they skip in this local venv
because Playwright is not installed and run in the `edition-preview` job, which installs it. The known
`NativeMotionBrowserTests` flake did not reproduce.

The first `make check` run found two defects that the final run above covers, and both are fixed:
the root `index.qmd` alias lost its canonical source in the SEO context (`KeyError:
'handbook-source-index.qmd'`), and an existing cover-page test treated the new JSON-LD `<script>` as
an unknown inline script.

## Known gaps

- **`robots.txt` is an Owner action.** A `robots.txt` in a project repository is served under the
  project subpath; crawlers read only the origin root, so it cannot register the book sitemaps on
  its own. The runbook records the Search Console URL-prefix registration and sitemap submission.
- **The portal's own SEO is a later change.** This change touches only book builds; it does not edit
  `portal*.py` or `render_data/portal/`.
- **The card replaces page diagrams as the share image.** Stability was the goal: the card is the
  same on every page, while the previous first-diagram image changed per page and was often absent.
- **`llms.txt` is not a sitemap URL.** It is a text document, not a page, so it is intentionally not
  added to `sitemap.xml`; `downloads.html` and `llms.html` are.
- **Git history.** The build needs a clean git checkout; a source tarball fails earlier at
  `_require_clean_commit`. A shallow clone only knows the fetched commit, so its sitemap dates every
  page with that commit; the `edition-preview` job now checks out with `fetch-depth: 0` and the book
  release workflow already uses full history.

## CI evidence

The last code head `b779b34516ca857a337d99f638ff0b8ca3c915c2` passed run `46291965856`; all eight
jobs succeeded (`checks`, `publication-build`, the three `edition-preview` jobs, `quickstart`,
`template-install` and `wheel-install`). In `publication-build` (job `141437352033`), the SEO tests
ran:

```
test_pages_get_distinct_bounded_descriptions_valid_jsonld_and_stable_lastmod (...) ... ok
test_lastmod_uses_the_git_commit_of_each_source (...) ... ok
Ran 15 tests in 31.974s
```

The record commit that follows this note is documentation only; it changes no toolkit or workflow
file.
