# P-02 — Semantic Contract

**Status:** RELEASED — LIMITED INITIAL RELEASE  
**Created:** September 7, 2026  
**Revised:** September 8, 2026 — limited release 0.1.0; candidate provenance rc.1  
**Assessment baseline:** main, HEAD `790d3d2f88472a4592bd777df69f6a9b438477b9`  
**Design revision:** Limited release 0.1.0, retaining candidate rc.1 provenance and the accepted Gate 3 draft 4 semantic baseline  

**Accepted release:** Contract, projection, scenarios, and expected results each have independent version 0.1.0. John Blattner accepted the corrected limited release on September 8, 2026. Required candidate fields retain rc.1 as provenance.

**Release-history reading rule:** Earlier stage-specific statements below about candidate preparation, outstanding acceptance, or lack of integration authority describe the preceding authorization and are superseded only as to release/operation status by the dated release record at the end. Accepted semantic rules, proposed production representations, inspection limits, and explicit deferrals retain their stated meaning. The current operations record acceptance and authorize four canonical copies; they do not implement applications or amend higher governing policy.

## 1. Authority, scope, and interpretation

This proposed contract consolidates the accepted charter's glossary, data dictionary, source-precedence matrix, classification model, timestamp-applicability model, and provenance/missing-value rules. It is a design deliverable, not a new canonical policy or completed implementation. John Blattner's Gate 3 authorization permits this proposal and its two companion documents; the unchanged charter and original ODR-01 through ODR-10 preserve their earlier authorization boundaries.

Authority remains GC_GUIDELINES.md, root AGENTS.md, applicable nested AGENTS.md, component documentation, the [six-project program roadmap (formerly root PLANS.md)](<../../GC ARCHIVE/GC 2026/GC SIX-PROJECT IMPROVEMENT PROGRAM ROADMAP - 2026-09-25.md>), and the exact applicable owner authorization, in that order. The roadmap was retired on October 20, 2026, and is retained solely as nonauthorizing historical planning context. The supplemental assessment and this bounded revision have separate task authority; neither grants implementation authority. The repository-owned skill supplies safeguards. The human-readable contract and structured normative tables are interpretively authoritative over a future machine-readable projection, subject to higher governing authority and owner acceptance. The accepted bounded JSON draft package has been prepared and is now extended as a release candidate; no fixture or component has been executed.

Sections 3–8 organize governing requirements and accepted ODR-01 through ODR-10 into proposed normative tables. Representation choices in the companion design remain proposals. Section 9 reports bounded static observations; Section 10 separates accepted directions from remaining technical decisions. A component's existing implementation does not amend the methodology.

### Accepted subsequent owner design directions

The owner stated that the Ollama experiments were specific to open-weight models, must be preserved as-is, and must not change any Grand Chronology settings. The owner accepted the recommended Q-01 through Q-06 directions, then approved five further design choices with explicit deferrals. ODR-11 through ODR-15 record those five approvals dated September 8, 2026. The charter and original ODR-01 through ODR-10 remain unchanged. These approvals do not represent final acceptance of this contract or authority for implementation or archival movement. ODR-16 adds the subsequent title and conversation-ID applicability clarification; all earlier decision entries remain unchanged.

The accepted directions are evidence-backed historical applicability; preservation of the open-weight-model Ollama experiments as-is without mandatory automatic classification; separation of original evidence from software interpretation; retention of unsupported facts as unknown; and preservation of timestamp precision and uncertainty. An unexpected ID in an Ollama experiment is preserved separately from the NOT_APPLICABLE ChatGPT-ID requirement. Its presence alone is INFORMATIONAL; an actual identity conflict requires owner review. Software results do not determine archival status. JSON is approved for the future subordinate machine-readable projection, and tests/semantic_contract/ is approved as the future shared synthetic-fixture location. Supplemental bounded index/MCP inspection has occurred. Exact historical dates, uncertain timestamp cases, detailed placeholder rules, and the permanent human-readable contract location were explicitly deferred at that stage. ODR-18 subsequently settles the destination choice; historical dates, uncertain timestamp cases and detailed placeholder rules remain deferred. Subsequent ODR-18 and ODR-19 approve exact filenames and intended versions; Operation A separately authorizes the local candidate structure. Component aggregates, production interfaces and canonical integration remain outside that authority.

Four evidence classes remain distinct throughout this document: **accepted principles** from governing documents and owner instructions; **observed component behavior** from static inspection; **proposed representations** awaiting review; and **unresolved technical details** with dependent conclusions withheld. An accepted principle does not itself authorize a code change or a new archival action.

## 2. Evidence register and inspection limits

All source paths below are relative to `/Users/john-blattner/Documents/GRAND CHRONOLOGY/`. References identify inspected files or sections, not executed behavior.

