# Executive Decision Memorandum

**To:** Grand Chronology Owner  
**From:** Phase 4 Integration Design Review  
**Date:** July 22, 2026  
**Subject:** Replacement of Superpower ChatGPT Markdown with the Official OpenAI JSON-to-Markdown Converter

## Decision

The validated converter is technically ready to replace Superpower Markdown as the Grand Chronology export foundation for the tested official OpenAI schemas. It is not ready for immediate production adoption or archival writes. The proper decision is **GO for a bounded Phase 5 implementation and validation project; NO-GO for current operational use or `GC TEXT FILES` placement**.

Phase 3 supplies unusually strong technical evidence: 4,901 exact census round trips, stable retained-conversation Markdown, no classification regression, identical observed schema-key and content-type sets across two exports, 653 signature-valid present assets, 32 passing tests, and a passing atomic package gate. The remaining barriers are governance and production controls rather than demonstrated visible-content conversion defects.

## Immediate Adoption Blockers

1. The current converter is an isolated Phase 3 artifact whose manifests expressly state that output is unauthorized for `GC TEXT FILES`.
2. Citation policy must remain fail-closed for 252 July 21 conversations and all six defined citation categories.
3. The two conversations with missing official-export assets require hard refusal, not degraded archive output.
4. File-header media validation should be supplemented by bounded full decoding before production READY.
5. `GC_GUIDELINES.md` still instructs the operator to use Superpower Markdown and to discard the temporary ZIP; both instructions conflict with the proposed source hierarchy and retention policy.
6. A production-owned staging utility, stable Verifier handoff, manual review record, retention unit, path guards, and explicit authorization controls do not yet exist.
7. No authorized live-archive pilot has tested final filename, topic placement, spreadsheet update, or immutable placement as one controlled workflow.

## Required Policy Answers

### Citation-quarantined conversations

They should not be eligible for strict READY or official topic-folder archiving. Exact prose preservation can coexist with degraded citation fidelity; the two judgments must not be conflated. Diagnostic QUARANTINE packages may be retained outside `GC TEXT FILES`. No new citation exception is recommended for initial adoption. A later supplementary-evidence collection would require separate methodology authorization and must never relabel a quarantine output as READY.

### Missing assets
A missing official-export asset requires REFUSED status and no archive-candidate transcript package. The system may retain a refusal receipt identifying the conversation, pointer, ZIP checksum, and source shard. It must not omit, replace, reconstruct, search for, or infer the asset. A later official export may be tested again by exact conversation ID.

### Permanent retention
The permanent evidence unit must contain or link the official ZIP, ZIP checksum, extraction-member inventory or reproducible extraction record, exact conversation ID, converter version and source identity, Markdown, manifest, all asset sidecars, source and destination checksums, converter validation, Verifier result, manual review record, authorization record, final path, and final transcript checksum.

### Manual review
Human review remains necessary for identity reconciliation; visual transcript completeness; citation and asset interpretation; Prompt #35; current timestamp status; filename; topic and model-generation classification; spreadsheet values; and the decision to request archive authorization. Factual or scholarly review is separate and must have its own status.

### Verifier boundary
The Verifier should continue to validate normalized message counts, alternation, canonical prompts, Prompt #35 identity fields, timestamp structure and consistency, terminal archival marker, and summary request. It should not validate official-export provenance, converter exactness, citation fidelity, asset integrity, filename, topic-folder choice, spreadsheet contents, authorization, or factual accuracy. A future headless JSON interface is advisable; its semantics should equal current GUI analysis.

### Superpower disposition
Superpower should be removed or disabled in the Grand Chronology operational browser profile. Existing Superpower JSON and Markdown remain immutable historical or defect evidence. If continuing comparison is useful, the extension should exist only in a separate nonoperational profile whose outputs cannot be confused with official-export derivatives.

## Recommended Phase 5 Authorization

The owner should be asked to authorize exactly the following:

> Authorize Phase 5 to create a production-owned Grand Chronology export-staging utility from a copy of the validated Phase 3 converter; preserve all Phase 1–3 artifacts unchanged; add bounded decoder-level media validation, schema regression controls, refusal receipts, retention manifests, review records, and protected-path guards; optionally add a backward-compatible conversation-ID field to the Runner; optionally add a documented headless single-file JSON interface to the Verifier without changing PASS/FAIL semantics; update the affected application documentation and changelogs; and replace the Superpower-based archival instructions in `GC_GUIDELINES.md` with the approved official OpenAI export workflow. Permit test output only in a newly designated Phase 5 staging area. Do not authorize any write to `GC TEXT FILES`, any spreadsheet, SQLite, an official OpenAI export, Superpower evidence, or the completed Phase 1–3 converter evidence. Do not authorize a live archive pilot, commit, push, branch, or external transmission unless separately stated.

After Phase 5 passes its acceptance suite and preservation comparison, a distinct authorization should be requested for one new, nondefective, strict-READY, Verifier-PASS session and its exact spreadsheet row.
