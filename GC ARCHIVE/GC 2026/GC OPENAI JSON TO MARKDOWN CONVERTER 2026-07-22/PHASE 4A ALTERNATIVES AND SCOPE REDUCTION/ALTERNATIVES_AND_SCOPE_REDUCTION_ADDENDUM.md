# Phase 4A Alternatives and Scope-Reduction Addendum

**Date:** July 22, 2026  
**Status:** `PROPOSED_NOT_AUTHORIZED`  
**Decision class:** additive refinement of proposed Phase 5 scope  
**Completed evidence affected:** none

## Executive Decision

Available ChatGPT export and JSON-to-Markdown tools demonstrate that readable conversion, active-branch reconstruction, asset copying, and searchable Markdown archives are established software capabilities. None of the reviewed tools establishes the complete Grand Chronology acceptance chain: official-source identity, exact conversation selection, fail-closed visible-branch conversion, strict citation disposition, authoritative asset packaging, source-to-destination checksums, atomic evidence-unit creation, independent Grand Chronology protocol verification, human review, and explicit archive authorization.

Grand Chronology therefore should not adopt an external converter as its archival authority. It also should not build a large new general-purpose conversion application.

The recommended decision is:

1. Preserve the official OpenAI ZIP and checksum as the authoritative source package.
2. Retain a copy of the validated Phase 3 converter as the proposed production conversion engine.
3. Create only a thin, local command-line **Grand Chronology OpenAI Export Stager** around that engine.
4. Exclude GUI development, browser automation, OpenAI authentication, external service integration, database ownership, archive placement, spreadsheet writing, automatic topic judgment, and factual review from the initial implementation.
5. Preserve every Phase 4 fidelity, provenance, status, review, and authorization gate.
6. Require a separate owner decision before methodology replacement and a still later authorization before a live pilot.

This is a scope reduction, not a control reduction.

## Purpose of the Addendum

The completed Phase 4 package recommends a production-owned Stager and identifies optional Runner and Verifier changes. After Phase 4, a documentation review examined current export extensions, local browser converters, open-source official-export converters, and internal-backend download tools. That review supplied new decision-relevant evidence about what is commercially or publicly available and which capabilities have become routine.

Silently rewriting the completed Phase 4 report would weaken traceability. This addendum therefore preserves the original decision record and documents the later refinement separately.

“Phase 4A” is an administrative label for this additive decision record. It is not a new canonical Grand Chronology methodology phase.

## Terminology

### Official OpenAI export

The ZIP obtained through OpenAI's documented data-export process is the official source package. It contains chat history and other account data and may contain one or more conversation JSON shards and associated files.

### Grand Chronology converter

The validated converter in the completed Phase 1–3 evidence is Grand Chronology project software that consumes official OpenAI export data. It is not an OpenAI-published or OpenAI-certified Markdown converter.

### Markdown derivative

Markdown is a human-readable derivative. It is not the preservation master and does not independently prove its source, branch, citation, or asset fidelity.

### Stager

The proposed Stager is a local orchestration, safety, packaging, and evidence component. It is not a second conversion engine and must not become an archive writer.

### Authority hierarchy

The authority hierarchy remains:

1. The unmodified official OpenAI ZIP is the package preservation master.
2. The exact official conversation JSON record and its active visible branch are the visible-content authority.
3. Manifests, inventories, and checksums are provenance and integrity evidence.
4. Markdown and copied sidecars are reproducible derivatives.
5. Superpower and other browser-export outputs are historical, diagnostic, or comparison evidence only.

## Review Method and Limits

The alternatives assessment was a documentation and source review. It used official product documentation, public repositories, published source files, and public extension listings reviewed before Phase 4A authorization.

No third-party converter was installed or executed against an official Grand Chronology export. No official export, transcript, spreadsheet, database, authentication token, or other private Grand Chronology data was uploaded or transmitted. Accordingly:

- documented capabilities are treated as vendor or maintainer claims unless directly apparent in published source;
- undocumented behavior is not assumed to exist or to be absent;
- no comparative performance or fidelity score is claimed;
- no external tool is rejected as generally defective; and
- the decision concerns fitness for the Grand Chronology archival authority role, not fitness for personal backup or knowledge management.

