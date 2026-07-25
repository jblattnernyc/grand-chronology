# Grand Chronology Spreadsheet Path Normalization

Date: July 8, 2026

## Purpose

Microsoft Excel does not fully support a colon (`:`) in a workbook filename or
in any containing directory name. The affected workbook was valid, but Excel
misparsed its path and reported that the file could not be found.

## Authorized Change

The following path-only normalization was authorized:

- Original directory: `GC TEXT FILES/GC GPT-5.5/GC AI:ML`
- Current directory: `GC TEXT FILES/GC GPT-5.5/GC AI-ML`
- Original workbook: `GC AI:ML.xlsx`
- Current workbook: `GC AI-ML.xlsx`

No spreadsheet cells, formulas, styles, or workbook package contents were
changed. No transcript filename or transcript content was changed.

## Preservation Verification

The SHA-256 hashes recorded before the rename remained unchanged afterward:

| File | SHA-256 |
|---|---|
| `2026-4-25 10-51-58-What_is_AI.md` | `48ee61d1ccf9da04011c360d771fee3cc1190e6a7d3975001c084cac9806cb59` |
| `2026-4-26 16-11-3-What_is_AI.md` | `288ae9acc3dfe46080dd0f95023ad92b9c90f0cce3d2c986a6e694c967c57e51` |
| `2026-7-8 16-4-39-Gerald_Ford_BYU_Briefing.md` | `5e2387a82ca7da12aebb43e2174dd4515a4fd29a247c9a9be5a64206f22d405a` |
| `GC AI-ML.xlsx` | `99215cb3c952e0584ce8968a7f85a59eeecad47711b3b53857e0e21d5e1a3135` |

## Reference Handling

Live private-project NLP documentation was updated to use the current
directory path. The generated SQLite catalog was rebuilt from the current
filesystem and now records all three transcripts under `GC GPT-5.5/GC AI-ML`.

Historical migration manifests and audits were not rewritten. Their references
to `GC AI:ML` accurately record the paths that existed when those artifacts
were created. The separately maintained `GC PUBLIC EDITION` tree was not
changed.
