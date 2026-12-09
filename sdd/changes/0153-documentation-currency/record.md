# Change 0153 — Documentation currency after toolkit 0.22.2 and the trilogy listing

Implementer: Claude (project thread). Reviewer: the Owner or an independent agent, on the pull request.
Branch `claude/project-thread-n8c4un` from `main` `edd4919`. Requested by the Owner on 2026-12-09 as a
review of every published repository's documentation before the GitHub Markdown work.

## Change

- `README.md`, `docs/design.md`, `docs/architecture.md` and `STATUS.md` (Toolkit row) still called
  toolkit `0.22.2` prepared with its tag pending. The tag `toolkit-v0.22.2` exists at `cca0775`
  (2026-12-06, `HUB-DEC-061`); the four files now say so.
- `STATUS.md` (Publication row) listed only the sample and the Solutions Architecture reading sites,
  with a version that was no longer current. It now lists the four reading sites and points to
  `catalog/catalog.json` for the edition each serves, so a catalog update cannot make it stale.

No toolkit code, template, profile or catalog change.

## Commands and results

| Command | Result |
| --- | --- |
| `make verify-full PYTHON=.venv/bin/python` | `VERIFY (full): 7 check(s), 0 problem(s)`, including `documentation currency: OK` |
| `python -m unittest discover -s tools/tests -p test_doc_currency.py` | 12 tests, OK |
| `make test` | not run here; CI is the gate |

## Known gaps and follow-up

- The documentation-currency check passed on `main` although the files called a tagged release
  pending: it compares prose with `tools/pyproject.toml` and the template pin, not with git tags.
  A follow-up toolkit change will compare "pending" wording with the tags and give books the same
  check in their own `make check`.
