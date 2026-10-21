# Grand Chronology Project Plans

**Document status:** OWNER-ACCEPTED ROADMAP — NONAUTHORIZING

**Owner:** John Blattner

**Initial planning date:** September 1, 2026

**Program status:** P-01 AND P-02 CLOSED; P-03 CEASED AND ACCESSIONED; P-04 COMPLETE WITH LIMITATIONS — OWNER-ACCEPTED AND CLOSED; P-05 CLOSED WITH LIMITATIONS — OWNER-ACCEPTED; P-06 COMPLETE WITH LIMITATIONS — OWNER-ACCEPTED AND CLOSED

## 1. Purpose

This document provides the master roadmap for the bounded Grand Chronology improvement projects identified through the 2026 repository assessment and subsequent planning discussion. It records the intended sequence, provisional scope, dependencies, deliverables, acceptance criteria, and authorization boundaries for the program as a whole.

This document is a planning instrument. It does not amend the Grand Chronology methodology, authorize creation of an Active GC Project Workspace, authorize implementation, or grant permission for archival, database, workbook, application, Git, network, or filesystem operations.

The controlling authority remains, in order:

1. `GC_GUIDELINES.md`
2. Root `AGENTS.md`
3. The nearest applicable nested `AGENTS.md`
4. Component documentation
5. This planning document

If this document conflicts with a higher-authority source, the higher-authority source controls.

## 2. Program Decision and Scope

The owner intends to undertake the following six projects one at a time and in the stated order:

1. Time Machine Backup Validation
2. Protocol and Metadata Semantic Contract
3. Index Schema 6 and Atomic Rebuild
4. Application Semantic Alignment
5. Classification and Workbook Reconciliation
6. Documentation Architecture Review

The previously considered Grand Chronology NLP stabilization project is excluded from this program. No dedicated GC NLP project workspace or GC NLP source modification is planned. Projects that affect shared database or application interfaces must preserve the existing GC NLP compatibility surface where practical. If a proposed change cannot preserve that surface, work must stop for an explicit owner decision rather than expanding the program into GC NLP development.

The anticipated archival destination for a project completed and accessioned in 2026 is:

```text
/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/<PROJECT FOLDER>
```

The actual destination year must be the year of closeout and accession. A project accessioned after December 31, 2026, therefore belongs under the corresponding later `GC ARCHIVE/GC YYYY` directory unless the governing policy is separately changed.

## 3. Nonauthorization Statement

Approval, tracking, or discussion of this roadmap does not authorize any of the following:

- Creation or modification of a project workspace
- Modification of canonical source or documentation
- Modification, movement, renaming, replacement, or deletion of an archived transcript
- Modification of an existing `GC ARCHIVE` record
- Workbook editing
- SQLite reconstruction or replacement
- Application execution or modification
- Exporter or browser operation
- Backup creation or restoration
- Filesystem immutable flags
- Git staging, committing, pushing, tagging, or remote-setting changes
- A network recovery test
- Archival accession

Each operation requires an applicable, project-specific owner authorization. Authority for an earlier lifecycle stage must never be inferred as authority for a later stage.

## 4. Program Principles

### 4.1 Serial execution

Only one of the six planned projects should be active at a time. Under the default program rule, Project *N + 1* will not receive an active workspace until Project *N* has:

1. Reached an explicit terminal disposition.
2. Received owner acceptance or another recorded owner disposition.
3. Incorporated any accepted continuing source into its canonical active location under separate authority.
4. Completed closeout-readiness validation.
5. Completed its separately authorized one-way archival accession.
6. Completed any separately authorized Git publication and verification selected for that project.

A network recovery test is not automatically required after every project. It remains an explicit, separately authorized network operation used when the risk or importance of a completed change justifies it.

### 4.2 One finite workspace per project

Each project is expected to use one exact, owner-authorized, top-level Active GC Project Workspace. The workspace will remain:

- Outside `GC ARCHIVE` while active
- Mutable only within its exact authorized scope
- Untracked and unstaged at its development path
- Separate from `GC APPS`, `GC TEXT FILES`, `GC ARCHIVE`, and `GC PUBLIC EDITION`
- Free of a nested Git repository
- Independently backed up when its duration or value makes loss material

The presence of a `GC ` prefix does not itself authorize creation or work.

### 4.3 Three classes of project output

Every project artifact should receive one of the following dispositions before closeout:

| Output class | Disposition |
|---|---|
| Historical project evidence | Retain in the completed workspace for accession |
| Accepted continuing source or documentation | Incorporate into the appropriate canonical active location under separate authority before accession |
| Temporary or ineligible material | Remove before closeout |

Archived project source is historical evidence, not active source. Future maintenance must occur in the applicable canonical active-source directory or a separately authorized successor workspace.

### 4.4 Preservation boundaries

All six projects must preserve the following boundaries:

- Existing `.md` and `.txt` transcripts under `GC TEXT FILES` are immutable preservation records.
- Existing tracked files under `GC ARCHIVE` are append-only historical evidence and must not be revised.
- Corrections to preserved records must be additive.
- The SQLite catalog is reproducible generated data; transcripts remain authoritative.
- The Grand Chronology Verifier is optional and advisory.
- Structural validity, archival classification, metadata quality, export fidelity, and scholarly reliability are separate judgments.
- Workbooks are active human-facing indexes but require exact, controlled editing and verification.
- `GC PUBLIC EDITION` retains a separate repository and publication boundary.

## 5. Program Status Vocabulary

The following program statuses are descriptive and do not convey authority:

| Status | Meaning |
|---|---|
| `PLANNED` | Included in this roadmap; no workspace authority implied |
| `BRAINSTORMING` | Scope and decisions are being developed |
| `CHARTER PROPOSED` | A draft charter is ready for owner review |
| `AUTHORIZED` | The owner has authorized a precisely bounded lifecycle stage |
| `ACTIVE` | Work is occurring in the exact authorized workspace or canonical scope |
| `AWAITING OWNER REVIEW` | Deliverables are ready for substantive review |
| `CLOSEOUT-READY` | Terminal disposition and accession inventory have been validated |
| `ACCESSIONED` | The complete accepted workspace has been moved once into `GC ARCHIVE/GC YYYY` and verified |
| `PUBLISHED` | A separately authorized Git commit and push have been verified |
| `RECOVERY-VERIFIED` | A separately authorized network recovery test has passed for the controlling commit |

Terminal project dispositions may include `COMPLETE`, `COMPLETE WITH LIMITATIONS`, `CEASED`, `FAILED`, `SUPERSEDED`, or `ABANDONED`, as appropriate.

## 6. Standard Project Lifecycle

### Gate 0 — Brainstorming

Settle the project’s problem statement, exact workspace name, scope, exclusions, deliverables, source boundaries, risks, tests, canonical destinations, and terminal-disposition criteria. No implementation occurs.

