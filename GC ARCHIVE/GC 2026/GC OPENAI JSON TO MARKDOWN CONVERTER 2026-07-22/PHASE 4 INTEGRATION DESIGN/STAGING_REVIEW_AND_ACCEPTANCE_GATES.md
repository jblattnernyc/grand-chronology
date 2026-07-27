# Staging, Review, and Acceptance Gates

## Gate Principle

Archive acceptance is conjunctive. Every mandatory gate must pass independently. No later gate cures an earlier failure, and no single status represents all dimensions.

| Gate | Required evidence | Pass condition | Failure disposition | Owner |
|---|---|---|---|---|
| G0 Authorization boundary | Phase and target authorization record | Work stays within authorized staging; no protected write | Stop as unauthorized | Owner / tool guard |
| G1 Conversation identity | Recorded ID and official JSON match | Exactly one exact ID plus contextual confirmation | REFUSED | Operator / stager |
| G2 ZIP preservation | ZIP SHA-256, size, integrity test | Checksum stable and integrity test passes | REFUSED | Export custodian |
| G3 Source immutability | Pre/post ZIP, shard, and asset hashes | All unchanged | REFUSED; incident | Stager |
| G4 Schema compatibility | Versioned schema profile | No unsupported visible shape or unvalidated schema change | REFUSED | Converter maintainer |
| G5 Visible-content fidelity | Round-trip diagnostics | `content_fidelity: EXACT` | REFUSED | Converter |
| G6 Citation fidelity | Per-item inventory | Zero quarantine items; `citation_fidelity: PRESERVED` | QUARANTINE or REFUSED | Converter |
| G7 Asset completeness | Pointer and sidecar inventory | Every visible pointer resolved to official-export bytes | REFUSED | Converter |
| G8 Media integrity | Header, declared type, decoder, hashes | All match and full decoding passes | REFUSED | Converter / decoder |
| G9 Atomic package | Package manifest and destination history | New complete destination; no partial state | REFUSED | Stager |
| G10 Package review | Manual review record | Markdown, manifest, citations, and assets approved without edits | Remain staged | Reviewer |
| G11 Verifier protocol | Verifier JSON and source hash | PASS and hash equals manifest Markdown hash | Not official eligible | Verifier / reviewer |
| G12 Timestamp currency | Verifier timestamp classification | `current` for a new official session | Not official eligible | Reviewer |
| G13 Metadata quality | Filename, topic, spreadsheet proposal | Unique valid filename, correct folder, complete row | Remain staged | Archivist |
| G14 Scholarly status | Independent status field | Explicit value recorded; no inferred accuracy | Remain unlabeled as accurate | Scholarly reviewer |
| G15 Archive authorization | Target-specific approval | Package hash and final path explicitly authorized | No write | Owner |
| G16 Placement integrity | Final checksum | New final file equals staged SHA-256 | Stop; incident | Archivist |
| G17 Spreadsheet authorization | Workbook-specific approval | Exact row values authorized | No spreadsheet write | Owner |
| G18 Retention completeness | Evidence-unit inventory | All permanent components present and checksums pass | Reconciliation required | Custodian |

## Outcome Interpretation

### READY

READY is only a converter-package status. It means the converter's strict content, citation, asset, media, checksum, and packaging gates passed. It does not mean the Verifier passed, the timestamp is current, the filename or folder is correct, the spreadsheet is authorized, the contents are factually accurate, or the transcript may be placed.

### QUARANTINE

QUARANTINE is a diagnostic derivative. It must display its non-archival status in the manifest, package-level review interface, and catalog. It may not be copied, renamed, or manually edited into READY. The recommended production default permits QUARANTINE only for citation diagnostics; source, schema, content, asset, media, decoder, and checksum failures should be REFUSED.

### REFUSED

REFUSED produces no archive-candidate transcript package. A separate refusal receipt may record the failure without pretending that a complete derivative exists. Missing assets are always REFUSED.

## Manual Review Checklist

The retained review must confirm:

- exact conversation ID and intended session identity;
- official ZIP and source checksums;
- converter identity and manifest completeness;
- Markdown beginning, ending, role order, Prompt #35, and no apparent truncation;
- zero citation quarantine and traceable rendered URLs;
- complete asset set, media matches, decoder passes, and visible correspondence;
- Verifier PASS and source-hash equality;
- current timestamp convention for a new official session;
- valid unique filename derived from Prompt #35 Eastern Time;
- model-generation, topic, and official/supplementary classification;
- exact spreadsheet proposal;
- separate factual-review status;
- authorization identifiers; and
- retention-unit completeness.
