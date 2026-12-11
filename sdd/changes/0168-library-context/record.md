# Change 0168 — Book cards and chapter summaries in the library, and HandbookForge 0.28.0

Status: **Proposed** (the Owner approved the design on 2026-12-11, options D1-D4:
<https://claude.ai/artifact/9Ze9bvHUtXCyqngQ9gYdj4>; `HF-DEC-006` in HandbookForge).
Implementer: Claude (project thread). Reviewer: see the pull request. Branch `feat/library-context`.

## What changes

- `requirements.txt` pins HandbookForge `0.28.0` (`v0.28.0`), which adds `handbookforge context`.
- `portal-pages` (and the `portal-preview` job of `ci`) run `handbookforge context library` after the
  portal build. For every catalog book it reads the latest release's `book-source.zip`, the same
  source the cross-book lock reads, and writes `context/<slug>/book-card.md`,
  `chapter-summaries.md` and `chapter-summaries.json`; `llms.txt` gets a **Context** section that
  links them.
- `docs/portal.md`, README, STATUS and CHANGELOG say so; `tests/test_portal_pages_workflow.py`
  checks the step.

## Effect on readers

The library page and its cards do not change: there are still three handbooks. The new files are
plain text for writing cross-book references and reviewing consistency, mostly read by agents
through `llms.txt`. No release, link or download changes; no book edition is needed.

## Evidence

In the pull request: the commands run and the CI results.
