# Grand Chronology Runner Changelog

This changelog is compiled from the archived source, build scripts, logs, and documentation in the GRAND CHRONOLOGY directory.

Note: During the 0.x period, labels were working iteration tags and do not always map to strict calendar ordering.

## [Unreleased]

## [2.11.0] - 2026-09-08

### Added

- Added Writing between Memory and Record mode, with Reference my writing style defaulting to Off. Prompt #35 records `REFERENCE MY WRITING STYLE: OFF` or `ON` under `WRITING` in the same position.
- Connected the setting to prompt refresh, existing state persistence, and Hard reset. Older state files default the missing setting to Off without changing unrelated state.

### Validation

- Added regression coverage for the default, both metadata values, exact section order, saved-state compatibility, and ON/OFF round trips.

### Documentation

- Updated the Runner guides, canonical metadata example, and project user guide. Writing records a manually selected setting and does not access or configure ChatGPT.

### Packaging

- Advanced source release metadata to `2.11.0`, with bundle identifier `com.johnblattner.grandchronology.v2_11` and derived DMG name `Grand Chronology Runner v2.11.0.dmg`.
- Subsequently built the application and DMG on September 9, 2026, using the existing Python 3.14.5 arm64 builder environment. Validated DMG integrity, the enclosed application's strict code signature, release metadata, and embedded Writing implementation; confirmed that the packaged executable and metadata matched the build.
- John Blattner confirmed replacement of the installed application and successful GUI testing, reporting that the updates were present and the application ran correctly. Installation and GUI acceptance are owner confirmations.

## [2.10.0] - 2026-08-30

### Removed

- Removed the Icon Color control from Settings > General after the setting was removed from the ChatGPT web interface.
- Removed `ICON COLOR` from generated Prompt #35 metadata. The current General order is now Appearance, Contrast, Accent Color, Language, Higher Intelligence, and Enable Dictation.

### Compatibility

- Preserved backward-compatible loading of older state files containing `icon_color`; the retired key is ignored and omitted on the next save without affecting unrelated session state.
- Preserved existing archived transcripts and historical Runner records unchanged.

### Validation

- Replaced Icon Color default, option, placement, and persistence assertions with regression coverage for its absence, the exact current General-field order, and safe retirement of the legacy state key.

### Documentation

- Synchronized the Runner documentation, canonical Prompt #35 guidance, and project-level user guide with the current ChatGPT General settings.

### Packaging

- Advanced the synchronized Runner release metadata to `2.10.0` with bundle identifier `com.johnblattner.grandchronology.v2_10` and DMG name `Grand Chronology Runner v2.10.0.dmg`.

## [2.9.0] - 2026-08-07

### Added

- Added Icon Color under Settings > General between Accent Color and Language, with Blue, Green, Yellow, Pink, Orange, Purple, and Black choices and Black as the default.
- Added `ICON COLOR` to Prompt #35 metadata between `ACCENT COLOR` and `LANGUAGE`.

### Compatibility

- Added backward-compatible `icon_color` state loading and validation. Older states without the field and states containing an unsupported value load the Black default.

### Validation

- Added regression coverage for the Icon Color default, option order, Prompt #35 placement, state persistence, older-state migration, and invalid-value fallback.

### Packaging

- Advanced the synchronized Runner release metadata to `2.9.0` with bundle identifier `com.johnblattner.grandchronology.v2_9` and DMG name `Grand Chronology Runner v2.9.0.dmg`.

## [2.8.0] - 2026-08-03

### Added

- Added persistent `conversation_id` session state, an exact canonical UUID validator, visible validation status, the required Prompt #35 field immediately after `AI-GENERATED TITLE`, and a clear nonfinal placeholder when the field is blank.
- Added the default-off `adv_library_search` state and `LIBRARY SEARCH` Advanced control between ChatGPT Voice and Connector Search.

### Changed