### Gate 1 — Charter approval and workspace authorization

The owner identifies and authorizes:

- The exact top-level workspace path
- The finite purpose
- Permitted source inspection
- Permitted workspace operations
- Expected deliverables
- Explicit exclusions
- Backup expectations
- Intended canonical active-source destinations
- Intended final disposition

Workspace authorization does not authorize canonical integration, accession, filesystem protection, or Git operations.

### Gate 2 — Workspace preflight

Confirm the exact source and workspace identities, absence of path collisions, ordinary-directory status, lack of a nested repository, and effective exclusion from ordinary Git tracking. Establish the approved backup or bounded-loss-risk position.

### Gate 3 — Assessment and design

Perform the authorized inspection, document the current state, record decisions and uncertainties, develop the design, and prepare tests or synthetic fixtures. Preserve canonical and archival sources unless a later authorization expressly permits their modification.

### Gate 4 — Implementation within the workspace

Develop only the authorized experimental or proposed material inside the workspace. This gate does not by itself authorize changes to canonical applications, documentation, workbooks, or the index package.

### Gate 5 — Canonical integration

Under a separate, exact authorization, incorporate accepted maintainable work into its canonical active location. Run the component-specific checks and update applicable documentation, versions, and changelogs. Do not use the archive as an active source location.

### Gate 6 — Owner acceptance and closeout readiness

Record the outcome, limitations, preservation purpose, tests, continuing active-source locations, and owner disposition. Remove credentials, symbolic links, dependencies, caches, bytecode, application bundles, disk images, disposable build products, temporary files, and other ineligible material. Prepare and verify the expected accession inventory and checksums.

### Gate 7 — One-way archival accession

Under separate authority, reconfirm source identity and destination collision absence, remove only any operational workspace-exclusion file that is ineligible for accession, move the complete accepted folder once to `GC ARCHIVE/GC <accession year>`, and verify source removal, destination inventory, and checksums. The placed folder immediately becomes immutable historical evidence.

### Gate 8 — Filesystem protection and Git publication

Filesystem immutable flags are optional and separately authorized. Git staging, safeguards, commit, push, and exact remote verification are also separate operations. Only the intended canonical changes or new archive addition may be staged.

### Gate 9 — Recovery validation when justified

Run the complete network recovery test only under explicit authority, from a clean synchronized `main` checkout, and only when the project’s risk warrants it. The test must create and remove its own isolated temporary clone and must not expand into unrelated remote operations.

## 7. Master Project Sequence

| ID | Project and provisional active workspace | Status | Principal dependency | Likely canonical destination |
|---|---|---|---|---|
| P-01 | `GC TIME MACHINE BACKUP VALIDATION` | `CLOSED — existing disposition and limitations preserved` | None | Existing SanDisk Time Machine procedure and durable project evidence |
| P-02 | `GC PROTOCOL AND METADATA SEMANTIC CONTRACT` | `CLOSED — existing disposition and limitations preserved` | P-01 | Canonical methodology, application/index specifications, and shared fixtures as separately approved |
| P-03 | `GC INDEX SCHEMA 6 AND ATOMIC REBUILD` and its adaptation successor | `CEASED — ACCESSIONED; no canonical integration` | P-02 | None; existing `GC TEXT FILES/GC INDEX` remains active |
| P-04 | `GC APPLICATION SEMANTIC ALIGNMENT` (proposed workspace; not created) | `COMPLETE WITH LIMITATIONS — owner-accepted and closed` | Accepted P-02 decisions, P-03 closeout, existing schema-5 index | Six wording-only repairs in MCP Server instructions/documentation and index documentation; Runner and Verifier unchanged |
| P-05 | `GC CLASSIFICATION AND WORKBOOK RECONCILIATION` (proposed workspace; not created) | `CLOSED WITH LIMITATIONS — owner-accepted` | Accepted P-02 decisions, P-04 outcomes, existing index capabilities | Accepted five-unit assessment and owner disposition recorded in the private Codex task; closure recorded here; no repairs |
| P-06 | `GC DOCUMENTATION ARCHITECTURE REVIEW` (proposed workspace; not created) | `COMPLETE WITH LIMITATIONS — OWNER-ACCEPTED AND CLOSED` | Recorded P-01 through P-05 dispositions and documented implemented behavior | Accepted 14-document assessment and five wording-only replacements across four active documents; closure recorded here |

Dates and durations remain intentionally unset. Each project will be estimated only after its charter and prerequisite decisions are complete.

## 8. Project P-01 — Time Machine Backup Validation

**Current status: CLOSED.** This preserves the owner-confirmed closed disposition and documented limitations; no new audit of the archived project was performed for this roadmap update. The original planning text below remains historical context and does not reopen the project or authorize operations.

### 8.1 Provisional workspace

```text
/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TIME MACHINE BACKUP VALIDATION
```

### 8.2 Owner-provided planning baseline

The owner reports the following existing arrangement:

- Apple Time Machine is the backup software.
- A SanDisk external hard drive is the Time Machine destination.
- The entire contents of `/Users/john-blattner/Documents/GRAND CHRONOLOGY` are intended to be covered by Time Machine.
- The private Grand Chronology Git repository does not cover the complete root-folder contents because `GC PUBLIC EDITION` retains its own Git boundary and is excluded from the private repository. Active untracked workspaces and specified generated or ignored artifacts may also fall outside private-repository recovery.

This baseline is an owner attestation recorded for planning. It has not yet been independently inspected or operationally validated. The project will assess the existing arrangement rather than design or procure a new backup system.

### 8.3 Problem statement

Time Machine provides the broader local backup layer for the complete Grand Chronology root, including material outside the private repository’s tracking scope. A small, understandable validation is needed to confirm that the intended folder is included, a recent backup completed, and representative files can be recovered without changing the primary source.

### 8.4 Objective

Validate the existing SanDisk Time Machine arrangement through a concise configuration review and a small representative restore test. The project will document reasonable confidence and explicit limitations; it will not attempt forensic certification of every file or filesystem property.

### 8.5 Included scope

Under later, exact authorization, the project is expected to:

1. Record the exact Time Machine destination identity without exposing unnecessary device or security information.
2. Confirm that the Grand Chronology root is not excluded in Time Machine settings.
3. Confirm the date and successful completion of a recent Time Machine backup.
4. Confirm that representative files are present from:
   - The repository root, including `PLANS.md`
   - `GC ARCHIVE`
   - `GC TEXT FILES`
   - `GC APPS`
   - `GC PUBLIC EDITION`
   - The active P-01 workspace after it contains an agreed test artifact, if Time Machine timing permits
5. Restore a small approved sample to a safe isolated temporary destination without overwriting the source.
6. Compare restored file bytes with their originals using SHA-256.
7. Record limited, readily understandable observations about basic permissions and timestamps for the restored sample.
8. Remove the temporary restored copies after successful validation unless a different disposition is expressly approved.
9. Produce a concise checklist, results report, limitations statement, closeout record, and terminal report.

