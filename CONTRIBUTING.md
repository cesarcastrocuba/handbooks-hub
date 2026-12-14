# Contributing

Read [`AGENTS.md`](AGENTS.md) first. It applies to people and AI agents alike.

## Local setup

The hub is the library: the catalog, the portal deployment and the listing requests. To work on the
toolkit, the profile or the template, use [HandbookForge](https://github.com/cesarcastrocuba/handbookforge)
and its [setup guide](https://github.com/cesarcastrocuba/handbookforge/blob/main/docs/setup.md).

```bash
git clone https://github.com/cesarcastrocuba/handbooks-hub.git
cd handbooks-hub
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements-dev.txt
```

The checks need Python and `requirements-dev.txt`, which installs the HandbookForge release pinned in
`requirements.txt`. Building the portal locally (`python3 -m handbookforge.portal
catalog/catalog.json --output _site --engine quarto`) also needs Quarto `1.11.9`.

## Checks

```bash
make check    # unit tests + fast validators
make full     # fast checks + full repository validators
```

`make check` must pass before every commit. `make full` must pass before review. If a check cannot
run, say so in the change record; do not claim it passed.

## Pull requests and changes

- Keep one concern per change and one writer per file.
- Use conventional commits, for example `feat(toolkit): add catalog validator` or
  `docs(plan): record phase gates`.
- Substantive work and decisions need a change record under `sdd/changes/<id>/`. Small typo fixes do
  not.
- The pull-request description states purpose, files, commands run with results, checks not run,
  licensing impact and open owner decisions.
- Reviewers post `APPROVE` or `CHANGES_REQUESTED` with findings classified Critical, Major, Minor or
  Optional. The reviewer must differ from the implementer.
- The owner merges after review. Do not merge your own pull request.
- `main` is protected (`HUB-DEC-018`): every change arrives through a pull request with passing CI,
  and direct pushes are rejected, including for administrators. Branch protection enforces
  `HUB-DEC-026`: a branch must be up to date with `main` before merge; update it with
  `gh api -X PUT repos/<owner>/<repo>/pulls/<number>/update-branch` (or `gh pr update-branch`
  where the installed `gh` provides it) and let CI re-run. The update changes the head commit, so the merge command
  must name the new head.
- A trailer naming the contributing tool, such as `Co-Authored-By`, is allowed and records
  provenance only (`HUB-DEC-025`).
- Use a merge commit when a pinned commit lives on the branch; squashing would orphan the pin.

## Changing shared contracts

The toolkit, its schemas, the standard profile and the template live in
[HandbookForge](https://github.com/cesarcastrocuba/handbookforge) since 2026-12-10
(`HUB-DEC-066`); propose changes to them there. Here, `catalog/` and the HandbookForge pin in
`requirements.txt` affect every listed book: a catalog change follows the listing rules, and a new
pin is a reviewed pull request that names the HandbookForge release and runs `make full`.

## Adding a book

Books are independent public repositories created from the HandbookForge template (`template/book/` there). The generated mirror
`cesarcastrocuba/handbooks-template` provides **Use this template**, and
the [author guide](https://github.com/cesarcastrocuba/handbookforge/blob/main/docs/author-guide.md) describes the whole path from creation to listing. The
template copy is owned by the book: it pins an exact `handbookforge` version, keeps its tests with
its content, and runs its own `make check` and release workflows.

A book is listed only after an approved release. The first listing and every withdrawal are manual
catalog pull requests reviewed and merged by the Owner; the `catalog-update` workflow only moves an
already listed book to a newer release. Do not add a book entry as part of implementing a book
repository.

## Repository checks

Besides this repository's own checks, every pull request runs the `hygiene` workflow, the common
tier of the [SDLC baseline](https://github.com/cesarcastrocuba/coreforge/blob/main/sdlc/README.md)
shipped by CoreForge:

- the branch is named `<type>/<topic>` (for example `fix/broken-link` or `content/chapter-5`) and the
  pull request title is a Conventional Commit (for example `fix(ch05): correct the latency figure`);
  `main` takes squash merges only, so the title becomes the commit;
- workflow lint (actionlint) and workflow security (zizmor);
- a secret scan of the whole history (gitleaks);
- spelling (typos), with this repository's exceptions in `_typos.toml`.

The workflow is blocking (`enforce: true`): a finding fails the job and the pull request cannot
merge until it is fixed. Dependabot keeps the pinned actions current, and
[`SECURITY.md`](SECURITY.md) explains how to report a vulnerability.

The `code` workflow, the code tier of the same baseline, runs Ruff (rules `E4,E7,E9,F`), a
known-vulnerability audit of the installed packages (pip-audit) and a license check
(`coreforge licenses`). It is blocking too.

It also runs "Architecture" (`coreforge arch-check`, the platform's testing strategy,
forge-platform `PLAT-DEC-007`): the scripts import only the forges CoreForge's registry lists in
this repository's `uses` (HandbookForge). It reports only until the rollout makes it blocking.

## Technical stack

The versions below are the ones this repository uses. CoreForge's registry
(`sdlc/repos.json`) sets them for every product, and the hygiene check fails when they
or this table drift.

<!-- coreforge:stack:begin -->
<!-- Generated by `coreforge stack-docs --write` from CoreForge's registry; do not edit. -->

| Component | Version |
| --- | --- |
| Python supported | 3.14 or later |
| Python in CI | 3.14 |
| Quarto | 1.11.9 |
| Runner | ubuntu-24.04 |
| CoreForge | v0.17.0 |
| HandbookForge | v0.34.0 |
<!-- coreforge:stack:end -->
