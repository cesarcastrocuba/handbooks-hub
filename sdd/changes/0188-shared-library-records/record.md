# Change 0188 — Shared library records: sources, terms and products

Status: **Approved** (Owner, 2026-12-28: phase 1 of the proposal
<https://claude.ai/artifact/37EjaaSY7monXh7yo4zMfT>, "publish and start phase 1" in its own words). Decision
HandbookForge `HF-DEC-022`.
Implementer: Claude (project thread). Reviewer: see the pull request.
Branch `feat/shared-library` from `main`.

## Change

- `library/sources.yaml`, `library/terms.yaml`, `library/products.yaml` and `library/README.md`: the
  shared records. First content: the Enterprise AI Governance Handbook's 199 references and 139
  glossary rows, imported by `handbookforge.library.import_book` without changing their words.
  `products.yaml` holds the format and no record yet.
- The records the pilot chapters (AIG 1 to 3) cite in prose received a reviewed `kind`, a `label`
  and `aliases`.

## Known gaps

- `kind` and `label` of the other records are the import's guesses.
- No record carries `reviewed`; nothing was checked against its source in this change.
- The hub does not validate these files yet; `handbookforge library lock` validates them when a
  book reads them. A hub check and the Dictionary and Review status pages are phase 3.
- The change number skips 0187, which another open change may take.
