# Existing Transcript Treatment

## Governing Rule

Every existing `.md` and `.txt` transcript under `GC TEXT FILES` is an immutable preservation record, including records that contain export defects, protocol defects, outdated timestamp conventions, factual errors, broken citations, missing assets, incorrect classification, or incomplete metadata. Phase 4 does not authorize any in-place correction.

## Prohibited Treatment

Do not edit, overwrite, rename, move, delete, reformat, normalize, unlock for modification, or replace an existing transcript. Do not rerun the new converter and place the result over a Superpower-derived transcript. Do not alter a transcript solely to make the Verifier pass, update Prompt #35, repair citations, change a filename timestamp, or restore an asset.

## Additive Corrective Instruments

### Erratum

Use an external erratum for a discrete known defect whose correction can be stated without pretending that the preserved transcript changed. The erratum should identify the original absolute or archive-relative path, SHA-256, conversation ID if known, defect category, evidence, correction statement, author, date, and status.

### Annotation

Use an annotation for interpretive, historiographic, factual, citation, or preservation context. An annotation must distinguish observation from correction and identify its sources independently.

### Superseding derivative

A newly generated official-JSON derivative may be retained outside the existing transcript as technical comparison evidence. It does not replace the original archived transcript and must record the original relationship, official ZIP checksum, conversation ID, converter version, and both transcript hashes. Placement inside `GC TEXT FILES` would require a separately defined classification and authorization.

### Replacement session

When an authentic session cannot satisfy current protocol, create a new canonical 35-prompt session as a separate conversation with a new conversation ID and timestamp. Link it to the earlier record as `REPLACEMENT_SESSION_FOR`; do not describe the original as deleted or corrected.

### Index or spreadsheet metadata

When separately authorized, add Notes or index metadata that records a defect or relationship without changing the transcript. Such metadata is descriptive and must not obscure the original filename and checksum.

## Relationship Record

Every corrective record should contain:

```text
relationship_id
relationship_type: ERRATUM | ANNOTATION | SUPERSEDING_DERIVATIVE | REPLACEMENT_SESSION
original_transcript_path
original_transcript_sha256
original_conversation_id, if known
corrective_record_path
corrective_record_sha256
reason
evidence
author
created_at
review_status
```

The relationship must be discoverable from a stable external catalog or sidecar and, where appropriate, through separately authorized spreadsheet or SQLite metadata. The original transcript remains the archival evidence of what was preserved at its original time.

## Existing Superpower Defects

Existing Superpower Markdown and JSON remain historical or defect evidence. Their weaknesses justify replacing the future operational workflow but do not authorize retroactive repair. A converter-based comparison may document divergence; it may not silently revise the archive.
