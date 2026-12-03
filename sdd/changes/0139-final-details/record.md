# Change 0139 — Last details after the 0.20.0 editions

Implementer: Claude. Reviewer: a different agent (Codex). Branch `feat/0139-final-details` from
`main` `8c43396` (the merge of catalog PR 215).

## Decision

`HUB-DEC-056`: on 2026-12-03 the Owner sent screenshots of the published sites (search text split,
phone table rounding, the Chapters section open on a book's cover, empty space at the end of pages,
a book card that takes too much space). The coordinator proposed five fixes and the Owner approved
them ("Si por favor"), asking for a screenshot of the card first.

## Findings and fixes

| # | Finding (measured on the live sites) | Fix |
| --- | --- | --- |
| 1 | Opening a search result marks the query with Quarto's `<mark>`. In a flex row (the questions page) each text node is a flex item, so the row gap split the word: "Licen" and "sing" 12 and 44 px apart. Palette excerpts could start mid-word ("…roposes"). | `search-palette.js` wraps the inline run around each mark in one span, watching for marks for 3 s after load (Quarto drops `?q=` before page scripts run). Marks in the content have no inset and use the palette's tint. Excerpts start and end on whole words. |
| 2 | Phone table inside a callout: the scroller kept the callout's last-child padding and the table's margin, a 16–20 px band under the last row. With a fallback font at 360 px the table is 2–6 px wider than the scroller; a classic scrollbar then sat over that band and, with `overflow-y: auto`, could cut the last row. | The scroller scrolls only sideways (`overflow-y: hidden`) and hugs the table (no inner padding, no table margin); the space after it moves to the scroller. Rules use `:not(#handbook-no-scroller)` to outrank the change `0136` callout table rules. |
| 3 | A book's cover opened the Chapters section (a change `0136` rule). | The cover opens the first section, front matter, where its Next link leads. |
| 4 | Quarto keeps a `minmax(60px, max-content)` row for Back/Next where there is none (portal) or it is hidden (phones), keeps empty footer columns, and adds a 3em gap above the footer text on phones. | The row takes its content's height, empty footer columns are hidden and the phone gap goes. Content to footer text: portal 43 px (was about 100), phone chapter 31 px (was about 180). |
| 5 | The book card took about 455 px on desktop with seven blocks and empty space at the end. | Compact card: no topic tags; one byline with authors, version and date; "Read handbook" beside the GitHub link; one row of download links; Release, Manifest, Checksums and the licence note behind "Release details" (chevron rotates only without reduced motion; the summary inherits the card colour, Bootstrap's grey was 3.33:1 in dark). The card title's anchor icon is hidden: it pushed short titles onto a second line. 326 px on desktop. Links are separated by spaces so the search index reads words. |

## Files

| File | Change |
| --- | --- |
| `render_data/portal/card.html`, `portal_markup.py` | Compact card; `tag.html` removed; `chevron` icon; download links joined with spaces. |
| `render_data/portal/portal.css` | Card byline, actions, download row and release disclosure; card title anchor hidden. |
| `render_data/html/search-palette.js` | Whole-word excerpts; marked words kept whole. |
| `render_data/html/handbook.css` | Content marks; phone table scroller; end-of-page row and footer. |
| `site_chrome.py` | The cover opens the first sidebar section. |
| `tests/test_site_chrome.py`, `tests/test_portal.py`, `tests/test_reading_site.py` | Cover opens the first section; compact card; the phone table scroller hugs its table in Chromium, Firefox and WebKit. |
| `docs/portal.md`, `docs/design.md`, `docs/operations-runbook.md`, `docs/decisions.md`, `CHANGELOG.md` | Card, cover section, `HUB-DEC-056`. |

No PDF or Word builder changes.

## Commands and results

| Command | Result |
| --- | --- |
| `python -m unittest test_portal test_reading_site test_site_chrome test_design_conformance test_visual_audit test_stars` (hub venv) | First run: 3 failures and 1 error, all fixed (a legacy-engine authors assertion, the table selector that needed `#quarto-content`, the old `.tag` check, an unguarded transition in an earlier run). The rerun of the failing tests and of `PhoneTableBrowserTests`, `SidebarAndPhoneBrowserTests` and `test_design_conformance`: 29 tests OK. |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` |
| `visual_audit.py capture --strict` on a local sample and portal build | 22/22 after the summary colour fix (it first failed `H1-text-contrast` on "Release details" in dark, 3.33:1) |
| Playwright checks on the local build | Cover opens front matter (1440, 390); content-to-footer gaps as above; callout table scrollers 0 px band, `overflow-y: hidden`, no clipping at 360 px with the web font blocked and at 390 px; marks on the questions page 0 px gap. |

`make check` on the final tree was not run locally; the CI runs it.

## Known gaps

- The release of toolkit `0.21.0`, the template and the book editions follow, each with the
  Owner's approval.
