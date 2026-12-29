# 0203: Library records for the Enterprise Architecture Handbook

## Change

The *Enterprise Architecture Handbook* (key `EA`) is systematized with the shared library
(HF-DEC-022, phase 5). Built on top of change 0202. Nothing removed.

| File | Added | Changed | Notes |
| --- | --- | --- | --- |
| `library/sources.yaml` | 40 sources | 0 | 93 of the book's 133 references reuse existing records (among them the TOGAF series guides, ArchiMate 3.2, ISO/IEC/IEEE 42010, COBIT 2019, ITIL 4, the AI Act, DORA, CSRD, NIST CSF 2.0, *Team Topologies* and *Enterprise Architecture as Strategy*). Reference lines that named several works were split into one item per work before conversion (COBIT, PMBOK 7th and 8th editions, the industry reference models, ArchiMate 3.2 and 4, the TOGAF guides, BPMN and DMN, the provider adoption frameworks and sovereign cloud documentation). New standards and frameworks carry short keys and labels (`togaf-10-fundamental-content`, `togaf-10-series-guides`, `archimate-4`, `iso-iec-ieee-42020`, `iso-iec-ieee-42030`, `peoplecert-2026-itil-5`, `pmi-2025-pmbok-guide-8`, `it4it-3-0-1`, `dodaf-2-02`, `eu-regulation-2024-1781`, `eu-regulation-2023-1542`). SAFe is recorded at its current version, AI-Native SAFe (August 2026) |
| `library/terms.yaml` | 71 terms | 50 | 71 terms defined by EA (source `book:EA:N.M`). 50 EA glossary terms are the same concepts as existing records (for example `adm`, `archimate`, `business-capability`, `design-authority`, `ai-act`, `mdm`, `cobit-acronym`, `togaf-acronym`, `strangler-fig`, `architecture-roadmap`): one record each, with the EA wording in `book_definitions`. Short EA names that are ambiguous elsewhere get qualified keys: `architecture-bridge` (Bridge), `business-driver` (Driver), `architecture-dispensation` (Dispensation), `application-rationalization` (Rationalization), `capability-heat-map` (Heat map), `time-model` (TIME) |
| `library/products.yaml` | 10 products | 1 | Products of the dated market tables of chapters 5 and 14 (enterprise architecture management and modelling tools, sovereign cloud offerings). `ionos-cloud` gains the alias `IONOS` |

Dictionary fields: each of the 71 EA terms has a note and, for 48 of them, an `example` from the
book (source `book:EA:N.M`, checked against that section; `reviewed: 2026-12-29`), with
`not_confused_with` where the book draws the line (`architecture-board` against `design-authority`,
`baseline-architecture` against `target-architecture`). The library now has 713 terms with an
example, out of 1,621.

## Evidence

- `make check PYTHON=/tmp/hfv314/bin/python` (Python 3.14, HandbookForge 0.53.0): OK; verify 3 checks, 0 problems.
- `typos library _typos.toml`: no errors.
- `explore.term_problems` on all records: 0 problems.
- The book locks against this branch (133 sources, 121 terms, 18 products); `library check` and
  `make check` report 0 errors and 0 warnings.

## Known gaps

- Product records carry no review date; vendor URLs were not fetched from this environment. The
  licence of Archi was not read from its repository (not reachable from this environment).