- Preserved supplied Conversation ID text without normalization and blocked copying or marking Prompt #35 complete only when a nonempty supplied value is syntactically invalid.
- Extended backward-compatible state loading so older state files without Library Search default to `OFF`, while new and hard-reset sessions also default to `OFF`.

### Validation

- Added synthetic regression coverage for Conversation ID placement, placeholder behavior, exact validation, state persistence, Library Search migration, and the exact Advanced-setting output order.

### Documentation

- Clarified that structural compliance depends on the session record and that Grand Chronology Verifier use is entirely optional.

### Packaging

- Advanced the Runner release to `2.8.0` with bundle identifier `com.johnblattner.grandchronology.v2_8` and DMG name `Grand Chronology Runner v2.8.0.dmg`.
- Made `APP_VERSION` in `gc_runner.py` the single release-version authority and added fail-fast checks that reject disagreements among source, builder scripts, the PyInstaller specification, changelog, and user documentation before cleanup or build execution.

## [2.7.0] - 2026-07-20

### Added
- Added a `Suggested Prompts` Off/On toggle immediately after `Fast Answers` and included `SUGGESTED PROMPTS` in Prompt #35 metadata output.
- Added the current consolidated `Enable Memory` Off/On toggle and included `ENABLE MEMORY` under the Prompt #35 Memory section.

### Changed
- Replaced the active `Reference Saved Memories`, `Reference Browser Memories`, and `Reference Chat History` controls with the consolidated `Enable Memory` control used by the current ChatGPT web settings interface.
- Updated the canonical Prompt #35 example, Runner documentation, persistent state, and regression coverage for the current Personalization and Memory layouts.

### Compatibility
- Added backward-compatible state migration: an explicit `enable_memory` value takes precedence; otherwise, any enabled legacy memory control migrates to `ENABLE MEMORY: ON`, while all-off or absent legacy values migrate to `OFF`.
- Legacy memory keys are omitted when migrated state is subsequently saved. Existing archived transcripts remain unchanged.

### Packaging
- Renamed the active macOS builder directory from `Grand Chronology Runner Builder` to `GC RUNNER BUILDER` and synchronized active build paths, generated-artifact exclusions, repository safeguards, and documentation.
- Unified the full build workflow so only the completed, verified DMG opens for installation; removed the premature raw-app copy pause and the temporary staging-volume reopen.
- Added isolated local staging that strips File Provider metadata before application signing and DMG creation, automatic Runner DMG mount/staging cleanup, final disk-image verification, and an Enter-controlled installation pause after the finished DMG opens.
- Made ordinary builds reuse the existing managed `.venv` interpreter automatically instead of resolving an unqualified `python3` from `PATH`; first-time creation and forced recreation now require an absolute external `VENV_PYTHON`, and Apple system or developer-tools Python runtimes are rejected.
- Updated current build metadata and DMG naming to version `2.7.0` with bundle identifier `com.johnblattner.grandchronology.v2_7`.

### Validation
- Confirmed the renamed builder path, recreated local builder environment, Runner regression tests, and project-level non-packaging checks pass.

## [2.6.0] - 2026-07-10

### Added
- Added Appearance (System/Dark/Light), Contrast (System/Medium/Increased), and Accent Color (Default/Blue/Green/Yellow/Pink/Orange/Purple) under Settings > General, defaulting to System, System, and Default.
- Added the Personalization Pet field between Custom Instructions and About You with Default, Codex, Dewey, Fireball, Hoots, Rocky, Seedy, Stacky, BSOD, and Null Signal choices; Pet defaults to Default.
- Added the new General and Pet values to Prompt #35 metadata and persistent Runner state.

### Changed
- Replaced the Intelligence model choices with GPT-5.5 and GPT-5.6 Sol while retaining Instant, Medium, and High intelligence levels.
- Changed the default Intelligence selection to GPT-5.6 Sol with the High level.
- Added backward-compatible state normalization so saved GPT-5.5 selections remain valid while removed model choices migrate to the current GPT-5.6 Sol default.
- Updated the canonical Prompt #35 example and current model-generation documentation to use GPT-5.6 Sol and the `GC GPT-5.6` tree.

