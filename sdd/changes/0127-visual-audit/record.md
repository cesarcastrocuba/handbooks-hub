# Change 0127 — Design-contract capture and checks

Implementer: Claude. Reviewer: a different agent (Codex or Agy). Branch `feat/visual-audit` from
`origin/main` `31d5830`.

Write set:

- `tools/scripts/visual_audit.py` and `tools/tests/test_visual_audit.py`;
- `.github/workflows/ci.yml`;
- `docs/operations-runbook.md` and `CHANGELOG.md`;
- this record.

## Context

On 2026-12-02 the Owner reported several design problems on the published sites:

- the hub home differs from the guide pages;
- the chapter introduction looks wrong on desktop;
- the phone bottom bar overlaps during page changes;
- the top menus change;
- there is no way back to the hub;
- search uses another type and size.

A visual and code audit followed: 53 screenshots of the live sites and a code reading of
`render_data/html` and `render_data/portal`. It found 19 problems. The Owner approved the whole
plan of seven pull requests ("apruebo todo dale caña"). This change is the plan's first step. It is a
safety net that changes no page: every later step shows its before and after, and a check guards
each finding.

## Change

`tools/scripts/visual_audit.py capture --book SITE --portal PORTAL --output DIR` serves both sites
from one local origin, the way they are published.

It records screenshots:

- the portal home, a portal guide, the book home and two consecutive chapters, at 1440x900 and
  390x844, light and dark;
- the chapter and the guide with JavaScript disabled;
- the search palette with a real query, at both widths;
- a contact sheet of the native chapter-to-chapter navigation, sampled every 50 ms from the first
  frame that changes, at both widths.

It measures these checks in Chromium (`checks.json`):

| Check | Finding it guards |
| --- | --- |
| `A1-chrome-without-js` | The phone bar exists and the Quarto header is hidden before any script runs |
| `A2-bars-own-transition-layer` | The phone bars have two distinct view-transition names that no other rendered element uses, and a real page-to-page transition becomes ready at both widths |
| `A3-sidebar-without-js` | The book sidebar groups and counts are in the built markup |
| `A4-hub-link-on-phone` | Every book page at 390 px has a hub link that is visible, opaque and on top, either at once or after a real (hit-tested) click on the visible menu control; a covered control counts as unreachable |
| `A5-same-phone-bar` / `A5-search-on-phone` | One phone bar on all pages: the same controls by role (menu, title, search, theme) in the same order, whatever their labels; with search |
| `B1-same-title-scale` | The portal home and guide `h1` use one size and weight |
| `B2-loaded-font-weights` | Every weight used by visible headings and controls is a loaded face |
| `C1-rail-title-size` | The chapter rail label is not larger than body text |
| `C2-track-fits` | The chapter section track neither overflows nor clamps a label at 1440 px |
| `C4-no-mono-in-chrome` / `D1-no-mono-in-palette` | The monospace face is used only for code |
| `D1-palette-mark-padding` / `D1-palette-title-size` | Search highlights do not split words; result titles stay near body size |
| `E2-sidebar-no-duplicate-title` | The sidebar does not repeat the book title |
| `G-no-horizontal-scroll-on-phone` | No phone page scrolls sideways, in light or dark |

`KNOWN_GAPS` lists the checks that toolkit `0.18.0` fails. With `--strict`, the run fails on any
other failing check, and on a listed gap that now passes. `compare --before --after` writes
side-by-side sheets and changed-pixel ratios for two captures.

The sample `edition-preview` builds the Quarto portal and runs the capture with `--strict`. The
result is uploaded with the existing `edition-preview-sample` artifact, under `visual-audit/`.

Finding B3 (the zero star count) is not a browser check. A local build has no star count, because
the count needs the GitHub API. The portal step guards it with a unit test.

## Evidence

The capture was run locally on the sample `5e313fb` and on the portal built from this branch. The
sample was built with `build-book --preview --version 0.6.3-preview --no-optimize`, using toolkit
`0.18.0` from `31d5830`; the build took 2 min 21 s.

| Command | Result |
| --- | --- |
| `visual_audit.py capture ... --strict` | exit 0, 58 s; 15 known gaps fail, `G-no-horizontal-scroll-on-phone` passes |
| `visual_audit.py compare` of the capture with itself | 30 screenshots, 0 changed |
| `python -m unittest test_visual_audit` | 8 tests OK |

Measured values that confirm the audit on the sample build:

- the rail title is an `H2` at 24 px against a 15 px body;
- the track label "Worked Example — Diagnosis Before Rewrite" is clamped;
- the palette highlight has 11.2 px of horizontal padding, and result titles are 20 px;
- the Inter faces loaded are 400 and 700, while the pages use weight 600;
- without JavaScript the chapter shows the Quarto header and no phone bar;
- the phone bars have `view-transition-name: none`.

`transition-phone-before.png` is the 390 px contact sheet. Its labels are offsets from the first
compositor frame that differs from the resting page, not from the click, and they move between
runs with parse time. In this capture the Quarto header replaces the phone bar and the bottom bar is
missing for several frames (from about 300 to 550 ms; a later capture by the reviewer showed it from
200 ms). The phone bar returns only once the new page's script has run.

Local runs: `make check PYTHON=<hub venv>` exited 0 (unit tests and fast validators). `make full`
was not run locally; the CI `checks` job runs it.

## Known gaps

Fifteen checks fail by design until the later steps fix them:

- PR 2: tokens and contract (B2, plus the code findings F1 and F2);
- PR 3: build-time chrome (A1–A5, E2);
- PR 4: the chapter header (C1, C2, C4);
- PR 5: the palette (D1);
- PR 6: the portal home (B1, B3);
- PR 7: the edition status (E1).

The capture runs in Chromium only, because cross-document view transitions exist only there.
