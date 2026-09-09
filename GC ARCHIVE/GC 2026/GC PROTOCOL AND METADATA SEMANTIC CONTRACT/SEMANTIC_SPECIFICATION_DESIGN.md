# P-02 — Semantic Specification and Synthetic Validation Design

**Status:** RELEASED — LIMITED INITIAL RELEASE  
**Created:** September 7, 2026  
**Revised:** September 8, 2026 — limited release 0.1.0; candidate provenance rc.1  
**Baseline:** main at `790d3d2f88472a4592bd777df69f6a9b438477b9`

**Accepted release:** Contract, projection, scenarios, and expected results each have independent version 0.1.0. John Blattner accepted the corrected limited release on September 8, 2026. Required candidate fields retain rc.1 as provenance.

**Release-history reading rule:** Earlier stage-specific statements below about candidate preparation, outstanding acceptance, or lack of integration authority describe the preceding authorization and are superseded only as to release/operation status by the dated release record at the end. Accepted semantic rules, proposed production representations, inspection limits, and explicit deferrals retain their stated meaning. The current operations record acceptance and authorize four canonical copies; they do not implement applications or amend higher governing policy.

## 1. Scope and normative relationship

This document records the release-candidate structure and synthetic validation approach. The companion JSON artifacts contain 43 labeled synthetic scenarios and authored expectations. No parser, adapter, fixture or application has been executed; candidate preparation does not establish a released specification.

The contract's prose and structured normative tables remain interpretively authoritative under ODR-01 and ODR-13. DECISION_REGISTER.md preserves ODR-01 through ODR-10 unchanged and retains ODR-11 through ODR-15 unchanged. ODR-16 records the subsequent owner clarification dated September 8, 2026. JSON and the future shared fixture directory are approved design choices; the entity structures below remain proposed representations, not adopted APIs, database fields, or parser algorithms. Q-01 through Q-06 distinguish accepted directions from deferred technical details. Supplemental static findings F-10 through F-20 remain the previously inspected evidence; no additional component inspection supports this revision.

The owner requires preservation of the open-weight-model Ollama experiments as-is without changing Grand Chronology settings or imposing new retrospective requirements. Historical identity need not be resolved automatically. Under the owner’s September 8, 2026 clarification recorded in ODR-16, chat titles (including the AI-generated chat title) and conversation IDs are NOT_APPLICABLE to locally run Ollama sessions. This is an applicability rule, not merely permission to omit a title. Any unexpected title or ID text remains preserved as source evidence and is not thereby an applicable session title or conversation ID. An unexpected ID is preserved separately from applicability; its presence alone is INFORMATIONAL, while actual identity conflict goes to owner review. Original evidence remains separate from software interpretation, unsupported facts remain unknown, and software findings do not determine archival status. Timestamp precision and uncertainty remain explicit. The charter and original ODR-01 through ODR-10 remain unchanged.

## 2. Proposed projection structure

| Proposed entity | Proposed information | Purpose and constraint |
|---|---|---|
| Specification identity | Projection version; referenced contract revision; approval status; source-authority references | Keep design, accepted contract, projection release, and component version distinct |
| Rule | Stable rule identifier; requirement text reference; field/question; applicability evidence; expected outcome type | A rule references normative text rather than independently rewriting policy |
| Source observation | Source type; source locator; field occurrence; exact raw text; observed state; extraction coverage | Multiple occurrences remain separate; absence requires an established inspected boundary |
| Derived interpretation | Observation references; parser/rule version; parsed value; recorded transformation; limitations | No derived value replaces raw evidence or fabricates missing metadata |
| Applicability evaluation | Profile evidence; historical rule evidence; NOT_APPLICABLE or HISTORICALLY_NOT_REQUIRED where supported; unknown reason | Do not conflate applicability with raw presence |
| Exact check | Rule reference; evaluated true/false result, or NOT_EVALUATED with reason | Missing evaluation is not false and does not imply a failed session |
| Categorical finding | Dimension; category; source/rule references | Distinguish classification candidate, observed convention, and other categories |
| Source relationship | Observation references; agreement or DISCREPANCY; explanation | Source relationship is orthogonal to severity |
| Advisory finding | ERROR, WARNING, or INFORMATIONAL where justified; evidence; affected question | No universal severity-to-archival-action rule |
| Owner review requirement | OWNER_DECISION_REQUIRED; unresolved question; scope of withheld conclusion | Applications cannot invent an accepted disposition |
| Component result | Component identity/version; unchanged original result; mapped interpretation and coverage | Retain Verifier PASS/FAIL as component-specific advisory evidence |
| Owner disposition reference | Owner identity, decision source/date, exact scope, attestation/direct-observation distinction | Separate decision provenance from permission to execute later actions |