### Removed
- Removed Advanced Voice from active state, UI controls, and Prompt #35 metadata. Legacy `adv_advanced_voice` state is ignored and removed when state is resaved.

### Packaging
- Updated current build metadata and DMG naming to version `2.6.0` with bundle identifier `com.johnblattner.grandchronology.v2_6`.
- Cleared inherited extended metadata before signing and removed regenerated Finder metadata afterward, added strict signature verification for both app and DMG builds, and stopped automatically opening `dist` after the app build so packaged artifacts remain valid.

## [2.5.2] - 2026-07-10

### Changed
- Restored the compact April Session Details captions and the single `Topic (x)` field while preserving the current Settings, Intelligence, right-pane, navigation, and reset interfaces.
- Restored one-topic generation for all applicable prompts and unconditional ChatGPT Prompt #35 metadata with a quoted `AI-GENERATED TITLE`.
- Restored permissive Copy and Mark asked & Next behavior; archival structure remains the Verifier's responsibility.
- Retained atomic temporary-file replacement while debouncing ordinary field-edit saves and preserving immediate durable saves for workflow checkpoints and application close.

### Removed
- Removed the experimental session-profile, Local Ollama, and secondary Prompt #1 subject controls and their active state, generation, validation, test, and documentation paths.
- Removed the Prompt #35 timestamp-confirmation checkbox and its completion gate.
- Removed blocking field and placeholder validation from the Runner workflow.

### Packaging
- Updated current build metadata and DMG naming to version `2.5.2` while retaining bundle identifier `com.johnblattner.grandchronology.v2_5`.

## [2.5.1] - 2026-07-10

### Added
- Added an optional contextual Prompt #1 subject while preserving the exact `What is …?` frame and the canonical topic for Prompts #2–34.
- Added explicit `CHATGPT` and `LOCAL_OLLAMA` session profiles. Local Ollama output declares `SESSION PROFILE: LOCAL_OLLAMA`, omits `AI-GENERATED TITLE`, and records required runtime, model, and API endpoint fields.
- Added blocking validation for blank and unresolved-placeholder topic and Prompt #35 metadata values.
- Added a required user confirmation that the final Prompt #35 Time Stamper line replaced the timestamp placeholder before Prompt #35 can be marked complete.
- Added focused regression tests and a `make test` target.

### Changed
- State persistence now uses an atomic temporary-file-and-replace operation.
- Hard reset now synchronizes every visible control and text field with the new default state.
- Editing session metadata now clears the timestamp-replacement confirmation so a changed Prompt #35 block must be reconfirmed.
- `make check` now includes the Runner regression suite.

### Documentation
- Documented contextual Prompt #1 behavior, Local Ollama metadata, completion validation, atomic persistence, and full hard-reset synchronization.

## [2.5.0] - 2026-06-17
### Added
- Added `Higher Intelligence` and `Enable Dictation` Off/On toggles under Settings > General, defaulting to `On` and `Off` respectively, and included `HIGHER INTELLIGENCE` and `ENABLE DICTATION` in Prompt #35 metadata output.

### Packaging
- Updated current build metadata to version `2.5.0`.
- Updated the active bundle identifier to `com.johnblattner.grandchronology.v2_5`.
- Updated default DMG naming to `Grand Chronology Runner v2.5.dmg`.

## [2.4.0] - 2026-06-11
### Added
- Added a local `Makefile` with `help`, `run`, `check`, `python-check`, `docs-check`, `build`, `build-app`, `build-dmg`, `version`, `clean-preview`, and `clean` targets for conservative source maintenance and builder-script delegation.
- Documented the read-only archive policy for existing archived transcript files under `GC TEXT FILES`.
- Added a visible vertical scrollbar to the right-side prompt and Prompt #35 metadata viewer.

