# Migration Policy Options Report

## Status

The four foundational Phase 1 positions recorded in `DECISIONS/PHASE_1_FOUNDATIONAL_OWNER_DECISIONS.md` are approved for planning. Every recommendation below remains an owner decision unless already stated in that record. No recommendation authorizes implementation or migration.

## 1. Historical Superpower Disposition

**Evidence:** Existing Superpower Markdown is immutable, and 94 of 161 historically matched files were content-defective; all 107 citation-bearing matched files were degraded. **Recommendation:** Preserve every Superpower file as a historical rendition and, if a successor is accepted, remove it only from preferred application display—not from preservation. **Alternative:** Keep Superpower preferred indefinitely. **Advantages:** The recommendation preserves evidence while allowing higher-fidelity use. **Risks:** Multiple renditions can be double-counted. **Policy change:** Approve rendition/preference semantics. **Technical change:** Normalized relationships and historical retrieval. **Deferral:** Current files remain preferred by default.

## 2. Verified Copy Versus Relocation

**Evidence:** Archive policy is additive and existing transcripts are immutable. **Recommendation:** Prefer additive verified-copy preservation only where separately authorized and where it does not create an unauthorized transcript copy; never cut first. **Alternative:** Retain the original in place and add only a distinct new rendition path. **Advantages:** A verified copy can support pathname succession recovery. **Risks:** Duplication, custody errors, and scope violations. **Policy change:** Exact copy authority and destination. **Technical change:** Hash-bound event manifest. **Deferral:** No copying or relocation occurs.

## 3. Active Pathname Reuse

**Evidence:** All 164 candidate paths are occupied by immutable renditions. **Recommendation:** Prefer distinct rendition paths plus a preferred-rendition map; reserve pathname succession for exceptional, individually approved cases. **Alternative:** Archive the original byte-identically and reuse its active path through the exceptional validator. **Advantages:** Distinct paths avoid destructive semantics. **Risks:** Applications may expose filenames to users and require compatibility work. **Policy change:** Define active-path and preference authority. **Technical change:** Normalized path/preference layer. **Deferral:** Existing path remains active.

## 4. Timestamp-Reuse Exception

**Evidence:** Current filenames identify archived sessions; reuse may imply continuity but could obscure a new export event. **Recommendation:** Do not reuse a filename timestamp automatically; preserve the original session timestamp as metadata and give each rendition/event its own timestamp evidence. **Alternative:** Permit exact active-filename succession after archive-copy verification. **Advantages:** The recommendation keeps session and export times distinct. **Risks:** New filenames may disrupt current links. **Policy change:** Define timestamp types and exception criteria. **Technical change:** Separate session, source-created, export, and placement fields. **Deferral:** No filename is derived.

## 5. Legacy Time-Only Filename Conversion

**Evidence:** Sixty-seven hosted candidates use time-only filenames; two time-only prefixes are duplicated across the full baseline. **Recommendation:** Preserve current names until source time, pathname, and succession policies are approved; never derive a year from title or time alone. **Alternative:** Convert to year-leading names from owner-approved source-created time. **Advantages:** Deferral avoids false chronology. **Risks:** Legacy names remain collision-prone. **Policy change:** Approve timestamp authority. **Technical change:** Collision-checked derivation and redirect/preference mapping. **Deferral:** Recorded in the collision register.

## 6. Source-Created-Time Authority

**Evidence:** Historical audit evidence contains 161 source-created times and three unresolved cases. **Recommendation:** Treat authenticated source JSON or separately authorized direct source evidence as primary, with event-specific provenance. **Alternative:** Use Prompt #35 time when source time is unavailable. **Advantages:** Source time reflects conversation creation. **Risks:** It may differ from session completion/export time and may be missing. **Policy change:** Establish a timestamp hierarchy. **Technical change:** Typed timestamp fields and evidence locators. **Deferral:** Destination filenames remain unresolved.

## 7. Prompt #35 Timestamp Role

**Evidence:** Prompt #35 is canonical archival session metadata; only 35 files use the current convention. **Recommendation:** Preserve it as the Grand Chronology session-record timestamp, not as an inferred source-created or export-event time. **Alternative:** Use it as filename authority for legacy succession. **Advantages:** The recommendation preserves methodological meaning. **Risks:** Another timestamp is needed for source and event chronology. **Policy change:** Define typed time semantics. **Technical change:** Separate database columns. **Deferral:** Existing metadata remains unchanged.