Propose separate slots for observed value state, applicability, and evaluation coverage. The shared vocabulary remains PRESENT_VALID, PRESENT_MALFORMED, PRESENT_PLACEHOLDER, PRESENT_BLANK, ABSENT, UNPARSEABLE, NOT_APPLICABLE, HISTORICALLY_NOT_REQUIRED, SOURCE_UNAVAILABLE, and NOT_EVALUATED. A valid raw value can coexist with invalid cardinality or placement; historical inapplicability can coexist with an observed absent field. Do not force these facts into a single lossy enum.

The projection should not substitute empty strings, generic N/A, or an unlabeled null for semantic state. A transport's lack of a value must be accompanied by its explicit reason. Existing component output may retain its historical representation behind an adapter; a new wire format or migration is not specified here.

## 3. Versioning and traceability proposal

Contract, projection, scenarios and expected results each carry intended release version 0.1.0 and candidate revision rc.1, with explicit contract compatibility references (ODR-19). These are independent records. Candidate status remains unreleased. Future schema dialects, production interfaces and toolchains remain deferred; structural definitions below govern this package only.

Prefer additive fields and stable existing interfaces where practical. A changed field meaning, applicability rule, or expected result must identify the affected normative rule and owner approval when methodological. Do not silently relabel old results under new rules. Preserve the component's original result beside a new interpretation.

For each expected result, link a case identifier to a contract section, source-boundary principle, applicability premise, expected observation states, and any withheld conclusion. Unresolved technical dependencies remain explicitly withheld: record the affected conclusion as NOT_EVALUATED with its dependency and reason. A technical hold does not automatically require owner review. Use OWNER_DECISION_REQUIRED only when an actual judgment, policy choice, identity conflict, or archival disposition requires owner review. Do not invent a passing result or resolve a deferred rule by implication.

## 4. Proposed synthetic case descriptions and expected-results matrix

The following case descriptions correspond to the 43 synthetic cases now recorded in SYNTHETIC_FIXTURES.json with matching expectations in EXPECTED_RESULTS.json. They remain unexecuted invented fragments or structured scenarios, not evidence of component behavior. Any further payloads must be newly synthetic, clearly labeled, and created only under separate authority. No private transcript content or real session identifier is needed. Unless specified otherwise, each case assumes other relevant requirements are satisfied; it never assumes completed human review, filing, or workbook/index work.

