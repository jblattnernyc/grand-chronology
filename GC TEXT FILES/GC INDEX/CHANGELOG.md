# Grand Chronology Text Files SQLite Index Changelog

This changelog records notable changes to the Grand Chronology text-file SQLite index package located in `GC TEXT FILES/GC INDEX`.

The changelog covers the generated database, schema, index builder, saved queries, and local index documentation. Source session transcripts remain the archival records and are outside the scope of this changelog unless a future entry explicitly states otherwise.

## [Unreleased]

### SQLite connection cleanup in recovery validation

- January 1, 2027. The recovery validator and its shared test fixture now close SQLite connections explicitly after transaction handling. Schema version 5 and extraction rules `2026-12-20.1` remain unchanged.
- Added direct closure checks for fixture creation, successful validation, count and checksum mismatches, and invalid database input. These tests run offline.

### GPT-6.2 exporter timestamp compatibility

- December 20, 2026. Extraction rules `2026-12-20.1` accept the exact additional Mark Zhao message labels `gpt-6-2-thinking-wm` and `gpt-6-2`. Schema version 5 is unchanged.
- Added regression coverage for both labels, response counts, source text, checksums, conversation identity, assistant attribution and archival timestamps. Near matches and unsupported labels remain invalid.

- December 6, 2026. Added an owner-approved credential-scan exception for expired signed-request metadata in the accepted Postmodern Music transcript. The scanner verifies the path, file bytes, and matched identifier against the reviewed entry.

### GPT-6.2 Modernist Music relocation

- December 5, 2026. The staged and range preservation checks recognize the exact, SHA-256-verified Modernist Music folder relocation. Regression coverage includes both diff representations, changed endpoints, wrong destination, and unpaired deletion.

### Git isolation for index tests

- December 4, 2026. A linked worktree's pre-push environment could redirect test fixture writes into the shared Git configuration and the pushing worktree. The index `make test` target clears Git's repository-specific variables before launching the suite and stops if discovery or removal fails. Direct `unittest` runs bypass this safeguard.

### GPT-6.2 message timestamps

- December 2, 2026. Extraction rules `2026-12-02.1` recognize the exact ` · gpt-6-2-thinking` suffix observed in the modernist music export. Assistant identity and archival timestamps continue to come from session metadata.

### Recovery visibility verification

- December 1, 2026. The recovery utility and root Make target accept an explicit public visibility expectation for use after conversion. Existing invocations require private visibility. Both GitHub visibility fields must agree with the expectation before cloning.

### Fixed GPT-6 RTF template accession exception

- 2026-10-29: Added the owner-authorized two-template relocation exception with exact source/destination paths, approved SHA-256 values for both Git blobs, unchanged regular-file modes, and before/after absence checks. Supports exact renames and deletion/addition representations in staged and immutable-tree range checks; changed staged inputs fail closed.
- Added synthetic tests for the approved cases, changed bytes, paths, modes, symlinks, missing destinations, retained sources, existing destinations, later archive changes, unreadable proof, and staged/range behavior. Existing exceptions remain unchanged. No archive contents, staging, extraction rules, schema, or SQLite catalog are changed by this implementation.

### Exact historical-evidence credential exception

- 2026-10-29: Added six owner-approved exact URL-path false-positive digests and one separate AWS historical-metadata exception constrained by archived path, complete file-content SHA-256, and identifier digest. The detection pattern and existing exceptions remain unchanged; archived evidence is not modified.
- Staged scans read indexed blobs and reject changes to staging during evaluation; committed-tree scans resolve an immutable tree ID. Unreadable evidence fails closed, individual matches remain independently checked, and diagnostics omit credential values. Ordinary and historical approvals are counted separately.
- Added focused synthetic tests for exact and near-match cases, changed file bytes, different paths and identifiers, additional credentials, source selection, staging inconsistency, read failures, and safe diagnostics. This maintenance does not change schema, extraction rules, or SQLite, and does not authorize staging or publication.

### Reviewed Smithsonian Citation Exception