An empirical third-party bake-off is unnecessary before the reduced Phase 5 decision because the validated Phase 3 engine already satisfies the project-specific conversion evidence requirement. A later isolated comparison may be authorized if the owner considers replacement or code incorporation.

## Alternatives Reviewed

### 1. Official OpenAI data export

OpenAI provides the authoritative ZIP acquisition mechanism. It does not provide the documented Grand Chronology Markdown, package, status, Verifier, review, or authorization workflow.

**Use:** preservation master and authoritative input.  
**Disposition:** mandatory source; not a converter replacement.

### 2. `difegam/chatgpt-to-markdown`

The project documents direct ZIP input, sharded conversation parsing, Pydantic validation, `current_node`-to-root linearization, asset-pointer resolution, media copying, SHA-256 media deduplication, and broken-link or missing-asset reporting.

Its documentation also states that malformed entries may be skipped, missing files and resolution failures are warnings, and validation errors do not necessarily fail conversion. The project describes itself as under active development and advises retention of the original ZIP as the source of truth. Citation-quarantine semantics, exact Grand Chronology package provenance, and the Grand Chronology protocol are not established by its public documentation.

**Use:** strongest reviewed general-purpose official-export archive comparator.  
**Disposition:** do not adopt as authority; consider only as a nonauthoritative comparison renderer if separately authorized.

### 3. `slyubarskiy/chatgpt-conversation-extractor`

The project documents backward active-path traversal, metadata extraction, citations and URL handling, content-type handlers, schema-evolution logging, and high-volume conversion.

Its documentation expressly states that it is not designed for complete conversation-data preservation, edit-history analysis, multimodal extraction, or forensic reconstruction.

**Use:** useful reference for bulk parsing, schema observability, and citation presentation.  
**Disposition:** not suitable as the Grand Chronology preservation authority.

### 4. `daugaard47/ChatGPT_Conversations_To_Markdown`

The project documents direct handling of the full export ZIP, current sharded layouts, image and audio copying, DALL-E organization, Markdown media embedding, and Obsidian-oriented output.

Its public workflow prioritizes readable personal knowledge archives. Web images may remain remote or fall back to remote URLs, and the reviewed documentation does not establish strict citation quarantine, evidence-unit checksums, atomic no-overwrite status, or Grand Chronology review and authorization records.

**Use:** capable personal archive and multimodal presentation reference.  
**Disposition:** not the Grand Chronology authority.

### 5. Exact-ID internal-backend exporters

Reviewed tools can fetch one conversation by URL ID or bulk-download conversations and attachments through undocumented ChatGPT backend endpoints.

These tools require active session credentials or bearer tokens, depend on internal endpoints, and do not use the official ZIP as their sole preservation authority. One reviewed exact-ID exporter expressly documents that its timestamp sorting is not branch-aware and that it does not download attachments.

**Use:** convenience export and backup outside the Grand Chronology authority chain.  
**Disposition:** exclude from the official workflow.

### 6. Simple JSON-to-Markdown scripts

Small scripts are inspectable and may be sufficient for plain personal reading. Published source reviewed in this assessment includes an implementation that starts at the root and recursively visits every child, which can combine mutually exclusive regenerated or edited branches.

**Use:** educational examples or low-stakes text conversion.  
**Disposition:** insufficient for active-branch archival derivation.

### 7. Reviewed browser extension

The reviewed browser extension offers selective export, Markdown, JSON, citations, Canvas, reasoning blocks, and rich formatting. Its convenience is not disputed.

They depend on current browser, page, or internal service behavior; may permit selective omission; and do not establish the retained official ZIP as the sole source authority. This preserves the same methodological class of concern that motivated replacement of Superpower.

**Use:** personal convenience or isolated historical comparison.  
**Disposition:** exclude from the operational Grand Chronology export foundation.

### 8. Reviewed local browser-based ZIP converter

The reviewed browser-based service states that parsing occurs locally in the browser and that no content is uploaded. It provides low-friction selection and Markdown downloads and documents image placeholders rather than authoritative sidecar retention.

