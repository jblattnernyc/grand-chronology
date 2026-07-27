# Grand Chronology Spreadsheet Post-Migration Audit

Generated: 2026-07-05T21:27:31-04:00

## Scope

This audit reviewed the Grand Chronology spreadsheet migration state after Apple Numbers originals were archived and Microsoft Excel `.xlsx` files became the active spreadsheet format. It did not modify archived transcript files under `GC TEXT FILES`.

The audit checked:

- Workbook readability and OpenXML ZIP validity for every `.xlsx` file under the project root.
- Active `.xlsx` inventory under `GC TEXT FILES` and absence of active `.numbers` files there.
- Manifest hash integrity for archived `.numbers` originals and converted `.xlsx` files.
- Direct value comparison from archived `.numbers` files to exported `.xlsx` files for all manifest rows, accounting for the Excel title-row offset.
- Transcript accounting for active workbooks: `FILE NAME` references, missing referenced files, unindexed transcript files, duplicate filenames, duplicate ISO timestamps, and row-count mismatches where exact filename checks were unavailable.

## Executive Summary

- `all_xlsx_count`: 44
- `active_xlsx_under_gc_text_files_count`: 41
- `active_numbers_under_gc_text_files_count`: 0
- `all_numbers_count`: 43
- `archive_original_numbers_count`: 42
- `manifest_row_count`: 42
- `workbook_open_failures_count`: 0
- `manifest_failures_count`: 1
- `numbers_to_xlsx_comparison_failures_count`: 1
- `active_filename_check_failures_count`: 0
- `active_filename_no_column_count`: 2
- `active_row_count_mismatches_count`: 0
- `active_blank_required_cells_workbooks_count`: 10
- `active_duplicate_filename_workbooks_count`: 0
- `active_duplicate_iso_workbooks_count`: 0
- `migration_core_status`: FAIL
- `historical_accounting_status`: PASS_WITH_CAVEATS

## Findings

- Core migration integrity requires review. See the failure tables below.
- Exact filename accounting passed for every active workbook that has a `FILE NAME` column: no referenced transcript is missing, and no same-folder transcript is unindexed.
- 2 active workbook(s) do not contain a `FILE NAME` column. For these early/historical directories, exact filename-level reconciliation is structurally unavailable; row-count reconciliation was used as a secondary check.
- 10 active workbook(s) contain blank cells in columns that function as historical metadata columns. These are accounting caveats, not migration-conversion failures, because the values are blank in both the archived Numbers originals and the Excel exports.

## Active Workbook Accounting Detail