## 8. Conversation-ID Authority

**Evidence:** Ninety-seven IDs are embedded, 64 were historically reconciled, and three remain unmatched. **Recommendation:** Accept a full provider UUID only from direct rendition/source evidence or an approved historical identity record; never from titles/timestamps. **Alternative:** Require direct current-source confirmation for all 164. **Advantages:** The recommendation preserves useful historical evidence. **Risks:** Reconciled IDs may require revalidation before operation. **Policy change:** Define admissible evidence tiers. **Technical change:** ID status, method, confidence, and evidence fields. **Deferral:** Three remain unresolved; no source access occurs.

## 9. Branch-Snapshot Authority

**Evidence:** Conversation identity does not determine branch; two files have known historical divergence. **Recommendation:** Require visible-sequence or provider branch evidence for every operational export and explicit owner selection where divergence exists. **Alternative:** Use the currently visible branch by default. **Advantages:** Explicit authority prevents regenerated-answer substitution. **Risks:** Provider branch identifiers may be unavailable. **Policy change:** Define branch acceptance and unresolved handling. **Technical change:** Branch snapshot object and sequence hash. **Deferral:** Divergent cases remain open.

## 10. Preferred-Rendition Semantics

**Evidence:** Applications currently model each physical file as a session. **Recommendation:** Exactly one effective preferred rendition per logical session, with additive preference events and explicit historical retrieval. **Alternative:** Display all renditions equally. **Advantages:** Stable logical counts and clean default search. **Risks:** Preference errors can hide the intended rendition. **Policy change:** Define preference authority and rollback. **Technical change:** Normalized schema and preferred-only FTS. **Deferral:** Existing rendition remains de facto preferred.

## 11. Unknown-ID Treatment

**Evidence:** Three candidates lack an accepted match. **Recommendation:** Preserve them as unresolved legacy renditions and exclude them from operational export until identity is established. **Alternative:** Permit an owner-approved manual-source pilot without prior ID. **Advantages:** The recommendation avoids false matches. **Risks:** Some sessions may remain unmigrated. **Policy change:** Define exception evidence. **Technical change:** Null ID plus explicit unresolved state. **Deferral:** No loss; legacy files remain active.

## 12. Existing Big Bang Mark Zhao Evidence

**Evidence:** A production-quality additive event exists for conversation `6a529656-9908-83ea-9cc3-b15ee3efdb05`, hash `69ff306c…bb92`, but it was not authorized for placement. **Recommendation:** Retain it as historical pilot evidence only until the owner decides rendition identity, branch, path, and preference. **Alternative:** Authorize it later as the first normalized pilot input. **Advantages:** Existing reviewed evidence may reduce repeated export risk. **Risks:** Earlier scope may not satisfy later schema gates. **Policy change:** Disposition decision. **Technical change:** Import event metadata without copying transcript bytes into this package. **Deferral:** Evidence remains additive and inactive.

## 13. Existing Musical Protolanguage Evidence

**Evidence:** A Mark 6.8.1 test event exists for conversation `6a5ae2cb-6884-83ea-963a-30f9786df86b`, hash `2043201e…28a`. **Recommendation:** Retain as historical test evidence and consider it as a regression fixture reference, not an operational placement. **Alternative:** Use it in a separately authorized pilot. **Advantages:** Known source/rendition comparison. **Risks:** Test conditions may not equal production controls. **Policy change:** Disposition and reuse authority. **Technical change:** Event linkage. **Deferral:** No placement.

## 14. Failure Retention

**Evidence:** Adopted exporter policy requires preservation of failed, questionable, partial, or damaged outputs outside `GC TEXT FILES`. **Recommendation:** Retain every attempted export with event status, hash, and owner disposition in approved staging/evidence storage. **Alternative:** Retain only failures that reached human review. **Advantages:** Full traceability. **Risks:** Sensitive duplication and storage growth. **Policy change:** Retention location and duration. **Technical change:** Append-only event records. **Deferral:** No export means no failure artifact.

## 15. Repeat-Export Authority

