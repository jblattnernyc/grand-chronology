# P-02 — Draft Specification and Synthetic-Fixture Validation

**Date:** September 8, 2026  
**Status:** RELEASED — LIMITED INITIAL RELEASE  
**Package revision:** 0.1.0; four independent accepted limited-release versions; rc.1 retained as candidate provenance  
**Targeted correction date:** September 8, 2026

**Historical sections:** Earlier draft/candidate counts, statuses, and authorization statements below describe their named stages. The current release and verification record at the end governs present status; earlier evidence and limitations remain preserved.

## Scope and authority

The owner accepted the four Gate 3 design documents, including ODR-16 and explicit deferrals. Separate bounded authority permitted the three JSON artifacts, this report, and an appended acceptance record. Human-readable prose and normative tables remain authoritative. The unchanged baseline documents describe their historical design stage before these artifacts existed; earlier statements that no fixtures existed describe that stage, not the current inventory.

## Deliverables

- SEMANTIC_SPECIFICATION.json: declarative projection with 13 assessment dimensions, ten states, typed outcomes, field-authority tables, 14 semantic rules and six deferred dependencies. It is not an executable schema validator, parser or application interface.
- SYNTHETIC_FIXTURES.json: 40 invented fragments or structured scenarios, D-01 through D-40. Stipulated premises isolate questions without purporting to supply full transcripts or production recognition rules.
- EXPECTED_RESULTS.json: 40 authored expectation records with referenced rules, independent findings, withheld conclusions and separate owner-review scope. These are not observed test outcomes.
- DECISION_REGISTER.md: appended baseline acceptance record, without an additional ODR policy decision.

## Validation performed

Standard-library Python ran with bytecode disabled. An initial preparation script had a syntax error before execution and wrote no files; it was corrected before creation. All three serialized JSON documents parsed and matched their in-memory objects. Case IDs were unique, complete and aligned. Rule and deferred-question references resolved. Assertion dimensions were unique, and no withheld dimension simultaneously received a conclusive assertion. Each withheld value had an explicit NOT_EVALUATED status, dependency and reason. The targeted correction distinguishes deferred-question references from case-local evidence dependencies; both are checked against the corresponding records.

All ten states and 13 assessment dimensions are retained. ODR-16 checks confirmed NOT_APPLICABLE title and ID expectations in D-18, D-19 and D-21. D-21 retains INFORMATIONAL treatment of extra ID presence alone. Rules and authored expectations retain absence-only fallback, separate discrepancies, historical/current evaluations, advisory component status and owner authority. This is structural and manual consistency validation, not automated proof of the expected semantics.

No fixture content was executed or automatically semantically evaluated. No parser, adapter, JSON Schema engine, application, existing test suite, Makefile target, build, network call or project-code import ran. No component behavior or corpus result is claimed.

## Deferrals and coverage limits

- D-09, D-22, D-25 and D-28 retain real historical applicability dependencies under Q-01. D-22 stipulates invented historical evidence and selects no actual cutoff.
- D-19 and D-20 leave production historical identity thresholds unresolved under Q-02. Stipulated identity in D-19 does not implement recognition.
- D-11, D-16, D-32 and D-38 retain Q-04 placeholder, boundary, pairing or lexical dependencies. D-11 labels its token explicitly and adopts no general recognition rule. D-36’s immediate limitation is unavailable raw evidence and lossy output; a separate Q-04 hold concerns future mapping design and cannot recover the lost observation from the supplied null.
- D-26, D-28 and D-30 retain Q-05 precision and timezone dependencies.
- Q-03 aggregate/interface changes and Q-06 permanent paths, release conventions, production layout, tooling and integration scope remain unresolved or separately authorized. JSON and the future tests/semantic_contract/ location are approved choices; that location was not inspected or created.

Technical holds do not automatically require archival owner disposition. D-20 withholds profile selection without requiring classification of an experiment. D-21 stipulates no actual identity conflict; ODR-12 and the EXTRA_ID rule retain owner review if conflict is established. D-29 instantiates only the weekday variant; D-30 instantiates unavailable-zone evidence alongside an ambiguous wall time. Cases are not exhaustive boundary coverage or production-ready fixtures. Full transcript parsing and other dependent implementation remain outside scope.

## Preservation and repository verification

Preflight confirmed the exact repository/workspace, ordinary paths, main at 790d3d2f88472a4592bd777df69f6a9b438477b9, clean Git state, five initial regular files, and absent new names without case collisions. The existing exact root-anchored local exclusion applies to all authorized files.

