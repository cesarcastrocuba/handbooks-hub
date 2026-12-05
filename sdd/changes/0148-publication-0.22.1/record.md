# Change 0148 — Record the 0.22.1 publication

Implementer: Claude (hub coordinator). Reviewer: Codex. Branch `docs/0148-publication-0.22.1` from
`main` `4be6a40`. Decision: `HUB-DEC-060` (no new decision).

## Change

`STATUS.md` only: it records the publication approved by `HUB-DEC-060`, which the release changes
`0146` and `0147` could not record before it happened.

- Template `1.15.1`: PR 226 merged as `d48aa0a`, mirror commit `3de3c24`, tag `template-v1.15.1`.
- Sample `v0.6.7`: release run 47415807348 from `f6a5f84` (sample PR 41), 7 assets, latest.
- Solutions Architecture `v6.0.8`: release run 47415813616 from `eadc8b0` (book PR 51), 9 assets,
  latest.
- Catalog: `catalog-update` runs 47419356529 (dry) and 47419848526 (real), catalog PR 227 merged as
  `4be6a40`.
- Portal: run 47440071396 passed build, deploy and verify; the live portal shows `v0.6.7` and
  `v6.0.8`. Portal run 47415746815 (merge `d48aa0a`) failed its release verification because it
  compared the then-listed v0.6.6 with a reading site already serving v0.6.7; no fix is needed.
- The GitHub repositories row now names the latest template tag.

No code, template, portal page or decision changes.

## Commands and results

| Command | Result |
| --- | --- |
| `gh release view` for both tags, `gh api .../releases/latest` | 7 and 9 assets; both tags are latest |
| `gh run view 47440071396` | build, deploy and verify succeeded |
| `curl` of the live portal | 11 × `v0.6.7`, 13 × `v6.0.8` |
| Live search-highlight audit (Playwright, both books, 390 and 1280 px, queries `archi` and `use`) | 0 problems; SA Chapter 1 rail text keeps 91 % of each row with a mark in it |
| `python -m unittest test_doc_currency test_portal` (hub venv) | 71 tests OK |

## Known gaps

- None for this change. The book repositories record their own publication in their own pull
  requests.