| Reference | Source and inspection extent | Evidentiary role |
|---|---|---|
| G | GC_GUIDELINES.md, read completely earlier in this task history | Canonical protocol, metadata, timestamp, classification, preservation, and workspace authority |
| A | AGENTS.md, read completely earlier in this task history | Repository operational standard |
| P | [Six-project program roadmap (formerly root PLANS.md)](<../../GC ARCHIVE/GC 2026/GC SIX-PROJECT IMPROVEMENT PROGRAM ROADMAP - 2026-09-25.md>), read completely earlier in this task history; sections 6 and 9 | Nonauthorizing historical lifecycle and P-02 scope |
| S | skills/grand-chronology/SKILL.md, read completely before repository work | Task routing and safeguards |
| C | GC PROTOCOL AND METADATA SEMANTIC CONTRACT/WORKSPACE_CHARTER.md, read completely | Owner-accepted charter, including source boundaries and P-01 limitations |
| O | GC PROTOCOL AND METADATA SEMANTIC CONTRACT/DECISION_REGISTER.md | ODR-01 through ODR-16 and prior acceptance records preserved; subsequent approved design directions recorded as ODR-17 through ODR-20 |
| RA | GC APPS/GC RUNNER/AGENTS.md, complete | Runner responsibilities and state compatibility |
| RD | GC APPS/GC RUNNER/README.md, complete; CHANGELOG.md lines 1–85 | Documented generation behavior and recent historical changes |
| RS | GC APPS/GC RUNNER/gc_runner.py, targeted static inspection of constants, generation, and copy/progress guards; source-wide symbol search | Observed source behavior, not a complete application review |
| VA | GC APPS/GC VERIFIER/AGENTS.md, complete | Advisory structural analysis and compatibility boundary |
| VD | GC APPS/GC VERIFIER/README.md and USER_GUIDE.md, semantic sections; CHANGELOG.md lines 1–100 | Documented parsing, timestamp and advisory behavior; not an exhaustive packaging review |
| VS | GC APPS/GC VERIFIER/gc_verifier.py, targeted static inspection of topic, metadata/profile, timestamp, and aggregate analysis; source-wide symbol search | Observed source behavior, not runtime validation or an exhaustive parser audit |
| MA | GC APPS/GC MCP SERVER/AGENTS.md, complete | Bounded read-only service responsibilities |
| MD | GC APPS/GC MCP SERVER/README.md, USER_GUIDE.md, and CHANGELOG.md, with semantic and interface sections inspected | Documented service behavior; supplemented by the bounded MI source inspection below |
| MS | GC APPS/GC MCP SERVER/run_gc_mcp_server.py, complete | Launcher delegation only |
| IA | GC TEXT FILES/GC INDEX/AGENTS.md, complete | Index policy, vocabulary, and documented file responsibilities; supplemented by ID and IS below |
| ID | GC TEXT FILES/GC INDEX/README.md, USER_GUIDE.md, CHANGELOG.md; focused semantic sections and documented version changes inspected during supplemental assessment | Documented extraction and compatibility behavior; release dates do not establish universal historical applicability |
| IS | GC TEXT FILES/GC INDEX/build_gc_text_index.py, targeted extraction/profile/quality/timestamp/record inspection; gc_schema.sql and gc_queries.sql read as text | Actual storage and extraction logic inspected statically; no SQLite access, SQL execution, rebuild, or corpus inspection |
| MI | GC APPS/GC MCP SERVER/src/gc_mcp_server/server.py, index_store.py, verifier_adapter.py, read as text during supplemental assessment | Exposed results, catalog forwarding, and compact advisory mapping; no server execution |

The supplemental assessment used the same main/HEAD baseline. Its eleven permitted files were the seven index files (AGENTS.md plus the six ID/IS files) and four MCP files (AGENTS.md plus the three MI files). The selected index source identifies schema version 5 and extraction rules 2026-08-03.1; these are source declarations, not a claim about an opened local database.

Database handling, source-integrity checking, configuration, and transcript pairing delegate to unlisted modules. Those modules were not inspected. Static source coverage does not establish full runtime enforcement, actual catalog contents, or complete parser behavior. This documentation revision performs no further component-source inspection.

No imports were followed. No transcript, workbook, SQLite database or sidecar, GC NLP, private Draft Runner, builder, archived source, or P-01 record was inspected. No application, test, GUI, network service, or exporter ran. Recorded changelog validation is historical documentation, not a test result from Gate 3.

## 3. Glossary and separate assessment dimensions

| Concept | Meaning and controlling evidence | Must remain separate from |
|---|---|---|
| Archival authenticity | Whether the preserved artifact is an authentic record of the identified research activity, supported by provenance and preservation history | Content accuracy, protocol success, and a checksum comparison alone |
| Export fidelity | Agreement between the exported artifact and the visible source conversation, governed by direct human comparison | Parser acceptance, counts, and Verifier PASS |
| Session intent | The intended kind and extent of the source conversation, supported by source or owner evidence | Folder name and retrospective guesswork |
| Protocol conformance | Agreement of the session record with applicable canonical structure and metadata requirements | Owner disposition, completed filing workflow, and scholarly quality |
| Prompt #35 metadata completeness | Presence and applicable validity of required identity, settings, and timestamp information | An independent header value or downstream catalog completeness |
| Timestamp convention | The observed representation and its relationship to an applicable or current convention | Agreement among represented instants |
| Timestamp consistency | Whether comparable timestamp fields identify the same instant at supported precision | Current-format status and historical exception applicability |
| Archival classification | Official, extra-chat, draft, or protocol-error category supported by intent, session evidence, governing requirements, and owner disposition where needed | Observed location alone |
| Owner disposition | John Blattner's source-specific decision governing archival action where judgment or ambiguity remains | Candidate application finding or authority to execute a later action |
| Workbook completeness | Whether the applicable human-facing index has the required supported record | Transcript conformance or indexing success |
| SQLite indexing status | Whether and how a source is represented in a generated catalog, including any observed freshness evidence | Source truth and official status |
| Verifier advisory status | Component-specific PASS/FAIL and diagnostics under the identified analyzer rules | A universal semantic result or mandatory workflow gate |
| Factual or scholarly reliability | Support for historical/scientific assertions through appropriate independent source review | Authenticity of an AI conversation and syntactic validity |

