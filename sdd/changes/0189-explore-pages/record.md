# Change 0189 — Explore: dictionary, standards and laws, references, review status and numbers

Status: **Approved** (Owner, 2026-12-28: phase 3a of the shared-library plan, "Si a ambos"; the pages
are shown to the Owner as a preview before they are published). Decision HandbookForge `HF-DEC-022`.
Implementer: Claude (project thread). Reviewer: see the pull request.
Branch `feat/explore-pages` from `feat/shared-library` (change 0188).

## Change

- `docsite/explore.py` and the Explore menu: an overview with the library in numbers, a Dictionary
  (a page per term: its definition, the section that defines it, the glossaries that list it, the
  sections that use it), Standards and laws (a page per standard, framework, law, guideline or
  specification, with every citing section), References (the whole bibliography, filterable by type)
  and Review status (per book: edition, date of the shared records it was built with, records used,
  records changed since). The maintainers' list of sections to review is in Project.
- Each book's library page adds *In numbers* (chapters, sections, figures, tables, words, worked
  cases, chapter videos); the home page adds the library's totals.
- `python -m docsite fetch-books` reads each catalog book's release source (`book-source.zip`), the
  case sites' `cases-index.json` and the books' `library.lock.json` and `media.lock.json` into
  `_docsite/explore-books.json`; `ci` and `portal-pages` run it before `build`. `--ref SLUG=REF` reads
  a Git ref instead, for a preview only.
- `requirements.txt` pins HandbookForge v0.53.0 (its `library` module is read).
- `docs/portal.md`: the Explore section and the new step.
- `tests/test_xref_registry.py`: HandbookForge 0.53.0 brings CoreForge v0.25.3, whose registry lists
  the AI and data case sites too; the test now checks that every companion belongs to a registered
  book instead of naming three.
- A term or standard page opens Explore in the left menu, marks its list and shows itself under it;
  its breadcrumb is Home / Explore / list / entry (`explore.apply_detail_chrome`, after the
  template's chrome).
- `library/sources.yaml`: the official address of 27 standards, laws and guidelines (EU acts by
  their ELI address on EUR-Lex; ISO, ETSI, EDPB, Commission, OMG, NIST and W3C pages checked on 2026-12-28). A
  change to `url`, `reviewed` or `accessed` leaves no section to review.
- A term page lists the sections whose prose names the term (chapters and appendices, generated lists
  left out), the worked cases that develop one of those sections (from `cases-index.json`), the
  sources the book cites where it defines the term, and related terms (named in its definition, or
  naming it in theirs). A block with nothing true to show is left out.
- Videos and audio are counted from the `media.lock.json` of the listed release, wherever its files
  are kept (the security books' 1.13.1 lists files attached to 1.13.0; 1.13.0 had no lock).

## Evidence

- `python -m pytest tests`: 87 passed. `ruff check --select E4,E7,E9,F scripts tests docsite`: clean.
- `python -m docsite fetch-books --ref enterprise-ai-governance-handbook=main`, `build`, `check`
  (0 problems) and `quarto render _docsite` (Quarto 1.11.9): 261 pages; screenshots in the pull request.

## Known gaps

- Only the Enterprise AI Governance Handbook uses the shared records, from its edition 1.8.0; the
  other books show their numbers and join at their next edition.
- Counts are mechanical: sections are numbered headings of chapters and appendices, tables every
  Markdown table outside the generated lists, words a plain count of the manuscript text.
- Tools, patterns, the library map, media and the figures gallery are phase 3b.
