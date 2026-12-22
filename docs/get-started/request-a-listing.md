# Request a listing

Ask for a listing once your book has a published release and a live reading site. Open the
[listing request form](https://github.com/cesarcastrocuba/handbooks-hub/issues/new?template=request-listing.yml);
the Owner reviews it and opens the catalog pull request. Do not edit the catalog yourself.

## What the form asks

| Field | What to give |
| --- | --- |
| Book repository URL | The public repository created from the template |
| Authors | The names in `publishing/metadata.yaml`, separated by commas |
| Release tag | The exact stable tag, such as `v1.0.0` |
| Release URL | The release page that carries every published file |
| Reading site URL | The HTML edition deployed from the same release |
| Catalog summary | One or two sentences, at most 280 characters |
| Categories | At least one of `architecture`, `authoring`, `cloud`, `data`, `engineering`, `governance`, `publishing`, `security` |

You also confirm that the book states its content and code licences, that a third-party rights
review was done before importing external material, and that the release was built by the pinned
HandbookForge toolkit and carries every verified file.

## Before you ask

- Build and release the book as the
  [HandbookForge guides](https://cesarcastrocuba.github.io/handbookforge/guides/publishing.html)
  describe.
- The catalog verification downloads every linked file and compares it with the manifest and the
  checksums, so a release missing a file is not listed.

## Withdraw or correct a listing

Use the
[withdrawal request form](https://github.com/cesarcastrocuba/handbooks-hub/issues/new?template=request-withdrawal.yml):
the book slug, the version (or all releases), the reason and the details. The Git tag of a release
is kept even when its release page and files are deleted.
