# Grand Chronology OpenAI Export Stager User Guide

## 1. Purpose and Boundary

The Stager converts one exact conversation from an official OpenAI export ZIP
into a durable technical-evidence package. It is not an archival-placement
application and is not a protocol, classification, filename, topic, spreadsheet,
or factual-review authority.

The operator must supply:

1. the absolute path to the official export ZIP;
2. the exact conversation ID; and
3. a new output destination inside the authorized Phase 5 staging root.

Selection uses exact ID equality across every discovered conversation shard.
Titles, dates, approximate text, and partial identifiers are never substitutes.

## 2. Recommended Sequence

### 2.1 Inspect

Use `inspect` to record ZIP integrity, the complete member inventory, shard
discovery, exact selection identity, canonical conversation JSON identity,
associated visible assets, and schema-profile comparison. Inspection does not
transform or package the conversation and therefore records
`stager_status: NOT_STAGED`.

### 2.2 Stage

Use `stage` only after confirming the exact ID. The command:

1. hashes and integrity-tests the ZIP;
2. extracts it through a bounded streaming recipe into program-created working
   evidence;
3. makes extracted evidence read-only before analysis;
4. selects exactly one matching conversation across all shards;
5. compares the observed schema to the validated July 6 and July 21 profiles;
6. reconstructs the active visible branch from `current_node`;
7. validates ordered role-and-content round-trip fidelity;
8. applies all six citation-quarantine categories;
9. resolves assets only from the same export;
10. validates asset signatures, complete decoder streams, limits, sizes, and
    SHA-256 copies;
11. creates an atomic, no-overwrite package; and
12. removes only its program-created temporary extraction and construction
    paths.

The official ZIP is never modified.

### 2.3 Verify Package

Use `verify-package` to compare the checksum inventory with every package file,
verify all file hashes and package-inventory row metadata, reject symlinks and
unexpected directories, validate the manifest schema, reconcile transcript and
asset hashes, rehash and integrity-test the retained ZIP and every member,
reconfirm the exact selected conversation and canonical JSON identity,
independently regenerate the Markdown and conversion evidence, repeat bounded
source and destination decoder validation, recompute technical status, bind the
lifecycle record to the manifest and transcript, confirm the
archive-authorization boundary, and confirm completed package immutability.

### 2.4 Prepare Review

Use `prepare-review` to populate known technical evidence and create a human
review template. Required human fields remain incomplete. The acceptance request
is explicitly unrequested and unauthorized.

## 3. Status Separation

The following dimensions are independent:

| Field | Meaning |
|---|---|
| `stager_status` | Technical Stager outcome only |
| `conversion_fidelity_status` | Ordered visible role-and-content fidelity |
| `citation_status` | Citation provenance and quarantine condition |
| `asset_status` | Same-export asset completeness and decoder validation |
| `package_integrity_status` | Evidence-unit checksum and inventory state |
| `protocol_review_status` | Human direct session-record review |
| `timestamp_convention_status` | Human direct timestamp review |
| `session_classification` | Human classification such as DRAFT |
| `factual_review_status` | Human scholarly review |
| `archive_authorization_status` | Separate owner authorization state |
| `optional_advisory_evidence` | Generic, optional linked evidence; valid empty |

A faithfully transformed draft may be technically `READY` and human-classified
as `DRAFT`. `READY` never means protocol-complete, official, factually reliable,
or archive-authorized.

A voluntarily linked generic advisory record must identify an absolute record
path inside the authorized Phase 5 evidence root, its verified SHA-256, and the
SHA-256 of the Markdown it analyzed. An invalid record hash or analyzed-source
hash invalidates only the optional association. An empty list remains valid.

## 4. Citation Rules

Strict `READY` requires zero items in all six categories:

1. `RAW_INTERNAL_REFERENCE`
2. `SOURCE_CITATION_INVALID_URL_PLACEHOLDER`
3. `SOURCE_CITATION_WITHOUT_USABLE_URL`
4. `UNRESOLVED_WRAPPER_NO_MATCHING_REFERENCE`
5. `UNRESOLVED_WRAPPER_UNPARSEABLE_TOKEN`
6. `UNRESOLVED_WRAPPER_NO_CONTENT_REFERENCES`

The Stager never invents, searches for, infers, substitutes, or waives a citation
URL. Recognized non-source tool annotations remain explicitly non-source.

## 5. Asset Rules

Only bytes contained in the same official export are authoritative. A visible
asset must resolve to one export member, have an original declared media type,
match a recognized signature, decode completely within recorded limits, and
produce an unchanged destination copy.

Missing or invalid authoritative assets cause refusal and no transcript package.
The Stager performs no external retrieval, omission, substitution,
reconstruction, repair, transcoding, recompression, or inferred replacement.

Asset-bearing operation refuses if the approved Pillow decoder is unavailable.

## 6. Evidence Retention and Corrections

Completed packages and their manifests are read-only. The package ZIP identity,
member inventory, extraction recipe, source shard identity, canonical JSON
identity, conversion evidence, asset evidence, lifecycle creation record,
package inventory, and checksum inventory provide the permanent evidence unit
or immutable links to retained source authority.

Later review, lifecycle, reconciliation, correction, or acceptance records must
be additive. They must not modify a completed package or preserved record.
On the validated macOS runtime, every completed package path receives an
explicit owner deny ACL and every package file receives a read-only mode. The
deny ACL is used because the local macOS File Provider did not preserve
`UF_IMMUTABLE`; it did preserve and enforce the deny ACL. Verification rejects
a missing ACL, any writable path or owner-writable file, any symlink, and any
unlisted file or directory. It also regenerates the derivative from the
retained ZIP, so a coherently rewritten local checksum inventory cannot validate
out-of-source content.

## 7. Human Review and Later Authorization

Direct review of the session record—not an application prerequisite—determines
protocol conformance, timestamp currency, session classification, filename,
topic placement, spreadsheet values, factual review, and any later archive
request.

Phase 5 does not authorize:

- methodology adoption;
- a live pilot;
- writing `GC TEXT FILES`;
- opening or editing a project spreadsheet;
- operational adoption; or
- archival placement.

Those actions require the separate authorizations preserved with the Phase 5
validation evidence.