Saved JSON bytes were reread and verified. The charter and all three accepted proposals remain byte-for-byte unchanged. Every original decision-register byte remains its exact prefix. Final verification confirms the original five files plus exactly four authorized deliverables: nine nonempty regular files, no additional directories, symbolic links, nested repository, cache, temporary, backup or checksum file. All nine remain ignored, untracked and unstaged. Branch and HEAD are unchanged; no tracked or staged changes; Git status is `## main...origin/main`.

Only authorized workspace paths were written. No canonical policy, setting, application, transcript, experiment, workbook, SQLite artifact, archive, public-edition file, Git exclusion/configuration/index/history or later-project material was modified. No outside-tree filesystem audit is claimed beyond bounded Git checks and the exact write scope.

## Targeted corrections and saved-document verification

The separately authorized correction changed only SYNTHETIC_FIXTURES.json, EXPECTED_RESULTS.json and this report. The preflight began with exactly nine ordinary, nonempty files at the exact workspace, with no symbolic links or nested repository, main at the authorized HEAD, and all files ignored, untracked and unstaged. No new files were created.

- D-01 now explicitly stipulates no source/export comparison and records export fidelity as NOT_EVALUATED, independently of structural and metadata success.
- D-35 explicitly preserves unresolved fidelity and withholds a conclusive fidelity verdict for lack of settling evidence. Its existing component PASS remains unchanged. The descriptive resolution does not add a global semantic state.
- D-36 identifies unavailable raw evidence and lossy component output as the immediate obstacle to recovering the original field state. Q-04 remains a separate future mapping-design dependency, not a promise that policy can reconstruct lost evidence.
- D-40 explicitly stipulates available source, an established Prompt #35 boundary, complete ID-field occurrence coverage and zero occurrences. ABSENT and current incompleteness therefore rely on an established synthetic absence premise, not fragment omission.

In-memory checks verified JSON round trips, all 40 case references, unique assertion dimensions, resolved semantic-rule references, deferred-question references and case-local evidence locators. Withheld dimensions remain distinct from conclusive assertions and carry null values, NOT_EVALUATED status and explicit reasons. Focused checks confirmed these four corrections and retained ODR-16 applicability and informational extra-ID treatment. No fixture content or application was executed.

Saved bytes were reread and compared with the prepared revisions. All six other workspace files, including the complete decision register, accepted design baseline, charter and semantic specification, were verified byte-for-byte unchanged. Unaffected JSON cases and package metadata remain unchanged. The final workspace still contains exactly nine nonempty ordinary files; all remain ignored, untracked and unstaged. No tracked or staged Git changes were detected; main and HEAD remain unchanged.

## Loss risk and readiness

P-01 provides sampled confidence, not proof of every backup, file, snapshot, macOS metadata property, full-system restoration, geographic redundancy or physical-drive-failure protection. Git does not protect this ignored workspace. P-01 and Time Machine were not inspected or operated; backup coverage and complete recoverability are not claimed.

The corrected package is ready for owner acceptance as a bounded draft specification and synthetic-scenario package, with the existing explicit deferrals and coverage limits. The targeted review findings are resolved; acceptance has not been recorded or presumed. It is not a released specification, an accepted executable conformance oracle, application alignment, canonical integration, accession or P-02 closeout. Further work requires its applicable exact authorization; these drafts do not resolve deferred policy by implication.


## Operations B and A — release-candidate validation, September 8, 2026

The owner approved four design directions and separately authorized read-only destination preflight before bounded release-candidate preparation. These approvals are appended as ODR-17 through ODR-20; all preceding register bytes and WORKSPACE_CHARTER.md remain unchanged. Earlier sections report the accepted 40-case draft and its correction history. This section describes the current 43-case candidate and supersedes those earlier counts only for current inventory purposes.

Operation B read the repository-owned skill and root governing documents completely. All four approved destination files and the docs, docs/semantic_contract, tests and tests/semantic_contract parent directories were absent. All four optional nested AGENTS.md paths were absent. No occupied destination, case ambiguity, symbolic link or nested repository was found; destinations were untracked and not ignored. No destination content was read or created. Root governing reads did not reopen P-01 or authorize component or archive inspection.

Operation A reconfirmed the exact ordinary workspace, nine files, main at 790d3d2f88472a4592bd777df69f6a9b438477b9, clean tracked/staged state and the existing exclusion. It prepared contract, projection, scenarios and expected results as independent intended 0.1.0 versions at candidate rc.1, all RELEASE CANDIDATE — NOT RELEASED. The two supporting proposals, this report and register were updated within their exact authority.

D-41 supplies established absence in both Prompt #35 and exporter-header ID coverage. D-42 supplies two contradictory header observations without a permitted fallback selection. D-43 establishes Local Ollama identity while distinct synthetic provenance claims conflict about artifact attribution; the conflict does not arise merely from unexpected ID text. Title/ID applicability remains NOT_APPLICABLE, extra ID alone remains INFORMATIONAL, and actual conflict separately requires owner review. All content is invented. The original corrected D-01 through D-40 JSON case records are preserved exactly.

