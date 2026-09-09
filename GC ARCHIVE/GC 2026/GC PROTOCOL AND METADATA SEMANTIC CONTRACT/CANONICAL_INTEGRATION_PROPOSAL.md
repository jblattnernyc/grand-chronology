# P-02 — Release-Readiness and Canonical Integration Proposal

**Status:** RELEASED — LIMITED INITIAL RELEASE  
**Created:** September 7, 2026  
**Revised:** September 8, 2026 — limited release 0.1.0; candidate provenance rc.1  
**Repository baseline:** main at `790d3d2f88472a4592bd777df69f6a9b438477b9`  
**Authorized active workspace:** `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC PROTOCOL AND METADATA SEMANTIC CONTRACT`

**Accepted release:** Contract, projection, scenarios, and expected results each have independent version 0.1.0. John Blattner accepted the corrected limited release on September 8, 2026. Required candidate fields retain rc.1 as provenance.

**Release-history reading rule:** Earlier stage-specific statements below about candidate preparation, outstanding acceptance, or lack of integration authority describe the preceding authorization and are superseded only as to release/operation status by the dated release record at the end. Accepted semantic rules, proposed production representations, inspection limits, and explicit deferrals retain their stated meaning. The current operations record acceptance and authorize four canonical copies; they do not implement applications or amend higher governing policy.

## 1. Accepted work, current scope, and recommended release boundary

John Blattner accepted the Gate 3 draft 4 design baseline and the corrected bounded draft package, then approved the four release design directions recorded as ODR-17 through ODR-20. This candidate preparation revises the eight expressly authorized noncharter files. All preceding register bytes, the charter, and the accepted D-01 through D-40 JSON records are preserved; the candidate itself remains subject to owner review.

ODR-17 approves the initial release direction limited to the human-readable semantic contract, its subordinate declarative JSON projection, and labeled synthetic scenarios with authored expected results. Production parsing, automatic historical classification, executed component conformance, runtime assurance and exhaustive corpus coverage remain excluded. Operation A prepares candidate 0.1.0-rc.1; the exact candidate is not released or owner accepted.

The human-readable contract and normative tables remain interpretively authoritative (ODR-01/ODR-13). The projection must not silently determine new policy. Original evidence, derived interpretations, missing-value state, applicability, evaluation coverage, source discrepancies, advisory results, and owner disposition remain distinct (ODR-02/ODR-06/ODR-07/ODR-11). A machine outcome does not determine archival status or scholarly reliability.

ODR-16 settles chat titles and conversation IDs as NOT_APPLICABLE to locally run Ollama sessions. Preserve the open-weight-model experiments as-is without settings changes, retrospective requirements, fabricated metadata, or mandatory automatic classification. Unexpected title/ID text remains evidence; an extra ID alone is INFORMATIONAL, while actual identity conflict requires owner review (ODR-12). These accepted principles are not reopened.

Current Operation A permits exact release-candidate revisions to the eight existing noncharter files, including appended ODR-17 through ODR-20. The charter remains unchanged. Operation B was read-only and completed first. No permanent placement, canonical edit, application operation, setting change or closeout action is authorized.

## 2. Permanent-location recommendations and approval boundaries

The paths below are approved design destinations (ODR-18). Operation B found docs, docs/semantic_contract, tests and tests/semantic_contract absent, with all four target files absent and not tracked or ignored. No case collision, symbolic link, nested repository or applicable nested AGENTS.md was found. Root governing documents and the repository-owned skill were read completely. These observations are point-in-time preflight results, not creation or integration authority; repeat checks before any later placement.

