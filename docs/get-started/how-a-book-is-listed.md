# How a book is listed

A book enters the library through a reviewed change to `catalog/catalog.json`, and moves to a new
release the same way. Nothing is listed automatically.

## The first listing

1. The book publishes a stable release with the pinned HandbookForge toolkit: every edition, the
   publication manifest and `SHA256SUMS.txt`, and its reading site deployed from the same release.
2. The author [requests a listing](request-a-listing.md) with the issue form.
3. The Owner opens a catalog pull request that adds the entry: slug, title, authors, summary,
   categories, series when the book belongs to one, reading site and latest release.
4. The checks run: the catalog schema, `handbookforge --root . verify --full` and the online
   release verification (`catalog_verification`), which downloads and checks the linked bytes.
5. A reviewer other than the implementer checks the links and the release evidence; the Owner
   merges, and the site rebuilds from the catalog.

## A new release of a listed book

The [`catalog-update` workflow](../catalog-automation.md) moves one or more listed books to their
new releases in one batch, verifies the combined catalog and pushes a branch for review. A person
still reviews and merges it.

## Withdrawal

A release or a whole listing is withdrawn only for a reason such as a licensing or integrity
defect, with the reason and the replacement recorded. The
[withdrawal procedure](../operations-runbook.md#4-procedure-release-withdrawal) gives the steps.

The rules an entry must meet are in the [catalog contract](../catalog-contract.md).
