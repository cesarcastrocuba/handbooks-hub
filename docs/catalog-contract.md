# Catalog contract

The catalog is the only data source for the library site. It is deliberately small: it lists books and
their approved releases; it does not mirror manuscript content.

Machine-readable contract: [`catalog/catalog.json`](../catalog/catalog.json) and
[`catalog.schema.json`](https://github.com/cesarcastrocuba/handbookforge/blob/main/src/handbookforge/schemas/catalog.schema.json), shipped by the pinned HandbookForge release. Current state:
twelve approved books in four series: the architecture handbooks as "Architecture trilogy" (change
`0167`, `HUB-DEC-066`), the security handbooks as "Security trilogy" (change `0174`, `HUB-DEC-067`)
the AI handbooks as "AI trilogy" (change `0183`, `HUB-DEC-070`) and the data handbooks as "Data trilogy"
(change `0186`, `HUB-DEC-071`), and twelve published case sites (changes `0175`, `0184`, `0185` and `0186`,
`HUB-DEC-068`); see [`STATUS.md`](../STATUS.md).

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
contain `|`. The library site
shows them on each book's page, so they must be the names the book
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
moves a listed case site with `slug=tag` like a book. `xref lock` and the library site's worked cases
read companions from here.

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

A book may name the series it belongs to (HandbookForge `HF-DEC-005`). The library site shows a series'
books together, in position order, on one shelf and on the series' own page, and each card says the
book's place, such as "Book 2". Every book of a series uses the same `id` and `title`, and each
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
has: a release built before the Markdown edition existed has no `markdown` link. The book's page shows
one link per listed role and `llms.txt` links the Markdown edition when it is listed.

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
| Categories are unique controlled lowercase slugs | Stable grouping |
| `authors` lists one to ten unique, trimmed names (schema 1.2) | The book's page shows its real authors |
| A `series` has one title and unique positions (schema 1.3) | The library shows a series together and in order |
| `reading_url` is explicit HTTPS | Reading sites may use custom domains and cannot be inferred from release URLs |
| Optional `github_edition` is a `https://github.com/` URL, the book's `read` branch README (change `0161`) | The book's page links the Markdown edition GitHub renders; a book without one shows no link |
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
6. The owner merges; the library site rebuilds from the catalog.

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
example to its case. The library site reads the same entries and lists the cases on the book's page and on Worked
cases, so the library shows them without a new edition of the book. Every companion belongs to a
registered book and points to an `https://` site and repository (`tests/test_xref_registry.py`).

## Categories

Categories describe a book, not a taxonomy of every topic. Start with a small controlled set and
extend it only when a book cannot be described by the existing values:

`architecture`, `authoring`, `cloud`, `data`, `engineering`, `governance`, `publishing`, `security`.

The catalog schema enforces this vocabulary. The library site shows a book's categories on its page.

## Site behavior

- The [library site](portal.md) is static HTML generated from the catalog and deployed to Pages.
- The home shows one shelf per series; every book has its own page with its reading site, one link
  per edition listed under `assets`, the manifest, the checksums, the `extras` pair when present and
  its worked-case sites.
- Show the authors on the book's page.
- `llms.txt` lists every book for AI tools, with its Markdown edition when declared and its reading
  site otherwise.
- The site never proxies or hosts book downloads; it links to immutable release assets.
- The deployment workflow runs online release, tag, hash and reading-site verification before it
  builds the site. Offline generation alone does not establish those external facts.

## Non-goals

- Full-text search inside books.
- Hosting canonical manuscript content in the hub.
- Automatic ingestion from a branch or a pull request.
- Ratings, comments or user accounts.
