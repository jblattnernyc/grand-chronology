# Grand Chronology Draft Runner Changelog

This changelog records material changes to the personal, nonofficial Grand Chronology Draft Runner. It does not form part of the official Grand Chronology Runner release history and does not alter the canonical 35-prompt protocol.

The format follows the established Grand Chronology Runner changelog structure. Version labels apply only to this personal tool.

## [Unreleased]

## [0.14.0-personal] - 2027-01-01

John Blattner tested and accepted the final source after visual and functional review. The private application remains unpackaged. All 29 tests passed, including three GUI tests. Of 384 comparisons against the initial 0.14.0-personal source, 256 preserved the original output and 128 added exactly one blank line for populated Custom notes.

- Added the Runner 4.1.0 NOTES editor after CONNECTOR SEARCH. The fixed draft declaration remains first in every Prompt #35. Following the January 1 spacing review, exactly one blank line separates the declaration from populated Custom text within the same field. None and blank Custom preserve the previous output.
- Added private schema 11 with retained Notes mode and text. Hard reset restores None and clears the editor. Multiline editors now track changes including paste without waiting for a key release.
- Added tests for exact prompt formatting, migration, copy-time timestamps, persistence, reset behavior and interface compatibility. The six-prompt profile and operational restrictions remain unchanged.

## [0.13.0-personal] - 2026-12-19

John Blattner confirmed satisfactory operation and formally accepted this release on December 19, 2026, at the close of Phase 3B.1.

Private feature revision from 0.12.0-personal for Runner 4.0.0 parity. Replace GPT-6 and GPT-6.2 choices with GPT-6.2 Sol, offer four efforts in two rows and default to Extra High. Rename HIGHER INTELLIGENCE to AUTOMATIC HIGHER INTELLIGENCE, preset On. Preserve historical values as inactive data, validate effort independently, and retain schema 10, independent state, fixed note and six prompts. John approved the interface. Source-only regression, self-tests and UI smoke testing passed.

December 19 visual review revision. The owner approved permanent GPT-6.2 Sol selection for fresh, resumed and reset sessions. Remove the saved-model warning and model validation gate. Always use Sol in both Prompt #35 identity lines. Keep supported efforts and other settings. The operator verifies any unfinished session before finalization. This supersedes the earlier unselected-model design within this release.

## [0.12.0-personal] - 2026-12-02

John Blattner accepted the Draft Runner source interface. This version remains source-only.

- December 2, 2026. Prompt #35 records observed Higher intelligence and Personalized suggestions. Each toggle offers only Off and On. Higher intelligence defaults to On and Personalized suggestions defaults to Off. Explicit current selections persist across ordinary saves.

## [0.11.0-personal] - 2026-11-29

- Offer GPT-6 and GPT-6.2 with GPT-6.2 / High as the fresh and Hard reset preset.
- Emit VISUAL ANSWERS and independent default-off SPACE SEARCH in Prompt #35.
- Require explicit model selection for a populated saved session missing its model. Preserve retired models and Library search state.

## [0.10.0-personal] - 2026-10-08

Status: source interface explicitly accepted by John Blattner on October 8, 2026. The owner subsequently confirmed its interface and saved settings and accepted the completed result for GPT-6 activation on the same date. Unpackaged script only.

- Align independently with Runner 3.3.0 GPT-6 presets, supported choices, Layout and visuals, and settings/metadata order. Retain the canonical six-prompt profile and fixed draft Notes.
- Incorporate Runner 3.2.0 fixed ChatGPT/OpenAI radio identities, omission of dictation from current output with exact inactive-state preservation, and completed-button color.
- Advance personal schema to 8 for Layout and visuals; preserve old supported selections, retired values, custom text, identifiers, and progress. Loading remains read-only. Preserve separate state, official-state refusal, reset distinctions, and external-service prohibition.
- Preserve prior release records and GPT-5.6 closeout. The owner accepted GPT-6 activation on October 8, 2026. Draft packaging and archival accession remain outside this completed revision.