| Material | Exact recommended destination | Decision and operational status |
|---|---|---|
| Continuing normative contract | `/Users/john-blattner/Documents/GRAND CHRONOLOGY/docs/semantic_contract/SEMANTIC_CONTRACT.md` | APPROVED DESIGN CHOICE (ODR-18); ABSENCE VERIFIED BY OPERATION B; NO INTEGRATION AUTHORITY. Keeps shared active documentation outside the archive and ignored project workspace |
| Subordinate JSON projection | `/Users/john-blattner/Documents/GRAND CHRONOLOGY/docs/semantic_contract/SEMANTIC_SPECIFICATION.json` | APPROVED DESIGN CHOICE (ODR-18); ABSENCE VERIFIED BY OPERATION B; NO INTEGRATION AUTHORITY. Co-location makes interpretive authority explicit without imposing runtime sharing |
| Shared synthetic corpus | `/Users/john-blattner/Documents/GRAND CHRONOLOGY/tests/semantic_contract/SYNTHETIC_FIXTURES.json` | Parent directory choice approved by ODR-14; exact filename approved by ODR-18; absent and not ignored under Operation B; no integration authority |
| Shared expected results | `/Users/john-blattner/Documents/GRAND CHRONOLOGY/tests/semantic_contract/EXPECTED_RESULTS.json` | Same approved parent choice; exact filename approved by ODR-18; absent and not ignored under Operation B; integration still requires separate authority |

ODR-18 approves retaining SYNTHETIC_FIXTURES.json and EXPECTED_RESULTS.json as the two collection filenames at the approved shared destination. No new per-case files are introduced. Continuing source must not reside solely in GC ARCHIVE or the ignored project workspace. Later authorized integration should create approved continuing-source copies while preserving complete workspace evidence for eventual separate accession; no such copying or movement occurs now.

## 3. Completed supplemental inspection and remaining coverage limits

The following nine additional files were inspected as text under the subsequent supplemental authorization, together with the index and MCP AGENTS.md files. This table records completed inspection, not a request to repeat it. No new source inspection occurs in this documentation revision.

| Exact inspected path | Basis for identification | Question addressed by completed static inspection |
|---|---|---|
| `GC TEXT FILES/GC INDEX/build_gc_text_index.py` | Index AGENTS.md, File Responsibilities | Determine actual metadata extraction, absence-only fallback, historical handling, and quality representation |
| `GC TEXT FILES/GC INDEX/gc_schema.sql` | Index AGENTS.md | Establish actual field/storage constraints before any semantic mapping |
| `GC TEXT FILES/GC INDEX/gc_queries.sql` | Index AGENTS.md | Identify downstream interpretation of existing fields |
| `GC TEXT FILES/GC INDEX/README.md` | Index AGENTS.md, Authority | Documented schema and extraction semantics |
| `GC TEXT FILES/GC INDEX/USER_GUIDE.md` | Index AGENTS.md, Authority | User-facing interpretation |
| `GC TEXT FILES/GC INDEX/CHANGELOG.md` | Index AGENTS.md, Authority | Documented versioned changes, without assuming session cutoffs |
| `GC APPS/GC MCP SERVER/src/gc_mcp_server/server.py` | MCP AGENTS.md and authorized launcher import | Inspect exposed result semantics and registration rather than infer them from launcher |
| `GC APPS/GC MCP SERVER/src/gc_mcp_server/index_store.py` | MCP AGENTS.md, Implementation Targets | Inspect catalog value forwarding and compatibility surface |
| `GC APPS/GC MCP SERVER/src/gc_mcp_server/verifier_adapter.py` | MCP AGENTS.md, Implementation Targets | Inspect advisory-output mapping and coverage |

The supplemental inspection established ID-fallback behavior and its placement/recognition limitations; nullable storage without dedicated provenance states; path-derived classification; extraction-quality meanings; full-text metadata selection; weaker index timestamp validation; mixed session-date derivation; historical Ollama inference; MCP catalog forwarding; and compact Verifier diagnostic omissions. Contract findings F-10 through F-20 record the distinctions and source references.

Database access, source-integrity checks, configuration, and transcript pairing delegate to modules outside the authorized list. Those modules, test sources, databases, and transcript payloads remain uninspected. Do not claim complete runtime enforcement or corpus impact. Further inspection is optional until an exact dependent implementation or assurance claim requires it, and would need separate path-specific authority. No broad source expansion or repeated completed inspection is proposed.

## 4. Release-candidate prerequisites and acceptance criteria

The following release-readiness criteria originated in planning and now guide review of candidate 0.1.0-rc.1. The package supplies 13 dimensions, ten states, typed outcomes, source-authority tables, 14 semantic-rule summaries, structural definitions, 43 scenarios and 43 authored expectation records. Counts establish inventory, not full semantic coverage; candidate acceptance remains outstanding.