- 2026-10-20: Added the owner-reviewed exact SHA-256 exception for the Smithsonian Lost Delta Found citation URL fragment. The credential matching rule and all existing exceptions remain unchanged; transcripts retain their exact bytes. Added focused coverage proving that the reviewed fragment passes while altered and unreviewed values remain blocked.

### GPT-6 Export Timestamp Compatibility and Failure-Safe Rebuilds

- 2026-10-18: Advanced extraction rules to `2026-10-18.1`, retaining schema version `5`. Accepted the exact optional ` · gpt-6-thinking` message-timestamp suffix while preserving historical bare timestamps and rejecting unrelated trailing content. Preserved source text, archival timestamp extraction, assistant metadata, and Conversation ID precedence.
- Added source-path and accurate heading/timestamp-line diagnostics, preserving line positions when inactive alternative branches are excluded.
- Replaced destructive rebuild ordering with a validated temporary sibling catalog and atomic replacement. Added SQLite integrity, foreign-key, path/checksum, and external-content FTS validation before replacement, exclusive builder locking, sidecar refusal without deletion, symbolic-link and case-collision checks, destination-change detection, and attempt-local cleanup.
- Added focused synthetic regression coverage for compatibility, malformed suffixes, metadata separation, source locations, role/branch behavior, successful replacement, failure preservation, cleanup, FTS inconsistency, and rebuild refusal conditions. Documented the requirement to close other catalog users and the limitations of builder locking and abrupt-termination cleanup.

### Fixed P-03 Historical File Size Exception

- 2026-09-16: Added the owner-approved seven-file path, byte-count, and SHA-256 exception to the active Git scope safeguard. Each indexed exception requires independently matching working-tree and staged-blob content; missing, changed, symbolic-link, conflicted, or unverifiable inputs fail closed. The ordinary 25 MiB default and all other safeguards remain in force.
- Added focused synthetic tests with mocked Git responses and documented the exception in the README. This work is separate from the pending P-04 wording-only repairs. No archived evidence, P-03 executable code, database, schema, extraction rules, or publication hooks were changed; no staging, commit, push, or index rebuild is part of this change.

### Added

- 2026-09-01: Added regression coverage for active root-level GC project-workspace exclusion, valid year-based archive accession paths, archive dependency and build-product rejection, case-only tracked-path collisions, archive symbolic links, and embedded Git repositories.
- 2026-08-31: Added focused temporary-fixture regression coverage for all twelve SQLite inspection targets, including missing catalogs, read-only enforcement, write rejection, paths containing spaces, stable successful output, and aggregate validation.
- 2026-08-03: Added nullable `sessions.conversation_id`, its exact-match index and saved lookup query, conservative Prompt #35 extraction, bounded Mark-header fallback, and synthetic extraction tests.
- 2026-07-31: Added backward-compatible Mark Zhao / ChatGPTExporter.com `6.8.1` turn parsing, conservative conversation URL/UUID extraction, explicit malformed-structure refusal, and synthetic compatibility tests.
- 2026-07-31: Added a separate, fail-closed validator for the exact four-entry GPT-5.6 transition, with synthetic coverage for the exact passing event and authorization, base, branch, population, path, collision, case, symlink, mode, checksum, completeness, commit-order, workbook, identity, and review refusals.

- 2026-07-25: Added SHA-256 recovery-manifest validation for tracked `GC ARCHIVE` files and append-only historical-archive safeguards.
- 2026-07-25: Added committed and staged credential scanning with five exact SHA-256-approved public-source URL false positives and focused regression tests.
- 2026-07-12: Added the explicit private-repository temporary recovery-clone utility and network-independent recovery-safety regression tests.
- 2026-07-11: Added Git repository scope and archived-transcript immutability safeguards with focused regression tests.
- 2026-07-11: Added `source-check`, `git-scope-check`, and `git-archive-check` Makefile targets.
- 2026-07-07: Added focused index-builder regression tests for Markdown heading-depth counting, inactive alternative-branch exclusion, and local GPT-OSS/Ollama metadata quality.
- 2026-07-07: Added a `test` Makefile target and included the regression suite in `make check`.

