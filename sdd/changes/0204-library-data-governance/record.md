# 0204: Library records for the Data Governance Handbook

## Change

The *Data Governance Handbook* (key `DG`) is systematized with the shared library (HF-DEC-022,
phase 5). Built on top of change 0203. Nothing removed.

| File | Added | Changed | Notes |
| --- | --- | --- | --- |
| `library/sources.yaml` | 97 sources | 0 | 46 of the book's 143 references reuse existing records (among them ISO/IEC 27001 and 27002, the GDPR, the Data Act, the AI Act, NIST SP 800-57 Part 1, SP 800-34 and SP 800-162, PCI DSS 4.0.1, FOCUS, *Team Topologies* 2nd edition, *Cloud FinOps*). The OWASP list cited as the 2025 edition now cites the 2026 list (`ogsp-2026-owasp-top-10`). New laws, standards and guidelines carry short keys and labels (`eu-regulation-2022-868` Data Governance Act, `eu-regulation-2022-2065` Digital Services Act, `eu-regulation-2025-327` EHDS, `eu-directive-2026-470` Omnibus I, `eu-decision-2021-914` SCCs, `wp29-wp216`, `edpb-guidelines-01-2025`, `w3c-dcat-3`, `w3c-prov-dm`, `bcbs-239`, `dcam-3`, `dama-dmbok-2r`, `iso-14721`, `ieee-2883`, `nist-sp-800-209`). The 178 product documentation entries of the book's "Documentation for the Market Examples" list are not source records: that list stays written in the book, with product spans |
| `library/terms.yaml` | 273 terms | 46 | 261 terms defined by DG (source `book:DG:N.M`) and 12 acronyms. 46 DG glossary entries are the same concepts as existing records (for example `data-governance`, `data-lineage`, `data-clean-room`, `pseudonymization`, `retention-schedule`, `certification`, `control`, `critical-data-element`, `data-space`, `international-transfer`, `abac`, `mdm`, `rpo`, `rto`): one record each, with the DG wording in `book_definitions`. DG's "Standards" and "Thresholds" get their own keys (`data-standard`, `quality-threshold`) because the existing records mean something else |
| `library/products.yaml` | 119 products | 4 | Products of the dated market tables (catalogs, quality, MDM, lineage, privacy and consent management, discovery, de-identification, key management, backup, archiving, eDiscovery, sanitization, GRC, BI, databases). Aliases added to `google-backup-and-dr`, `google-cloud-kms`, `informatica-idmc` and `netskope-one` |

Dictionary fields: each of the 261 DG terms has a note, and 132 have an `example` taken from the
book's Example paragraphs (source `book:DG:N.M` names the section that holds it; every figure in an
example was matched against that section by script), `reviewed: 2026-12-29`; `not_confused_with`
links owner, steward and custodian, business and technical lineage, policy and standard. The library
now has 845 terms with an example, out of 1,894.

## Evidence

- `make check PYTHON=/tmp/hfv314/bin/python` (Python 3.14, HandbookForge 0.53.0): OK; verify 3 checks, 0 problems.
- `typos library _typos.toml`: no errors.
- `explore.term_problems` on all records: 0 problems.
- The book locks against this branch (143 sources, 321 terms, 165 products); `library check` and
  `make check` report 0 errors and 0 warnings.

## Known gaps

- Product records carry no review date; vendor URLs were not fetched from this environment, and the
  licence field of open-source products was not read from their repositories.
- Storage classes of the chapter 18 tier table (for example S3 Standard or Cloud Storage Nearline)
  are not product records.
