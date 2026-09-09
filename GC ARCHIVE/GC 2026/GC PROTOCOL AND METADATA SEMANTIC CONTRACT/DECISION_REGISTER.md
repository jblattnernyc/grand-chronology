# P-02 — Owner Decision Register

**Record status:** GATE 1 RECORDED  
**Owner:** John Blattner  
**Decision acceptance date:** September 3, 2026  
**Gate 1 recording date:** September 7, 2026

## Authority and provenance

This register records exactly ten decisions accepted by John Blattner on September 3, 2026, without revision, as supplied in the complete Gate 1 authorization. Accepted rules below preserve the supplied wording. Principal rationales, alternatives, and consequences explain those rules; they do not assert a separately observed deliberation history or establish additional owner decisions. Alternatives are identified only as excluded by the accepted rule or deferred for later work.

The companion [WORKSPACE_CHARTER.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC PROTOCOL AND METADATA SEMANTIC CONTRACT/WORKSPACE_CHARTER.md>) records the exact active workspace, governing hierarchy, source boundaries, required semantic distinctions and states, P-01 limitations, deliverables, acceptance criteria, and separate-authorization requirements.

The charter and this register do not supersede GC_GUIDELINES.md or authorize later work. The human-readable contract and structured normative tables remain interpretively authoritative; a machine-readable specification is a testable projection unless a later express owner decision changes that relationship.

The subsequent owner authorization accepting HEAD `790d3d2f88472a4592bd777df69f6a9b438477b9` for the repeated Gate 1 pre-creation checks updates only the procedural baseline. It does not revise these September 3 decisions or add an ODR entry.

Gate 1 authorizes only the exact workspace and its two records. Gate 2, Gate 3, fixture development, implementation, canonical integration, accession, filesystem protection, Git publication, and P-03 or later work remain excluded.

## ODR-01 — Contract format

**Decision ID:** ODR-01  
**Title:** Contract format  
**Status:** ACCEPTED  
**Decision date:** 2026-09-03

**Accepted rule:** Use human-readable prose and structured normative tables with a machine-readable projection. The human-readable contract remains interpretively authoritative.

**Principal rationale:** An explicit human-readable authority supports interpretation while a projection supports repeatable validation.

**Rejected or deferred alternatives:** A machine-only contract is not the accepted format; any later change to interpretive authority requires an express owner decision.

**Consequences for later P-02 gates:** Develop the prose and normative tables together with a testable projection; do not allow the projection to silently redefine the contract.

**Separate canonical-integration authorization required:** Yes. Acceptance records the rule; applying it to canonical documentation, specifications, fixtures, or components requires a later exact owner authorization. No canonical integration is authorized by Gate 1.

## ODR-02 — Severity and outcome vocabulary

**Decision ID:** ODR-02  
**Title:** Severity and outcome vocabulary  
**Status:** ACCEPTED  
**Decision date:** 2026-09-03

**Accepted rule:** Use typed binary, categorical, severity, discrepancy, owner-decision-required, and not-evaluated outcomes. Keep Verifier PASS/FAIL component-specific and advisory.

**Principal rationale:** Distinct outcome types preserve differences between exact checks, semantic categories, source disagreement, and owner judgment.

**Rejected or deferred alternatives:** A universal PASS/FAIL aggregate and treating discrepancy only as severity are not the accepted approach. Detailed representations remain deferred.

**Consequences for later P-02 gates:** Preserve ERROR, WARNING, INFORMATIONAL, DISCREPANCY, OWNER_DECISION_REQUIRED, and NOT_EVALUATED; treat DISCREPANCY as orthogonal to severity and retain binary exact checks and categorical results.

**Separate canonical-integration authorization required:** Yes. Acceptance records the rule; applying it to canonical documentation, specifications, fixtures, or components requires a later exact owner authorization. No canonical integration is authorized by Gate 1.

## ODR-03 — Backward compatibility

**Decision ID:** ODR-03  
**Title:** Backward compatibility  
**Status:** ACCEPTED  
**Decision date:** 2026-09-03

**Accepted rule:** Use additive, versioned evolution; preserve established fields and interfaces where practical; and evaluate historical applicability separately from current-standard comparison.