- After renewed owner authorization, match Runner shared panel construction, navigation and reset spacing, explanatory notes, two-sentence closing guidance, radio reflow, and completed-button styling. Retain only the six-prompt, draft-final-prompt, identity, and state/operational distinctions. Cross-application GUI regression covers shared controls at narrow, standard, and wide sizes.

## [0.9.0-personal] - 2026-09-27

### Changed

- Aligned the radio-button settings groups and Prompt #35 labels and order with the owner-accepted Grand Chronology Runner 3.1.0 form. Moved Model and Thinking Effort before Settings; General now records Language and Enable Dictation; Personalization follows ChatGPT Memory, Custom Instructions, Writing, ChatGPT Characteristics, and Additional ChatGPT Settings.
- Replaced `English (US)` with `English` in the current language choices. Removed obsolete Higher Intelligence and Canvas controls and excluded Appearance and Pets from the current Prompt #35 form. Retained the six canonical draft prompt identifiers, fixed draft Notes immediately before the timestamp, two-column layout, original None/Custom text controls, and copy-time timestamp behavior.

### State and validation

- Advanced personal state to schema 7. Older `English (US)` values migrate to `English`; unsupported saved model and thinking-effort values remain unchanged, show no selected radio, and block Prompt #35 copying or completion until a supported selection is made. Retired settings and unfamiliar keys remain in saved state without appearing in the current form. Malformed state stops startup without overwriting the file.
- Synthetic embedded self-tests, 14 focused unit tests, and the non-persisting macOS Tk interface smoke test passed. These checks used temporary state or `persist=False`; no personal state file was read or modified.
- Updated derivation provenance to Runner 3.1.0 source SHA-256 `06a99452eb8e50409a22db82fc6d6accfd3c0bcf7ac1e4c70e509cf096906482`. The Draft Runner remains a private, nonofficial, unpackaged script with no external-service operation; no official Runner source was changed.

### Owner acceptance

- On September 27, 2026, John Blattner independently ran the source GUI and explicitly accepted its interface. He confirmed the revised settings order and fixed draft Notes placement in a copied Prompt #35 example. Its Eastern, RFC 2822, UTC, and Unix timestamp fields are internally consistent. The example contains placeholder title and conversation-ID values and is not an official session record. Personal setting text was not copied into this changelog.
- No Draft Runner package or installation, Git operation, or archival accession is implied by source acceptance.

## [0.8.0-personal] - 2026-09-24

### Changed

- Matched Runner v3.0.0 timestamp behavior: every Prompt #35 Copy action captures one clock reading and emits the complete canonical Eastern, RFC 2822, UTC ISO 8601, and Unix timestamp line, archival marker, and summary request.
- Replaced manual Time Stamper guidance with an explicit copy-time preview placeholder. Timestamps are neither cached nor persisted; generation errors are reported before clipboard clearing.
- Retained canonical identifiers 1, 2, 14, 30, 31, and 35, the fixed draft Notes field, Conversation ID validation, GPT-5.6 defaults, personal state schema 6, and official-state refusal.
- Preserved the unpackaged, self-contained implementation and draft-only classification. No official Runner source, archived records, or model options changed.

### Validation and Provenance

- Added six focused timestamp/copy regression tests and Copy-button checks to the non-persisting UI smoke test. All six tests, embedded self-tests, the macOS UI smoke test with mocked clipboard, and repository/Runner documentation checks passed. Confirmed exact timestamp-formatter parity with Runner v3.0.0 and unchanged draft profile, Notes, state paths/schema, and model default.
- Updated source and README provenance to the current Runner v3.0.0 SHA-256. The Draft Runner does not import the official Runner at runtime.

## [0.7.0-personal] - 2026-09-09

### Added

- Added Writing between Memory and Record mode with default-off Reference my writing style, matching Runner v2.11.0 in the interface and Prompt #35.
- Included the setting in state persistence, normalization, prompt refresh, and reset synchronization.

