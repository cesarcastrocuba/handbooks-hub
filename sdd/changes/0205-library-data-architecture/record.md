# 0205: Library records for the Data Architecture Handbook

## Change

The *Data Architecture Handbook* (key `DA`) is systematized with the shared library (HF-DEC-022,
phase 5). Built on top of change 0204. Nothing removed.

| File | Added | Changed | Notes |
| --- | --- | --- | --- |
| `library/sources.yaml` | 102 sources | 0 | 63 of the book's 165 references reuse existing records (among them PCI DSS 4.0.1, the CJEU judgment in C-413/23 P, NIST IR 8547, SP 800-57 Part 1 and SP 800-34, *Cloud FinOps*, the saga, Raft, CAP and strangler fig papers, JSON Schema 2020-12 and the Model Context Protocol, now cited as version 2026-07-28). New standards and specifications carry short keys and labels (`iceberg-table-spec`, `parquet-format-spec`, `bitol-odcs-odps`, `w3c-rdf-sparql-shacl`, `rfc-9562`, `ogc-simple-features`, `kmip-2-1`, `nist-ir-8374`, `nist-sp-800-188`, `siard`, `tpc-benchmarks`); ISO/IEC 39075 is labelled GQL and ISO/IEC 9075-16 SQL/PGQ |
| `library/terms.yaml` | 115 terms | 55 | DA defines 93 terms and adds acronyms; normalization and compaction get their own records (`database-normalization`, `file-compaction`) because the existing records mean event normalization and context compaction. 55 DA glossary entries are the same concepts as existing records (for example `data-clean-room`, `recovery-tiers`, `vector-databases`, `data-masking`, `cdc`, `hsm`, `rpo`, `rto`, `sli`, `slo`, `tls`, `focus-acronym`, `hnsw-acronym`): one record each, with the DA wording in `book_definitions` |
| `library/products.yaml` | 262 products | 8 | Products of the dated market tables: databases, storage, warehouses, query engines, table catalogs, integration and CDC, orchestration, modelling tools, key management, confidential computing, backup, observability, labelling, embedding models. Aliases added to `google-cloud-bigtable`, `google-cloud-spanner`, `apache-kafka-streams`, `veeam-kasten`, `consul`, `amazon-sagemaker-catalog`, `google-alloydb`, and `Vertex AI` on `gemini-enterprise-agent-platform` (renamed in April 2026) |

Dictionary fields: each of the 93 DA terms has a note or an example, 63 have an `example` taken from
the book's Example paragraphs (source `book:DA:N.M` names the section that holds it; every figure in
an example was matched against that section by script), all have `reviewed: 2026-12-29`;
`not_confused_with` links the three model levels, active-active and active-passive, the three storage
kinds, row- and column-level security, early and late permission binding, property graphs and RDF.
The library now has 908 terms with an example, out of 2,007.

Product features named in the book's tables (for example "Snowflake access control" or "Amazon S3
Object Lock") cite the product record they belong to; the span covers the product name only.

## Evidence

- `make check PYTHON=/tmp/hfv314/bin/python` (Python 3.14, HandbookForge 0.53.0): OK; verify 3 checks, 0 problems.
- `typos library _typos.toml`: no errors.
- `explore.term_problems` on all records: 0 problems.
- The book locks against this branch (165 sources, 171 terms, 441 products); `library check` and
  `make check` report 0 errors and 0 warnings.

## Known gaps

- Vendor URLs were not fetched from this environment (most hosts are outside its network
  allowance); three were checked by web search. Licences of open-source products were not read from
  their repositories.
- Standards named in market tables (ODCS, ODPS, FOCUS, OpenSLO, SIARD, MCP) are cited as sources
  elsewhere in the book, not as products.
