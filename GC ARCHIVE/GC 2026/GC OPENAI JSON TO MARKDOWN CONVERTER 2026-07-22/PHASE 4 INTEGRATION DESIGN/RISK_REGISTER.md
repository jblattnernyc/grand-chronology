# Risk Register

Likelihood and impact are qualitative design estimates, not measured probabilities.

| ID | Risk | Likelihood | Impact | Primary control | Failure trigger | Owner | Residual risk |
|---|---|---|---|---|---|---|---|
| R-001 | Wrong conversation selected by title or date | Medium | Critical | Exact-ID selection requiring one match and contextual review | Zero, duplicate, or mismatched ID | Operator / Stager | Low |
| R-002 | Official ZIP altered or corrupted | Low | Critical | Pre-extraction SHA-256, size, integrity test, permanent master | Checksum or integrity failure | Export custodian | Low |
| R-003 | Extraction modifies or omits evidence | Low | High | Read-only extraction, member inventory, reproducibility test | Member-hash difference | Stager | Low |
| R-004 | Future OpenAI schema silently loses visible content | Medium | Critical | Versioned schema profile, fail-closed unknown shapes, regression corpus | New key/type/shape or round-trip mismatch | Converter maintainer | Medium |
| R-005 | Citation URL is invented or inferred | Medium | Critical | Message-level official references only; no search; six categories | URL without source-reference provenance | Converter / reviewer | Low |
| R-006 | Citation QUARANTINE mistaken for READY | Medium | High | Mutually exclusive status, no waiver, container and manifest labeling | Nonzero citation items with READY | Stager / archivist | Low |
| R-007 | Missing asset silently omitted | Low | Critical | Hard refusal and no transcript package | Visible pointer without official file | Converter | Low |
| R-008 | Header-valid but internally corrupt asset accepted | Medium | High | Full bounded decoder validation on source and sidecar | Decode warning or failure | Converter maintainer | Low to medium |
| R-009 | Decoder exhausts memory or CPU on hostile media | Low | High | Dimension, byte, frame, and time limits; local processing | Resource limit exceeded | Converter maintainer | Low |
| R-010 | Atomic package overwrites prior evidence | Low | Critical | Destination must not exist; atomic no-overwrite commit | Existing destination | Stager | Low |
| R-011 | Converter EXACT confused with protocol conformance | Medium | High | Separate result fields and sequential Verifier handoff | Missing Verifier result with acceptance | Reviewer | Low |
| R-012 | Verifier PASS confused with factual accuracy | High | High | Separate factual-review status and explicit labels | Accuracy claim derived only from PASS | Scholarly reviewer | Medium |
| R-013 | Recognized historical timestamp accepted for a new session | Medium | High | Separate `current` timestamp gate | PASS with noncurrent status | Reviewer | Low |
| R-014 | Incorrect filename or topic placement | Medium | High | Human classification, Prompt #35-derived filename, uniqueness check | Conflict or unresolved folder | Archivist | Low |
| R-015 | Phase 5 authority expands into archive writes | Medium | Critical | Written bounded authorization and protected-path guards | Attempt inside GC TEXT FILES or workbook | Owner / Stager | Low |
| R-016 | Spreadsheet update fails after transcript placement | Medium | Medium | Separate authorization and additive reconciliation | Workbook error after final placement | Spreadsheet custodian | Low |
| R-017 | Existing transcript is repaired or replaced in place | Low | Critical | Immutable policy, no-overwrite guards, additive correction model | Existing target selected for write | All custodians | Low |
| R-018 | Superpower remains an operational source by habit | Medium | High | Remove/disable operational extension; separate comparison profile | Superpower file used as input | Owner / operator | Low |
| R-019 | Preservation masters lost because Git is treated as backup | Medium | Critical | Separate verified backup of ZIPs and evidence units | Master absent from retention audit | Export custodian | Medium |
| R-020 | Manifest or review is edited after completion | Low | High | Immutable completed records; additive later records | Checksum change | Stager / reviewer | Low |
| R-021 | Verifier headless and GUI semantics diverge | Low | High | Shared analysis path and equivalence tests | Different results for same checksum | Verifier maintainer | Low |
| R-022 | Dirty worktree changes are overwritten during Phase 5 | Medium | High | Fresh baseline, scoped patches, preserve user changes | Baseline comparison difference | Phase 5 implementer | Low |
| R-023 | Protected-path guard bypassed by symlink or traversal | Low | Critical | Resolved-path checks and adversarial tests | Resolved destination inside protected root | Stager | Low |
| R-024 | Private transcript data is externally transmitted | Low | Critical | Local-only processing and no network dependency | Unexpected network action | Operator / implementer | Low |

## Highest Residual Concerns

The principal residual risks are future OpenAI schema evolution, incomplete scholarly review, and long-term custody of large official ZIP masters outside Git. They require recurring schema regression, explicit factual-review status, and a verified backup program rather than one-time implementation controls.