### 8.6 Explicit exclusions

P-01 will not include:

- A complete restoration of the Grand Chronology folder or Mac
- Checksumming or restoring every Grand Chronology file
- Exhaustive validation of extended attributes, resource forks, access-control lists, filesystem flags, ownership, creation times, sparse files, or hard links
- Disk imaging or filesystem forensics
- Purchasing hardware or software
- Installing or configuring a different backup product
- Adding a cloud or network backup service
- Changing the existing Time Machine schedule or exclusions unless a separately approved corrective action becomes necessary
- Restoring over an existing canonical, archival, transcript, application, workbook, index, or public-edition file
- Applying filesystem immutable flags
- Modifying canonical source, `GC PUBLIC EDITION`, `GC TEXT FILES`, or `GC ARCHIVE`
- Rebuilding SQLite
- Git staging, committing, pushing, tagging, or remote changes
- A network recovery test

### 8.7 Provisional deliverables

- `WORKSPACE_CHARTER.md`
- `TIME_MACHINE_VALIDATION_CHECKLIST.md`
- `VALIDATION_RESULTS.md`
- `CLOSEOUT_CHECKLIST.md`
- `TERMINAL_REPORT.md`
- Expected accession inventory and checksum manifest

The documents may combine the short procedure, results, and limitations when that improves clarity. Backup payloads, passwords, encryption keys, unnecessary device identifiers, and disposable restored copies must not be accessioned.

### 8.8 Provisional acceptance criteria

1. The SanDisk destination and current Time Machine relationship are reconfirmed read-only.
2. The Grand Chronology root is not listed as excluded from backup.
3. A recent Time Machine backup is shown as successfully completed.
4. Representative files from the declared areas are visible in the backup.
5. The approved restored samples match their originals byte-for-byte by SHA-256.
6. Basic permissions and timestamps are compared for the sample, with any difference recorded as a limitation rather than escalated into an exhaustive investigation.
7. No original file is overwritten, modified, renamed, moved, or deleted.
8. The isolated temporary restore is removed after validation according to its approved disposition.
9. The report clearly states that the result is a practical sampled validation, not proof of every backup or metadata property.
10. A concise repeatable check is documented without adding unnecessary operational complexity.

### 8.9 Remaining decisions before operational authorization

The principal tool, destination type, and intended source scope are settled. The charter or later operational authorization should still identify:

- The exact SanDisk Time Machine destination as displayed by macOS
- The exact isolated temporary restore destination
- The small representative sample set
- Whether backup encryption status is recorded as `ON`, `OFF`, or not examined
- What age qualifies as a sufficiently recent successful backup for this one-time validation

These details may be confirmed during a separately authorized read-only preflight. They do not justify expanding P-01 into a new backup-system design.

## 9. Project P-02 — Protocol and Metadata Semantic Contract

**Current status: CLOSED.** This preserves the owner-confirmed closed disposition and documented limitations; no new audit of the archived project was performed for this roadmap update. The original planning text below remains historical context and does not reopen the project or authorize operations.

### 9.1 Provisional workspace

```text
/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC PROTOCOL AND METADATA SEMANTIC CONTRACT
```

### 9.2 Problem statement

The Runner, Verifier, SQLite index, MCP server, workbooks, and human procedures operate on overlapping concepts. Without one explicit semantic contract, components can remain internally consistent while applying different meanings to protocol validity, classification, metadata completeness, timestamp status, source precedence, or historical applicability.

### 9.3 Objective

Define an authoritative, backward-aware conceptual and testable contract for Grand Chronology metadata and protocol interpretation without rewriting preserved transcripts or allowing an application to determine owner-controlled archival status.

### 9.4 Required semantic distinctions

The contract should distinguish at least:

- Archival authenticity
- Export fidelity
- Session intent
- Protocol conformance
- Prompt #35 metadata completeness
- Timestamp convention and timestamp consistency
- Official, extra-chat, draft, and protocol-error classification
- Owner disposition
- Workbook completeness
- SQLite indexing status
- Verifier advisory status
- Factual or scholarly reliability

### 9.5 Required design questions

- Which source controls when Prompt #35, an exporter header, a filename, a workbook, and the index disagree?
- How are missing, malformed, placeholder, historically inapplicable, and genuinely absent values represented?
- Which rules apply to current sessions, and which rules recognize historical conventions?
- How are the Local Ollama profile and pre-profile historical records represented?
- Which outcomes are binary, categorical, warning-level, or owner-decided?
- How should provenance and confidence be recorded without fabricating metadata?
- Which semantics require machine-readable fixtures?
- Which terms belong in canonical methodology and which belong only in implementation documentation?

### 9.6 Provisional deliverables

- `WORKSPACE_CHARTER.md`
- `SEMANTIC_GLOSSARY.md`
- `METADATA_DATA_DICTIONARY.md`
- `SOURCE_PRECEDENCE_MATRIX.md`
- `CLASSIFICATION_DECISION_MODEL.md`
- `TIMESTAMP_APPLICABILITY_MODEL.md`
- `PROVENANCE_AND_MISSING_VALUE_RULES.md`
- `DECISION_REGISTER.md`
- Synthetic fixture corpus
- Expected-results matrix
- Canonical-integration proposal
- `TERMINAL_REPORT.md`
- Expected accession inventory and checksum manifest

### 9.7 Provisional acceptance criteria

1. Each central term has one documented meaning and an identified authority.
2. Historical and current requirements are explicitly separated.
3. Source-precedence rules do not require invention or normalization of absent metadata.
4. Classification logic preserves owner authority and transcript immutability.
5. Verifier results remain optional and advisory.
6. Synthetic fixtures cover normal, historical, malformed, ambiguous, and exception cases.
7. Runner, index, Verifier, and MCP implications are mapped before implementation begins.
8. The owner accepts all policy-level decisions before canonical integration.

### 9.8 Decisions required before implementation

- Preferred form of the normative contract: prose, structured tables, machine-readable specification, or a combination
- Location and ownership of shared fixtures
- Severity vocabulary for errors, warnings, discrepancies, and informational conditions
- Backward-compatibility policy for existing exports and application outputs
- Whether any semantic change is methodological and therefore requires synchronized root-document amendments

## 10. Project P-03 — Index Schema 6 and Atomic Rebuild

### Current disposition and verified archival placement — September 16, 2026

**CEASED — experimental results preserved; no canonical integration.** The owner accepted incomplete successor validation without further tests and approved retention of the inventoried synthetic runtime as fixed historical evidence under the recorded exceptions. No experimental implementation was integrated, and no Schema 6 migration occurred.

