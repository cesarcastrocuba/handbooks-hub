# Change 0132 — Search palette on the shared scale

Implementer: Claude. Reviewer: a different agent (Codex or Agy). Branch `feat/0132-search-palette`,
stacked on `feat/0131-chapter-header` (change `0131`). This is step 5 of the design plan the Owner
approved on 2026-12-02 ("apruebo todo").

Write set: `render_data/html/handbook.css`, `tools/scripts/visual_audit.py`, `docs/design.md`,
`CHANGELOG.md` and this record.

## Context

Audit finding D1: the palette (change `0119`) looked like another product.

- Result titles were 20 px display type against a 15 px body.
- The matched-term highlight had 11.2 px of horizontal padding, which opened gaps inside words.
- The close key (`esc`), the group counts, the key hints and the total used the monospace face.

## Change

- Result titles: `--font-sans`, `--text-md` (16 px) and `--weight-medium`.
- The highlight keeps the warning tint and the `text` colour, but has no padding and no radius.
  `box-decoration-break: clone` keeps a wrapped highlight continuous.
- The close key, the counts and the footer use the sans face with `tabular-nums`.
- `visual_audit.py` removes the three D1 checks from `KNOWN_GAPS`; only B1 remains.

The palette's behaviour, markup and script are unchanged.

`test_visual_audit` now patches `KNOWN_GAPS` in the verdict tests. Those tests checked the verdict
logic by taking two real gaps, and with one gap left they could not run.

## Evidence

The sample `5e313fb` was built with this branch (it includes `0130` and `0131`) and captured with
`visual_audit.py capture --strict`.

| Command | Result |
| --- | --- |
| `visual_audit.py capture --strict` | exit 0. Every check passes except the known gap `B1-same-title-scale` (step 6). |
| D1 detail | highlight padding 0 px; titles 16 px against a 15 px body; no monospace text in the palette |
| `unittest test_search_palette test_visual_audit test_design_conformance` | 29 tests OK (the palette runs in Chromium, Firefox and WebKit) |

`palette-desktop-after.png` is the 1440 px palette with "chapter" typed.

`make check` and `make full` were not run locally; the CI `checks` job runs them.