Authority: G directories, archival immutability, template and exporter sections; A quality assurance; C sections 7–10; ODR-02, ODR-06, ODR-07. This table defines no new automated authenticity or scholarly certification procedure.

## 4. Proposed data dictionary and source-precedence matrix

The names in the first column are conceptual field labels, not adopted API or database columns. There is no global precedence chain.

| Conceptual field or question | Controlling source for that question | Representation and restrictions |
|---|---|---|
| Preserved artifact contents | Immutable transcript bytes | Preserve raw evidence; derived parsing must not overwrite it |
| Visible-source fidelity | Visible conversation plus mandatory direct comparison by John Blattner | Record direct human review evidence separately from an owner's report that review occurred |
| Session topic/header | Bracketed Prompt #35 topic declaration | Retain separately from initial-query subject and exporter title; legacy Verifier name is custom_title |
| Initial-query subject | Prompt #1 | Preserve contextual qualifier; do not substitute a heuristically shortened subject |
| Primary protocol topic | Applicable canonical prompts and session evidence | Prompts #2–33 use the primary topic; #34 has fixed wording and no x substitution |
| AI-generated title | Quoted, non-placeholder Prompt #35 value when applicable | NOT_APPLICABLE for locally run Ollama sessions under ODR-16; retain unexpected title text as source evidence. Exporter title is independent evidence, not a silent repair |
| Session-declared Conversation ID | Valid Prompt #35 field | Full canonical lowercase hyphenated ChatGPT UUID, singular and immediately after AI-GENERATED TITLE for current ChatGPT sessions |
| Export-source Conversation ID | Unambiguous directly observed exporter header | Retain independently, including disagreement with Prompt #35 |
| Candidate indexed Conversation ID | Valid Prompt #35 value; header fallback only if the Prompt #35 field is genuinely absent | Mark provenance. Never infer, reconstruct, normalize, or use fallback to hide a present defective field |
| Assistant, developer, user | Prompt #35 declarations | Preserve source-declared values, not inferred identities from directory or project context |
| Session profile | Explicit current profile or supported historical runtime evidence | Preserve explicit versus inferred provenance; do not equate a default with a declaration |
| Settings and personalization | Prompt #35 record under applicable convention | Recorded settings do not prove external-service configuration; Library Search is manually recorded and defaults OFF |
| Session timestamp fields | Prompt #35 | Retain each raw field and distinct interpretation; do not derive from filename or export date |
| Export date/header metadata | Exporter header | Independent export-source evidence; not replacement session timestamps |
| Exact filename | Exact workflow-emitted filename for applicable GPT-5.6 workflow | Authoritative only for filename; no reconstruction, normalization, or inferred timestamp semantics |
| Filesystem location | Direct path observation | Placement evidence, not conclusive owner disposition |
| Workbook values | Observed workbook record, if separately authorized | Downstream evidence; compare against transcript without superseding it |
| Indexed values and freshness | Observed catalog and separately authorized source comparisons | Generated downstream evidence; catalog row ID is not a ChatGPT Conversation ID |
| Verifier results | Identified advisory analysis and rule version | Preserve original component outputs; never promote to owner status |
| Disposition | Owner decision and its source, date, and scope | Judgment does not authorize unrequested movement, editing, or publication |

Authority: G Prompt #35, directories, exporter workflow; C section 8; ODR-06 and ODR-07.

### Conversation ID decision table

Each row assumes the source and Prompt #35 boundary are sufficiently established to evaluate the field. Unavailable or ambiguous source does not establish absence.

| Prompt #35 evidence | Header evidence | Semantic consequence |
|---|---|---|
| One valid, correctly placed UUID | Same valid UUID | Retain both observations and their agreement |
| One valid, correctly placed UUID | Different valid UUID | Retain both; DISCREPANCY; owner disposition required before ambiguous archival action |
| Field genuinely absent | One unambiguous valid header UUID | Candidate index value may use header provenance; session-declared field remains ABSENT |
| Field genuinely absent | Missing or ambiguous header | No supported candidate identifier from this fallback |
| Blank, placeholder, malformed, duplicated, or misplaced field | Any header | No header fallback concealing the defect; retain field and header evidence independently |
| Source unavailable, unparseable boundary, or not evaluated | Any header | Do not call the Prompt #35 field ABSENT or activate absence-only fallback |
| Established Local Ollama profile | Any observed ID | ChatGPT Conversation ID requirement NOT_APPLICABLE; retain unexpected evidence without inventing a session identifier |

