# 0190: Dictionary fields of the shared terms

## Change

Each term record in `library/terms.yaml` can now carry the fields of a dictionary entry, and the
term page and the dictionary index are generated from them:

| Field | Meaning | Filled for |
| --- | --- | --- |
| `areas` | Subject areas, keys of the new `library/areas.yaml` (seven areas; an area is set by what the term means, not by the book that defines it) | all 139 terms |
| `full_name`, `abbreviation`, `synonyms` | Other names; the dictionary index lists each one, pointing to the same page | 17 acronyms, 2 abbreviations |
| `example` (`text`, `source`) | `source` is `book:KEY:N.M` (a sentence quoted from that section) or `dictionary` (written for the dictionary) | 40 most-used terms (34 from the book, 6 written for the dictionary) |
| `note`, `not_confused_with` | What the term is not, with links | 40 most-used terms |
| `broader` | More general terms; narrower terms are derived | 9 of the 40 |
| `reviewed` | Date the entry was checked against its defining section | the 40, checked on 2026-12-28 |

These fields appear only on the library's own pages, so they are quiet: a change to them puts no book
section on the review list (`explore.QUIET`). `explore.term_problems` checks them (lists, known keys
and areas, example sources, dates); `tests/test_explore.py` runs it on the real records.

The dictionary page adds a folded list per area; an area with no terms is left out.

## Evidence

- `python -m pytest -q tests`: 93 passed, 80 subtests passed.
- `ruff check --select E4,E7,E9,F scripts tests docsite`: clean.
- `python -m docsite build` then `python -m docsite check`: 0 problems.
- Book examples were checked word for word against the Enterprise AI Governance manuscript (markup removed).
- Screenshots: term page "Agent" (desktop and phone), dictionary by area.
- The Dictionary, Standards and laws and References pages say which handbooks the records come from so
  far (read from the books' data); their breadcrumb is Home / Explore / list, like the entries; the
  entry added under its list in the left menu is not counted by the read counter (Explore shows 0/5 on
  both pages, checked in a browser).

## Known gaps

- The other 99 terms have no example, note or broader term yet.
- HandbookForge's `library status` compares every field, so a book's own status lists the new fields
  until HandbookForge learns the same quiet fields (follow-up in HandbookForge).
- "In context" (a sentence from a section that uses the term) is not generated: the book data read
  by the site holds section places, not their text.
- Standards and laws do not carry areas yet.

## Menu order

The site's sections now follow the order of the other forge sites: Get started, Library, Explore,
Guides, Reference, Project (then Forges and Source). The top bar, the left menu and the phone menu
take it from `sections()`; each section's colour follows its position, as on the other sites.
`docs/portal.md` lists the sections in the same order.
