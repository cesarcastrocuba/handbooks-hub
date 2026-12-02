# Change 0126 — Record the 0.18.0 releases

Implementer: Codex. Reviewer: a different agent. Branch `docs/0126-releases-0.18.0`
from `origin/main` `c4a4679989e52d1c2d6807e8482afa89a6485b08`, after catalog PR 199 merged.

## Context

Template 1.11.0 and both book editions were published after change `0125`, but the hub still
called the template tag pending and named older editions as current. This documentation-only
change follows changes `0114` and `0117` and closes the evidence-table and stale-edition
follow-ups from Antigravity's PR 198 review.

## Change

- Record the template mirror tag, export parity and current sample/SA editions in `STATUS.md`.
- Replace pending template-tag statements in the README, architecture, design and changelog.
- Append the Owner's approval of all three tags to the existing `HUB-DEC-051` row.
- Replace change `0125`'s delegated evidence sentence with an attributed evidence table.
- Preserve dated release history. No toolkit, template, catalog or book source changes.

## Files

`STATUS.md`, `README.md`, `CHANGELOG.md`, `docs/architecture.md`, `docs/design.md`,
`docs/decisions.md`, `sdd/changes/0125-template-1.11.0/record.md` and this record.

Portal source pages need no edit: `agents.qmd` already names toolkit `0.18.0`, `stack.qmd`
already names template `1.11.0`, and the library is generated from catalog PR 199. No documented
behaviour or workflow changes. No full book build was run locally.

## Evidence

The Owner approved the three tags on 2026-12-02 ("Apruebo las tres"), as supplied in the task
handoff `/home/ubuntu/hub-agent-prompts/q-0126.md`. The merge comments on hub PR 198, SA PR 46
and sample PR 36 independently record the Owner's "Fusiónalos tú" authorisation on the same
date, the coordinator's merges and Antigravity's independent reviews. No new approval is inferred.

| Item | Verified evidence |
| --- | --- |
| Template 1.11.0 | [PR 198](https://github.com/cesarcastrocuba/handbooks-hub/pull/198), merge `b96ad3a2f180a65761f454bd1e1aaf81bd5e06e7`. `git ls-remote` returned tag object `81b8b7175fc4aec1f733f293ce088510a230abb5` and peeled mirror commit `df43b4b90fb0b3566ef92ba9499322dc6e2d2ecb` for `template-v1.11.0`. |
| Template parity | Archived `template/book` from hub `b96ad3a`; cloned mirror tag `template-v1.11.0` and archived its HEAD; `diff -r /tmp/hub-0126-evidence/source/template/book /tmp/hub-0126-evidence/mirror` returned exit 0, no differences. |
| Solutions Architecture | [Release v6.0.3](https://github.com/cesarcastrocuba/handbook-solutions-architecture/releases/tag/v6.0.3), published 2026-12-02T13:08:55Z; [run 46885661374](https://github.com/cesarcastrocuba/handbook-solutions-architecture/actions/runs/46885661374) succeeded from `0424d968b94d86ca2df2afcc2ddb445b8054bf59`, the merge of book PR 46. |
| Sample | [Release v0.6.2](https://github.com/cesarcastrocuba/handbook-sample-01/releases/tag/v0.6.2), published 2026-12-02T12:55:54Z; [run 46885666822](https://github.com/cesarcastrocuba/handbook-sample-01/actions/runs/46885666822) succeeded from `5e313fb497049682d67a4269dad4bf4fa8e92e9c`, the merge of book PR 36. |
| Catalog | [Dry run 46888571008](https://github.com/cesarcastrocuba/handbooks-hub/actions/runs/46888571008) succeeded. [Real run 46888918904](https://github.com/cesarcastrocuba/handbooks-hub/actions/runs/46888918904) succeeded on attempt 2. Attempt 1 failed release verification with `download destination must resolve only to public unicast addresses` for both books, consistent with the transient DNS failure reported in the handoff. |
| Catalog merge | [PR 199](https://github.com/cesarcastrocuba/handbooks-hub/pull/199) merged at `c4a4679989e52d1c2d6807e8482afa89a6485b08`; CI [46892164831](https://github.com/cesarcastrocuba/handbooks-hub/actions/runs/46892164831) succeeded. Both catalog entries now name the new releases. |

## Commands run and results

| Command | Result |
| --- | --- |
| `gh pr view 199 --json state,mergeCommit` | MERGED; `c4a4679989e52d1c2d6807e8482afa89a6485b08`, verified before branch creation. |
| `git ls-remote https://github.com/cesarcastrocuba/handbooks-template.git 'refs/tags/template-v1.11.0*'` | Tag object and peeled commit listed above. |
| `gh pr view 198 --json mergeCommit,comments,statusCheckRollup` and book PR 46 / sample PR 36 equivalents | Merge commits, independent review evidence and coordinator authorisation confirmed. |
| `gh run view` for the release, catalog and PR 198 CI runs; `gh api .../actions/runs/46888918904` | Successful conclusions; API returned `run_attempt: 2` for the real catalog run. |
| `gh release view v6.0.3` / `v0.6.2` in the respective repositories | Both published, non-draft releases. |
| `make check PYTHON=/home/ubuntu/github/hub-0126-venv/bin/python` | Intentionally interrupted during artifact-building tests to use the task's explicitly permitted focused gate; not claimed as passed. |
| `cd tools/tests && /home/ubuntu/github/hub-0126-venv/bin/python -m unittest test_doc_currency test_template test_portal test_cli` | 108 tests in 350.403s: 107 passed, one documentation-currency failure caused by formatting historical template 1.6.0 as a current version statement. Corrected the historical wording. |
| `cd tools/tests && /home/ubuntu/github/hub-0126-venv/bin/python -m unittest test_doc_currency` after correction | 12 tests in 0.049s, OK. All four requested modules are covered: the other three passed in the preceding run. |
| `python tools/scripts/export_template.py --output /tmp/hub-0126-evidence/export` and `diff -r /tmp/hub-0126-evidence/export /tmp/hub-0126-evidence/mirror` | 22 files exported; identical, exit 0. `git diff b96ad3a HEAD -- template/book` is empty. |
| `gh run view 46895489812 --json status,conclusion,jobs`; `curl -fsSL` of the portal and both book homepages | Portal build, deploy and verify succeeded; portal HTML contains `v0.6.2` and `v6.0.3`; book homepages contain `0.6.2` and `6.0.3`, respectively. |
| `make verify-full PYTHON=/home/ubuntu/github/hub-0126-venv/bin/python` | `VERIFY (full): 7 check(s), 0 problem(s)`. |

## Known gaps

- This change verifies release/run metadata and template parity, not a fresh download and checksum
  audit of every book asset; the successful release and catalog workflows provide that evidence.
- The original tag-approval chat is supplied by the coordinator's task handoff; GitHub merge
  comments corroborate merge authorisation, not the separate tag-approval quote.
- Portal deployment and verification run 46895489812 succeeded before this change was committed.
- The change's own CI result is reported with the pull request; no CI-evidence-only commit follows.
- Independent review and Owner merge remain pending; this implementer does not review or merge.
