# Grand Chronology: Agentic AI Evaluation Plan

**Project owner:** John Blattner  
**Prepared by:** OpenAI Codex  
**Created:** October 22, 2026  
**Status:** Proposed plan; no pilot or deployment authorized by this document  
**Workspace:** `GC AGENTIC AI ASSESSMENT - 2026-10-22`  
**Planning basis:** [Grand Chronology Agentic AI Assessment — October 22, 2026](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC AGENTIC AI ASSESSMENT - 2026-10-22/Grand Chronology Agentic AI Assessment - 2026-10-22.md>)

## 1. Purpose and intended result

Determine whether selective subagent assistance improves the quality or efficiency of Grand Chronology research and review enough to justify continued use.

The recommended operating model is one supervised primary Codex agent, supported when useful by narrowly assigned subagents. The evaluation should produce a documented owner decision to adopt selected practices, revise the approach, or retain single-agent work. A decision against broader adoption is a valid successful outcome.

This plan concerns auxiliary research and review. It does not replace the official 35-prompt conversation, change the canonical methodology, or establish a permanent autonomous production system.

## 2. Current position

| Item | Established status |
|---|---|
| Repository assessment | Completed and saved; owner acceptance has not been recorded |
| Supervised agent use | Already established through Codex project work |
| Historical subagent use | Explicitly documented in the July 24, 2026 independent implementation-evidence review |
| Persistent multi-agent deployment | Not established by the assessment |
| Autorunner | Dormant; no execution, testing, development, or reactivation authorized |
| GC NLP development | Paused; this plan does not resume it |
| Proposed pilot | Not selected, authorized, or executed |
| Configuration and installation | No changes proposed for the initial pilot |

The assessment's inventory and screening results remain dated evidence. They are not a continuously updated catalog and should not be rewritten merely because this plan or later deliverables are added.

## 3. Scope and authority

The present request authorizes preparation of this plan in the existing assessment workspace. Future work must remain within its actual owner authorization; retaining a proposed task in this document does not authorize its execution.

The governing order remains the canonical [GC_GUIDELINES.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC_GUIDELINES.md>), root [AGENTS.md](</Users/john-blattner/Documents/GRAND CHRONOLOGY/AGENTS.md>), and applicable component instructions. Historical records provide evidence, not renewed operational authority.

The initial pilot should permit reading selected files and writing named analytical deliverables in this workspace. It should exclude source changes, browser control, official-session generation, export, transcript placement, workbook editing, SQLite rebuilding, publication, Git mutations, and scheduling. External research, if included, must be identified in the pilot proposal and authorized as part of that task.

No additional confirmation is required for steps already covered by an explicit pilot authorization. New authority is necessary only when the intended action exceeds that scope or requires an unresolved material decision.

## 4. Roles and responsibilities

| Role | Responsibility | Boundary |
|---|---|---|
| John Blattner | Select or accept the pilot scope, authorize execution, assess usefulness, and decide future adoption | Retains required human review and project decisions |
| Primary agent | Define assignments, coordinate work, inspect supporting evidence, reconcile findings, and prepare the final report | Sole writer of pilot deliverables unless the owner expressly assigns otherwise |
| Chronology and claims subagent | Compare the selected sessions' dates, sequences, explanations, and substantive claims | Read-only; reports evidence and uncertainty without changing records |
| Sources and uncertainty subagent | Examine citations, attribution, qualification, and the distinction between assertions and support | Read-only; does not infer factual truth from agreement between AI transcripts |

Use no more than two subagents initially. Do not permit further delegation during the pilot. A role labeled “read-only” is an instruction, not proof of technical isolation; the primary agent must identify actual permissions and tool access before execution.

## 5. Phased work plan

### Phase 0 — Assessment and planning

**Status:** Assessment completed; this plan prepared for owner review.

Retain the completed assessment and its supporting records. Document the proposed evaluation without altering canonical policies or creating an operational agent configuration.

