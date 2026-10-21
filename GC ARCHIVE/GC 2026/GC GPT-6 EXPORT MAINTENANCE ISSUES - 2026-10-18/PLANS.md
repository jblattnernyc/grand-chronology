# GPT-6 Export Maintenance Issues: Project Plan

**Project:** Grand Chronology  
**Owner and decision authority:** John Blattner  
**Prepared by:** Codex  
**Date:** October 18, 2026 (America/New_York)  
**Workspace:** GC GPT-6 EXPORT MAINTENANCE ISSUES - 2026-10-18  
**Updated:** October 20, 2026 (America/New_York)  
**Status:** CLOSED — COMPLETE WITH LIMITATIONS — OWNER-ACCEPTED OCTOBER 20, 2026

**Final terminal disposition:** COMPLETE WITH LIMITATIONS. John Blattner accepted the closeout record and its documented limitations and explicitly declared the undertaking closed on October 20, 2026. No archival accession is authorized or performed.

Sections 1–7 retain the October 18 planning record and its then-current authority, findings, and pending stages. They are historical context, not the current status. Section 8 and Section 10 record the subsequently authorized outcome. This updated PLANS.md serves as the owner-accepted closeout record; no separate closeout document has been created.

## 1. Purpose and current authority

This finite undertaking documents and proposes correction of the index compatibility and rebuild failure-safety issues identified after preservation of fourteen accepted GPT-6 drafts. John Blattner has approved the assessment report and authorized creation of this PLANS.md. That authorization permits this planning document; it does not authorize implementation, database reconstruction, application changes, resumed Git operations, closeout, or archival movement.

The approved [assessment report](GPT-6%20Export%20Maintenance%20Issues%20Assessment%20Report%20-%202026-10-18.md) remains unchanged. Its reporting-task statements describe the situation when it was created. This plan records the subsequent owner approval without revising that historical account.

The workspace remains active and untracked at its root-level development path. Continuing index source belongs in `GC TEXT FILES/GC INDEX`, not in this workspace or GC ARCHIVE. Project evidence belongs in this workspace only when its creation is authorized. The private remote does not protect the active workspace before separately authorized accession and push; independent backup or short work phases may be used under owner direction.

## 2. Accepted findings and limitations

The following findings are carried forward from the approved report; they were not rerun as part of plan preparation:

- Read-only, in-memory parsing of 485 eligible transcripts succeeded for 471 and failed for the fourteen accepted GPT-6 drafts. Each affected draft contains six response timestamps ending in ` · gpt-6-thinking`, yielding 84 rejected timestamp lines.
- The existing message-timestamp expression accepts the bare date and time but rejects the appended exporter model label. The first sorted failure is `20261016-1137-ChatGPT-New Jersey Rock Music Definition.md`.
- The reported line 13 is preceding whitespace; the first affected heading is on line 14 and its timestamp on line 15. The diagnostic omits the filename.
- The builder deletes an existing catalog before parsing all inputs. The failed attempt stopped before replacement creation. The expected database and usual sidecars were absent at the last verification.
- The prior catalog's exact contents, hash, and prior existence were not independently established. The implementation explains what would happen to an existing catalog; it does not establish an undocumented prior state.
- All fourteen transcript hashes and the validated workbook hash matched accepted baselines during the assessment. The incompatibility does not establish exporter damage or incorrect final archival timestamps.
- Comparable bare-timestamp restrictions were found by static inspection in NLP and MCP source. Their operational behavior was not demonstrated by this investigation.

Passing a repaired parser will not alone establish successful database generation, correct extraction of every field, scholarly accuracy, or complete application compatibility. Any additional failures must be assessed on their evidence.

## 3. Preservation and scope boundaries

Preserve exact filenames and bytes of all placed transcripts, the GPT-6 drafts workbook, and all existing archived project evidence. Do not alter accepted Worked content, normalize whitespace, remove model labels from source files, rename exports, or revise previous closeout records. Preserve the owner's completed direct source comparison and acceptance decisions.

Root-level methodology and user documentation remain unchanged unless a later instruction expressly authorizes a necessary change. This undertaking does not reopen the exporter assessment or first-drafts project. Exporter operation, ChatGPT access or modification, new exports, transcript placement, workbook edits, and filesystem protection changes are outside this plan's current authority.