Both complete accepted folders were moved once and verified at:

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC INDEX SCHEMA 6 AND ATOMIC REBUILD`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC P-03 ATOMIC REBUILD ADAPTATION`

Placement verification confirmed 148 and 1,153 retained regular files respectively, including 1,026 synthetic runtime files in total, with matching checksums and both former active paths absent. Both folders are immutable historical evidence. The successor preserves the closeout, reconciliation, and accession inventories. Filesystem metadata differences accepted during reconciliation do not establish their cause. Git publication, backup coverage, and production suitability were not established by accession.

The existing canonical index remains the baseline: schema version 5 and extraction rules `2026-08-03.1`. Operational storage and maintenance questions, automatic recovery, recovery-copy rotation, and automatic cleanup remain unresolved or deferred. They do not reopen P-03 or become implied P-04 work.

Sections 10.1–10.9 below preserve the original planning scope, not a current implementation mandate or a statement that its acceptance criteria were achieved.

### 10.1 Provisional workspace

```text
/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC INDEX SCHEMA 6 AND ATOMIC REBUILD
```

### 10.2 Current planning baseline

The index package currently documents `schema_version` 5 and `extraction_rules_version` `2026-08-03.1`. The project title therefore uses Schema 6 as the provisional next structural version. The version must be confirmed at project initiation and must change only if the accepted design actually changes the database structure.

### 10.3 Problem statement

The index must represent the accepted semantic distinctions, preserve provenance, parse metadata conservatively, maintain historical coverage, and rebuild without risking the last known good generated catalog. Changes must remain compatible with bounded read-only consumers, including the MCP server and, where practical, the unchanged GC NLP application.

### 10.4 Objective

Design and implement the next justified schema and extraction-rule revision together with an atomic, validated rebuild process that never modifies the authoritative transcript corpus.

### 10.5 Candidate design areas

- Schema and extraction-rule version separation
- Field-level metadata provenance
- Role-aware extraction
- Nullable Conversation IDs
- Prompt #35 versus exporter-header source recording
- Protocol, classification, and timestamp fields that preserve distinct meanings
- Historical applicability and missing-value representation
- Parser warnings and unresolved ambiguity
- `.md` and legacy `.txt` coverage
- SHA-256 source checksums
- Full-text search compatibility
- Saved-query compatibility
- MCP and unchanged-NLP compatibility

### 10.6 Atomic rebuild model

The design should follow a fail-safe sequence:

1. Build a candidate database in an isolated temporary location.
2. Load only the authorized immutable corpus.
3. Run schema, integrity, count, checksum, metadata-quality, query, and compatibility checks.
4. Reject the candidate if any required validation fails.
5. Replace the generated catalog only after every acceptance check passes.
6. Preserve or recover the last known good catalog when candidate validation fails.
7. Remove temporary artifacts according to the test plan.

The exact replacement and rollback mechanism must be tested rather than assumed.

### 10.7 Provisional deliverables

- `WORKSPACE_CHARTER.md`
- Schema design specification
- Field and provenance dictionary
- Compatibility matrix
- Atomic rebuild and rollback design
- Synthetic parser and database fixtures
- Proposed builder, schema, query, and test changes
- Validation and performance results
- Canonical-integration record
- `TERMINAL_REPORT.md`
- Expected accession inventory and checksum manifest

### 10.8 Provisional acceptance criteria

1. Transcript files remain unchanged.
2. Schema and extraction versions are updated only as required by the accepted change.
3. Missing metadata remains missing unless a documented deterministic source supports extraction.
4. Markdown, legacy text, checksums, and full-text search remain covered.
5. Candidate rebuild failure cannot destroy or partially replace the last known good catalog.
6. The complete index check suite passes.
7. Saved queries and documentation match the implemented schema.
8. MCP compatibility passes.
9. Existing GC NLP compatibility is preserved or an incompatibility is brought to the owner without modifying GC NLP.
10. Rebuild authority, canonical integration, and Git publication remain separately recorded.

### 10.9 Decisions required before implementation

- Final Schema 6 field set
- Required provenance granularity
- Compatibility mechanism for existing consumers
- Atomic replacement and rollback strategy
- Performance thresholds
- Whether a one-time migration path is needed for any local generated catalog
- Exact rebuild and validation authorization

## 11. Project P-04 — Application Semantic Alignment

### Accepted closeout — September 16, 2026

**COMPLETE WITH LIMITATIONS — OWNER-ACCEPTED AND CLOSED.** John Blattner accepted the six-file wording-only repairs following the bounded read-only assessment. Assessment findings, repair validation, and owner acceptance were recorded in the private Codex task. No project workspace or separate report was created, and no workspace accession was required or performed.

The accepted repairs clarified saved index timestamp classifications versus optional Verifier diagnostics, historical timestamp applicability, path-derived archive status, extraction completeness, and nullable Conversation ID limitations. The six changed files were:

- `GC APPS/GC MCP SERVER/src/gc_mcp_server/server.py` — `SERVER_INSTRUCTIONS` text only.
- `GC APPS/GC MCP SERVER/README.md`
- `GC APPS/GC MCP SERVER/USER_GUIDE.md`
- `GC APPS/GC MCP SERVER/CHANGELOG.md`
- `GC TEXT FILES/GC INDEX/README.md`
- `GC TEXT FILES/GC INDEX/CHANGELOG.md`

Validation consisted of source comparison and read-only review; runtime behavior and corpus impact were not tested. Comparison confirmed that `server.py` was unchanged outside its instruction string and that the other inspected files remained unchanged. Executable logic, parsers, SQL, response fields, registration names, schema version `5`, and extraction rules `2026-08-03.1` were preserved. Runner and Verifier were not modified. No project code or tests were executed, and no database or transcript was opened during the repair phase.

No functional changes or further assessment are authorized. P-01 and P-02 remain closed with their recorded limitations; P-03 remains ceased and accessioned with no canonical integration. At the September 16 P-04 closeout, P-05 remained planned and had not been initiated; its subsequent disposition is recorded in Section 12. Git operations were not performed for the P-04 repairs or closeout update.

Sections 11.1–11.10 preserve the original planning scope and charter proposal as historical context. They are not outstanding work, continuing authority, or evidence that the broader provisional acceptance criteria were achieved.

### 11.1 Provisional workspace

```text
/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPLICATION SEMANTIC ALIGNMENT
```

### 11.2 Primary scope

The proposed first phase is a bounded read-only assessment of:

- Grand Chronology Runner
- Grand Chronology Verifier
- Grand Chronology MCP Server

The private Draft Runner is deferred from the minimum first phase; its read-only assessment requires explicit inclusion. GC NLP is excluded from modification. No application implementation is authorized by this roadmap; any later repair requires a separate exact change proposal.

### 11.3 Problem statement

The applications have intentionally different responsibilities but must use compatible meanings for shared protocol and metadata concepts. Independent implementations can drift in field names, applicability rules, timestamp interpretations, warnings, and status language even when each application passes its own tests.

