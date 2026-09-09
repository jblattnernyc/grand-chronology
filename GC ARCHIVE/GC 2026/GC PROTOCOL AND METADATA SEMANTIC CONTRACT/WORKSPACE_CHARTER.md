# P-02 — Protocol and Metadata Semantic Contract

**Status: OWNER-ACCEPTED CHARTER — GATE 1 RECORDED**

**Owner:** John Blattner  
**Gate 0 acceptance:** September 3, 2026, without revision  
**Gate 1 recording date:** September 7, 2026  
**Project:** P-02 — Protocol and Metadata Semantic Contract

## 1. Identity, purpose, and present authority

The exact Active GC Project Workspace is:

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC PROTOCOL AND METADATA SEMANTIC CONTRACT`

This finite workspace records the accepted P-02 charter and owner decisions. The present Gate 1 authorization permits creation of this ordinary directory and exactly two regular files: `WORKSPACE_CHARTER.md` and `DECISION_REGISTER.md`. It permits the bounded read-only pre-creation and post-creation checks specified by the owner. No other file or subdirectory is authorized.

This charter faithfully records the accepted Gate 0 substance supplied in the owner's Gate 1 authorization. It is not a completed semantic contract, a component assessment, an implementation design, or a new policy adoption. Descriptions of later work establish expected scope and acceptance conditions; they do not authorize that work.

**Gate 1 does not authorize Gate 2, Gate 3, fixture development, implementation, canonical integration, archival accession, filesystem flags or other filesystem protection, Git publication, or P-03 or any later project.**

## 2. Authority and policy hierarchy

Apply authority in this order:

1. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC_GUIDELINES.md`
2. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/AGENTS.md`
3. Applicable nested `AGENTS.md`
4. Component documentation
5. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/PLANS.md`
6. The exact owner Gate 1 authorization, including the subsequent authorization substituting the updated HEAD baseline while retaining all other requirements and prohibitions.

The repository-owned skill at `/Users/john-blattner/Documents/GRAND CHRONOLOGY/skills/grand-chronology/SKILL.md` supplies routing and safeguards without superseding the governing documents. The skill was read completely before other repository work; the three expressly required governing documents were then read completely. No component documentation or source was inspected.

The roadmap is nonauthorizing. Its pre-execution P-01 language does not reopen P-01. Its lifecycle labels describe Gate 2 as workspace preflight and Gate 3 as assessment and design; the present authorization also expressly excludes Gate 2 assessment and Gate 3 design. Both later gates remain unauthorized. Gate 1 records this terminology difference without changing the roadmap or deciding a new lifecycle policy.

Neither charter acceptance, a roadmap entry, an archived decision, nor an earlier lifecycle stage supplies operational authority. No unresolved governing-document conflict preventing this bounded recording operation was identified.

## 3. Evidence provenance and baseline

### Owner-provided P-01 baseline

The owner reports that P-01 Time Machine Backup Validation is fully closed and owner accepted. Its record was accessioned at:

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC TIME MACHINE BACKUP VALIDATION`

The owner reports that the accessioned record is protected with the macOS user-immutable flag and was published in commit `236c649d13ce1338ed6231ffce8a0d14ace7c6be`.

P-01 provided sampled confidence. It did not prove every backup, every file, every historical snapshot, every macOS metadata property, complete-system restoration, geographic redundancy, or immunity from physical drive failure. These limitations carry forward without reopening P-01.

These statements are owner-provided evidence. P-01, its accessioned record, filesystem protection, publication history, and Time Machine were not independently inspected during Gate 1.

### Independently observed Gate 1 facts

The first pre-creation attempt observed HEAD `790d3d2f88472a4592bd777df69f6a9b438477b9`, differing from the original required baseline `236c649d13ce1338ed6231ffce8a0d14ace7c6be`, and stopped without creating or modifying anything. The owner subsequently authorized the same bounded operation with `790d3d2f88472a4592bd777df69f6a9b438477b9` as the updated baseline and all other requirements unchanged. This procedural authorization is not an additional semantic owner decision.

Repeated pre-creation checks on September 7, 2026, established:

| Check | Independent observation |
|---|---|
| Git top level | `/Users/john-blattner/Documents/GRAND CHRONOLOGY` |
| Branch | `main` |
| HEAD | `790d3d2f88472a4592bd777df69f6a9b438477b9` |
| Local branch display | `## main...origin/main` |
| Working tree | Clean; no staged, unstaged, or reported untracked changes |
| Proposed workspace | Absent, including any symbolic-link entry |
| Sibling-name collision | No exact or case-insensitive collision |
| Lexical path | Direct child of the exact repository root |
| Root and proposed parent | Ordinary directory, not a symbolic link; physical root matches the stated path |

