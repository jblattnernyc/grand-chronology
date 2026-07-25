# Assessment Command and Runtime Record

## Runtime

- Host operating system: macOS 26.5.2, build 25F84
- Kernel: Darwin 25.5.0, arm64
- Shell: zsh 5.9
- Ruby used for read-only aggregate hashing: 2.6.10
- jq used for JSON parsing: 1.8.2
- Git used for read-only inspection: 2.55.0
- shasum: 6.02
- Repository: `/Users/john-blattner/Documents/GRAND CHRONOLOGY`
- Assessment start: `2026-07-25T02:59:10Z`

The assessed Stager runtime recorded in completed Phase 5 and pilot evidence was Python 3.12.13 with Pillow 12.2.0. Python and Pillow were not invoked by this assessment.

## Read-Only Inspection Classes

The assessment used only local read-only commands before creating authorized records:

- `find`, `rg`, `sed`, `head`, `tail`, `wc`, `stat`, `ls`, and `du` to locate, count, and inspect authorized evidence and protected file metadata;
- `jq` to parse and inspect JSON evidence;
- `shasum -a 256` to hash files and verify applicable checksum manifests;
- Ruby `Digest::SHA256` in a read-only process to compute deterministic aggregate commitments for protected categories;
- `git branch --show-current`, `git rev-parse HEAD`, `git status --porcelain=v2`, `git diff --binary`, and `git diff --cached --binary` to capture the required read-only Git baseline;
- `date`, `sw_vers`, `uname`, and version-reporting commands to record time and runtime identity; and
- `apply_patch` to create only the authorized additive assessment records.

No Stager subcommand was run. No Stager module was imported. No Grand Chronology Verifier command, module, MCP verifier operation, test, or report generation was run. No Runner, NLP, MCP Server, spreadsheet application, database tool, index tool, browser, network client, package manager, or external service was used.

## Checksum Procedure

The assessment:

1. discovered 53 `.sha256` checksum-bearing files beneath the completed evidence root;
2. verified directly applicable immutable evidence and package manifests;
3. directly reverified all 233 entries in the Phase 1–3 `artifact_checksums.csv`;
4. verified the Stager's 32-entry release manifest;
5. reviewed completed, sealed verification records for the 1,148-entry July 21 source-package manifest without reopening the export ZIP;
6. distinguished Phase 4 historical worktree checksum inventories from present-state evidence manifests; and
7. captured a new present-state Git baseline separately.

The generic manifest pass parsed 2,430 checksum records. It produced 2,384 current-file matches and two opaque digest-stream records. Forty-two changed paths and two absent paths belonged exclusively to historical Phase 4 worktree inventories. Those observations were not treated as failed completed evidence because the historical inventory files themselves are verified by the enclosing Phase 4 manifest, and they do not assert present worktree identity.

## Read-Only Diagnostic Anomalies

One initial shell attempt to verify `artifact_checksums.csv` used the zsh special variable name `path`, which temporarily changed `PATH` inside that child shell. The attempt therefore emitted invalid missing-command and missing-file diagnostics. It made no writes and its results were discarded. The verification was rerun in a fresh shell using `file_path`, explicit system command paths, and all 233 entries passed with zero failures.

One first aggregate-hash traversal included generated dependency and build trees in protected application directories and was manually interrupted after it proved unnecessarily broad. It made no writes and produced no retained result. The required protected application **source** baseline was then computed over the 149 repository-tracked Runner, Verifier, NLP, and MCP Server source and documentation files, matching the established project preservation scope.

## Write Record

All created records were written only beneath:

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC OPENAI JSON TO MARKDOWN CONVERTER 2026-07-22/PHASE 5 STAGING AND VALIDATION/OPERATIONAL ADOPTION ASSESSMENT - STAGER 1.0.1-PHASE5`

The owner-authorization receipt and pre-assessment preservation baseline were the first records written.

No completed evidence was modified. No write occurred beneath `GC TEXT FILES`. No Git write operation was performed. Read-only Git inspection was performed as expressly required.

## External and Application Boundaries

- Network access used: no
- External retrieval used: no
- OpenAI export ZIP opened or processed: no
- OpenAI conversation processed: no
- Stager executed, imported, launched, tested, or emulated: no
- Verifier executed, imported, launched, tested, emulated, or depended upon: no
- Spreadsheet opened or modified: no
- Database, index, or sidecar opened, queried, rebuilt, or modified: no
- Backup created, modified, verified, or transmitted: no
- Git branch, index, worktree, commit, remote, tag, or configuration modified: no
- Assessment evidence published or externally transmitted: no