| Case | Designed condition | Expected semantic result | Authority/hold |
|---|---|---|---|
| D-01 | Current official-intent ChatGPT record meeting all stated protocol and current metadata requirements | Exact checks true; official candidate only; fidelity/workbook/index/scholarly dimensions NOT_EVALUATED | Contract sections 3, 6–7 |
| D-02 | Valid contextual Prompt #1 subject; consistent primary topic thereafter | Context difference informational, no prompt-frame defect | Section 6 |
| D-03 | Canonical prompt omitted from a completed official-intent source | Applicable structure predicate false; protocol-error candidate if authenticity and completion are established | Section 6 |
| D-04 | Intentional abbreviated source conversation | Draft candidate, not automatically an official-session defect | Section 6 |
| D-05 | Complete conforming duplicate/test source | Extra-chat candidate, not inferred solely from directory | Section 6 |
| D-06 | Damaged export of an otherwise complete source | Fidelity unresolved/failed as evidenced; no automatic faithful-draft classification; owner disposition required | Sections 3, 6 |
| D-07 | One valid correctly placed Prompt #35 UUID matching header | Separate observations; agreement; session-declared source retained | Section 4 |
| D-08 | Two different directly observed valid UUIDs | DISCREPANCY plus retained values/provenance; ambiguous archival action withheld | Section 4 |
| D-09 | Genuinely absent Prompt #35 ID and unambiguous header UUID | ABSENT remains; header-provenance candidate index value permitted; historical applicability separately evaluated | Section 4; Q-01 for unknown era |
| D-10 | Present blank ID and valid header | PRESENT_BLANK; no absence-only fallback | Sections 4–5 |
| D-11 | Present unresolved ID placeholder and valid header | PRESENT_PLACEHOLDER; no fallback; recognition rule identified | Sections 4–5; Q-04 for borderline text |
| D-12 | Present malformed ID and valid header | PRESENT_MALFORMED; no fallback | Sections 4–5 |
| D-13 | Duplicated ID field with individually valid values | Preserve both occurrences; cardinality false; no fallback even if values match | Sections 4–5 |
| D-14 | Valid UUID in misplaced field | Value syntax may be PRESENT_VALID; position false; no concealing fallback | Sections 4–5 |
| D-15 | Source unavailable | SOURCE_UNAVAILABLE; no declaration of ABSENT or fallback based on absence | Sections 4–5 |
| D-16 | Available source with unparseable metadata boundary | UNPARSEABLE; do not treat as absent; retain coverage limitation | Sections 4–5 |
| D-17 | Source available but relevant check not undertaken | NOT_EVALUATED with reason, not false or missing | Section 5 |
| D-18 | Explicit LOCAL_OLLAMA with other applicable metadata | Explicit profile provenance; chat title and conversation ID NOT_APPLICABLE; no title or ID generated to fill an inapplicable field | Section 8; ODR-16; no new mandate for preserved experiments; exact historical mapping deferred under Q-02 |
| D-19 | Pre-profile record with established unambiguous Ollama evidence | Historically inferred provenance; chat title and conversation ID NOT_APPLICABLE; no fabricated explicit declaration | Section 8; ODR-16; Q-02 before defining exact historical identity threshold |
| D-20 | Weak or contradictory runtime cues; the recorded scenario stipulates insufficient evidence and no archival disposition request | No conclusive historical profile or automatic classification; profile selection remains NOT_EVALUATED. The accepted JSON sets owner_review.required to false for this isolated scenario; insufficient evidence alone does not require owner review. | Q-02; exact signal policy withheld |
| D-21 | Local Ollama with unexpected title or conversation-ID text | Preserve text as evidence, without treating it as an applicable session title or ID; both fields NOT_APPLICABLE; extra ID alone INFORMATIONAL; actual identity conflict referred to owner; existing component aggregate unchanged | Q-03; ODR-12; ODR-16 |
| D-22 | Historical field absence under a supported earlier rule | ABSENT plus HISTORICALLY_NOT_REQUIRED; separate current comparison; no retrospective invalidation | Section 7; Q-01 for precise rule selection |
| D-23 | Current timestamp fields represent the same second | Representation and instant checks separately true, including proper Eastern/date evidence | Section 7 |
| D-24 | Four timestamp fields with a supported instant conflict | Retain each interpretation and DISCREPANCY; do not normalize conflict away | Section 7 |
| D-25 | Recognized historical timestamp without UNIX | Preserve former convention; not current; no automatic retroactive failure | Section 7; Q-01 |
| D-26 | Fractional ISO precision | Preserve fractional text and precision; not current second-only format; exact comparison tolerance unresolved | Section 7; Q-05 |
| D-27 | RFC local time and identical ISO wall time labeled Z | Distinct instant interpretations and legacy pattern; not consistent current format | Section 7 |
| D-28 | Recognized unlabeled-human/Eastern-offset UNIX pattern | Preserve recognition as component evidence; no claim that all instants agree | Section 7; Q-01/Q-05 |
| D-29 | Invalid weekday, ordinal, date, or zone-offset relationship | Report the specific violated current requirement; do not collapse every defect into missing data | Section 7 |
| D-30 | Missing zone database or ambiguous daylight-saving wall time | Explicit unavailable/unevaluated check coverage; exact resolution withheld | Q-05 |
| D-31 | Summary request outside terminal TIMESTAMP line | Applicable terminal-line predicate false | Section 6 |
| D-32 | Assistant fragments or inactive branch material in exporter structure | Keep raw and derived counts distinct; no automatic export-fidelity success | Sections 3, 6; Q-04 for parser tolerances |
| D-33 | Folder, owner disposition, workbook, and catalog disagree | Retain observations and DISCREPANCY; folder does not decide disposition | Sections 3–4, 6 |
| D-34 | No Verifier run | Advisory status NOT_EVALUATED; absence is not a protocol defect | Sections 3, 5 |
| D-35 | Verifier PASS alongside independently unresolved fidelity | Preserve PASS only as advisory; fidelity remains unresolved | Sections 3, 5 |
| D-36 | Parsed blank/placeholder collapsed to the same component output | Adapter must mark lost detail or use authorized raw evidence; no invented reverse mapping | F-03, F-11 |
| D-37 | Correct structural record with unsupported historical claims | No scholarly-reliability certification from structural success | Section 3 |
| D-38 | Case/whitespace variants accepted by a component matcher | Retain literal evidence and component result separately; canonical tolerance not newly adopted | Q-04/F-08 |
| D-39 | Export filename date differs from session timestamp | Filename retained exactly; distinct date meanings, no inferred filename semantics or repair | Section 4 |
| D-40 | Newly prepared current ChatGPT record missing ID but permissive component result | Current completeness requirement unmet; retain component result independently; no rule change to historical aggregate | F-01/F-04, sections 4, 6 |
| D-41 | Established Prompt #35 ID absence with no exporter-header identifier | Prompt #35 ID remains ABSENT; no header-derived candidate identifier is available; historical applicability remains independently unresolved. | Contract sections 4, 8, 12; ODR-20 |
| D-42 | Established Prompt #35 ID absence with ambiguous exporter-header identifiers | Prompt #35 ID remains ABSENT; preserve both conflicting header observations and DISCREPANCY; select no fallback identifier. | Contract sections 4, 8, 12; ODR-20 |
| D-43 | Established locally run Ollama session with actual identity conflict supported by synthetic provenance | Both title and conversation ID remain NOT_APPLICABLE; preserve unexpected text and conflicting provenance; extra ID presence alone is INFORMATIONAL; actual attribution conflict is DISCREPANCY and OWNER_DECISION_REQUIRED. | Contract sections 4, 8, 12; ODR-20 |

