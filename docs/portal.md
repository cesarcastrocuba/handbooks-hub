# Handbook portal

The deployed portal is the Quarto website generated from the catalog. `HUB-DEC-041` switched the
deployed engine from the single-page generator to `--engine quarto`, and the legacy generator stays
in the toolkit as `--engine legacy` for rollback. The Owner accepted the measured page weight.
See [change 0033](../sdd/changes/0033-portal-quarto/record.md) for the parity table.

> **2026-11-14 — deployed engine changed.** `HUB-DEC-041` deploys the Quarto website. The parity
> evidence of change `0033` is unchanged; its page-weight row (481,658 to 2,426,150 bytes) is the
> cost the Owner accepted.

## Build locally

The deployed Quarto engine requires **Quarto 1.11.9**:

```sh
handbook-toolkit build-portal --catalog catalog/catalog.json --output /tmp/handbook-portal-quarto --engine quarto
handbook-toolkit design-preview --output /tmp/handbook-design
```

The legacy generator needs the installed toolkit and no renderer; it is kept for rollback:

```sh
handbook-toolkit build-portal --catalog catalog/catalog.json --output /tmp/handbook-portal --engine legacy
# The workflow-compatible entry point remains supported:
python3 -m handbook_toolkit.portal catalog/catalog.json --output /tmp/handbook-portal-module
```

Every output must be new. Generation validates the catalog, stages only packaged resources in a
private directory, disables execution and atomically exposes a complete result. Generation makes
no network request. Quarto's optional sitemap modification times are omitted through a parsed XML
step: staging filesystem times are not content history and change between otherwise identical
builds. After the render, `portal_quarto.apply_site_chrome()` writes the phone bars and the guide
rail into each page (change `0130`); this transform is deterministic and idempotent, and no published
file is edited by hand. Repeat-render tests compare every published file byte for byte.

## Site structure

| Page/resource | Source and behavior |
| --- | --- |
| Library | Validated catalog data bound to packaged templates. The home opens with a two-column hero: headline, lede, two actions and three facts read from the catalog (handbook count, formats per edition, SHA-256 per file), beside up to three catalog covers fanned as decoration; a strip of three paths (read, write, help) follows. Each card has a generated category cover, the title, which is the link to the book, one line with the authors, version and release date, the summary, one row of download links with only the declared editions behind a download icon (the group's accessible name is "Download"), and a last line with the GitHub link (icon and star count) beside a "Release details" disclosure with Release, Manifest, Checksums and the licence note (changes `0139` and `0142`; the topic tags left the card because the cover and the filters carry the category, and the "Read handbook" button left it because the title and the cover open the book). Author, search and sort controls appear from six listed books; the topic filter is always shown (change `0136`). |
| Guides | Eight help pages (seven packaged Markdown guides plus the generated Design contract): how the platform works, creating a handbook, working with AI agents, publishing/withdrawal, contributing, under the hood, the design contract and questions/answers. A left rail groups them as "Get started", "Publish and contribute" and "Reference", each with a callout mark and page count; the current page and its level-2 sections are highlighted with a scroll-spy, and the rail opens from the phone top bar. The build writes the rail and the phone bars into each page (change `0130`). The library home keeps no rail; on a phone its menu opens the same guide list as a drawer, headed by the Library, Design contract and hub repository links. They use the library's full column: running prose keeps the body measure, while the change `0107` components (transit lines, edition fan, automation split, annotated tree and ownership strip), the change `0108` agents toolbox, relay and prompt and the change `0109` under-the-hood journey, stack groups, trust cards and docs links, with the cards, grids and action rows, fill it |
| Design | Living style guide generated from packaged tokens: role swatches, recomputed contrast, type, callouts, tables, code, buttons and cards, in the same full column, with a compact in-page navigation |
| Navigation, search, metadata | Native Quarto website navbar, command-palette search (`Ctrl`/`Cmd`+`K` or `/`) over Quarto's `search.json`, with pages and sections grouped, matched terms highlighted, keyboard operation and a full-screen phone layout; light/dark toggle, description, favicon, social metadata and canonical URLs |
| Library controls | Shared packaged inline filter, without a hosted script/library: case/accent-insensitive multiword search, category intersection and title/latest sorting |
| Theme and motion | The book's exact generated Sass, CSS and self-hosted fonts; native CSS motion respects reduced motion. Same-origin page changes fade and slide the content area only (150 ms out, 220 ms in), while the header, sidebar and TOC stay still; in-page hash links, downloads and external links are excluded. The theme toggle reveals the new scheme in a 450 ms circle from the button when View Transitions are available, and switches instantly with reduced motion or no View Transitions |
| `llms.txt` | Same bytes and structure as the current generator; Markdown-edition link when declared, reading-site link otherwise |
| Book context | After the portal build, `handbookforge context library` writes `context/<slug>/book-card.md`, `chapter-summaries.md` and `chapter-summaries.json` for every catalog book, extracted from its latest release's `book-source.zip`, and adds a **Context** section to `llms.txt` (change `0168`, `HF-DEC-006`). The library page and its cards do not change: these are text files for writing and review, mostly read by agents |

The catalog does not carry each book's licence. Cards link readers to the handbook's declaration;
the generator does not assume the platform's content licence applies to every book. Empty catalogs
stay empty, and planned topics never become fictional entries. Generated covers need no remote
image. Existing guide fragments and public font-notice URLs remain available.

The single-page generator's templates remain in the toolkit for rollback. Its shared filter resource
was extracted without changing the generated page bytes. The new guides, markup and styles are
package data rather than Python strings. Both consumers use the same theme factories; the portal
carries only its own layout rules. Cosmo's Google Fonts import is explicitly disabled in the shared
Sass; all type assets are self-hosted and all three OFL notices travel with them.

## Verify and inspect

The online catalog gate remains separate and mandatory before deployment:

```sh
python3 -m handbook_toolkit.catalog_verification catalog/catalog.json
```

That gate verifies stable releases, tag/source identity, manifests, checksums, download URLs and
published asset/site bytes. HTTPS, public-IP, redirect and size protections are unchanged. The
workflow still passes its read-only `GITHUB_TOKEN` to authenticate GitHub API reads.

For browser evidence, from a HandbookForge checkout, install `scripts/requirements-edition-preview.txt` and Chromium, then run:

```sh
python3 scripts/portal_preview.py --catalog PATH_TO_HUB/catalog/catalog.json --output /tmp/portal-preview
```

It builds both engines, checks legacy links and `llms.txt`, exercises search/filter/sort with clearly
marked two-book fixtures, checks keyboard focus and real component contrast, records byte counts,
and captures light/dark screenshots at 1440/390. The local inspection server binds only loopback;
external browser requests are blocked and fail the check. Both real site trees, fixture trees,
`parity.json` and `PREVIEW.md` are retained. Fixture entries are never deployed or verified releases.
The template edition-preview CI artifact includes these portal screenshots and evidence.

## Deployment

`portal-pages` retains its catalog-only push trigger on `main`, manual build/deploy input,
permissions, deploy gate and `GITHUB_TOKEN` for the release verification. It installs pinned Quarto
1.11.9 (the same action commit as `ci.yml`) and renders the site with `--engine quarto` into `_site`,
which is the directory uploaded to Pages. To roll back, set the engine back to `legacy` in the
workflow through a reviewed pull request (`HUB-DEC-041`). The book publication and release workflows
remain independent.