| Area | Remaining work recommended before initial release | Acceptance criterion and limit |
|---|---|---|
| Projection structure | Document exact keys, required/optional members, value types, allowed states, null-with-reason conventions, and how evidence locators differ from Q dependencies | Every current artifact can be interpreted without guessing structural meaning; no permanent application API or database schema is implied |
| Rule traceability | Tie every release-supported rule and expected assertion to an exact contract section/table and applicable ODR; identify assumptions explicitly | No machine rule adds a requirement, suppresses a discrepancy, or fills a deferred rule by inference |
| Evaluation semantics | Preserve D-01 unevaluated fidelity, D-35 unresolved fidelity, D-36 unavailable evidence versus future mapping policy, and D-40 established absence coverage | Unknown is neither false nor absent; parsing policy cannot recover an unavailable observation from lossy output |
| Version and status conventions | Independent 0.1.0/rc.1 records and compatible-contract references prepared under ODR-19 | Intended versions are approved design choices; the candidate remains unreleased and future compatibility conventions remain deferred |
| Validation specification | Define an exact, bounded package validation procedure and record what it checks | JSON validity, reference integrity, coverage, and manual semantic review are distinguished from executing a component or proving parser correctness |
| Supported scope | Publish a release support table: supported exact consequence, premise-stipulated scenario, evidence-limited result, and policy-deferred result | Every unsupported conclusion remains explicitly withheld; no claim of full archive or application conformance |
| Release acceptance | Present the exact candidate versions, file inventory, remaining limitations, and validation results to the owner | Only explicit owner acceptance establishes release status; draft acceptance does not do so |

ODR-19 approves intended initial version 0.1.0 independently for contract, projection, scenarios and expected results. All current records use candidate revision rc.1 and remain RELEASE CANDIDATE — NOT RELEASED. Future compatibility conventions and external schema/toolchain choices remain deferred; candidate structural definitions do not create an application API.

## 5. Fixture adequacy, expansion recommendations, and validation limits

The accepted 40 scenarios are adequate for the reviewed, stated isolated consequences. Stipulated premises are legitimate within that scope; they are not evidence of real session behavior or substitutes for future parser fixtures. All payloads remain invented and labeled. No actual transcript, identifier, workbook, or database is needed for these recommendations.

| Coverage group | Present adequacy | Recommended release treatment |
|---|---|---|
| D-01–D-06: structure, intent, fidelity, classification candidates | Supports isolated consequences under declared premises; no complete 35-prompt payload is provided | Retain as structured scenarios. Full source parsing and direct human export-fidelity workflow tests remain outside the proposed initial release |
| D-07–D-17 and D-40: ID evidence and absence | Represents agreement, discrepancy, genuine absence, defects, unavailable/unevaluated evidence, and current completeness | Keep corrected D-40 coverage premise. Add only clearly bounded variants if claiming broader fallback coverage; do not infer production field recognition |
| D-18–D-21 and D-43: local sessions | Explicit/stipulated historical identity, unexpected title/ID preservation, and the separately established attribution conflict in D-43 are represented | Keep ODR-16 settled. D-43 already supplies the additional actual-identity-conflict synthetic variant, distinct from unexpected ID text alone. Technical dependencies remain explicitly withheld and require owner review only when an actual judgment, policy choice, identity conflict, or archival disposition requires it. No broader coverage or runtime claim, inspection, or reclassification of experiments follows. |
| D-22–D-30: historical/current timestamps | Represents historical premises, whole-second examples, conflicts, and explicit precision/timezone holds | D-29 currently covers weekday only; D-30 combines unavailable-zone and ambiguity. Either expand isolated variants later or state those narrower limits prominently |
| D-31–D-40: placement, derived counts, downstream/advisory boundaries | Supports distinct raw/derived evidence and advisory limitations, including corrected D-35/D-36 | Preserve independent observations and scope; no application adapter or production compatibility result is implied |

ODR-20 and Operation A authorize D-41 (missing header identifier), D-42 (ambiguous header identifiers) and D-43 (actual identity conflict in an established locally run Ollama scenario). These have been prepared in the existing collection files with matching expectations. The accepted D-01 through D-40 case records remain unchanged. No broader branch-completeness or runtime claim follows from 43-case coverage.

