# AGENTS.md

## Scope

This file governs:

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC OPENAI EXPORT STAGER`

It inherits, in order:

1. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC_GUIDELINES.md`
2. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/AGENTS.md`
3. the approved Phase 4B superseding Phase 5 authorization
4. this file

Higher authority prevails.

## Mission

The Grand Chronology OpenAI Export Stager is a local, deterministic,
command-line application for inspecting an explicitly supplied official OpenAI
export ZIP, selecting exactly one conversation by exact ID, creating a
fidelity-controlled evidence package, verifying that package, and preparing an
incomplete human-review record.

It is not an archive writer, protocol adjudicator, factual reviewer, official
session classifier, browser automation tool, or account-wide search system.

## Authorized Commands

The public command surface is limited to:

- `inspect`
- `stage`
- `verify-package`
- `prepare-review`

Every command requires explicit input and output destinations. No fixed
official-export default is permitted.

## Non-Negotiable Invariants

1. Never write under `GC TEXT FILES`.
2. Never modify an official export ZIP or extracted official-export source.
3. Never overwrite an existing output file or package directory.
4. Resolve and validate symlink targets before any write.
5. Write only to the Stager application directory during development or to the
   explicitly authorized Phase 5 staging/evidence root during tests and use.
6. Select by exact conversation-ID equality across all discovered shards and
   require exactly one match.
7. Reuse the copied Phase 3 active-visible-branch and rendering logic.
8. Require exact ordered visible role-and-content round-trip fidelity for
   `READY`.
9. Preserve all six citation-quarantine categories and require zero
   quarantine items for `READY`.
10. Never invent, infer, search for, retrieve, repair, substitute, or normalize
    a citation URL into existence.
11. Resolve assets only from the same export; never omit, retrieve, substitute,
    reconstruct, transcode, recompress, repair, or infer a replacement.
12. Missing authoritative visible assets produce `REFUSED` and no transcript
    package.
13. Validate every present asset through signature, size, SHA-256, and bounded
    full decoding at both source and destination.
14. Completed manifests are immutable. Later verification and review records
    are additive sidecars.
15. Retain append-only lifecycle audit records.
16. `READY`, `QUARANTINE`, and `REFUSED` are mutually exclusive technical
    outcomes and never imply official status or archive authorization.
17. Maintain separate technical, protocol-review, timestamp, classification,
    factual-review, and archive-authorization fields.

## Grand Chronology Verifier Prohibition

The Stager must not modify, import, invoke, launch, test, orchestrate, adapt,
emulate, or depend upon the Grand Chronology Verifier.

No Verifier-shaped schema, version, report, `PASS`, `FAIL`, or
`source_sha256` field is required. A generic `optional_advisory_evidence` list
is valid when empty. A mismatched optional evidence reference invalidates only
that association and never changes the Stager package.

Do not reproduce Grand Chronology protocol PASS/FAIL logic. Method-neutral
human review remains outside the technical Stager status.

## Runtime and Dependency Policy

- Runtime operation must be local and network-independent.
- Do not import HTTP clients or implement external-service calls.
- Use only the Python standard library and the already approved local Pillow
  decoder.
- Record the exact Python, Pillow, and decoder backend identities and the
  enforced resource limits.
- If Pillow is unavailable, any asset-bearing conversation must be refused as
  `ASSET_DECODER_UNAVAILABLE`; no replacement dependency may be installed
  without separate authorization.

## Source Provenance

`phase3_source_snapshot` is an immutable, checksum-identical copy of the
validated Phase 3 production source. Never edit it.

`src/gc_openai_export_stager/converter_core.py` began as a checksum-identical
working copy. Production changes must preserve the copied Phase 3 conversion
semantics and record a distinct Stager source identity and version.

## Testing

Tests must use only synthetic or copied fixtures and program-created temporary
paths within the authorized Phase 5 staging root. Never target a real archive,
spreadsheet, SQLite database, official export, or protected evidence path to
prove refusal behavior.

Tests must be deterministic, local, cleanup-bounded, and must not import or
execute the Grand Chronology Verifier.

## Documentation and Change Control

Behavior changes require synchronized updates to:

- `README.md`
- `USER_GUIDE.md`
- `CHANGELOG.md`
- `VERSION.json`
- affected schemas
- tests

Phase 5 implementation does not authorize methodology changes or operational
adoption.

## Definition of Done

The component is complete only when:

1. all unit and integration tests pass;
2. all fifty effective acceptance outcomes have evidence;
3. all fifty effective requirements are traced;
4. package and refusal schemas validate through tests;
5. an independent read-only implementation-evidence review is complete;
6. protected sources compare equal to the preimplementation baseline; and
7. no Verifier code was changed or executed.

