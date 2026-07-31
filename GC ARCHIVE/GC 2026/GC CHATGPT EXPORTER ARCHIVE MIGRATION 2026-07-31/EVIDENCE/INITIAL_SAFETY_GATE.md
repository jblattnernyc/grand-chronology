# Initial Safety and State Gate

Gate date: July 31, 2026  
Inspection basis: local read-only filesystem, SQLite, and Git state; no fetch or network access

## Result

**PASS.** The authorized Phase 1 directory did not exist before the gate, the worktree was clean, the Phase 0 report matched its expected bytes and checksum, and the current corpus matched the Phase 0 baseline exactly.

## Git State

- Branch: `main`
- HEAD: `860b1d8530d0cff99f1b1992e36c2ebd28d696a7`
- Locally recorded upstream: `origin/main`
- Local divergence: ahead 0, behind 0
- Initial short status: `## main...origin/main`
- Tracked, staged, and untracked changes: none
- Existing transcript pending changes: none
- Existing tracked `GC ARCHIVE` pending changes: none

No Git write and no network operation was performed.

## Phase 0 Report Gate

- Original path: `/Users/john-blattner/Desktop/GRAND CHRONOLOGY CHATGPT EXPORTER ARCHIVE MIGRATION - PHASE 0 REPORT - 2026-07-30.md`
- Byte count: 51,917
- SHA-256: `9f3dcd57f6fdae52fbcbffac31a66f156b510a955b9ae688fde210ec309fe6bd`
- Result: exact match

## Corpus Gate

| Measure | Current | Expected | Result |
|---|---:|---:|---|
| Total transcripts | 432 | 432 | Match |
| Markdown transcripts | 171 | 171 | Match |
| Legacy TXT transcripts | 261 | 261 | Match |
| Hosted-ChatGPT candidates | 164 | 164 | Match |
| GPT-OSS/Ollama Markdown | 7 | 7 | Match |
| Direct recognizable IDs | 97 | 97 | Match |
| Previously reconciled | 64 | 64 | Match |
| Unmatched candidates | 3 | 3 | Match |
| Workbooks | 45 | 45 | Match |
| SQLite sessions | 432 | 432 | Match |
| SQLite schema | 4 | 4 | Match |
| Extraction rules | `2026-07-07.1` | `2026-07-07.1` | Match |

Generation counts were also reconciled: GPT-4 274; GPT-4.1 49; GPT-5.0 11; GPT-5.2 34; GPT-5.4 26; GPT-5.5 27; GPT-5.6 four; GPT-OSS-20B seven.

The SQLite database was opened using URI `mode=ro&immutable=1`, followed by `PRAGMA query_only=ON`. All 432 stored paths, byte counts, and SHA-256 values matched the current files. No SQLite sidecar existed before or after inspection.