Even when processing is local, the application code and behavior can change between visits unless a specific version is captured and audited.

**Use:** personal reading or migration.  
**Disposition:** not the Grand Chronology authority.

## Capability Decision

| Capability | Public availability | Grand Chronology decision |
|---|---|---|
| Official ZIP acquisition | Available from OpenAI | Use as authoritative source |
| General Markdown rendering | Widely available | Do not rebuild as a separate general product |
| Active-branch traversal | Available in some tools | Retain validated Phase 3 implementation |
| Exact conversation-ID selection | Available in some tools | Retain and productionize fail-closed Phase 3 behavior |
| Citation presentation | Available in some tools | Retain stricter six-category quarantine contract |
| Asset copying | Available in some tools | Retain same-export authority, signature, checksum, and decoder gates |
| SHA-256 media deduplication | Available in some tools | Optional; evidence identity is mandatory, deduplication is not |
| Searchable personal archive | Widely available | Out of scope |
| Source-to-derivative evidence unit | Not established by reviewed tools | Implement in Stager |
| READY / QUARANTINE / REFUSED | Not established by reviewed tools | Implement unchanged |
| Grand Chronology Verifier result | Project-specific | Preserve as independent judgment |
| Human review and authorization record | Project-specific | Implement preparation; retain human authority |
| Archive and spreadsheet write | Technically automatable | Exclude from Phase 5 |

## Why the Validated Phase 3 Engine Remains Preferred

Phase 3 supplies project-specific empirical evidence that public documentation does not:

- 4,901 exact visible-content census round trips;
- stable Markdown across retained conversations;
- zero classification regressions across two official exports;
- 252 July 21 citation-quarantined conversations;
- 653 present visible assets with matching declared and detected media types;
- two correctly identified missing authoritative assets;
- deterministic and atomic package behavior;
- 32 passing automated tests; and
- passing package and preservation gates.

Replacing the conversion engine would require repeating the cross-export census, exact round-trip tests, citation-category tests, asset tests, schema comparison, and package validation. No reviewed product offers enough established benefit to justify discarding the validated core.

External projects remain useful design references. They are not proposed runtime dependencies, source authorities, or substitutes for Grand Chronology acceptance evidence.

## Reduced Phase 5 Architecture

```mermaid
flowchart LR
    Z["Official OpenAI ZIP<br/>preservation master"] --> S["Thin local Stager<br/>inspect, convert, package, validate"]
    S --> V["Existing Verifier semantics<br/>independent protocol result"]
    V --> H["Human review<br/>identity, metadata, classification"]
    H --> R["Separate authorization request"]
    R -. "not authorized in Phase 5" .-> A["GC TEXT FILES and spreadsheet"]
```

### Production component

Create one new production-owned application directory:

`GC APPS/GC OPENAI EXPORT STAGER`

Use one separate implementation-evidence and test root:

`GC ARCHIVE/GC 2026/GC OPENAI JSON TO MARKDOWN CONVERTER 2026-07-22/PHASE 5 STAGING AND VALIDATION`

The initial component should be a command-line utility with deterministic exit codes and machine-readable records. A GUI is not authorized or required.

### Proposed minimal command surface

```text
gc_openai_export_stager inspect --source-zip ZIP --conversation-id ID --record NEW.json
gc_openai_export_stager stage --source-zip ZIP --conversation-id ID --package-dir NEW_DIR
gc_openai_export_stager verify --package-dir DIR --record NEW.json
gc_openai_export_stager prepare-review --package-dir DIR --record NEW.json
```

The exact spelling may change during implementation design, but the ownership boundary may not.

### `inspect`

- identify and hash the official ZIP;
- perform a complete ZIP integrity test;
- safely extract only into Stager-created read-only working evidence inside the authorized staging root;
- record the extraction tool, version, recipe, pre-extraction ZIP hash, post-operation ZIP hash, and full export-member inventory;
- identify the relevant conversation shard and referenced assets within that complete inventory;
- find exactly one requested conversation ID;
- record shard and canonical conversation identity;
- profile the schema;
- refuse absent, duplicate, unsafe, or unvalidated identity conditions; and
- write only a new inspection record in the authorized staging root.

