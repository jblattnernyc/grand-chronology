# GPT-5.6 Spreadsheet Migration: Pre-Migration Manifest

Audit timestamp: 2026-07-08 19:01:02 EDT (-04:00)  
UTC timestamp: 2026-07-08T23:01:02Z

## Scope

This migration concerns Microsoft Excel `.xlsx` index workbooks under:

- Source: `GC TEXT FILES/GC GPT-5.5`
- Destination: `GC TEXT FILES/GC GPT-5.6`

Archived transcript files are outside the mutation scope and must remain unchanged.

## Classification

| Workbook | Classification | Completed records retained in GPT-5.5 | Future records assigned to GPT-5.6 | Planned action |
|---|---:|---:|---:|---|
| `GC AI-ML/GC AI-ML.xlsx` | Partial | 3 | 21 | Split |
| `GC COSMOLOGY/GC COSMOLOGY.xlsx` | Unused | 0 | 29 | Move |
| `GC EXPERIMENTAL/GC EXPERIMENTAL.xlsx` | Complete | 14 | 0 | Retain unchanged |
| `GC EXTRA CHATS/GC EXTRA CHATS.xlsx` | Unused template | 0 | 0 | Move |
| `GC FIELDS/GC FIELDS.xlsx` | Partial | 1 | 17 | Split |
| `GC MATH/GC MATH.xlsx` | Unused | 0 | 33 | Move |
| `GC MUSIC/GC MUSIC.xlsx` | Unused | 0 | 17 | Move |
| `GC QUANTUM/GC QUANTUM.xlsx` | Unused | 0 | 31 | Move |
| `GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx` | Complete | 1 | 0 | Retain unchanged |
| `GC TECHNOLOGY/GC TECHNOLOGY.xlsx` | Partial | 8 | 19 | Split |

Total completed GPT-5.5 records: 27.  
Total future GPT-5.6 records: 167.

## Baseline SHA-256 Checksums

| Workbook | SHA-256 |
|---|---|
| `GC AI-ML/GC AI-ML.xlsx` | `b2e15763806d00c198d89d8571f428ed425cc2e31094d12ba6b540930effc437` |
| `GC COSMOLOGY/GC COSMOLOGY.xlsx` | `ff2dabc5742b1d84dbb5f6f5a467cc8a2e01486e09536886e6f6e56ae9737ab8` |
| `GC EXPERIMENTAL/GC EXPERIMENTAL.xlsx` | `064d18fd04c21e794b2b1c4ca1b16e1b8bb66757ac17ac3538d1c66eba1919fa` |
| `GC EXTRA CHATS/GC EXTRA CHATS.xlsx` | `4b7439e78679fb45f3d318ea85da32741a8083f030a5f399f8f730598028e47b` |
| `GC FIELDS/GC FIELDS.xlsx` | `e082d418bd8ee3cf1bec306c8b37bf0ae6b9aea1e7c86fc8d453fdfcbbe2749c` |
| `GC MATH/GC MATH.xlsx` | `b777078dc4e329de41786b734f0cec6781d3a848ff05ed0b529b11f8b02edcba` |
| `GC MUSIC/GC MUSIC.xlsx` | `f0fb41a3db67c4c55c72753201a5ca519eee79964e6d155a83659622b7156304` |
| `GC QUANTUM/GC QUANTUM.xlsx` | `b09aaf916c882eb31ad16314ce1fa931cc2966ddab2efcf7b91e642b9a7f7a3c` |
| `GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx` | `4f9da428bdfb7d835fb571dbb25a98ed9e38e042fba1311b6d663c91c63f6d59` |
| `GC TECHNOLOGY/GC TECHNOLOGY.xlsx` | `eb568434461a8303a2cfbff7dbd9b9d9860ec4c5c697b77b0e6e92cafc862535` |

## Preconditions

- The destination `GC GPT-5.6` directory existed and was empty.
- No workbook filename contained the literal text `GPT-5.5`.
- Each workbook contained exactly one literal `GPT-5.5` occurrence, in cell `A1`.
- No workbook contained formulas.
- Every one of the 27 completed spreadsheet records corresponded to an existing transcript filename.
- No transcript in the audited workbook folders was unindexed.
- No ambiguous partial records were found.
