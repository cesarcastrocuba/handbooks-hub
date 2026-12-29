# 0198: Library records for the Security Architecture Handbook

## Change

The *Security Architecture Handbook* (key `SEC`) is systematized with the shared library
(HF-DEC-022, phase 5). Built on top of changes 0195 and 0196. Nothing removed.

| File | Added | Changed | Notes |
| --- | --- | --- | --- |
| `library/sources.yaml` | 103 sources | 0 | 47 references reuse existing records, among them *Team Topologies* (2nd edition), ISO/IEC 27001, 27002 and 27005, NIST SP 800-207 and 800-57 Part 1, the Cloud Controls Matrix, ETSI EN 304 223, the AP2 specification, the OWASP lists and *Infrastructure as Code*. New standards, specifications and NIST publications carry short keys and labels (`nist-csf-2`, `nist-sp-800-53r5`, `fips-203`, `rfc-9700`, `pci-dss-4-0-1`, `mitre-attack`, `iec-62443`) so that prose can cite them |
| `library/terms.yaml` | 102 terms | 28 | 102 terms defined by SEC (source `book:SEC:N.M`). 28 SEC terms are the same concepts as existing records (for example `harness`, `skill`, `blast-radius`, `envelope-encryption`, `minimum-viable-company`, `statement-of-applicability`, the `dpia`, `sse`, `ztna` and `rag` acronyms): one record each, with the SEC wording in `book_definitions`. "Paved road", "Model gateway" and "Immutable backup" stay separate records because the book uses those names; their notes point to the closest record |
| `library/products.yaml` | 43 products | 1 | Products of the dated market tables of chapters 6 and 11 (identity, privileged access, identity governance, firewalls, web application firewalls, security service edge). Licences of open-source projects read from each repository's LICENSE file on 2026-12-29 (Keycloak, Ory, Evolveum midPoint, OPNsense, pfSense CE, Coraza, ModSecurity, Squid); nftables from its project's stated licence. `zscaler-zero-trust-exchange` gains the alias "Zscaler" |
| `_typos.toml` | `OT` | | Operational technology |

Dictionary fields: each of the 102 SEC terms has a note and, for 74 of them, an `example` from the
book (source `book:SEC:N.M`, checked against that section; `reviewed: 2026-12-29`), with
`broader` and `not_confused_with` links where the book draws the line (for example
`security-zone` against `availability-zone`, `zero-trust-architecture` against
`zero-trust-network-access`). The library now has 333 terms with an example, out of 694.

## Evidence

- `make check PYTHON=/tmp/hfv314/bin/python` (Python 3.14, HandbookForge 0.53.0): OK; verify 3 checks, 0 problems.
- `explore.term_problems` on all records: 0 problems.
- `python -m docsite build`: 1024 files; `python -m docsite check`: 0 problems.
- `typos library _typos.toml`: no errors.
- The book locks against this branch (150 sources, 130 terms, 60 products); `library check` and
  `make check` report 0 errors and 0 warnings.

## Known gaps

- Product records carry no review date; vendor URLs were not fetched from this environment.
- The ch12 table of cloud reference architectures and benchmarks lists documents, not products: no product records.