**Principal rationale:** Historical evidence and existing consumers require continuity while semantics evolve transparently.

**Rejected or deferred alternatives:** Retroactive invalidation or upgrading of immutable historical records is excluded; exact versioning and compatibility mechanisms remain later work.

**Consequences for later P-02 gates:** Separate applicable historical evaluation from current comparison, identify compatibility effects, and avoid unapproved interface changes.

**Separate canonical-integration authorization required:** Yes. Acceptance records the rule; applying it to canonical documentation, specifications, fixtures, or components requires a later exact owner authorization. No canonical integration is authorized by Gate 1.

## ODR-04 — Shared fixture ownership

**Decision ID:** ODR-04  
**Title:** Shared fixture ownership  
**Status:** ACCEPTED  
**Decision date:** 2026-09-03

**Accepted rule:** Maintain one tracked, repository-wide, nonarchive synthetic corpus with component adapters. The candidate tests/semantic_contract/ location requires later canonical-integration approval.

**Principal rationale:** Shared synthetic evidence can expose semantic differences while adapters preserve component responsibilities.

**Rejected or deferred alternatives:** Independent competing component corpora are not the accepted ownership model. The exact canonical location and adapter implementation remain deferred.

**Consequences for later P-02 gates:** Develop the corpus only under later authority; propose the canonical location separately. Gate 1 creates neither fixtures nor tests/semantic_contract/.

**Separate canonical-integration authorization required:** Yes. Acceptance records the rule; applying it to canonical documentation, specifications, fixtures, or components requires a later exact owner authorization. No canonical integration is authorized by Gate 1.

## ODR-05 — Historical exceptions

**Decision ID:** ODR-05  
**Title:** Historical exceptions  
**Status:** ACCEPTED  
**Decision date:** 2026-09-03

**Accepted rule:** Represent historical exceptions, historically inapplicable fields, and Local Ollama cases through explicit applicability states and versioned rules rather than empty strings, generic N/A values, or component-specific improvisation.

**Principal rationale:** Explicit applicability and provenance preserve the difference between an exception, absent evidence, and an invalid value.

**Rejected or deferred alternatives:** Empty strings, generic N/A values, and component-specific improvisation are excluded substitutes for the accepted distinctions. Detailed versioned rules remain deferred.

**Consequences for later P-02 gates:** Preserve all ten accepted missing-value states and the historical/current model. Represent explicit and historically inferred Local Ollama identity, Conversation ID inapplicability, the permitted title exception, and profile provenance without waiving other applicable metadata.

**Separate canonical-integration authorization required:** Yes. Acceptance records the rule; applying it to canonical documentation, specifications, fixtures, or components requires a later exact owner authorization. No canonical integration is authorized by Gate 1.

## ODR-06 — Source precedence and provenance

**Decision ID:** ODR-06  
**Title:** Source precedence and provenance  
**Status:** ACCEPTED  
**Decision date:** 2026-09-03

**Accepted rule:** Use field-level precedence. Preserve conflicting directly observed values with provenance. Do not silently merge, normalize, or fabricate certainty.

**Principal rationale:** Different sources answer different evidentiary questions; retaining their provenance prevents unsupported reconciliation.

**Rejected or deferred alternatives:** A single global precedence chain, silent source merging, and normalization that conceals evidence are not accepted. Detailed field tables remain later work.

**Consequences for later P-02 gates:** Preserve the charter source boundaries, including Prompt #35 identity and timestamp authority, independent exporter-header evidence, header UUID fallback only for a genuinely absent Prompt #35 field, and separately retained discrepancies.

**Separate canonical-integration authorization required:** Yes. Acceptance records the rule; applying it to canonical documentation, specifications, fixtures, or components requires a later exact owner authorization. No canonical integration is authorized by Gate 1.

## ODR-07 — Owner/application boundary

**Decision ID:** ODR-07  
**Title:** Owner/application boundary  
**Status:** ACCEPTED  
**Decision date:** 2026-09-03

**Accepted rule:** Applications may generate deterministic findings, candidate classifications, and decision-required states. John Blattner retains authority over archival classification and disposition where judgment or ambiguity remains.

**Principal rationale:** Deterministic findings assist review without transferring archival judgment or disposition authority to software.

