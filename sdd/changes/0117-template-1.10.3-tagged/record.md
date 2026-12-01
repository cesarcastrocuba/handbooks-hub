# Change 0117 — Record the template-v1.10.3 tag

Implementer: oc9 (OpenCode). Reviewer and merger: a different agent. Branch
`docs/0117-template-1.10.3-tagged` from `main` `df35a1f` (the merge of PR 189, change `0116`).
Documentation only: no toolkit, template, workflow or catalog change, no tag, no mirror push and no
book repository change.

## Context

Template `1.10.3` was merged in PR 188 (`eb2d18d`). The coordinator exported it to
`cesarcastrocuba/handbooks-template` at `89fd6b3` and created `template-v1.10.3` (tag object
`1ef9808`) on 2026-12-01, after the Owner's approval (`HUB-DEC-048`). The hub still said the tag was
pending, and the STATUS template row still said `template-v1.10.2` waited for approval even though
that tag also exists (`fb232a2`). Change `0116` extended the documentation-currency check to the
current-state docs and portal pages, so those statements must match the real tag.

## Change

- `STATUS.md`: `Updated: 2026-12-01`; template `1.10.3` is merged and tagged
  `template-v1.10.3` (tag `1ef9808`, mirror commit `89fd6b3`); `template-v1.10.2` is recorded as
  published at `fb232a2` instead of "waits for approval".
- `README.md`: status line names template `1.10.3` and its tag/mirror commit.
- `CHANGELOG.md`: the `[1.10.3]` paragraph says the tag was created (tag object `1ef9808`, mirror
  `89fd6b3`); the historical `[1.10.2]` paragraph records its real tag (`09d3a68`, mirror
  `fb232a2`).
- `sdd/changes/0115-template-1.10.3/record.md`: new "Mirror and tag" section and corrected known
  gap.
- `sdd/changes/0117-template-1.10.3-tagged/record.md`: this record.

## Verification

The tag was read from the mirror with:

```bash
git ls-remote https://github.com/cesarcastrocuba/handbooks-template.git \
  'refs/tags/template-v1.10.3*'
```

It returned `1ef9808c67468383f3a4e8a3daa737637a321edd refs/tags/template-v1.10.3` and
`89fd6b31a27127606a25841ae16ed27ff9344a8d refs/tags/template-v1.10.3^{}`. The same command for
`template-v1.10.2*` returned tag object `09d3a681eb75114cc68ebbb352d378a77ae591d5` and commit
`fb232a27b74d55f6e42f3989f0501f940dbf6087`.

| Command | Result |
| --- | --- |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` (documentation links and currency, including the change `0116` extended checks) |

`make check` was not run: this is a documentation-only change and the task scoped the local check to
`verify-full`; CI runs the full suite.

## CI evidence

The head `922308d` passed run `46675070927`; all eight jobs succeeded (`checks`, `publication-build`,
`quickstart`, `template-install`, `wheel-install` and the three `edition-preview` jobs). The last
commit adds only this evidence and changes no built file.

## Known gaps

- The hub records the mirror commit and tag object; the mirror repository itself is not modified by
  this change and remains the generated export.
- The change does not re-check the tag's cryptographic signature; it cites the tag object and the
  peeled commit from `git ls-remote`.
