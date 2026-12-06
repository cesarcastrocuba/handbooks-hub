# Change 0149 — Record the accessibility editions (sample 0.6.8, Solutions Architecture 6.0.9)

Implementer: Claude (hub coordinator). Reviewer: Codex. Branch `docs/0149-publication-a11y` from
`main` `3f6b4fb`. No new hub decision: the editions are book decisions (sample `DEC-040`, Solutions
Architecture `DEC-037`) on the released toolkit 0.22.1.

## Change

`STATUS.md` only. It records the publication of two content editions that fix accessibility gaps:

- Solutions Architecture `v6.0.9`: every one of the 131 figures carries a written text alternative
  (`fig-alt`, the Word `descr`), and the Document Control subsections are level-2 headings so the
  heading outline skips no level. Book PR 53 merged as `3c8190d`; release run 47579415539, 9 assets,
  latest.
- Sample `v0.6.8`: the Document Control subsections are level-2 headings. Sample PR 43 merged as
  `7491325`; release run 47579418490, 7 assets, latest.
- The Owner checked both preview DOCX files in desktop Word and approved both tags on 2026-12-05.
  The previews were attached to draft releases, which were deleted after publication.
- Catalog: `catalog-update` dry run 47581457237 failed with "live reading asset differs" because
  GitHub Pages still served the previous SA image (`ch02-decision-tiers.png`) two minutes after the
  deploy; the live image matched the release on re-check, dry run 47581649535 passed and real run
  47581899579 opened catalog PR 229 (Codex CLEAN at `6c7239f`), merged as `3f6b4fb`.
- Portal: run 47631135600 passed build, deploy and verify; the live portal shows `v0.6.8` and
  `v6.0.9`.

No code, template, portal page or decision changes.

## Commands and results

| Command | Result |
| --- | --- |
| `gh release view` for both tags, `gh api .../releases/latest` | 9 and 7 assets; both tags are latest |
| `sha256sum` of the released and the live `ch02-decision-tiers.png` after the failed dry run | equal (`7c87230…`) |
| `gh run view 47631135600` | build, deploy and verify succeeded |
| `curl` of the live portal | 11 × `v0.6.8`, 13 × `v6.0.9` |
| `make check` (hub venv) | passed; `VERIFY: 5 check(s), 0 problem(s)` |

## Known gaps

- None for this change. The book repositories record their own publication in their own pull
  requests.