NLP development remains paused. Proposed index maintenance does not authorize NLP or MCP changes, shared-parser restructuring, Autorunner work, or public-edition synchronization. Related component work requires an explicit scope decision and its applicable instructions. Existing routine validation, including NLP checks in an authorized pre-push run, is distinct from source development.

Stop on unexpected changes, changed preservation hashes, symbolic links affecting the authorized operation, exact or case-only collisions, material scope uncertainty, validation failure, or remote divergence requiring reconciliation. Do not bypass safeguards or alter repository configuration.

## 4. Proposed index maintenance

The following outcomes are proposed for later implementation authorization:

| Area | Proposed result | Required evidence |
|---|---|---|
| Timestamp parsing | Accept the observed optional exporter model suffix while retaining historical bare timestamps and rejecting unrelated trailing text | Positive and negative regression fixtures, followed by collection-level parsing |
| Metadata interpretation | Keep message-header labels supplementary; preserve final-prompt metadata and existing deterministic fallback rules | Assertions covering archival timestamps, identity, model fields, and missing values |
| Rebuild failure safety | Prepare and validate a replacement before replacing a usable catalog; retain the prior catalog on a failed attempt | Tests covering failures before replacement and successful replacement |
| Diagnostics | Identify the affected filename and accurate heading/timestamp location | Assertions against representative malformed inputs |
| Compatibility | Preserve role/branch handling, legacy text coverage, checksum generation, full-text search, and timestamp classifications | Existing and focused test suites |
| Change control | Update extraction-rule version, applicable package documentation, and changelog | Reviewed source and documentation changes within authorized scope |

Before coding, settle any material unresolved choice concerning suffix syntax, replacement and cleanup behavior, concurrent database access, or component boundaries. Prefer a narrowly defined supported format over unrestricted trailing-text acceptance. This plan does not prescribe an unreviewed implementation algorithm.

Do not assume a schema change is required. If one becomes necessary, present the implications before expanding scope and follow the index package's schema-version and query requirements. Documentation changes should describe actual accepted behavior and failure handling in the index package's README.md, USER_GUIDE.md, and CHANGELOG.md as applicable.

## 5. Execution and validation sequence

Every future stage requires applicable owner authorization. A single later instruction may authorize several named stages; this plan does not impose repeated approval for routine work already covered by that instruction.

1. **Confirm scope and baseline.** Read current governing and component instructions; inspect the authorized source paths and repository state. Establish source inventories and SHA-256 baselines for affected preservation records, including the fourteen drafts, workbook, and archived project evidence. Reconcile any difference from the approved assessment before proceeding.
2. **Implement the bounded repair.** Change only authorized canonical index source, focused tests, version fields, and applicable package documentation. Preserve the credential rule and reviewed exact-digest exception. Keep unrelated application source unchanged.
3. **Run synthetic and source validation.** Use isolated test fixtures for supported and malformed timestamps, diagnostic locations, metadata semantics, and successful and failed rebuilds. Demonstrate that a pre-existing catalog remains byte-identical when a rebuild fails before replacement. Check that newly created temporary artifacts are handled correctly. Run the applicable Make source checks after inspecting their effects.
4. **Assess the complete source collection.** Parse the current eligible collection without changing transcripts. Reconcile current inventory with the report's 485-file baseline rather than assuming that count remains current. All fourteen affected drafts must parse; investigate any new failure instead of skipping a source or weakening validation.
5. **Rebuild the production catalog when authorized.** Use the documented `make index-rebuild-check` workflow after focused tests pass. Do not create a catalog incidentally through a query. Reconcile indexed paths and SHA-256 values with the source inventory, review metadata-quality and gap summaries, and verify applicable index checks and full-text search. Record actual results and remaining limitations.
6. **Verify preservation.** Compare before-and-after source hashes and exact inventories. Confirm the accepted draft classifications and final metadata remain represented correctly. Workbook bytes must match their accepted baseline; no workbook modification is needed for this parser repair.
7. **Review and publish authorized source maintenance.** Review the exact diff, complete required checks, and commit only the explicitly authorized maintenance scope. Resume the pending push only under applicable authority and after the stop condition has been resolved. Follow Section 6.
8. **Document the outcome.** Under authorization, record implementation scope, actual tests and rebuild results, preservation verification, remaining limitations, and publication status. Source completion, production validation, remote publication, and project closure are separate outcomes.

