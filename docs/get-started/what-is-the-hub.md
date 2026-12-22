# What is the Handbook Hub

The Handbook Hub is the library of open technical handbooks built with
[HandbookForge](https://cesarcastrocuba.github.io/handbookforge/). It lists approved releases; it
does not hold any book's text.

## What it gives a reader

- **One shelf** with every listed handbook, grouped by series, each with its latest release.
- **A page per book** with its reading site, every edition of the release (PDF, Word, EPUB, HTML,
  Markdown, sources), the manifest and the checksums, and its worked-case site when it has one.
- **Verified links.** Before every deployment the hub checks each listed release online: the tag,
  the manifest, the checksums and the bytes of every linked file.
- **Context for AI tools.** `llms.txt` lists every book, with each book's card and chapter
  summaries under `context/`.

## What it does not do

- It never hosts or copies a book's manuscript or its downloads: each book repository owns its
  sources, its reading site and its releases.
- It does not build books. Authors use HandbookForge and its template.
- It lists approved releases only: never a branch, a draft or an unverified build.

## How it fits

| Part | Owner | Where |
| --- | --- | --- |
| A book's manuscript, reading site and releases | The book's repository | Each book |
| The toolkit, standard profile and template | HandbookForge | [HandbookForge site](https://cesarcastrocuba.github.io/handbookforge/) |
| The catalog of approved releases, this site and listing requests | Handbook Hub | This repository |

The [catalog contract](../catalog-contract.md) says what an entry holds and which rules it must
meet; [how a book is listed](how-a-book-is-listed.md) walks through the steps.
