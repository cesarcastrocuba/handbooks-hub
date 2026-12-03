# Change 0142 — Reader polish after the 0.21.0 editions

Implementer: Claude (hub coordinator). Reviewer: Codex. Branch `feat/0142-reader-polish` from `main`
`fe2d40c`. Decision: `HUB-DEC-058`.

## Owner request (2026-12-03)

After the 0.21.0 publication the Owner asked for a smaller book card, "Start reading" at the
Introduction, the chapter's section dots kept visible and horizontal on a phone, and a fix for a
section link that left the page blank on a desktop window narrowed to phone width. The Owner saw
mockups (artifact) before approving, and asked for one pull request with everything, including the
`STATUS.md` record of the 0.21.0 publication.

## Change

| Area | Files |
| --- | --- |
| Book card: title link, download icon, GitHub beside Release details | `render_data/portal/card.html`, `formats.html`, `portal.css`, `portal_markup.py` (icon) |
| Start reading opens the first front page that is not Document Control | `reading_site.py` (`first_reading_page`) |
| Phone section dots | `reading_site.py` (`chapter_header_html`), `render_data/html/reading.css`, `chapter-header.js`, `design.py` (three metrics) |
| No invisible section after a jump | `render_data/html/reading.css` (sections are not revealed), `page-transition.js` (reveal guard) |
| Docs | `docs/portal.md`, `docs/design.md`, `docs/operations-runbook.md`, `docs/decisions.md`, `CHANGELOG.md` |
| Status | `STATUS.md`: template `1.14.0` tag, sample `v0.6.5`, Solutions Architecture `v6.0.6`, catalog PR 219, portal run 47206154028 |

## Cause of the blank section

`reading.css` revealed `main section.level2` with `animation-trigger` and a view `timeline-trigger`.
Until the trigger fires, the animation waits at its first frame (`opacity: 0`). Reproduced in
Chromium 148 with `--enable-experimental-web-platform-features`: after a fast scroll, callouts
passed over stayed at opacity 0 with a paused animation. The exact click case the Owner saw was not
reproduced headless; the fix removes the whole-section reveal (the one that blanked "all the text")
and finishes any paused reveal in or above the viewport after `hashchange`, `resize`, `scrollend`
and `pageshow`.

## Tests

- `test_portal`: the card's title link, no button, the icon label with no text, the `Download`
  group name, the GitHub link and Release details in the card footer.
- `test_reading_site.ReadingSiteTests.test_start_reading_opens_the_first_front_page_after_document_control`.
- `test_reading_site.SidebarAndPhoneBrowserTests.test_phone_section_dots_follow_the_reader_and_a_jump_never_hides_text`:
  Chromium with the view-trigger flag, desktop to 390 px, a jump with each track link and two dots,
  nothing visible below 0.99 opacity, the current dot readable, 24 px targets, the jump stops below
  the row, and the row hides again at the top.

## Commands and results

| Command | Result |
| --- | --- |
| `test_reading_site.ReadingSiteTests`, `SidebarAndPhoneBrowserTests` (hub venv) | 25 tests OK |
| `test_portal...test_cover_opens_the_reading_site_and_source_links_the_repository` | OK |
| `visual_audit.py capture --strict` on the sample and portal built from this branch | 22 checks, 0 failed |
| Full `unittest discover` and `make verify-full` | running at commit time; result in the pull request |

## Known gaps

- The Solutions Architecture site is not built locally (one build at a time on the server); the CI
  `edition-preview` job builds it.
- The heading-level jumps and the 131 figures without `fig-alt` need the Owner's desktop Word check
  and stay for a later edition (`HUB-DEC-058`).
