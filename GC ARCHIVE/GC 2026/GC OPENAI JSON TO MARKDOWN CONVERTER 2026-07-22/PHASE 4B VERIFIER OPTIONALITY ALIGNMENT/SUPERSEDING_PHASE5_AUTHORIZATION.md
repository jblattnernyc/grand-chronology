# Superseding Phase 5 Authorization Proposal

**Status:** `PROPOSED_NOT_AUTHORIZED`  
**Purpose:** owner review after Phase 4B Verifier Optionality Alignment  
**Effect if approved:** bounded implementation and test authority only  
**Prior Phase 5 authority:** held for supersession; do not use for implementation

## Supersession Rule

If the owner approves this proposal, it supersedes the previously approved Phase 4A Phase 5 authorization prospectively. The completed Phase 4A proposal and the owner's earlier approval remain historical decision evidence, but this document becomes the sole effective Phase 5 implementation authority.

Until this proposal is separately approved, Phase 5 implementation is not authorized.

## Recommended Authorization

> Authorize Phase 5 to create a new production-owned, local command-line application at `GC APPS/GC OPENAI EXPORT STAGER` from a copy of the validated Phase 3 converter source. Preserve the completed Phase 1–4B evidence unchanged and record the copied Phase 3 checksums and new production source identity before modification.
>
> Authorize the Stager to implement only these responsibilities: read and hash an explicitly supplied official OpenAI export ZIP; perform a complete ZIP integrity test; safely extract only into Stager-created read-only working evidence inside the authorized staging root; record the extraction tool, version, recipe, and pre- and post-operation source hashes; inventory every export member and identify the relevant shard and assets; select exactly one explicitly supplied conversation ID by exact equality across all shards; record its source shard and canonical JSON identity; compare the export with validated schema profiles; invoke the copied active-branch and visible-content conversion logic; require an exact ordered visible role-and-content round trip for strict `READY`; preserve the approved citation-quarantine categories; prohibit citation URL invention, search, inference, normalization into existence, substitution, or waiver; require zero citation-quarantine items for strict `READY`; resolve assets only within the same official export; perform source and destination checksums, file-signature validation, and bounded full-decoder validation; hard-refuse missing authoritative assets without a transcript package; prohibit silent asset omission, external retrieval, substitution, reconstruction, transcoding, recompression, repair, or inferred replacement; produce deterministic `READY`, `QUARANTINE`, or `REFUSED` technical records; create no-overwrite evidence packages atomically; enforce protected-root and symlink-resolved path guards; produce complete versioned manifests with every mandatory field required by the effective Phase 4 plus Phase 4B requirements; make completed manifests immutable and link later records additively; produce or link the complete permanent-retention evidence unit; retain append-only lifecycle audit records; verify package inventories and checksums; and prepare incomplete-by-default human-review and acceptance-request records.
>
> Define Stager `READY`, `QUARANTINE`, and `REFUSED` solely through official-export identity, source integrity, conversion fidelity, citation disposition, asset authority, decoder validation, checksums, schema compatibility, package completeness, atomicity, and protected-path controls. Keep protocol review, timestamp convention, session classification, factual review, filename approval, proposed placement, spreadsheet values, and archive authorization as separate fields or records. Permit a faithfully exported draft or other nonofficial conversation to be technically `READY` while remaining human-classified as `DRAFT`, `PROTOCOL_ERROR`, `EXTRA_CHAT`, or another applicable nonofficial status.
>
> Require the Grand Chronology Verifier to remain entirely optional and advisory. Phase 5 shall not modify, import, invoke, launch, test, orchestrate, adapt, emulate, or depend upon the Verifier. No Verifier report, version, interface, `PASS`, or `FAIL` result shall be required for Stager status, package completeness, protocol review, session classification, official status, factual review, acceptance testing, later human consideration, or a future pilot request. Phase 5 may define only a generic optional-advisory-evidence reference list that is valid when empty and does not require a Verifier-shaped record. If a human later links a voluntary advisory report, a source-hash mismatch invalidates only that optional association and never changes the underlying Stager package.
>
> Authorize the reduced command surface `inspect`, `stage`, `verify-package`, and `prepare-review`. `verify-package` shall verify package integrity and provenance and shall not perform Grand Chronology protocol adjudication. `prepare-review` shall populate known technical fields, leave required human judgments incomplete by default, and shall not require optional advisory evidence.
>
> Authorize new source, tests, fixtures, documentation, changelog, version records, schemas, and a nested `AGENTS.md` only inside the new Stager application directory. Authorize test output, implementation evidence, and validation reports only inside `GC ARCHIVE/GC 2026/GC OPENAI JSON TO MARKDOWN CONVERTER 2026-07-22/PHASE 5 STAGING AND VALIDATION`, outside `GC TEXT FILES`, official exports, completed converter evidence, and all other protected locations. Authorize safe synthetic or copied test replicas for path, symlink, corruption, failure-injection, archive-authority, spreadsheet-authority, review-status, optional-evidence, draft-classification, and timestamp-status tests. Require deterministic cleanup limited to Stager-created temporary test paths.
>
> Require a new preimplementation preservation baseline; immutable source and output checksums; pinned and recorded decoder dependencies; no runtime network access; all fifty effective acceptance outcomes as modified by Phase 4B; application documentation consistent with behavior; an independent review of the implementation evidence; and a final preservation comparison proving that protected sources and completed Phase 1–4B evidence remain unchanged. Stop after producing the Phase 5 implementation, acceptance report, independent review record, and preservation comparison.
>
> Retain all fifty identifiers in the completed Phase 4 `requirements.json` and traceability matrix as binding controls, subject to the nine explicit effective deltas in Phase 4B `REQUIREMENTS_DELTA.json`. Retain all fifty acceptance-test identifiers, subject to the seven explicit outcomes in Phase 4B `ACCEPTANCE_TEST_DELTA.md`. Every unaffected Phase 4 and Phase 4A fidelity, provenance, citation, asset, decoder, checksum, schema, atomicity, path-guard, retention, review, authorization, rollback, audit, and external-transmission control remains binding. If this authorization is ambiguous, the stricter unaffected control governs; mandatory Verifier language is governed by Phase 4B.
>
> Do not authorize modification or execution of the existing Runner, Verifier, NLP, MCP Server, `GC_GUIDELINES.md`, root `AGENTS.md`, repository-owned skill, existing application instructions, completed Phase 1–4B artifacts, official OpenAI exports, Superpower evidence, any existing transcript, any spreadsheet, or SQLite. Do not authorize an OpenAI export request, browser automation, ChatGPT cookies or bearer tokens, undocumented ChatGPT backend access, a GUI, a searchable account-wide archive, automatic protocol adjudication, automatic topic or filename approval, factual or scholarly adjudication, Superpower removal, a write to `GC TEXT FILES`, a spreadsheet write, a SQLite write or rebuild, operational adoption, a live pilot, commit, push, branch creation, publication, or external transmission.
>
> Do not incorporate external converter source or add a new third-party runtime dependency unless its immutable source, license, exact use, version, security and maintenance implications, and effect on validated source identity are documented and separately approved. This restriction does not prohibit use of an already approved local decoder dependency when its exact version and validation results are recorded.
>
> After all authorized Phase 5 work passes, request separate authorization before replacing the Superpower-based export procedure or otherwise changing methodology. After any methodology change is separately approved and synchronized, request another distinct authorization before conducting one live pilot. The pilot request must name one new, nondefective, strict-Stager-`READY`, current-timestamp session; include direct recorded protocol confirmation and human official-candidate classification; identify its exact intended final path and exact proposed spreadsheet row; and provide the exact package and transcript checksums. A Verifier report or `PASS` is not required.