**Rejected or deferred alternatives:** Automatic owner disposition inferred from application output or filesystem placement is not accepted. Detailed presentation and escalation behavior remain later work.

**Consequences for later P-02 gates:** Keep candidate findings distinct from owner decisions; retain optional advisory Verifier status and require owner disposition where judgment or ambiguity remains.

**Separate canonical-integration authorization required:** Yes. Acceptance records the rule; applying it to canonical documentation, specifications, fixtures, or components requires a later exact owner authorization. No canonical integration is authorized by Gate 1.

## ODR-08 — Methodology-change criterion

**Decision ID:** ODR-08  
**Title:** Methodology-change criterion  
**Status:** ACCEPTED  
**Decision date:** 2026-09-03

**Accepted rule:** A change requires owner approval and synchronized canonical documentation when it changes the official protocol, Prompt #35 requirements or ordering, timestamp requirements, classification definitions, historical exceptions, source authority, owner authority, transcript immutability, required workflow, or exporter-preservation policy.

**Principal rationale:** Methodological meaning must not change silently through implementation or unsynchronized documentation.

**Rejected or deferred alternatives:** Treating such changes as component-only implementation choices is excluded. Exact canonical amendments remain deferred for separate approval.

**Consequences for later P-02 gates:** Identify methodology-changing proposals explicitly and obtain owner approval plus authorization for synchronized canonical documentation before integration.

**Separate canonical-integration authorization required:** Yes. Acceptance records the rule; applying it to canonical documentation, specifications, fixtures, or components requires a later exact owner authorization. No canonical integration is authorized by Gate 1.

## ODR-09 — Deliverable consolidation

**Decision ID:** ODR-09  
**Title:** Deliverable consolidation  
**Status:** ACCEPTED  
**Decision date:** 2026-09-03

**Accepted rule:** Consolidate the glossary, data dictionary, precedence matrix, classification model, timestamp model, and provenance/missing-value rules into SEMANTIC_CONTRACT.md unless later scale clearly justifies separation. Avoid ceremonial duplication.

**Principal rationale:** A consolidated contract keeps related rules coherent and reviewable while allowing justified later separation.

**Rejected or deferred alternatives:** Separate ceremonial documents for every conceptual subdivision are not the default. Separation remains conditional on demonstrated later scale.

**Consequences for later P-02 gates:** Use the accepted consolidated deliverable list; Gate 1 records this decision without creating SEMANTIC_CONTRACT.md or any other later deliverable.

**Separate canonical-integration authorization required:** Yes. Acceptance records the rule; applying it to canonical documentation, specifications, fixtures, or components requires a later exact owner authorization. No canonical integration is authorized by Gate 1.

## ODR-10 — Loss-risk position

**Decision ID:** ODR-10  
**Title:** Loss-risk position  
**Status:** ACCEPTED  
**Decision date:** 2026-09-03

**Accepted rule:** Use the existing Time Machine arrangement and bounded project phases while carrying forward all accepted P-01 limitations. Do not treat Git as protection for the untracked active workspace or claim complete recoverability.

**Principal rationale:** Sampled backup confidence supports a bounded loss-risk position but does not establish exhaustive restoration capability.

**Rejected or deferred alternatives:** Complete-recoverability claims and reliance on Git to protect the active workspace are excluded. P-01 is not reopened and no new backup operation is authorized.

**Consequences for later P-02 gates:** Carry forward limitations concerning every backup, file, historical snapshot, macOS metadata property, complete-system restoration, geographic redundancy, and physical drive failure. Keep later loss and rollback assumptions within those evidentiary limits.

**Separate canonical-integration authorization required:** Yes. Acceptance records the rule; applying it to canonical documentation, specifications, fixtures, or components requires a later exact owner authorization. No canonical integration is authorized by Gate 1.


## Subsequent owner-approved design decisions — September 8, 2026

The preceding Gate 1 record, including its historical status and ODR-01 through ODR-10, is preserved unchanged. The following five entries record John Blattner’s subsequent approval of the five recommended design choices, including the stated deferrals, together with his instruction to preserve the open-weight-model Ollama experiments as-is without changing Grand Chronology settings. Decision and recording date: September 8, 2026. The approval was for design decisions only; the subsequent bounded authorization permits this documentation update only. Rationales and consequences explain the accepted choices rather than assert additional owner decisions. No final contract acceptance, implementation, fixture development, canonical integration, archival operation, settings change, or Git mutation is authorized by these entries.

