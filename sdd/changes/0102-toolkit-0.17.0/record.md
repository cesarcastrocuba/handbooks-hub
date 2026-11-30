# Change 0102 — Toolkit 0.17.0

Implementer: oc10 (OpenCode). Reviewer and merger: a different agent. Branch
`release/toolkit-0.17.0` from `main` `7b7b845`. Release only: version files, `CHANGELOG.md`, the
Toolkit row and follow-ups of `STATUS.md`, and this record. No code change, no tag, no book repo.

## Included changes

Everything merged after `toolkit-v0.16.2` (tag `25fb801`):

| Change | PR / merge | What it adds |
| --- | --- | --- |
| `0093` | 159 / `f61c31d` | 44 × 44 px star links in both navbars, a bounded star-count pool, and the required `publication-build` step for every Quarto-gated test file. |
| `0094` | 160 / `ee347f5` | The portal guide pages use the library's full column (1135 px at 1280/1600, 947 at 992) with the body measure kept for prose. |
| `0095` | 161 / `311df87` | The Design page's in-page navigation chips are 44 × 44 px targets; width, measure, anchor and chip tests. |
| `0096` | 162 / `eea37fc` | Every guide grid keeps a readable text column at every width; phone cards stack the mark above the title. |
| `0097` | 163 / `d2e065b` | Reading-site tables on phones: whole words, 13 px text, a 5.25em cell floor, and a captioned table's wrapper that scrolls in Chromium, Firefox and WebKit with a classic edge shadow and a named keyboard-reachable region. |
| `0098` | 164 / `dfb6357` | No multi-column guide grid leaves a single card in its last row. |
| `0099` | 166 / `9cd0e59` | Book reading-site search and social metadata: per-page descriptions, a 1200 × 630 card, Open Graph, JSON-LD, and sitemap `lastmod`. |
| `0100` | 167 / `2dbcab0` | Scrollbar-safe guide breakpoints (880/1140 px) and count-independent pipeline layouts. |
| `0101` | 170 / `7b7b845` | Portal search metadata, social card, JSON-LD, sitemap lastmod dates and robots. |

The version is `0.17.0` because 0099 and 0101 add search and social features (a minor release).

## What books get

A book that pins `toolkit: "0.17.0"` gets:

- the new reading site: tables that keep words and headers whole, fit when they can, and scroll
  with an edge shadow and keyboard access in Chromium, Firefox and WebKit (change `0097`);
- per-page `description`, Open Graph and Twitter metadata, the per-book 1200 × 630 social card,
  Schema.org `Book`/`Chapter`/`WebPage` and `BreadcrumbList`, and a deterministic sitemap `lastmod`
  (change `0099`);
- the same PDF, Word, Markdown and source payloads. The `0097` record measured PDF and DOCX
  byte-identical base vs head in both books, and the `0099` review measured all payload hashes
  identical and every page byte-identical from `</head>` onward. Neither change writes manuscript
  content or print rules (`sdd/changes/0097-mobile-tables/record.md`,
  `sdd/changes/0099-book-seo/record.md`).

The portal itself (not a book) also gets the wider guide pages, 44 px chips and the portal SEO
metadata.

## Files

| File | Change |
| --- | --- |
| `tools/pyproject.toml` | `version = "0.17.0"`. |
| `tools/src/handbook_toolkit/__init__.py` | `__version__ = "0.17.0"`. |
| `tools/tests/test_build.py` | Build-fixture pin and its three replace strings move to `0.17.0`. |
| `tools/tests/test_cli.py` | The `version` output now reads `handbook-toolkit 0.17.0`. |
| `CHANGELOG.md` | `[Unreleased]` moves to `[0.17.0] - 2026-11-30` with the release summary; `[Unreleased]` stays empty. |
| `STATUS.md` | Toolkit row: 0.17.0 prepared and its Owner gates. Follow-ups: issues 168 and 169. |
| `sdd/changes/0102-toolkit-0.17.0/record.md` | This record. |

The in-repo template still pins toolkit `0.16.2` in `template/book/book.yaml` and in the VCS pin and
comment of `template/book/requirements.txt`; `README.md`, `template/book/README.md`,
`docs/book-upgrade.md` and the Template row of `STATUS.md` still name 0.16.2. Those are bumped by
the next template release after the tag; no book repository is touched here.

## Owner actions

1. Approve the tag `toolkit-v0.17.0`.
2. Register the deployed sites (the Solutions Architecture and sample reading sites and the portal)
   in Google Search Console. The new per-page metadata and sitemap lastmod dates are the reason;
   there is no code action in this PR.

## Follow-ups

- Issue 168: the `0100` record corrections (CI head, absolute `index.html` hash, breakpoint wording,
  duplicated pipeline modifier and the 15 px reservation proof).
- Issue 169: the `0097` table-wrapper follow-ups (inert focus stops on desktop, callout and bare
  tables without a wrapper role, the two long-word splits, and the test-isolation note).

## Version-only checks

The release changes no runtime code; `make check` and `make verify-full` are the evidence that the
bumped version, fixtures and changelog do not break the toolkit.

| Command | Result |
| --- | --- |
| `make check` | `Ran 718 tests in 933.035s` — `OK`; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)` |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` (documentation links and currency included) |

`NativeMotionBrowserTests` passed all three browser tests; no flake, no rerun.

## CI evidence

The release head `7874049` passed run `46338614016`; all eight jobs succeeded (`checks`,
`publication-build`, the three `edition-preview` jobs, `quickstart`, `template-install` and
`wheel-install`). The commit that adds this evidence is docs-only and changes no runtime file.

## Known gaps

- The template and documentation pins listed above are not bumped in this release PR; the next
  template release must set `toolkit: "0.17.0"` in `template/book/book.yaml`, change the VCS pin
  and the `toolkit-v0.16.2` comment in `template/book/requirements.txt`, update
  `template/book/README.md`, the hub `README.md` status line and the Template row of `STATUS.md`,
  add the upgrade example in `docs/book-upgrade.md`, and update the two `0.16.2` assertions in
  `tools/tests/test_template.py`.
- The two book repositories (`handbook-sample-01`, `handbook-solutions-architecture`) pin 0.16.2
  and are out of scope; they move on their own PRs after the tag.
- Google Search Console registration is a manual Owner action, not verifiable from this repository.