### `stage`

- invoke the copied and governed Phase 3 conversion engine;
- reconstruct the active visible branch;
- preserve the six citation categories;
- resolve assets only within the same official export;
- run signature, checksum, and bounded decoder validation;
- create Markdown, manifest, asset sidecars, and validation records;
- classify the attempt as `READY`, `QUARANTINE`, or `REFUSED`;
- refuse existing destinations;
- prevent partial packages through atomic publication; and
- keep `authorized_for_gc_text_files: false`.

### `verify`

- validate package checksums and inventory;
- obtain an independent Verifier result through a read-only handoff or Stager-owned adapter to existing Verifier analysis semantics;
- preserve converter and Verifier outcomes as separate fields;
- compare the Verifier source checksum with the manifest Markdown checksum; and
- make no change to Verifier source or PASS/FAIL semantics.

### `prepare-review`

- populate known evidence fields;
- identify incomplete human-review fields;
- block acceptance preparation when required fields are absent;
- prepare, but never approve, an authorization request; and
- perform no archive, spreadsheet, SQLite, or methodology write.

## Retained Mandatory Controls

The following Phase 4 controls remain mandatory and are not reduced:

1. Official ZIP checksum and integrity record.
2. Exact conversation-ID selection and duplicate refusal.
3. Canonical source JSON identity.
4. Active-branch and visible-content fidelity.
5. Exact Markdown round-trip validation.
6. All six citation-quarantine categories.
7. Same-export-only asset authority.
8. Asset source and destination checksums.
9. Signature and bounded full-decoder validation.
10. Schema-profile regression and unvalidated-schema refusal.
11. `READY`, `QUARANTINE`, and `REFUSED` as separate terminal dispositions.
12. No-overwrite and atomic-output behavior.
13. Protected-root and symlink-resolved path guards.
14. Immutable completed manifests and later additive relationships.
15. Independent Verifier result and source-hash comparison.
16. Current Prompt #35 timestamp review for new official candidates.
17. Human identity, transcript, filename, classification, and spreadsheet-value review.
18. Separate factual or scholarly review status.
19. Explicit transcript and spreadsheet authorization records.
20. Final preservation comparison before any pilot request.

The fifty tests in the completed Phase 4 Acceptance Test Plan remain the overall pre-pilot acceptance contract. Tests involving negative archive or spreadsheet authority may use safe replicas and refusal assertions; their presence does not authorize production write commands.

## Removed or Deferred Initial Ownership

The reduced Phase 5 should not:

- create a GUI;
- request an OpenAI export;
- accept or manage ChatGPT session cookies or bearer tokens;
- call undocumented ChatGPT backend endpoints;
- use a third-party cloud conversion service;
- create a searchable account-wide knowledge archive;
- modify the Runner;
- modify the Verifier;
- modify NLP or the MCP Server;
- modify `GC_GUIDELINES.md`;
- modify the root or application `AGENTS.md` files outside the new Stager directory;
- choose a topic folder automatically;
- write or edit a spreadsheet;
- write or rebuild SQLite;
- place or alter a file under `GC TEXT FILES`;
- disable or uninstall Superpower;
- perform factual or scholarly adjudication;
- commit, push, branch, or transmit project data externally; or
- conduct a live pilot.

These exclusions reduce implementation and regression risk. They do not waive any eventual adoption requirement. Methodology replacement, optional Runner or Verifier enhancements, Superpower operational disposition, and a live pilot require later explicit decisions.

## Third-Party Code and Dependency Decision

No reviewed converter is approved as a Phase 5 runtime dependency or code donor by this addendum.

Phase 5 may inspect licensing and dependency requirements during its authorized design work. Any proposed incorporation of external source must identify:

- repository and immutable revision;
- license and required notices;
- exact files or algorithms proposed for use;
- security and maintenance implications;
- validation effect;
- whether the incorporation changes the Phase 3 source identity; and
- a separate owner approval when material.

Decoder libraries required for bounded media validation must be version-pinned and recorded. Installation or acquisition authority must be stated in the eventual Phase 5 approval or handled through an already approved local environment. Runtime network access remains prohibited.