Three new synthetic cases have been created within the authorized workspace only; none has been executed. The package remains unsuitable as an executable production conformance oracle. A later parser/adaptor validation effort would require full payloads, implementation-specific evidence, and separately authorized code and execution scope.

## 6. Deferred dependencies: what they block and what may remain unsupported

| Dependency | Supported position and release recommendation | Work blocked until resolution |
|---|---|---|
| Q-01 historical cutoffs and evidence selection | Retain evidence-backed historical premises and unknown applicability; an initial bounded release need not name real cutoffs | Automatic selection of actual historical rules or claims that a date/model folder establishes applicability |
| Q-02 historical identity thresholds | Preserve explicit or stipulated provenance; ambiguous identity remains unresolved. ODR-16 applicability itself is settled | Automatic historical profile inference from particular runtime signals |
| Q-03 component compatibility | Preserve original advisory results and interfaces as evidence; no aggregate mapping is released | Changes to PASS/FAIL, application diagnostics, consumer interfaces, or legacy result meanings |
| Q-04 lexical, placeholder, boundary, occurrence and mapping detail | Case-local declared placeholders and isolated evidence states may be retained; D-36 evidence loss is a separate limitation | General production parsing/tolerance rules or precise reconstruction from lossy results |
| Q-05 timestamp precision/timezone edges | Retain whole-second stipulated examples and explicit unsupported comparisons | General fractional tolerance, daylight-saving disambiguation, unavailable-zone resolution, or historical timestamp exceptions |
| Q-06 packaging and destinations | JSON, exact destinations, intended independent 0.1.0 versions and limited scope are approved design choices; candidate structural definitions are prepared | Candidate acceptance, integration and future production schema/interface/toolchain decisions remain outstanding |

The approved limited release direction leaves Q-01 through Q-05 dependent behavior unsupported; this is not a finding that those questions are resolved. Missing evidence remains missing even after policy is settled. Exact destination choices are approved and their absence was verified in Operation B; repeat path checks and separate integration authority are still required before continuing-source placement.

## 7. Canonical synchronization and evidence required before exact edits

The following needs follow from the existing evidence ledger and ODR-08. They identify candidate documentation scope, not approved edits or currently verified file contents. All listed paths are relative to `/Users/john-blattner/Documents/GRAND CHRONOLOGY/`.

| Exact known document paths | Supported synchronization need | Remaining prerequisite |
|---|---|---|
| `GC_GUIDELINES.md`; `AGENTS.md` | Shared contract authority/cross-reference and ODR-16 title/ID inapplicability; preserve owner authority, immutability and settings | Separately authorize current read-only review and exact wording preparation before canonical edits; no canonical amendment is asserted completed |
| `PLANS.md`; `skills/grand-chronology/SKILL.md` | Accurate P-02 status, release/source references and routing if needed | Keep roadmap nonauthorizing; inspect current wording under exact later authority |
| `USER_GUIDE.md` | Potential project-level explanation of contract scope and optional advisory tools | This source was not inspected in Gate 3; separately authorized inspection is necessary before exact recommendations |
| `GC APPS/GC RUNNER/README.md`; `GC APPS/GC RUNNER/CHANGELOG.md`; `GC APPS/GC RUNNER/AGENTS.md` | Preparation/progress versus session completeness (F-01/F-02) | Documentation-only implications are known; inspect current affected wording before a patch; no Runner feature or settings change |
| `GC APPS/GC VERIFIER/README.md`; `GC APPS/GC VERIFIER/USER_GUIDE.md`; `GC APPS/GC VERIFIER/CHANGELOG.md`; `GC APPS/GC VERIFIER/AGENTS.md` | Advisory status, existing parsing coverage, and separation from accepted semantic meaning (F-03–F-09) | Do not document proposed behavior as already implemented; component alignment remains separate |
| `GC APPS/GC MCP SERVER/README.md`; `GC APPS/GC MCP SERVER/USER_GUIDE.md`; `GC APPS/GC MCP SERVER/CHANGELOG.md`; `GC APPS/GC MCP SERVER/AGENTS.md` | Catalog forwarding and compact advisory-output limits (F-10/F-19) | Exact edits require bounded documentation review; uninspected runtime delegates remain outside assurance |
| `GC TEXT FILES/GC INDEX/AGENTS.md`; `GC TEXT FILES/GC INDEX/README.md`; `GC TEXT FILES/GC INDEX/USER_GUIDE.md`; `GC TEXT FILES/GC INDEX/CHANGELOG.md` | Extraction quality versus conformance, provenance limits, and closed-exception wording (F-11–F-18/F-20) | Current wording review and approved documentation-only edits; no SQL execution, schema migration, rebuild, or reopening of a closed workflow |