The declarative structural contract documents exact envelope and nested keys, strict types, required/optional rules, case payload shapes, explicit null reasons, internal evidence locators, and deferred Q dependencies. It adopts no external schema dialect or permanent production API. In-memory standard-library checks with bytecode disabled validated all three JSON artifacts against those structural definitions; checked 43 unique paired IDs, rule and owner references, version cross-references, dependency locators, dimension uniqueness and separation, and retained ODR-16 applicability. A deliberately malformed in-memory envelope confirmed rejection of a missing required key; a wrong-type version confirmed strict type rejection. These are structural validation checks, not executed fixture or component results.

No parser, adapter, project-code import, application, existing test, Makefile, build, network call, database operation or fixture execution occurred. Root canonical files, settings, experiments, transcripts, workbooks, SQLite, archives, public edition and later projects remain untouched. Git was read-only. No new files, directories, caches, backups, temporary files or checksum manifests were created. Saved documents and JSON bytes were reread; all nine files remain nonempty regular files, ignored, untracked and unstaged, with main/HEAD unchanged and Git status `## main...origin/main`.

Q-01 through Q-05 limitations remain as stated: no guessed history, recognition rules, precision tolerance, timezone resolution or interface mapping. Q-06 exact paths and intended versions are approved design choices; candidate acceptance, integration, future toolchains and production schemas remain separate. D-36 missing evidence remains irrecoverable from its lossy output alone. Existing P-01 sampled-confidence and ignored-workspace loss-risk limits carry forward.

The candidate is ready for owner review within the approved limited release direction. It is not released, canonically integrated, application validated, accessioned or P-02 closeout-ready. Further operations require their applicable exact authorization.


## Release-candidate documentation corrections — September 8, 2026

This bounded revision changes only SEMANTIC_SPECIFICATION_DESIGN.md, CANONICAL_INTEGRATION_PROPOSAL.md, and VALIDATION_REPORT.md. Unresolved technical dependencies remain explicitly withheld with NOT_EVALUATED status, a dependency, and a reason. A technical hold does not itself require owner review; OWNER_DECISION_REQUIRED applies when an actual judgment, policy choice, identity conflict, or archival disposition requires it. No accepted decision or explicit deferral is changed.

D-20's design prose now follows the accepted JSON's concrete premises and structured expectations: evidence is insufficient, no archival disposition is requested, no conclusive historical profile or automatic classification is supported, profile selection remains withheld under Q-02, and owner_review.required is false. The JSON's preserved baseline_expected_meaning string retains its earlier wording; it is not interpreted as overriding the explicit scenario and owner_review fields. All JSON bytes remain unchanged.

The design now describes the existing 43-case synthetic collection rather than a future corpus. The integration proposal identifies D-43 as the completed additional identity-conflict scenario. D-43's actual attribution conflict remains distinct from unexpected title or ID text alone. Locally run Ollama titles and conversation IDs remain NOT_APPLICABLE; the open-weight-model experiments remain preserved as-is without settings changes or retrospective requirements.

Read-only preflight confirmed the exact repository and ordinary workspace, nine nonempty regular files, no symbolic links, nested repository, or case collision, main at 790d3d2f88472a4592bd777df69f6a9b438477b9, and a clean tracked/staged state. The existing exact local exclusion applies to all nine files. Saved revisions were reread and compared with the prepared text; the six other workspace files were verified byte-for-byte unchanged. The final inventory remains exactly nine ordinary files, all ignored, untracked, and unstaged. Branch and HEAD remain unchanged, and Git status is `## main...origin/main`. No outside-tree filesystem audit is claimed beyond bounded Git checks and the exact write scope.

The identified prose contradictions and stale fixture-status statements are resolved. The candidate is ready for owner acceptance within the approved limited initial-release scope, subject to the preserved explicit deferrals and coverage limits. It remains RELEASE CANDIDATE — NOT RELEASED until owner acceptance; this correction neither records release acceptance nor authorizes release recording, canonical integration, application implementation, or archival action. Deferred recognition, historical applicability, timestamp, and interface details remain later dependencies, not implicitly settled rules. The earlier structural validation is not represented as new fixture execution or application validation.

No additional files were created. No fixture or application execution, additional source inspection, integration, settings change, workbook or SQLite operation, archival operation, filesystem protection, Git mutation, network operation, or later-project work occurred. Existing P-01 sampled-confidence and ignored-workspace loss-risk limitations remain unchanged.