### Changed

- 2026-09-01: Extended the Git scope safeguard to reserve tracked top-level `GC ` trees for canonical repository roots, require `GC ARCHIVE` content to reside under `GC YYYY`, reject archive symbolic links, dependencies, caches, bytecode, application bundles, disk images, packages, and repository-wide case-only path collisions, and resolve the repository root consistently when invoked from a component directory, while preserving ordinary append-only archive behavior.
- 2026-08-31: Required an existing catalog and explicit SQLite `-readonly` access for `integrity`, `metadata`, `count`, `formats`, `quality`, `gaps`, `timestamps`, `recent`, `duplicates`, `duplicate-paths`, `duplicate-timestamps`, and `queries`, while preserving successful query output and keeping rebuild behavior separate.
- 2026-08-08: Replaced the former in-place archive modification exception for the Draft Runner with narrow recognition of its exact owner-authorized relocation to `GC APPS/GC RUNNER/docs/GC DRAFT RUNNER`; all other archive immutability rules remain unchanged.
- 2026-08-03: Added the exact `GC ARCHIVE/GC 2026/GC DRAFT RUNNER` prefix as the sole ordinary in-place archive modification exception while retaining deletion, renaming, movement, transcript, and unrelated archive prohibitions.
- 2026-08-03: Advanced schema version from `4` to `5` and extraction rules from `2026-07-31.1` to `2026-08-03.1` without adding Conversation ID to metadata-quality requirements.
- 2026-08-03: Preserved historical classifications and metadata-quality behavior when Conversation ID is absent; present blank, placeholder, malformed, or duplicate fields remain null and suppress header fallback.
- 2026-08-02: Changed the closed GPT-5.6 transition topology from four sequential event commits to one consolidated four-entry commit and grouped both Cosmology filename cells into one atomic workbook comparison.
- 2026-08-02: Replaced raw XLSX package equality with fail-closed semantic workbook validation that permits ordinary Excel serialization differences while rejecting any unapproved logical cell, effective-style, formula, Notes, sheet-structure, relationship, or other semantic change.
- 2026-08-01: Simplified the closed GPT-5.6 transition validator to accept only the owner-authored change to each event's fixed, pre-existing filename cell; Notes fields and all unrelated logical workbook content are immutable, and Codex does not author workbook changes.
- 2026-08-01: Replaced whole-file SQLite checksum expectations for the transition with integrity, exact 432-session population, and complete source path/checksum agreement gates.
- 2026-07-31: Updated `EXTRACTION_RULES_VERSION` to `2026-07-31.1` without changing schema version `4` or the physical-file-centered search model.
- 2026-07-31: Integrated the closed transition validator into protected-main hook and CI range checks while preserving ordinary immutability behavior for all nontransition changes; a reserved transition-manifest path or trailer fails unless the complete exceptional proof validates.
- 2026-07-31: Preserved legacy text, Superpower Markdown, local GPT-OSS/Ollama, full-text search, visible-link, Markdown, Unicode, and one-physical-file-per-session behavior.