## Revised Sequence

### Phase 5A — authorization and baseline

- obtain the revised bounded authorization;
- read all governing and new-component instructions;
- establish a new preservation baseline;
- designate the new Stager source directory and test-only staging root; and
- identify available decoder and Verifier interfaces without modifying them.

### Phase 5B — thin Stager

- copy, do not move, the validated Phase 3 core;
- record copied-source checksums and production identity;
- implement the four bounded command responsibilities;
- add manifests, refusals, guards, deterministic exits, and documentation; and
- write only inside the new Stager directory and authorized test staging root.

### Phase 5C — dry-run acceptance

- run the applicable unit, integration, regression, decoder, path, atomicity, package, and Verifier-handoff tests;
- satisfy all fifty Phase 4 acceptance outcomes through implementation or safe-replica negative tests;
- produce a preservation comparison proving Phase 1–4A evidence and protected sources unchanged; and
- stop without methodology or operational adoption.

### Later methodology decision

After the application behavior and documentation pass, request a separate authorization to replace the Superpower-based instructions in `GC_GUIDELINES.md` and synchronize related guidance. Do not describe the Stager as operational before this decision.

### Later pilot decision

After methodology adoption is approved, request a distinct authorization naming one new, nondefective, strict-`READY`, Verifier-`PASS`, current-timestamp session, its intended final path, and its exact spreadsheet row. Verifier `PASS` establishes structural validity under current rules; it does not establish factual correctness.

## Decision Register

| ID | Decision | Status |
|---|---|---|
| P4A-D01 | Retain the official OpenAI ZIP and checksum as preservation master | PROPOSED_NOT_AUTHORIZED |
| P4A-D02 | Retain a copy of the validated Phase 3 converter as the production engine | PROPOSED_NOT_AUTHORIZED |
| P4A-D03 | Do not adopt an external converter as Grand Chronology authority | PROPOSED_NOT_AUTHORIZED |
| P4A-D04 | Build only a thin local command-line Stager in initial Phase 5 | PROPOSED_NOT_AUTHORIZED |
| P4A-D05 | Preserve every Phase 4 fidelity, provenance, status, and review gate | PROPOSED_NOT_AUTHORIZED |
| P4A-D06 | Make no Runner or Verifier source change in initial Phase 5 | PROPOSED_NOT_AUTHORIZED |
| P4A-D07 | Defer methodology replacement to a separate post-validation authorization | PROPOSED_NOT_AUTHORIZED |
| P4A-D08 | Exclude archive, spreadsheet, SQLite, and live-pilot writes | PROPOSED_NOT_AUTHORIZED |
| P4A-D09 | Do not incorporate external converter code without specific later review | PROPOSED_NOT_AUTHORIZED |
| P4A-D10 | Require a separate single-session pilot authorization after all gates | PROPOSED_NOT_AUTHORIZED |

## Phase 4 Decision Delta

This table records the relationship between every completed Phase 4 decision and the Phase 4A recommendation. It does not modify `decisions.json`.

| Phase 4 decision | Phase 4A treatment | Explanation |
|---|---|---|
| DEC-001 — adoption foundation | Retained | The validated converter remains technically qualified as the foundation, not for immediate production or archive use. |
| DEC-002 — authority hierarchy | Retained | Official ZIP, official conversation JSON, provenance records, derivative Markdown, and historical Superpower evidence retain their separate authority levels. |
| DEC-003 — citation quarantine | Retained | Every defined citation-quarantine category remains disqualifying for strict `READY`. |
| DEC-004 — no initial citation exception | Retained | No citation waiver or inferred URL is introduced. |
| DEC-005 — missing-asset refusal | Retained | Missing authoritative assets remain hard `REFUSED`, with refusal receipt only. |
| DEC-006 — decoder validation | Retained | Bounded full decoding remains mandatory in addition to signature and checksum checks. |
| DEC-007 — independent acceptance dimensions | Retained | Converter, citation, asset, Verifier, timestamp, metadata, factual-review, and authorization judgments remain separate. |
| DEC-008 — permanent evidence unit | Retained | The Stager must generate or link every required evidence component even though it does not own long-term archival placement. |
| DEC-009 — Stager architecture | Refined | The Stager remains mandatory. Initial Runner and Verifier source changes are deferred; exact ID and stable hash-bound Verifier handoff remain mandatory through the Stager and operating record. |
| DEC-010 — separately authorized writes | Retained | Phase 5 remains unable to write transcripts or spreadsheets. |
| DEC-011 — immutable existing records | Retained | No existing transcript may be edited, renamed, moved, overwritten, or deleted. |
| DEC-012 — Superpower operational disposition | Deferred action | The recommendation remains, but removal or profile changes are outside reduced Phase 5 and require a later operational decision. |
| DEC-013 — original Phase 5 request | Refined prospectively | The owner is now asked to consider the narrower authorization in `REVISED_PHASE5_AUTHORIZATION.md`; the completed original proposal remains unchanged as historical design evidence. |