The accepted workbook SHA-256 baseline is `a4536745f69683d0b94ffca2f9a1392d3dd33b90465e693cf41220425172539c`. Individual transcript baselines remain in the immutable first-drafts project records. Reuse those records as evidence without rewriting them.

## 6. Pending commits and safeguards

The approved report records these four existing local commits, in order:

| Commit | Recorded scope |
|---|---|
| `4c67fcee1e4c42fd6048bc785a54ea0483102cbb` | Exporter-policy updates and archived exporter-assessment evidence |
| `99f6617ac707fda2057c050ef3f64272355eab71` | Reviewed NIST false-positive digest exception and tests |
| `44c93d5a6ce2f82b6b1794611c1ddcc1d9c5c171` | Fourteen accepted drafts, workbook, and archived first-drafts documents |
| `763d5fa5b568a07ab50eab64dce0ce228451e754` | Two owner-directed unused RTF template relocations |

The failed push left these commits unpublished at the last verified remote observation. This plan does not perform a new remote check or assert current synchronization. Do not amend or rewrite these commits merely because index maintenance is needed. A separately authorized maintenance commit can follow them.

For an authorized resumed Git sequence:

- Recheck exact scope and preservation hashes; exclude this active workspace and generated databases from staging.
- Retain conflict-marker checks, credential checks, `make git-check`, and all existing hooks. Apply the owner-approved formatting exception only to existing trailing whitespace in the accepted, byte-preserved Markdown documents and transcripts. New maintenance files receive ordinary formatting checks.
- Run required source and database validation. Existing hook and Make rebuild authority applies only within an authorized resumed operation; it is not authority to rebuild during planning.
- Verify each new commit's exact contents. Fetch and compare the remote before pushing; stop on divergence requiring reconciliation.
- Use the existing pre-push hook without bypasses. Verify the resulting remote commit and final repository state before claiming publication.

The NIST finding was accepted as a reviewed false positive and addressed by its exact SHA-256 allowlist entry. No broader credential exception is proposed. A new finding requires independent review.

## 7. Completion, closeout, and archival sequence

Technical completion requires accepted behavior, focused regression coverage, applicable version and documentation updates, successful authorized production reconstruction and validation, unchanged preservation records, and explicit accounting for any untested surfaces. Remote publication must be reported separately if it remains pending.

When authorized, prepare an official closeout report describing the attempted work, actual outcome, test results, limitations, preservation purpose, and continuing canonical index-source location. John must review and accept the closeout disposition and declare closure. Update this plan only under applicable authority; do not declare the undertaking closed merely because a report exists.

After closure and separate accession authorization, verify the complete accepted workspace inventory and hashes, check eligibility and collisions, and move the complete folder once to `GC ARCHIVE/GC <accession year>/GC GPT-6 EXPORT MAINTENANCE ISSUES - 2026-10-18`. Use the actual accession year. Verify destination bytes and the absence of the original workspace. Treat the accessioned folder as immutable thereafter. Archival Git recording and any filesystem protection changes remain separately authorized operations.

## 8. Status register — October 20, 2026

| Item | Verified disposition |
|---|---|
| Investigation and original assessment report | Completed and owner-approved; original report preserved unchanged |
| Plan and bounded design | Owner-approved; implementation and validation subsequently authorized |
| Index maintenance | Implemented and published in `e1ed5460eaeae557c7bff4d34de137055241015b` |
| Production catalog | Rebuilt and validated; 490 sessions in the latest authorized rebuild |
| Smithsonian credential false positive | Separately authorized exact-digest maintenance published in `e6d6377` |
| Five-session batch and two workbooks | Separately authorized placement and updates published in `49ace37` |
| Four originally pending commits | Published; all are ancestors of the verified remote tip |
| GitHub Actions | Passed for exact tip `49ace3775e088bf48f351b8306b5cd9d36643ae5` |
| Related NLP/MCP parser work | Not implemented; outside this undertaking; NLP development remains paused |
| Owner closeout acceptance and closure | Accepted and explicitly declared closed by John Blattner on October 20, 2026; COMPLETE WITH LIMITATIONS |
| Archival accession and filesystem protection | Not performed; require separate authorization |

## 9. Governing references

