# 0201: Library records for the Solutions Architecture Handbook

## Change

The *Solutions Architecture Handbook* (key `SA`) is systematized with the shared library
(HF-DEC-022, phase 5). Built on top of change 0200. Nothing removed.

| File | Added | Changed | Notes |
| --- | --- | --- | --- |
| `library/sources.yaml` | 100 sources | 0 | 122 of the book's 222 references reuse existing records (among them the GDPR, NIS2, DORA, the AI Act, PCI DSS 4.0.1, ISO/IEC 27001:2022, ISO/IEC 42001, ISO/IEC 42005, NIST SP 800-63-4, NIST SP 800-207, NIST SP 800-218, the OWASP lists, ETSI EN 304 223, *Site Reliability Engineering* and *Team Topologies*). Reference lines that named several works were split into one item per work before conversion. New standards carry short keys and labels (`rfc-4130`, `rfc-5646`, `rfc-6455`, `rfc-7239`, `rfc-7636`, `rfc-8252`, `rfc-8594`, `rfc-8628`, `rfc-9457`, `rfc-9745`, `scim-2-0`, `iso-4217`, `mqtt-5-0`, `saml-2-0`, `openid-connect-core`, `archimate-3-2`, `asyncapi-spec`, `eu-directive-2002-58`, `iec-62264`, `hl7-fhir`, `nist-ir-8259r1`), and the evaluation methods their papers (`kazman-2000-atam`, `kazman-1994-saam`, `kruchten-1995-4-1-view-model`) |
| `library/terms.yaml` | 411 terms | 75 | 411 terms defined by SA (source `book:SA:N.M`). 75 SA glossary terms are the same concepts as existing records (for example `adr`, `api`, `owasp`, `gdpr`, `dora-acronym`, `wcag`, `mcp`): one record each, with the SA wording in `book_definitions`. Same names with a different meaning get their own records: `data-pipeline` (Pipeline), `content-provenance` (Provenance), `hub-and-spoke-integration` (Hub and spoke), `data-reconciliation` (Reconciliation) |
| `library/products.yaml` | 98 products | 7 | Products of the dated market tables of chapters 5, 9, 10, 11, 12, 14 and 17 (documentation and diagram tools, data processing, integration platforms, version control, compute, functions, orchestrators, infrastructure code, queues and streams, object storage, databases, observability, developer portals, application platforms). Seven existing records gain the short names the book uses as aliases (`AWS KMS`, `Container Apps`, `Cloud Armor`, `Proxmox VE`, `Structurizr DSL` and others). Licences of open-source projects read from each repository's LICENSE file on 2026-12-29 |

Dictionary fields: each of the 411 SA terms has a note and, for 79 of them, an `example` from the
book (source `book:SA:N.M`, checked against that section; `reviewed: 2026-12-29`), with
`not_confused_with` on 60 where the book draws the line (for example `authentication` against
`authorization`, `hld` against `lld`, `slo` against `sla`, `cqrs` against `event-sourcing`,
`sensitivity-point` against `trade-off-point`). The library now has 550 terms with an example, out
of 1,368.

## Evidence

- `make check PYTHON=/tmp/hfv314/bin/python` (Python 3.14, HandbookForge 0.53.0): OK; verify 3 checks, 0 problems.
- `explore.term_problems` on all records: 0 problems.
- `python -m docsite build`: 1813 files; `python -m docsite check`: 0 problems.
- `typos library _typos.toml`: no errors.
- The book locks against this branch (222 sources, 486 terms, 170 products); `library check` and
  `make check` report 0 errors and 0 warnings.

## Known gaps

- Product records carry no review date; vendor URLs were not fetched from this environment.