## ODR-11 — Evidence and interpretation boundaries

**Decision ID:** ODR-11  
**Title:** Evidence and interpretation boundaries  
**Status:** ACCEPTED  
**Decision date:** 2026-09-08  
**Recording date:** 2026-09-08

**Accepted rule:** Keep original evidence separate from software interpretation. Retain unsupported facts as unknown. Software findings do not determine archival status; John Blattner retains authority where judgment or ambiguity remains.

**Principal rationale:** This preserves traceability and prevents a derived result from acquiring unsupported evidentiary or archival authority.

**Rejected or deferred alternatives:** Replacing source evidence with parsed output, guessing unavailable facts, or allowing software alone to settle archival disposition is excluded. Exact implementation representations remain proposed.

**Consequences for later P-02 gates:** Keep observations, interpretations, applicability, advisory findings, and owner disposition distinct in later specifications and adapters.

**Separate canonical-integration authorization required:** Yes. This entry records an approved design choice or deferral only. Canonical integration and all associated filesystem, application, archival, and Git operations require their own applicable authorization.

## ODR-12 — Unexpected identifiers in preserved Ollama experiments

**Decision ID:** ODR-12  
**Title:** Unexpected identifiers in preserved Ollama experiments  
**Status:** ACCEPTED  
**Decision date:** 2026-09-08  
**Recording date:** 2026-09-08

**Accepted rule:** Preserve the open-weight-model Ollama experiments as-is without changing any Grand Chronology settings. Retain an unexpected identifier without altering the experiment. The ChatGPT Conversation ID requirement remains NOT_APPLICABLE; an extra identifier alone is INFORMATIONAL. Refer an actual identity conflict to John Blattner.

**Principal rationale:** An additional field does not by itself establish a defect in a preserved experiment, while a real identity conflict requires owner judgment.

**Rejected or deferred alternatives:** Automatic repair, removal of the identifier, new retrospective requirements, and settings changes are excluded. Exact historical inference criteria and component aggregate changes remain unresolved.

**Consequences for later P-02 gates:** Represent the retained observation independently of applicability and preserve conflicting directly observed values under ODR-06. Do not treat this decision as authority to move or otherwise alter an experiment or modify Verifier behavior.

**Separate canonical-integration authorization required:** Yes. This entry records an approved design choice or deferral only. Canonical integration and all associated filesystem, application, archival, and Git operations require their own applicable authorization.

## ODR-13 — JSON projection format

**Decision ID:** ODR-13  
**Title:** JSON projection format  
**Status:** ACCEPTED  
**Decision date:** 2026-09-08  
**Recording date:** 2026-09-08

**Accepted rule:** Use JSON for the future machine-readable semantic specification. The human-readable contract and its structured normative tables remain interpretively authoritative; JSON is a subordinate, testable projection.

**Principal rationale:** A selected serialization format supports later precise specification without transferring interpretive authority to software.

**Rejected or deferred alternatives:** Alternative projection serialization formats are not selected. Exact JSON schema, filenames, version identities, and validation tooling remain unresolved.

**Consequences for later P-02 gates:** Align the design with JSON while withholding creation of a machine-readable artifact until its exact scope and validation are separately authorized.

**Separate canonical-integration authorization required:** Yes. This entry records an approved design choice or deferral only. Canonical integration and all associated filesystem, application, archival, and Git operations require their own applicable authorization.

## ODR-14 — Future shared synthetic-fixture location

**Decision ID:** ODR-14  
**Title:** Future shared synthetic-fixture location  
**Status:** ACCEPTED  
**Decision date:** 2026-09-08  
**Recording date:** 2026-09-08

**Accepted rule:** Use tests/semantic_contract/ as the future shared, tracked, repository-wide, nonarchive synthetic-fixture location. Approval selects the location only and does not authorize its creation.

**Principal rationale:** A shared location supports consistent component expectations and resolves the candidate-location choice in ODR-04.

