# Full Compatibility Census Report

## Executive conclusion

The Phase 3 converter exactly round-tripped all 2,465 July 21 conversations and passed 2,211 (89.70%) under its strict visible-content, citation, asset, and media-signature gates. The 254 review cases comprise 252 citation cases and 2 missing-asset cases. There are no structural, unsupported-content, or media-signature failures.

## Strict results

| Classification | Conversations | Share |
|---|---:|---:|
| Strict `PASS` | 2,211 | 89.70% |
| Citation quarantine | 252 | 10.22% |
| Official-export asset missing | 2 | 0.08% |
| Structural or media-signature failure | 0 | 0.00% |

## Corpus evidence

- Unique IDs: 2,465; blank IDs: 0; duplicates: 0
- Visible messages: 84,315
- Exact round trips: 2,465
- Visible asset instances: 655; signature matches: 653; missing: 2
- Precise citation-quarantine items: 7,738
- Automated tests: 32 passed

## Model-family results

| Model family | Total | Strict pass | Review | Compatibility | Citation quarantine | Missing asset | Packaged assets |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-4 | 1,102 | 1,102 | 0 | 100.00% | 0 | 0 | 54 |
| GPT-4.1 | 205 | 196 | 9 | 95.61% | 9 | 0 | 32 |
| GPT-4o | 172 | 169 | 3 | 98.26% | 3 | 0 | 24 |
| GPT-5 | 351 | 265 | 86 | 75.50% | 86 | 0 | 52 |
| GPT-5.2 | 126 | 57 | 69 | 45.24% | 69 | 0 | 10 |
| GPT-5.4 | 88 | 64 | 24 | 72.73% | 24 | 0 | 2 |
| GPT-5.5 | 106 | 79 | 27 | 74.53% | 27 | 0 | 9 |
| GPT-5.6 | 21 | 15 | 6 | 71.43% | 6 | 0 | 0 |
| o1 | 65 | 65 | 0 | 100.00% | 0 | 0 | 0 |
| o3 | 151 | 123 | 28 | 81.46% | 26 | 2 | 2 |
| o4 | 24 | 22 | 2 | 91.67% | 2 | 0 | 0 |
| research | 6 | 6 | 0 | 100.00% | 0 | 0 | 0 |
| text-davinci-002-render | 3 | 3 | 0 | 100.00% | 0 | 0 | 0 |
| text-davinci-002-render-sha | 45 | 45 | 0 | 100.00% | 0 | 0 | 0 |

## Creation-year results

| Creation year | Total | Strict pass | Review | Compatibility | Citation quarantine | Missing asset | Packaged assets |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2023 | 536 | 536 | 0 | 100.00% | 0 | 0 | 0 |
| 2024 | 765 | 764 | 1 | 99.87% | 1 | 0 | 65 |
| 2025 | 843 | 701 | 142 | 83.16% | 140 | 2 | 103 |
| 2026 | 321 | 210 | 111 | 65.42% | 111 | 0 | 17 |

## Assistant-response volume

| Assistant-character band | Total | Strict pass | Review | Compatibility | Citation quarantine | Missing asset | Packaged assets |
|---|---:|---:|---:|---:|---:|---:|---:|
| LONG_50K_TO_199K | 743 | 647 | 96 | 87.08% | 96 | 0 | 46 |
| MEDIUM_10K_TO_49K | 962 | 844 | 118 | 87.73% | 118 | 0 | 67 |
| SHORT_UNDER_10K | 707 | 677 | 30 | 95.76% | 28 | 2 | 65 |
| VERY_LONG_200K_PLUS | 53 | 43 | 10 | 81.13% | 10 | 0 | 7 |

## Cross-export validation

The July 6 census produced 2,190 strict passes from 2,436 conversations, with zero structural and media-signature failures. All retained IDs and strict classifications are stable across the two exports. See `CROSS_EXPORT_REPORT.md`.

## Limitations

1. Citation defects still block 252 July 21 conversations.
2. Two referenced source assets are absent from both official exports.
3. File-header detection proves recognized format identity, not complete decoder-level media integrity.
4. Factual accuracy, the fixed protocol, Prompt #35, spreadsheets, filenames, and placement remain separate dimensions.
5. Future export schemas still require regression validation.

## Decision

The converter is a validated replacement foundation across the two tested official exports. Production and archive integration remain unauthorized. Preserve official exports as authority, retain generated manifests and assets with any staged Markdown, and never overwrite an existing transcript.

The Phase 3 preservation guard compared 3,154 protected files and passed.