### Changed
- Updated Prompt #35 guidance to use a terminal Time Stamper line with local Eastern Time (America/New_York), RFC 2822, UTC ISO 8601, `UNIX TIMESTAMP`, the archival marker, and the closing summary request.
- Aligned Time Stamper documentation with second-level UTC ISO 8601 output using `$1 Format` `Y-m-d\TH:i:s\Z`, avoiding the extension's pseudo-microsecond `u` token.
- Replaced the old Thinking-mode default model string with the current Intelligence model picker defaults: model `5.5` and level `High`.
- Reorganized Prompt #35 settings metadata into `GENERAL` and `INTELLIGENCE` subsections, with `MODEL` and `LEVEL` fields under `INTELLIGENCE`.
- Rendered 5.x model selections with the `GPT-` prefix in Prompt #35 metadata while preserving compact 5.x labels in the Runner controls.
- Restored the Prompt #35 timestamp placeholder text to `(ENTER TIMESTAMP HERE)`.

### Packaging
- Added `VENV_PYTHON` and `RECREATE_VENV` controls to the active PyInstaller builder.
- The active builder now refuses to reuse an existing `.venv` when its Python implementation, version, or architecture differs from the requested interpreter.
- Updated current build metadata to version `2.4.0`.
- Updated the active bundle identifier to `com.johnblattner.grandchronology.v2_4`.
- Updated default DMG naming to `Grand Chronology Runner v2.4.dmg`.

### Documentation
- Aligned the canonical Prompt #35 example in `GC_GUIDELINES.md` with the v2.4.0 Runner metadata hierarchy.
- Documented the Python 3.14.5 builder runtime and the explicit virtual-environment rebuild command for current app packaging.

## [2.3.0] - 2026-04-23
### Added
- Added a `Fast Answers` Off/On toggle under Characteristics and included `FAST ANSWERS` in Prompt #35 metadata output.
### Changed
- Updated the default assistant model string to `GPT-5.5 Thinking - Extended Thinking`.
- Set `Include numbering when copying (1-34)` to off by default for new and reset Runner state.
### Packaging
- Updated current build metadata to version `2.3.0`.
- Updated the active bundle identifier to `com.johnblattner.grandchronology.v2_3`.
- Updated default DMG naming to `Grand Chronology Runner v2.3.dmg`.

## [2.2.0] - 2026-03-20
### Changed
- Added `Advanced Voice` back into the active Advanced settings schema, positioned between `ChatGPT Voice` and `Connector Search`.
### Packaging
- Updated current build metadata to version `2.2.0`.
- Updated the active bundle identifier to `com.johnblattner.grandchronology.v2_2`.
- Updated default DMG naming to `Grand Chronology Runner v2.2.dmg`.
### Documentation
- Updated the active Runner README and User Guide for the v2.2 release and current Advanced settings layout.

## [2.1.0] - 2026-03-05
### Changed
- Promoted the active runner program to `gc_runner.py` for the current release workflow.
- Updated the default assistant model string to `GPT-5.4 Thinking - Extended Thinking`.
- Reduced Advanced settings to four toggles: Web Search, Canvas, ChatGPT Voice, and Connector Search.
### Packaging
- Established `Grand Chronology Runner Builder` as the active build directory.
- Replaced versioned build-script names with stable script names: `build_all.sh`, `build_mac_app_pyinstaller.sh`, `clean_old_builds.sh`, and `make_app_dmg.sh`.
- Added current PyInstaller spec: `Grand Chronology Runner.spec` (bundle ID `com.johnblattner.grandchronology.v2_1`).
### Documentation
- Updated active Runner documentation and agent policy references for `gc_runner.py` and the current builder workflow.

