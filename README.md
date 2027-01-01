# Moon — Open-Source Offensive Security Tool Catalogue

A curated, machine-readable catalogue of open-source offensive-security tooling, derived from
established community indexes and cross-checked against independent tool lists.

**At a glance**

- 1,875 tools: 1,341 offensive and 534 adjacent (defensive, forensic, malware, privacy, etc.)
- 16 categories across two buckets
- Three formats: JSON (canonical), CSV (flat table), Markdown (readable)
- No duplicate entries; structural checks run in CI on every push and pull request

## Contents

| File | Description |
|---|---|
| `offensive-security-tools.json` | Canonical dataset: `{source, total, tools[]}` |
| `offensive-security-tools.csv` | Flat table with header `bucket,category,subcategory,name,url,description` |
| `offensive-security-tools.md` | Human-readable catalogue with links to each project |

## Schema

Each entry in the JSON `tools` array (and each CSV row) has these fields:

| Field | Type | Notes |
|---|---|---|
| `bucket` | string | `offensive` or `adjacent` |
| `category` | string | Top-level category, e.g. `Penetration Testing` |
| `subcategory` | string | Sub-category, e.g. `Secrets`. Optional: empty when the source does not split the category |
| `name` | string | Project or tool name |
| `url` | string | Project URL (usually a repository) |
| `description` | string | Short description as curated by the source |

The JSON document also carries `source` (the primary index URL) and `total` (entry count).

## Sources and method

- Primary: `jekil/awesome-hacking` — `Readme.rst`, 1,875 entries across 16 categories present in the data
- Cross-check: `kOaDT/awesome-pentest-tools` (125 entries)
- Cross-check: Kali tool index

Entries are as curated by those indexes. They have not been independently re-verified:
a missing or stale URL is a property of the source, not something this repo asserts.

## Counts

| Bucket | Category | Tools |
|---|---|---:|
| Offensive | Code Auditing | 66 |
| Offensive | Cryptography | 12 |
| Offensive | Hardware Hacking | 24 |
| Offensive | Network | 47 |
| Offensive | OSINT | 55 |
| Offensive | Penetration Testing | 904 |
| Offensive | Reverse Engineering | 212 |
| Offensive | Social Engineering | 21 |
| Adjacent | Defensive Security | 95 |
| Adjacent | Distributions | 23 |
| Adjacent | Forensics | 110 |
| Adjacent | Honeypot | 79 |
| Adjacent | Malware Analysis | 103 |
| Adjacent | Privacy and Anonymity | 23 |
| Adjacent | Threat Intelligence | 34 |
| Adjacent | Training and Labs | 67 |
| **Total** | | **1,875** |

## Validation

CI (`.github/workflows/validate.yml`) runs `scripts/validate.py` on pushes to `main` and on
pull requests. The checker fails the build if:

- the JSON does not parse, or `total` does not match the number of entries
- any entry is missing a required field or has a non-HTTP(S) `url`
- any `url` appears more than once
- the CSV row count differs from the JSON entry count, or the two disagree on name/url pairs

Run it locally with `python3 scripts/validate.py`.

## License

- Code and documentation in this repository: MIT — see `LICENSE`.
- The catalogue is a factual compilation of third-party projects. Each tool remains licensed
  by its own authors; check the upstream project before use. Inclusion here is not an
  endorsement, and this repo claims no rights over the tools themselves.
- Data sources: [jekil/awesome-hacking](https://github.com/jekil/awesome-hacking),
  [kOaDT/awesome-pentest-tools](https://github.com/kOaDT/awesome-pentest-tools), and the Kali
  tool index.

## Responsible use

A tool being listed is not authorization to use it. Use offensive tooling only against systems
you own or have explicit written permission to test; unauthorized access is illegal in most
jurisdictions.

## Contributing

Additions via pull request are welcome when they are open source, offensive-facing or clearly
adjacent, and carry a working upstream URL. Please keep the existing schema and run
`python3 scripts/validate.py` before opening a PR.