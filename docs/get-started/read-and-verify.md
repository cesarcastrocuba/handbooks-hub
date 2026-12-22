# Read and verify a download

Every listed handbook has a reading site and a release with one file per edition. The book's page
in the [library](https://cesarcastrocuba.github.io/handbooks-hub/library/index.html) links them all.

## Read

- **On the web:** the book's reading site, with search and light and dark themes.
- **Offline:** the PDF, Word (`.docx`), EPUB or HTML archive of the release.
- **As Markdown:** the whole book in one file, ready for AI tools, and the GitHub edition when the
  book publishes one.

## Verify a download

Each release publishes `SHA256SUMS.txt` and `publication-manifest.json` next to its files. Download
the files you want and the checksums into one folder, then run:

```bash
sha256sum --check --ignore-missing SHA256SUMS.txt
```

Each file you downloaded must print `OK`. On macOS, use `shasum -a 256 --check` instead. The
manifest lists every file of the release with its role, size and SHA-256, built from the same
commit as the reading site.

The hub runs the same comparison, online, before every deployment of this site.
