# Change 0125 — Template 1.11.0 and HUB-DEC-051

Implementer: the coordinator (Claude Code), because the OpenCode workers ran out of credit on
2026-12-02. Reviewer: a different agent. Branch `release/0125-template-1.11.0` from `main` `76e6cbd`.

## Owner decisions

On 2026-12-02 the coordinator asked two questions in the chat after PR 197 (toolkit `0.18.0`)
merged. The Owner answered:

- "Apruebo la etiqueta". This approves the tag `toolkit-v0.18.0` on `76e6cbdefc73d6b521a79d79c3e5836f15bd3a86`. The coordinator pushed it as an annotated tag, object `e6e73e03aabaa9e7aad86aa29e44e0b8c2f5a2b0`.
- "Template y ediciones nuevas". Template `1.11.0` pins `0.18.0`, and the sample and the Solutions Architecture Handbook each publish a new edition on `0.18.0`.

`HUB-DEC-051` records both answers. At preparation time the template and book tags still needed approval; the Owner subsequently approved all three on 2026-12-02 ("Apruebo las tres"). Change `0126` records their publication.

## Template 1.11.0

- `template/book/book.yaml`: `toolkit: "0.18.0"`.
- `template/book/requirements.txt`: pins hub commit `76e6cbdefc73d6b521a79d79c3e5836f15bd3a86` (`toolkit-v0.18.0`).
- `template/book/README.md`: the title and the pin statement say `1.11.0` and `0.18.0`.
- `template/book/publishing/_quarto.yml` already carries the search options of change `0119` since PR 191 (`597399f`). This is the only template-file change since `1.10.3` apart from the pin, so the release is a minor (`1.11.0`) and not a patch. The toolkit sets the same options at build time, so existing books keep working with `search: true`. This was Antigravity's Optional finding 3 on PR 197.

The standard profile stays `1.1.0`. No workflow changes.

## Other files

| File | Change |
| --- | --- |
| `tools/src/handbook_toolkit/render_data/portal/agents.qmd` | "Pinned toolkit 0.18.0" and the versions note. |
| `tools/src/handbook_toolkit/render_data/portal/stack.qmd` | Template row `1.11.0`. |
| `tools/tests/test_template.py`, `tools/tests/test_portal.py` | The template pin and the agents card assertion move to `0.18.0`. |
| `README.md`, `docs/architecture.md`, `docs/design.md`, `docs/implementation-plan.md` | Toolkit `0.18.0` tagged at `76e6cbd`; template `1.11.0` with its tag pending. |
| `docs/book-upgrade.md` | New "0.17.1 to 0.18.0" example. |
| `STATUS.md` | Toolkit row: merged and tagged; template row: `1.11.0` prepared, tag pending. |
| `CHANGELOG.md` | `[1.11.0] - 2026-12-02`. |
| `docs/decisions.md` | `HUB-DEC-051`. |

## After merge (coordinator)

1. With the Owner's tag approval, export the template (`tools/scripts/export_template.py`).
2. Replace the content of `cesarcastrocuba/handbooks-template` with the export and check it with `diff -r`.
3. Commit without a tool trailer.
4. Tag `template-v1.11.0`.
5. Book editions: one pull request per book that pins `0.18.0`. The tag of each edition needs the Owner's approval. It is HTML only, so no desktop Word check.

## Commands and results

| Evidence | Result |
| --- | --- |
| Implementer local `test_template`, `test_doc_currency`, `test_cli` ([PR 198](https://github.com/cesarcastrocuba/handbooks-hub/pull/198)) | OK; counts and timings were not recorded in the PR body. |
| Implementer local `verify --full` (PR 198) | 7 checks, 0 problems. |
| Antigravity independent review: `python -m unittest test_template test_doc_currency test_cli test_portal` | 108 tests in 261.093s, OK, 0 skipped ([review](https://github.com/cesarcastrocuba/handbooks-hub/pull/198#issuecomment-7345780516)). |
| Antigravity independent review: `handbook-toolkit --root /home/ubuntu/github/hub-rev198 verify --full` | 7 checks, 0 problems. |
| [PR 198 CI run 46878876150](https://github.com/cesarcastrocuba/handbooks-hub/actions/runs/46878876150), HEAD `9f1263e8d54dcf9d261368b2a416cd4cbb4c26ff` | All eight jobs succeeded, including template install and the three edition previews. |
| Template export from merge `b96ad3a2f180a65761f454bd1e1aaf81bd5e06e7` and `diff -r` against mirror `df43b4b90fb0b3566ef92ba9499322dc6e2d2ecb` (rechecked in change `0126`) | Identical; exit 0. Tag `template-v1.11.0`, object `81b8b7175fc4aec1f733f293ce088510a230abb5`. |

## Known gaps

- The template tag and book release tags were published after this change; change `0126` records the approval, mirror and release evidence.
- The `0123` payload-table wording and the scope of the `0121` changelog sentence (Antigravity's Optional findings 1–2 on PR 197) are accepted as they are: each entry is accurate for its change.