### 11.4 Objective

Assess shared application semantics against current canonical methodology, accepted P-02 decisions, and the existing schema-5 index with extraction rules `2026-08-03.1`. Recommend only necessary, bounded alignment changes while preserving component responsibilities, public interfaces, and backward compatibility. P-02 declarative policy does not itself authorize new parser behavior. Do not assume Schema 6 or adopt archived P-03 code.

### 11.5 Component boundaries

| Component | Responsibility to preserve |
|---|---|
| Runner | Generate and guide the canonical prompt workflow and Prompt #35 preparation; do not become a transcript auditor |
| Verifier | Provide optional deterministic structural and metadata analysis; do not determine owner disposition or official status |
| MCP Server | Provide bounded, read-only archive and index access; do not expose arbitrary SQL or write operations |
| Draft Runner | Preserve the separate six-prompt draft-only profile and state path if included |
| GC NLP | Remain outside implementation scope; preserve compatibility where practical |

### 11.6 Candidate work

These are possible later areas, not a mandatory first-phase checklist. The minimum charter in Section 11.10 controls the proposed assessment scope; code, fixtures, and tests require later authorization.

- Cross-component behavior inventory
- Shared terminology and constants review
- Synthetic fixture reuse
- Prompt #35 field-order and parsing compatibility
- Timestamp status alignment
- Historical applicability alignment
- Missing-value and provenance behavior
- Verifier export compatibility
- MCP result-field and bounded-output compatibility
- Error, warning, and advisory vocabulary
- Documentation and changelog synchronization

A shared library should be adopted only if it reduces drift without introducing inappropriate coupling. Shared fixtures and contract tests may be preferable to shared runtime code.

### 11.7 Provisional deliverables

The following is the original possible full-project set. The first phase produces only the concise outputs in Section 11.10.

- `WORKSPACE_CHARTER.md`
- Application responsibility matrix
- Current-behavior comparison
- Semantic drift register
- Shared fixture and contract-test plan
- Compatibility matrix
- Proposed application changes
- Per-component validation results
- Canonical-integration record
- `TERMINAL_REPORT.md`
- Expected accession inventory and checksum manifest

### 11.8 Provisional acceptance criteria

These criteria apply only to separately authorized implementation. An assessment can conclude with no code changes recommended; it does not require running the applications or tests.

1. Canonical prompts and Prompt #35 requirements remain intact.
2. Runner state compatibility is preserved.
3. Verifier `PASS`/`FAIL` behavior remains deterministic, documented, optional, and advisory.
4. MCP access remains read-only, bounded, loopback-limited where applicable, and free of arbitrary SQL.
5. Comparable synthetic inputs receive semantically compatible interpretations.
6. Public output schemas remain compatible or receive an explicitly approved versioned change.
7. Component tests pass independently and as an integrated semantic suite.
8. Archived transcripts and archived application snapshots remain unchanged.
9. GC NLP source remains unchanged.

### 11.9 Decisions required before implementation

- Whether to share runtime code, generated constants, fixtures, or only normative tests
- Whether the private Draft Runner is included for modification or only assessed read-only
- Acceptable output-schema compatibility policy
- Exact component source and documentation targets
- Required GUI smoke tests versus source-level tests
- Packaging and builder scope, if any

### 11.10 Concise P-04 charter proposal — owner review required

**Owner:** John Blattner. **Status:** proposed; no workspace, inspection phase, or implementation authorized by this text.

**Purpose:** determine whether Runner, Verifier, and MCP use compatible meanings for the existing protocol and index fields, and identify the smallest necessary corrections.

**Proposed workspace:** `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPLICATION SEMANTIC ALIGNMENT`. Do not create it until separately authorized.

**Minimum first-phase scope:** one bounded read-only review of the three components’ governing instructions, relevant source, and documentation. Compare Prompt #35 identity fields, historical applicability, missing-value handling, timestamp status, and advisory language against current authority and the existing index interface. Distinguish intended differences in component responsibilities from actual inconsistencies. Do not execute applications, query production databases, access the transcript corpus, or run tests. Identify exact source files before inspection under the later authorization.

**Deliverables:** one concise assessment containing a responsibility/behavior comparison, source-backed discrepancies, and an ordered recommendation of “no change,” “small repair,” or “owner decision required.” Include a short proposed validation plan only for repairs that are justified. A brief terminal note records completion and remaining decisions; combine documents where practical.

**Success criterion:** the owner can decide whether any application change is necessary without another open-ended experiment. No discrepancy is presented as established without a source reference.

**Proposed effort limit:** 60 minutes including reporting for this initial assessment; stop and summarize unresolved questions when the limit is reached. Further work requires an explicit scope decision.

**Decisions before implementation:** approve the exact discrepancy list and source/documentation targets; settle any semantic ambiguity; select narrow synthetic checks and compatibility expectations; authorize canonical changes separately. Retain the existing schema, extraction rules, saved queries, and FTS structure. Schema changes, index relocation/replacement, rebuild/recovery design, shared-library refactoring, packaging, Draft Runner changes, and GC NLP changes are excluded from the minimum scope.

**Authorization boundary:** approval of this proposal alone does not authorize workspace creation or work. A subsequent assessment authorization must identify the exact workspace or permitted reporting location, read-only input scope, effort limit, and bounded backup/loss-risk position. It does not reopen P-01, P-02, or P-03.

## 12. Project P-05 — Classification and Workbook Reconciliation

### Accepted closeout — September 17, 2026

**CLOSED WITH LIMITATIONS — OWNER-ACCEPTED.** John Blattner accepted and closed the initial bounded read-only five-unit assessment, then separately authorized closure of the broader P-05 project with limitations. The assessment and owner decisions are recorded in the private Codex task. No project workspace or separate report was created, and no workspace accession was required or performed.

The sample comprised Battle of Cowpens Overview, Musilanguage Explanation, Musical Protolanguage Theory, the June 4, 2026, Clarification Request, and the current-generation MUSIC topic-only placeholder. It covered four selected transcripts, five selected workbook rows across three workbooks, and the four matching saved index records. No sixth review unit was added. No repairs were made; transcripts, workbooks, and the index remained unchanged.

The accepted assessment found agreement in the selected workbook metadata, preserved Cowpens's binding 7/7 draft disposition and complete Notes, distinguished Musical Protolanguage's Eastern local date from its UTC date, and confirmed the permitted current-generation placeholder. The owner clarified that the experimental sessions intentionally tested variations of topic placement, including the absence of a topic represented by `[ ]`. Those intentional variations are not, by themselves, missing metadata or protocol errors. The selected experimental record's saved `missing: topic` diagnostic remains an index-representation limitation, not a direction to correct the preserved session. This clarification does not establish a new general protocol rule or full protocol certification.