Select the smallest applicable subset for any later authorization; this table is not authority for broad inspection. No exact canonical patch is supportable from stale or uninspected text alone. ODR-16 synchronization concerns documentation meaning, not settings changes, new local sessions, or retrospective record edits. If a proposed patch changes methodology beyond accepted decisions, stop for the specific owner decision rather than treating it as component maintenance.

## 8. Exact boundaries for subsequent authorizations

The following sequence is recommended, not authorized by this proposal.

1. **Owner design decisions completed:** ODR-17 through ODR-20 record the limited scope, exact destinations, independent versions and additional scenarios. Existing principles and remaining technical deferrals are preserved.
2. **Workspace release-candidate preparation completed under Operation A:** the eight authorized files are revised, the charter is unchanged, and 43 cases are aligned. Owner review of the exact candidate remains outstanding; preparation is not release acceptance.
3. **Destination preflight completed under Operation B:** all four destination files and their proposed parent directories were absent; no nested instructions existed at the four permitted instruction paths. Canonical wording review beyond the root governing reads remains a later separately scoped operation, and paths must be rechecked before integration.
4. **Canonical integration:** after candidate acceptance and exact patch review, separately authorize only the four approved destination files from section 2 and an explicit list of canonical-document edits. Define directory creation, source-copy preservation, compatibility limits and authorized verification. This does not authorize applications, SQLite, archival movement, or Git staging/publication.
5. **Closeout and accession:** only after the accepted outcome and continuing source are established, authorize closeout records and then review them before any separately authorized accession. File names for an accession inventory/checksum manifest must be specified at that stage; create neither now.

No parser, adapter, GUI, MCP tool, runtime-sharing architecture, application patch, or executable fixture harness is designed for implementation here. P-03 index schema/atomic rebuild and P-04 application alignment remain separate undertakings. GC NLP, the private Draft Runner, workbook reconciliation, documentation-architecture projects, and other later work remain excluded.

## 9. Terminal disposition, preservation, and loss risk

P-02 is not closed. Before closeout, the owner must accept an explicit terminal outcome, release or limited-deliverable status, continuing active-source location, remaining limitations, and relevant validation. Prepare TERMINAL_REPORT.md and the expected accession inventory/checksum manifest only under exact later closeout authority. If the project ends without integration, do not imply successful canonical deployment; obtain an explicit owner terminal disposition and address continuing-source requirements before accession.

After complete closeout review and owner acceptance, accession requires separate authority for the exact destination `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC YYYY/GC PROTOCOL AND METADATA SEMANTIC CONTRACT`, substituting the actual accession year only when authorized. Verify ordinary paths and collision-free placement; move the complete accepted workspace once and verify it against its accepted inventory. No destination was inspected or created here. Immutable filesystem flags and Git staging, commit, and push remain distinct, separately authorized operations. Do not unlock or reopen an accessioned workspace for development.

Existing transcripts and tracked archive records remain immutable. No workbook, SQLite, exporter, browser, source conversation, public-edition material, or preserved experiment is operated. Existing filename and exporter-preservation rules remain unchanged.

The owner-provided P-01 baseline remains closed, accepted sampled confidence. It did not prove every backup, file, historical snapshot, macOS metadata property, complete-system restoration, geographic redundancy, or immunity from physical drive failure. The existing Time Machine arrangement and bounded phases remain the loss-risk position (ODR-10). The active ignored workspace is not protected by Git. P-01 and Time Machine were neither inspected nor operated; no backup coverage or exact rollback guarantee is claimed.

## 10. Current validation and stop conditions