## [2.0.2] - 2026-02-22
### Added
- Third-pass recovery assessment of unresolved conversation-title gaps using message-level signature extraction from `conversations.json` with conservative multi-turn validation.
- Formal distinction between exploratory topical overlap and strict recovery classification in historical provenance review.
### Documentation
- Added third-pass archival artifacts:
  - `GC ARCHIVE/GC 2026/GC HISTORY/2026-2-22 5-59-12-Third_Pass_Gap_Assessment.md`
  - `GC ARCHIVE/GC 2026/GC HISTORY/2026-2-22 5-59-12-Third_Pass_Strict_Signature_Reconciliation.csv`
  - `GC ARCHIVE/GC 2026/GC HISTORY/2026-2-22 5-59-12-Third_Pass_Exploratory_Signature_Reconciliation.csv`
  - `GC ARCHIVE/GC 2026/GC HISTORY/2026-2-22 5-59-12-Third_Pass_Unresolved_Targets.csv`
  - `GC ARCHIVE/GC 2026/GC HISTORY/2026-2-22 5-59-12-Third_Pass_Summary.txt`

## [2.0.1] - 2026-02-22
### Added
- Historical provenance expansion for the Runner lineage based on archived transcripts, export metadata, and recovered generator artifacts.
- A pre-release methodology section documenting the 2023-2024 formation of the fixed-question workflow before the first archived Runner script.
- Clearer transition markers from pre-fixed template variants to the canonical 35-prompt architecture.
### Changed
- Reframed legacy 0.x entries to separate question-template convergence from Prompt #35 metadata-contract convergence.
- Strengthened date anchoring for early generator milestones and related documentation snapshots.
### Documentation
- Correlated this changelog update with the new historical synthesis artifacts:
  - `GC ARCHIVE/GC 2026/GC HISTORY/2026-2-22 5-9-39-Grand_Chronology_Master_Chronology_Report.md`
  - `GC ARCHIVE/GC 2026/GC HISTORY/2026-2-22 5-24-36-Grand_Chronology_Evidence_Ledger.csv`

## [2.0.0] - 2026-01-02
### Added
- #35 metadata block expanded to include SETTINGS, PERSONALIZATION, CHARACTERISTICS, CUSTOM INSTRUCTIONS, ABOUT YOU, MEMORY, RECORD MODE, and ADVANCED sections.
- Language selector (Auto-detect, English (US)) with uppercase output in #35.
- Custom instructions and about-you fields now preserve multi-line output in #35.
- Additional toggles for memory, record history, and advanced features (web search, code, canvas, voice, connector search).
### Changed
- Default assistant model updated to GPT-5.2 Thinking - Extended Thinking.
- State model expanded to persist all new fields in `~/.grand_chronology_state.json`.
### Packaging
- New v2 builder scripts: `build_all_v2.sh`, `build_mac_app_pyinstaller_v2.sh`, `clean_old_builds_v2.sh`, `make_app_dmg_v2.sh`.
- Info.plist version stamping to 2.0.0 with bundle ID `com.johnblattner.grandchronology.v2`.
- DMG packaging flow with background image and Finder layout.
### Documentation
- Added v2 README and User Guide.

## [2.0.0] Development milestones
- 2026-01-01: Final v2 build captured in build logs; v2 docs updated.
- 2025-12-31: New timestamp template drafted; build_all_v2 run recorded.
- 2025-12-27: First v2 PyInstaller build and DMG creation recorded.

## CS50x Final Project submission milestone - 2025-10-02