**Rejected or deferred alternatives:** Separate component-owned corpora are not the accepted shared ownership model. Exact file inventory, layout, adapter mechanisms, and validation scope remain unresolved.

**Consequences for later P-02 gates:** Carry forward the approved location in integration planning. Perform any required path checks and obtain separate creation, fixture-development, integration, and Git authorization before those operations.

**Separate canonical-integration authorization required:** Yes. This entry records an approved design choice or deferral only. Canonical integration and all associated filesystem, application, archival, and Git operations require their own applicable authorization.

## ODR-15 — Explicit deferral of unsupported technical and location choices

**Decision ID:** ODR-15  
**Title:** Explicit deferral of unsupported technical and location choices  
**Status:** ACCEPTED  
**Decision date:** 2026-09-08  
**Recording date:** 2026-09-08

**Accepted rule:** Defer exact historical dates, uncertain timestamp cases, detailed placeholder rules, and the permanent human-readable contract location until needed and supported, rather than guessing. Preserve all previously accepted principles and the Ollama preservation instruction.

**Principal rationale:** Explicit deferral prevents an unsupported technical assumption or unapproved destination from becoming policy.

**Rejected or deferred alternatives:** Invented date/model cutoffs, silent timestamp assumptions, improvised placeholder rules, and an assumed permanent contract path are excluded.

**Consequences for later P-02 gates:** Leave dependent implementation unset until the relevant question is resolved. Identify any necessary bounded read-only inspection separately; deferral does not authorize inspection, implementation, or permanent integration.

**Separate canonical-integration authorization required:** Yes. This entry records an approved design choice or deferral only. Canonical integration and all associated filesystem, application, archival, and Git operations require their own applicable authorization.


## ODR-16 — Locally run Ollama title and conversation-ID inapplicability

**Decision ID:** ODR-16  
**Title:** Locally run Ollama title and conversation-ID inapplicability  
**Status:** ACCEPTED  
**Decision date:** 2026-09-08  
**Recording date:** 2026-09-08

**Accepted clarification:** Chat titles and conversation IDs are not applicable to locally run Ollama sessions. For the P-02 design, represent both as NOT_APPLICABLE, including the AI-generated chat-title field. Do not describe the title as merely optional or generate a title or identifier to complete an inapplicable field.

**Principal rationale:** The owner clarified that locally run Ollama sessions have neither chat titles nor conversation IDs. Explicit applicability preserves that distinction without treating these sessions as incomplete ChatGPT records.

**Rejected or deferred alternatives:** Mere optional-title wording does not express this clarification. Fabricating titles or IDs, deleting unexpected text, changing Grand Chronology settings, or imposing retrospective metadata requirements is excluded. Exact historical identity criteria and other previously accepted technical deferrals remain deferred.

**Consequences for later P-02 gates:** Preserve the open-weight-model experiments as-is. Any unexpected title or ID text remains source evidence and is not thereby an applicable session title or conversation ID. Retain ODR-12’s INFORMATIONAL treatment of an extra ID alone and owner review of actual identity conflict. Align the three proposals without changing earlier decision entries or WORKSPACE_CHARTER.md. Earlier title-exception language is preserved historical documentation; this clarification states the subsequent P-02 design interpretation.

**Separate canonical-integration authorization required:** Yes. This decision and the bounded recording authorization permit only the specified workspace documentation update. Canonical policy synchronization remains separately authorized under ODR-08. No settings change, experiment alteration, archival movement, implementation, fixture development, or Git mutation is authorized. All earlier accepted choices and explicit deferrals otherwise remain in effect.


## Owner acceptance of P-02 design baseline — September 8, 2026

**Record type:** Design-baseline acceptance; not an additional policy decision  
**Owner:** John Blattner  
**Acceptance date:** 2026-09-08  
**Recording date:** 2026-09-08

John Blattner accepted DECISION_REGISTER.md through ODR-16 and the Gate 3 draft 4 revisions of SEMANTIC_CONTRACT.md, SEMANTIC_SPECIFICATION_DESIGN.md, and CANONICAL_INTEGRATION_PROPOSAL.md as the P-02 design baseline, including ODR-16 and all explicit deferrals. Acceptance itself authorized no implementation or file changes.