### Compatibility and Validation

- Advanced personal state to schema 6; earlier states default the missing Writing field to Off and preserve unrelated settings and draft progress.
- Added self-tests for exact metadata placement, OFF/ON values, schema-5 migration, and persistence, plus interface smoke-test assertions.
- Preserved all six canonical identifiers and prompts, the fixed draft Notes field, separate personal state, and external-service and packaging restrictions.

### Provenance

- Updated source-header and README provenance to Runner v2.11.0, reviewed September 9, 2026, with its current SHA-256 checksum.

## [0.6.0-personal] - 2026-08-30

### Removed

- Removed **Icon Color** from the General settings interface because OpenAI removed the setting from General settings in the ChatGPT web interface.
- Removed `ICON COLOR` from Prompt #35 metadata so that `LANGUAGE` now follows `ACCENT COLOR` directly.

### Changed

- Advanced current interface and Prompt #35 parity from Grand Chronology Runner v2.9.0 to v2.10.0 while preserving the exact six-prompt profile and fixed draft Notes field.
- Advanced the personal state schema from version 4 to version 5. Older state containing `icon_color` remains readable; the retired key is ignored and omitted on the next personal-state save.
- Relocated the active private Draft Runner source and documentation to `GC APPS/GC RUNNER/docs/GC DRAFT RUNNER` without changing its six-prompt profile, state separation, draft-only classification, or external-service prohibition.

### Reliability and Safety

- Preserved topic, progress, navigation position, custom-field modes and text, Conversation ID, Library Search, memory migration, and the separate personal state path when loading older state.
- Preserved the draft-only classification and prohibition against ChatGPT, browser, external-service, transcript, spreadsheet, Verifier, SQLite-index, official Runner, packaging, installation, and distribution operations.

### Validation

- Replaced Icon Color default, option, persistence, fallback, and interface-presence tests with regression coverage for exact Prompt #35 General-field order, interface absence, and nondestructive schema-4 migration.
- Confirmed that a schema-4 `icon_color` key is ignored during loading and omitted from a schema-5 save without losing unrelated state.
- Confirmed that all six canonical draft prompts retain their exact identifiers, wording, relative order, and nonofficial classification.

### Provenance

- Updated the reviewed derivation source to Grand Chronology Runner v2.10.0 dated 2026-08-30 and recorded its SHA-256 checksum in the source header and README.

## [0.5.0-personal] - 2026-08-07

### Added

- Added **Icon Color** under General between **Accent Color** and **Language**, with Blue, Green, Yellow, Pink, Orange, Purple, and Black radio-button choices and Black as the default.
- Added `ICON COLOR` to Prompt #35 metadata between `ACCENT COLOR` and `LANGUAGE`.

### Changed

- Advanced current interface and Prompt #35 parity from Grand Chronology Runner v2.8.0 to v2.9.0 while preserving the exact six-prompt profile and fixed draft Notes field.
- Advanced the personal state schema from version 3 to version 4. Older state without Icon Color now defaults to `ICON COLOR: BLACK`.

### Reliability and Safety

- Preserved the separate personal state path, draft-only classification, fixed Notes field, and prohibition against ChatGPT, browser, external-service, transcript, spreadsheet, Verifier, SQLite-index, and official Runner operations.
- Normalized unsupported saved Icon Color values to the Black default without affecting unrelated personal state.

### Validation

- Added regression coverage for the Icon Color default, exact option order, Prompt #35 placement, state persistence, schema migration, invalid-value fallback, and interface visibility.
- Confirmed that all six canonical draft prompts retain their exact identifiers, wording, relative order, and nonofficial classification.

### Provenance

- Updated the reviewed derivation source to Grand Chronology Runner v2.9.0 dated 2026-08-07 and recorded its SHA-256 checksum in the source header and README.

## [0.4.0-personal] - 2026-08-03

### Added

