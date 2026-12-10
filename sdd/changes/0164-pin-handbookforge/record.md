# Change 0164 — The hub pins HandbookForge and keeps the library only

Status: **Approved** (`HUB-DEC-066`; the Owner chose on 2026-12-10 to merge and tag the split chain
with green CI). Implementer: Claude (project thread). Reviewer: see the pull request. Branch
`claude/project-thread-zqf88z`.

Step 6 of change `0163`, for the hub.

## What changes

- `requirements.txt` (new) pins HandbookForge `0.25.0` at its full commit;
  `requirements-dev.txt` installs it. The Makefile runs the installed toolkit and the hub's own
  tests (`tests/`).
- Kept here, moved out of `tools/`: `scripts/update_catalog.py` and its tests, the issue-form tests
  and the `portal-pages` workflow tests (`tests/`, with a small `tests/support.py`).
- Removed: `tools/`, `profiles/`, `template/` (they live in HandbookForge with their history), and
  the `toolkit-release` and `clean-clone` workflows (HandbookForge has `release` and `clean-clone`).
  The `toolkit-v*` tags and the history stay, so older book pins keep installing.
- `ci` runs `make check`, `make full` and a portal preview built exactly as `portal-pages` builds it,
  and checks that the old guide URLs redirect to the HandbookForge site.
- `portal-pages` triggers on `catalog/**`, `requirements.txt` and itself; its `verify` job installs
  the pin before `site_check`.
- `catalog-update` calls `scripts/update_catalog.py`.
- Documentation: README, AGENTS, CONTRIBUTING, STATUS and the PR template describe the library; the
  documents that moved to HandbookForge are short "moved" notes; the catalog contract links the
  schema in HandbookForge; the runbook and portal notes say where toolkit procedures run now.

## Effect on readers

The portal keeps its URL, home, catalog and `llms.txt`. The guide pages (`how-it-works`, `create`,
`agents`, `publishing`, `contribute`, `stack`, `faq`, `design`) become redirects to the same pages on
<https://cesarcastrocuba.github.io/handbookforge/>. Every immutable edition's navbar link to the hub
still works.

## Evidence

In the pull request: the commands run and the CI results.