A syntactically valid UUID does not prove that it identifies the correct source conversation. Source comparison is independent. Under ODR-12, an unexpected ID in an Ollama experiment remains preserved separately, the ChatGPT ID requirement remains NOT_APPLICABLE, and the extra ID alone is INFORMATIONAL. An actual identity conflict is referred to the owner; conflicting directly observed values retain DISCREPANCY as a separate source relationship under ODR-06. No change to an existing component aggregate is authorized.

## 5. Missing values, applicability, provenance, and outcomes

The accepted ten states answer different questions. The proposed representation keeps observed value state, applicability, and evaluation coverage separate instead of forcing every fact into one mutually exclusive status.

| Accepted state | Proposed precise use |
|---|---|
| PRESENT_VALID | Observed field value satisfies the identified value rule; cardinality and placement remain separate checks |
| PRESENT_MALFORMED | Observed field violates an identified value-format rule |
| PRESENT_PLACEHOLDER | Observed content is a recognized unresolved placeholder; recognition rule must be identified |
| PRESENT_BLANK | Field is observed with no substantive value; exact raw content is retained |
| ABSENT | Authorized available source and established field boundary were inspected and no field occurrence exists |
| UNPARSEABLE | Source exists but the evaluated extraction/interpretation cannot determine the relevant value or structure reliably |
| NOT_APPLICABLE | A supported profile or rule excludes the requirement, such as chat titles and conversation IDs for locally run Ollama sessions under ODR-16 |
| HISTORICALLY_NOT_REQUIRED | Evidence establishes that the field was not required by the applicable historical convention |
| SOURCE_UNAVAILABLE | Necessary evidence cannot be accessed within the available/authorized source scope |
| NOT_EVALUATED | The assessment was not performed; reason and coverage are explicit |

For example, an absent historical field can have observed state ABSENT and applicability HISTORICALLY_NOT_REQUIRED. A present valid UUID can coexist with a failed placement check or multiple occurrences. Retain every observed occurrence rather than selecting a first occurrence as conclusive. No blanket dominance rule is adopted for overlapping defects; Q-04 records remaining parser-policy questions.

A finding should identify the evidence source and location, raw value or observed absence, applicable rule and version, any derived interpretation, and evaluation scope. Keep directly observed and inferred information distinguishable. Do not assign numerical confidence without a supported method. Unknown facts remain unknown.

| Outcome type | Proposed interpretation |
|---|---|
| Binary predicate | True/false for an exact, evaluated check; unknown or skipped checks are not false |
| Categorical result | Named semantic class, such as observed timestamp convention or candidate archival category |
| ERROR | Finding of violation of an established applicable requirement; does not authorize action |
| WARNING | Advisory concern requiring attention without itself establishing a failed applicable requirement |
| INFORMATIONAL | Context or supported descriptive observation |
| DISCREPANCY | Orthogonal relationship between conflicting source observations; may accompany different severities |
| OWNER_DECISION_REQUIRED | Judgment or ambiguity prevents a supported disposition or policy-dependent conclusion |
| NOT_EVALUATED | Explicit absence of evaluation, with reason |

These are proposed meanings within the accepted vocabulary, not a new universal severity-to-PASS/FAIL mapping. Verifier PASS/FAIL remains the existing component aggregate. Its absence is not a defect. Severity does not prove scholarly error, mandate relocation, or authorize a repeat export. Authority: ODR-01, ODR-02, ODR-05, ODR-06, ODR-07.

## 6. Protocol and classification model

### Applicable protocol checks

Preserve exactly 35 USER prompts and 35 ASSISTANT responses, correct alternation, Prompt #1's exact What is <nonempty subject>? frame, the canonical sequence and wording for #2–34, and applicable Prompt #35 metadata and closing summary request. A contextual initial-query qualifier is permitted. Category mismatch or an awkward answer does not authorize changing the canonical prompts and is not itself a protocol defect. The fixed sequence remains in G; no competing prompt template is introduced here.

For current ChatGPT metadata, preserve the bracketed topic, quoted non-placeholder AI-generated title, immediately following canonical Conversation ID, ASSISTANT, DEVELOPER, USER, applicable settings, terminal timestamp, archival marker, and exact closing request. Current GENERAL order is APPEARANCE, CONTRAST, ACCENT COLOR, LANGUAGE, HIGHER INTELLIGENCE, ENABLE DICTATION. Current ADVANCED order is WEB SEARCH, CANVAS, CHATGPT VOICE, LIBRARY SEARCH, CONNECTOR SEARCH; LIBRARY SEARCH defaults OFF. Historical settings such as ICON COLOR remain preserved historical evidence.

Raw exporter block counts and an analyzer's derived normalized response sequence are distinct observations. Preserve response fragments, excluded thoughts or inactive branches as parser diagnostics without asserting that their presence satisfies exporter-preservation requirements. Internal analysis does not authorize editing exported bytes. A parser's success cannot replace source-fidelity review. Exact parser tolerance remains Q-04.

