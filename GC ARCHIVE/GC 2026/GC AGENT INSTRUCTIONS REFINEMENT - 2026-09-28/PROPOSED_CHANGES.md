# Exact implementation proposal

**Status: PROPOSED — NOT APPLIED.** Review this document with [the exact diff](PROPOSED_CHANGES.diff) and [requirement mapping](REQUIREMENT_MAPPING.md). Approval of this proposal has not been received.

## Recommended decision

Approve one instruction and validation-support revision consisting of the six replacement files, four new references, and two new checker/test files listed below. Retain all canonical methodology, exporter requirements, archival safeguards, and application behavior. The proposal does not amend GC_GUIDELINES.md or any component-local instruction.

## Exact file set

| ID | Canonical target | Exact candidate | Treatment |
|---|---|---|---|
| P1 | skills/grand-chronology/SKILL.md | [Full replacement](PROPOSED_FILES/skills/grand-chronology/SKILL.md) | Short description, route table, essential boundaries, completion; specialized content moves to references. |
| P2 | skills/grand-chronology/agents/openai.yaml | [Full replacement](PROPOSED_FILES/skills/grand-chronology/agents/openai.yaml) | Changes only default_prompt; preserves discovery policy and other metadata. |
| P3 | AGENTS.md | [Full replacement](PROPOSED_FILES/AGENTS.md) | Routes full session and exporter contracts to canonical sections; preserves remaining rules; clarifies completion and paused development. |
| P4 | README.md | [Full replacement](PROPOSED_FILES/README.md) | Replaces one skill-description paragraph. |
| P5 | USER_GUIDE.md | [Full replacement](PROPOSED_FILES/USER_GUIDE.md) | Five bounded passage replacements covering filenames, preservation, recovery authority, and actual check scope. |
| N1 | skills/grand-chronology/references/session-review.md | [New file](PROPOSED_FILES/skills/grand-chronology/references/session-review.md) | Existing assessment, preparation, classification, and scholarly guidance, with repaired cross-references. |
| N2 | skills/grand-chronology/references/spreadsheets.md | [New file](PROPOSED_FILES/skills/grand-chronology/references/spreadsheets.md) | Existing workbook and TSV guidance retained verbatim below a short scope introduction. |
| N3 | skills/grand-chronology/references/workspaces.md | [New file](PROPOSED_FILES/skills/grand-chronology/references/workspaces.md) | Existing creation and accession guidance retained verbatim below a canonical-reading introduction. |
| N4 | skills/grand-chronology/references/maintenance.md | [New file](PROPOSED_FILES/skills/grand-chronology/references/maintenance.md) | Existing index/application/recovery/validation guidance retained; owner pause is stated explicitly. |
| P6 | Makefile | [Full replacement](PROPOSED_FILES/Makefile) | Adds only `skill-docs-check`; all existing targets and aggregate dependencies remain unchanged. |
| N5 | skills/grand-chronology/scripts/check_docs.py | [New checker](PROPOSED_FILES/skills/grand-chronology/scripts/check_docs.py) | Fixed-scope standard-library file, link, heading, discovery, stale-path, and metadata-convention checks. |
| N6 | skills/grand-chronology/scripts/test_check_docs.py | [New tests](PROPOSED_FILES/skills/grand-chronology/scripts/test_check_docs.py) | Eleven synthetic positive/negative tests; temporary fixtures only. |

The complete candidate files, rather than this summary, specify the exact proposed text. PROPOSAL_MANIFEST.json records their hashes and original hashes. The diff is for review; do not apply it blindly or use it to overwrite changed inputs.

## Editorial reorganization

- The skill's authority, preservation, and completion blocks remain verbatim.
- Specialized skill instructions are retained in four discoverable references. Two internal references in session guidance are rewritten to point to their new destinations.
- Detailed exporter rules already held in the canonical guidelines are replaced by an explicit complete-chapter reading route and concise operation boundaries. No second exporter manual is created.
- Root AGENTS.md stops reproducing the entire prompt list, metadata schema, and exporter procedure. Its routes name the canonical sections; its concise session requirements, human review, historical closures, and operation boundaries remain visible.
- Existing root sections not identified in the diff remain byte-for-byte unchanged, including Git policy, directory rules, application responsibilities, quality gates, and definitions of done.
- YAML default_prompt supports the user's requested task instead of framing every invocation as an audit. No automatic invocation policy changes.