Git was inspected with optional locking disabled. No network contact or remote refresh occurred; the branch display reflects local information only. These checks do not establish a current backup or complete recovery capability.

## 4. Problem statement, preservation purpose, and objective

The Runner, Verifier, SQLite index, MCP server, workbooks, and human procedures use overlapping concepts. Without an explicit semantic contract, each can remain internally consistent while interpreting protocol validity, classification, metadata completeness, timestamp status, source precedence, or historical applicability differently. This is the accepted problem framing, not a finding from a Gate 1 component assessment.

The preservation purpose is to retain a traceable account of the meanings, evidence boundaries, and owner decisions that will guide consistent interpretation of immutable research records. The project must preserve historical conventions and uncertainty rather than revise preserved records to make downstream representations agree.

The objective is to define an authoritative, historically aware, conceptual and testable contract for Grand Chronology metadata and protocol interpretation, without rewriting preserved transcripts or allowing an application to determine owner-controlled archival status.

## 5. Included future P-02 scope

Subject to separate authorization for each later stage, P-02 is expected to document central terminology and metadata meanings; field-level source precedence; classification distinctions; current and historical timestamp applicability; provenance and missing-value rules; typed outcomes; Local Ollama exceptions; and a versioned, testable projection of the human-readable contract.

Later authorized work should map implications for the Runner, Verifier, index, and MCP server before implementation. It should develop a shared synthetic validation basis and propose exact canonical integration targets. No component behavior is assessed or changed by this Gate 1 record.

## 6. Explicit exclusions

Gate 1 excludes substantive semantic assessment or design; fixture development; machine-readable specification development; implementation; canonical integration; and all later projects. It excludes component documentation or source inspection under `GC APPS` or `GC TEXT FILES/GC INDEX`, transcript-corpus inspection, workbook inspection or editing, SQLite access or rebuilding, and P-01 or Time Machine inspection or operation.

No change is permitted to `GC_GUIDELINES.md`, root or nested `AGENTS.md`, `PLANS.md`, `USER_GUIDE.md`, the repository-owned skill, `GC APPS`, `GC TEXT FILES`, `GC ARCHIVE`, or `GC PUBLIC EDITION`. Existing transcripts and tracked archive records remain immutable; no modification, movement, renaming, deletion, unlocking, normalization, or replacement is permitted.

No application, GUI, Makefile target, test suite, build, packaging command, browser, exporter, network operation, or recovery test is authorized. No nested repository, local `.gitignore`, cache, temporary file, backup file, lock file, report, fixture, manifest, checksum file, or additional subdirectory may be created. The workspace remains unstaged and uncommitted at its active development path. Git staging, committing, pushing, tagging, branching, amending, rebasing, fetching, pulling, or modification of configuration, remotes, hooks, index, or history is prohibited. Accession and filesystem protection are excluded.

For future P-02 work, transcript rewriting, automatic owner disposition, and implementation of P-03 or later projects remain outside the accepted conceptual-contract scope. GC NLP source modification is excluded from the program. Any later inspection or integration requires its own exact authorization.

## 7. Required semantic distinctions

The later contract must preserve each of the following as a separate concept or judgment:

- Archival authenticity
- Export fidelity
- Session intent
- Protocol conformance
- Prompt #35 metadata completeness
- Timestamp convention
- Timestamp consistency
- Official, extra-chat, draft, and protocol-error classification
- Owner disposition
- Workbook completeness
- SQLite indexing status
- Verifier advisory status
- Factual or scholarly reliability

