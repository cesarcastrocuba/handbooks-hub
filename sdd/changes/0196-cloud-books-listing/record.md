# 0196: Cloud and Network Architecture and Infrastructure Engineering listed, with their cases

## Change

The second and third books of the "Cloud trilogy" are listed, completing the series:

| Entry | Version | Notes |
| --- | --- | --- |
| `cloud-network-architecture-handbook` | 1.0.1 | Series position 2; book key `CNA` added to `catalog/xref-books.yaml` |
| `infrastructure-engineering-handbook` | 1.0.1 | Series position 3; book key `INE` added to `catalog/xref-books.yaml` |
| `docforge-cloud-network-architecture` | 1.0.1 | New case site, companion of the CNA book |
| `docforge-infrastructure-engineering` | 1.0.0 | New case site, companion of the INE book |

Case sites moved to patch releases that link back to the new cases: `docforge-enterprise-cloud-strategy`
1.0.2, `docforge-enterprise-architecture` 1.2.5, `docforge-security-architecture` 1.4.8,
`docforge-secure-software-delivery` 1.4.6, `docforge-detection-response` 1.3.5 and
`docforge-data-architecture` 1.0.3.

Both books' 1.0.1 editions lock their companion cases against this catalog ("Developed as a case").
Their library records were added by changes `0192` and `0194`.

## Evidence

- `python -m pytest -q tests` and `make verify`: see the pull request.
- Release tags checked through the GitHub API for the books and for the six patched case sites.

## Known gaps

- No study products or media for the new books yet.