| path | data_rows | filename_check_status | rows_with_filename | transcript_files_in_folder | referenced_transcript_files | row_count_matches_transcript_count | blank_required_cells |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GC TEXT FILES/GC GPT-4/EARLY COSMIC CHATS/EARLY COSMIC CHATS DIRECTORY.xlsx | 81 | no_file_name_column | 0 | 81 | 0 | True | [] |
| GC TEXT FILES/GC GPT-4/EARLY EXTRA CHATS/EARLY EXTRA CHATS.xlsx | 40 | pass | 40 | 40 | 40 | True | [{"column": "AUTO-GENERATED TITLE", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 27, 28, 30], "count": 24}] |
| GC TEXT FILES/GC GPT-4/EARLY GPT-4 ADDENDUM/EARLY GPT-4 ADDENDUM.xlsx | 25 | pass | 25 | 25 | 25 | True | [] |
| GC TEXT FILES/GC GPT-4/EARLY GPT-4 DIRECTORY/EARLY GPT-4 DIRECTORY.xlsx | 59 | pass | 59 | 59 | 59 | True | [] |
| GC TEXT FILES/GC GPT-4/EARLY TEST DIRECTORY/EARLY TEST DIRECTORY.xlsx | 30 | pass | 30 | 30 | 30 | True | [] |
| GC TEXT FILES/GC GPT-4/EXTRA CHATS DIRECTORY/EXTRA CHATS DIRECTORY.xlsx | 39 | no_file_name_column | 0 | 39 | 0 | True | [] |
| GC TEXT FILES/GC GPT-4.1/GC AI/GC GPT-4.1 AI.xlsx | 8 | pass | 8 | 8 | 8 | True | [] |
| GC TEXT FILES/GC GPT-4.1/GC COSMOLOGY/GC GPT-4.1 COSMOLOGY.xlsx | 24 | pass | 24 | 24 | 24 | True | [] |
| GC TEXT FILES/GC GPT-4.1/GC EXTRA CHATS/GC EXTRA CHATS.xlsx | 4 | pass | 4 | 4 | 4 | True | [] |
| GC TEXT FILES/GC GPT-4.1/GC MUSIC/GC GPT-4.1 MUSIC.xlsx | 13 | pass | 4 | 4 | 4 | True | [{"column": "DATE", "rows": [7, 8, 9, 10, 11, 12, 13, 14, 15], "count": 9}, {"column": "TIMESTAMP (ISO 8601)", "rows": [7, 8, 9, 10, 11, 12, 13, 14, 15], "count": 9}, {"column": "AUTO-GENERATED TITLE", "rows": [7, 8, 9, 10, 11, 12, 13, 1... |
| GC TEXT FILES/GC GPT-4.1/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC GPT-4.1 DRAFTS.xlsx | 5 | pass | 5 | 5 | 5 | True | [] |
| GC TEXT FILES/GC GPT-4.1/GC TECHNOLOGY/GC GPT-4.1 TECHNOLOGY.xlsx | 4 | pass | 4 | 4 | 4 | True | [] |
| GC TEXT FILES/GC GPT-5.0/GC AI/GC AI.xlsx | 1 | pass | 1 | 1 | 1 | True | [] |
| GC TEXT FILES/GC GPT-5.0/GC COSMOLOGY/GC COSMOLOGY.xlsx | 7 | pass | 7 | 7 | 7 | True | [] |
| GC TEXT FILES/GC GPT-5.0/GC INDUSTRY/GC INDUSTRY.xlsx | 2 | pass | 2 | 2 | 2 | True | [] |
| GC TEXT FILES/GC GPT-5.0/GC TECHNOLOGY/GC TECHNOLOGY.xlsx | 1 | pass | 1 | 1 | 1 | True | [] |
| GC TEXT FILES/GC GPT-5.2/GC AI/GC AI.xlsx | 4 | pass | 4 | 4 | 4 | True | [] |
| GC TEXT FILES/GC GPT-5.2/GC COSMOLOGY/GC COSMOLOGY.xlsx | 5 | pass | 5 | 5 | 5 | True | [] |
| GC TEXT FILES/GC GPT-5.2/GC FIELDS/GC FIELDS.xlsx | 18 | pass | 18 | 18 | 18 | True | [] |
| GC TEXT FILES/GC GPT-5.2/GC INDUSTRY/GC INDUSTRY.xlsx | 1 | pass | 1 | 1 | 1 | True | [] |
| GC TEXT FILES/GC GPT-5.2/GC MUSIC ERAS/GC MUSIC ERAS.xlsx | 1 | pass | 1 | 1 | 1 | True | [] |
| GC TEXT FILES/GC GPT-5.2/GC MUSIC GENRES/GC MUSIC GENRES.xlsx | 4 | pass | 4 | 4 | 4 | True | [] |
| GC TEXT FILES/GC GPT-5.2/GC SUPPLEMENTARY MATERIALS/GC PROTOCOL ERRORS/GC PROTOCOL ERRORS.xlsx | 1 | pass | 1 | 1 | 1 | True | [] |
| GC TEXT FILES/GC GPT-5.4/GC EXTRA CHATS/GC EXTRA CHATS.xlsx | 7 | pass | 7 | 7 | 7 | True | [] |
| GC TEXT FILES/GC GPT-5.4/GC MILITARY/GC MILITARY.xlsx | 12 | pass | 12 | 12 | 12 | True | [] |
| GC TEXT FILES/GC GPT-5.4/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx | 5 | pass | 5 | 5 | 5 | True | [] |
| GC TEXT FILES/GC GPT-5.4/GC SUPPLEMENTARY MATERIALS/GC PROTOCOL ERRORS/GC PROTOCOL ERRORS.xlsx | 1 | pass | 1 | 1 | 1 | True | [] |
| GC TEXT FILES/GC GPT-5.4/GC USA/GC USA.xlsx | 1 | pass | 1 | 1 | 1 | True | [] |
| GC TEXT FILES/GC GPT-5.5/GC AI:ML/GC AI:ML.xlsx | 23 | pass | 2 | 2 | 2 | True | [{"column": "DATE", "rows": [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25], "count": 21}, {"column": "TIMESTAMP (ISO 8601)", "rows": [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23,... |
| GC TEXT FILES/GC GPT-5.5/GC COSMOLOGY/GC COSMOLOGY.xlsx | 29 | pass | 0 | 0 | 0 | True | [{"column": "DATE", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27], "count": 29}, {"column": "TIMESTAMP (ISO 8601)", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18,... |
| GC TEXT FILES/GC GPT-5.5/GC EXPERIMENTAL/GC EXPERIMENTAL.xlsx | 14 | pass | 14 | 14 | 14 | True | [] |
| GC TEXT FILES/GC GPT-5.5/GC EXTRA CHATS/GC EXTRA CHATS.xlsx | 0 | pass | 0 | 0 | 0 | True | [] |
| GC TEXT FILES/GC GPT-5.5/GC FIELDS/GC FIELDS.xlsx | 18 | pass | 1 | 1 | 1 | True | [{"column": "DATE", "rows": [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], "count": 17}, {"column": "TIMESTAMP (ISO 8601)", "rows": [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], "count": 17}, {"column":... |
| GC TEXT FILES/GC GPT-5.5/GC MATH/GC MATH.xlsx | 33 | pass | 0 | 0 | 0 | True | [{"column": "DATE", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27], "count": 33}, {"column": "TIMESTAMP (ISO 8601)", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18,... |
| GC TEXT FILES/GC GPT-5.5/GC MUSIC/GC MUSIC.xlsx | 17 | pass | 0 | 0 | 0 | True | [{"column": "DATE", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19], "count": 17}, {"column": "TIMESTAMP (ISO 8601)", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19], "count": 17}, {"column": "... |
| GC TEXT FILES/GC GPT-5.5/GC QUANTUM/GC QUANTUM.xlsx | 31 | pass | 0 | 0 | 0 | True | [{"column": "DATE", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27], "count": 31}, {"column": "TIMESTAMP (ISO 8601)", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18,... |
| GC TEXT FILES/GC GPT-5.5/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx | 1 | pass | 1 | 1 | 1 | True | [] |
| GC TEXT FILES/GC GPT-5.5/GC TECHNOLOGY/GC TECHNOLOGY.xlsx | 27 | pass | 8 | 8 | 8 | True | [{"column": "DATE", "rows": [11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29], "count": 19}, {"column": "TIMESTAMP (ISO 8601)", "rows": [11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 2... |
| GC TEXT FILES/GC GPT-OSS-20B/GC COSMOLOGY/GC COSMOLOGY.xlsx | 29 | pass | 0 | 0 | 0 | True | [{"column": "DATE", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27], "count": 29}, {"column": "TIMESTAMP (ISO 8601)", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18,... |
| GC TEXT FILES/GC GPT-OSS-20B/GC EXTRA CHATS/GC EXTRA CHATS.xlsx | 2 | pass | 2 | 2 | 2 | True | [] |
| GC TEXT FILES/GC GPT-OSS-20B/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx | 5 | pass | 5 | 5 | 5 | True | [] |

## Filename Accounting Failures

None.

## Active Workbooks Without FILE NAME Column

| path | data_rows | transcript_files_in_folder | row_count_matches_transcript_count | headers |
| --- | --- | --- | --- | --- |
| GC TEXT FILES/GC GPT-4/EARLY COSMIC CHATS/EARLY COSMIC CHATS DIRECTORY.xlsx | 81 | 81 | True | ["CHAT", "DATE", "TIMESTAMP (ISO 8601)", "TITLE"] |
| GC TEXT FILES/GC GPT-4/EXTRA CHATS DIRECTORY/EXTRA CHATS DIRECTORY.xlsx | 39 | 39 | True | ["TITLE OF CONVERSATION", "DATE", "TIMESTAMP (ISO 8601)", "AUTO-GENERATED TITLE"] |

## Blank Metadata Caveats

| path | blank_required_cells |
| --- | --- |
| GC TEXT FILES/GC GPT-4/EARLY EXTRA CHATS/EARLY EXTRA CHATS.xlsx | [{"column": "AUTO-GENERATED TITLE", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 27, 28, 30], "count": 24}] |
| GC TEXT FILES/GC GPT-4.1/GC MUSIC/GC GPT-4.1 MUSIC.xlsx | [{"column": "DATE", "rows": [7, 8, 9, 10, 11, 12, 13, 14, 15], "count": 9}, {"column": "TIMESTAMP (ISO 8601)", "rows": [7, 8, 9, 10, 11, 12, 13, 14, 15], "count": 9}, {"column": "AUTO-GENERATED TITLE", "rows": [7, 8, 9, 10, 11, 12, 13, 1... |
| GC TEXT FILES/GC GPT-5.5/GC AI:ML/GC AI:ML.xlsx | [{"column": "DATE", "rows": [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25], "count": 21}, {"column": "TIMESTAMP (ISO 8601)", "rows": [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23,... |
| GC TEXT FILES/GC GPT-5.5/GC COSMOLOGY/GC COSMOLOGY.xlsx | [{"column": "DATE", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27], "count": 29}, {"column": "TIMESTAMP (ISO 8601)", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18,... |
| GC TEXT FILES/GC GPT-5.5/GC FIELDS/GC FIELDS.xlsx | [{"column": "DATE", "rows": [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], "count": 17}, {"column": "TIMESTAMP (ISO 8601)", "rows": [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], "count": 17}, {"column":... |
| GC TEXT FILES/GC GPT-5.5/GC MATH/GC MATH.xlsx | [{"column": "DATE", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27], "count": 33}, {"column": "TIMESTAMP (ISO 8601)", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18,... |
| GC TEXT FILES/GC GPT-5.5/GC MUSIC/GC MUSIC.xlsx | [{"column": "DATE", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19], "count": 17}, {"column": "TIMESTAMP (ISO 8601)", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19], "count": 17}, {"column": "... |
| GC TEXT FILES/GC GPT-5.5/GC QUANTUM/GC QUANTUM.xlsx | [{"column": "DATE", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27], "count": 31}, {"column": "TIMESTAMP (ISO 8601)", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18,... |
| GC TEXT FILES/GC GPT-5.5/GC TECHNOLOGY/GC TECHNOLOGY.xlsx | [{"column": "DATE", "rows": [11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29], "count": 19}, {"column": "TIMESTAMP (ISO 8601)", "rows": [11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 2... |
| GC TEXT FILES/GC GPT-OSS-20B/GC COSMOLOGY/GC COSMOLOGY.xlsx | [{"column": "DATE", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27], "count": 29}, {"column": "TIMESTAMP (ISO 8601)", "rows": [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18,... |

## Duplicate Filename Caveats

None.

## Duplicate ISO Timestamp Caveats

None.

## Manifest Integrity Failures

| source_path | archive_copy_exists_now | xlsx_exists_now | archive_hash_matches_recorded_source_hash | archive_hash_matches_recorded_archive_hash | xlsx_hash_matches_recorded_xlsx_hash | active_source_removed_ok |
| --- | --- | --- | --- | --- | --- | --- |
| GC TEXT FILES/GC GPT-OSS-20B/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.numbers | True | True | True | True | False | True |

## Numbers-to-Excel Value Comparison Failures

| archive_copy_path | xlsx_path | status | value_mismatch_count | dimension_mismatches | table_title_mismatches | value_mismatch_examples | numbers_error |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GC ARCHIVE/GC 2026/GC SPREADSHEET MIGRATION 2026-07-04/ORIGINAL NUMBERS FILES/GC TEXT FILES/GC GPT-OSS-20B/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.numbers | GC TEXT FILES/GC GPT-OSS-20B/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx | fail | 1 | [] | [] | [{"worksheet": "Sheet 1 - GRAND CHRONOLOGY - DR", "numbers_row": 4, "numbers_col": 5, "excel_row": 5, "excel_col": 5, "numbers_value": "This file preserves an official Grand Chronology draft record from the first controlled live local-Ol... |  |

## Interpretation

The audit can verify spreadsheet migration fidelity, file accounting, and metadata presence. It cannot independently verify whether every historical claim inside each archived transcript is factually correct; that would require a separate historical-content review against scholarly sources. Within the migration/accounting scope, the core conversion process is structurally verifiable by hashes, workbook readability, and direct value comparison between archived Numbers originals and Excel exports.