## Clarifications requiring owner review of exact wording

These are intended to express existing policy, not create new permission:

1. Authorized implementation includes relevant documentation, permitted validation, and repair of failures introduced by the change. Material choices and separately authorized operations still require direction. Human acceptance cannot be inferred.
2. The user guide applies the exact exporter filename/collision policy instead of a blanket timestamp-leading rule.
3. The user guide states current append-only archive protection in place of a broad removal exception.
4. Network recovery retains express authority and prerequisites; a missing authorization is reported as pending validation.
5. Documentation-only checks are distinguished from aggregate application checks. Root make check is accurately described, including credential checks.

## Owner-directed status recording

The new paused-development wording records John Blattner's instruction in this conversation: GC NLP and all GC Autorunners are paused and excluded from edits, execution, testing, and reactivation. Shared descriptions and historical commands remain context, not authorization. A later explicit owner instruction is needed to resume work. No local paused-component files or historical dispositions are rewritten.

This is a current-status synchronization, separately identified from editorial moves. Approving the candidates would adopt the exact shared-document wording; it would not authorize component work.

## No substantive methodology or operational-policy expansion proposed

The 35 prompts, Prompt #35, timestamps, human comparison, immutable records, exporter settings, exact filenames, component boundaries, archival taxonomy, and operational authorization remain controlling. No model-dependent relaxation is proposed. GC_GUIDELINES.md remains unchanged. Application versions and executable behavior remain unchanged.

## Deferred ideas

- Component-local NLP, Autorunner, MCP, and index instruction changes are not included. NLP/Autorunners remain paused; the other proposed clarifications can be assessed under a later specific scope if needed.
- Production index rebuild versus source completion is not redefined here; current canonical and component requirements remain controlling.
- No broad rewrite of historical evidence, P-06 records, or guidelines.
- No new application tests, personal skill activation, or benchmark infrastructure. The owner-authorized extension adds a standalone documentation-check target and synthetic checker tests; existing check recipes and aggregate dependencies are unchanged.

## Later implementation sequence, if expressly authorized

1. Verify the manifest and reconfirm every original canonical hash. Stop for reconciliation on a changed input, new target collision, symlink, or case-only ambiguity.
2. Confirm the target reference filenames remain absent and all canonical target paths are the intended regular files.
3. Apply only the twelve accepted files at their canonical paths. Preserve baseline copies and unrelated user work. Do not edit the proposal in place to conceal a departure from the accepted candidate hashes.
4. Run the focused skill documentation target, synthetic checker tests when its source changes, and the skill frontmatter validator within authority. Do not run aggregate make check, paused-component tests, applications, production operations, or Git mutations.
5. Compare saved canonical bytes with accepted candidates. Report discrepancies and material limitations. Update workspace validation and closeout records to the actual result.
6. Obtain owner acceptance before any separately authorized accession. Do not infer Git authority from implementation or accession.

## Review considerations

- Four references reduce initial skill loading, but their combined content remains available when needed. No performance gain has been measured.
- Safety-critical boundaries intentionally remain repeated at the root and skill entry points.
- The main skill retains complete-guideline reading for methodology or policy changes; routine tasks follow relevant routes.
- This proposal phase does not prove application correctness, export fidelity, corpus agreement, or autonomous agent behavior.

## Revision 2 — authorized validation support

Revision 1 is preserved in PROPOSAL_REVISIONS/01-initial. This revision adds the Makefile baseline, P6, N5, N6, and a maintenance-reference section containing the tested validator procedure. The checker uses only the standard library and performs no writes, subprocesses, application access, database operations, or network requests. Its tests use program-created temporary fixtures. Its explicit scope is inline Markdown links and ATX heading fragments in the maintained skill files; it is not a general Markdown/YAML validator or policy audit.

PyYAML 6.0.3 was supplied by uv 0.12.19 in a temporary isolated no-cache environment using the existing Python 3.14.5 interpreter. The bundled validator now passes, and interface YAML was separately parsed and checked. No dependency was installed into a shared Python environment and no new Python runtime was downloaded. Details and the exact argv are in VALIDATOR_RUN.json. This resolves the earlier missing-dependency limitation; historical failure evidence remains in revision 1.

The helper and Makefile are executable maintenance-support additions, explicitly distinguished from editorial instruction changes. They do not change application behavior or authorize production operations. The entire updated proposal still awaits canonical implementation authorization.
