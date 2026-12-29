# Status

**This file is the single source of current status for the hub.** Decisions and their rationale live
only in [`docs/decisions.md`](docs/decisions.md); the plan lives in
[`docs/implementation-plan.md`](docs/implementation-plan.md).

> **Since 2026-12-10 the hub is the library only** (`HUB-DEC-066`, changes `0163` and `0164`). The
> toolkit, the standard profile and the template are developed and released in
> [HandbookForge](https://github.com/cesarcastrocuba/handbookforge) (`v0.24.0` is the first release
> there); the hub installs HandbookForge `0.44.0` (change `0182`: the library site on the template, `HUB-DEC-069`; change `0181`: `0.42.0`, posters and section previews; change `0180`: `0.41.0`, phone menu on the right, CoreForge `0.23.0` workflows; change `0179`: `0.40.0`, the common top bar, trilogies in one row, 404 page; change `0177`: `0.39.0`, no browse page; change `0176`: `0.38.0`, study products and the EPUB edition; change `0175`: `0.37.0`, catalog schema `1.4` with the published case sites; change `0173`: `0.36.0`, the shared site look; change `0172`: `0.35.0`; change `0171`: `0.34.0`; change `0169`: the registry names each book's
> worked-case site and the cards link it, `HF-DEC-007`; `0.28.0`, change `0168`, added each book's card and chapter
> summaries under `context/`; `0.27.0`, change `0167`, added series; `0.26.0` renamed the package to
> `handbookforge`, change `0166`) from `requirements.txt`, lists the architecture handbooks as a series
> (catalog schema `1.4`, with case sites since change `0175`) and keeps the cross-book reference registry `catalog/xref-books.yaml`
> (`HF-DEC-003`), and the portal's old guide
> URLs redirect to the [HandbookForge site](https://cesarcastrocuba.github.io/handbookforge/). The
> toolkit and template rows below are the history up to toolkit `0.23.1` and template `1.16.0`; their
> current status is in HandbookForge's `STATUS.md`.

> **Library site (2026-12-22, change `0182`, `HUB-DEC-069`).** The site is built by `docsite/` on the
> common template of the forge sites, with HandbookForge `0.44.0` (CoreForge `0.25.1`, DesignForge
> `0.16.2`): Library, Get started, Guides, Reference and Project, rebuilt on merge and every six hours.

> **SDLC baseline (CoreForge `CF-DEC-004`).** The `hygiene` and `code` workflows call the pinned
> CoreForge reusable workflows in blocking mode (`enforce: true`), and the `main` ruleset requires
> their jobs next to `checks` and `portal-preview`. `catalog-update` pushes
> `chore/catalog-batch-<run-id>` so its branch passes the naming convention.

**Updated:** 2026-12-12 (change `0171`)
**Phase:** Phases 1 to 5 complete. Every work package of change `0027` (WP0 to WP5) is merged: the
Word-index release is published (tags `toolkit-v0.10.3` and `template-v1.5.1`, and sample
`v0.5.1`). The preview-alignment round is published: toolkit 0.11.0 (tag `toolkit-v0.11.0`, PR 77,
change `0046`, `HUB-DEC-042`) folds in the untagged 0.10.4 work (changes `0043`, `0044`, `0045`) and
aligns the portal and every edition with the design preview; template 1.6.0 (PR 78, mirror tag
`template-v1.6.0`) pins it; sample `v0.5.2` is released, listed (PR 79) and served by the portal. The
Owner accepted the previews and checked the DOCX in desktop Word before the tags. Phase 6
(`HUB-DEC-043`) is complete: the solutions architecture book, rebuilt on the platform in the new
public repository `handbook-solutions-architecture` from the frozen tag `v3.0.0` of the private
reference, is released as `v3.1.0`, listed in the catalog (PR 111) and served by the portal
(2026-11-18).
**State:** The catalog lists four books with download links (change `0152`, `HUB-DEC-062`): the sample at `v0.6.8`, the Solutions Architecture Handbook at `v6.1.0`, and the first listings of the Software Architecture Handbook `v1.0.0` and the Enterprise Architecture Handbook `v1.0.0`, which form an architecture trilogy with cross-references in both directions. Before change `0152` it listed the sample and the Solutions Architecture Handbook at `v6.0.9` (catalog PR 229), each card showing its authors (catalog schema `1.2`, change `0072`). For the sample, `v0.5.1` and older published editions remain available (`HUB-DEC-031`). `v0.4.2` and `v0.5.0`
show empty Contents, List of Tables and List of Figures in desktop Word until the reader presses F9,
and captioned tables show no banding (change `0038`); sample `v0.5.1` carries the fix, with cached
page numbers verified against LibreOffice destinations. The Owner tested the CI-built `book.docx` in
desktop Word twice on 2026-11-14 (`sdd/changes/0038-word-indexes/owner-test.md`) and accepted the
build of PR 70. Template 1.6.0 pins toolkit 0.11.0, and sample `v0.5.2` is built with it: tables
without stripes and with `#DDD3C0` rules in every edition, no page transition, the smaller scale,
and a release that verifies its deployed reading site. The release-gate fix (change `0044`) and the deployed-site check (change `0045`) act in the hub. Tags `toolkit-v0.10.0` and
`toolkit-v0.10.2` exist and are not pinned. The Quarto portal is deployed and serves `v0.5.2` and `v3.1.0`
with its styles. Changes reach `main` only through pull requests (`HUB-DEC-018`), with up-to-date
branches (`HUB-DEC-026`).

## Current facts

| Item | State |
| --- | --- |
| `main` | Protected by pull request and CI, also for administrators (`HUB-DEC-018`), and requires up-to-date branches (`strict=true`, `HUB-DEC-026`); the latest change is `0185` (the cases of the other two AI books listed) |
| GitHub repositories | [hub](https://github.com/cesarcastrocuba/handbooks-hub), public. The toolkit, profile and template live in [HandbookForge](https://github.com/cesarcastrocuba/handbookforge) and its generated [template mirror](https://github.com/cesarcastrocuba/handbooks-template) (tag `template-v1.26.2`, HandbookForge `0.35.0`); every repository of the platform is listed in CoreForge's registry (`sdlc/repos.json`) |
| Reference handbook | Private and never modified (`HUB-DEC-043`). Its final release, tag `v3.0.0` at `13d295bfb266c6fb03b8d244666ebbf0e056e6cd` (published 2026-11-15), is the frozen content source of the new book: 3 front-matter files, 18 chapters, appendices A to J, 2 back-matter files and 121 Graphviz figures |
| Book repositories | Solutions Architecture ([`handbook-solutions-architecture`](https://github.com/cesarcastrocuba/handbook-solutions-architecture), `v6.1.3`), Software Architecture ([`handbook-software-architecture`](https://github.com/cesarcastrocuba/handbook-software-architecture), `v1.0.3`) and Enterprise Architecture ([`handbook-enterprise-architecture`](https://github.com/cesarcastrocuba/handbook-enterprise-architecture), `v1.0.4`), all on HandbookForge `0.35.0` on `main`; Security Architecture ([`handbook-security-architecture`](https://github.com/cesarcastrocuba/handbook-security-architecture)), Secure Software Delivery ([`handbook-secure-software-delivery`](https://github.com/cesarcastrocuba/handbook-secure-software-delivery)) and Detection and Incident Response ([`handbook-detection-response`](https://github.com/cesarcastrocuba/handbook-detection-response)), `v1.0.0` each on HandbookForge `0.36.0`, listed as the series "Security trilogy" (change `0174`); Enterprise AI Governance ([`handbook-enterprise-ai-governance`](https://github.com/cesarcastrocuba/handbook-enterprise-ai-governance)), AI Systems Architecture ([`handbook-ai-systems-architecture`](https://github.com/cesarcastrocuba/handbook-ai-systems-architecture)) and AI Software Engineering ([`handbook-ai-software-engineering`](https://github.com/cesarcastrocuba/handbook-ai-software-engineering)), `v1.0.0` each on HandbookForge `0.46.0`, listed as the series "AI trilogy" (change `0183`); Data Governance ([`handbook-data-governance`](https://github.com/cesarcastrocuba/handbook-data-governance)), Data Architecture ([`handbook-data-architecture`](https://github.com/cesarcastrocuba/handbook-data-architecture)) and Data Engineering ([`handbook-data-engineering`](https://github.com/cesarcastrocuba/handbook-data-engineering)), `v1.0.0` each on HandbookForge `0.51.1`, listed as the series "Data trilogy" (change `0186`); Enterprise Cloud Strategy ([`handbook-enterprise-cloud-strategy`](https://github.com/cesarcastrocuba/handbook-enterprise-cloud-strategy)), `v1.0.1`, Cloud and Network Architecture ([`handbook-cloud-network-architecture`](https://github.com/cesarcastrocuba/handbook-cloud-network-architecture), `v1.0.1`) and Infrastructure Engineering ([`handbook-infrastructure-engineering`](https://github.com/cesarcastrocuba/handbook-infrastructure-engineering), `v1.0.1`), on HandbookForge `0.53.0`, listed as the series "Cloud trilogy" (changes `0193` and `0196`). Current versions are in the catalog. History of the Solutions Architecture import: change records `0043` onwards and the book's `PROJECT_STATUS.md` |
| Sample repository | `handbook-sample-01` is HandbookForge's example (its Examples page) and left this catalog (`HUB-DEC-066`); its status lives in that repository |
| Toolkit | Installed, not developed here: HandbookForge `0.42.0` pinned in [`requirements.txt`](requirements.txt) (change `0181`). Toolkit `0.23.1` (tag `toolkit-v0.23.1`) was the last release from this repository; the `toolkit-v*` tags stay for earlier book pins |
| Template | Developed and released in HandbookForge (`template-v1.26.2`, pinning HandbookForge `0.35.0` and CoreForge `0.19.0`); `template-v1.16.0` was the last template prepared here |
| CI | `ci` (fast checks, portal preview), `catalog-update` and `portal-pages` on HandbookForge `0.42.0` and CoreForge `0.23.0` workflows; the CoreForge hygiene and code tiers block merges. Run evidence is in each pull request |
| Standard profile | `1.0.0`, **Approved** 2026-11-06; `0.2.0` remains resolvable |
| Licensing | CC BY-SA 4.0 content, MIT code. Bundled third-party render resources reviewed and replaced where in doubt (`HUB-DEC-020`). The web fonts are renamed OFL subsets, published with their `OFL.txt` notices. The published sample names Franz César Castro Cuba and includes a third-party notices page (`HUB-DEC-023`) |
| Catalog | `schema_version` `1.4`: fifteen approved releases in five series, "Architecture trilogy", "Security trilogy", "AI trilogy", "Data trilogy" and "Cloud trilogy" (changes `0167`, `0174`, `0183`, `0186`, `0193` and `0196`), and fifteen worked-case sites (changes `0175`, `0184`, `0185`, `0186`, `0193` and `0196`); the versions are in [`catalog/catalog.json`](catalog/catalog.json) |
| Publication | Reading sites live for the nine listed books, each serving the edition that [`catalog/catalog.json`](catalog/catalog.json) lists under `reading_url` |
| Portal | Live at https://cesarcastrocuba.github.io/handbooks-hub/, built by HandbookForge's `portal` with the DesignForge look (`designforge.quarto`) and the common header with the Forge Platform link; cards show the series line, the worked-cases link and each book's card and chapter summaries under `context/` (change `0168`). The guides moved to the HandbookForge site; their old URLs redirect there |
| Migration of existing handbook | Approved as a new repository, not an in-place migration (`HUB-DEC-043`, supersedes the deferral of `HUB-DEC-012`) |

## Next actions

**HandbookForge split (`HUB-DEC-066`, change `0163`).** Done in the hub by change `0164`: the hub pins
HandbookForge `0.25.0`, keeps `scripts/update_catalog.py` and its own tests, and no longer carries
`tools/`, `profiles/` or `template/`; the moved documents are short notes. Template `1.17.0`
(`template-v1.17.0`) and the four books pin HandbookForge, and the sample handbook, released at
`v0.7.0` as HandbookForge's example, leaves the catalog by change `0165`; the library lists the three
architecture handbooks. Its published editions stay downloadable from its releases.

Phase 6 (`HUB-DEC-043`, `HUB-DEC-044`) is complete. Stages 0 to 3 are done: the inventory (change `0048`), the
book repository (book PR 1), the import of all 33 manuscript files and 121 figures of `v3.0.0` with a
parity check per slice (book PRs 2–4 and 6–8), the book's own generators and checks (book PRs 9 and
11), and every platform gap: profile `1.1.0` (`0050`), numbering parity (`0051`), cross-reference links
(`0052`), glossary pointers and the analytic Index (`0053`), lossless size (`0055`) and book-owned
release assets (`0057`). The generated Index equals v3.0.0's (529 rows, 3,497 locations). The Owner's review of the
0.13.0 previews is fixed by changes `0060`–`0063` (toolkit 0.14.0) and book PR 13.

Release round 3 is done: the Owner checked the three CI-built DOCX in desktop Word (figures after
change `0066`) and approved the tags `toolkit-v0.14.0`, `template-v1.9.0` and the book's
`v3.1.0-rc.1`; then checked the final DOCX and approved `v3.1.0` (2026-11-18). Toolkit 0.12.0/0.13.0
and templates 1.7.0/1.8.0 are never tagged. Stage 4 is done: `v3.1.0` is released, listed and served.

Owner review of the deployed `v3.1.0` (2026-11-18): raster figures still showed a white box on the web, and the dark theme moved
the page down. Change `0071` fixes both (light figures blend with the canvas, dark figures are inverted, one navbar size),
released as toolkit 0.14.1, template 1.9.1 and the book's `v3.1.1` after the Owner's review and approval (2026-11-19).
Change `0072` adds the authors to the catalog and the portal.

The book adds Chapter 9, *Platform Architecture*, and renumbers the chapters after it (book PR 19,
2026-11-20); the Owner chose `4.0.0` for that edition (book PR 20). The Owner's desktop Word review of
the 4.0.0 preview found unlinked references after another reference (change `0075`), headings and
introductions left at the foot of a page because Word does not keep them with Quarto's float layout
tables (change `0076`), and tables directly followed by figures (book PR 21). Toolkit 0.14.2 and
template 1.9.2 carry the fixes; the book pins 0.14.2 (book PR 22). After the Owner's Word check and
approval, `toolkit-v0.14.2`, `template-v1.9.2` and the book's `v4.0.0` are published, listed (PR 125)
and served (2026-11-20).

The Owner's review of the table of contents (2026-11-20) reorders the book for edition `5.0.0`
(book DEC-024): Documentation, Evaluation and the artifacts chapter follow Governance, AI precedes
the frameworks reference chapter, sections move in three chapters, two principles merge, the
platform section of the infrastructure chapter moves to the platform chapter, and Appendices G and J
swap. The book renumbers with its own positional tool, `scripts/renumber.py` (book PRs 24–28, merged).
No hub change is needed. After the Owner's desktop Word check of the `edition-preview` DOCX of PR 127
and approval, the book's `v5.0.0` is published, listed (PR 128) and served (2026-11-20).

A second Owner review (2026-11-21), backed by a dependency analysis of the whole book, prepares
edition `6.0.0` (book DEC-025). Architecture Frameworks, Methods and Standards
moves to Chapter 8 and closes the practice chapters; Platform Architecture moves to Chapter 17, after
the security, operation and testing chapters it builds on; Evolution and Economics (18) and AI (19)
close the book. The Conclusions are expanded, and an editorial audit corrects six sections, including
a burn-rate value. The changes landed in book PRs 31 (structure), 33 (content), 32 (edition) and 34
(corrections), and need no hub change.

The Owner's review of the 6.0.0 preview (2026-11-23) changed the print layout: a pitfall and its
decision may land on different pages, no callout box is split, and figures stay in place in Word
and PDF, shrinking only (change `0081`, toolkit 0.15.0). The Owner then chose one typeface, Inter,
in every format, embedded in Word, with the PDF body at 9.5 pt (change `0083`, `HUB-DEC-045`,
toolkit 0.16.0). After the Owner's desktop Word check of the PR 140 DOCX and approval of
`toolkit-v0.16.0` and `v6.0.0`, the book pins 0.16.0 (book PR 40) and `v6.0.0` is published, listed
(PR 144) and served (2026-11-27). For that night only the Owner let the implementer merge each pull
request after a different agent's approval and green CI.

Round of 2026-11-27/28: toolkit 0.16.1 (GitHub stars with a build-time count, portal guide pages,
phone button rows, covers that open the reading site; issues 141 and 138) and 0.16.2 (no word split
inside a Word table cell, change `0090`, found by the Owner in the sample preview; the catalog extras
link, issue 142) are tagged; templates 1.10.0 and 1.10.1 are published; the sample's `v0.6.0` and the
Solutions Architecture Handbook's corrective `v6.0.1` (42 to 0 split table words) are released,
listed and served after the Owner's desktop Word check and approval.
On 2026-11-28 the Owner accepted the round ("visto bueno a todo"): the rewritten portal guide pages
(how it works, create, publishing, contribute) and toolkit 0.16.2 in place of the 0.16.0 first
planned for the template and the sample (0.16.1 approved on 2026-11-27, 0.16.2 the same day after the
table word-split fix).

Open follow-ups, none blocking:

1. The `0100` record corrections (issue 168) and the `0097` table-wrapper focus stops and keyboard
   consistency (issue 169).
2. Optional: a hash cache for the print-figure transparency step (change `0066`, about 186 s for
   121 figures).

## Blockers and open owner decisions

- Owner action for `HUB-DEC-066`: protect HandbookForge's `main` as in the hub (the repository exists
  and its Pages source is GitHub Actions since 2026-12-10).
- Every tag of the new book needs the Owner's approval, and every DOCX change the Owner's desktop
  Word check.