## Phase 4 Acceptance-Test Retention Map

The reduced command surface does not remove any of the fifty completed Phase 4 acceptance outcomes.

| Test IDs | Control area | Phase 4A treatment |
|---|---|---|
| AT-001–AT-009 | Exact ID, source ZIP, extraction inventory, deterministic conversion, cross-export stability | Retain as automated Stager inspection and conversion tests |
| AT-010–AT-016 | Citation quarantine and labeled non-source annotations | Retain as automated category and rendering tests |
| AT-017–AT-027 | Asset authority, signature, decoder, resource limits, copies, and corruption | Retain as automated decoder and package tests |
| AT-028–AT-035 | Visible shapes, schema regression, content fidelity, no-overwrite, atomicity, protected paths, and symlinks | Retain as automated fail-closed and safe-replica tests |
| AT-036–AT-040 | Verifier result, byte identity, current and historical timestamp status | Retain through a Stager-owned read-only adapter or documented handoff to existing Verifier semantics; no Verifier source change is required |
| AT-041–AT-043 | Filename derivation, human topic classification, and review completeness | Retain as Stager-prepared evidence plus mandatory human fields; no automatic topic approval |
| AT-044–AT-045 | Archive and spreadsheet authorization | Retain as negative-authority assertions; no production write command |
| AT-046 | Complete evidence-unit inventory | Retain as a positive package-completeness and checksum test |
| AT-047–AT-048 | Failed-step reconciliation and additive correction | Retain as safe-replica tests; no production archive or spreadsheet command |
| AT-049–AT-050 | No-network operation and final preservation comparison | Retain as mandatory Phase 5 exit gates |

Any test that cannot be executed must be reported as `NOT_RUN_BLOCKING`, not silently removed or counted as passing. A live pilot request remains prohibited until every outcome has passed through an authorized implementation or safe-replica test.

## Phase 4 Requirements Retention

All fifty requirements in the completed Phase 4 `requirements.json` and traceability matrix remain binding. The following table groups every requirement family without modifying the authoritative machine record.

