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

## Later commits on this branch

- New records: `rfc-9989` (DMARC, May 2026; `rfc-7489` superseded), `w3c-webauthn-level-3` (Recommendation,
  August 2026; Level 2 superseded), `fapi-2-0-security-profile` (Final, February 2025),
  `luksa-2026-kubernetes-action-second` and `freund-2025-measuring-managing-information` (new editions; the
  older records are superseded, and the AI Governance book still cites the 2014 FAIR book).
- Fixes: ISO 22301 citation names Amendment 1:2024; `iso-iec-31700-1` is ISO 31700-1 (ISO only);
  OpenID Connect Core names errata set 2 (2023); the WAAA! arXiv title ends "Agentic Browsers".
- `review_every` on records whose new edition is announced (Shostack 2nd edition due February 2027,
  OAuth 2 in Action 2nd edition in early access, ENISA ECSF under revision).
- Terms: the 47 SEC terms without a date were checked against the section each points to; `rag-acronym`
  now points to SEC 20.2.4 and `sbom` to SEC 18.4.1, the sections that define them.
- The evidence for each date is in the thread's review log (kind, key, date, what was checked).

## Evidence

- `library.record_problems(load_hub("library"))`: no problems (HandbookForge branch feat/book-figure-types, Python 3.14).
- `make check`: see the pull request.
- PHP2Shell: the record `watchtowr-2026-php2shell-php-remote` credited watchTowr with an article that
  could not be found. The facts the books cite (leak, release brought forward to 21 October 2026,
  attacks on the day) come from James Walker's TechTarget report of 22 October 2026, added as
  `walker-2026-php2shell-disclosure-unravels` (checked at origin 2027-01-01); the old record is
  marked superseded by it. DIR still cites the old key and gets a warning until its next edition.
