# Final P-03 closeout proposal

Prepared September 16, 2026, for John Blattner.

**Disposition: CEASED — experimental results preserved; no canonical integration.**

**Status: final approval proposal prepared; no cleanup or archival placement performed.**

## Recommended decision

Accept P-03 as a ceased experiment with incomplete successor validation. Deliberately preserve all 1,026 inventoried runtime regular files (54,756,861 bytes) as fixed historical evidence, together with reports, source, tests, reference packages, and prior results. Retain their original relative paths and bytes. Remove only the exact empty trees, links, and operational exclusions below after approval and fresh checks. Move each completed workspace once to its exact destination.

This preserves the observed state without further development, testing, selective database disposal, or investigation of reappearance. It does not certify every historical execution or cleanup claim.

## Governing rules and specific owner decisions

GC_GUIDELINES.md, “Historical Project Archive,” permits generated output deliberately retained as fixed historical evidence. Its “Active GC Project Workspaces and Archival Accession” section permits CEASED as a terminal status but requires removal of disposable products, temporary files, and symbolic links. Root AGENTS.md, “Private Git Repository Policy,” excludes SQLite sidecars while permitting deliberately preserved historical snapshots. Its accession definition also states that applicable tests must pass. PLANS.md is nonauthorizing; Gate 7 anticipates removal of ineligible operational workspace-exclusion files.

Approve these bounded decisions together:

1. **Historical classification:** designate the exact runtime regular-file inventory as an inactive record of synthetic experiments, including source fixtures, candidates, recovery/restore copies, owner/state records, intent journals, diagnostics, and lock-file bytes. They will never function as operating databases, active locks, recovery facilities, or active workflows.
2. **Narrow artifact exception:** permit the inventoried synthetic SQLite sidecars and files otherwise categorized as temporary/disposable solely as fixed historical evidence. This applies only to enumerated files in FINAL_CLOSEOUT_INVENTORY.json. It does not admit future additions, credentials, caches, dependencies, bytecode, application bundles, disk images, special entries, or symbolic links. No general policy amendment is proposed.
3. **Ceased-project acceptance:** accept the recorded failed/incomplete successor tests without additional testing. This is an explicit exception to the root AGENTS.md all-applicable-tests-passed accession criterion, consistent with the guidelines’ CEASED disposition. It is not software acceptance or production qualification.
4. **Limited accepted-workspace exception:** permit only listed empty-tree/link removals and operational .gitignore removal. Preserve its other 26 deliverables byte-for-byte. The exclusion file’s exact bytes are preserved in this package; retain the historical manifest unchanged.
5. **Separate execution authority:** approve the bounded cleanup, additive closeout recording, final inventories, and exact one-way placements. Preparation does not authorize execution.

The archival rules do not require establishing why entries reappeared. Unresolved origin remains a preserved limitation.

## Preservation and evidence

### Independently rechecked during package preparation

- Accepted workspace: 27 nonruntime files; all 26 historical manifest entries match. Runtime: 41 run directories, 122 regular files, 3,396,920 bytes, two links.
- Successor workspace: 242 preexisting nonruntime files; all 241 historical manifest entries match. Runtime: 67 run directories, 904 regular files, 51,359,941 bytes, one link.
- Every ordinary file received a current SHA-256. Input identities remained stable. Links were not followed; their targets were recorded as text. No unavailable input, case collision, special file, or multiply linked regular file was accepted.
- Both exact destination names were absent, including case-only comparison, beneath ordinary directory parents.
- No project code, tests, SQLite connections, Git commands, backups, services, or cause investigation were operated.

### Prior completed read-only reconciliation

The preceding inspection verified nine preservation packages containing 173 payload copies. All 122 accepted runtime files matched historical recorded hashes. Thirty populated accepted runs had consistent owner records; 11 empty trees lacked owner records. Accepted owner tokens were not independently located in nonruntime evidence.

All 67 successor run identifiers and owner tokens occurred in current or preserved evidence. Eighty-four files matched historical path-specific hashes; 16 journals matched recorded byte prefixes, with additional bytes present; 804 files lacked a located historical path-specific hash. No covered file lacked an exact or prefix match. These are prior reconciliation findings; historical frames were not reparsed during package preparation.

Current hashes do not prove authorship, continuous ownership, or the cause of metadata changes. Missing historical hashes do not establish corruption. Preserve these limitations without normalizing the files.