- 2026-07-25: Expanded the private Git recovery boundary to include preservation-significant historical evidence under `GC ARCHIVE`.
- 2026-07-25: Extended immutability checks to permit new `GC ARCHIVE` additions while rejecting modifications, deletions, renames, or moves of existing tracked records.
- 2026-07-12: Updated the Git repository scope safeguard and its regression coverage for the active `GC RUNNER BUILDER` and `GC VERIFIER BUILDER` directory names.
- 2026-07-11: Classified `gc_text_files.sqlite` as a reproducible local catalog excluded from Git while retaining the transcripts, schema, queries, builder, tests, and documentation as canonical version-controlled source.
- 2026-07-09: Clarified that `gc_text_files.sqlite` is the sole authoritative generated catalog filename.
- 2026-07-09: Made `make clean` succeed when no matching Python bytecode or SQLite sidecar files are present.
- 2026-07-09: Rebuilt the generated index after the approved AI category path normalization from `GC GPT-5.5/GC AI-ML` to `GC GPT-5.5/GC AI`.
- 2026-07-08: Rebuilt the generated index after the approved path-only normalization from `GC GPT-5.5/GC AI:ML` to `GC GPT-5.5/GC AI-ML`.
- 2026-07-07: Updated `EXTRACTION_RULES_VERSION` to `2026-07-07.1`.
- 2026-07-07: Broadened Markdown role-heading recognition from only `##` headings to `##` through `######` role headings.
- 2026-07-07: Excluded inactive Superpower `<details>` blocks whose summary begins `Alternative branch:` from primary active-path turn counts.
- 2026-07-07: Preserved active `<details open>` current-branch material as countable transcript content.
- 2026-07-07: Added local GPT-OSS/Ollama metadata-quality handling so local runs may be classified as complete without `AI-GENERATED TITLE` when required local runtime metadata is present.
- 2026-05-16: Updated `EXTRACTION_RULES_VERSION` to `2026-05-16.1`.
- 2026-05-16: Normalized Markdown turn counting so `## Thoughts` sections and consecutive assistant fragments do not inflate `assistant_turns` in current ChatGPT Markdown exports.

### Documentation

- 2026-09-16: Clarified the existing schema-5 catalog's timestamp checking scope, differences from optional Verifier diagnostics, historical applicability, path-derived archive status, extraction completeness, and nullable Conversation ID limitations. This wording-only update leaves schema version `5`, extraction rules `2026-08-03.1`, parser behavior, saved queries, and FTS structure unchanged. Validation was limited to source comparison and read-only review; project code and tests were not executed, and no database or transcript was opened.
- 2026-09-01: Documented the Active GC Project Workspace and Archival Accession lifecycle, the untracked development boundary, year-based archive eligibility, closeout requirements, and the continuing separation of workspace, accession, filesystem, and Git authority.
- 2026-08-31: Documented existing-catalog requirements, explicit read-only inspection, missing-catalog behavior, rebuild separation, and the limited filesystem guarantee for SQLite WAL sidecars.
- 2026-08-03: Documented the owner-designated active private Draft Runner safeguard exception in the index package instructions and user documentation.
- 2026-08-02: Documented the one-session four-cell Excel workflow, semantic workbook gate, and single consolidated transition commit while retaining the exact four-record, manifest, checksum, identity, path, protected-branch, and 432-session SQLite controls.
- 2026-08-01: Documented the owner-manual, filename-only workbook policy, the prohibition on adding or changing Notes fields, and the simplified SQLite acceptance criteria.
- 2026-07-31: Documented Mark parser behavior, the unchanged physical-file-centered SQLite design, and the nonoperational, central-manifest-bound GPT-5.6 safeguard.

- 2026-07-25: Documented tracked `GC ARCHIVE` recovery, append-only behavior, credential false-positive handling, and the continuing requirement for metadata-preserving backups.
- 2026-07-12: Added the root Git recovery guide and synchronized repository, user, agent, index-package, and Makefile guidance for hook activation and recovery testing.
- 2026-07-11: Documented clean-clone source validation, local database rebuilding, private repository scope, and transcript immutability enforcement.
- 2026-07-09: Documented that no `gc_text_index.db` alias or placeholder is used by the index package.
- 2026-07-07: Documented active-path Markdown turn counting, inactive Superpower alternative-branch exclusion, local GPT-OSS/Ollama metadata-quality behavior, and the `test` maintenance target.
- 2026-05-16: Documented the immutable source-transcript policy for archived `.md` and legacy `.txt` files under `GC TEXT FILES`.
- 2026-05-16: Clarified that the index package may rebuild generated artifacts inside `GC TEXT FILES/GC INDEX` but must not modify, overwrite, rename, move, or delete archived transcript files elsewhere under `GC TEXT FILES`.
- 2026-05-16: Updated maintenance workflow language to describe rebuilds after new official additions or approved external archival reorganizations rather than transcript edits.
- 2026-05-16: Documented normalized Markdown turn counting and added turn-count confirmation to the new-session review workflow.

