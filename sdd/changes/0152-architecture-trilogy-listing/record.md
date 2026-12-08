# Change 0152 — List the architecture trilogy (Software Architecture 1.0.0, Enterprise Architecture 1.0.0, Solutions Architecture 6.1.0)

Implementer: Claude (project thread). Reviewer: the Owner or an independent agent, on the pull request.
Branch `claude/project-thread-b1lw7t` from `main` `cca0775`. Decision `HUB-DEC-062` (Owner, 2026-12-08).

## Change

- `catalog/catalog.json`: the first listing of `software-architecture-handbook` `v1.0.0` and
  `enterprise-architecture-handbook` `v1.0.0`. This is a manual catalog pull request, because
  `catalog-update` only moves listed books (`HUB-DEC-029`). The same PR moves
  `solutions-architecture-handbook` to `v6.1.0`. Entries are sorted by slug. Every entry has its
  authors, its download links and its release URLs.
- `STATUS.md`, `docs/decisions.md` (`HUB-DEC-062`), `docs/catalog-contract.md` (four approved books)
  and `docs/architecture.md` (no fixed count of books).

The three books form a trilogy. Software Architecture covers one system, Solutions Architecture
covers one solution, and Enterprise Architecture covers the organization. They share the reference
checkout scenario and link to each other section by section in both directions: SA DEC-038,
EA PR 34 and SW PR 52, 349 cross-book links in all.

## Book releases

| Book | Tag | Release run | Assets |
| --- | --- | --- | --- |
| Solutions Architecture | `v6.1.0` | 48159866011 | 9 (with extras) |
| Software Architecture | `v1.0.0` | 48160641261 | 7 |
| Enterprise Architecture | `v1.0.0` | 48160657114 | 7 |

Each run built the editions, verified every byte and deployed the reading site. Before tagging, the
Software and Enterprise Architecture books gained `author` in `publishing/metadata.yaml` (SW PR 56,
EA PR 39), because `catalog_verification` checks the catalog authors against it. The first `v1.0.0`
runs without the author were cancelled before they created a tag.

## Commands and results

| Command | Result |
| --- | --- |
| `handbook-toolkit validate-catalog catalog/catalog.json` | OK |
| `make verify` (hub venv) | `VERIFY: 5 check(s), 0 problem(s)` |
| `make test` (hub venv) | 823 tests, 1 failure: `test_local_path_guard_rejects_this_build_paths`, which fails the same way on unchanged `main` in this container (environment-specific); CI is the gate |
| `catalog_verification` against the live sites | not run here: the cloud session cannot reach `github.io`; CI and the portal workflow verify the published bytes |

## Known gaps

- The portal shows the new books only after `portal-pages` deploys from `main` after the merge.