No single aggregate result establishes all of these dimensions. A structurally conforming artifact does not by itself establish export fidelity, completed archival workflow, or scholarly reliability.

## 8. Source boundaries and proposed field-level precedence

The following accepted principles constrain the later contract; this section does not supply a completed precedence matrix.

1. There is no single global precedence chain; precedence is field- and question-specific.
2. The visible source conversation and direct human comparison govern export-fidelity findings.
3. Immutable transcript bytes establish what the preserved artifact contains.
4. Prompt #35 is the source of session-declared identity and timestamp metadata.
5. An exporter header is independent export-source evidence.
6. A valid Prompt #35 Conversation ID is the session-declared identifier.
7. An unambiguous exporter-header UUID may provide a provenance-labeled index value only when the Prompt #35 field is genuinely absent.
8. A present but blank, placeholder, malformed, duplicated, or misplaced Prompt #35 field must not be concealed by header fallback.
9. Conflicting directly observed values must be retained separately and marked discrepant.
10. The exact workflow-emitted filename is authoritative only for the filename.
11. Workbooks and SQLite are downstream records and do not supersede transcript evidence.
12. Filesystem location is an observed placement, not conclusive owner disposition.
13. Verifier results remain optional and advisory.
14. Owner disposition governs archival action where judgment or ambiguity remains.

These principles do not authorize retrieving a conversation identifier, normalizing an identifier or filename, inspecting a source conversation, changing a downstream record, or placing a transcript.

## 9. Missing-value states and outcome concepts

Preserve the following distinct states in later specification work:

| Required missing-value or applicability state |
|---|
| `PRESENT_VALID` |
| `PRESENT_MALFORMED` |
| `PRESENT_PLACEHOLDER` |
| `PRESENT_BLANK` |
| `ABSENT` |
| `UNPARSEABLE` |
| `NOT_APPLICABLE` |
| `HISTORICALLY_NOT_REQUIRED` |
| `SOURCE_UNAVAILABLE` |
| `NOT_EVALUATED` |

Preserve binary predicates for exact checks, categorical semantic results, and the outcome concepts `ERROR`, `WARNING`, `INFORMATIONAL`, `DISCREPANCY`, `OWNER_DECISION_REQUIRED`, and `NOT_EVALUATED`.

`DISCREPANCY` is an orthogonal source-relationship state rather than merely a severity. Existing Verifier `PASS`/`FAIL` remains a component-specific advisory aggregate, not the universal semantic vocabulary. Detailed mappings and representations remain later-gate work.

## 10. Historical applicability and Local Ollama

The accepted dual historical/current model requires two separate evaluations:

1. Evaluate a record under the convention applicable to that record.
2. Separately compare it with the current convention.
3. Do not retroactively invalidate, rewrite, or “upgrade” an immutable historical record because a later field or format did not previously apply.

Local Ollama must be represented through explicit current `SESSION PROFILE: LOCAL_OLLAMA`; historically inferred Local Ollama identity supported by unambiguous runtime metadata; `NOT_APPLICABLE` treatment for ChatGPT Conversation ID; and the permitted title exception without waiving other applicable metadata. Provenance must show whether the profile was explicit or historically inferred.

Historical exceptions and applicability require explicit states and versioned rules rather than empty strings, generic N/A values, or component-specific improvisation. Gate 1 does not establish additional exception dates or parsing rules.

## 11. Accepted deliverables and consolidation

Later P-02 gates are expected to produce the following accepted deliverable set. Only the charter and decision register are created in Gate 1.

