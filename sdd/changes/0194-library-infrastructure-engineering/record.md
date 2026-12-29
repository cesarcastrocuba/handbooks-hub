# 0194: Library records for the Infrastructure Engineering Handbook

## Change

The third book of the cloud and infrastructure series (key `INE`, *Infrastructure Engineering
Handbook: Code, Clusters and Networks*) is born systematized (HF-DEC-022). Its records are added to
the shared library, keys sorted, nothing removed or reworded:

| File | Added | Notes |
| --- | --- | --- |
| `library/sources.yaml` | 38 sources | Network RFCs (IP, TCP, QUIC, DNS, BGP, IPsec and IKEv2, path MTU discovery, NETCONF, RESTCONF, YANG, IPFIX, SNMP, TLS 1.3, ACME), CA/Browser Forum ballot SC-081, NIST SP 800-123 and 800-190, CIS Benchmarks, OCI image specification, SLSA, Sigstore, OpenGitOps, CNI, OpenConfig, nftables, systemd, KVM, etcd, the Firecracker and WireGuard papers, *Infrastructure as Code* (Morris), *Site Reliability Engineering*, DORA. Existing keys (Kubernetes documentation, OpenTelemetry, USE method, ebpf.io and others) are reused, not copied |
| `library/terms.yaml` | 26 terms | Source `book:INE:N.M.u` |
| `library/products.yaml` | 111 products | Every new product named in the book's dated market tables; products already recorded for other books are reused. No `reviewed` date: not yet checked one by one against each product's site |

`_typos.toml` allows the book key `ine` and the surname fragment `cann` (McCann, RFC 8201).

## Evidence

- `python -m pytest -q tests`: 96 passed.
- `make verify`: 3 checks, 0 problems.
- `explore.term_problems` on all records: no problems.
- `typos library _typos.toml`: no errors.
- The book locks against this branch with `handbookforge library lock --hub ../handbooks-hub/library`
  (47 sources, 44 terms, 192 products) and `handbookforge check` reports 0 errors and 0 warnings.

## Known gaps

- `INE` is not yet in `catalog/xref-books.yaml`; term pages show "INE N.M" until the book is listed.
- Product records carry no review date.
- No dictionary fields (examples, notes, broader terms) yet for the new terms.
