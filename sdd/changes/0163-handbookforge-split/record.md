# Change 0163 — Split the hub into HandbookForge and the library

Status: **Approved** (`HUB-DEC-066`). Implementer: Claude (project thread). Reviewer: see the pull
request. Branch `claude/project-thread-zqf88z`.

This change records the decision and the migration plan only. No code, workflow or published URL
changes here; each step below is its own pull request.

## Problem

The hub holds two products in one repository: the tool an author installs (toolkit, profile,
template source, guides, tool documentation) and the library a reader uses (catalog, portal,
listing requests). Before the next trilogy the Owner wants the tool in its own repository, as
DocForge is.

## Decision

Option A of the plan (<https://claude.ai/artifact/58XuGv4FwFrJTnz8WecYFA>): two repositories and two
sites.

| Repository | Owns | Site |
| --- | --- | --- |
| `handbookforge` (new, public) | Toolkit code at the root (`src/`, `tests/`, `scripts/`), `profiles/standard`, `template/book/`, tool documentation, its own `sdd/`, `STATUS.md` and `HF-DEC` register | `cesarcastrocuba.github.io/handbookforge/`: guides, reference, design contract, Examples |
| `handbooks-hub` (stays) | `catalog/`, the pinned HandbookForge, catalog and portal documentation, `HUB-DEC` for the catalog and the library, frozen `sdd/` history | `cesarcastrocuba.github.io/handbooks-hub/`: the library, `llms.txt`, listing requests |
| `handbooks-template` (stays) | Generated mirror of `handbookforge/template/book/` | none |

Option B (everything in `handbookforge`, hub archived behind a redirect stub) was rejected: every
published, immutable edition links "All handbooks" to the hub portal, and the listing-request issue
needs a live repository.

Owner choices D1–D7 (all as recommended):

1. D1 — Option A, two repositories and two sites.
2. D2 — Keep the distribution, command and module names (`handbook-toolkit`, `handbook_toolkit`)
   in the first HandbookForge release; a rename, if wanted, comes later with an alias.
3. D3 — Code at the repository root, as DocForge; the pin drops `#subdirectory=tools`.
4. D4 — New register `HF-DEC-001…` in HandbookForge; `HUB-DEC` covers only the catalog and the
   library from `HUB-DEC-066` on.
5. D5 — The Owner allows one push of the history-preserving import to the empty `main` of
   `handbookforge`; everything after goes through pull requests.
6. D6 — First release `v0.24.0`, continuing the numbering, with no behaviour change.
7. D7 — Books change only their pin on `main`; each next edition picks it up. No patch editions
   for the move.
8. Added by the Owner on 2026-12-10: the sample handbook becomes HandbookForge's example and
   manual on the HandbookForge site and leaves the library catalog (manual withdrawal pull request,
   in step 6, together with the hub repin). The library lists the architecture handbooks only. The
   sample's manuscript is adjusted for the split in a new edition; its tag needs the Owner's
   approval.

Documentation and sites follow each step in the same pull request (`HUB-DEC-049`): the eight guide
pages move to the HandbookForge site and their hub URLs redirect; tool documentation moves and
leaves "Moved to HandbookForge" stubs; README, `AGENTS.md` and `STATUS.md` are rewritten in both
repositories; the books' README and `AUTHOR_QUICKSTART.md` point to HandbookForge.

## Plan

1. This record and `HUB-DEC-066` (hub).
2. Owner: create the empty public repository `cesarcastrocuba/handbookforge`, add it to the project
   and the Claude GitHub App, Pages from GitHub Actions, `main` protected as in the hub.
3. Import with history (`git filter-repo` on a full clone of the hub: `tools/` moved to the root,
   `profiles/`, `template/`, tool documentation, licences), then names, configurable URLs,
   `AGENTS.md`, README, `STATUS.md`, decisions, and the `ci`, `clean-clone` and `release` workflows.
4. `v0.24.0`: the code of 0.23.1 with the new paths. Evidence: the sample built with 0.23.1 and
   0.24.0 gives byte-identical editions, or each difference is explained.
5. HandbookForge site (`pages` workflow) with the eight current guides, the reference and an
   Examples page; the hub portal stops carrying the guides and generates redirect pages for their
   old URLs. Release `v0.25.0`.
6. Repin, in order: hub (`requirements.txt`, `ci`, `portal-pages`; remove `tools/`, `profiles/`,
   `template/`; moved documents become "Moved to HandbookForge" stubs; `AGENTS.md` and `STATUS.md`)
   → template `1.17.0` → the four books (pin, README, `AUTHOR_QUICKSTART.md`, "Built with" link).
7. Verify: deployed portal and `site_check` on the library and the redirects, `catalog-update` dry
   run, CI of the four books and `clean-clone` green on GitHub, old links checked. Only then one
   branch clean-up script that skips branches with open pull requests.

## Invariants

- The hub history is never rewritten and no `toolkit-v*` tag is deleted: existing pins on hub
  commits keep installing.
- No published URL stops answering: the library keeps its URL, guide pages redirect, moved
  documents leave a stub.
- Published editions are not changed.

## Commands and results

| Command | Result |
| --- | --- |
| `make check` | see the pull request |

## Known gaps

- Step 2 is an Owner action: cloud sessions cannot create a public repository.
