# 0195: Library records for the AI Systems Architecture Handbook

## Change

The *AI Systems Architecture Handbook* (key `AIS`) is systematized with the shared library
(HF-DEC-022, phase 5 of the library plan): its references, further reading, glossary, standards and
laws cited in prose, and the products of its dated market tables now point at shared records.
Keys sorted; nothing removed.

| File | Added | Changed | Notes |
| --- | --- | --- | --- |
| `library/sources.yaml` | 179 sources | 16 | Existing records reused (AIG and Cloud keys); changes add the label or alias the book uses, such as "ISO/IEC 25059" and "Web Content Accessibility Guidelines" |
| `library/terms.yaml` | 153 terms | 15 | 140 terms defined by AIS (source `book:AIS:N.M`); shared terms get the AIS wording in `book_definitions` |
| `library/products.yaml` | 95 products | 2 | Every product of the book's "Market examples (as of December 2026)" tables. No `reviewed` date: not checked one by one against each product's site |

Dictionary fields: each of the 140 AIS terms has an `example` taken from its defining section (source
`book:AIS:N.M`), a `note`, and `not_confused_with` or `broader` where the book draws the line. They
carry `reviewed: 2026-12-29` because each was written against that defining section during the
review of all 23 chapters. Five shared terms without fields (drift, error budget, latency budget,
model card, token) get `not_confused_with` links to the new AIS terms. The library now has 180 terms
with an example, out of 487.

`_typos.toml` allows `methode`, from the German title of a data protection guidance on RAG.

## Evidence

- `make check` (Python 3.14 venv with HandbookForge 0.53.0): 96 tests OK; `verify`: 3 checks, 0 problems.
- `explore.term_problems` on all records: 0 problems.
- `python -m docsite build`: 744 files; `python -m docsite check`: 0 problems.
- `typos library _typos.toml`: no errors.
- The book locks against this branch (`handbookforge library lock --hub ../handbooks-hub/library`);
  `library check` reports 0 errors and 0 warnings and `handbookforge check` reports OK.

## Known gaps

- Product records carry no review date; Strands Agents' licence was not checked.
- 307 terms of other books still have no dictionary fields; they get them as each book is reviewed.