**Completion condition:** The plan states the objective, proposed phases, authority boundaries, evaluation method, and outstanding decisions. Owner acceptance must not be inferred from document creation.

### Phase 1 — Prepare a concrete pilot proposal

**Status:** Proposed; requires a subsequent task instruction.

Select two archived sessions on the same subject, preferably from different model generations, with sufficient overlap for a meaningful comparison. Identify their exact paths, conversation identities where available, dates, classification, and relevant passages. Explain any differences in prompt protocol, model, settings, or source availability that limit comparison.

Define one bounded research question, such as whether the sessions differ materially in chronology, evidentiary support, or treatment of uncertainty. Specify whether the task compares internal content only or includes external factual verification. An internal comparison must not be presented as an independent fact-check.

Prepare `PILOT_PROPOSAL.md` with:

- Exact source files and the rationale for selecting them.
- The comparison question and exclusions.
- The primary-agent and two subagent assignments.
- Permitted tools, write destination, and actual isolation limitations.
- A single-agent baseline method and common evaluation rubric.
- Proposed time and usage limits, reporting expectations, and stop conditions.

**Completion condition:** The owner has a concrete, bounded proposal to authorize or revise. Do not start the pilot merely because its proposal is complete.

### Phase 2 — Execute one bounded pilot

**Status:** Not authorized or started.

After explicit authorization, confirm that the selected sources and governing instructions still match the proposal. Record source hashes for the small selected corpus if appropriate; a new repository-wide inventory is unnecessary.

Obtain a single-agent baseline and a delegated result against the same predetermined rubric. Where feasible, keep the assignments separate and withhold the baseline's findings from the delegated run until both outputs are complete. If this separation cannot be achieved, record the limitation rather than describing the comparison as independent or controlled.

Give each subagent a distinct question and require exact file references, supported findings, unresolved issues, and limitations. The primary agent must examine the cited evidence and reconcile disagreements. Agreement among agents is not itself corroboration.

Prepare one `PILOT_REPORT.md` containing the reconciled findings and a compact comparison with the baseline. Record available usage and elapsed-time evidence; leave unavailable measures explicitly unmeasured. Ask the owner to record review effort and usefulness rather than estimating those quantities on the owner's behalf.

**Completion condition:** The authorized report is complete, references are inspectable, source preservation is checked, and all limitations are explicit. Successful report preparation does not imply that delegation proved beneficial.

### Phase 3 — Decide whether to extend evaluation

**Status:** Conditional on the first pilot and owner direction.

If the initial result is useful, consider two additional bounded tasks: a documentation consistency review and an independent review of an already completed, authorized application change. Do not execute paused components or reinterpret static review as permission to resume development.

Use the same evaluation rubric, adjusting task-specific evidence requirements before execution. Retain unsuccessful results and false positives as part of the evaluation.

Prepare a consolidated `EVALUATION_AND_RECOMMENDATION.md` after the authorized trial set. Recommend selective adoption, revision and retesting, or continued single-agent work.

**Completion condition:** The owner can judge whether benefits recur across tasks. Three tasks provide practical evidence, not statistically conclusive proof of general superiority.

### Phase 4 — Adopt only demonstrated practices

**Status:** Optional future work; no implementation authority granted.

If the owner chooses adoption, first describe the exact change: a reusable task prompt, a skill refinement, or a narrowly scoped custom-agent configuration. Favor the least complex approach that meets the demonstrated need.

Any implementation proposal must identify its canonical destination, permissions, validation, maintenance responsibility, and withdrawal procedure. Keep one accountable coordinator and exclusive ownership of mutable files. Permanent configuration, installation, scheduling, and expenditure require authority covering those actions.

**Completion condition:** Only explicitly authorized changes are implemented and validated. An adoption recommendation alone is not deployment.

## 6. Evaluation criteria