A subsequent, separate authorization permits only the bounded draft JSON specification, synthetic fixture collection, expected-results collection, validation report, and this appended acceptance record within the existing workspace. It does not accept those drafts in advance or authorize application changes, settings changes, canonical integration, archival operations, Git mutations, or later-project work. All preceding register text and the other four existing workspace documents remain unchanged.


## Owner acceptance of corrected bounded P-02 draft package — September 8, 2026

**Record type:** Bounded draft-package acceptance; not an additional policy decision  
**Owner:** John Blattner  
**Acceptance date:** 2026-09-08  
**Recording date:** 2026-09-08

John Blattner accepted the corrected SEMANTIC_SPECIFICATION.json, SYNTHETIC_FIXTURES.json, EXPECTED_RESULTS.json, and VALIDATION_REPORT.md as the bounded P-02 draft package. The accepted package includes the targeted D-01 fidelity, D-35 unresolved fidelity, D-36 evidence-loss/deferred-policy distinction, and D-40 complete ID-field coverage corrections. ODR-01 through ODR-16, the accepted design baseline, and all explicit deferrals remain in effect.

This acceptance does not accept a released specification or authorize file changes, application implementation, canonical integration, archival operations, settings changes, or Git mutations. The subsequent separate authorization permits only this appended acceptance record and revision of CANONICAL_INTEGRATION_PROPOSAL.md for bounded release-readiness and integration planning. All preceding register bytes and the other seven workspace files remain unchanged. Release boundaries, new destination recommendations, version conventions, fixture expansions, and future operational scopes in that proposal remain proposals for owner review, not newly accepted decisions.


## Subsequent release design directions — September 8, 2026

These four decisions were approved as design directions only. Operations B and A were subsequently authorized separately; preparation does not constitute release acceptance or canonical integration. All preceding decision-register bytes are preserved.

## ODR-17 — Limited initial release scope

**Decision ID:** ODR-17  
**Title:** Limited initial release scope  
**Status:** ACCEPTED  
**Decision date:** 2026-09-08  
**Recording date:** 2026-09-08

**Accepted rule:** Approve an initial release limited to the human-readable contract, subordinate declarative JSON specification, synthetic scenarios and authored expectations. Deferred behavior remains unsupported.

**Principal rationale:** A bounded release can preserve accepted meaning without claiming production parser or application conformance.

**Rejected or deferred alternatives:** Automatic historical classification, application implementation, and claims of exhaustive executed conformance remain excluded.

**Consequences for later P-02 gates:** Reflect this design direction in the separately authorized release candidate. Preserve ODR-01 through ODR-16 and all remaining explicit deferrals. Owner review and acceptance of the exact candidate remain outstanding.

**Separate canonical-integration authorization required:** Yes. This is a design decision, not permission to create destination directories, integrate, operate applications, change settings, access workbooks or SQLite, accession, apply flags, or mutate Git.

## ODR-18 — Permanent contract and fixture destinations

**Decision ID:** ODR-18  
**Title:** Permanent contract and fixture destinations  
**Status:** ACCEPTED  
**Decision date:** 2026-09-08  
**Recording date:** 2026-09-08

**Accepted rule:** Approve docs/semantic_contract/SEMANTIC_CONTRACT.md and docs/semantic_contract/SEMANTIC_SPECIFICATION.json, and the filenames SYNTHETIC_FIXTURES.json and EXPECTED_RESULTS.json within the already approved tests/semantic_contract/ directory, all relative to the Grand Chronology root.

**Principal rationale:** Continuing normative material remains in a shared nonarchive location; fixtures retain their approved repository-wide location.

**Rejected or deferred alternatives:** The path choice is not integration authority. Existing content must never be overwritten on the strength of this decision.

**Consequences for later P-02 gates:** Reflect this design direction in the separately authorized release candidate. Preserve ODR-01 through ODR-16 and all remaining explicit deferrals. Owner review and acceptance of the exact candidate remain outstanding.

**Separate canonical-integration authorization required:** Yes. This is a design decision, not permission to create destination directories, integrate, operate applications, change settings, access workbooks or SQLite, accession, apply flags, or mutate Git.

