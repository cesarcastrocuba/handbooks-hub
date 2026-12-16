# Catalog contract

The catalog is the only data source for the hub portal. It is deliberately small: it lists books and
their approved releases; it does not mirror manuscript content.

Machine-readable contract: [`catalog/catalog.json`](../catalog/catalog.json) and
[`catalog.schema.json`](https://github.com/cesarcastrocuba/handbookforge/blob/main/src/handbookforge/schemas/catalog.schema.json), shipped by the pinned HandbookForge release. Current state:
six approved books in two series: the architecture handbooks as "Architecture trilogy" (change
`0167`, `HUB-DEC-066`) and the security handbooks as "Security trilogy" (change `0174`,
`HUB-DEC-067`), and four published case sites (change `0175`, `HUB-DEC-068`); see
[`STATUS.md`](../STATUS.md).

## Entry model

```json
{
  "schema_version": "1.4",
  "books": [
    {
      "id": "handbook-authoring-and-publishing",
      "slug": "handbook-authoring-and-publishing",
      "title": "Handbook Authoring and Publishing",
      "authors": ["Franz César Castro Cuba"],
      "summary": "A practical guide to writing, reviewing and publishing a handbook.",
      "categories": ["authoring", "publishing"],
      "status": "published",
      "reading_url": "https://OWNER.github.io/REPO/",
      "latest_release": {
        "version": "1.0.0",
        "tag": "v1.0.0",
        "url": "https://github.com/OWNER/REPO/releases/tag/v1.0.0",
        "published_at": "2026-12-01",
        "manifest_url": "https://github.com/OWNER/REPO/releases/download/v1.0.0/publication-manifest.json",
        "checksums_url": "https://github.com/OWNER/REPO/releases/download/v1.0.0/SHA256SUMS.txt"
      }
    }
  ]
}
```

The example is illustrative and is not listed in the catalog.

### Authors (schema 1.2)

`authors` is a required array of one to ten unique, non-empty, trimmed author names; a name cannot
contain `|`, which the portal uses as its filter separator. The catalog
shows them on each card and cover and offers an Author filter, so they must be the names the book
states: `catalog_verification` reads `publishing/metadata.yaml` from the release's
`book-source.zip` and fails when its `author` (a string or a list of strings) differs from the
catalog entry. Schema `1.1` documents without `authors` remain valid; `1.2` requires the field.

```json
"authors": ["Franz César Castro Cuba", "Second Author"]
```

### Case sites (schema 1.4)

The catalog also lists the published DocForge case sites (HandbookForge `HF-DEC-009`, hub
`HUB-DEC-068`), so it is the one source of what is published. Each entry names the book it
accompanies (`companion_of`, a listed book's slug), its reading site (`site_url`, ending in `/`),
its repository and its latest immutable release; entries are sorted by slug. `catalog-update`
moves a listed case site with `slug=tag` like a book. `xref lock` and the portal's "Worked cases"
links read companions from here.

```json
"case_sites": [{"slug": "docforge-software-architecture", "title": "Software architecture cases",
  "companion_of": "software-architecture-handbook",
  "site_url": "https://cesarcastrocuba.github.io/docforge-software-architecture/",
  "repository": "https://github.com/cesarcastrocuba/docforge-software-architecture",
  "status": "published",
  "latest_release": {"version": "1.0.6", "tag": "v1.0.6", "published_at": "2026-12-16",
    "url": "https://github.com/cesarcastrocuba/docforge-software-architecture/releases/tag/v1.0.6"}}]
```

### Series (schema 1.3)

A book may name the series it belongs to (HandbookForge `HF-DEC-005`). The portal shows a series'
books together, in position order, and each card says the series and the book's place, such as
"Architecture trilogy · Book 2 of 3". Every book of a series uses the same `id` and `title`, and each
position is used once. Schema `1.2` documents stay valid; a series requires `1.3`, which still
requires `authors`.

```json
"series": {"id": "architecture", "title": "Architecture trilogy", "position": 2}
```

### Direct download links (schema 1.1)

`latest_release` may carry an optional `assets` object that maps an artifact role to the direct URL
of that edition. It requires `schema_version` `"1.1"`; a `1.0` catalog without `assets` stays valid.

```json
"assets": {
  "pdf": "https://github.com/OWNER/REPO/releases/download/v1.0.0/book.pdf",
  "html": "https://github.com/OWNER/REPO/releases/download/v1.0.0/book-html.zip",
  "docx": "https://github.com/OWNER/REPO/releases/download/v1.0.0/book.docx",
  "markdown": "https://github.com/OWNER/REPO/releases/download/v1.0.0/book.md",
  "source": "https://github.com/OWNER/REPO/releases/download/v1.0.0/book-source.zip"
}
```

Roles are `pdf`, `html`, `docx`, `markdown` and `source`. A release lists only the editions it
has: a release built before the Markdown edition existed has no `markdown` link. The portal shows
one button per listed role and `llms.txt` links the Markdown edition when it is listed.

### Optional extras (backward-compatible)

A release may publish the optional book-owned extras pair, `book-extras.zip` and
`EXTRAS-SHA256SUMS.txt`. When it does, `latest_release` may carry an optional `extras` object with
the two release download URLs. The field is optional and backward-compatible: an entry without it
stays valid, and catalog documents at any supported `schema_version` may use it. Extras never
appear in `assets`; the asset roles are the fixed publication payloads.

```json
"extras": {
  "archive": "https://github.com/OWNER/REPO/releases/download/v1.0.0/book-extras.zip",
  "checksums_url": "https://github.com/OWNER/REPO/releases/download/v1.0.0/EXTRAS-SHA256SUMS.txt"
}
```

`catalog.py` checks that both URLs are the release's own canonical files. Online verification checks
the same URLs, runs the existing extras checksum and archive checks, and fails when an entry lists
`extras` but the release has no pair. A release with the pair and an entry without `extras` passes,
so older catalog entries stay valid until they are updated.

## Required invariants

The toolkit enforces these deterministically:

| Invariant | Reason |
| --- | --- |
| `id` and `slug` are unique and match `^[a-z][a-z0-9-]{1,63}$` | Stable URLs and joins |
| `status` is `published` or `archived` | No drafts in the public catalog |
| `latest_release.version` is exact semver `MAJOR.MINOR.PATCH` | Immutable, comparable releases |
| `tag` is exactly `v` + `version` | One naming rule across books |
| Release, manifest and checksums URLs are HTTPS and share the same tag | No mutable or mixed-release links |
| `published_at` is an ISO date (`YYYY-MM-DD`) | Deterministic rendering |
| Categories are unique controlled lowercase slugs | Stable portal grouping |
| `authors` lists one to ten unique, trimmed names (schema 1.2) | The card, the cover and the Author filter show the book's real authors |
| A `series` has one title and unique positions (schema 1.3) | The library shows a series together and in order |
| `reading_url` is explicit HTTPS | Reading sites may use custom domains and cannot be inferred from release URLs |
| Optional `github_edition` is a `https://github.com/` URL, the book's `read` branch README (change `0161`) | The card links the Markdown edition GitHub renders; a book without one shows no link |
| Each `assets` URL is the canonical file of its role under the same release as `manifest_url` | No link to another release, host or file |
| Online verification: each `assets` URL is an artifact of the release manifest with the same role | The link downloads verified bytes |
| Each `extras` URL is the release's own `book-extras.zip` or `EXTRAS-SHA256SUMS.txt` | Extras belong to the same immutable release |
| Online verification: an entry with `extras` requires the release's extras pair and its checksum and archive checks pass | The extras link downloads verified bytes |
| The JSON document is valid against the catalog schema | One validated interface |

A catalog entry is rejected if it points to a branch, a pull request, a draft release or a build
artifact that is not attached to the release.

## Update flow

1. The book owner approves a release and the book publishes the artifact set.
2. The book release is verified: tag, manifest, checksums and artifact hashes.
3. A hub change updates `catalog/catalog.json` and the change record.
4. `handbookforge validate-catalog` and `handbookforge verify --full` pass.
5. An independent reviewer verifies the links and the release evidence.
6. The owner merges; the portal rebuilds from the catalog.

The catalog is append-mostly. Removing an entry is reserved for withdrawal (for example a licensing
or integrity defect) and must be recorded with the reason and the replacement version.

## Cross-book reference registry

[`catalog/xref-books.yaml`](../catalog/xref-books.yaml) maps the short key a book uses in a
cross-book reference, such as `{SA:5.1}`, to a book (`HF-DEC-003`). A listed book names its catalog
slug, and `handbookforge xref lock` reads the section index from that entry's latest release source
bundle. A book that is not listed yet names its repository, a ref and its reading site instead. A
key is never reused or renamed once a book cites it, and every catalog entry that other books may
cite has exactly one key (`tests/test_xref_registry.py`). The format and the commands are described
in HandbookForge's
[cross-book references guide](https://github.com/cesarcastrocuba/handbookforge/blob/main/docs/cross-book-references.md).

Each book's worked-case sites built with DocForge (`HF-DEC-007`, changes `0169` and `0170`) come
from CoreForge's repository registry: a case site names its book with `companion_of`, and
HandbookForge reads the registry shipped with its pinned CoreForge, matching the book by its slug.
The book registry lists them only to override that (`companions`: a title, the site and its
repository). Each site's release publishes
`cases-index.json`; a book's `xref lock` reads the latest one, and its next edition links every worked
example to its case. The portal reads the same entries and gives the book's card a **Worked cases**
link, so the library shows the cases without a new edition of the book. Every companion belongs to a
registered book and points to an `https://` site and repository (`tests/test_xref_registry.py`).

## Categories

Categories are portal facets, not a taxonomy of every topic. Start with a small controlled set and
extend it only when a book cannot be described by the existing values:

`architecture`, `authoring`, `cloud`, `data`, `engineering`, `governance`, `publishing`, `security`.

The catalog schema enforces this vocabulary. The portal exposes filters only for populated
categories; empty categories are explicitly marked as planned facets.

## Portal behavior

- One card per book: a generated cover, title, summary, categories, latest version, links to the
  reading site and release downloads, one button per edition listed under `assets`, and an
  `Extras` button plus `Extras checksums` link when `extras` is present.
- Show the authors under each cover and in the card (`By …`), and the publisher and version on the
  generated cover (`Handbooks Hub · v…`).
- Filter by category; from six listed books also filter by author, sort by title or release date,
  and search the text of the cards and their author names in the browser (change `0136`).
- Static guide sections explain the platform, the author path, publishing and withdrawal.
- `llms.txt` is written next to `index.html` and lists every book for AI tools.
- The portal is static HTML generated from the catalog and deployed to Pages.
- The portal never proxies or hosts book downloads; it links to immutable release assets.
- Broken or missing release assets fail the portal build, not the reader's browser.
- The deployment workflow runs online release/tag/hash/reading-site verification before generating
  the static portal. Offline HTML generation alone does not establish those external facts.

## Non-goals

- Full-text search inside books.
- Hosting canonical manuscript content in the hub.
- Automatic ingestion from a branch or a pull request.
- Ratings, comments or user accounts.
