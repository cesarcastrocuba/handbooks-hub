# 0199: Library records for the Detection and Incident Response Handbook

## Change

The *Detection and Incident Response Handbook* (key `DIR`) is systematized with the shared library
(HF-DEC-022, phase 5). Built on top of change 0198. Nothing removed.

| File | Added | Changed | Notes |
| --- | --- | --- | --- |
| `library/sources.yaml` | 111 sources | 0 | 41 references reuse existing records, among them MITRE ATT&CK and ATLAS, NIS2, GDPR, DORA, the AI Act, the Cyber Resilience Act, PCI DSS 4.0.1, the OWASP lists, ETSI EN 304 223, CSA Security Guidance 5, *Site Reliability Engineering* (2016) and *Team Topologies* (2019). New standards and frameworks carry short keys and labels (`nist-sp-800-61r3`, `iso-iec-27035-1`, `iso-iec-27035-2`, `iso-iec-27037` to `27043`, `nist-sp-800-86`, `nist-sp-800-92`, `stix-2-1`, `taxii-2-1`, `tlp-2-0`, `cacao-2-0`, `rfc-3227`, `sigma-specification-2`, `ocsf`, `first-csirt-services-framework`, `soc-cmm`, `sim3`, `tiber-eu`, `mitre-d3fend`, `eu-implementing-regulation-2024-2690`, `edpb-guidelines-9-2022`, `sec-2023-cybersecurity-disclosure-rule`). The book's chapter 3 reading cites M-Trends 2026 (existing record) and the 2026 DBIR (`verizon-2026-dbir`) instead of the 2025 editions |
| `library/terms.yaml` | 151 terms | 18 | 151 terms defined by DIR (source `book:DIR:N.M`). 18 DIR terms are the same concepts as existing records (for example `runbook`, `purple-team`, `recovery-vault`, `false-positive`, `clickfix`, `sbom`, `cyber-resilience-act`, `content-security-policy`, `clean-recovery-room`, `dora-acronym`): one record each, with the DIR wording in `book_definitions`. Same names with a different meaning get their own records: `investigation-case` (Case), `alert-triage` (Triage), `detection-tuning` (Tuning) |
| `library/products.yaml` | 51 products | 0 | Products of the dated market tables of chapters 5, 6, 9 and 14 (SIEM, security data lakes, XDR, SOAR, cloud audit logs and threat detection, forensic tools, rule engines). Licences of open-source projects read from each repository's LICENSE file on 2026-12-29 (Wazuh, ClickHouse, Shuffle, Velociraptor, GRR, MemProcFS, Volatility 3, Plaso, Timesketch, YARA, YARA-X, Snort 3, Suricata, Zeek, The Sleuth Kit). The chapter 21 table of offensive frameworks has no product records |
| `_typos.toml` | 3 words | 0 | Author names Sarter and Ligh |

Dictionary fields: each of the 151 DIR terms has a note or a `broader` link and, for 63 of them,
an `example` from the book (source `book:DIR:N.M`, checked against that section;
`reviewed: 2026-12-29`), with `not_confused_with` where the book draws the line (for example
`alert` against `incident` and `investigation-case`, `containment` against `eradication` and
`recovery`, `mssp` against `managed-detection-and-response-mdr`, `flow-logs` against
`packet-capture`). The library now has 471 terms with an example, out of 957.

## Evidence

- `make check PYTHON=/tmp/hfv314/bin/python` (Python 3.14, HandbookForge 0.53.0): OK; verify 3 checks, 0 problems.
- `explore.term_problems` on all records: 0 problems.
- `python -m docsite build`: 1370 files; `python -m docsite check`: 0 problems.
- `typos library _typos.toml`: no errors.
- The book locks against this branch (152 sources, 171 terms, 53 products); `library check` and
  `make check` report 0 errors and 0 warnings.

## Known gaps

- Product records carry no review date; vendor URLs were not fetched from this environment.
