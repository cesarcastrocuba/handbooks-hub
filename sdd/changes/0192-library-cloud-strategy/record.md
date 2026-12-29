# 0192: Library records for the Enterprise Cloud Strategy and Cloud and Network Architecture Handbooks

## Change

The first book of the cloud and infrastructure series (key `ECS`) is born systematized (HF-DEC-022).
Its records are added to the shared library, keys sorted, nothing removed or reworded:

| File | Added | Notes |
| --- | --- | --- |
| `library/sources.yaml` | 29 sources | Cloud and data centre standards (NIST SP 800-145, ISO/IEC 22123-1, 27017, 27018, 19086-1, 30134-2, 21031, 20000-1, 19770-1, EN 50600, ANSI/TIA-942), network RFCs and NIST SP 800-207/215, EU energy and reporting law (Directive (EU) 2023/1791, Delegated Regulation (EU) 2024/1364, Directive (EU) 2022/2464), the three providers' cloud adoption frameworks, GHG Protocol, ITIL 4, the Commission's Cloud Sovereignty Framework. Existing keys (Data Act, NIS2, DORA, ISO 22301, ISO/IEC 27001, 27036, CSA CCM, Cloud FinOps) are reused, not copied |
| `library/terms.yaml` | 127 terms (119 terms, 8 acronyms) | Source `book:ECS:N.M.u`; areas mostly Cloud and infrastructure, Networking and Governance and compliance. Generic terms already in the library (concentration, digital sovereignty, guardrail, exception, risk appetite) are reused by the book's glossary, not duplicated |
| `library/products.yaml` | 122 products | Every product named in the book's dated market tables; category from the table row. No `reviewed` date: not yet checked one by one against each product's site |

Records of the second book (key `CNA`, *Cloud and Network Architecture Handbook*, chapters 1 to 23, book still in progress) are added in the same way:

| File | Added | Notes |
| --- | --- | --- |
| `library/sources.yaml` | 22 sources | ISO/IEC 25010, 19941, ISO/IEC/IEEE 42010, the three providers' well-architected frameworks, Kubernetes and Gateway API documentation, RFC 7348, 7432, 8365, 9110, 9111, 4786, NIST SP 800-204A, 800-34 Rev. 1, 800-57 Part 1, SPIFFE, ebpf.io, the USE method, FinOps Framework, FOCUS |
| `library/terms.yaml` | 42 terms | Source `book:CNA:N.M.u` |
| `library/products.yaml` | 128 products | Every product named in the book's dated market tables. No `reviewed` date, as for ECS |

## Evidence

- `python -m pytest -q tests`: 96 passed (after merging main with PRs 320 to 325).
- `make verify`: 3 checks, 0 problems.
- `explore.term_problems` on the new terms: no problems.
- The book locks against this branch with `handbookforge library lock --hub ../handbooks-hub/library`.

## Known gaps

- `ECS` is not yet in `catalog/xref-books.yaml`; term pages show "ECS N.M" until the book is listed.
- Product records carry no review date; several licences need checking at the next review.
- No dictionary fields (examples, notes, broader terms) yet for the new terms.