### Candidate classification table

| Established session evidence | Candidate interpretation | Boundary |
|---|---|---|
| Intended official session; complete and conforming under applicable requirements | Official candidate | Completed archival workflow additionally requires accepted faithful export, authorized placement, and corresponding workbook record; no Verifier run is required |
| Legitimate duplicate or test using the complete conforming 35-prompt sequence | Extra-chat candidate | A defect or export failure is not made conforming by labeling it a test |
| Intentionally abbreviated or unfinished source conversation | Draft candidate | Preserve authentic source intent; an exporter-damaged file is not automatically a faithful draft |
| Authentic completed source intended to be official but invalidated by an applicable protocol defect | Protocol-error candidate | Preserve without in-place correction; distinguish from incomplete or damaged export |
| Unresolved export damage, source identity, or fidelity | Withhold confident classification and require owner disposition | Keep unresolved output outside GC TEXT FILES under current workflow; do not move an already immutable transcript |
| Folder, workbook, catalog, and owner evidence disagree | Retain each observation and discrepancy | Location alone is not disposition; corrections require separately authorized additive or downstream action |

These are interpretations under G and C, not authorization to classify actual files or place, relocate, replace, or edit transcripts. No actual session was assessed during Gate 3.

## 7. Timestamp convention, consistency, and applicability

Keep three outputs separate: observed representation, evaluation under the applicable historical rule, and comparison with the current rule. Identify the basis for historical applicability; do not infer a universal cutoff from an application release date or model-folder name. Unknown applicability is unresolved, not automatic failure or grandfathering.

For the current convention, the human-readable field records Eastern Time in America/New_York with weekday, ordinal date, seconds, EST/EDT and numeric offset. RFC 2822 records local date-time and numeric offset. ISO 8601 records the same instant in UTC with terminal Z at second precision. UNIX TIMESTAMP records epoch seconds. The archival marker and exact request “Could you please provide a summary of this conversation?” end the terminal TIMESTAMP line. Representation validity and instant consistency must both be evaluated; current sessions require the current convention.

| Observed pattern | Applicable-history evaluation | Current comparison |
|---|---|---|
| All current fields and same supported instant | Evaluate required metadata and rule applicability | Current only if all current requirements hold |
| Recognized transitional form without UNIX TIMESTAMP | Do not invalidate solely because a later field is absent; historical applicability still needs evidence | Does not meet all current fields |
| Fractional ISO seconds | Preserve precision and historical form | Not current second-level ISO format |
| Local RFC offset and identical wall-clock ISO text labeled Z | Preserve differing instant interpretations and legacy classification | Not a consistent current representation |
| Partial or human-only historical timestamp | Report available evidence and limits | Do not fabricate missing fields or full instant agreement |
| Known unlabeled-human/Eastern-offset UNIX pattern | Retain component recognition and historical evidence separately | Recognition does not make the fields mutually consistent or current |
| Unparseable or missing evidence | State the actual limitation | No unsupported current-convention success |

The index AGENTS.md documents current, transitional_pre_unix_timestamp, transitional_fractional_iso8601, legacy_mixed_offset_iso8601, legacy_partial_timestamp, legacy_text_only_timestamp, missing_timestamp, and unrecognized_timestamp. Those are component labels, not independently established historical applicability rules. Verifier source also distinguishes current_convention_status and timestamp_consistency_status.

Historical records must not be invalidated, rewritten, or upgraded simply because a newer requirement did not apply. This does not excuse defects under a demonstrably applicable rule. Q-01 leaves exact applicability boundaries and Q-05 leaves precision and time-zone edge cases unresolved; no new historical exception is adopted.

## 8. Local Ollama

**Accepted owner boundary:** The experiments concerned open-weight models. Preserve the experiments and their metadata as-is. Do not change Grand Chronology settings, introduce new requirements for the preserved experiments, or require automatic classification of every ambiguous historical experiment. This is a preservation direction, not authorization for archival movement.

Earlier governing language and ODR-05 describe a permitted Local Ollama title exception; those records remain unchanged. ODR-16 clarifies the P-02 design interpretation as title and conversation-ID inapplicability. This workspace record does not claim that canonical policy files or applications have been amended. Any later canonical synchronization remains separately authorized under ODR-08.

Under the owner’s September 8, 2026 clarification recorded in ODR-16, chat titles (including the AI-generated chat title) and conversation IDs are NOT_APPLICABLE to locally run Ollama sessions. This is an applicability rule, not merely permission to omit a title. Any unexpected title or ID text remains preserved as source evidence and is not thereby an applicable session title or conversation ID. Other applicable metadata requirements remain distinct. Previously inspected canonical policy describes an explicit SESSION PROFILE: LOCAL_OLLAMA for current records and evidence-supported historical recognition for pre-profile records; this clarification does not require adding a profile field or other metadata to preserved experiments.

Preserved pre-profile Local Ollama records may be recognized through unambiguous runtime metadata. Record the evidence and historical inference separately from an explicit declaration. A default ChatGPT profile is an analyzer assumption, not a session declaration. Contradictory or insufficient profile evidence must remain unresolved.

