# P-02 — Expected Accession Inventory

**Preparation date:** September 8, 2026  
**Status:** EXPECTED INVENTORY — CLOSEOUT PACKAGE AWAITING OWNER ACCEPTANCE  
**Source workspace:** /Users/john-blattner/Documents/GRAND CHRONOLOGY/GC PROTOCOL AND METADATA SEMANTIC CONTRACT  
**Expected inventory:** Twelve ordinary, nonempty regular files; no subdirectories.

This inventory defines the complete proposed workspace evidence package. It is not accession authority, proof of placement, or owner acceptance of closeout. No archival destination is selected, inspected, or created by this record. The actual accession year and exact destination require later authorization and fresh checks.

## Exact workspace inventory

Names are exact paths relative to the source workspace. Each entry is a regular file.

| Relative filename | Preservation role | SHA-256 coverage |
|---|---|---|
| `CANONICAL_INTEGRATION_PROPOSAL.md` | Planning history, approved destinations, and completed integration record. | Included in EXPECTED_ACCESSION_CHECKSUMS.sha256 |
| `DECISION_REGISTER.md` | ODR-01 through ODR-20, acceptance records, and authorization provenance. | Included in EXPECTED_ACCESSION_CHECKSUMS.sha256 |
| `EXPECTED_ACCESSION_CHECKSUMS.sha256` | SHA-256 manifest covering the other eleven files; intentionally excludes itself. | Excluded from its own manifest to avoid self-reference |
| `EXPECTED_ACCESSION_INVENTORY.md` | Complete twelve-file expected workspace inventory, including itself and the manifest. | Included in EXPECTED_ACCESSION_CHECKSUMS.sha256 |
| `EXPECTED_RESULTS.json` | Workspace evidence copy of 43 authored expectations and explicit holds. | Included in EXPECTED_ACCESSION_CHECKSUMS.sha256 |
| `SEMANTIC_CONTRACT.md` | Workspace evidence copy of accepted normative limited release 0.1.0. | Included in EXPECTED_ACCESSION_CHECKSUMS.sha256 |
| `SEMANTIC_SPECIFICATION.json` | Workspace evidence copy of subordinate declarative release 0.1.0. | Included in EXPECTED_ACCESSION_CHECKSUMS.sha256 |
| `SEMANTIC_SPECIFICATION_DESIGN.md` | Structural design, synthetic-case descriptions, and implementation boundaries. | Included in EXPECTED_ACCESSION_CHECKSUMS.sha256 |
| `SYNTHETIC_FIXTURES.json` | Workspace evidence copy of 43 invented cases; no executed fixture results. | Included in EXPECTED_ACCESSION_CHECKSUMS.sha256 |
| `TERMINAL_REPORT.md` | Recommended terminal disposition, outcome, limitations, and acceptance boundary. | Included in EXPECTED_ACCESSION_CHECKSUMS.sha256 |
| `VALIDATION_REPORT.md` | Bounded preparation, correction, release, and integration validation history. | Included in EXPECTED_ACCESSION_CHECKSUMS.sha256 |
| `WORKSPACE_CHARTER.md` | Owner-accepted Gate 0 charter and historical Gate 1 record. | Included in EXPECTED_ACCESSION_CHECKSUMS.sha256 |

## Continuing source outside this inventory

The four continuing canonical files are SEMANTIC_CONTRACT.md and SEMANTIC_SPECIFICATION.json in /Users/john-blattner/Documents/GRAND CHRONOLOGY/docs/semantic_contract/, and SYNTHETIC_FIXTURES.json and EXPECTED_RESULTS.json in /Users/john-blattner/Documents/GRAND CHRONOLOGY/tests/semantic_contract/. They remain outside the workspace inventory and are not moved or modified by closeout preparation. Their corresponding workspace copies preserve the accepted project outcome and were compared byte-for-byte. The archive must not become the active maintenance location.

## Manifest construction and verification

Finalize TERMINAL_REPORT.md and this inventory first. EXPECTED_ACCESSION_CHECKSUMS.sha256 contains exactly eleven lines, ordered by exact relative filename. Each line contains the lowercase SHA-256 digest, two spaces, and the filename. It covers the nine original workspace files, TERMINAL_REPORT.md, and EXPECTED_ACCESSION_INVENTORY.md. The manifest is listed in this inventory but deliberately has no self-checksum; otherwise updating the manifest would invalidate its own digest.

Verify exact twelve-file inventory agreement separately from eleven-file checksum coverage. Reread saved bytes and recompute every listed digest. Verify all nine original files and all four canonical files remain unchanged. A later accession check must preserve and verify this accepted manifest as part of the complete package; its self-exclusion is not permission to omit or replace it.

No temporary files, caches, dependencies, bytecode, executables, application bundles, disk images, subdirectories, symbolic links, or nested repository belong in this package. Stop on any extra or missing entry, filename ambiguity, special file, checksum mismatch, or changed original. Do not perform cleanup or expand scope automatically.
