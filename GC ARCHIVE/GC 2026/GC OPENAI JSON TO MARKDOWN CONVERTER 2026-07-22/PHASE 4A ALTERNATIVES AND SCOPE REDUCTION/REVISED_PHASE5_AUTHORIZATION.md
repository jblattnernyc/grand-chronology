# Revised Phase 5 Authorization Proposal

**Status:** `PROPOSED_NOT_AUTHORIZED`  
**Purpose:** owner review after Phase 4A  
**Effect if approved:** bounded implementation and test authority only

## Recommended Authorization

> Authorize Phase 5 to create a new production-owned, local command-line application at `GC APPS/GC OPENAI EXPORT STAGER` from a copy of the validated Phase 3 converter source. Preserve the completed Phase 1–4A evidence unchanged and record the copied Phase 3 checksums and new production source identity before modification.
>
> Authorize the Stager to implement only these responsibilities: read and hash an explicitly supplied official OpenAI export ZIP; perform a complete ZIP integrity test; safely extract only into Stager-created read-only working evidence inside the authorized staging root; record the extraction tool, version, recipe, and pre- and post-operation source hashes; inventory every export member and identify the relevant shard and assets; select exactly one explicitly supplied conversation ID by exact equality across all shards; record its source shard and canonical JSON identity; compare the export with validated schema profiles; invoke the copied active-branch and visible-content conversion logic; require an exact ordered visible role-and-content round trip for `READY`; preserve the approved citation-quarantine categories; prohibit citation URL invention, search, inference, normalization into existence, substitution, or waiver; require zero citation-quarantine items for `READY`; resolve assets only within the same official export; perform source and destination checksums, file-signature validation, and bounded full-decoder validation; hard-refuse missing authoritative assets without a transcript package; prohibit silent asset omission, external retrieval, substitution, reconstruction, transcoding, recompression, repair, or inferred replacement; produce deterministic `READY`, `QUARANTINE`, or `REFUSED` records; create no-overwrite evidence packages atomically; enforce protected-root and symlink-resolved path guards; produce complete versioned manifests with every field required by Phase 4; make completed manifests immutable and link later records additively; produce or link the complete permanent retention evidence unit; retain append-only lifecycle audit records; verify package inventories and checksums; obtain a read-only handoff result from existing Grand Chronology Verifier analysis semantics without changing Verifier PASS/FAIL rules; compare the Verifier source hash with the manifest Markdown hash; and prepare incomplete-by-default human-review and acceptance-request records.
>
> Authorize new source, tests, fixtures, documentation, changelog, version records, and a nested `AGENTS.md` only inside the new Stager application directory. Authorize test output, implementation evidence, and validation reports only inside `GC ARCHIVE/GC 2026/GC OPENAI JSON TO MARKDOWN CONVERTER 2026-07-22/PHASE 5 STAGING AND VALIDATION`, outside `GC TEXT FILES`, official exports, completed converter evidence, and all other protected locations. Authorize safe synthetic or copied test replicas for path, symlink, corruption, failure-injection, archive-authority, and spreadsheet-authority refusal tests. Require deterministic cleanup limited to Stager-created temporary test paths.
>
> Require a new preimplementation preservation baseline; immutable source and output checksums; pinned and recorded decoder dependencies; no runtime network access; all fifty Phase 4 acceptance outcomes; application documentation consistent with behavior; and a final preservation comparison proving that protected sources and completed Phase 1–4A evidence remain unchanged. Stop after producing the Phase 5 implementation, acceptance report, and preservation comparison.
>
> Retain all fifty requirements in the completed Phase 4 `requirements.json` and traceability matrix as binding implementation and acceptance controls. Only conditional Runner and Verifier source changes, methodology adoption, operational Superpower removal, archive and spreadsheet actions, a live pilot, and routine adoption are deferred. If this authorization is ambiguous, the stricter completed Phase 4 requirement and failure behavior govern.
>
> Do not authorize modification of the existing Runner, Verifier, NLP, MCP Server, `GC_GUIDELINES.md`, root `AGENTS.md`, existing application instructions, completed Phase 1–4A artifacts, official OpenAI exports, Superpower evidence, any existing transcript, any spreadsheet, or SQLite. Do not authorize an OpenAI export request, browser automation, ChatGPT cookies or bearer tokens, undocumented ChatGPT backend access, a GUI, a searchable account-wide archive, automatic topic or filename approval, factual or scholarly adjudication, Superpower removal, a write to `GC TEXT FILES`, a spreadsheet write, a SQLite write or rebuild, operational adoption, a live pilot, commit, push, branch creation, publication, or external transmission.
>
> Do not incorporate external converter source or add a new third-party runtime dependency unless its immutable source, license, exact use, version, security and maintenance implications, and effect on validated source identity are documented and separately approved. This restriction does not prohibit use of an already approved local decoder dependency when its exact version and validation results are recorded.
>
> After all authorized Phase 5 work passes, request separate authorization before changing methodology. After any methodology change is separately approved and synchronized, request another distinct authorization before conducting one live pilot. The pilot request must name one new, nondefective, strict-`READY`, Verifier-`PASS`, current-timestamp session, its exact intended final path, and its exact spreadsheet row.

## Authorized Write Locations if Approved

Only:

1. A new `GC APPS/GC OPENAI EXPORT STAGER` application directory.
2. `GC ARCHIVE/GC 2026/GC OPENAI JSON TO MARKDOWN CONVERTER 2026-07-22/PHASE 5 STAGING AND VALIDATION`.

The second path is a new explicit exception within the converter-project parent. Every preexisting file and directory in that parent remains protected and read-only. No other write location is implied.

## Required Phase 5 Deliverables if Approved

1. Preservation baseline and protected-root inventory.
2. Copied Phase 3 source checksum record.
3. Stager source and deterministic CLI.
4. Nested application `AGENTS.md`.
5. README, user guidance, changelog, and version record.
6. Unit and integration tests.
7. Safe synthetic or copied fixtures.
8. Decoder dependency and resource-limit record.
9. Schema compatibility record.
10. Evidence-package and refusal-record schemas.
11. Verifier handoff specification and test evidence.
12. Fifty-outcome acceptance report.
13. Final preservation comparison.
14. Exact later methodology-authorization proposal.
15. Exact later single-session pilot-authorization proposal.

## Explicit Non-Authorization

Approval of this proposal would not mean:

- that the Stager is operationally adopted;
- that any staged transcript is an official transcript;
- that a `READY` package may enter `GC TEXT FILES`;
- that Verifier `PASS` establishes factual correctness;
- that a spreadsheet may be edited;
- that the official ZIP may be deleted;
- that Superpower may be removed;
- that methodology may be changed; or
- that any commit or external publication is permitted.

## Owner Decision

One of the following should be recorded separately:

- `APPROVED_AS_WRITTEN`
- `APPROVED_WITH_ENUMERATED_CHANGES`
- `DECLINED`
- `RETURNED_FOR_REVISION`

No owner decision is recorded by this proposal.