Verifier documentation and source require RUNTIME, MODEL, and LOCAL API ENDPOINT for its Local Ollama aggregate. Record this component requirement without silently promoting it into a newly universal canonical rule. The index separately uses runtime/model/assistant/endpoint inference for extraction quality, without storing dedicated profile provenance. These are observed component behaviors, not new requirements for preserved experiments. Q-02 leaves exact historical evidence criteria deferred. ODR-12 makes an extra ID alone INFORMATIONAL and refers actual identity conflict to the owner; component aggregate changes remain outside the approval.

## 9. Bounded component assessment

| Finding | Evidence and observation | Contract implication and coverage limit |
|---|---|---|
| F-01 — Runner progress is not session completion | RS build_q35_block at line 435 emits title/ID placeholders and terminal timestamp placeholder; copy_current at 1338 and mark_asked_next at 1357 block nonempty invalid IDs but permit an empty ID; RD documents permissiveness | A copied prompt or marked progress must not imply complete Prompt #35 metadata or archival workflow. Static evidence only; no UI run |
| F-02 — Runner covers a narrower generation profile | RS build_questions at 571 uses one topic for the first 34 prompts; build_q35_block emits ChatGPT title and ID | Canonical contextual Prompt #1 and Local Ollama allowances remain valid without requiring Runner support. No new Runner feature is proposed here |
| F-03 — Parsed ID is not literal raw evidence | VS parse_prompt_35_meta at 494 strips value whitespace, maps blank to None, groups blank/placeholder as incomplete, and retains first matched value plus count; VD describes exact storage | Preserve raw observations independently. Existing parsed fields cannot alone reconstruct all accepted states or every duplicate value; literal-tolerance policy remains Q-04 |
| F-04 — Verifier absence handling is not a dual applicability engine | VS analyze_messages at 1459 checks an ID only when present; historical absence is documented as nonfatal without date/model retrospective rules | A PASS cannot establish a newly prepared current session has its required ID. Additive applicability design must not retroactively fail historical records; no implementation change authorized |
| F-05 — Profile recognition is broader than an explicit declaration | VS classify_prompt_35_metadata_profile at 624 accepts normalized declarations and an OR of runtime Ollama, assistant text, gpt-oss model prefix, or local endpoint; default is ChatGPT | Preserve explicit, legacy_inference, and default provenance. Whether every individual signal proves unambiguous historical identity remains Q-02 |
| F-06 — Local Ollama ID inapplicability and present-field validation differ | VS analyze_messages validates any present Conversation ID even for local_ollama; it separately requires three runtime extras | Preserve unexpected field evidence separately under the accepted Q-03 direction; do not impose new requirements on preserved experiments or change component aggregates (Q-02/Q-03) |
| F-07 — Timestamp parsing makes comparison assumptions | VS classify_prompt_35_timestamp at 809 truncates derived comparison microseconds; _parse_human_timestamp at 681 treats an unlabeled historical time as UTC and can record unavailable zone database checks | Derived values do not prove declared UTC or full fractional agreement. Preserve raw precision and check coverage; Q-05 prevents silently adopting these assumptions |
| F-08 — Exact wording and tolerant matching are distinct | VS _stem_ok at 481 compares normalized whitespace and casefolded stems; topic inference counts candidate topics from prompts | Component tolerance is not authority to rewrite canonical prompts. Exact allowable lexical tolerance remains Q-04; no corpus nonconformance finding |
| F-09 — Protocol response metrics are informational | VS _protocol_missing_for_prompt at 1448 and analyze_messages form separate proofs; pass_status at 1614 depends on fail_reasons; VD says protocol checks do not change PASS/FAIL | Heuristic response metrics must not become canonical prompt-conformance or scholarly reliability findings |
| F-10 — MCP forwarding and advisory boundary inspected | MI server.py exposes advisory verification; index_store.py forwards selected catalog columns, uses exact lowercase UUID filters, and attaches integrity results to direct retrieval | The exposed distinction is now supported by static source inspection. Delegated database, integrity, configuration, and pairing modules remain uninspected; no runtime proof |
| F-11 — Index storage collapses semantic distinctions | IS gc_schema.sql stores one nullable conversation_id and metadata_quality/notes, with no dedicated ID-source, ID-state, discrepancy, or profile-provenance columns | Precise states cannot be uniquely reconstructed from stored nulls or a single value. Additional semantic interpretation must preserve uncertainty rather than relabel existing fields |
| F-12 — Archive status is path-derived | IS derive_path_fields at 654 uses path text; MI index_store.py list_protocol_errors at 538 filters the stored protocol_error value | Placement-derived listing is not an independent protocol assessment or owner disposition |
| F-13 — Quality means extraction completeness | IS metadata_quality_and_notes at 949 checks populated core fields; excludes conversation_id; varies requirements for local_ollama and legacy text. ID documents these meanings | complete is not full Prompt #35 validity, protocol conformance, historical applicability, or archival completion. Existing historical labels should not be silently redefined |
| F-14 — ID fallback has a narrower implemented presence model | IS extract_prompt_35_conversation_id at 859 selects recognized user metadata blocks, trims values, rejects noncanonical/multiple values, and does not check title adjacency. build_record at 971 uses header fallback when field_present is false | Recognized invalid/duplicate fields suppress fallback, but a valid misplaced field can still yield an ID. Failed field/boundary recognition is not universally equivalent to demonstrated absence. No actual record impact was assessed |
| F-15 — Metadata selection is not uniformly Prompt #35-scoped | IS extract_topic, extract_ai_generated_title, extract_assistant and other extractors search full text; several select the last match. extract_timestamp_parts at 571 selects a matching timestamp line and supports loose fallback | Values may derive from echoes or other matching content; do not label every extracted value a direct session declaration without field-level provenance |
| F-16 — Index current timestamp is weaker than full canonical validation | IS classify_timestamp_consistency at 388 compares RFC/ISO/UNIX after removing microseconds. classify_timestamp_convention at 450 checks selected fields and labels; it does not fully validate the human calendar, weekday, ordinal, Eastern relationship, archival marker, or terminal position | Shared status names do not prove equivalent index and Verifier checks. Preserve raw precision and check coverage; current is not standalone canonical certification |
| F-17 — Session date mixes derivations | IS build_record at 971 uses ISO date if available and otherwise filename_date; extract_filename_timestamp at 626 parses supported filename patterns | Retain the original filename and distinguish derived catalog date from supported session/workbook date. Do not infer exporter timestamp semantics or repair a filename |
| F-18 — Index Ollama inference is not stored profile provenance | IS classify_metadata_profile at 735 uses runtime/model/assistant/endpoint signals rather than an explicit SESSION PROFILE declaration; profile/runtime values affect quality but lack dedicated schema columns | Preserve this as existing historical extraction behavior. It does not authorize settings changes, new requirements, or automatic reclassification of open-weight-model experiments |
| F-19 — Compact MCP verification loses detail | MI verifier_adapter.py at 28 retains aggregate status, warnings, and selected timestamp fields, but omits structured profile/ID diagnostics and some timestamp details; missing attributes can default to false/zero | Compact outputs cannot recover all proposed distinctions. Compatibility defaults must not be treated as explicit NOT_EVALUATED-aware findings; no change to the existing API is authorized |
| F-20 — Documentary wording includes a closed-workflow remnant | ID USER_GUIDE.md, Exceptional GPT-5.6 Git Safeguard, retains prospective language about the already-closed four-record exception | Canonical closure controls; the wording supplies no authority to reopen the exception. Documentation correction is a separately authorized integration matter |


