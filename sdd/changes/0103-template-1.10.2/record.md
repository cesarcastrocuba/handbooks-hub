# Change 0103 — Template 1.10.2

Template `1.10.2` pins toolkit `0.17.0`: hub commit
`8b946724ebf3b5631f9dfac1cb39bdae80d11e3f`, the merge of PR 171 (change `0102`), tagged
`toolkit-v0.17.0` at that commit after the Owner's approval (2026-11-30). The standard profile stays
`1.1.0`, and the template files are otherwise unchanged from `1.10.1`. Prepared by oc10 (OpenCode);
reviewer and merger: a different agent.

## What books get

A book copied from template `1.10.2` pins toolkit `0.17.0` and gets:

- the reading site's phone tables: whole words and headers, 13 px text, a 5.25em cell floor, and a
  captioned table's wrapper that fits, scrolls and shows a classic edge shadow in Chromium, Firefox
  and WebKit, with a keyboard-reachable region (change `0097`);
- per-page descriptions, a 1200 × 630 social card, Open Graph, JSON-LD and sitemap `lastmod` for the
  reading site (change `0099`), and the portal's own metadata (change `0101`, not a book);
- the same PDF, Word, Markdown and source payloads. The `0097` record measured PDF and DOCX
  byte-identical base vs head and the `0099` review measured every payload hash identical, so the
  template upgrade needs no desktop Word check (`sdd/changes/0097-mobile-tables/record.md`,
  `sdd/changes/0099-book-seo/record.md`).

## Write set

- `template/book/book.yaml`: `toolkit: "0.17.0"`.
- `template/book/requirements.txt`: the VCS pin `8b946724ebf3b5631f9dfac1cb39bdae80d11e3f` and its
  `toolkit-v0.17.0` comment.
- `template/book/README.md`: the template version and the toolkit pin.
- `README.md`: the status line and the `template/book/` row.
- `STATUS.md`: the Toolkit row (0.17.0 tagged) and the Template row (1.10.2 prepared).
- `tools/tests/test_template.py`: the two `0.17.0` assertions.
- `docs/book-upgrade.md`: the example "toolkit 0.16.2 to 0.17.0".
- `CHANGELOG.md` (`[1.10.2]`) and this record.

## Owner gates and the mirror

The toolkit tag `toolkit-v0.17.0` is already approved and pushed at `8b94672`; this release adds no
toolkit change.

1. Approval of the tag `template-v1.10.2` in the chat: pending.
2. After the merge, publish the generated mirror `cesarcastrocuba/handbooks-template` from a clean
   hub clone at the reviewed commit, following `docs/template-distribution.md`:

   ```
   python3 tools/scripts/export_template.py --output /tmp/handbooks-template
   git clone https://github.com/cesarcastrocuba/handbooks-template.git /tmp/handbooks-template-mirror
   find /tmp/handbooks-template-mirror -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
   cp -a /tmp/handbooks-template/. /tmp/handbooks-template-mirror/
   diff -r /tmp/handbooks-template /tmp/handbooks-template-mirror --exclude .git
   git -C /tmp/handbooks-template-mirror add -A
   git -C /tmp/handbooks-template-mirror commit -m "chore(template): publish template 1.10.2"
   git -C /tmp/handbooks-template-mirror push origin HEAD:main
   git -C /tmp/handbooks-template-mirror tag -a template-v1.10.2 -m "Template 1.10.2"
   git -C /tmp/handbooks-template-mirror push origin template-v1.10.2
   ```

   `diff -r` must print nothing. These are Owner/coordinator steps outside this pull request; the
   mirror is never edited directly.
3. The book repositories move to 0.17.0 on their own PRs after the tag; this PR does not touch
   them.

## Verification evidence

The release changes the template pin, the version statements and documentation only; `make check`
and `make verify-full` prove the template tests, the copy-and-build tests and the documentation
checks:

| Command | Result |
| --- | --- |
| `make check` | `Ran 718 tests in 3308.322s` — `OK`; `site-check: 1 page(s), 3 asset(s), all 200`; `VERIFY: 5 check(s), 0 problem(s)` |
| `make verify-full` | `VERIFY (full): 7 check(s), 0 problem(s)` (documentation links and currency included) |

`NativeMotionBrowserTests` passed all three browser tests; no flake, no rerun.

## CI evidence

The release head `f15096e` passed run `46375536552`; all eight jobs succeeded (`checks`,
`publication-build`, the three `edition-preview` jobs, `quickstart`, `template-install` and
`wheel-install`). The commit that adds this evidence is docs-only and changes no runtime file.

## Rollback boundary

Revert this commit. The tag, the mirror export and the book releases are separate steps.
