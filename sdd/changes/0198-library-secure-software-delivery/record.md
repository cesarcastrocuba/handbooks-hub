# 0198: Library records for the Secure Software Delivery Handbook

## Change

The *Secure Software Delivery Handbook* (key `SSD`) is systematized with the shared library
(HF-DEC-022, phase 5). Built on top of change 0197. Nothing removed.

| File | Added | Changed | Notes |
| --- | --- | --- | --- |
| `library/sources.yaml` | 97 sources | 2 | 49 references reuse existing records, among them SSDF 1.1, ASVS 5.0, SLSA 1.2, Sigstore, SPDX 3.0, PCI DSS 4.0.1, LINDDUN, the OWASP lists and *Infrastructure as Code*. New standards and specifications carry short keys and labels (`cvss-4-0`, `first-epss`, `cisa-kev`, `cisa-ssvc`, `csaf-2-0`, `ecma-424`, `rfc-9116`, `sarif-2-1-0`, `openssf-s2c2f`, `owasp-samm-2`, `bsimm16`). `cyclonedx-machine-learning-bill` loses the alias "CycloneDX", which belongs to the specification (`ecma-424`); `eu-regulation-2024-2847` gains the alias "Cyber Resilience Act" |
| `library/terms.yaml` | 112 terms | 33 | 112 terms defined by SSD (source `book:SSD:N.M`). 32 SSD terms are the same concepts as existing records (for example `coding-agent`, `hook`, `skill`, `infrastructure-as-code`, `sbom`, `threat-model`, `abuse-case`, and the `asvs`, `slsa`, `spdx` and `ssdf` acronyms): one record each, with the SSD wording in `book_definitions`. `spdx-acronym` is corrected: SPDX stands for Software Package Data Exchange, not "System Package Data Exchange" |
| `library/products.yaml` | 36 products | 3 | Products of the dated market tables of chapters 6, 7, 15 and 17 (code review, security agents, testing tools, delivery platforms, policy engines). Licences of open-source projects read from each repository's LICENSE file on 2026-12-29 (CodeQL queries, PR-Agent, OSV-Scanner, OWASP Dependency-Check, Semgrep, SonarQube, cdxgen, Cedar, Tekton, Jenkins, GitLab). Aliases added to `openai-codex` ("Codex"), `github-copilot-coding-agent` and `opa-gatekeeper` |

Dictionary fields: each of the 112 SSD terms has a note or a `broader` link and, for 74 of them,
an `example` from the book (source `book:SSD:N.M`, checked against that section;
`reviewed: 2026-12-29`), with `not_confused_with` where the book draws the line (for example
`artefact-attestation` against `practice-attestation`, `cvss` against `epss` and `ssvc`,
`segregation-of-duties` against `separation-of-duties`). The library now has 407 terms with an
example, out of 806.

## Evidence

- `make check PYTHON=/tmp/hfv314/bin/python` (Python 3.14, HandbookForge 0.53.0): OK; verify 3 checks, 0 problems.
- `explore.term_problems` on all records: 0 problems.
- `python -m docsite build`: 1181 files; `python -m docsite check`: 0 problems.
- `typos library _typos.toml`: no errors.
- The book locks against this branch (146 sources, 145 terms, 61 products); `library check` and
  `make check` report 0 errors and 0 warnings.

## Known gaps

- Product records carry no review date; vendor URLs were not fetched from this environment. The
  URLs of Claude Security, CodeMender and Codex Security point to the makers' announcement or
  product pages.
- "Anthropic-Cybersecurity-Skills", a community collection in the chapter 6 table, has no product record.
