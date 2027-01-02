# Grand Chronology Notes Assessment, Runner 4.1.0 and Draft Runner 0.14.0-personal

**Project closeout · January 1, 2027**

| Decision | Record |
|---|---|
| Project disposition | **COMPLETE** · Both applications accepted on January 1, 2027 |
| Official Runner disposition | **Complete and accepted** |
| Private Draft Runner disposition | **Accepted from source** · Draft Runner 0.14.0-personal, January 1, 2027 |
| Owner | John Blattner |
| Accepted operational release | Grand Chronology Runner 4.1.0, January 1, 2027 |
| Closeout review | **Accepted by John Blattner on January 1, 2027** |
| Custody | Authorized archival destination · `GC ARCHIVE/GC 2027/GC NOTES ASSESSMENT - 2027-01-01` |

## Outcome

The project examined how Grand Chronology recorded additional information in closing prompts and implemented an optional Notes field in the official Runner. John Blattner accepted the assessment and register, approved the revised design, tested and accepted the source application, and subsequently tested and accepted the installed release. John Blattner also tested Draft Runner 0.14.0-personal from source and accepted its appearance and operation after the final spacing revision. On January 1, 2027, John Blattner accepted the coordinated closeout for both applications and authorized archival accession of the complete three-document workspace.

## Historical basis

Of 551 filed session records, 469 remained after excluding 80 drafts and two additional full-length Autorunner records. Of those 469, 347 had closing metadata at user turn 35. Only the December 20, 2026 Postmodern Music Extra Chat contained a literal `NOTES:` section at that position. Nineteen other 35th prompts contained `SOURCES:` entries. The two May 2024 attachment notes occurred at turn 32. The filing and turn counts describe the historical record without certifying every file against the current protocol.

Across the wider 551-file collection, 80 literal Notes occurrences represented 21 distinct blocks. The register preserves draft and automation examples separately so that repeated declarations cannot be mistaken for routine use in full sessions. Two additional historical comparisons fall outside the filed collection. The evidence supports occasional contextual explanation without requiring another field in every closing message.

## Design decision and implementation

The initial unreleased design used a File menu command, a conditional editor, conversation-specific storage, confirmation and additional validation. After reviewing that design, the owner chose consistency with MORE ABOUT YOU. Runner 4.1.0 implements the following behavior.

- NOTES is permanently visible after CONNECTOR SEARCH and before the numbering checkbox. None leaves retained text visible in gray. Custom enables multiline editing.
- None and blank Custom text omit the entire section. Populated Custom text appears immediately before the automatic timestamp. Prompts #1–#34 and the terminal summary request are unchanged.
- All five None/Custom controls retain text and selection through completion, progress resets, new runs, ID changes and restart. Hard reset clears the controls and restores None.
- Existing general checks remain. The File command, separate confirmation, ID association and Notes-specific content checks were removed. The private Draft Runner retains its fixed declaration.

The minor version increment from 4.0.0 reflects an additive capability in the existing optional metadata position. The accepted release requires no historical transcript conversion.

## Release and verification evidence

| Check | Recorded result |
|---|---|
| Runner source | 48 of 48 tests passed, including five macOS GUI tests using temporary state. |
| Interface | The Notes editor matched MORE ABOUT YOU at three window widths. Tests covered both modes, retention, restart and Hard reset. |
| Baseline comparison | 96 configurations matched 4.0.0 output with only the expected populated Notes insertion. |
| Verifier compatibility | 44 of 44 Verifier tests passed with ReportLab available. Runner tests also exercised synthetic 35-pair transcripts in legacy and Mark Zhao formats. |
| Packaging | The versioned DMG passed checksum verification. Its application passed strict signature verification after read-only mounting. |
| Installation | The installed executable matched the packaged executable. Embedded Runner code matched the accepted source and passed all 48 tests again. |
| Launch and acceptance | The isolated launch reported 4.1.0. John Blattner subsequently tested and accepted the installed application. |
| Documentation reconciliation | The project guidelines, project and Runner user guides, both applicable agent instructions, Runner README, changelog and assessment record the accepted behavior. |

The build workspace acquired Finder metadata that interfered with strict verification of the intermediate copy. The packaging procedure used a clean copy. Strict signature checks succeeded on the mounted release and installed application. The first isolated launch lacked a temporary cache directory. A repeat with a complete temporary home succeeded. The application uses an ad-hoc signature and is not notarized.

**Installed path** · `/Applications/Grand Chronology Runner.app`  
**Bundle identifier** · `com.johnblattner.grandchronology.v4_1`  
**Local package** · `GC APPS/GC RUNNER/GC RUNNER BUILDER/release/Grand Chronology Runner v4.1.0.dmg`

The following SHA-256 values identify the reviewed files. The application and package remain outside this assessment workspace.

| File | SHA-256 |
|---|---|
| Accepted `gc_runner.py` | `89563060b685dd797f07a184998467a6efd47fbfe93d1dc60847a349a751fcd5` |
| Runner 4.1.0 DMG | `8c2baadde76052c78397b225b9d5b7a346b2f57c0ba7a9c1df47555d9d2d25d8` |
| Unchanged Chronological Register | `d4ab1d3b863938d78f0440fe38c73c8ab15954a3b1ef03286900d31f049e93d3` |