The assessment confirmed the expected schema version `5` and extraction rules `2026-08-03.1`, with matching current transcript checksums for the four selected index records. No rebuild was indicated within the assessed scope. Optional Verifier diagnostics were not run. Corpus-wide reconciliation was not performed, and historical totals of classification tensions, date discrepancies, and placeholder rows were not verified. Closure therefore does not establish achievement of the broader original reconciliation objective, corpus-wide index agreement, export fidelity, scholarly accuracy, or complete backup coverage.

The owner elected to preserve the records as-is. A possible future workbook Notes column or index enhancement remains optional and requires separate authorization. This documentation-only closure update changes only `PLANS.md`; it does not authorize further P-05 assessment or repairs, Git operations, or P-06 initiation. P-01 through P-04 retain their existing dispositions and limitations.

Sections 12.1–12.9 preserve the original planning scope as historical context. They are not outstanding work, continuing authority, or evidence that the provisional acceptance criteria were achieved.

### 12.1 Provisional workspace

```text
/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC CLASSIFICATION AND WORKBOOK RECONCILIATION
```

### 12.2 Planning baseline

Earlier historical assessments identified a working inventory of classification tensions, date discrepancies, and placeholder-row questions. Earlier planning summarized these as five classification tensions, six date discrepancies, and twenty-nine placeholder rows. These figures remain historical planning inputs, not current verified counts. The accepted five-unit assessment did not reconfirm those totals, and closure does not authorize further inventory work.

### 12.3 Problem statement

Filesystem location, source intent, protocol conformance, workbook representation, SQLite metadata, and owner disposition can disagree without any single record being safe to rewrite automatically. Workbook corrections are permissible active-index maintenance, but preserved transcripts and existing archive evidence remain immutable.

### 12.4 Objective

Reconcile the confirmed corpus and workbook discrepancies through source-backed analysis, explicit owner decisions, narrowly controlled workbook edits, additive discrepancy records, and post-save verification. Use existing supported index capabilities or separately authorized direct source review; do not depend on Schema 6, experimental P-03 features, or unimplemented P-04 proposals.

### 12.5 Required distinctions

The project must record separately:

- Intended session type
- Authenticity of the preserved export
- Protocol conformance
- Timestamp-convention status
- Current filesystem classification
- Workbook classification and metadata
- SQLite representation
- Owner disposition
- Scholarly or factual quality, when relevant

An official-folder transcript that fails an applicable protocol rule must not be moved or edited merely to make the directory tree appear consistent. The discrepancy should be recorded additively, and a replacement session may be recommended when appropriate.

### 12.6 Workbook controls

- Confirm the exact workbook, worksheet, schema, and intended rows before editing.
- Establish an approved recovery copy or other exact rollback method.
- Preserve workbook structure, formulas, relationships, formatting, and unrelated cells.
- Use transcript-supported Date, ISO 8601, title, Conversation ID, filename, and Notes values.
- Preserve exact filenames; do not reconstruct or normalize them.
- Recognize documented legacy schemas without inventing missing fields.
- Permit topic-only placeholders only in the current default ChatGPT model generation and only when the Topic field is nonempty.
- Remove or resolve unused placeholders in earlier model-generation workbooks according to the accepted disposition.
- Validate the saved workbook semantically and, when appropriate, compare narrowly bounded logical changes.

### 12.7 Provisional deliverables

- `WORKSPACE_CHARTER.md`
- Confirmed discrepancy inventory
- Source-evidence matrix
- Owner-disposition register
- Proposed workbook change sets
- Additive discrepancy or errata proposals
- Before-and-after workbook validation evidence
- Unresolved-issue register
- Canonical-integration and saved-result record
- `TERMINAL_REPORT.md`
- Expected accession inventory and checksum manifest

### 12.8 Provisional acceptance criteria

1. Every proposed change is supported by an identified authoritative source.
2. Every ambiguous classification receives explicit owner disposition.
3. No archived transcript or existing archive record is modified, renamed, moved, or deleted.
4. Workbook edits affect only the approved logical cells and preserve unrelated workbook content.
5. Current and historical placeholder policies are applied correctly.
6. Filesystem, workbook, and SQLite disagreements are either resolved or explicitly recorded.
7. Any SQLite audit or rebuild occurs only under separate authority.
8. The final report distinguishes completed corrections from unresolved limitations.

### 12.9 Decisions required before implementation

- Exact workbooks and worksheets in scope
- Owner dispositions for every classification tension
- Controlling date source for every discrepancy class
- Workbook backup and rollback method
- Whether edits will be performed by John Blattner or Codex
- Treatment of current-generation topic placeholders
- Whether additive discrepancy documentation belongs in a canonical active location or only in the project accession

## 13. Project P-06 — Documentation Architecture Review

### Accepted closeout — September 25, 2026

**COMPLETE WITH LIMITATIONS — OWNER-ACCEPTED AND CLOSED.** John Blattner accepted the bounded documentation assessment and the five separately authorized wording-only repairs, then authorized this P-06 closure. The assessment, exact replacement proposal, implementation results, validation, and owner acceptance are recorded in the private Codex task. No project workspace or separate report was created, and no workspace accession was required or performed.

The assessment covered 14 active documents: `skills/grand-chronology/SKILL.md`, `GC_GUIDELINES.md`, root `AGENTS.md`, `README.md`, `USER_GUIDE.md`, and `PLANS.md`, plus the `AGENTS.md` and `README.md` files for the index, Runner, Verifier, and MCP Server. The task confirmed the physical working directory as the existing local repository, checked scoped path safety and applicable ancestor-instruction locations, and found matching initial and final SHA-256 checksums for all 14 assessed documents. It compared authority, audiences, current policy, historical evidence, application and index semantics, accepted dispositions, and documentation organization against governing policy and documented implemented behavior, including the Runner copy-time timestamp workflow.

The selected documentation was substantially consistent. Four findings led to five approved passage replacements across four files:

- `USER_GUIDE.md`: distinguished documentation-maintenance responsibilities from authority precedence.
- `README.md`: placed acceptance and classification before archival placement, and replaced the stale Draft Runner version summary with stable responsibilities and a link to current workflow guidance.
- `AGENTS.md`: aligned the abbreviated session workflow with preplacement review, acceptance, and classification.
- `GC APPS/GC RUNNER/AGENTS.md`: aligned maintenance validation with root policy and distinguished source, GUI, and documentation-only checks.

Before implementation, path safety and unchanged inputs were reconfirmed. Saved-file review confirmed the exact approved wording and consistency with governing instructions. Reversing only the five replacements in memory reproduced each original file's SHA-256 checksum, establishing that unrelated bytes in the four edited files were unchanged. No executable source, metadata fields, protocol, or application behavior was changed. The accepted documentation remains at those canonical active paths.

