# Change 0145 — Search highlight breaks the chapter rail

Implementer: Claude (hub coordinator). Reviewer: Codex. Branch `fix/0145-search-highlight-rail` from
`main` `eec45d1`.

## Owner report (2026-12-04)

On a phone, the Owner searched "Archi" from a chapter and opened a result: the "Use this chapter
when" items were misaligned and overlapping.

## Cause

Reproduced on the live Solutions Architecture site (`ch01-architecture-requirements.html?q=Archi`,
390 px). Quarto marks the match with `<mark>`; inside a grid row, change `0139` wraps the inline run
around the mark in `span.search-match-run` so the word stays whole. The rail item is a grid of a box
`span` and the text, and the rule `.handbook-chapter-rail li span` gave every `span` in the item the
box's width, height and border. The run became a 14 px box: one word per line, drawn over the next
item.

## Change

| Area | Files |
| --- | --- |
| Rail item: named box and text elements; only the box is styled | `reading_site.py` (`chapter_header_html`), `render_data/html/handbook.css` |
| Regression test | `tools/tests/test_chapter_header.py` (`test_search_highlight_keeps_the_rail_text_whole`) |
| Docs and status | `docs/design.md`, `CHANGELOG.md`, `STATUS.md` (also the 0.22.0 publication: template `1.15.0` tag, sample `v0.6.6`, Solutions Architecture `v6.0.7`, catalog PR 223, portal run 47245244672) |

No PDF or Word builder changes, so no desktop Word check is needed.

## Same-class audit

Every CSS selector in `render_data/html/*.css` that styles a bare `span` was checked:
`.sourceCode span` (code, not marked), `.handbook-phone-nav .handbook-phone-next span` (outside the
document content the highlighter walks) and `.handbook-track-item span` (the mark's parent is the
`span` itself, which is inline, so no run is added; only wrapping rules). The portal checklist styles
`.check-box` by class. The live audit below checks the rendered result.

## Evidence

- New test fails on `main` (`share 0.043 not greater than 0.7`: the text took 4 % of the row) and
  passes with the fix.
- `make check` (hub venv): 821 tests OK; `VERIFY: 5 check(s), 0 problem(s)`.
- Live audit of every page of both reading sites, before the fix (Playwright Chromium, 390 px and
  1280 px, queries `archi`, `decision`, `use`, `table`): every flagged mark or run (text wider than
  its box, a bordered run, or a long run under a quarter of its parent's width) is in the rail;
  nothing else in the content breaks. The flags cover 44 page and query pairs at both widths in the
  Solutions Architecture Handbook and both widths in the sample. One network error stopped the first
  pass over the sample at 1280 px; a rerun with retries completed it.
- The deployed sites keep the bug until the books are rebuilt with the toolkit release that carries
  this change.
