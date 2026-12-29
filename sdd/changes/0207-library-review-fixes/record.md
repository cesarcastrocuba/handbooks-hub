# 0207: Library source fixes from the 2026-12-29 book review

## Change

Four fixes that the 2026-12-29 review of the books found in shared records (findings SW-13, SW-14,
SW-16 and SEC-06). Nothing removed.

| File | Added | Changed | Notes |
| --- | --- | --- | --- |
| `library/sources.yaml` | 1 source | 23 | New `tidwell-2020-designing-interfaces` (Tidwell, Brewer and Valencia, *Designing Interfaces*, 3rd ed., O'Reilly, 2020); `gandhi-2023-head-first-software` carries year 2024, its publication year (the key stays, keys are stable); `iso-iec-27017` moves to ISO/IEC 27017:2026 (edition 2, July 2026: new title and URL); the editorial notes "Recommended reading." and "Recommended acquisition." are removed from all 21 citations that carried them (among them `kaiser-2025-architecture-flow-adaptive` and `forsgren-2025-frictionless-7-steps`), because they were printed in the books' generated references |

Books that cite these records pick up the changes at their next `library lock` and `library generate`.
The Software Architecture book swaps its Tidwell citation to the new key.

## Evidence

- `make check PYTHON=/tmp/hfv314/bin/python` (Python 3.14, HandbookForge 0.53.0): OK; verify 3 checks, 0 problems.
- `typos library _typos.toml`: no errors.
- ISO/IEC 27017:2026 title and edition checked against iso.org and the BSI catalogue (search results, 2026-12-29).