No finding proves an archive defect, runtime failure, or need to change an immutable record. Existing component fields and interfaces should evolve additively and with explicit versions where practical (ODR-03). The advisory aggregate is not replaced by this proposal.

## 10. Accepted directions and remaining decisions before implementation

Q identifiers preserve continuity with the owner briefing; they are not new ODR entries. The owner has accepted the directions in the middle column. The right column identifies what remains unsettled. Acceptance of design directions and completion of supplemental inspection are not final contract acceptance or implementation authority.

| Question | Accepted direction and evidence now available | Remaining decision or dependency before affected implementation |
|---|---|---|
| Q-01 — Historical applicability | Apply historical rules only on documentary evidence; otherwise retain unresolved applicability and separate current comparison. Component change dates are now inspected but are not universal session cutoffs | Exact supported rule boundaries and evidence-selection method. No guessed date/model cutoff or automatic exemption |
| Q-02 — Ollama historical identity | Preserve open-weight-model experiments as-is, with no settings changes, retrospective requirements, or mandatory automatic classification. ODR-16 establishes chat titles and conversation IDs as NOT_APPLICABLE; retain unexpected text independently as evidence | Exact historical identity criteria only if a later authorized mapping needs them; title and conversation-ID applicability is settled and must not be reopened |
| Q-03 — Unexpected Ollama ID | ODR-12: preserve the field separately; ChatGPT ID requirement NOT_APPLICABLE; extra ID alone INFORMATIONAL; actual identity conflict referred to owner review | Any component aggregate or versioned compatibility change requires a specific later proposal and authorization. No automatic alteration of existing Verifier behavior |
| Q-04 — Literal versus tolerant interpretation | Literal evidence and component tolerance remain separate; multiple and malformed observations must not be concealed. Index trimming and broad source selection are now observed | Exact lexical tolerances, placeholder recognition, field-boundary and occurrence handling, and compatibility policy for lossy existing outputs |
| Q-05 — Timestamp uncertainty | Preserve precision and uncertainty; no silent UTC inference or discarded precision presented as full agreement; unsupported comparisons remain unresolved. Index and Verifier comparison limitations are now documented | Exact supported precision/time-zone comparison rules, historical exceptions, and treatment of unavailable or ambiguous checks |
| Q-06 — Integration and coverage | Supplemental evidence retained; ODR-13 JSON, ODR-18 exact destination choices, ODR-19 intended independent 0.1.0 versions, and ODR-20 additional scenarios are approved design directions | Candidate acceptance, later integration, future schema dialect/toolchain and production interfaces remain separate. Destination preflight is complete; no destination was created |

