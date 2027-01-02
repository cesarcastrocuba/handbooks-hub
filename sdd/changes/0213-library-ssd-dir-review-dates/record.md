# 0213: Review dates for the Secure Software Delivery and Detection and Response books

## Change

The 2027-01-01 systematization of the Secure Software Delivery (SSD) and Detection and Incident
Response (DIR) books checked products, sources and terms they cite against their origin (vendor page,
publisher page, project repository, standards body). A record gets a `reviewed` date only when that
check was done; records that could not be checked keep no date and stay on the books' review lists.

| File | Changed | Notes |
| --- | --- | --- |
| `library/products.yaml` | 114 of 115 cited | `reviewed` dates; renames (old names kept as aliases): `github-copilot-coding-agent` is "GitHub Copilot cloud agent", `windsurf` is "Devin Desktop", `trend-vision-one` is "TrendAI Vision One", `encase-forensic` is "OpenText Forensic", `magnet-axiom` "Magnet Axiom", `magnet-graykey` "Magnet Graykey"; notes on `yara` (maintenance mode, YARA-X successor), `microsoft-sentinel`, `splunk-soar`, `github-advanced-security`, `codex-security`, `kape`; URLs of `claude-code`, `google-cloud-audit-logs`, `microsoft-defender-xdr` |
| `library/sources.yaml` | 86 of 235 cited | `reviewed` dates; `bsimm16` is February 2026; new `cwe-top-25-2026` (`cwe-top-25-2025` superseded); `ecma-424` names the 2nd edition (December 2025, CycloneDX 1.7); new `cisa-2026-sbom-minimum-elements` (`ntia-2021` superseded); `sigma-specification-2` is version 2.1.0 (August 2025); market aggregate records renamed products |
| `library/terms.yaml` | 55 | each SSD/DIR term compared with the section it points to |

Not checked, so no date: product `azure-pipelines` (vendor page fetch failed) and 149 sources, mostly
web pages, articles and books, because the shared web lookup budget ran out for this edition. Nine of
them are already checked on other threads' hub branches and arrive when those merge. The list with a
reason per record is kept with the thread's review log.

Books that cite these records pick up the changes at their next `library lock` and `library generate`.

## Evidence

- Review log: kind, key, date and what was checked, one line per record.
- `handbookforge --root . check` in SSD and DIR after lock: 0 errors.
- `make check`: see the pull request.