## ODR-19 — Independent initial release versions

**Decision ID:** ODR-19  
**Title:** Independent initial release versions  
**Status:** ACCEPTED  
**Decision date:** 2026-09-08  
**Recording date:** 2026-09-08

**Accepted rule:** Approve 0.1.0 as the intended initial release version for the contract, projection, scenarios and expected results, with separate version records and cross-references.

**Principal rationale:** Independent records preserve traceability without equating component versions or silently releasing a candidate.

**Rejected or deferred alternatives:** Release status remains subject to separate owner acceptance; production interface and future compatibility conventions remain deferred.

**Consequences for later P-02 gates:** Reflect this design direction in the separately authorized release candidate. Preserve ODR-01 through ODR-16 and all remaining explicit deferrals. Owner review and acceptance of the exact candidate remain outstanding.

**Separate canonical-integration authorization required:** Yes. This is a design decision, not permission to create destination directories, integrate, operate applications, change settings, access workbooks or SQLite, accession, apply flags, or mutate Git.

## ODR-20 — Additional source-boundary scenarios

**Decision ID:** ODR-20  
**Title:** Additional source-boundary scenarios  
**Status:** ACCEPTED  
**Decision date:** 2026-09-08  
**Recording date:** 2026-09-08

**Accepted rule:** Approve additional synthetic coverage for absent Prompt #35 IDs with missing or ambiguous exporter-header evidence, and for established Local Ollama identity with an actual identity conflict. Operation A specifies D-41, D-42 and D-43 for those cases.

**Principal rationale:** The added cases distinguish unsupported fallback from absence, and extra ID presence from independently established identity conflict.

**Rejected or deferred alternatives:** No real transcript content, experiment reclassification, settings changes or component execution is authorized.

**Consequences for later P-02 gates:** Reflect this design direction in the separately authorized release candidate. Preserve ODR-01 through ODR-16 and all remaining explicit deferrals. Owner review and acceptance of the exact candidate remain outstanding.

**Separate canonical-integration authorization required:** Yes. This is a design decision, not permission to create destination directories, integrate, operate applications, change settings, access workbooks or SQLite, accession, apply flags, or mutate Git.


## Owner acceptance of corrected limited initial release — September 8, 2026

**Record type:** Limited-release acceptance; not an additional semantic policy decision  
**Owner:** John Blattner  
**Acceptance date:** 2026-09-08  
**Recording date:** 2026-09-08

John Blattner accepted the corrected P-02 release candidate as the limited initial release, version 0.1.0, preserving ODR-01 through ODR-20, all explicit deferrals, and the Ollama preservation instruction. Acceptance alone authorized no file changes or operations. All preceding register bytes and historical decision entries remain unchanged.

The owner subsequently authorized Operation A to record acceptance and Operation B to create the four previously approved canonical copies. The initial attempt stopped without writing because the structural metadata required unreleased status. The owner then expressly authorized updating only release-status/version metadata and constraints, retaining all required fields and rc.1 candidate provenance, followed by the previously approved operations if validation passed. This records the exact authorization history without creating another substantive ODR.

The accepted release comprises the human-readable contract, its subordinate declarative projection, 43 synthetic cases, and 43 authored expectation records. Current status is RELEASED — LIMITED INITIAL RELEASE; the four independent version identities are 0.1.0. Required candidate fields retain rc.1 as provenance. No semantic rules, fixture cases, expected results, or explicit deferrals are changed by release recording. Chat titles and conversation IDs remain NOT_APPLICABLE for locally run Ollama sessions; preserve the open-weight-model experiments as-is without settings changes.

Canonical-copy authorization is limited to docs/semantic_contract/SEMANTIC_CONTRACT.md, docs/semantic_contract/SEMANTIC_SPECIFICATION.json, tests/semantic_contract/SYNTHETIC_FIXTURES.json, and tests/semantic_contract/EXPECTED_RESULTS.json under the repository root. Actual integration verification belongs in CANONICAL_INTEGRATION_PROPOSAL.md and VALIDATION_REPORT.md. This does not authorize applications, canonical policy edits, settings, transcripts, workbooks, SQLite, archival accession, filesystem protection, Git mutations, or later-project work; it does not close P-02.