| Deliverable | Accepted purpose and timing |
|---|---|
| `WORKSPACE_CHARTER.md` | Accepted charter recorded in Gate 1 |
| `SEMANTIC_CONTRACT.md` | Consolidated glossary, data dictionary, source-precedence matrix, classification model, timestamp-applicability model, and provenance/missing-value rules |
| `DECISION_REGISTER.md` | Ten accepted owner decisions recorded in Gate 1 |
| Versioned machine-readable semantic specification | Testable projection developed under later authority |
| Synthetic fixture corpus | Shared synthetic evidence developed under later authority |
| Expected-results matrix | Explicit expected outcomes for the later corpus |
| `CANONICAL_INTEGRATION_PROPOSAL.md` | Exact proposed destinations and changes for separate approval |
| `TERMINAL_REPORT.md` | Outcome, limitations, validation, preservation purpose, and continuing-source disposition at closeout |
| Expected accession inventory and checksum manifest | Generated only at closeout, not during Gate 1 |

The human-readable contract and structured tables are normative. The machine-readable specification is a testable projection unless a later owner decision expressly changes that relationship. Consolidate related content unless later scale clearly justifies separation; avoid ceremonial duplication.

The eventual canonical location of shared fixtures remains a later integration decision. The accepted candidate is a tracked, repository-wide, nonarchive location such as `/Users/john-blattner/Documents/GRAND CHRONOLOGY/tests/semantic_contract/`. That path is not created during Gate 1.

## 12. Accepted design principles and owner decisions

Preserve additive, versioned evolution and established fields and interfaces where practical. Use field-level provenance, retain observed disagreement, and avoid silently merging sources, normalizing evidence, or fabricating certainty. Separate deterministic application findings and candidate classifications from owner judgment and archival disposition. Keep shared synthetic evidence coherent through component adapters without deciding a shared runtime implementation in Gate 1.

The ten decisions accepted by John Blattner on September 3, 2026, without revision are recorded in [DECISION_REGISTER.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC PROTOCOL AND METADATA SEMANTIC CONTRACT/DECISION_REGISTER.md>). They address format, outcomes, compatibility, fixture ownership, historical exceptions, provenance, owner authority, methodology change, consolidation, and loss risk. This charter adds no owner decision.

A change requires owner approval and synchronized canonical documentation when it changes the official protocol, Prompt #35 requirements or ordering, timestamp requirements, classification definitions, historical exceptions, source authority, owner authority, transcript immutability, required workflow, or exporter-preservation policy.

## 13. Risks, mitigations, and P-01 limitation carry-forward

| Risk | Accepted control or implication |
|---|---|
| Different components assign different meanings to shared terms | Develop an explicit contract and later shared synthetic expected results before implementation |
| Downstream convenience conceals missing or conflicting evidence | Preserve field-level provenance, distinct missing-value states, and separately observed conflicting values |
| Current rules are applied retroactively | Evaluate historical applicability separately from current-standard comparison; preserve immutable records |
| Advisory application output becomes archival authority | Retain owner disposition and distinguish Verifier status from other judgments |
| Contract and machine-readable projection diverge | Keep prose and structured normative tables interpretively authoritative and validate the projection in later gates |
| Scope expands through charter acceptance | Require separate exact authorization for every later operational stage and canonical target |
| Active workspace material is lost | Use the existing Time Machine arrangement and bounded project phases while carrying all P-01 limitations forward |

Git does not protect this untracked active workspace. The existing Time Machine arrangement and accepted sampled P-01 confidence do not establish complete recoverability, current backup coverage of newly created files, recovery of every metadata property, complete-system restoration, geographic redundancy, or protection against physical drive failure. Loss between backups remains possible. Later rollback assumptions must remain bounded by those limitations and any separately authorized evidence; P-01 is not reopened. Gate 1 neither operates Time Machine nor creates a backup or rollback copy.

## 14. Later validation and synthetic-fixture strategy

Under later authorization, use one tracked, repository-wide, nonarchive synthetic corpus with component adapters and an expected-results matrix. Coverage should include normal, historical, malformed, ambiguous, and exception cases; the accepted missing-value states and outcome concepts; source conflicts and restricted header fallback; the dual historical/current model; and explicit and historically inferred Local Ollama cases.

Validate that the machine-readable projection agrees with the normative human-readable contract and tables. Map Runner, index, Verifier, and MCP implications before implementation. Preserve component responsibilities and backward compatibility where practical. Synthetic cases must support deterministic findings without fabricating archival evidence or authorizing changes to preserved records. Detailed cases, schema, adapters, and execution procedures remain later-gate work.

