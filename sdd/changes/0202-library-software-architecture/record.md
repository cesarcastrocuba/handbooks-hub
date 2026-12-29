# 0202: Library records for the Software Architecture Handbook

## Change

The *Software Architecture Handbook* (key `SW`) is systematized with the shared library
(HF-DEC-022, phase 5). Built on top of change 0201. Nothing removed.

| File | Added | Changed | Notes |
| --- | --- | --- | --- |
| `library/sources.yaml` | 77 sources | 0 | 94 of the book's 171 references reuse existing records (among them the European Accessibility Act, the OWASP lists, ASVS, WCAG, RFC 9457, AsyncAPI, ISO/IEC 25010, *Team Topologies* and *Site Reliability Engineering*). New standards carry short keys and labels (`openapi-3-2`, `arazzo-1-1`); the dated market tables get one record per table (`market-*-sw`). Arazzo is recorded at its current version, 1.1.0 (May 2026), which adds AsyncAPI sources |
| `library/terms.yaml` | 182 terms | 78 | 182 terms defined by SW (source `book:SW:N.M`). 78 SW glossary terms are the same concepts as existing records (for example `adr-acronym`, `api-acronym`, `bff`, `c4`, `cd`, `transactional-outbox`, `hexagonal-architecture`, `quality-scenario`, `agent`): one record each, with the SW wording in `book_definitions`. Same names with a different meaning get their own records: `gateway-pattern` (Gateway), `software-pattern` (Pattern), `code-seam` (Seam); `test-driven-development` holds TDD |
| `library/products.yaml` | 44 products | 3 | Products of the dated market tables of chapters 13, 14, 15 and 24 (front-end frameworks and meta-frameworks, local-first building blocks, brokers and streaming platforms, durable execution engines, tracking tools). Three existing records gain the names the book uses as aliases (`amazon-kinesis`, `google-pub-sub`, `google-managed-kafka`). Realm is recorded as `archived`: MongoDB deprecated its device SDKs and ended Device Sync in September 2025 |

Dictionary fields: each of the 182 SW terms has a note and, for 115 of them, an `example` from the
book (source `book:SW:N.M`, checked against that section; `reviewed: 2026-12-29`), with
`not_confused_with` on 45 where the book draws the line (for example `domain-event` against
`integration-event`, `mock` against `stub` and `fake`, `choreography` against `orchestration`,
`timeout` against `deadline`, `gitflow` against `trunk-based-development`) and `broader` on the
SOLID principles, the test doubles and the subdomain kinds. The library now has 665 terms with an
example, out of 1,550.

## Evidence

- `make check PYTHON=/tmp/hfv314/bin/python` (Python 3.14, HandbookForge 0.53.0): OK; verify 3 checks, 0 problems.
- `explore.term_problems` on all records: 0 problems.
- `python -m docsite build`: 1998 files; `python -m docsite check`: 0 problems.
- `typos library _typos.toml`: no errors.
- The book locks against this branch (171 sources, 260 terms, 55 products); `library check` and
  `make check` report 0 errors and 0 warnings.

## Known gaps

- Product records carry no review date; vendor URLs were not fetched from this environment.