- [Approved assessment report](GPT-6%20Export%20Maintenance%20Issues%20Assessment%20Report%20-%202026-10-18.md).
- [Canonical guidelines](../GC_GUIDELINES.md) and [root agent instructions](../AGENTS.md).
- [Index agent instructions](../GC%20TEXT%20FILES/GC%20INDEX/AGENTS.md).
- [Archived first-drafts plan](../GC%20ARCHIVE/GC%202026/GC%20GPT-6%20FIRST%20DRAFTS%20-%202026-10-16/PLANS.md).
- Owner decisions and authorizations in this conversation, including approval of the assessment and authorization to create this plan.

## 10. Completion and closeout record — October 20, 2026

### Authority and preservation purpose

After the original plan, John Blattner authorized bounded index maintenance, approved its exact suffix and replacement design, and subsequently authorized validation and publication. Separate later authorizations covered the five accepted exports, placement, workbook updates, and publication. The closeout-preparation instruction authorized verifying GitHub Actions and updating this PLANS.md for acceptance. John Blattner subsequently accepted the record and its limitations, declared closure, and authorized recording that decision here. The closure-record instruction prohibits Git mutations, archival accession, and filesystem protection changes.

The preservation purpose of this workspace is to retain the original failure assessment, the implementation authorization prompt, and the plan with its final outcome. The assessment report and session prompt remain unchanged. The workspace contains these three regular Markdown files, with no symbolic links or generated artifacts found during this review. The workspace remains untracked at its development path and is not protected by the private remote. This review does not claim independent backup verification or accession readiness.

### Implemented behavior and exact source scope

Commit `e1ed5460eaeae557c7bff4d34de137055241015b` changed exactly these five files under `GC TEXT FILES/GC INDEX`:

- `build_gc_text_index.py`
- `test_build_gc_text_index.py`
- `README.md`
- `USER_GUIDE.md`
- `CHANGELOG.md`

The parser accepts the exact optional literal suffix ` · gpt-6-thinking` and historical bare message timestamps, while rejecting unrelated trailing content. Supplementary exporter labels remain in source/body text and do not replace final archival metadata. Diagnostics identify the source filename and accurate heading/timestamp locations. Rebuilds prepare and validate a temporary sibling database before atomic replacement; failures before replacement preserve the prior catalog. Builder locking refuses concurrent rebuilds, and existing WAL/SHM/journal sidecars cause refusal without deletion. Other catalog users must be closed before rebuilding.

Extraction rules advanced to `2026-10-18.1`; schema version remains `5`. Tests cover compatibility, malformed input, metadata semantics, diagnostics, role/branch handling, replacement success and failure, cleanup, FTS validation, and refusal conditions. Continuing active source remains in the canonical `GC TEXT FILES/GC INDEX` package, not in this workspace. Root documentation and NLP/MCP application source were not changed by this repair.

### Separately authorized batch and credential maintenance

The collection grew from the assessment's 485 eligible transcripts to 490 through exactly five accepted additions: the official 35-prompt musical protolanguage session and four intentional six-prompt drafts. This is authorized collection growth, not an unexplained inventory difference. The five original filenames and bytes, including the exporter-emitted `!` artifact, were preserved. The MUSIC workbook contains MUSICAL PROTOLANGUAGE, MUSILANGUAGE, and PROTO-MUSIC immediately before MUSIC; only the first is populated. MUSIC has no Notes field. The four DRAFTS entries use the exact owner-approved default note in the existing Notes field. These five transcripts and two workbooks comprise commit `49ace37` exactly.

The October 18 workbook hash in Section 5 describes the original fourteen-draft baseline. It is historical evidence, not the expected hash after the separately authorized four-row workbook addition. Publication verification used the later accepted workbook and transcript hashes; existing transcript bytes were not changed.

The staged credential check identified one descriptive Smithsonian citation URL fragment in Blues Music Overview. Following explicit owner authorization, commit `e6d6377` changed only `check_committed_credentials.py`, `test_committed_credentials.py`, and `CHANGELOG.md` in the index package. It added only the exact digest `ffd40f91f2cd7e501b305170a8a35d6501c09d89587a5ecfd4b09d7170791992`. The matching rule and all six prior exceptions, including NIST, remain unchanged. Eight focused tests passed, including rejection of altered fragments and unreviewed values. Independent retrieval of the cited Smithsonian page returned HTTP 404; current page availability was not established. The exception records the reviewed nonsecret URL fragment, not a claim that the link remains accessible.

