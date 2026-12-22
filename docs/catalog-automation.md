# Catalog automation

The `catalog-update` workflow prepares step 3 of the update flow in the
[catalog contract](catalog-contract.md): it moves one or more existing catalog entries to newer
published releases of their books, verifies the combined result and leaves one branch for review. A
person still reviews and merges every change.

## Why it is run by hand

Books live in other repositories, so a release event in a book cannot start a workflow here without
a stored personal access token. The hub stores no such credential; the workflow has a
`workflow_dispatch` trigger only.

## How to run it

Start with a dry run, which is the default. Dispatch from `main` with one pair:

```bash
gh workflow run catalog-update.yml --repo OWNER/handbooks-hub --ref main \
  -f releases='handbook-authoring-and-publishing=v0.2.1'
```

Several books released at once go in the same run, separated by commas:

```bash
gh workflow run catalog-update.yml --repo OWNER/handbooks-hub --ref main \
  -f releases='solutions-architecture-handbook=v6.0.2, handbook-authoring-and-publishing=v0.6.1'
```

Add `-f dry_run=false` to push a branch. The inputs are:

| Input | Meaning |
| --- | --- |
| `releases` | One or more `slug=tag` pairs, comma or whitespace separated |
| `dry_run` | Default `true`: validate and verify, push nothing |

## What it does

1. **`prepare` job (read-only token).** Refuses a real run outside `main`. It parses and validates
   every pair in one batch, resolves each book's source repository from its current catalog entry,
   and fetches the release object for each tag. A malformed pair, an unlisted slug, a duplicate
   slug or an unstable tag fails the run before anything is applied.
2. `scripts/update_catalog.py` applies the rules below once per pair, in the given order, and
   rewrites only each book's `latest_release`. For each canonical edition file attached to the
   release it also records a direct download link under `latest_release.assets`, and it upgrades a
   `1.0` catalog to `1.1` when it adds them. When the release carries both `book-extras.zip` and
   `EXTRAS-SHA256SUMS.txt`, it records the optional `latest_release.extras` pair; a release without
   extras leaves the field out. A `1.2` catalog keeps its authors and stays `1.2`.
3. `python -m handbookforge.catalog_verification catalog/catalog.json` checks the published bytes
   of every listed release **once, against the combined catalog**, and `make full` runs the
   repository checks. Both run on a dry run and on a no-op too. Verifying the batch together is the
   point of this workflow: when two books are redeployed at once, a one-book run would compare the
   other book's live site with its old listing and fail. The verifier also accepts the optional
   `book-extras.zip`/`EXTRAS-SHA256SUMS.txt` pair and checks its checksum and ZIP; extras are not
   catalog asset roles. It reads `publishing/metadata.yaml` from each release's `book-source.zip`
   and fails when the catalog `authors` differ from the book's `author`.
4. **`publish` job (`contents: write`, `actions: write`).** Runs only when this is not a dry run and
   the catalog changed. It runs no repository code. It pushes one branch
   `chore/catalog-batch-<run-id>` with a single commit that lists every pair, triggers `ci.yml` on it and
   writes a compare URL to the job summary.

A push made with `GITHUB_TOKEN` starts no workflow, and GitHub Actions is not permitted to create
pull requests in this repository. The explicit `ci.yml` dispatch produces the required checks on the
commit, and the compare URL lets the owner open the pull request.

## Update rules

| Request | Result |
| --- | --- |
| Tag newer than the listed version (numeric comparison) | Entry updated |
| Tag already listed, identical release data | No-op, reported; nothing is pushed for that pair |
| Tag already listed, different release data | Rejected: a published release must not change |
| Tag already listed without download links | No-op: a listed release never gains links afterwards |
| Older tag | Rejected as a downgrade |
| Slug not in the catalog | Rejected: adding a book is a human change |
| Archived book | Rejected: changing a book's status is a human change |
| Release from a different repository than the entry | Rejected: moving a book is a human change |
| Tag not exact `vMAJOR.MINOR.PATCH` | Rejected |
| Draft or prerelease, or no clear stable state | Rejected |
| Malformed pair (not exactly `slug=tag`) | Rejected before anything is applied |
| Duplicate slug in one batch | Rejected: list each book once |

The toolkit's catalog validator runs on the catalog before and after each pair.

## What it does not do

- It does not push to `main`, open or merge a pull request, or change repository settings.
- It does not publish, edit or delete a book release.
- It does not add a book, edit a book's title, summary, categories or reading site, or withdraw an
  entry. Those remain human changes under the catalog contract.
- It does not record evidence in a change record under `sdd/changes/`; the pull request does that.
- It does not support private book repositories or hosts other than GitHub Releases: online
  verification reads public release assets without credentials.

## Remaining human steps

1. Open the pull request from the compare URL in the job summary and confirm the required checks
   passed on its commit.
2. A reviewer who did not make the change verifies the links and the release evidence.
3. The owner merges. A push to `main` that changes `catalog/**` triggers `portal-pages` and deploys
   automatically (`HUB-DEC-024`).

## Site deployment

A merge to `main` that touches `catalog/**` (or the site's sources) triggers `portal-pages` and
deploys the [library site](portal.md).
Before that, every pull request runs the same catalog verification and library build in the
required `portal-preview` job of `ci.yml`, without deploying, so a change that would break the
deployment fails before the merge (change 0178, CoreForge `CF-DEC-015`).
Manual dispatch remains the fallback and the rollback path: dispatch from `main` with `deploy: true`
to deploy, or from any ref with `deploy: false` to build only.

## Recovery

- **Branch already exists.** The run fails rather than overwriting it. Finish or delete the branch
  first, then dispatch again.
- **The `ci.yml` dispatch failed after the push.** Run
  `gh workflow run ci.yml --repo OWNER/handbooks-hub --ref chore/catalog-batch-<run-id>`.
- **Online verification failed with HTTP 403.** The workflow authenticates its GitHub API reads with
  its read-only `GITHUB_TOKEN`; a local run without one shares the anonymous rate limit. Re-run later
  or export a read-only `GITHUB_TOKEN` in the local environment; do not bypass the check.
