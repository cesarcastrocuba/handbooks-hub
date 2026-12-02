# Change 0129 — Shared scale, role names and Inter SemiBold

Implementer: Claude. Reviewer: a different agent (Codex or Agy). Branch `feat/0129-design-scale`,
stacked on `feat/visual-audit` (change `0127`). This is step 2 of the design plan the Owner approved
on 2026-12-02 ("apruebo todo").

Write set:

- `tools/src/handbook_toolkit/design.py` and `render_resources.py`;
- `render_data/html/handbook.css`, `reading.css`, and `render_data/fonts/inter/Inter-SemiBold.{ttf,woff2}`;
- `tools/tests/test_portal.py` and `.github/workflows/ci.yml` (packaged web-font count, 7 to 8);
- `semibold-phone-before-after.png`;
- `tools/scripts/subset_web_fonts.py` and `tools/scripts/visual_audit.py`;
- `tools/tests/test_design_conformance.py`;
- `docs/design.md`, `NOTICE.md` and `CHANGELOG.md`;
- this record.

## Context

The design audit ([change 0127](../0127-visual-audit/record.md)) raised three findings about code and type:

- **F1.** `handbook.css` used 49 numbered placeholders (`{{book-metric-0}}` … `{{book-metric-49}}`)
  111 times. The name did not say what a value was for, so every change invented its own size.
- **F2.** `z-index` values were scattered numbers: 1, 1050, 1055, 1100, 2000 and 3000.
- **B2.** The pages use weight 600, but only Inter 400 and 700 were packaged. A 600 heading
  rendered as synthetic or real bold, so the portal home (700) and the guides (600) looked the same
  weight while the tokens said otherwise.

The audit also proposed `@layer` for the specificity conflict with Quarto. It is not adopted. Quarto's
Bootstrap stylesheet is unlayered, and unlayered rules beat every layered rule, so layering our
stylesheet would lose every tie that it wins today. The chapter-header fix (step 4) uses a label
element and `:where()` instead.

## Change

- **Role names.** `BOOK_METRICS` keys are now role names, for example `gap-md`, `rule`,
  `text-small`, `bp-phone`, `touch-target` and `palette-width`. Every value is unchanged. The
  unused `book-metric-2` (`0.94rem`) is dropped.
- **Shared scale.** `SCALE` and `scale_css()` add space, text, weight and layer custom properties.
  They are prepended to `book_layout_css()` and `reading_css()`, so every book and portal page
  carries them. `docs/design.md` has a new "Shared scale" section with the chrome rules:
  - monospace only for code;
  - labels are not headings;
  - `z-index` only through `--z-*`;
  - three weights.
- **Layers.** Every `z-index` in `handbook.css` and `reading.css` now uses a `--z-*` property with
  the same value.
- **Inter SemiBold.** `Inter-SemiBold.ttf` is the static `extras/ttf` file of the Inter 4.1
  release. The archive hash `9883fdd4…6b11e` matches the one recorded in `subset_web_fonts.py`, and
  `Inter-Regular.ttf` from the archive is byte-identical to the committed file.
  - `subset_web_fonts.py` gains the pair. Rerunning it regenerated the eight WOFF2 files, and the
    seven existing ones are byte-identical.
  - `WEB_FONTS` declares weight 600. `RENDER_RESOURCES` stages only the WOFF2, so the Typst and
    Word font sets are unchanged.
- `visual_audit.py` removes `B2-loaded-font-weights` from `KNOWN_GAPS`.
- The conformance test is extended to check:
  - no numeric `z-index`;
  - every `--z-*` used exists in the scale;
  - no role name ends in a number;
  - Inter 400, 600 and 700 are packaged.

The portal page `design.qmd` is unchanged. `portal_design.py` builds it from `tokens.json` (colours,
contrast pairs, callouts and type roles), and none of those values changes here. The scale lives in
`design.py` and is documented in `docs/design.md` "Shared scale"; it reaches the portal page when a
later change moves a token-backed component onto it.

## Evidence

The sample `5e313fb` was built twice with `build-book --preview --version 0.6.3-preview
--no-optimize`: once with this branch, once with `main` `31d5830` as the baseline. Each was
compared with `visual_audit.py`.

| Check | Result |
| --- | --- |
| `visual_audit.py capture --strict` | exit 0; `B2-loaded-font-weights` passes; the 14 remaining known gaps fail as listed |
| PDF fonts (`pdffonts`, sorted) | identical to the baseline |
| PDF text (`pdftotext`) | byte-identical; 62 pages in both |
| `visual_audit.py compare` | 27 of 30 screenshots change, all through the real 600 face |
| Unit tests: `test_design_conformance`, `test_design`, `test_web_lists`, `test_visual_audit` | 51 OK before the rebase onto PR 201 `25f2703`; 58 OK after it (the reviewer's run on `afa9b37`) |

In the compare, a 600 heading or label is now lighter than the synthetic bold it replaced. The
largest change is the phone chapter page (18 %): the chapter title fits on one line and the page
moves up. `semibold-phone-before-after.png` shows it.

The role-name rename and the `--z-*` replacement change no value. The expanded
`book_layout_css()` and `reading_css()` of this branch were compared with those of `31d5830`, with
each `var(--z-*)` replaced by its scale value and the prepended scale block removed. The two texts
are identical (1,062 lines). The pixel changes therefore come from the font face alone.

`make check` and `make full` results are in the pull request.