Gate 1 validation is limited to read-only repository/path checks and verification of the two saved records. No fixture, test suite, application, Makefile target, build, or packaging command is run.

## 15. Anticipated canonical destinations

Potential continuing destinations are canonical methodology and approved application/index specifications, with exact files to be identified in `CANONICAL_INTEGRATION_PROPOSAL.md` under later authority. Relevant existing roots are the repository's canonical documentation, `GC APPS/GC RUNNER`, `GC APPS/GC VERIFIER`, `GC APPS/GC MCP SERVER`, and `GC TEXT FILES/GC INDEX`. Naming these roots grants no inspection or modification authority and does not incorporate P-03 or P-04 implementation into P-02.

A shared fixture destination such as `tests/semantic_contract/` is a candidate requiring later canonical-integration approval. No exact permanent contract or machine-readable specification path is newly adopted here. Accepted continuing material must receive a separately authorized canonical active destination before archival accession; the archived workspace must not become active maintenance source.

The anticipated historical destination is `GC ARCHIVE/GC YYYY/GC PROTOCOL AND METADATA SEMANTIC CONTRACT`, where `YYYY` is the actual closeout and accession year. The exact destination, movement, owner acceptance, and collision checks require later separate authority.

## 16. Separate authorization and stop conditions

Workspace creation, later assessment, design, fixture development, implementation, canonical integration, closeout, accession, filesystem protection, Git publication, and recovery validation are distinct stages. Authority for one does not authorize another. This exact Gate 1 authorization is the complete operational authority for the present task.

Before creation, stop for any mismatch or uncertainty in repository identity, branch, authorized HEAD, or clean working-tree baseline; an existing workspace; an exact or case-only collision; a symbolic link or path ambiguity; an unresolved governing-document conflict; or any requirement to act outside the authorized scope.

During later authorized stages, preserve the same source and authority boundaries. Stop for unresolved policy ambiguity, unsupported evidence reconciliation, required expansion into excluded work, or a proposed change that requires an ungranted owner decision. Accession must additionally stop for source/destination ambiguity, collisions, symbolic links, ineligible artifacts, or an inventory mismatch under the canonical accession rules.

## 17. Acceptance criteria

Gate 1 is complete only when the exact ordinary workspace contains exactly the two authorized nonempty regular files, the charter bears the required status, and the register contains ODR-01 through ODR-10 with their accepted rules and required fields. Read-only verification must confirm no nested repository, symbolic link, or unexpected workspace artifact; no staged or committed addition; unchanged HEAD; and final Git status limited to the expected workspace addition or existing-policy exclusion. No operation outside this authorization may be performed.

Later P-02 acceptance requires documented central meanings and authority; separate historical and current requirements; precedence without fabricated or normalized missing metadata; classification preserving owner authority and transcript immutability; optional advisory Verifier results; synthetic coverage of normal, historical, malformed, ambiguous, and exception cases; mapped component implications before implementation; and owner acceptance of policy-level decisions before canonical integration. The consolidated deliverables and testable projection must remain consistent with those conditions.

## 18. Terminal disposition and preservation

Gate 1 completion is not terminal completion of P-02. At later authorized closeout, record an explicit disposition such as `COMPLETE`, `COMPLETE WITH LIMITATIONS`, `CEASED`, `FAILED`, `SUPERSEDED`, or `ABANDONED`, with attempted work, completed and deferred work, outcomes, limitations, validation results, preservation purpose, owner disposition, and any continuing active-source location.

Prepare the expected accession inventory and checksum manifest only at closeout. Confirm accepted continuing material has its separately approved active destination; exclude credentials, dependencies, caches, bytecode, application bundles, disk images, disposable builds, temporary files, and symbolic links. Obtain owner acceptance and separate accession authority before moving the complete accepted folder once into the actual accession-year directory and verifying it. It becomes immutable historical evidence immediately after verified placement. Filesystem flags and Git publication remain separately authorized operations. No such closeout or accession operation is performed by Gate 1.