Current preflight confirmed the exact ordinary repository/workspace, nine nonempty regular files, no symbolic links or nested repository, main at the authorized HEAD, clean tracked/staged Git state and the unchanged exact local exclusion. Operation A revised only the eight authorized files. Saved checks preserved the entire original register prefix, charter bytes and accepted 40-case JSON records, confirmed the exact nine-file inventory, and verified unchanged branch/HEAD and ignored/untracked/unstaged status.

Validation consists of static consistency, decision/evidence traceability, clear recommendation versus acceptance status, explicit dependency limits, and read-only saved-document/Git checks. No JSON or fixture semantics were executed; no test, build, Makefile, application, network operation or project-code import ran. Only existing workspace documents and previously inspected evidence were used. An outside-tree filesystem audit is not claimed; Git checks and the exact bounded write operations support the stated preservation scope.

Stop on repository identity/HEAD/branch mismatch, unexpected changes, path ambiguity, symbolic links, governing conflict, or any need to write outside the authorized files or inspect additional evidence. Missing future evidence is reported as a dependency, not silently obtained. Proposed future operations must stop on unsupported policy assumptions, unavailable required source evidence, or an occupied/unapproved destination rather than expanding authority.

This release-candidate proposal is ready for owner review. Approved design choices and completed destination preflight are recorded separately from outstanding release acceptance, canonical integration, P-02 closeout and later-project operations.


## 11. Current release-candidate disposition

ODR-17 through ODR-20 are accepted design directions, not owner acceptance of the candidate. Operation B passed before Operation A. The eight revised workspace files remain untracked and ignored; no destination directory or file was created. Section 4 identifies readiness criteria; the candidate now supplies local structural definitions, independent version records and 43 scenarios, with validation reported in VALIDATION_REPORT.md. Further runtime and canonical documentation work remains dependent on separate exact authorization. Prior stage statements in preserved register and charter records remain historical evidence.


## Accepted limited release — September 8, 2026

John Blattner accepted the corrected release candidate as limited initial release 0.1.0, preserving ODR-01 through ODR-20 and every explicit deferral. Acceptance is recorded in DECISION_REGISTER.md as an acceptance event, not a new semantic decision. The human-readable contract and normative tables govern interpretation of the subordinate JSON projection, subject to higher governing authority. Production representations remain proposals; release acceptance does not adopt an application API, parser, adapter, or executable conformance engine.

Contract, projection, scenarios, and expected results retain separate 0.1.0 version identities. Current status is RELEASED — LIMITED INITIAL RELEASE. The required intended_release_version fields retain 0.1.0, now accepted; candidate_revision and compatible_contract_candidate_revision retain rc.1 as provenance. Envelope revision is 0.1.0. The owner separately authorized correction of the formerly candidate-only release-metadata constraint. No semantic rule, fixture premise, expected result, applicability rule, or explicit deferral changed.

All 43 cases remain unexecuted synthetic material. Unresolved technical conclusions remain explicitly withheld; owner review is required only for an actual judgment, policy choice, identity conflict, or archival disposition. Locally run Ollama titles and conversation IDs remain NOT_APPLICABLE. Preserve the open-weight-model experiments as-is, with no settings changes or retrospective requirements.

The four canonical destinations are the contract and specification in docs/semantic_contract/ and the two collections in tests/semantic_contract/, relative to the repository root. Artifact names and internal case locators identify package members; references to the decision register, design, and validation report identify supporting evidence retained in the active P-02 workspace. They are not promises of co-location or executable filesystem resolution. Actual placement results are recorded only in CANONICAL_INTEGRATION_PROPOSAL.md and VALIDATION_REPORT.md after verification. P-02 closeout, archival accession, Git publication, and all application or later-project work remain separate.

## Current Operation A — acceptance recording

The preceding uses of Operation A and Operation B describe the historical candidate-preparation and destination-preflight stages. Under the current separate authorization, Operation A records release acceptance and updates only the eight permitted noncharter workspace documents; Operation B will create the four approved canonical copies only after Operation A verification. No root-policy or component-document edits are authorized. Destination preflight passed again: docs, docs/semantic_contract, tests, tests/semantic_contract, and all four target files were absent; there were no case collisions, symbolic links, or applicable nested instructions. This section records authorization and preflight, not completed integration.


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