- Added persistent `conversation_id` personal state, a visible Conversation ID field, exact lowercase hyphenated UUID validation, a clear nonfinal placeholder, and the required Prompt #35 line immediately after `AI-GENERATED TITLE`.
- Added default-off `adv_library_search` personal state and a **Library Search** control between **ChatGPT Voice** and **Connector Search**.
- Added the personal release version to the application window title.

### Changed

- Advanced current interface and Prompt #35 parity from Grand Chronology Runner v2.7.0 to v2.8.0 while preserving the exact six-prompt profile and fixed draft Notes field.
- Advanced the personal state schema from version 2 to version 3. Older state without Conversation ID or Library Search now defaults to a blank identifier and `LIBRARY SEARCH: OFF` without inference or backfilling.
- Preserved supplied Conversation ID text without normalization and blocked Prompt #35 copying or completion only when a nonempty supplied value is syntactically invalid.
- Recorded Library Search solely as manually selected metadata; the program does not access ChatGPT, a browser, ChatGPT Library, account data, files, or external services.

### Reliability and Safety

- Preserved the separate personal state path and continued to reject the official Runner state path for loading or saving.
- Retained atomic state saving, debounced ordinary edits, controlled save warnings, hard-reset synchronization, and retained text in disabled custom fields.
- Documented the owner-designated active private-program exception without extending authorization to any other `GC ARCHIVE` record or permitting deletion, renaming, or movement.

### Validation

- Added synthetic regression coverage for Conversation ID placement, placeholder behavior, exact validation, state persistence, default-off Library Search migration, and exact Advanced-setting output order.
- Expanded the graphical-interface smoke test to require the Conversation ID field and status, Library Search control, and version-visible window title.
- Confirmed that all six canonical draft prompts retain their exact identifiers, wording, relative order, and nonofficial classification.
- Passed the embedded self-tests and graphical-interface construction smoke test with managed Python 3.14.5 and Tk 9.0.4, and passed the complete 135-test offline project check.

### Provenance

- Updated the reviewed derivation source to Grand Chronology Runner v2.8.0 dated 2026-08-03 and recorded its SHA-256 checksum in the source header and README.

## [0.3.0-personal] - 2026-07-21

### Changed

- Added the **Suggested Prompts** toggle immediately after **Fast Answers** in the interface and Prompt #35 metadata.
- Replaced the deprecated saved-memory, browser-memory, and chat-history controls with the current consolidated **Enable Memory** toggle.
- Advanced the personal state schema from version 1 to version 2 while retaining the separate personal state path and six-prompt profile identifier.
- Updated current parity provenance to Grand Chronology Runner v2.7.0 and its reviewed source checksum.
- Preserved the six canonical draft prompts, fixed draft Notes field, and saved text in disabled custom fields.

### Migration and Reliability

- Added deterministic migration from the three legacy memory fields: any legacy `ON` value becomes `enable_memory: ON`; all legacy values off or absent become `OFF`; an explicit current `enable_memory` value takes precedence.
- Ensured the next state save omits deprecated memory keys while retaining topic, progress, navigation position, custom modes, and custom text.
- Verified the v0.2.1-personal source and personal state before applying the schema migration.
- Continued to reject the official Runner state path for loading and saving.

### Validation

- Added embedded regression tests for defaults, Prompt #35 field ordering, deprecated-field absence, every legacy memory migration path, explicit-value precedence, progress preservation, custom-text preservation, and schema-2 serialization.
- Expanded the graphical-interface smoke test to require **Suggested Prompts** and **Enable Memory** and to reject all three deprecated memory labels.
- Validated with the managed Python 3.14.5 and Tk 9.0.4 runtime.
- Confirmed that the official Runner source and official Runner state file remained unchanged.

### Documentation

- Updated launch and test commands to use the explicit managed Python 3.14.5 executable.
- Documented the state migration, current settings parity, and continued draft-only archival classification.

## [0.2.1-personal] - 2026-07-19

### Changed