Validation was limited to document inspection, scoped filesystem checks, checksums, and read-only comparison. No application source was inspected, no project code, applications, services, tests, Verifier, or Make targets were run, and no transcript, workbook, or SQLite contents were accessed. Excluded guides, changelogs, linked decision records, archived project workspaces, public-edition material, backup systems, and personal configuration were not inspected. No Git, network, browser, installation, export, placement, or storage-provider operations were performed. The result does not establish runtime correctness, current database or corpus agreement, export fidelity, scholarly accuracy, complete backup coverage, or satisfaction of every original provisional P-06 acceptance criterion.

This closure update changes only `PLANS.md`. It preserves P-01 through P-05 dispositions and limitations and grants no further assessment, repair, or operational authority. Formal GPT-5.6 closeout and GPT-6 activation were not initiated; their existing conditions and separate authorization requirements remain controlling. Generation-specific documentation updates await established facts and do not automatically reopen P-06.

Sections 13.1–13.8 below preserve the original planning scope as historical context. They are not outstanding work, continuing authority, or evidence that every provisional deliverable or acceptance criterion was completed.

### 13.1 Provisional workspace

```text
/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC DOCUMENTATION ARCHITECTURE REVIEW
```

### 13.2 Problem statement

Grand Chronology documentation serves different authorities, audiences, and historical purposes. Repetition can improve local usability but can also create drift. Historical decisions must remain preserved without being mistaken for current authority, while current methodology, agent rules, user procedures, component instructions, and skill routing must remain synchronized.

### 13.3 Objective

Assess and improve the documentation architecture after the preceding projects have recorded their outcomes. Document the existing index, accepted implemented behavior, and explicit limitations, including P-03 cessation; do not describe anticipated Schema 6 or experimental rebuild features as operational.

### 13.4 Authority and audience model to preserve

| Documentation class | Principal role |
|---|---|
| `GC_GUIDELINES.md` | Canonical project methodology and operating contract |
| Root `AGENTS.md` | Repository-wide operational standard for agents and contributors |
| `USER_GUIDE.md` | Owner-facing and contributor-facing operational guidance |
| Nested `AGENTS.md` files | Component-specific boundaries and definitions of done |
| Component README and user guides | Technical and practical component operation |
| Component changelogs | Chronological record of implementation changes |
| Repository-owned Grand Chronology skill | Task routing and operational safeguards |
| `GC ARCHIVE` records | Immutable historical evidence and completed decisions, not continuing authority by themselves |
| `PLANS.md` | Nonauthorizing forward roadmap and program status |

### 13.5 Candidate work

- Documentation inventory and audience classification
- Authority and precedence crosswalk
- Duplicate-rule and conflicting-wording analysis
- Current-policy versus historical-decision distinction
- Cross-link and path review
- Command and version reference review
- Stable-core versus operational-procedure separation
- Decision-register design
- Component documentation synchronization
- Repository-owned skill synchronization
- Plan maintenance and retirement policy

The project must not rewrite historical records to make current policy appear retroactive.

### 13.6 Provisional deliverables

- `WORKSPACE_CHARTER.md`
- Documentation inventory
- Authority and audience matrix
- Duplication and conflict register
- Proposed information architecture
- Cross-reference map
- Canonical-document change proposal
- Applied documentation changes under separate authority
- Link, path, and command validation results
- Migration and maintenance notes
- `TERMINAL_REPORT.md`
- Expected accession inventory and checksum manifest

### 13.7 Provisional acceptance criteria

1. Authority precedence remains explicit and unchanged unless the owner separately approves a methodology change.
2. Current operating rules are easy to locate and do not depend on archived records for routine interpretation.
3. Historical decisions remain unchanged and retain their provenance.
4. Duplicated rules are either synchronized or replaced with clear references without reducing local safety.
5. Root, nested, component, and skill documentation use consistent terminology.
6. Links, paths, and documented commands are validated proportionately.
7. Documentation changes reflect implemented behavior from Projects P-01 through P-05.
8. The roadmap’s continuing or terminal status is explicitly recorded.

### 13.8 Decisions required before implementation

- Preferred balance between self-contained documents and cross-references
- Whether a separate current decision register is desirable
- Desired audience separation between owner procedures and contributor procedures
- Scope of component user-guide consolidation
- Long-term maintenance location for shared terminology and fixtures
- Whether `PLANS.md` remains a living roadmap after program completion or receives a terminal archival successor

## 14. Cross-Project Dependencies and Controls

### 14.1 Semantic dependency

Preserve the accepted P-02 decisions and their limitations without reopening that closed project. P-04 is closed with the wording-only outcome and validation limitations recorded in Section 11; declarative policy does not automatically authorize parser or extraction changes. P-03 is ceased. Any new semantic rule requires an explicit owner decision before implementation.

### 14.2 Database dependency

The existing schema-5 index, extraction rules `2026-08-03.1`, saved queries, and FTS structure remain the interface baseline for P-04 and P-05. P-03 introduced no canonical replacement. Defer requirements that depend on absent Schema 6 or experimental recovery features. P-04 must not require an index mutation through MCP. P-05 must not edit SQLite to conceal a source or workbook discrepancy; production database access or rebuild still requires separate authority.

### 14.3 Application dependency

P-04 clarified the interpretation of existing application and catalog outputs without changing functional behavior or executing tests. Its closure does not establish runtime validation or corpus impact for later P-05 work. The Verifier remains optional; the accepted P-05 assessment used bounded direct source inspection and did not run the Verifier. P-05 closure establishes neither full protocol certification nor corpus-wide reconciliation.

### 14.4 Documentation dependency

P-06, the final project in the P-01 through P-06 improvement program, is owner-accepted and closed as `COMPLETE WITH LIMITATIONS`, as recorded in Section 13. Its bounded assessment addressed durable rule ownership, audience separation, navigation, and synchronization against current governing policy and documented implemented behavior. Its five wording-only repairs did not validate application execution or corpus-wide correctness.

P-06 reached its accepted terminal disposition before formal GPT-5.6 closeout and independently of GPT-6 availability. Necessary documentation and changelog changes still accompany later authorized implementations. GPT-5.6 closeout and GPT-6 activation should receive focused documentation updates for their actual changes, without automatically reopening P-06 or repeating its full review. Their existing conditions and separate authorization requirements remain unchanged.

### 14.5 Backup dependency

P-01 remains closed. Preserve its documented limitations; its prior outcome does not establish current complete backup coverage. Each later charter must state its bounded loss and rollback risks without reopening P-01 or operating backups by inference.

## 15. Standard Workspace Evidence Model

Every project should produce only the evidence proportionate to its risk. The following is a recommended structure, not an automatic requirement for every project:

```text
WORKSPACE_CHARTER.md
PROJECT_PLAN.md
DECISION_REGISTER.md
RISK_REGISTER.md
TEST_PLAN.md
TEST_RESULTS.md
IMPLEMENTATION_REPORT.md
CLOSEOUT_CHECKLIST.md
TERMINAL_REPORT.md
EXPECTED_ACCESSION_INVENTORY.sha256
```

Low-risk documentation projects may combine related records. High-risk code, database, backup, or workbook projects may require more detailed inventories and test evidence. Routine evidence should remain human-readable and should not become ceremonial duplication.

## 16. Standard Closeout Questions

Before owner acceptance, every project should answer:

1. What exact work was attempted?
2. What was completed, rejected, deferred, or not attempted?
3. What is the terminal disposition?
4. What limitations remain?
5. What tests were performed and what were the exact outcomes?
6. Did any source, transcript, workbook, database, application, documentation, or archive record change?
7. Where is every accepted continuing source maintained?
8. What is the historical preservation purpose of the workspace?
9. Does the workspace contain credentials, dependencies, caches, bytecode, build products, temporary files, symbolic links, or special entries?
10. What exact files are eligible for accession?
11. Do the inventory and checksums match?
12. Is the destination collision-free, including case-only comparison?
13. Has the owner explicitly accepted the result and separately authorized movement?

## 17. Information Helpful in Advance

The following information would improve planning quality. It is not all required immediately; the applicable items should be resolved before authorizing the affected project.

### 17.1 Backup environment

Recorded owner-provided baseline:

- Backup software: Apple Time Machine
- Destination: SanDisk external hard drive
- Intended source coverage: the complete `GRAND CHRONOLOGY` folder
- Private Git limitation: `GC PUBLIC EDITION`, active untracked workspaces, and specified ignored or generated artifacts are not all recoverable from the private repository
- Project preference: keep validation concise and understandable

Optional details that may be recorded during P-01 preflight include the destination’s displayed name, encryption status, free capacity, and most recent successful backup time. No new backup product, destination, or cloud service is currently proposed.

### 17.2 Program management

- Desired completion order if it differs from this roadmap
- Deadlines or periods during which risky operations should be avoided
- Preferred review cadence within a project
- Whether each project must complete Git publication before the next workspace begins
- Circumstances under which a network recovery test should be required

### 17.3 Semantic and application preferences

- Preferred format for the semantic contract and shared fixtures
- Desired compatibility guarantees for application exports and APIs
- Whether the private Draft Runner may be modified during P-04
- Whether application packaging and builders belong within P-04
- Whether shared semantics should use common runtime code or independent implementations verified by common fixtures

### 17.4 Workbook operations

- Availability of Microsoft Excel during P-05
- Preferred workbook backup and rollback method
- Preferred operator for approved workbook edits
- Owner dispositions for ambiguous records
- Desired treatment of current-generation topic placeholders

### 17.5 Documentation preferences

- Desired degree of detail in root versus component documentation
- Preference for self-contained repetition versus central references
- Whether a separate current owner-decision register is desirable
- Whether this roadmap should remain active after all projects complete

## 18. Immediate Next Planning Step

P-01 and P-02 remain closed. P-03 is ceased and both accepted workspaces have completed verified archival placement; no canonical integration occurred. No further P-03 development or testing is planned.

P-04 is owner-accepted and closed as `COMPLETE WITH LIMITATIONS`, as recorded in Section 11. P-05 is owner-accepted and `CLOSED WITH LIMITATIONS` after the five-unit assessment, as recorded in Section 12. No repairs were made, and corpus-wide reconciliation was not performed. No further work on either project is authorized.

P-06 is owner-accepted and closed as `COMPLETE WITH LIMITATIONS`, following the 14-document assessment and five wording-only repairs recorded in Section 13. All six projects now have recorded terminal dispositions; their limitations remain in force. No further program assessment or implementation is authorized by this roadmap.

No operational next step is initiated by this closure. Formal GPT-5.6 closeout and GPT-6 activation remain separate owner decisions subject to their existing conditions. Any later documentation maintenance must have its own applicable authorization and reflect established facts; it does not automatically reopen P-06.

The earlier September 25, 2026 planning update recommended P-06 before formal GPT-5.6 closeout but did not itself initiate or authorize the project. P-06 subsequently proceeded under separate assessment, repair, and closure authorizations. Earlier closeout records retain their historical sequencing statements; the additive P-06 sequencing addendum in the active `GC GPT 5.6 CLOSEOUT - 2026-09-22` workspace remains the referenced planning record. This closure grants no Git, backup, workbook, transcript, index, exporter, or browser authority.

## 19. Plan Maintenance

This file may record high-level program status and accepted sequencing decisions. It should not become a substitute for project charters, terminal reports, component changelogs, or canonical methodology.

Substantive revisions should:

1. Preserve the nonauthorization statement.
2. Record the reason for the change.
3. Avoid presenting provisional decisions as completed facts.
4. Preserve completed project history rather than rewriting it.
5. Keep project names, statuses, dependencies, and canonical destinations synchronized with accepted dispositions.

## 20. Revision Record

| Date | Revision |
|---|---|
| 2026-09-01 | Initial master roadmap created for the six planned bounded projects; GC NLP expressly excluded. |
| 2026-09-02 | Owner accepted the roadmap and simplified P-01 to a sampled validation of the existing SanDisk Time Machine backup arrangement. |
| 2026-09-16 | Preserved owner-confirmed P-01/P-02 closure; recorded P-03 cessation and verified accession of both workspaces with no canonical integration; re-scoped later dependencies to the existing index; proposed a bounded assessment-first P-04 charter. |
| 2026-09-16 | Recorded owner-accepted P-04 closure as `COMPLETE WITH LIMITATIONS`, the six-file wording-only repairs, and source-comparison/read-only validation limitations; preserved the original proposal as historical context and prior project dispositions. No P-05 initiation or Git operations. |
| 2026-09-17 | Recorded owner-accepted P-05 closure with limitations after the five-unit read-only assessment and intentional experimental-topic clarification. No repairs or corpus-wide reconciliation were performed; preserved original planning scope as historical context. Transcripts, workbooks, and index unchanged; no Git operations or P-06 initiation. |
| 2026-09-25 | Recorded the owner-authorized planning update recommending P-06 before formal GPT-5.6 closeout, independently of GPT-6 availability. P-06 remains planned and not initiated; future generation-specific changes receive focused documentation updates. Earlier closeout records are preserved with an additive sequencing record; no operational or implementation authority is granted. |
| 2026-09-25 | Recorded owner-accepted P-06 closure as `COMPLETE WITH LIMITATIONS — OWNER-ACCEPTED AND CLOSED` after the bounded 14-document assessment and five wording-only replacements across four active documents. Recorded exact-text and checksum validation, preserved prior dispositions and original planning scope, and synchronized current status and dependencies. Only `PLANS.md` changed for closure; no Git operations, formal GPT-5.6 closeout, or GPT-6 activation. |