### Recorded technical outcomes

The accepted report records 32 passing top-level tests, seven nested parser regressions, and 119 scenario events, with synthetic-only limitations. The final bounded successor attempt records one passing simulated diagnostic check, then five executed retention tests: four passed and one errored; the sixth was not executed. The refusal recorded equal checksums but changed ctime and flags for RUN_OWNER.json. Prior raw results and failed attempts remain unchanged. No new test result is claimed.

The accepted report’s historical “No runtime artifact remains” statement differs from current observations. Do not rewrite it; this package records the current inventory separately.

## Exact proposed cleanup

**Proposal only; no deletion performed or authorized by this document.**

The inventory records all descendants of the empty trees and exact link metadata/text. Reconfirm identity, availability, containment, and expected contents before action. Use rmdir only for empty directories; unlink only the exact links and two explicit operational exclusions. Do not delete populated-runtime regular files. Stop on unlisted entries, changed identities, reappearance, or uncertain results. A fresh process must independently verify absence.

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC INDEX SCHEMA 6 AND ATOMIC REBUILD/runtime/runs/test_candidate_invalid_incomplete_schema_fts_and_metadata_83a1b6b2f12543fd846a9d0662787f5e` — rmdir descendants deepest-first, then root; empty directories only.
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC INDEX SCHEMA 6 AND ATOMIC REBUILD/runtime/runs/test_candidate_invalid_incomplete_schema_fts_and_metadata_8fa572af3c45444197a7d9165546aac9` — rmdir descendants deepest-first, then root; empty directories only.
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC INDEX SCHEMA 6 AND ATOMIC REBUILD/runtime/runs/test_candidate_invalid_incomplete_schema_fts_and_metadata_bbd9d581babe4ebea6bbab7af4cdc5ef` — rmdir descendants deepest-first, then root; empty directories only.
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC INDEX SCHEMA 6 AND ATOMIC REBUILD/runtime/runs/test_disk_permission_sync_and_replace_errors_22835366fef04f31a1b712411c10c135` — rmdir descendants deepest-first, then root; empty directories only.
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC INDEX SCHEMA 6 AND ATOMIC REBUILD/runtime/runs/test_disk_permission_sync_and_replace_errors_744973ac759e41b086b7787094b55e8b` — rmdir descendants deepest-first, then root; empty directories only.
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC INDEX SCHEMA 6 AND ATOMIC REBUILD/runtime/runs/test_disk_permission_sync_and_replace_errors_8dcdfaed885a41c999143161d3e12e11` — rmdir descendants deepest-first, then root; empty directories only.
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC INDEX SCHEMA 6 AND ATOMIC REBUILD/runtime/runs/test_disk_permission_sync_and_replace_errors_e50ac45d3cf641e5b8301536443a3814` — rmdir descendants deepest-first, then root; empty directories only.
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC INDEX SCHEMA 6 AND ATOMIC REBUILD/runtime/runs/test_existing_parser_regressions_in_bounded_synthetic_tmp_a96bbd765d464d749cf684695ead7d1a` — rmdir descendants deepest-first, then root; empty directories only.
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC INDEX SCHEMA 6 AND ATOMIC REBUILD/runtime/runs/test_symbolic_links_and_hard_link_aliases_0ece66201e6d461cbfad13dfbb911c9c` — rmdir descendants deepest-first, then root; empty directories only.
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC INDEX SCHEMA 6 AND ATOMIC REBUILD/runtime/runs/test_symbolic_links_and_hard_link_aliases_87f670bd5a9f4fcfae8d9362d3ed3151` — rmdir descendants deepest-first, then root; empty directories only.
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC INDEX SCHEMA 6 AND ATOMIC REBUILD/runtime/runs/test_symbolic_links_and_hard_link_aliases_ca180427d12b4ad2a428be8a339d80ec` — rmdir descendants deepest-first, then root; empty directories only.
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC INDEX SCHEMA 6 AND ATOMIC REBUILD/runtime/runs/test_symbolic_links_and_hard_link_aliases_29a38db63a854c63977db8477bbf27ca/boundary_fixtures/directory_symlink` — unlink this link only; never traverse target.
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC INDEX SCHEMA 6 AND ATOMIC REBUILD/runtime/runs/test_symbolic_links_and_hard_link_aliases_39c03e4f9d494f09be3c487191f406b7/boundary_fixtures/file_symlink` — unlink this link only; never traverse target.
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC P-03 ATOMIC REBUILD ADAPTATION/runtime/runs/f8468a4a-33af-4dcd-944a-3a32bca43160/boundary_fixtures/alias.md` — unlink this link only; never traverse target.
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC INDEX SCHEMA 6 AND ATOMIC REBUILD/.gitignore` — remove operational exclusion only during approved accession, after verifying preserved bytes in this inventory.
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC P-03 ATOMIC REBUILD ADAPTATION/.gitignore` — remove operational exclusion only during approved accession, after verifying preserved bytes in this inventory.