- The Grand Chronology Template Generator, Runner, and Verifier were packaged and submitted together as John Blattner's Final Project for CS50x, Harvard University's online offering of *CS50: Introduction to Computer Science*.
- This submission marks the consolidation of the preexisting Grand Chronology methodology into a unified, documented Python software toolchain.
- Grand Chronology was subsequently selected for inclusion in the official [CS50x Gallery of Final Projects](https://cs50.harvard.edu/x/gallery/).

## [1.0.0] - 2025-08-25
### Added
- Tkinter desktop runner with two-pane layout, prompt navigation, progress bar, and completion banner.
- Clipboard copy workflow with optional numbering for prompts 1-34.
- Session metadata fields including conversation title, AI-generated title, assistant/model, developer, and user.
- Persistent state saved to `~/.grand_chronology_state.json`.
### Packaging
- PyInstaller onedir build script with Info.plist version stamping (1.0.0 / 100) and bundle ID `com.johnblattner.grandchronology`.

## [0.9.x] Prototype phase - 2025-08-21 to 2025-08-28
- Web and native prototypes: single-file HTML runner, React runner, SwiftUI macOS app, and Electron packaging script.
- Prototype UIs already reminded users to complete #35 (AI-generated title + triple-format timestamp + summary request).
- Local persistence and completion banner behavior tested in browser-based prototypes.
- Early PyInstaller builds and rebuild attempts captured in terminal logs (GrandChronology.app and Grand Chronology Runner.app).

## [0.4.x] Metadata and template evolution - 2024-12-04 to 2025-02-23
### Added/Changed
- Metadata layout discussions evaluated blank-line separation for the topic header in exported chats.
- Timestamp template expanded to multi-format output and introduced ASSISTANT/DEVELOPER field labeling.
- Template refinement work standardized uppercase topic headers and manual timestamp placeholders.
- Decorative bar separators were removed to simplify the metadata block.
- Prompt #35 closure conventions stabilized around archival wording plus explicit summary-request phrasing.

## [0.3.x] Template generator iteration - Late 2024 to early 2025
- Python template generator drafts explored metadata formatting and decorative bar lengths.
- Naming discussions favored `grand_chronology.py` for the CLI tool.
- Interactive and argparse-capable generator variants were iterated in parallel before packaging-oriented consolidation.
- A preserved generator snapshot was later archived at `GC APPS/GC RUNNER/docs/grand_chronology.py` (dated 2025-03-05), capturing canonical Q1-Q34 prompts plus Q35 metadata scaffolding.

## [0.2.x] CLI template generator - 2025-08-08
- `grand_chronology.py` archived as the CLI script to generate the 35-question template and base metadata block.
- CLI output validated with a Big Bang test run (35 prompts + metadata block).

## [0.1.x] Early template script - 2024-09-26
- First archived Python template generator (`gctemplate.py`), establishing the 35-question list and metadata concept.

## [Pre-0.1] Methodological lineage (pre-Runner codification) - 2023-01-31 to 2024-09-25
### Established process foundations
- 2023-01-31: Earliest ChatGPT usage captured in export metadata (`conversations.json`), establishing the historical starting point for the workflow.
- 2023-02-24: Early queue research files already show repeated chronology/historiography prompts and explicit process language ("this is part of a process").
- 2023-04-19: `GRAND CHRONOLOGY (continued)` records cross-domain chronological ordering from cosmological epochs through modern historical periods.
- 2023-05-24: Topic-template transcripts (for example, Quark Epoch) demonstrate a repeatable USER/ASSISTANT examination pattern with timeline and historiography emphasis.
- 2023-05-29: Conversation titles such as "Grand Chronology Visualization" and "Grand Chronology of Everything" indicate explicit project identity formation.
### Template convergence before Runner scripts
- 2024-05: Captured framework variants include a 32-item structure with integrated timestamp line, indicating a transitional pre-canonical stage.
- 2024-05: Explicit fixed-template intent appears in archived chats, with topic substitution (`x`) preserved as the planned variable.
- 2024-09-21: Archived template files show a full 35-item structure ending with `[TIMESTAMP]`, immediately preceding script codification.
### Prompt #35 metadata groundwork
- 2024-04 through 2024-12: Timestamp parsing and metadata field discussions converge on AI-GENERATED TITLE, ASSISTANT, DEVELOPER, USER ordering.
- Multi-format timestamp discipline (human-readable UTC text, RFC 2822, ISO 8601, and in several stages Unix) is established before Runner packaging milestones.
- Decorative separators were identified as a formatting-friction source and later simplified, improving archival robustness and parser stability.