No row represents an actual archived record, an executed result, or a new owner disposition. Cases with unresolved policy premises are designed to expose the uncertainty, not settle it by expected output.

### Supplemental case-design implications

The original 40 case descriptions retain their accepted meanings; D-41 through D-43 add authorized source-boundary coverage. All 43 corresponding fixtures remain unexecuted synthetic material. The previously completed supplemental assessment supplies the following coverage limits; current Operation A created only the three authorized new cases:

- D-09 through D-16 and D-36 must distinguish a genuinely absent field from failed field/boundary recognition, preserve title-position and duplicate evidence, and avoid reconstructing precise states from one nullable catalog value (F-11/F-14/F-15).
- D-18 through D-21 concern historical representation only and impose no settings changes or new requirements on preserved open-weight-model experiments. Extra ID presence alone is INFORMATIONAL; actual identity conflict goes to the owner. Exact historical inference criteria and any component aggregate change remain unresolved (F-18, Q-02/Q-03, ODR-12).
- D-23 through D-30 must preserve that the index does not perform every human-calendar or terminal-line check performed by the Verifier. Identical component status names do not establish identical coverage (F-16).
- D-33 must distinguish a path-derived archive_status filter from a protocol assessment, and extraction-quality complete from current metadata completeness (F-12/F-13).
- D-34 through D-36 must distinguish omitted adapter diagnostics and false/zero defaults from actually evaluated facts (F-19).
- D-39 must distinguish the catalog's ISO-date/filename-date fallback from authoritative session or workbook dates (F-17).

These are proposed future validation requirements based on static evidence. Beyond the approved extra-ID INFORMATIONAL treatment, they do not set additional severity mappings, lexical rules, historical cutoffs, database columns, or API fields.

## 5. Component-adapter requirements, without implementation

| Consumer | Proposed adapter boundary | Evidence and limitation |
|---|---|---|
| Runner | Compare generated prompt/metadata descriptions to the applicable preparation rules; distinguish placeholders and UI progress from completed session evidence | RS generation and guards inspected; no state file, GUI, or generation code executed |
| Verifier | Preserve original pass_status, diagnostic labels and rule identity; add explicit mapping/coverage for raw fields, cardinality, position, applicability, and provenance | Selected VS functions inspected; export serialization and full parser behavior not exhaustively assessed |
| Index | Preserve existing extraction-quality and path-derived meanings; distinguish raw source observations, ID origin/state, profile provenance, and date derivation when supported; no invented reverse mapping from nulls | IS/ID now inspected statically: schema 5 lacks dedicated provenance/state fields; broad extraction and timestamp checks limit inferred semantics. Exact representation and compatibility rules remain deferred |
| MCP | Distinguish catalog-only results from direct integrity comparisons; preserve advisory aggregate and identify omitted diagnostics or compatibility defaults | MI server/store/adapter now inspected statically; structured profile/ID and some timestamp details are omitted from the compact adapter. Database, integrity, config, and pairing delegates remain uninspected |