## Current Operation A — limited-release recording and validation, September 8, 2026

The owner accepted corrected candidate rc.1 as limited release 0.1.0 on September 8, 2026. The first operational attempt stopped without writing because the metadata required unreleased status. Separate supplemental authority now permits correcting that metadata constraint while retaining all required fields and rc.1 candidate provenance. Current status is RELEASED — LIMITED INITIAL RELEASE. All four artifact version identities remain independent.

Repeated preflight confirmed the exact ordinary repository and workspace, main at 790d3d2f88472a4592bd777df69f6a9b438477b9, clean tracked/staged state, exactly nine nonempty ordinary workspace files, no symbolic links or nested repository, and the unchanged exact local exclusion. All four canonical files and their approved parent directories remained absent without case collisions; destinations were untracked and not ignored. No applicable nested instructions existed at those absent paths.

In-memory validation checks the existing declarative shapes, required/optional members, strict JSON types, 43 case-specific payload shapes, paired case IDs, rule references, withheld-conclusion dependencies and evidence locators, version cross-references, candidate provenance, and the limited-release status constraint. Semantic rules and all 43 fixture and expected-result records are compared with their pre-operation originals. No fixtures, applications, project tests, builds, or Makefile targets are executed.

Only eight authorized workspace files are revised. The complete earlier decision-register byte sequence is retained as an exact prefix, and WORKSPACE_CHARTER.md is byte-for-byte unchanged. JSON case records and semantic rules remain unchanged; status/version metadata and its authorized constraints are the only semantic-specification changes. Required fields and structural object/payload shapes are preserved. Saved-document verification precedes Operation B; its actual placement results will be appended separately.

Explicit technical deferrals, evidence limitations, ODR-01 through ODR-20, and the Ollama preservation instruction remain unchanged. Release acceptance establishes neither runtime assurance nor exhaustive coverage. Git does not protect the ignored workspace or the untracked canonical copies. P-01's accepted sampled-confidence limitations carry forward without P-01 inspection or Time Machine operation. No claim of complete recovery or an outside-tree filesystem audit is made.


## Current Operation B — canonical integration completed, September 8, 2026

Operation A completed and passed in-memory structural and consistency validation before Operation B began. Immediate destination and repository checks were repeated. Four ordinary directories were created: docs, docs/semantic_contract, tests, and tests/semantic_contract under /Users/john-blattner/Documents/GRAND CHRONOLOGY. Exactly these four release artifacts were copied and verified byte-for-byte against their workspace sources:

- /Users/john-blattner/Documents/GRAND CHRONOLOGY/docs/semantic_contract/SEMANTIC_CONTRACT.md
- /Users/john-blattner/Documents/GRAND CHRONOLOGY/docs/semantic_contract/SEMANTIC_SPECIFICATION.json
- /Users/john-blattner/Documents/GRAND CHRONOLOGY/tests/semantic_contract/SYNTHETIC_FIXTURES.json
- /Users/john-blattner/Documents/GRAND CHRONOLOGY/tests/semantic_contract/EXPECTED_RESULTS.json

These are the continuing canonical reference artifacts for accepted limited release 0.1.0. The complete nine-file workspace remains at its active path as project evidence. Supporting decision, design, and validation references remain workspace evidence rather than additional canonical copies. Earlier destination-absence and no-integration statements describe earlier stages; this verified placement record supersedes them for current status only. Higher governing policy, accepted semantic rules, ODR-01 through ODR-20, explicit deferrals, and application boundaries remain unchanged.

The four canonical files are ordinary, nonempty, untracked, unstaged, and not ignored. Each new parent contains only its authorized child directory; each semantic_contract directory contains exactly its two authorized files. No symbolic links, nested repository, or extra generated material exists in the new trees or workspace. All nine workspace files remain ignored, untracked, and unstaged. The seven workspace files outside this integration record and VALIDATION_REPORT.md retain their verified Operation A bytes. The original charter bytes and entire earlier decision-register prefix were preserved during Operation A.

Final read-only Git status differs from the clean baseline only by the four authorized untracked canonical files; no tracked or staged file changed. main remains at 790d3d2f88472a4592bd777df69f6a9b438477b9. All four canonical source-copy comparisons passed after record updates. No staging, commit, push, configuration or exclusion change occurred.

No fixture or application execution, repository tests, Makefile targets, builds, additional component-source inspection, canonical policy edits, settings changes, transcript or experiment operations, workbook or SQLite operations, archival accession, filesystem protection, network or Time Machine operations, or later-project work occurred. The bounded integration is complete; P-02 terminal reporting, closeout, accession inventory/checksums, archival movement, and Git publication remain outside this authorization. Accepted loss-risk and coverage limitations remain in effect.