## Private Draft Runner extension · January 1, 2027

The source for `0.14.0-personal` adds the permanent NOTES editor after CONNECTOR SEARCH. The six-prompt draft retains its mandatory declaration under one heading. The January 1 spacing revision places exactly one blank line between the declaration and populated Custom text. Internal paragraphs remain intact. None and blank Custom preserve prior output. Private schema 11 retains both fields independently of official Runner state. Hard reset clears the supplementary text and restores None.

| Source check | Result |
|---|---|
| Embedded checks and macOS Tk smoke test | Passed using synthetic data. |
| Draft Runner regression suite | All 29 tests passed, including three GUI tests. Coverage included automatic saving, retained disabled text, completion, ID changes, restart, both progress actions, Hard reset and fresh copy-time timestamps. |
| Interface comparison | Compared with Runner 4.1.0 at 950 × 620, 1100 × 900, 1400 × 900 and 1920 × 1050, then returned to the smallest size. The editor precedes numbering in both forms. Draft Runner retains its additional profile notice above the shared controls. |
| Initial comparison | The initial 0.14.0-personal implementation differed from 0.13.0-personal only for populated Custom notes across 128 configurations with matched timestamps. |
| Spacing revision | Compared all six prompts and matched-time Prompt #35 output against the preceding 0.14.0-personal source in 384 configurations. All 256 None or blank Custom cases were identical. The other 128 gained exactly one blank line after the declaration. |
| Preservation | Official source and Chronological Register matched the SHA-256 values above. |

The preceding Draft source SHA-256 was `0ed4a3882d707150d5922a4cbd983ca9c421d7e99911b9c14cefea33641aca49`. The revised source SHA-256 is `edbda8453ba37cf4839f5629de57ded11da8e7e644ea7e34472f6d1e1fcca970`.

## Closeout verification · January 1, 2027

The source suites passed again at closeout. Runner passed 48 tests, Draft Runner passed 29 and Verifier passed 44 **(121 total)**. Draft Runner also passed its embedded checks and Tk smoke test. The first Verifier run skipped a PDF test. The complete rerun used the existing environment with ReportLab and skipped none.

Both current source hashes, the Runner disk image and the Chronological Register matched the recorded values. The installed application identifies itself as 4.1.0. The installation, signature, embedded-code tests and historical comparison matrices above are prior verification evidence. The documentation review did not repeat those operations.

Continuing private maintenance belongs in `GC APPS/GC RUNNER/docs/GC DRAFT RUNNER/`. The tests establish source behavior only. The private application remains unpackaged, draft-only and prohibited from external-service operation. The official release and Verifier results above belong to the earlier release review.

## Operational limits

Review retained Notes before each submission. A populated Custom note can carry into an unrelated conversation. The model can address the text in its summary. Avoid private material, conflicting metadata labels and additional timestamp fragments. The Verifier preserves the raw block but extracts only the first line as the Notes value. Inspect the full message for completeness. Keep later corrections, workbook comments and editorial decisions separate.

The research covers accessible preserved records. It cannot establish the contents of unfiled or externally held sessions. No historical material was revised. The private extension did not change official Runner, Verifier, NLP, MCP Server, Autorunner, SQLite or workbook behavior.

## Preservation and continuing responsibility

The preservation set comprises the three documents below. Together they preserve the historical evidence, the reasons for the design revisions and the separate acceptance records for both applications.

| Workspace inventory | Purpose |
|---|---|
| [Notes Assessment](<GC NOTES ASSESSMENT - 2027-01-01.md>) | Research, alternatives, acceptance of both implementations and the final spacing decision |
| [Chronological Register](<GC CHRONOLOGICAL REGISTER OF FINAL PROMPT NOTES - 2027-01-01.md>) | Unchanged source excerpts, chronology and separate supplementary records |
| `CLOSEOUT.md` | Outcome, acceptance, limitations and custody |

### Workspace review

The workspace contains only the three Markdown documents listed above. No subdirectories, symbolic links, caches, build products or temporary files were present. The final assessment SHA-256 is `4928dd1e8161d4447c25e29d5aa5e8bb8813ab1bd2c67016d2f209ef0d2f1987`. The register checksum appears above. The pre-accession review confirmed the assessment and register checksums against the accepted inventory.

John Blattner removed the review screenshot from the workspace before accession. A subsequent inventory confirmed its exclusion from the preservation set.

**Accession authorized · January 1, 2027.** The destination review found no exact or case-only collision. The authorized procedure moves the complete folder once, verifies all three files against their pre-move checksums and confirms immutable protection on each file. Placement verification is recorded separately to preserve this document unchanged after accession.

Continuing maintenance belongs in `GC APPS/GC RUNNER/gc_runner.py`, with tests in `GC APPS/GC RUNNER/test_gc_runner.py` and builder source in `GC APPS/GC RUNNER/GC RUNNER BUILDER`. The assessment and register contain repository links relative to their original workspace. Interpret those references from the original repository-root location `GC NOTES ASSESSMENT - 2027-01-01` without rewriting the preserved documents.

John Blattner reserved staging, committing and pushing for separate authorization after his review and acceptance of the archival placement. Until publication, the Git remote does not protect these files.
