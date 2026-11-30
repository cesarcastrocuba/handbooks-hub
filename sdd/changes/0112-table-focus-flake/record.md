# Change 0112 — Table focus test waits for the script

Implementer: oc7 (OpenCode). Reviewer and merger: a different agent. Branch
`fix/0112-table-focus-flake` from `main` `b054146`. Test-only: no reading-site, manuscript, PDF or
Word edition change, no version bump, tag or release, and no `STATUS.md` edit.

## Context

Issue #184 reports that `PhoneTableBrowserTests.test_only_overflowing_table_wrappers_are_tab_stops`
failed once on PR 182 in WebKit with `None != '0'` and passed on rerun (run `46511887618`). The test
changed the viewport to 390 px and waited a fixed 250 ms before reading `tabindex`. In WebKit the
`table-scrollers.js` `resize` handler and `ResizeObserver` callback could run after the test read the
attribute. Change `0104` introduced the script and the test; the product behaviour is correct.

## Change

- Add `PhoneTableBrowserTests.wait_for_table_marks(page)`, which calls `page.wait_for_function` and
  returns only when every `.handbook-table-scroller` matches the script's contract for the current
  layout: an overflowing wrapper has `tabindex="0"` and `role="region"`, and a fitting wrapper has
  neither attribute. It uses the same `scrollWidth - clientWidth > 1` test as the script.
- Call the helper instead of the fixed sleeps after `set_content` at 1280 px, after the viewport
  change to 390 px, after the table resize, and after the return to 1280 px. The focus and arrow-key
  waits are unchanged, because they do not wait for the script's marking.
- No product code, script, CSS or reading-site HTML changes. The 10 s helper timeout is generous for
  a local or CI layout pass and fails the test rather than silently asserting stale attributes if
  the script stops marking.

## Files

| File | Change |
| --- | --- |
| `tools/tests/test_reading_site.py` | Add `wait_for_table_marks` and replace four fixed layout waits in the target test. |
| `CHANGELOG.md` | `[Unreleased]` `Fixed` entry. |
| `sdd/changes/0112-table-focus-flake/record.md` | This record. |

## Commands run

Run in `/home/ubuntu/github/hub-0112/tools/tests` with the worktree venv
(`/home/ubuntu/hub0112-venv`, editable `tools`, `playwright==1.60.0`, Chromium, Firefox and WebKit):

| Command | Result |
| --- | --- |
| `python -m unittest test_reading_site.PhoneTableBrowserTests.test_only_overflowing_table_wrappers_are_tab_stops` before the fix | 1 test, `OK` (8.107 s) |
| Same target test after the fix | 1 test, `OK` (5.497 s) |
| `python -m unittest test_reading_site.PhoneTableBrowserTests` run 1 | 2 tests, `OK` (27.672 s) |
| Same class, run 2 | 2 tests, `OK` (27.051 s) |
| Same class, run 3 | 2 tests, `OK` (27.598 s) |
| Same class, run 4 | 2 tests, `OK` (27.090 s) |
| Same class, run 5 | 2 tests, `OK` (27.504 s) |
| `make check` | 738 tests, `OK` (1053.087 s), plus `verify`: 5 checks, 0 problems |
| `make verify-full` | 7 checks, 0 problems |

The class has two tests and each one launches Chromium, Firefox and WebKit, so each of the five runs
exercises all three engines. No full book build was run.

## Evidence

- Each of the five class runs reports `Ran 2 tests` and `OK`; there is no engine-level failure.
- The target test passed in all three engines in every run at 1280 px, 390 px, after the table
  resize and after returning to 1280 px.
- The fix replaces timing guesses with the script's own postcondition, so the assertion can only run
  after the wrappers are marked.
- Branch head before this change: `b054146` (merge of PR 182); the change is test-only.

## Known gaps

- The local browser runs are the evidence for the flake fix; the pull-request CI run is recorded in
  the PR, not in this record.
- The helper waits for the whole set of wrappers rather than one wrapper; that is deliberate because
  the test asserts the five wrappers together. A script that never marks a wrapper now fails by
  timeout instead of producing an attribute assertion.
