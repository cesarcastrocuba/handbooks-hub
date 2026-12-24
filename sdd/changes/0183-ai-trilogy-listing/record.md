# Change 0183 — List the AI trilogy (Enterprise AI Governance, AI Systems Architecture, AI Software Engineering 1.0.0)

Status: **Approved** (Owner card 2026-12-24, "Sí, y los casos del libro 1"). Decision `HUB-DEC-070`.
Implementer: Claude (project thread). Reviewer: see the pull request.
Branch `feat/ai-trilogy-listing` from `main`.

## Change

- `catalog/catalog.json`: the first listing of `enterprise-ai-governance-handbook`,
  `ai-systems-architecture-handbook` and `ai-software-engineering-handbook`, each at `v1.0.0`, in the
  new series "AI trilogy" (`ai`, positions 1 to 3). This is a manual catalog pull request, because
  `catalog-update` only moves listed books (`HUB-DEC-029`). Summaries are shortened to 160
  characters; the books' own `book.yaml` summaries are longer.
- `catalog/xref-books.yaml`: keys `AIG`, `AIS` and `AIE`, so that the books can cite each other
  with keyed references (`{AIG:2.6}`) from their next edition.
- `docsite/build.py`: the AI trilogy is the third shelf.
- `STATUS.md`, `docs/decisions.md` (`HUB-DEC-070`) and `docs/catalog-contract.md`.

## Book releases

| Book | Tag | Release run | Assets |
| --- | --- | --- | --- |
| Enterprise AI Governance | `v1.0.0` | 51575496735 | 8 |
| AI Systems Architecture | `v1.0.0` | 51575500703 | 8 |
| AI Software Engineering | `v1.0.0` | 51575504626 | 8 |

Each run built the editions on HandbookForge `0.46.0`, verified every byte, deployed the reading
site and verified the deployed site.

## Commands and results

See the pull request.

## Known gaps

- The worked-case sites of the AI books are not released yet and are not listed.
- `catalog_verification` against the live sites runs in CI and in the portal workflow.
