# Git Safeguard Exception Specification

## Governing Principle

The ordinary Grand Chronology immutability guard remains unchanged and remains the default. Phase 1 does not authorize an exception, a bypass, or an implementation.

Current safeguards correctly permit additions while rejecting modifications, deletions, renames, or moves involving existing `GC TEXT FILES` transcripts and existing `GC ARCHIVE` records. Root `make git-check`, the local pre-push hook, and CI reinforce this boundary. Any future pathname-succession migration would therefore require a separate, narrow, owner-authorized validator—not a weakened ordinary guard.

## Proposed Exceptional Validator

The future validator would accept one immutable, owner-approved migration-event manifest and reject everything not explicitly enumerated. Required event-level inputs:

1. Approved migration decision and exact authorization record.
2. Approved event ID and manifest SHA-256.
3. Approved original transcript path, byte count, and SHA-256.
4. Verified historical archive-copy path, byte count, and matching SHA-256.
5. Approved replacement path, byte count, and SHA-256.
6. Approved source conversation UUID or explicit unresolved exception.
7. Approved source branch-snapshot relationship.
8. Approved logical-session and rendition relationships.
9. Human fidelity-review record.
10. Explicit owner authorization for this exact event and no other.

## Validation Logic

The validator must:

- operate in addition to, not instead of, ordinary scope and credential checks;
- require a clean approved base revision and exact head/worktree scope;
- compare actual name-status changes with the manifest;
- require the original blob hash at the approved base;
- require the archive copy to exist as an addition and match the original exact bytes;
- require the replacement to match the approved hash and path;
- reject edits to the archive copy, other transcripts, other archive records, canonical documents, applications, workbooks, SQLite artifacts, safeguards, or unrelated files;
- reject unlisted renames, deletions, copies, mode changes, symlinks, submodules, and case-only path transformations;
- verify destination nonexistence or the exact approved succession condition;
- verify the event record and checksum records are additive;
- produce a deterministic report suitable for human review; and
- fail closed on parsing, Git, filesystem, identity, checksum, or authorization ambiguity.

## Invocation and Authority

The exceptional validator must not be reachable through a generic environment flag, ad hoc ignore file, or silent fallback. Invocation should require the explicit event-manifest path and authorization identifier. Its use must be separately recorded. The ordinary pre-push and CI paths continue to reject exceptional transcript changes unless a later owner-approved workflow narrowly integrates verified event manifests.

## Required Tests—Future Only

Offline tests must cover missing authority; wrong base; wrong original, archive, or replacement hash; missing archive copy; unrelated transcript/archive/source changes; multiple events; rename ambiguity; symlink/path escape; case collision; mode-only change; malformed UUID; unresolved branch; repeated manifest; partial event; interrupted event; and a single exact passing fixture. Tests must also prove that ordinary additions remain allowed and existing immutability behavior remains unchanged.

## Recovery

On validation failure, no Git write proceeds. Preserve the report as additive event evidence outside protected transcript folders, restore preference to the historical rendition if needed, and require owner disposition. The validator must never repair or rewrite a transcript.

## Stop Conditions

Stop if the ordinary guard would need weakening, exact event authority is absent, archive-copy identity fails, any unrelated change exists, branch identity is insufficient for the approved decision, or the validator cannot prove a one-to-one relation among original, archive copy, replacement, logical session, and migration event.