The two exclusion files each contain an asterisk followed by newline, hex 2a0a. Their complete bytes and SHA-256 are preserved in FINAL_CLOSEOUT_INVENTORY.json. Leave them effective until approved accession. Removal is a distinct proposed exception, not permission to stage or track an active workspace.

No .DS_Store cleanup is proposed. The two previously removed successor run paths are not included.

## Exact archival destinations

- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC INDEX SCHEMA 6 AND ATOMIC REBUILD`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC P-03 ATOMIC REBUILD ADAPTATION`

These assume accession in 2026; obtain revised destinations if the year changes. Recheck collision absence immediately before movement.

After approval: recheck the complete inventory; perform only approved cleanup; record removals and independent verification additively in the successor; prepare final accession inventories covering both complete accepted trees, with explicit self-exclusion and historical-manifest scopes; then move each workspace once. Verify source absence and every retained file’s checksum at the destination. Check for new ineligible entries before movement and stop on any mismatch. Preserve embedded historical source paths unchanged. After verified placement both folders become immutable. Record final placement verification in the task, without editing an already accessioned folder.

## Existing index and proposed roadmap amendment

No P-03 implementation is accepted for canonical integration. The existing GC TEXT FILES/GC INDEX remains the active baseline, with schema version 5 and extraction rules 2026-08-03.1 as documented in the preserved reports. No working index was inspected or changed.

Proposed PLANS.md wording, for separately authorized amendment:

“P-03 — CEASED; experimental results preserved; no canonical integration. The existing schema-5 index remains the baseline. P-04 must be re-scoped to existing supported capabilities; absent Schema 6 and experimental recovery features are deferred. P-05 uses existing supported index capabilities or authorized direct source review. P-06 documents implemented behavior. Record archival completion only after verified placement. P-01 and P-02 remain closed. Each later project requires separate authorization.”

PLANS.md remains unchanged. Its serial-project rule remains controlling until closeout/accession completes or the owner grants a separate sequencing exception.

## Limitations and package scope

Production suitability, arbitrary-client maintenance coordination, storage placement, complete power-loss durability, physical-drive protection, and backup coverage were not established. Same-filesystem copies are not independent backups. Excluded workspaces are not protected by private Git history. Physical accession does not establish future Git eligibility or backup coverage; those require separate authorization. No Git safeguard was run.

Existing reports, evidence, references, source, tests, and manifests remain unchanged. Older manifests retain their prior scope; the three new package files are covered separately. This inventory is a precleanup baseline, not a completed accession certificate. Current checks are structural and checksum checks, not an exhaustive credential-content audit or proof of historical execution.

## Single final approval proposal

“I accept P-03 as CEASED — experimental results preserved; no canonical integration. I approve the exact inventoried runtime regular files as fixed historical evidence, including the specified sidecar and temporary-artifact exception, and accept incomplete successor validation without more testing. I authorize only the cleanup listed in FINAL_CLOSEOUT_PROPOSAL.md, including the limited accepted-workspace exception and preservation/removal of the two operational .gitignore files. Recheck identities, stop on discrepancies, and independently verify absence. Record closeout additively, prepare and verify final accession inventories, and move each complete accepted workspace once to the two exact 2026 destinations above. Verify placement and then treat both folders as immutable. Do not run project code or tests, open databases through SQLite, change the working index, edit PLANS.md, perform Git or backup operations, change filesystem protection flags, or investigate reappearance. Report completed placements or the exact blocking discrepancy.”

Approval settles the remaining classification and accession decisions together; it does not reopen development.

P-03 CLOSEOUT PACKAGE PREPARED — AWAITING OWNER ACCEPTANCE AND SEPARATE CLEANUP/ACCESSION AUTHORITY
