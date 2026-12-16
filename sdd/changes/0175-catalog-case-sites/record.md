# Change 0175 — List the published case sites in the catalog (schema 1.4, HandbookForge 0.37.0)

Implementer: Claude (project thread). Reviewer: the Owner or an independent agent, on the pull request.
Branch `feat/catalog-case-sites` from `main`. Decision `HUB-DEC-068` (Owner, 2026-12-16).

## Change

- `catalog/catalog.json`: `schema_version` `1.4` and `case_sites`, the four published DocForge case
  sites, sorted by slug, each with the book it accompanies and its latest release:

  | Case site | Companion of | Release |
  | --- | --- | --- |
  | `docforge-enterprise-architecture` | `enterprise-architecture-handbook` | `v1.0.6` |
  | `docforge-security-architecture` | `security-architecture-handbook` | `v1.0.2` |
  | `docforge-software-architecture` | `software-architecture-handbook` | `v1.0.6` |
  | `docforge-solutions-architecture` | `solutions-architecture-handbook` | `v1.3.6` |

  The secure software delivery and detection and response case sites are listed with
  `catalog-update` once they are released.
- `scripts/update_catalog.py`: `catalog-update` finds a listed case site by slug and moves its
  `latest_release` (version, tag, URL, date) like a book; roles and extras apply to books only.
  Tests in `tests/test_update_catalog.py` (`CaseSiteUpdateTests`).
- `requirements.txt`: HandbookForge `v0.37.0` (`d8274d4`, `HF-DEC-009`: catalog schema `1.4`; `xref lock`,
  `xref check --online` and the portal's "Worked cases" links read case-site companions from the
  catalog, with CoreForge's registry as the fallback for an earlier catalog).
- `catalog/xref-books.yaml` (comment), `docs/catalog-contract.md` (Case sites), `docs/decisions.md`
  (`HUB-DEC-068`), `STATUS.md`, `CHANGELOG.md`.

## Commands and results

See the pull request for the commands run and their results.

## Known gaps

- The platform site and the DocForge site still read case sites from CoreForge's registry; they
  move to this catalog in their own pull requests, and the registry then drops its `status` and
  `site` fields.