## Authorized Write Locations if Approved

Only:

1. A new `GC APPS/GC OPENAI EXPORT STAGER` application directory.
2. `GC ARCHIVE/GC 2026/GC OPENAI JSON TO MARKDOWN CONVERTER 2026-07-22/PHASE 5 STAGING AND VALIDATION`.

The second path is an explicit exception within the converter-project parent. Every preexisting path in that parent remains protected and read-only. No other write location is implied.

## Required Phase 5 Deliverables if Approved

1. Preservation baseline and protected-root inventory.
2. Copied Phase 3 source checksum and provenance record.
3. Stager source and deterministic CLI.
4. Nested application `AGENTS.md`.
5. README, user guidance, changelog, and version record.
6. Unit and integration tests.
7. Safe synthetic or copied fixtures.
8. Decoder dependency and resource-limit record.
9. Schema compatibility record.
10. Evidence-package and refusal-record schemas.
11. Verifier-independence, optional-evidence, and status-separation specification and test evidence.
12. Fifty-outcome effective acceptance report.
13. Effective fifty-requirement traceability report.
14. Independent implementation-evidence review record.
15. Final preservation comparison.
16. Exact later methodology-authorization proposal.
17. Exact later single-session pilot-authorization proposal without a Verifier prerequisite.

## Explicit Non-Authorization

Approval would not mean:

- that the Stager is operationally adopted;
- that any staged transcript is official;
- that Stager `READY` establishes protocol conformance;
- that a `READY` package may enter `GC TEXT FILES`;
- that a draft cannot be technically `READY`;
- that a Verifier result is required;
- that an optional Verifier `PASS` establishes official or factual status;
- that a spreadsheet may be edited;
- that the official ZIP may be deleted;
- that Superpower may be removed;
- that methodology may be changed; or
- that any commit or external publication is permitted.

## Owner Decision

One of the following must be recorded separately:

- `APPROVED_AS_WRITTEN`
- `APPROVED_WITH_ENUMERATED_CHANGES`
- `DECLINED`
- `RETURNED_FOR_REVISION`

No Phase 5 owner decision is recorded by this proposal.