### Validation

- 2026-09-01: Passed all 59 index-source tests, including 11 Git-safeguard tests, and the complete offline `make check` suite with 173 unit tests across the index, Runner, Verifier, NLP, and MCP packages; `make git-check` also passed with zero transcript additions, zero historical-archive additions, and zero Draft Runner relocations.
- 2026-08-31: Passed four focused temporary-fixture tests covering all twelve inspection targets and the seven-command `validate` aggregate; confirmed missing catalogs remain absent, valid catalogs and output remain stable, writes are rejected, paths containing spaces work, and every SQLite invocation includes `-readonly`.
- 2026-08-03: Passed all 51 index-source tests, including the exact-path Draft Runner safeguard regression, and the complete 135-test offline project check.
- 2026-08-03: Passed the complete offline project check and rebuilt the ignored local catalog with `session_file_count = 432`, `schema_version = 5`, `extraction_rules_version = 2026-08-03.1`, and SQLite integrity `ok`; all 50 index tests passed, historical metadata-quality distributions remained unchanged, and no workbook or source transcript was modified.
- 2026-08-02: Passed the complete offline project check and rebuilt the ignored local catalog with `session_file_count = 432`, `schema_version = 4`, `extraction_rules_version = 2026-07-31.1`, and SQLite integrity `ok`; the rebuild remained untracked, and no workbook or source transcript was modified.
- 2026-07-31: Passed the complete offline project check and rebuilt the ignored local catalog with `session_file_count = 432`, `schema_version = 4`, `extraction_rules_version = 2026-07-31.1`, and SQLite integrity `ok`; no source transcript was modified.

- 2026-07-12: Confirmed the renamed active-builder path rules and regression coverage pass as part of the complete 82-test non-packaging project check.
- 2026-07-12: Confirmed all 82 project, application, index, Git-safeguard, and recovery-safety tests pass; rebuilt the ignored SQLite catalog with 429 sessions and integrity `ok`.
- 2026-07-12: Ran the authorized temporary recovery-clone test against private remote commit `ddf954f206d4e48b0208819b10e4ebca7fb91488`; confirmed 651 tracked files, 429 identical transcript SHA-256 checksums, successful hook guard simulations, successful GitHub Actions status, a clean validated clone, and removal of the temporary directory.
- 2026-07-11: Confirmed Git scope and transcript-immutability safeguards pass for the staged private-repository baseline.
- 2026-07-11: Rebuilt and validated the ignored local database with `session_file_count = 429`, `schema_version = 4`, and `extraction_rules_version = 2026-07-07.1`.
- 2026-07-11: Confirmed all 429 archived transcript SHA-256 checksums were unchanged during local Git preparation.
- 2026-07-09: Confirmed `session_file_count = 428`, with no stale `GC AI-ML` paths and all three unchanged GPT-5.5 AI transcripts cataloged under `GC GPT-5.5/GC AI`.
- 2026-07-09: Confirmed database integrity and the index-builder regression tests after the AI category path normalization.
- 2026-07-08: Confirmed `session_file_count = 428`, including all three unchanged transcripts now cataloged under `GC GPT-5.5/GC AI-ML`.
- 2026-07-08: Confirmed database integrity and the index-builder regression tests after the path normalization.
- 2026-07-07: Rebuilt `gc_text_files.sqlite`.
- 2026-07-07: Confirmed `schema_version = 4`.
- 2026-07-07: Confirmed `extraction_rules_version = 2026-07-07.1`.
- 2026-07-07: Confirmed `session_file_count = 427`.
- 2026-07-07: Confirmed database integrity with `PRAGMA integrity_check`.
- 2026-07-07: Confirmed the affected sessions `What_is_nothing.md`, `Zeroth_Generation_Programming.md`, and the two GPT-OSS Big Bang extra-chat files index with `user_turns = 35`, `assistant_turns = 35`, and `metadata_quality = complete`.
- 2026-07-07: Confirmed index-builder regression tests pass.
- 2026-05-16: Confirmed `schema_version = 4`.
- 2026-05-16: Confirmed `extraction_rules_version = 2026-05-16.1`.
- 2026-05-16: Confirmed `session_file_count = 398`.
- 2026-05-16: Confirmed the new current-convention GPT-5.5 Markdown session indexes with `user_turns = 35`, `assistant_turns = 35`, `timestamp_convention_status = current`, and `current_convention_status = current`.
- 2026-05-16: Confirmed database integrity with `PRAGMA integrity_check`.

