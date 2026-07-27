# Changelog

## Phase 3 — 2026-07-22

- Advanced the converter to `0.4.0-phase3` and package format `1.1`.
- Added file-header detection for PNG, JPEG, GIF, WebP, BMP, TIFF, AVIF, and
  HEIC assets.
- Derived sidecar suffixes from detected bytes and added hard quarantine for
  unrecognized signatures, absent declared types, and media-type mismatches.
- Validated all 653 present visible assets in the July 21 export: 552 PNG, 99
  JPEG, one GIF, and one WebP; all declared and detected types agree.
- Independently verified the July 6 ZIP checksum and integrity, its 25 shards,
  and 2,436 unique conversation IDs.
- Completed full July 6 and July 21 censuses with exact content round trips,
  zero structural failures, and zero media-signature failures.
- Confirmed retention of all 2,436 July 6 IDs and 29 July 21 additions.
- Compared all retained conversations: 2,419 canonical source objects and
  conversions are identical; 17 source-metadata changes yield identical
  Markdown; no strict classification regressed.
- Confirmed identical observed schema-key/type sets across seven profiled
  dimensions.
- Added a five-case Phase 3 pilot and independent validation of 34 packaged
  media signatures, cross-export transcript identity, citation quarantine,
  missing-asset refusal, and zero partial output.
- Expanded the automated suite to 32 tests.
- Added cross-export CSV/JSON results, schema profiles, source checksums,
  `PHASE3_REPORT.md`, and `CROSS_EXPORT_REPORT.md`.

## Phase 2 — 2026-07-22

- Advanced the converter to `0.3.0-phase2`.
- Added checksum-backed, conversation-scoped asset sidecars with relative
  Markdown links and collision-safe filenames.
- Added directory-level atomic package commits, refusal to overwrite an
  existing destination, and temporary-package cleanup after failure.
- Added `READY` and diagnostic `QUARANTINE` package states; all remain
  explicitly unauthorized for `GC TEXT FILES`.
- Added precise, message-level citation quarantine categories without
  inferring or repairing missing URLs.
- Expanded the automated suite to 28 tests.
- Completed an eight-case Phase 2 pilot: four ready packages, two quarantine
  packages, two strict refusals, 46 copied assets, and zero partial packages.
- Added independent validation of every pilot package, asset link, source and
  destination hash, quarantine status, and strict-refusal destination.
- Repeated the full 2,465-conversation census. Strict compatibility increased
  from 2,069 (83.94%) to 2,211 (89.70%); all visible content still round-trips
  exactly and no structural error occurred.
- Established that 185 of 187 asset-bearing conversations are package-ready;
  the other two reference files absent from the official export.
- Recorded 7,738 precise citation-quarantine items across 252 conversations.
- Added `PHASE2_REPORT.md` and updated the census, implementation, pilot,
  integration, specification, and reproducibility documentation.

## 2026-07-22

- Created an isolated, preservation-safe converter development workspace.
- Implemented direct conversation-ID selection across numbered OpenAI shards.
- Implemented `current_node` active-branch reconstruction.
- Added visible-message filtering and explicit unsupported-content detection.
- Implemented source-backed citation-wrapper rendering.
- Added guarded Markdown and JSON writes confined to this workspace.
- Added SHA-256 source and output manifests.
- Added exact round-trip and citation validation.
- Added eleven automated tests; all pass.
- Completed a 12-conversation representative pilot spanning GPT-4.1 through
  GPT-5.6.
- Recovered both known Superpower Markdown omission controls.
- Confirmed strict refusal when official citation metadata is insufficient.
- Hardened literal `## USER` and `## ASSISTANT` content-line handling with a
  reversible Markdown escape; all three affected conversations now preserve
  exact message boundaries.
- Distinguished visibly rendered citation URLs from auxiliary metadata URLs.
- Added strict rejection of raw internal references and source citations that
  lack usable URLs.
- Expanded the automated suite to 21 passing tests.
- Completed a read-only census of all 2,465 official conversations: 2,069
  strict passes, 396 quarantined cases, 2,465 exact content round trips, and no
  structural errors.
- Inventoried 655 visible image pointers. Of these, 653 resolve to checksum-
  recorded official-export files and two lack corresponding exported assets.
- Added corpus-level CSV and JSON results, bounded evidence, a full census
  report, production integration requirements, and source-package checksums.
