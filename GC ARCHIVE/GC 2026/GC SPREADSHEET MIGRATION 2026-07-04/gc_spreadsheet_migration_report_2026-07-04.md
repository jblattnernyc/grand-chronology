# Grand Chronology Spreadsheet Migration Report

Date: 2026-07-04

## Summary

- Apple Numbers source files inventoried: 42
- Original Numbers files copied into the 2026 migration archive: 42
- Source/archive SHA-256 matches: 42
- Excel workbooks now placed beside source files: 42
- Mirror backup Excel exports retained: 18
- Mirror backup hashes matching in-place workbooks: 18
- Validation passes: 42
- Validation failures: 0
- Formula cells detected in exported workbooks: 0
- Error cells detected in exported workbooks: 0
- Source folders unlocked to complete in-place placement: 18

## Method

1. Refreshed the `.numbers` inventory from the Grand Chronology repository.
2. Copied each original `.numbers` file into `GC ARCHIVE/GC 2026/GC SPREADSHEET MIGRATION 2026-07-04/ORIGINAL NUMBERS FILES`, preserving the source-relative path.
3. Verified each source/archive pair by SHA-256 hash.
4. Exported all source spreadsheets to Microsoft Excel `.xlsx` using Apple Numbers.
5. Removed the macOS `uchg` user-immutable flag from impacted source folders, after user authorization, so the converted `.xlsx` files could be placed beside their corresponding `.numbers` files.
6. Did not unlock or alter archived transcript files. Existing `.md` preservation records remain untouched.
7. Validated all `.xlsx` files as ZIP/Open XML packages and confirmed Codex spreadsheet-tool import/render success.

## Unlocked Source Folders

- `GC ARCHIVE/GC 2024/TEMPLATES/FIELDS OF STUDY/FIELD OF STUDY CHATS`: `uchg` -> `-`
- `GC TEXT FILES/GC GPT-5.0/GC AI`: `uchg` -> `-`
- `GC TEXT FILES/GC GPT-5.0/GC COSMOLOGY`: `uchg` -> `-`
- `GC TEXT FILES/GC GPT-5.0/GC INDUSTRY`: `uchg` -> `-`
- `GC TEXT FILES/GC GPT-5.0/GC TECHNOLOGY`: `uchg` -> `-`
- `GC TEXT FILES/GC GPT-5.2/GC AI`: `uchg` -> `-`
- `GC TEXT FILES/GC GPT-5.2/GC COSMOLOGY`: `uchg` -> `-`
- `GC TEXT FILES/GC GPT-5.2/GC FIELDS`: `uchg` -> `-`
- `GC TEXT FILES/GC GPT-5.2/GC INDUSTRY`: `uchg` -> `-`
- `GC TEXT FILES/GC GPT-5.2/GC MUSIC ERAS`: `uchg` -> `-`
- `GC TEXT FILES/GC GPT-5.2/GC MUSIC GENRES`: `uchg` -> `-`
- `GC TEXT FILES/GC GPT-5.2/GC SUPPLEMENTARY MATERIALS/GC PROTOCOL ERRORS`: `uchg` -> `-`
- `GC TEXT FILES/GC GPT-5.4/GC EXTRA CHATS`: `uchg` -> `-`
- `GC TEXT FILES/GC GPT-5.4/GC MILITARY`: `uchg` -> `-`
- `GC TEXT FILES/GC GPT-5.4/GC SUPPLEMENTARY MATERIALS/GC DRAFTS`: `uchg` -> `-`
- `GC TEXT FILES/GC GPT-5.4/GC SUPPLEMENTARY MATERIALS/GC PROTOCOL ERRORS`: `uchg` -> `-`
- `GC TEXT FILES/GC GPT-5.4/GC USA`: `uchg` -> `-`
- `GC TEXT FILES/GC GPT-5.5/GC SUPPLEMENTARY MATERIALS/GC DRAFTS`: `uchg` -> `-`

## Files

- Manifest CSV: `GC ARCHIVE/GC 2026/GC SPREADSHEET MIGRATION 2026-07-04/gc_spreadsheet_migration_manifest_2026-07-04.csv`
- Summary JSON: `GC ARCHIVE/GC 2026/GC SPREADSHEET MIGRATION 2026-07-04/gc_spreadsheet_migration_summary_2026-07-04.json`
- Original Numbers archive root: `GC ARCHIVE/GC 2026/GC SPREADSHEET MIGRATION 2026-07-04/ORIGINAL NUMBERS FILES`


## Final Cleanup

After user authorization, active Apple Numbers originals under `GC TEXT FILES` were removed after confirming that each file had both an in-place `.xlsx` replacement and a SHA-256-verified archived `.numbers` copy under `GC ARCHIVE/GC 2026/GC SPREADSHEET MIGRATION 2026-07-04/ORIGINAL NUMBERS FILES`.

- Active `.numbers` files removed from `GC TEXT FILES`: 41
- Remaining `.numbers` files under `GC TEXT FILES`: 0
- Active `.xlsx` files under `GC TEXT FILES`: 41
- Temporary staging workbook removed: True
- Removal log: `GC ARCHIVE/GC 2026/GC SPREADSHEET MIGRATION 2026-07-04/removed_active_numbers_files_2026-07-04.txt`

The archival `.numbers` copies in the migration archive remain preserved. The historical `.numbers` file already located under `GC ARCHIVE/GC 2024` was not removed because it is archival material rather than an active topic-folder spreadsheet.


## Redundant File Cleanup

After the full migration, validation, and active `.numbers` cleanup were complete, redundant intermediate Excel exports were removed with user authorization.

- Removed pilot conversion folder: `GC ARCHIVE/GC 2026/GC SPREADSHEET MIGRATION PILOT 2026-07-04`
- Pilot `.xlsx` files removed: 8
- Removed duplicate mirror backup folder: `GC ARCHIVE/GC 2026/GC SPREADSHEET MIGRATION 2026-07-04/EXCEL EXPORTS FOR LOCKED SOURCE FOLDERS`
- Duplicate mirror `.xlsx` files removed: 18
- Redundant cleanup log: `GC ARCHIVE/GC 2026/GC SPREADSHEET MIGRATION 2026-07-04/removed_redundant_files_2026-07-04.txt`

The active in-place `.xlsx` files under `GC TEXT FILES` and the archived original `.numbers` files under `ORIGINAL NUMBERS FILES` remain preserved.