| Requirement family | Phase 4A treatment |
|---|---|
| REQ-ID-001–002 | Retain exact-ID capture and human identity reconciliation; the Stager and review record satisfy the initial implementation need without a Runner change. |
| REQ-EXP-001–003 | Retain official-export-only authority, ZIP preservation and checksum, complete integrity test, safe read-only extraction, extraction tool/version/recipe, full member inventory, and pre/post source hashes. Methodology wording remains separately authorized. |
| REQ-SEL-001 | Retain exact equality across all shards and exactly-one-match refusal behavior. |
| REQ-PKG-001–003 | Retain atomic no-overwrite packaging, mutually exclusive statuses, complete required manifest fields, and immutable completed manifests. |
| REQ-CIT-001–005 | Retain no invention, search, inference, substitution, or waiver; preserve all six categories; require zero quarantine items for `READY`. |
| REQ-AST-001–007 | Retain hard refusal and no transcript package for missing assets; preserve pointer, signature, declared-type, mismatch, decoder, resource, and post-copy gates; prohibit omission, retrieval, substitution, reconstruction, transcoding, recompression, repair, or inferred replacement. |
| REQ-FID-001 | Retain exact ordered visible role-and-content round-trip validation. |
| REQ-VER-001–003 | Retain separate Verifier audit, responsibility boundary, source-hash equality, and current timestamp requirement; only a Verifier source modification is deferred. |
| REQ-QLT-001 | Retain the distinction between structural `PASS` and factual or scholarly accuracy. |
| REQ-REV-001 | Retain named human review of all required transcript, package, metadata, and proposed-placement fields. |
| REQ-NAME-001 and REQ-CLASS-001 | Retain timestamp-derived filename preparation and human classification; prohibit automatic approval. |
| REQ-AUTH-001–002 | Retain target-specific transcript and spreadsheet authorization as negative Phase 5 guards and later owner actions. |
| REQ-ARC-001–002 | Retain no-overwrite byte equality and post-placement immutability as later operational controls; Phase 5 implements only refusal and safe-replica tests. |
| REQ-RET-001–004 | Retain authority distinctions, complete linked evidence unit, reproducible extraction record, and human-readable plus immutable converter identity. |
| REQ-COR-001–002 | Retain additive correction records and prohibition on in-place archival correction. |
| REQ-SCH-001 and REQ-GRD-001 | Retain fail-closed schema regression and symlink-resolved protected-path guards. |
| REQ-APP-001–003 | Retain the Stager ownership boundary. Runner and Verifier modifications remain conditional and are deferred; exact-ID and hash-bound handoff outcomes remain mandatory. |
| REQ-OPS-001 | Retain the recommendation, but defer operational browser-profile action to a later authorization. |
| REQ-RBK-001–002 | Retain preplacement abandonment and post-placement additive-reconciliation principles; test only with safe replicas in Phase 5. |
| REQ-TST-001 | Retain the complete acceptance suite and preservation comparison. |
| REQ-AUD-001 | Retain append-only lifecycle audit records with roles, times, versions, checksums, outcomes, reasons, and authorization identifiers. |
| REQ-EXT-001 | Retain the prohibition on external transmission throughout conversion, validation, and review. |

If this addendum or the revised authorization is ambiguous, the stricter completed Phase 4 requirement and failure behavior govern. Only the conditional component changes and later methodology or operational actions identified above are deferred.

## Decision Alternatives

### Adopt an existing product without a Grand Chronology layer

**Decision:** reject for official use.  
**Reason:** readable conversion does not establish the complete evidence and authority chain.

### Replace the Phase 3 engine with a public converter and add Grand Chronology controls

**Decision:** reject initially.  
**Reason:** this discards validated evidence and requires a new full conversion qualification without an established compensating benefit.

### Operate the Phase 3 prototype directly

**Decision:** reject for production.  
**Reason:** Phase 3 is completed evidence with an unauthorized-output contract and lacks production ownership and remaining controls.

### Build the broadest Phase 4 application proposal immediately

**Decision:** narrow.  
**Reason:** optional Runner, Verifier, GUI, methodology, and operational surfaces can be separated without weakening the Stager's core acceptance contract.

### Build a thin Stager around copied validated source

**Decision:** recommend.  
**Reason:** this preserves validated conversion evidence, minimizes new code and component coupling, and implements only the project-specific controls unavailable in reviewed products.

## Risk of Excessive Scope Reduction

The Stager must not be reduced to a cosmetic wrapper that merely invokes the Phase 3 script. That would leave the original production blockers unresolved. The reduced project remains invalid if it omits:

- full decoder validation;
- schema regression;
- exact source identity;
- fail-closed status behavior;
- package atomicity;
- protected-path guards;
- immutable manifests;
- Verifier hash handoff;
- review and authorization records; or
- the complete acceptance and preservation comparison.

The scope reduction is successful only when it reduces ownership surfaces while retaining all these controls.

## Conclusion

Existing software answers the question “Can ChatGPT exports be rendered as Markdown?” Grand Chronology must answer the narrower and more demanding question “Can this exact official conversation be transformed into a demonstrably faithful, reviewable, separately authorized archival derivative?”

The Phase 3 converter already supplies the validated transformation core. The next implementation should add only the local Stager controls needed to establish and preserve that answer.
