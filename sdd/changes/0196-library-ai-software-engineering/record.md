# 0196: Library records for the AI Software Engineering Handbook

## Change

The *AI Software Engineering Handbook* (key `AIE`) is systematized with the shared library
(HF-DEC-022, phase 5). Built on top of change 0195 (AI Systems Architecture). Keys sorted within
their sections; nothing removed except three AIE terms merged into existing records.

| File | Added | Changed | Notes |
| --- | --- | --- | --- |
| `library/sources.yaml` | 194 sources | 0 | 39 references reuse existing records, among them DORA reports, *Accelerate*, *Team Topologies*, SLSA, SPDX 3.0, MADR, the OWASP Top 10 lists and the METR paper (whose title the book had as "Long Software Tasks"; the record has the paper's title). New standards and specifications carry a label so prose can cite them |
| `library/terms.yaml` | 105 terms | 13 | 93 terms defined by AIE (source `book:AIE:N.M`). "Fitness function", "Judge" and "Shadow" are the same concepts as `architecture-fitness-function`, `model-judge` and `shadow-operation`: kept as one record each, with the AIE wording in `book_definitions` and the AIE name as a synonym |
| `library/products.yaml` | 72 products | 4 | Products of the book's dated market tables. Licences of open-source projects read from each repository's LICENSE file on 2026-12-29; aliases added to `openai-codex`, `anthropic-api`, `claude-code` and `microsoft-foundry-evaluations` |

Dictionary fields: each of the 96 AIE terms has a note and, for 79 of them, an `example` from the
book (source `book:AIE:N.M`, checked against that section; `reviewed: 2026-12-29`), with
`broader` and `not_confused_with` links where the book draws the line. Security-related terms
(sandbox, micro virtual machine, indirect prompt injection, package hallucination) also get the
security area. The library now has 259 terms with an example, out of 592.

## Evidence

- `make check PYTHON=/tmp/hfv314/bin/python` (Python 3.14, HandbookForge 0.53.0): 96 tests OK; verify 3 checks, 0 problems.
- `explore.term_problems` on all records: 0 problems.
- `python -m docsite build`: 864 files; `python -m docsite check`: 0 problems.
- `typos library _typos.toml`: no errors.
- The book locks against this branch (259 sources, 123 terms, 97 products); `library check` and
  `make check` report 0 errors and 0 warnings.

## Known gaps

- Product records carry no review date.
- The Thoughtworks Technology Radar record names volume 34; the book also cites volume 35.
