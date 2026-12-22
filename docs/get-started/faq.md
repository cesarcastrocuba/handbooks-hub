# Questions and answers

## Who can list a book?

Anyone whose book is built with HandbookForge, published as a stable release with a reading site,
and licensed openly. The Owner approves every listing; see [request a listing](request-a-listing.md).

## Does the hub store the books?

No. The catalog holds links to each book's reading site and to the files of its release. The books
stay in their own repositories.

## Why is a new release not shown yet?

A listed book moves to a new release only through a reviewed catalog change
([`catalog-update`](../catalog-automation.md)). The site rebuilds when that change merges.

## How do I know a download is genuine?

Compare it with the release's checksums; [read and verify a download](read-and-verify.md) shows how.

## Where are the guides for writing a book?

On the [HandbookForge site](https://cesarcastrocuba.github.io/handbookforge/): how it works, create
your handbook, agents, publishing and contributing.

## How is this site built?

From `catalog/catalog.json` by `docsite/` in this repository, on the common template of the forge
sites; [the library site](../portal.md) describes it.
