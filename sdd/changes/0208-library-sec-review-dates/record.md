# 0208: Review dates for the Security Architecture book's products and sources

## Change

The 2027-01-01 systematization of the Security Architecture book checked each product and source it
cites against its origin (vendor or publisher page). A record gets a `reviewed` date only when that
check was done; records that could not be checked keep no date and stay on the book's review list.

| File | Changed | Notes |
| --- | --- | --- |
| `library/products.yaml` | 57 | `reviewed` dates; `check-point-quantum` is now named "Check Point Network Security" (alias "Check Point Quantum"); `pfsense-ce` notes its merge into pfSense Software from 26.10 |
| `library/sources.yaml` | 43 + aliases | `reviewed` dates; `nist-2020-nist-privacy-framework` moves to version 1.1 (NIST CSWP 40, December 2026; 1.0 archived); aliases "ISO/IEC NNNNN" for 27002, 27005, 27017, 27018, 27701 and "NIST SP 800-55" for `nist-sp-800-55v2` |

Not checked, so no date: products `cyberark`, `evolveum-midpoint`, `juniper-srx`,
`okta-workforce-identity`; source `nist-oscal`. Law records note that the EUR-Lex copies checked
were from October 2026.

Books that cite these records pick up the changes at their next `library lock` and `library generate`.

## Evidence

- `library.record_problems(load_hub("library"))`: no problems (HandbookForge branch feat/book-figure-types, Python 3.14).
- `make check`: see the pull request.
