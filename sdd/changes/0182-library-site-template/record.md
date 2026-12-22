# Change 0182 — The library site on the common template of the forge sites

Status: **Approved** (Owner card 2026-12-22 18:01Z, "Sí, migra con este mapa", site plan F5b;
HandbookForge 0.44.0 release approved 18:02Z, "Sí, publica 0.44.0"). Decision `HUB-DEC-069`.
Implementer: Claude (project thread). Reviewer: see the pull request.

## What changes

- `docsite/` builds the library site (`python -m docsite fetch-project|build|check|context`, then
  `quarto render _docsite`): 37 pages in Library, Get started, Guides, Reference and Project, from the
  catalog, `docs/`, `requirements.txt` and the repository's facts.
- New pages under `docs/get-started/`: what the hub is, how a book is listed, request a listing,
  read and verify a download, questions and answers. `docs/portal.md` describes the new site;
  `docs/catalog-contract.md` its behaviour.
- `portal-pages` and `ci` (`portal-preview`) build with `docsite`; the online catalog verification
  still runs first, and `python -m docsite context` writes each book's card and chapter summaries
  and lists them in `llms.txt`. The site rebuilds on pushes that change its sources and every six
  hours; the star counts (`HANDBOOK_STARS`) are no longer read.
- `requirements.txt` pins HandbookForge `0.44.0` (CoreForge `0.25.1`, DesignForge `0.16.2`).
- The old guide addresses redirect to the HandbookForge site, `design.html` to DesignForge's Look.

## Effect on readers

- The library gains a page per series and per book, Get started, Guides, Reference and Project.
- The category, author, search and sort controls of the old library page go; the site search
  covers the text of every page.

## Evidence

In the pull request: the commands run, the CI results and the screenshots.
