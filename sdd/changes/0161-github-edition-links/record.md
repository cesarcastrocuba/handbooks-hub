# Change 0161 — GitHub edition links, contents bullets and cover hover

Implementer: Claude (project thread). Reviewer: see the pull request. Branch
`claude/project-thread-440fq0` from `main`. Source: the Owner's review of 2026-12-09, which approved
the action plan ("dale con todo"): keep the `read` branch, make it reachable from the portal, use
bullets in its contents and give each cover's hover its own colour.

## Change

- `github_edition.py`: the README's contents are a bullet list. Chapter titles already carry their
  number ("1. Why Handbooks Fail"), so a numbered list printed "3. 1. Why Handbooks Fail".
- `catalog.schema.json`: optional book field `github_edition`, a `https://github.com/` URL.
  `catalog/catalog.json` sets it for the four listed books (their `read` branch README).
  `update_catalog.py` replaces only `latest_release`, so the field survives catalog updates.
- Portal card (`card.html`, `portal_markup.card`, the legacy `portal.card`): "Read on GitHub" in
  the card foot when the book has a GitHub edition.
- `portal.css`: `.cover-link:hover .cover` draws its ring with `var(--cover, var(--accent-solid))`,
  so a cover coloured by its page (DocForge sets `--cover`) keeps its hue.
- `docs/catalog-contract.md` documents the field; `CHANGELOG.md` `[Unreleased]`.

## Commands and results

| Command | Result |
| --- | --- |
| `unittest test_github_edition` | 12 tests OK |
| `unittest test_portal` | 24 run, 1 skipped; 2 errors in `setUpClass` of the Quarto portal suites: this container has Quarto 1.6.40, the suites require 1.11.9 (same on `main`) |
| `python -m handbook_toolkit --root . verify` | 5 checks, 0 problems |

## Known gaps

- The books' `read` branches show the bullets after each book's next final release on a toolkit
  that includes this change (toolkit release and template pin follow in their own changes).
- The field is set by hand in the catalog; listing it automatically from a release is a follow-up.