- Added the party popper emoji to the completion title, producing `Grand Chronology draft sequence complete 🎉` with the same final placement used by the official Grand Chronology Runner.
- Retained the draft-specific completion wording and nonofficial classification.

### Validation

- Added a graphical-interface regression assertion for the exact completion title.
- Confirmed Python compilation, embedded self-tests, graphical-interface smoke tests, and completion-banner behavior pass.
- Confirmed the official Runner source remained unchanged.

### Documentation

- Updated the personal tool version and interface notes in `README.md`.

## [0.2.0-personal] - 2026-07-19

### Changed

- Reworked the graphical interface to follow the official Grand Chronology Runner's principal visual and interaction conventions.
- Replaced dropdown setting controls with compact radio-button groups using the official internal values and display labels.
- Restored the official field hierarchy, helper text, side-by-side Developer and User fields, conditional custom fields, navigation labels, prompt card, and completion-banner structure.
- Changed current-prompt headings to display their original canonical identifiers, including `Question 14`, `Question 30`, and `Question 31`.
- Retained a single-row navigator containing canonical identifiers `1`, `2`, `14`, `30`, `31`, and `35`.
- Preserved the explicit personal-tool warning, six-prompt progress total, draft-specific completion language, and unpackaged Python/Tkinter launch model.

### Reliability

- Added controlled graphical warnings for personal state-save failures while preserving atomic temporary-file replacement.
- Preserved the separate personal state file and the fail-closed prohibition against using the official Runner state path.
- Preserved compatibility with state created by `0.1.0-personal` without changing the state schema.

### Validation

- Expanded graphical-interface smoke checks to require radio-button settings, prohibit dropdown choice fields, verify all six canonical navigation buttons, and confirm default conditional-field states.
- Verified Prompt #35 remains identical to the official Runner output except for the approved fixed draft Notes field.
- Verified canonical numbering, progress transitions, completion behavior, reset behavior, hard-reset behavior, existing-state loading, and simulated save-error handling.
- Confirmed the official Runner source and official state file remained unchanged.

### Documentation

- Documented interface parity, native unpackaged-runtime differences, state-save warnings, and expanded graphical-interface validation in `README.md`.

## [0.1.0-personal] - 2026-07-19

### Added

- Created a self-contained, personal Python/Tkinter Runner for canonical Prompts #1, #2, #14, #30, #31, and #35.
- Preserved the selected prompts' exact canonical wording and original relative order without renumbering them as 1–6.
- Added Prompt #35 generation using the current GPT-5.6 identity, settings, personalization, and timestamp-placeholder structure.
- Added the fixed Prompt #35 field: `NOTES: This intentional Grand Chronology draft uses canonical Prompts #1, #2, #14, #30, #31, and #35; it is not an official 35-prompt session.`
- Added prompt copying, optional canonical numbering, progress tracking, direct canonical navigation, reset controls, and a completion banner.
- Added a dedicated profile identifier and a separate personal state file at `~/.grand_chronology_draft_runner_state.json`.
- Added embedded non-GUI self-tests, a graphical-interface construction smoke test, `--self-test`, `--ui-smoke-test`, and `--version` command-line options.

### Safety

- Added explicit refusal to load or overwrite the official Runner state file at `~/.grand_chronology_state.json`.
- Kept the tool outside the official application stack under `GC ARCHIVE/GC 2026/GC DRAFT RUNNER`.
- Excluded automatic prompt submission, ChatGPT control, transcript export, archive modification, spreadsheet updates, Verifier execution, SQLite index operations, packaging, and official Runner modification.
- Classified resulting conversations as intentional drafts that are ineligible for official 35-prompt status or an official Verifier `PASS`.

### Provenance

- Derived the personal implementation from Grand Chronology Runner v2.6.0.
- Recorded the official source path and derivation SHA-256 checksum in `README.md`.

### Documentation

- Added `README.md` with status, provenance, selected prompt profile, Prompt #35 behavior, launch instructions, testing commands, state separation, archival classification, operational scope, safety boundaries, and maintenance guidance.
