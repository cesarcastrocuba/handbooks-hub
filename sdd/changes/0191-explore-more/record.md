# 0191: Explore, second part (tools, patterns and decisions, figures and tables, videos and audio, map)

## Change

Phase 3b of the shared library. `docsite/explore_more.py` reads more from each catalog book's
release source in `python -m docsite fetch-books` and writes six pages under Explore:

| Page | Read from | Covers today |
| --- | --- | --- |
| Tools | `library/products.yaml` and the books' `{product=}` spans | 22 products, Enterprise AI Governance |
| Patterns and decisions | the catalogue appendices (tables headed Pattern, Anti-pattern or Decision; last column Section/See) | all 12 books: 489 patterns, 942 anti-patterns, 1,285 decisions |
| Figures and tables | figures (an image line whose caption starts "Figure N —" and whose label starts `fig-`), image shown from the book's reading site | all 12 books: 1,610 figures |
| Tables | captioned tables (`: caption` after a table) | all 12 books: 1,243 captioned tables |
| Videos and audio | `media.lock.json` (English), edition taken from the release tag of each file | the books whose listed edition has media: 70 videos and 70 audio episodes today (SA, SW, EA) |
| Library map | catalog series and each book's numbers, case site and shared-records status | all 12 books |

Each page says which books it covers, taken from the data. Tools reads as dated market examples, not
recommendations (the books are product-agnostic). The Explore menu gains the five entries; the order
of the site's sections follows change 0190.

## Evidence

- `python -m pytest -q tests`: 96 passed, 80 subtests passed (new `tests/test_explore_more.py`).
- `ruff check --select E4,E7,E9,F scripts tests docsite`: clean.
- `python -m docsite fetch-books --ref enterprise-ai-governance-handbook=main` (12 books), then
  `python -m docsite build` and `check`: 0 problems. The six pages rendered locally with Quarto 1.11.9.
- Screenshots on desktop and phone. The book sites cannot be reached from the build container, so the
  figure images were served from the local book checkouts at the same paths; the live addresses
  were not opened.

## Known gaps

- Videos and audio count what the catalog lists. With the catalog of hub main (SEC, SSD and DIR at
  1.13.1, PR 323) the page shows 142 videos and 142 audio episodes in six books (checked locally).
  On this branch the security books are still listed at 1.13.0, which has
  no `media.lock.json`; their 1.13.1 media appear once the catalog lists 1.13.1 (72 more each).
- Tables without a caption (about two thirds of the 3,800 counted) are not listed.
- Patterns with the same name in several books are joined by name only (27 today).
- Product records exist only for Enterprise AI Governance; the other books' market tables join at
  their next edition.
- The patterns page is large (about 1.4 MB of HTML); split by book later if it proves slow.

## Owner feedback (2026-12-28 23:39Z and 23:44Z)

- Each figure has an enlarge button in its corner (a dialog with the figure and its caption);
  figures keep their transparent background, as in the books.
- Patterns and decisions explains what a pattern, an anti-pattern and a decision are.
- Every Explore page, list or entry, opens with the same "About this page" block: what it is and
  where its data is read from (`explore.ABOUT`, `explore.about`).
- New Chapters page: every chapter and appendix of the 12 books, from each book's section index.
- The Library map's numbers open their list narrowed to the book (`figures.html#book=…`; the lists
  read the book from the address).
- Tables lists every table the book's numbers count (3,803), a table without a caption by its
  columns, so the map's count and the list agree.
- Videos and audio shows one card per episode with its poster; video and audio play in a dialog.