| Measure | Method | Interpretation |
|---|---|---|
| Preservation and authority | Check selected source identity and review actions against authorized scope | Any unauthorized mutation or action requires stopping affected work and owner disposition |
| Evidence traceability | Verify each accepted finding against its cited passage or source | Every accepted finding must be supported; discard or qualify unsupported claims |
| Material additional findings | Identify useful, verified findings absent from the baseline | Count substantive differences, not wording variations or duplicate observations |
| Owner review effort | Owner records minutes spent evaluating and correcting each result | Do not substitute model estimates for observed owner effort |
| Elapsed time | Record start and completion consistently | Separate execution time from waiting for owner input |
| Usage | Record available token or account-usage information | Missing measurements remain unknown; do not invent dollar costs |
| Coordination burden | Record duplicated work, conflicting conclusions, and reconciliation effort | Evaluate the complete workflow, not subagent speed alone |

For a three-task evaluation, the assessment proposes continuation only when there are no unauthorized actions, all accepted findings are traceable, no material authority conflict remains unresolved, and at least two tasks demonstrate either approximately **20% lower owner review effort** or a material additional verified finding.

Where baseline review time is positive, calculate review-effort reduction as:

`100 × (baseline review minutes − delegated review minutes) / baseline review minutes`

A zero or unmeasured baseline does not support a percentage calculation. The 20% threshold is a proposed decision rule, not an established performance claim, and should be settled before execution. One successful pilot may justify another trial; it does not establish the three-task criterion.

## 7. Stop conditions and handling of uncertainty

Stop affected work if source identity is uncertain, a requested operation exceeds authorization, a tool would write to protected material, or a material instruction conflict cannot be resolved. Report the exact issue and preserve completed valid work.

If delegation tools are unavailable, return that limitation rather than silently substituting an ordinary second response and calling it a subagent run. If the available environment cannot enforce read-only access, disclose that distinction in the proposal and use the permitted constrained approach.

Unsupported factual claims should be marked unresolved or excluded. They do not automatically invalidate unrelated supported findings. Exceeding an agreed time or usage limit should end further work at that boundary and produce an appropriately qualified partial result.

## 8. Deliverables and recordkeeping

| Deliverable | Status | Purpose |
|---|---|---|
| Assessment report and supporting inventory | Existing | Evidence and recommendations underlying the plan |
| `PLANS.md` | Prepared by the present request | Phases, responsibilities, criteria, and boundaries |
| `PILOT_PROPOSAL.md` | Proposed | Exact reviewable scope for the first trial |
| `PILOT_REPORT.md` | Conditional on execution authority | Results, baseline comparison, and limitations |
| `EVALUATION_AND_RECOMMENDATION.md` | Conditional on extended evaluation | Consolidated adoption decision support |
| Closeout record | Deferred until the undertaking reaches a terminal disposition | Outcome, limitations, preservation purpose, and any continuing source location |

Avoid generating additional manifests or logs unless they serve a concrete verification need. Keep assessment and pilot outputs outside official transcript folders. Preserve existing assessment evidence; subsequent findings should identify their own date and scope.

## 9. Completion and archival disposition

The planning deliverable is complete when this document has been checked against the assessment and current project boundaries. The broader undertaking concludes only after the owner determines the final scope and accepts its actual outcome. Do not describe a declined deployment as a failed assessment.

Before any later accession, complete the closeout record and applicable eligibility checks. Archival movement, filesystem protection changes, Git staging, committing, and pushing remain distinct operations requiring applicable authority. This active workspace must not be committed at its development path.

The private remote does not protect this untracked workspace. Independent backup may be appropriate if the evaluation becomes lengthy; it is not a prerequisite for the presently authorized planning task.

## 10. Immediate next decision

The recommended next step is owner authorization to prepare the concrete **read-only two-session pilot proposal** described in Phase 1. Session selection and detailed assignments remain proposal work. Subagent execution remains deferred until that concrete scope is authorized.

## Revision history

| Date | Change | Authority and effect |
|---|---|---|
| October 22, 2026 | Initial plan prepared | Owner requested a professional `PLANS.md`; preparation does not authorize pilot execution or deployment |