One repository-wide nonarchive corpus remains the accepted ownership model. ODR-18 approves the exact destination filenames within tests/semantic_contract/ and docs/semantic_contract/; Operation B verified they and their proposed parents are absent. This is not integration authority. Operation A prepares only the existing workspace package; adapters, runtime sharing, P-03 database work and P-04 application work remain excluded.

## 6. Later validation plan and present limits

Operation A permits in-memory structural validation of the candidate package, as recorded in VALIDATION_REPORT.md. Future application-based validation requires separate authority; it must preserve original component outputs, identify lossy mappings, and compare against the normative tables without overwriting historical evaluations. No executable fixture harness or production toolchain is selected here.

Present candidate validation consists of in-memory JSON parsing and structural checks, reference and 43-case alignment, ODR-16 and deferral consistency, and saved-document/Git verification. No machine execution of fixtures, application, adapter, report export or checksum manifest is performed. Candidate acceptance and canonical integration remain separate.

Preserve the accepted P-01 limitations and bounded loss-risk position: Git does not protect the ignored active workspace, and Time Machine coverage of the new files is not established. No backup or recovery operation is part of this design.


## 7. Candidate structural contract

SEMANTIC_SPECIFICATION.json structural_contract supplies the complete local type-descriptor grammar, root object shapes and 43 case-specific payload shapes. This is declarative data, not JSON Schema or an application parser. Required members are listed explicitly; properties omitted from required are optional; closed objects reject unlisted keys. Empty arrays remain valid except where cross-record constraints require a fixed case inventory. Payload strings and URLs are inert synthetic evidence.

Assertions contain dimension, value and basis. Values are JSON data interpreted only within their case; known applicability states, severity and source relationships retain the contract vocabulary. Withheld conclusions require dimension, null value, NOT_EVALUATED, dependency and reason. Evidence locators and Q dependencies are separately resolved. A null assertion requires a companion reason assertion; raw synthetic nulls retain their declared payload context. D-36 therefore cannot become recoverable merely by settling Q-04.

Every JSON envelope has status, revision, independent version_record and package_versions. The latter cross-references all four artifacts including the contract; no released state is implicit. The original D-01 through D-40 records remain exactly as accepted. Only three cases are appended; broader timestamp/parser coverage remains unsupported.


## Accepted limited release — September 8, 2026

John Blattner accepted the corrected release candidate as limited initial release 0.1.0, preserving ODR-01 through ODR-20 and every explicit deferral. Acceptance is recorded in DECISION_REGISTER.md as an acceptance event, not a new semantic decision. The human-readable contract and normative tables govern interpretation of the subordinate JSON projection, subject to higher governing authority. Production representations remain proposals; release acceptance does not adopt an application API, parser, adapter, or executable conformance engine.

Contract, projection, scenarios, and expected results retain separate 0.1.0 version identities. Current status is RELEASED — LIMITED INITIAL RELEASE. The required intended_release_version fields retain 0.1.0, now accepted; candidate_revision and compatible_contract_candidate_revision retain rc.1 as provenance. Envelope revision is 0.1.0. The owner separately authorized correction of the formerly candidate-only release-metadata constraint. No semantic rule, fixture premise, expected result, applicability rule, or explicit deferral changed.

All 43 cases remain unexecuted synthetic material. Unresolved technical conclusions remain explicitly withheld; owner review is required only for an actual judgment, policy choice, identity conflict, or archival disposition. Locally run Ollama titles and conversation IDs remain NOT_APPLICABLE. Preserve the open-weight-model experiments as-is, with no settings changes or retrospective requirements.

The four canonical destinations are the contract and specification in docs/semantic_contract/ and the two collections in tests/semantic_contract/, relative to the repository root. Artifact names and internal case locators identify package members; references to the decision register, design, and validation report identify supporting evidence retained in the active P-02 workspace. They are not promises of co-location or executable filesystem resolution. Actual placement results are recorded only in CANONICAL_INTEGRATION_PROPOSAL.md and VALIDATION_REPORT.md after verification. P-02 closeout, archival accession, Git publication, and all application or later-project work remain separate.
