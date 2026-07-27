# Grand Chronology Spreadsheet Post-Migration Final Review

Generated from audit evidence: 2026-07-05T21:27:31-04:00

## Conclusion

The spreadsheet migration is successful with documented caveats. The active Apple Numbers files were removed from `GC TEXT FILES`, the archived Numbers originals are preserved, the Excel workbooks are readable by both standard OpenXML tooling and the Codex spreadsheet runtime, and the active transcript-index workbooks account for all same-folder transcript files found during the audit.

The one apparent hash/value divergence is not a conversion failure. It is a post-migration active Excel update to `GC TEXT FILES/GC GPT-OSS-20B/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx`, made after the migration manifest was generated, to account for a July 4, 2026 draft transcript and to expand preservation notes for an earlier draft row.

This audit does not certify the factual accuracy of every historical claim inside the transcripts. It certifies migration fidelity, spreadsheet readability, archival preservation, and transcript-index accounting.

## Inventory

- `xlsx_total`: 44
- `active_xlsx_under_gc_text_files`: 41
- `active_numbers_under_gc_text_files`: 0
- `archived_original_numbers`: 42
- `all_numbers_files`: 43
- `manifest_rows`: 42
- `active_workbooks`: 41
- `active_data_rows`: 632
- `active_transcript_files_accounted`: 427
- `active_rows_with_filename`: 307
- `placeholder_or_planning_rows_without_filename`: 205
- `csv_like_files_checked`: 17

## Validation Results

- `xlsx_zip_openxml_failures`: 0
- `openpyxl_formula_cells`: 0
- `openpyxl_error_cells`: 0
- `artifact_tool_import_failures`: 0
- `artifact_tool_sheet_inspect_failures`: 0
- `artifact_tool_error_scan_failures`: 0
- `csv_read_failures`: 0
- `csv_empty_files`: 0

Additional validation detail: all 42 manifest-listed archived Numbers originals still exist and their archive-copy hashes match the recorded source hashes. Forty-one current `.xlsx` files still match their recorded migration hashes. The remaining current `.xlsx` file differs because it was actively updated after the migration manifest was created.

## Transcript Accounting

- `active_filename_check_failures`: 0
- `active_workbooks_without_file_name_column`: 2
- `missing_referenced_transcripts`: 0
- `unindexed_same_folder_transcripts`: 0
- `duplicate_filenames`: 0
- `duplicate_iso_timestamps`: 0
- `row_count_mismatches`: 0

- Active transcript files accounted for by workbook rows: 427
- Active rows with explicit filenames: 307
- Planning or placeholder rows without filenames in filename-capable workbooks: 205

## Post-Migration Active Excel Update

- `GC TEXT FILES/GC GPT-OSS-20B/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx`
  - Classification: `post_migration_active_index_update`
  - Recorded migration SHA-256: `6c23db507155897f78391ea8dd54fb52290912b1a1f0cf287bdc67a4f69c6aaa`
  - Current SHA-256: `7a94ff7ca7d8c26b832d23e050149c3ff1d326af6344d96bd49914018f7f5c46`
  - Evidence: Migration manifest mtime: 2026-07-04 12:47:51 EDT.
  - Evidence: Current workbook mtime: 2026-07-04 16:23:14 EDT.
  - Evidence: Newly indexed draft transcript mtime: 2026-07-04 16:12:17 EDT.
  - Evidence: The current workbook has five transcript rows and the folder contains five transcript files.
  - Evidence: The added July 4 row is listed in GC TEXT FILES/GC INDEX/non_35x35_affected_sessions_chronological.csv.

## Standalone Archive Workbooks

- `GC ARCHIVE/GC 2026/EARLY EXTRA CHATS.xlsx`: `historical_snapshot_not_active_source_of_truth`. Valid workbook. It is older than the active EARLY EXTRA CHATS workbook, lacks the active NOTES column, and lacks two rows now present in the active workbook.
- `GC ARCHIVE/GC 2026/GC GPT-4.1 DRAFTS.xlsx`: `historical_snapshot_value_equivalent_to_active_after_title_row_offset`. Valid workbook. Its values match the active GPT-4.1 drafts workbook once the active Excel title row is disregarded.

## Caveats

- Two early GPT-4 active workbooks do not contain a FILE NAME column, so exact filename-level reconciliation is not structurally possible for them; their row counts match the transcript-file counts in their folders.
- Several active workbooks contain planning or placeholder rows without filenames or timestamps. These are not unaccounted transcripts because there are no same-folder transcript files missing from the indexes.
- This audit validates spreadsheet conversion fidelity, archive accounting, and transcript index coverage. It does not independently verify the factual correctness of every historical claim inside the archived transcripts.

## Related Audit Artifacts

- `gc_spreadsheet_post_migration_audit_2026-07-05.json`
- `gc_spreadsheet_post_migration_audit_2026-07-05.csv`
- `gc_spreadsheet_post_migration_audit_2026-07-05.md`
- `gc_spreadsheet_artifact_tool_audit_2026-07-05.json`
- `gc_csv_spreadsheet_readability_audit_2026-07-05.json`
- `gc_spreadsheet_post_migration_final_review_2026-07-05.json`
