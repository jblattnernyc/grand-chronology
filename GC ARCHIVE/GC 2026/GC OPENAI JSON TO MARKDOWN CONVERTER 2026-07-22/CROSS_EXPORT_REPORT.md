# Cross-Export Regression Report

## Source packages

| Export | ZIP size | SHA-256 | Integrity | Shards | Conversations |
|---|---:|---|---|---:|---:|
| July 6, 2026 | 489,100,325 | `db35d5ccb3821af324f2a002e2b64d753af950b2e3263c5a6c534d144dc00d0d` | PASS | 25 | 2,436 |
| July 21, 2026 | 494,138,962 | `4c52705189316b757f6ece833070f2858458eb2826d709aed7b3794830886d92` | PASS | 25 | 2,465 |

## Retention and determinism

- Retained IDs: 2,436 of 2,436
- July 6 IDs absent from July 21: 0
- July 21 additions: 29
- Identical canonical source and Markdown: 2,419
- Source metadata changed, Markdown stable: 17
- Classification regressions: 0
- Unchanged-source determinism: PASS

The detailed 2,436-row comparison is available in `results/phase3_cross_export_comparison.csv` and JSON. Each row records source and Markdown hashes, strict status, failure categories, visible-message counts, and visible-asset counts for both exports.

## Schema comparison

All seven profiled schema dimensions have identical observed key/type sets. Counts differ only because July 21 contains 29 additional conversations and associated nodes. The individual profiles are preserved in `results/phase3_schema_july6.json` and `results/phase3_schema_july21.json`.

## Interpretation

This result demonstrates deterministic behavior across two official packages and supports adoption planning. It does not authorize archival writes, prove future schema compatibility, validate factual content, or establish Grand Chronology protocol conformance.