**Evidence:** A passing export must not be repeated; failure-related repeats require authority and comparison. **Recommendation:** Require item-specific owner authority, preserve both attempts, and link the reason and disposition. **Alternative:** Allow one automatic retry for technical failure. **Advantages:** The recommendation minimizes branch/version drift. **Risks:** Slower remediation. **Policy change:** Repeat criteria. **Technical change:** Attempt sequence and predecessor fields. **Deferral:** No repeats.

## 16. Workbook Schema Alternatives

**Evidence:** All 432 transcripts map to 45 workbooks, but workbooks lack logical/rendition fields and include 203 populated planning/nontranscript rows. **Recommendation:** Use an external migration manifest for pilots; consider additive workbook fields only after normalized identity stabilizes. **Alternative:** Redesign all workbooks before migration. **Advantages:** External control avoids format and row risks. **Risks:** Temporary dual systems. **Policy change:** Workbook authority. **Technical change:** Optional stable-ID columns and validation. **Deferral:** Workbooks remain unchanged.

## 17. SQLite Schema Alternatives

**Evidence:** Schema 4 is physical-file centered. **Recommendation:** Normalize logical sessions, renditions, sources, branches, events, and preferences, with preferred-only search. **Alternative:** Retain `sessions` and add nullable grouping/preference columns. **Advantages:** Normalization expresses lineage and prevents duplicate counts. **Risks:** Larger migration and API change. **Policy change:** Approve model and compatibility window. **Technical change:** New schema/version and data migration. **Deferral:** Mark files are not added to the index.

## 18. Git Exceptional-Migration Validation

**Evidence:** Current guards correctly reject existing transcript/archive modification. **Recommendation:** Keep them unchanged; build a separate exact-manifest validator only if pathname succession is approved. **Alternative:** Forbid pathname succession entirely and require distinct paths. **Advantages:** Default safety remains strong. **Risks:** Exceptional logic is complex and high consequence. **Policy change:** Exact exception authority. **Technical change:** Fail-closed validator and fixtures. **Deferral:** Ordinary guard remains controlling.

## 19. Pilot Composition

**Evidence:** Big Bang and Musical Mark evidence already exist; citation-bearing and branch-divergent cases expose different risks. **Recommendation:** A later pilot should include one exact/no-citation session, one citation-heavy session, one historical reconciled-ID session, and—only with explicit authority—one branch-divergent case. **Alternative:** One low-risk direct-ID session only. **Advantages:** Broader pilot exercises core risks. **Risks:** Complex pilot may obscure failures. **Policy change:** Exact named population. **Technical change:** Frozen pilot manifest and fixtures. **Deferral:** No pilot.

## 20. Wave Size

**Evidence:** There are 164 candidates with heterogeneous formats and fidelity states. **Recommendation:** Begin, if ever authorized, with one pilot and then small manifest-bound waves no larger than a number the owner explicitly approves after measured pilot effort. **Alternative:** Topic-folder waves. **Advantages:** Small waves limit recovery scope. **Risks:** More administrative overhead. **Policy change:** Wave ceiling and acceptance gates. **Technical change:** Wave reports and atomic preference activation. **Deferral:** No wave.

## 21. Public Edition Exclusion

**Evidence:** `GC PUBLIC EDITION` is a separate publication boundary with its own history. **Recommendation:** Exclude it entirely from this migration program and evaluate publication effects only in a later separate project. **Alternative:** Add read-only downstream compatibility analysis to a later phase. **Advantages:** Prevents private/public boundary confusion. **Risks:** Later publication work remains. **Policy change:** Separate authority. **Technical change:** None in this project. **Deferral:** Public Edition is untouched.

## 22. Long-Term Legacy Parser Support

**Evidence:** The corpus permanently retains TXT, Superpower, and GPT-OSS/Ollama formats. **Recommendation:** Maintain versioned parser profiles indefinitely, backed by frozen fixtures and explicit format metadata. **Alternative:** Convert all legacy content to a normalized derived representation while retaining originals. **Advantages:** Direct support preserves source transparency. **Risks:** Ongoing maintenance. **Policy change:** Compatibility commitment. **Technical change:** Shared parser contract and historical search. **Deferral:** Existing applications continue current support; Mark remains unsupported.

## Conclusion

The recommended architecture favors immutable multiple renditions, explicit source and branch evidence, a separate preferred-rendition layer, an external pilot manifest, normalized search/counting, and unchanged default Git protection. These are recommendations only. The unresolved-decision register identifies the owner actions required before any later phase.