### Removed

- 2026-07-09: Removed the unused zero-byte `gc_text_index.db` file; it was not referenced by the builder, schema, Makefile, documentation, or applications.

## [1.4.0] - 2026-05-14

### Added

- Promoted the SQLite index package as the official local archival catalog for Grand Chronology session files.
- Added schema version 4 fields for detailed timestamp classification:
  - `timestamp_convention_status`
  - `timestamp_consistency_status`
  - `current_convention_status`
- Added Verifier-aligned timestamp convention statuses: `current`, `transitional_pre_unix_timestamp`, `transitional_fractional_iso8601`, `legacy_mixed_offset_iso8601`, `legacy_partial_timestamp`, `legacy_text_only_timestamp`, `missing_timestamp`, and `unrecognized_timestamp`.
- Added indexes for the new timestamp classification fields.

### Changed

- Updated `EXTRACTION_RULES_VERSION` to `2026-05-14.2`.
- Preserved the broad `timestamp_convention` field while adding more precise timestamp status fields for audit and review.
- Updated saved queries, Makefile timestamp summaries, README, user guide, and local agent instructions to use the new timestamp status vocabulary.

### Validation

- Rebuilt `gc_text_files.sqlite`.
- Confirmed `schema_version = 4`.
- Confirmed `extraction_rules_version = 2026-05-14.2`.
- Confirmed `session_file_count = 397`.
- Confirmed database integrity with `PRAGMA integrity_check`.
- Confirmed recent GPT-5.5 transitional timestamp files classify as `transitional_pre_unix_timestamp` with `mixed_offset_iso8601` consistency status.

## [1.3.3] - 2026-05-14

### Added

- Added a local `AGENTS.md` for the SQLite index package.
- Documented index-specific standards for archival integrity, conservative metadata parsing, versioning, validation, generated-file handling, and documentation synchronization.

### Changed

- Updated the local `Makefile` path check to require `AGENTS.md`.
- Updated `README.md` and `USER_GUIDE.md` to list `AGENTS.md` in the index package contents.

### Validation

- Verified `make check`.
- No database rebuild was required because this change affects local contributor instructions and documentation only.

## [1.3.2] - 2026-05-14

### Added

- Added a local `Makefile` for the SQLite index package.
- Added Makefile targets for rebuilds, validation, package checks, metadata review, metadata-quality summaries, metadata-gap summaries, timestamp classification summaries, recent-session review, duplicate-checksum review, duplicate-timestamp review, saved-query execution, and local cleanup.

### Changed

- Updated `README.md` to document the Makefile and its common targets.
- Updated `USER_GUIDE.md` to add a Makefile workflow section.

### Validation

- Verified `make help`.
- Verified `make validate`.
- Verified `make check`.
- No database rebuild was required for the Makefile addition itself.

## [1.3.1] - 2026-05-14

### Added

- Added a directory-specific `.gitignore` for `GC TEXT FILES/GC INDEX`.
- Added ignore rules for transient SQLite sidecars, Python caches, test caches, local backup files, and scratch export folders.

### Changed

- Updated `README.md` and `USER_GUIDE.md` to list the local `.gitignore` in the index package contents.

### Notes

- The canonical generated database file, `gc_text_files.sqlite`, remains visible and is not ignored by the index-specific `.gitignore`.
- No database rebuild was required because this change affects only repository hygiene and documentation.

## [1.3.0] - 2026-05-14

### Added

