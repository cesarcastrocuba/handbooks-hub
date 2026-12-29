# 0206: Library records for the Data Engineering Handbook

## Change

The *Data Engineering Handbook* (key `DE`) is systematized with the shared library (HF-DEC-022,
phase 5). Built on top of change 0205. Nothing removed.

| File | Added | Changed | Notes |
| --- | --- | --- | --- |
| `library/sources.yaml` | 322 sources | 0 | 104 of the book's 426 references reuse existing records (among them *Site Reliability Engineering*, *Accelerate*, *Team Topologies*, OpenAPI 3.2, NIST SP 800-38D and 800-38G, FIPS 197, ISO 8000, ISO 8601-1, the Iceberg table and REST catalog specifications, ODCS and ODPS, and the OWASP Top 10 for LLM Applications, now cited in its 2026 edition). New specifications carry short keys (`rfc-8259`, `rfc-8878`, `rfc-4180`, `rfc-5297`, `rfc-2104`, `avro-spec`, `orc-spec`, `arrow-columnar-format`, `graphql-spec`, `delta-sharing-protocol`, `delta-transaction-log-protocol`, `w3c-prov-o`, `mlcommons-2026-croissant-1-1`); 233 are product documentation pages |
| `library/terms.yaml` | 93 terms | 45 | DE defines 87 terms and adds acronyms. Port, reconciliation and landing zone get their own records (`data-product-port`, `data-reconciliation`, `landing-zone-data`); DE's compaction and normalization cite `file-compaction` and `database-normalization` from change 0205, and its table catalog cites `catalog-for-open-tables`. 44 shared concepts carry the DE wording in `book_definitions` (for example `cdc`, `lakehouse`, `data-vault`, `outbox`, `chunk`, `hybrid-search`, `partition`) |
| `library/products.yaml` | 45 products | 8 | Products of the dated market tables not yet in the library (stream processors, orchestrators, quality and observability tools, table maintenance, vector search); aliases added to eight existing records |

Dictionary fields: each of the 86 DE-defined term records has a note or an example, 49 have an
`example` taken from the book's Example paragraphs (source `book:DE:N.M` names the section that holds
it; every figure in an example was matched against that section by script), and all have
`reviewed: 2026-12-29`. `not_confused_with` pairs event time and arrival time, copy-on-write and
merge-on-read, batch and micro-batch, the two watermarks, static and dynamic masking, business and
surrogate keys, valid and transaction time. The library now has 956 terms with an example, out of
2,102.

Also fixed: `iso-iec-ieee-42010` carries year 2022, the edition its citation and URL name (it said 2010).

## Evidence

- `make check PYTHON=/tmp/hfv314/bin/python` (Python 3.14, HandbookForge 0.53.0): OK; verify 3 checks, 0 problems.
- `typos library _typos.toml`: no errors.
- `explore.term_problems` on all records: 0 problems.
- The book locks against this branch (426 sources, 145 terms, 218 products); `library check` and
  `make check` report 0 errors and 0 warnings.

## Known gaps

- Vendor URLs were not fetched from this environment (most hosts are outside its network
  allowance). Licences of open-source products were not read from their repositories.
