# Citation Quarantine Policy

## Recommended Default Policy

The default policy is strict and fail-closed: every unresolved citation condition prevents strict `READY` and prevents official Grand Chronology topic-folder acceptance. Neither the converter nor a reviewer may invent, search for, infer, repair, normalize into existence, or substitute a missing URL. Diagnostic output must remain labeled `QUARANTINE`, outside `GC TEXT FILES`, and explicitly unauthorized.

This policy follows the source hierarchy. The official JSON is the visible-content authority. A URL not supplied by the relevant official-export message-level content references is new information, even if a human believes the intended source is obvious.

## Defined Categories

| Category | Meaning | July 21 items | Conversations | Required disposition |
|---|---|---:|---:|---|
| `RAW_INTERNAL_REFERENCE` | A visible internal reference token remains outside a resolvable wrapper. | 7,187 | 204 | QUARANTINE; no READY |
| `SOURCE_CITATION_INVALID_URL_PLACEHOLDER` | A source-like rendered reference contains an invalid-URL placeholder rather than a usable URL. | 6 | 4 | QUARANTINE; no READY |
| `SOURCE_CITATION_WITHOUT_USABLE_URL` | A source citation resolves to visible citation material but no usable URL. | 6 | 3 | QUARANTINE; no READY |
| `UNRESOLVED_WRAPPER_NO_MATCHING_REFERENCE` | The wrapper tokens are parseable but have no matching official content reference. | 507 | 61 | QUARANTINE; no READY |
| `UNRESOLVED_WRAPPER_UNPARSEABLE_TOKEN` | The wrapper body cannot be parsed into supported reference tokens. | 32 | 6 | QUARANTINE; no READY |
| `UNRESOLVED_WRAPPER_NO_CONTENT_REFERENCES` | A wrapper is present but the message supplies no content-reference collection. | 0 observed | 0 observed | QUARANTINE; no READY |

Category conversation counts overlap. The July 21 census contains 7,738 items in 252 unique citation-quarantined conversations.

## Evidence Requirements

Every citation-quarantine item must retain conversation ID, source shard, message index, node ID, role, category, internal token or wrapper, official content-reference context, rendered surface, and the relevant converter version. Aggregate counts are insufficient for manual review.

## Non-Source Tool Annotations

A recognized non-source tool token may be rendered as an explicit italicized tool annotation without quarantine only when the converter's versioned mapping establishes that the token is not a source citation and the rendering makes no source-URL claim. If classification is ambiguous, the item must be quarantined. This is not a missing-citation exception.

## Archive Eligibility

Under the recommended default, citation-quarantined converter derivatives are not eligible anywhere in `GC TEXT FILES` during initial adoption. They may be retained in the converter evidence area as diagnostic packages. The original official ZIP and JSON remain preservable regardless of derivative status.

## Alternatives Considered

### Alternative A — RAW_INTERNAL_REFERENCE supplementary exception

A future policy could allow an exact-content package containing only `RAW_INTERNAL_REFERENCE` findings into a separately governed supplementary evidence collection. It would require:

- `content_fidelity: EXACT`;
- no other citation category;
- complete assets and all media gates;
- Verifier PASS and current timestamp status when applicable;
- a container-level and catalog-level label `CITATION-INCOMPLETE DERIVATIVE—NOT STRICT FIDELITY`;
- an immutable QUARANTINE manifest and retained official ZIP/JSON;
- a distinct folder outside official topic folders; and
- separate methodology and per-record authorization.

This alternative is **not recommended for initial adoption** because it introduces a second archive-eligibility vocabulary before the strict path has been operationally proven.

### Alternative B — Human-supplied citation repair

Reject. Even explicit labeling cannot make a searched or inferred URL part of the original official visible-content record. Such research may appear in an external erratum or scholarly annotation linked to the transcript, never in the converter derivative or strict manifest.

### Alternative C — Preserve invalid visible source labels without links as READY

Reject. This would conflate exact visible prose with citation fidelity and make READY materially ambiguous.

## Policy Decision

Adopt the strict default. Retain QUARANTINE for diagnostics only, implement no waiver capable of yielding READY, and revisit supplementary exceptions only after a successful strict production pilot under separate authorization.