- Added `USER_GUIDE.md` as a practical guide for rebuilding, validating, querying, and maintaining the SQLite index.
- Added `extraction_rules_version` to `index_metadata` so parsing-rule changes can be audited independently from schema changes.
- Added `SCHEMA_VERSION` and `EXTRACTION_RULES_VERSION` constants to `build_gc_text_index.py`.
- Added a build-metadata query to `gc_queries.sql`.

### Changed

- Updated `README.md` to document the distinction between `schema_version` and `extraction_rules_version`.
- Updated `README.md` to list `USER_GUIDE.md` in the index directory contents.
- Renumbered saved query sections in `gc_queries.sql` after adding the build-metadata query.

### Validation

- Rebuilt `gc_text_files.sqlite`.
- Confirmed `schema_version = 3`.
- Confirmed `extraction_rules_version = 2026-05-14.1`.
- Confirmed `session_file_count = 397`.
- Confirmed database integrity with `PRAGMA integrity_check`.

## [1.2.0] - 2026-05-14

### Added

- Added expanded legacy metadata parsing for early `.txt` Grand Chronology session files.
- Added parsing support for compact `>> USER:` metadata lines.
- Added parsing support for legacy metadata labels, including `AI:`, `TITLE OF CONVERSATION`, and `AUTO-GENERATED CONVERSATION TITLE`.
- Added parsing support for selected assistant-generated metadata bullet summaries.
- Added fallback topic extraction from legacy title fields, compact timestamp metadata, and the first canonical user prompt.
- Added support for legacy `>> USER:` and `>> ASSISTANT:` turn counting.

### Changed

- Improved timestamp extraction for compact one-line timestamp metadata.
- Improved timestamp extraction for split legacy timestamp blocks in which later assistant echoes place RFC 2822, ISO 8601, or Unix timestamp values on separate lines.
- Prevented bracketed archival timestamp markers from being misclassified as session topics.
- Made metadata-quality classification source-format aware so legacy text records are not penalized for lacking a developer field when that field was not present in the older text export convention.
- Updated `README.md` to describe the supported legacy metadata extraction scope.
- Updated `gc_queries.sql` to summarize remaining incomplete metadata patterns.

### Validation

- Rebuilt `gc_text_files.sqlite`.
- Confirmed all indexed session files had parseable ISO 8601 timestamps.
- Improved text-file metadata classification from `29 complete`, `148 partial`, and `86 minimal` to `190 complete`, `73 partial`, and `0 minimal`.
- Confirmed database integrity with `PRAGMA integrity_check`.

## [1.1.0] - 2026-05-14

### Added

- Added `.txt` session-file indexing alongside Markdown session-file indexing.
- Added `file_extension` and `source_format` fields to distinguish Markdown and legacy text records.
- Added legacy text metadata extraction for earlier Grand Chronology session exports.
- Added schema version 3 metadata.

### Changed

- Updated the builder to scan both `.md` and `.txt` files under `GC TEXT FILES`, excluding the index directory itself.
- Updated saved queries and documentation to report counts by source format.

### Validation

- Rebuilt `gc_text_files.sqlite` with `397` indexed session files:
  - `134` Markdown records.
  - `263` text records.
- Confirmed database integrity with `PRAGMA integrity_check`.

## [1.0.0] - 2026-05-13

### Added

- Created the initial local SQLite index package for Grand Chronology session files.
- Added `gc_text_files.sqlite` as the generated catalog database.
- Added `gc_schema.sql` as the reproducible database schema.
- Added `gc_queries.sql` as a saved query companion for recurring inventory, audit, search, and export-style review.
- Added `build_gc_text_index.py` to rebuild the database from archived session files.
- Added `README.md` as the technical reference for the index package.
- Added full-text search through the `sessions_fts` virtual table.
- Added checksum, file statistics, path-derived metadata, timestamp fields, turn counts, metadata quality labels, and transcript body text indexing.

### Changed

- Advanced the database schema through early timestamp-metadata refinements before schema version 3.

### Validation

- Initial Markdown-only index contained `134` Markdown session records.
- Confirmed database integrity with `PRAGMA integrity_check`.
