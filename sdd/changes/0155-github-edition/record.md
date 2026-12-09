# Change 0155 — The GitHub edition: read a book on github.com

Implementer: Claude (project thread). Reviewer: the Owner or an independent agent, on the pull request.
Owner request 2026-12-09: make the books, the hub, the template and the DocForge repositories
readable as Markdown directly on GitHub; the Owner approved the proposal ("Opción A") the same day.

## Problem

GitHub does not render `.qmd`: a reader who opens a book repository sees Quarto source, with
`:::` callouts and `{#sec-…}` attributes as text. The Markdown payload `book.md` is one file with
figures as captions only, and it is a release asset, not something to browse.

## Change

- New `tools/src/handbook_toolkit/github_edition.py` and `build-book --github-edition DIR`. The
  build marks each staged entry, renders the marked and anchored sources once more with Quarto's
  gfm writer and writes, outside the seven payloads:
  - one `.md` per manuscript file at its source path, with Previous, Contents and Next links;
  - the figures the pages use, at their source paths, as images with their captions;
  - callouts as GitHub alerts (from Quarto's gfm writer);
  - an `<a id>` anchor for every heading, figure and table identifier, with cross-references
    rewritten to the file that holds the anchor;
  - links to a toolkit book's reading-site pages rewritten to that book's GitHub edition on its
    `read` branch;
  - a `README.md` with the Document Control fields, the commit and the contents.
- `template/book/.github/workflows/release.yml`: when the pinned toolkit offers
  `--github-edition`, a final release (not `-rc.N`) replaces the `read` branch with one generated
  commit. An older pin builds and releases as before.
- `template/book/README.md`, `docs/publication-build.md` and `docs/codebase-guide.md` describe it.
- `tools/tests/test_github_edition.py`: 12 tests.

## Commands and results

| Command | Result |
| --- | --- |
| `build-book --preview --no-optimize --version 1.0.0-preview --github-edition …` on Software Architecture `9bef774` (Quarto 1.11.9, no qpdf in the container) | OK: seven payloads and the GitHub edition |
| The same staging and gfm render, through a script, on Solutions Architecture `f0b8896`, Software Architecture `9bef774` and Enterprise Architecture `0ec2dd5` | 35, 39 and 36 pages; 131, 148 and 131 figures |
| Link check of the three editions (every relative link to an existing file and `<a id>`) | 2,999, 2,619 and 1,846 links, 0 broken |
| Cross-book check (every `blob/read/…#anchor` link to the other two editions) | 349 links, 0 broken |
| `unittest` on `test_github_edition`, `test_cli`, `test_export_template`, `test_docs_commands`, `test_doc_currency`, `test_repository` | OK |
| `test_template` | 2 failures, both "qpdf 11 or later is required": the container has no qpdf; CI installs it |
| `make test` | not run here; CI is the gate |

## Release and follow-up

- Toolkit `0.23.0` and template `1.16.0` releases, then each book pins them and releases a patch
  edition; the release creates its `read` branch. Each step needs the Owner's approval.
- Each book's README links its `read` branch; the hub README and portal link every book's edition.
- Not checked: a book with glossary pointers and the analytic Index switched on (none of the three
  architecture books uses them). The `read` branch keeps no history: each final release replaces it.
