# Change 0150 — Read marks per site, not per folder

Implementer: Claude (DocForge coordinator). Reviewer: an independent agent (see the pull request).
Branch `fix/0150-read-marks-per-site` from `main` `844cb15`. No new decision.

## Owner report (2026-12-06)

On the DocForge site, a Get started page showed its green read mark after being read, and the mark
disappeared when the reader moved to the next page.

## Cause

`reading-nav.js` stored the read pages in `localStorage` under `handbook-read:` plus the folder of
the current page. A book keeps every chapter in one folder, so one key served the whole book. A
site with pages in subfolders (DocForge: `getting-started.html` at the root, `concepts/core.html`
in `concepts/`) wrote and read a different key per folder: a page read at the root showed as unread
from `concepts/`.

## Change

| Area | Files |
| --- | --- |
| The key is the site root that Quarto's `<meta name="quarto:offset">` names; without it, the folder as before. Marks saved under the old folder key are merged on load. | `render_data/html/reading-nav.js` |
| Regression test: appendix `c` of the probe book moves to `more/`; a page read at the root shows as read from `more/c.html`, with one storage key | `tools/tests/test_reading_site.py` (`test_a_page_in_a_subfolder_shows_the_marks_of_the_whole_site`) |
| Docs | `docs/design.md`, `CHANGELOG.md` |

A book whose chapters all sit at its root keeps the same key as before: nothing a reader saved is
lost.

## Commands and results

| Command | Result |
| --- | --- |
| `python -m unittest test_reading_site.SidebarAndPhoneBrowserTests` (hub venv, from `tools/tests`) | 12 tests OK |
| The new test against `main`'s `reading-nav.js` | fails, as expected |
| `make check PYTHON=<hub venv>` | 822 tests OK; template and verify checks OK |

## Known gaps

- Books, the template and DocForge get the fix when they pin the toolkit release that carries it.
