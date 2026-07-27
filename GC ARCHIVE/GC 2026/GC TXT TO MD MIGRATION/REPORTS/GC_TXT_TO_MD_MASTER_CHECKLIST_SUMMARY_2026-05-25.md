# GC TXT to MD Migration Master Checklist Summary

Generated: 2026-05-25
Updated: 2026-05-26 after owner clarification that early export role-marker counts are not officialness criteria, after extracting Prompt #35 or legacy Prompt #35 ISO timestamps from all source files, after sorting the master checklist in chronological order, after confirming the first three staged Superpower ZIP exports, and after correcting the final two rows to preserve their Prompt #35 fractional-second ISO timestamps.

This report summarizes the master checklist for migrating original `.txt` Grand Chronology sessions in `GC TEXT FILES/GC GPT-4` to Superpower ChatGPT `.md` exports. All 263 original `.txt` files in that source tree are treated as migration candidates. Transcript artifact filenames and contents are not modified by this checklist.

## Files

- Master checklist CSV: `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC TXT TO MD MIGRATION/MANIFESTS/GC_TXT_TO_MD_MASTER_CHECKLIST_2026-05-25.csv`
- Summary report: `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC TXT TO MD MIGRATION/REPORTS/GC_TXT_TO_MD_MASTER_CHECKLIST_SUMMARY_2026-05-25.md`
- Chronological file list CSV: `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC TXT TO MD MIGRATION/MANIFESTS/GC_GPT4_ORIGINAL_TXT_SESSIONS_CHRONOLOGICAL_LIST_2026-05-25.csv`
- Chronological file list report: `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC TXT TO MD MIGRATION/REPORTS/GC_GPT4_ORIGINAL_TXT_SESSIONS_CHRONOLOGICAL_LIST_2026-05-25.md`

## Scope

- Original `.txt` Grand Chronology sessions inventoried for migration: 263
- Source root: `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC GPT-4`
- Migration workspace: `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC TXT TO MD MIGRATION`
- 2024 retired `.txt` archive root: `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2024/ORIGINAL GRAND CHRONOLOGY .TXT FILES 2024`
- 2025 retired `.txt` archive root: `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2025/ORIGINAL GRAND CHRONOLOGY .TXT FILES 2025`

## Ordering

- The master checklist is sorted by `chronological_sequence`.
- Chronological order is based on the ISO-8601 UTC timestamp in the final USER Prompt #35 metadata block, or the equivalent legacy timestamp metadata used by the earliest GPT-4 exports.
- The original `checklist_id` values are preserved as stable row identifiers.

## Important Interpretation

- Role-marker counts such as `25/25`, `32/32`, and `35/35` are export-format diagnostics only.
- They must not be used to exclude early Grand Chronology sessions from migration.
- Every source file contains a Prompt #35 or legacy Prompt #35 ISO-style UTC timestamp, which is used for chronological ordering and archive-year routing.
- The checklist field `conversation_title_or_topic` is a navigation label for migration work. It is not guaranteed to be a verbatim Prompt #35 title because early GPT-4 exports used several legacy metadata conventions.

## Folder Counts

| Folder | Files |
|---|---:|
| `EARLY COSMIC CHATS` | 83 |
| `EARLY EXTRA CHATS` | 38 |
| `EARLY GPT-4 ADDENDUM` | 25 |
| `EARLY GPT-4 DIRECTORY` | 59 |
| `EARLY TEST DIRECTORY` | 19 |
| `EXTRA CHATS DIRECTORY` | 39 |

## Embedded ISO Timestamp Years

| Year | Files |
|---|---:|
| `2024` | 230 |
| `2025` | 33 |

## Role-Marker Diagnostic Classes

| Diagnostic class | Files |
|---|---:|
| `early_export_role_marker_count_not_authoritative` | 121 |
| `role_marker_detected_35_user_prompt_export` | 142 |

## Migration Status

| Status | Files |
|---|---:|
| `zip_export_staged` | 3 |
| `pending_md_export` | 260 |

## Handling Rules

- Do not rename Superpower ChatGPT `.md` exports.
- Do not rename original `.txt` exports.
- Do not edit transcript contents.
- Match staged `.md` files to the checklist before moving either the `.md` replacement or the retired `.txt` source.

## ZIP Pilot Workflow

- Superpower ZIP exports can be staged unchanged in `MD EXPORTS STAGING`.
- Codex can inspect ZIP contents directly and match the internal Markdown file before extraction.
- The first three chronological sessions are currently marked `zip_export_staged` and `confirmed_zip_internal_md_match`.
- Final Markdown extraction and active-corpus placement remain pending.