### Validation and production results

The following results were recorded during the authorized implementation and publication sequence and reviewed for this record; no tests or database rebuilds were rerun solely to edit this document:

- `make index-source-check`: passed, including 93 index-package tests at final publication.
- `make git-check`: passed before both new publication commits; scope, preservation, committed credentials, and staged credentials passed.
- The unchanged pre-push hook ran `make check` and `make index-rebuild-check` successfully. Reported application test groups were Runner 36 (three skips reported), Verifier 33, NLP 15, and MCP 51. Routine NLP validation did not resume NLP development.
- The production rebuild indexed all 490 eligible sources: 229 Markdown and 261 legacy text files. The original fourteen affected drafts are included. Metadata quality is 416 complete and 74 partial; historical gaps remain represented rather than fabricated.
- Final read-only verification returned SQLite integrity `ok`, no foreign-key violations, and agreement for all 490 indexed paths and source SHA-256 values. A full-text search for “musical protolanguage” returned 11 matches.
- Production metadata records schema `5`, extraction rules `2026-10-18.1`, and rebuild time `2026-10-20T18:39:47Z`. The catalog remains generated and untracked.
- The 5,964-file publication preservation baseline matched after publication and again before this authorized plan update, including hashes, modes, and flags. The baseline covers preservation material and the active workspace while excluding the generated index-package tree. PLANS.md is now the sole authorized change to that baseline; the assessment and session prompt remain byte-identical.

Earlier placement validation used the documented rebuild/read-only targets and non-Git tests under the owner's then-current restriction. Later explicit publication authority permitted the complete hook checks, including isolated Git regression fixtures. This distinction does not conceal an omitted final publication gate.

### Remote publication and GitHub Actions

Read-only verification on October 20 confirmed live remote `main`, local `main`, and cached `origin/main` at `49ace3775e088bf48f351b8306b5cd9d36643ae5`. All four commits listed in Section 6, the five-file index maintenance commit, and the two later publication commits are ancestors of or equal to that tip. The tracked working tree and staging area were clean; only this active workspace was untracked. No fetch, staging, commit, push, configuration change, or other Git mutation occurred during this closeout-record task.

[GitHub Actions run 39476770970](https://github.com/jblattnernyc/grand-chronology-private/actions/runs/39476770970) completed successfully for that exact commit. Its `check` job completed at `2026-10-20T18:41:59Z`. Repository/application checks, SQLite rebuild and validation, push immutability, and confirmation that checks did not modify tracked files all passed. The pull-request-only immutability step was skipped on this push run; the applicable push step passed.

### Remaining limitations and owner decision

- Parser support is intentionally limited to the approved observed suffix. Other exporter labels require separate evidence and direction.
- Replacement safety requires the documented operating conditions. Builder locking does not coordinate arbitrary external SQLite users; abrupt termination can leave temporary artifacts requiring inspection. No universal concurrency or power-loss guarantee is claimed.
- The preincident catalog's contents and hash remain unknown; the successful reconstruction does not retroactively establish that prior state.
- The 74 partial metadata records are historical quality gaps. Successful indexing does not authenticate model labels or establish scholarly accuracy of session content.
- Related NLP/MCP parser findings remain outside implementation scope. Passing routine checks does not establish comprehensive compatibility with every exporter format or installed application.
- Git publication protects tracked contents and paths, not all macOS metadata, the generated catalog, or this untracked workspace. No clean-clone recovery test or independent workspace backup verification is claimed.

**Final disposition:** COMPLETE WITH LIMITATIONS for the bounded index-maintenance undertaking, with implementation, production validation, publication, and exact-commit CI complete. John Blattner accepted this closeout record and its documented limitations and explicitly declared the undertaking closed on October 20, 2026. This entry records the owner’s decision; it does not expand operational authority. The workspace remains untracked at its existing development path. No archival accession, filesystem protection changes, or Git mutations were performed to record closure.

**Remaining boundary:** Closure is complete. Any later archival accession, filesystem protection changes, or Git publication of accessioned evidence requires separate owner authorization. No such operation follows automatically from acceptance.