No further broad inspection is automatically required. Unknowns may remain explicitly deferred for proposal review; affected implementation must not invent their answers. The owner must separately accept the final contract and authorize an exact implementation stage. Component source changes, database work, canonical integration, and later projects remain outside this documentation revision.

Changing protocol, Prompt #35 requirements/order, timestamps, classification, historical exceptions, source or owner authority, immutability, required workflow, or exporter policy triggers ODR-08 owner approval and synchronized canonical documentation. This proposal does not resolve such questions through code or reinterpretation.

## 11. Validation, loss risk, and disposition

Validation is static: governing-rule and ODR traceability, internal table consistency, explicit distinction of evidence levels, and read-only saved-file/Git checks. No tests or synthetic cases were executed. Runtime and corpus outcomes remain NOT_EVALUATED.

P-01 remains an owner-provided closed and accepted sampled validation. It did not prove every backup, file, historical snapshot, macOS metadata property, complete-system restoration, geographic redundancy, or immunity from physical drive failure. The active ignored workspace is not protected by Git; backup coverage of these new files was not checked. Existing Time Machine and bounded phases remain the accepted loss-risk position. No backup or rollback operation occurred.

Release candidate 0.1.0-rc.1 preserves the accepted semantic baseline and remaining deferrals. Operations B and A authorize only read-only destination preflight and bounded workspace preparation. All original register bytes and the charter remain unchanged. No canonical policy, application, setting, experiment, workbook, SQLite or archive is modified. Owner release acceptance, integration and closeout remain outstanding.


## 12. Initial release-candidate scope and support limits

ODR-17 approves a limited declarative release direction. This candidate consolidates the contract and its subordinate specification, scenarios and authored expectations; it is not a released specification or executable conformance oracle. The exact independent version records are contract 0.1.0/rc.1, projection 0.1.0/rc.1, scenarios 0.1.0/rc.1 and expected results 0.1.0/rc.1. Matching numbers do not merge their identities.

| Supported candidate meaning | Explicit limitation |
|---|---|
| Field-level authority, source discrepancies, missing-value/applicability/evaluation distinctions | No production field-boundary parser, tolerant matching algorithm, or reconstruction from lossy data |
| Exact consequences under identified synthetic premises | Stipulated premises are not observed archive facts or runtime validation |
| Historical evaluation separate from current comparison | No invented dates, automatic exemptions, runtime identity thresholds, fractional tolerances or timezone disambiguation |
| Local Ollama title/ID NOT_APPLICABLE; extra ID alone INFORMATIONAL; actual conflict referred to owner | No settings change, retrospective requirement, reclassification or alteration of preserved experiments |
| Candidate classification and advisory component outputs | No automatic owner disposition, fidelity certification, workbook/SQLite completeness or scholarly reliability |

D-41 retains ID absence without inventing a missing header value. D-42 retains ambiguous header observations without selecting a fallback. D-43 retains local profile applicability and unexpected text while independently recording conflicting provenance and owner review. These consequences apply existing ODR-06/ODR-12/ODR-16 and introduce no new semantic exception.

The structural contract in SEMANTIC_SPECIFICATION.json defines only this candidate's packaging. It uses closed object keys, mandatory members, strict JSON types, explicit value and dependency rules, and case-local payload shapes. Descriptive assertion values are not new universal outcomes. Null requires context and reason; it is never a substitute for an applicability or absence state. No external schema dialect or permanent application interface is adopted.


## Accepted limited release — September 8, 2026

John Blattner accepted the corrected release candidate as limited initial release 0.1.0, preserving ODR-01 through ODR-20 and every explicit deferral. Acceptance is recorded in DECISION_REGISTER.md as an acceptance event, not a new semantic decision. The human-readable contract and normative tables govern interpretation of the subordinate JSON projection, subject to higher governing authority. Production representations remain proposals; release acceptance does not adopt an application API, parser, adapter, or executable conformance engine.

Contract, projection, scenarios, and expected results retain separate 0.1.0 version identities. Current status is RELEASED — LIMITED INITIAL RELEASE. The required intended_release_version fields retain 0.1.0, now accepted; candidate_revision and compatible_contract_candidate_revision retain rc.1 as provenance. Envelope revision is 0.1.0. The owner separately authorized correction of the formerly candidate-only release-metadata constraint. No semantic rule, fixture premise, expected result, applicability rule, or explicit deferral changed.

All 43 cases remain unexecuted synthetic material. Unresolved technical conclusions remain explicitly withheld; owner review is required only for an actual judgment, policy choice, identity conflict, or archival disposition. Locally run Ollama titles and conversation IDs remain NOT_APPLICABLE. Preserve the open-weight-model experiments as-is, with no settings changes or retrospective requirements.

The four canonical destinations are the contract and specification in docs/semantic_contract/ and the two collections in tests/semantic_contract/, relative to the repository root. Artifact names and internal case locators identify package members; references to the decision register, design, and validation report identify supporting evidence retained in the active P-02 workspace. They are not promises of co-location or executable filesystem resolution. Actual placement results are recorded only in CANONICAL_INTEGRATION_PROPOSAL.md and VALIDATION_REPORT.md after verification. P-02 closeout, archival accession, Git publication, and all application or later-project work remain separate.
