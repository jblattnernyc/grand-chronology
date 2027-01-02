# Grand Chronology Runner Changelog

This changelog is compiled from the archived source, build scripts, logs, and documentation in the GRAND CHRONOLOGY directory.

Note: During the 0.x period, labels were working iteration tags and do not always map to strict calendar ordering.

## [Unreleased]

## [4.1.0] - 2027-01-01

**Installed and accepted January 1, 2027.** John Blattner approved the source interface and subsequently tested and accepted `/Applications/Grand Chronology Runner.app`. The minor increment from 4.0.0 adds a backward-compatible capability in the existing optional metadata position. Existing sessions require no migration. The bundle identifier is `com.johnblattner.grandchronology.v4_1`.

All 48 Runner tests, including five isolated GUI tests, passed against source and again against the installed embedded code. The embedded code matched the accepted source. All 44 Verifier tests passed. Across 96 comparisons with 4.0.0, the only expected prompt difference was the populated optional section. The 4.1.0 DMG passed checksum verification. Its application and the installed copy passed strict ad-hoc signature checks. A temporary-home launch confirmed 4.1.0. The release is not notarized.

- Replaced the unreleased File menu design with a permanent None/Custom NOTES editor matching MORE ABOUT YOU. Omit unused Notes entirely, including blank Custom text. Preserve the automatic timestamp and ordinary Prompt #35 spacing.
- Retain all five text values and modes through disabling, completion, progress resets, new runs, ID changes and restart. Hard reset clears the five values and restores None. Existing files without `notes_mode` default to None. The previous experimental association and activation keys have no effect.
- Removed Notes-specific dialogs, ID binding and content checks. General final-action checks remain. Multiline edits now refresh the preview on text changes including menu paste.
- Added source, GUI and synthetic Verifier coverage. Updated the application and project guidance. Verifier remained unchanged. John Blattner separately accepted the private Draft Runner 0.14.0-personal [source revision](<docs/GC DRAFT RUNNER/CHANGELOG.md>) on January 1, 2027.

## [4.0.0] - 2026-12-19

John Blattner confirmed satisfactory operation and formally accepted this release on December 19, 2026, at the close of Phase 3B.1.

Major change from 3.5.0. GPT-6 and GPT-6.2 lose finalization support and the required HIGHER INTELLIGENCE label becomes AUTOMATIC HIGHER INTELLIGENCE. Retain old model strings as inactive data. Use one GPT-6.2 Sol radio and two effort rows, default Extra High and automatic On. Retain copy-time timestamps and all 21 settings. The new bundle family is v4_0. John approved the revised interface. The application on the disk image and installed application passed strict code signature checks. Runner 4.0.0 replaced 3.5.0 in `/Applications` and passed launch and regression checks.

December 19 visual review revision. The owner approved permanent GPT-6.2 Sol selection for fresh, resumed and reset sessions. Remove the saved-model warning and model validation gate. Always use Sol in both Prompt #35 identity lines. Keep supported efforts and other settings. The operator verifies any unfinished session before finalization. This supersedes the earlier unselected-model design within this release.

## [3.5.0] - 2026-12-02

John Blattner accepted the source interface. Runner 3.5.0 was built and installed at `/Applications/Grand Chronology Runner.app`. Both the packaged and installed copies passed strict signature verification and all 39 Runner regression tests. The installed executable displayed the 3.5.0 window.

- December 2, 2026. Prompt #35 records observed Higher intelligence and Personalized suggestions. Each toggle offers only Off and On. Higher intelligence defaults to On and Personalized suggestions defaults to Off. Explicit current selections persist across ordinary saves.

## [3.4.0] - 2026-11-29

- Offer GPT-6 and GPT-6.2 with GPT-6.2 / High as the fresh and Hard reset preset.
- Emit VISUAL ANSWERS and independent default-off SPACE SEARCH in Prompt #35.
- Require explicit model selection for a populated saved session missing its model. Preserve retired models and Library search state.

## [3.3.0] - 2026-10-08

Status: both source interfaces owner-accepted on October 8, 2026. Runner 3.3.0 built, packaged, installed, and technically verified. John Blattner subsequently confirmed the installed interface and saved settings and accepted the completed result; GPT-6 was activated on October 8, 2026.

### Changed

- Preserve the accepted October 1 interface conventions. Radio choices reflow only when needed, retaining four tone columns when space permits; long custom-instruction captions wrap without moving the editor. Correct the right-pane sizing constraint so the prompt viewer fits the window.

- Offer only GPT-5.6 Sol and GPT-6, with GPT-6 preferred. Apply the approved owner presets to fresh, deliberately reset, and missing fields while preserving existing supported saved selections.
- Add Layout and visuals (Default/Simple; Simple preset). Match the October 8 order: Memory, Writing, Characteristics, Custom Instructions, Additional ChatGPT Settings; Characteristics follows Base style and tone, Warmth, Enthusiasm, Emoji, Layout and visuals, Headers and lists.
- Remove Nerdy from the current tone choices; preserve retired values and require supported model, effort, tone, and layout selections before Prompt #35 copying or completion. Preserve canonical prompts, UUID validation, copy-time timestamps, fixed identities, custom text, progress, and reset distinctions.
- Synchronize prospective documentation and source-derived release identity to 3.3.0, bundle `com.johnblattner.grandchronology.v3_3`, and `Grand Chronology Runner v3.3.0.dmg`. GPT-6 became active following final owner acceptance on October 8, 2026.

### Authorized build and installation

- After explicit acceptance of both source interfaces, build the official application and DMG with the inspected canonical workflow in temporary staging. Reuse the existing managed environment without replacing dependencies or changing immutable flags or recursive permissions.
- Verify normalized embedded-code correspondence to the accepted source, all 36 Runner tests against both built and installed embedded code, complete bundle contents, DMG checksum, and strict signatures for the DMG application and installed application.
- Install version 3.3.0, bundle `com.johnblattner.grandchronology.v3_3`, at `/Applications/Grand Chronology Runner.app`. Retain verified prior outputs and a rollback copy until final owner acceptance. Preserve personal state; no normal installed-app launch was performed during technical validation.
- The release is ad-hoc signed and not notarized. The separate installed-interface and final activation acceptance gates were completed on October 8, 2026. Draft Runner remains unpackaged.

- The canonical repository dist copy exhibits the known macOS metadata-related strict-signature limitation. Its file inventory matches the installed bundle, and a temporary copy verifies after clearing only its extended attributes, without re-signing. The installed and DMG copies pass strict verification.

## [3.2.0] - 2026-10-01

Status: source phase complete; source interface, including the completed-button color, accepted by John Blattner on October 1, 2026. The source phase excluded building and installation. Under subsequent authorization, the application and DMG were built and validated across October 1–2, 2026. Runner 3.2.0 was installed and verified under separate authorization on October 2, 2026. John Blattner accepted the installed application on October 2, 2026, confirming that saved settings and the updated interface appear correctly. The completed revision folder was accessioned into GC ARCHIVE/GC 2026 on October 2, 2026, under separate authorization.

### Changed

- Keep Assistant and Developer visible in their existing positions as single-option, preselected ChatGPT and OpenAI radio buttons. Prompt #35 enforces both identities independently of saved state; the selected model remains in parentheses and on the separate MODEL line.
- Remove Enable Dictation from the active General controls and future Prompt #35 output. October 1 evidence places it on the excluded Voice settings page. Retain the separate CHATGPT VOICE toggle under Additional ChatGPT Settings.
- Preserve the accepted radio buttons, None/Custom editors, layout, presets, canonical prompts, and copy-time timestamp behavior. Codex instructions and reference photos remain outside the standard form; More about you remains supported.

- Following owner visual feedback, use one preselected radio option for each fixed identity. Explanatory notes fill the available left-panel width and wrap on resize. The closing note now reads: "Before copying Prompt #35, enter the AI-generated title and Conversation ID. Copy adds the timestamp and requests a conversation summary."

- Add the owner-authorized muted green completed-checklist style while preserving the existing ttk.Button widgets, six-column geometry, check marks, saved progress, and navigation. John Blattner accepted the color treatment on October 1, 2026. The exact pre-color source/test snapshot remains preserved as revision evidence.

### Compatibility and validation

- Preserve saved assistant_name, developer_name, and enable_dictation strings exactly as inactive data, including through unrelated edits and Reset progress. Hard reset retains its deliberate full-reset behavior.
- Update the prospective canonical metadata schema and current documentation; preserve historical records and the separate Draft Runner 3.1.0-based behavior.
- Add synthetic identity, dictation-retirement, save/reload, single-option-radio, and three-generation metadata interoperability coverage. Synchronize source release metadata to 3.2.0 and bundle identifier com.johnblattner.grandchronology.v3_2 without building a bundle.

### Subsequent authorized build and packaging

- Preserve and verify the prior dist/release outputs and installed 3.1.0 application in `/Users/john-blattner/Documents/Grand Chronology Runner Recovery/2026-10-01` before build cleanup.
- Run `build_all.sh` to build the 3.2.0 arm64 application and verified DMG; stop at the installation prompt. All 33 tests passed against the embedded Runner code, and a temporary packaged-process test passed using synthetic state and a mocked clipboard.
- Verify that the DMG application matches the build contents and passes strict signature verification. The repository build copy reports the previously documented macOS metadata-related strict-signature error. The application is ad-hoc signed and is not notarized.
- Confirm the installed 3.1.0 application is unchanged. No installation, Git operation, or archival accession occurred.

### Subsequent authorized installation

- Install Runner 3.2.0 from the verified DMG at `/Applications/Grand Chronology Runner.app` on October 2, 2026. Verify version, bundle identifier, complete file and symlink inventory, and strict signature at the installed path.
- Preserve and reverify all recovery copies. The 3.1.0 recovery app developed the documented macOS extended-attribute signature issue; an identical temporary copy passed after clearing only that temporary copy's extended attributes. Preserved recovery files were not modified.
- Retain the prior installation temporarily for rollback during replacement, then remove the temporary installation and mount directories after successful verification. Register the installed application with Launch Services without launching it. Personal state was not accessed. No Git operation or archival accession occurred.

### Subsequent authorized archival placement

- Move the completed revision folder once to [GC ARCHIVE/GC 2026/CHATGPT PLUS SETTINGS REVISION - 2026-10-01](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/CHATGPT PLUS SETTINGS REVISION - 2026-10-01>) on October 2, 2026. Verify all 59 files, including the inventory, against their pre-move contents; confirm the original root path is absent.
- Preserve the recovery copies and treat the accessioned folder as immutable historical evidence. No Git operations or filesystem immutable-flag changes were performed during placement.

## [3.1.0] - 2026-09-26

Status: source interface accepted by John Blattner on September 26, 2026 after running gc_runner.py and reviewing its appearance. Three owner-supplied screenshots document the visual review. The macOS application bundle was built and validated under separate authorization, then installed and verified on September 27, 2026. No DMG was created.

### Changed

- Applied the owner-approved Prompt #35 schema change within version 3. Composer MODEL and THINKING EFFORT precede SETTINGS; GENERAL contains LANGUAGE and ENABLE DICTATION. PERSONALIZATION follows CHATGPT MEMORY, CUSTOM INSTRUCTIONS, WRITING, CHATGPT CHARACTERISTICS, and ADDITIONAL CHATGPT SETTINGS.
- Renamed WARM, ENTHUSIASTIC, and HEADERS & LISTS to WARMTH, ENTHUSIASM, and HEADERS AND LISTS; instruction text uses CHATGPT CUSTOM INSTRUCTIONS. This is a breaking metadata-label/order change explicitly approved by the owner.
- Restored the accepted 3.0.0 radio-button controls, original None/Custom text layout, two-column presentation, and existing navigation/help conventions. Removed the attempted revision's editable dropdowns, added explanatory paragraph, and local-runtime profile interface.
- Omitted unavailable Higher Intelligence and Canvas controls. Appearance and Pets are excluded by scope; Account remains excluded. Retained the fixed prompt sequence, identity requirements, copy-time timestamp, and closing summary request.

### Compatibility and validation

- Explicitly migrate English (US) to English. Retain unsupported saved model/effort values without selecting a radio; Copy and Mark asked for #35 require an explicit supported selection. Other prompts and navigation remain usable.
- Preserve retired fields, unknown JSON keys, and inert legacy profile/runtime data. Normalize recognized setting spellings only. Preserve current-memory precedence and original legacy memory keys. Invalid state stops loading before autosave.
- Added synthetic migration, field-order, UI, and old/new Verifier interoperability tests. Development and preview use isolated synthetic state.
- The unaccepted attempted 4.0.0 source and its reports, including its original changelog entry, were preserved in the authorized workspace before corrective edits. It is not an accepted release.
- Updated active documentation and source-derived release metadata for 3.1.0 (`com.johnblattner.grandchronology.v3_1`). The dated semantic contract remains historical; a successor requires separate authorization.

### Built application validation — September 26, 2026

- Built the accepted 3.1.0 source with an exact copy of the existing builder in isolated temporary storage, preserving the earlier 3.0.0 build. Retained the new application at `GC RUNNER BUILDER/dist/Grand Chronology Runner v3.1.0.app`.
- Verified `CFBundleShortVersionString` and `CFBundleVersion` as `3.1.0`, bundle identifier `com.johnblattner.grandchronology.v3_1`, and exact embedded-code correspondence to the accepted source. The staged and retained bundle file trees matched byte for byte.
- A temporary QA bundle with a state-redirection test hook exercised the packaged executable and real Tk interface using synthetic state and a mocked clipboard. Prompt #35 copy, timestamp generation, and progress persistence passed. The test hook is not part of the retained release bundle.
- Strict signature verification passed on the staging bundle and a clean temporary copy of the retained bundle. File Provider extended attributes attached to the retained workspace copy cause strict verification at that path to fail. At that build checkpoint, installation remained a separate decision.
- Build evidence and complete validation results are in the authorized project workspace. At the build-validation checkpoint, no DMG had been created or application installed.

### Authorized installation validation — September 27, 2026

- Verified that `/Applications/Grand Chronology Runner.app` was the strictly signed 3.0.0 application before replacement. Preserved a byte-verified 3.0.0 recovery copy in the active Runner builder's `dist` directory and checked that a clean copy passed strict signature verification.
- Installed from a clean, strictly verified copy of the validated 3.1.0 bundle. Confirmed installed version `3.1.0`, bundle identifier `com.johnblattner.grandchronology.v3_1`, byte-for-byte agreement of all bundle files and symlinks with the validated build, and a passing strict signature check in `/Applications`.
- Registered the installed bundle with macOS Launch Services. The application was not launched, so the personal Runner state was not read or modified by this installation workflow. Installation evidence and the recovery location are recorded in the authorized workspace. No DMG or Git operation was performed.

## [3.0.0] - 2026-09-24

### Changed

- The move to Runner-generated Prompt #35 timestamps followed discovery of a trailing backslash after the closing summary request in the GPT-5.6 “Define GTA Clones” session during the September 22 fifteen-session preflight. That session was classified as a protocol error and preserved unchanged. The record does not establish how the character was introduced.
- Prompt #35 Copy now generates the complete canonical timestamp line from one UTC clock reading, with Eastern human-readable and RFC 2822 fields, second-precision UTC ISO 8601, Unix seconds, the archival marker, and the closing summary request. Each copy reads the clock again; copies within one second may agree.
- The preview retains an explicit copy-time placeholder. Generated timestamps are not cached or persisted as session state. Timestamp generation failures are reported before the clipboard is cleared.
- Preserved canonical prompts, metadata ordering, Conversation ID validation, numbering behavior, and state-file compatibility.
- Removed Time Stamper as a prospective requirement when using Runner 3.0.0 or later. Older installed builds and the private Draft Runner retain their existing behavior. Historical records and the adopted exporter policy remain unchanged.

### Validation

- Added focused regressions for exact formatting, four-field agreement, both Eastern daylight saving transitions, date and year rollover, ordinal suffixes, repeated copying, failure handling, and preview/state preservation.

### Packaging

- At the owner’s request, designated this timestamp-workflow update as major release `3.0.0`, superseding its provisional `2.12.0` development label.
- Advanced the source release to `3.0.0`, bundle identifier `com.johnblattner.grandchronology.v3_0`, and derived DMG name `Grand Chronology Runner v3.0.0.dmg`. Installation is a separate operation.
- Built the macOS application with the existing Python 3.14.5 arm64 environment. A temporary PyInstaller cache avoided a permission failure in the existing user cache. Verified bundle version and identity and equality of embedded bytecode with current source. The initial source-validation phase did not install the application or create a DMG.
- The workspace bundle acquires Finder metadata that prevents strict signature verification in place. A temporary copy with extended attributes removed passed strict signature verification without re-signing; the builder also passed its staging signature check. The later owner-authorized distribution and installation validation is recorded below.
- Source GUI smoke testing passed with macOS GUI access, temporary session state, the actual Tk Copy button, and a mocked clipboard. The preview and saved state retained no generated timestamp; the Verifier parser classified copied output as current and offset-consistent. The user's clipboard and personal session state were not modified.


### Authorized distribution and installation validation

- On September 24, 2026, created `GC RUNNER BUILDER/release/Grand Chronology Runner v3.0.0.dmg` from a temporary staging copy with workspace extended attributes removed. The compressed HFS+ image contains the application and an Applications shortcut with a standard Finder layout. Disk-image integrity verification passed; the enclosed application passed strict signature verification after read-only mounting, without re-signing it.
- DMG SHA-256: `f169f116cce036cd925587a6f9c41c4530640d9dec723666e2c87761c00d7690`.
- Installed the verified DMG application at `/Applications/Grand Chronology Runner.app`; no existing Runner bundle was present at that destination. Verified the complete installed file/symlink inventory against the mounted application, version `3.0.0`, bundle identity, and strict signature. Refreshed macOS application registration to distinguish the installed application from the build copy.
- Confirmed the running executable was the installed application. Using synthetic metadata and the native copy-current-prompt keyboard shortcut, copied Prompt #35 twice and inspected the clipboard output in a temporary TextEdit document. The copies retained identical metadata and recorded `2026-09-25T01:10:08Z` and `2026-09-25T01:10:50Z`; the Verifier parser classified both as current and offset-consistent. No generated timestamp was stored in Runner state. This complements the earlier source-level Copy-button smoke test; automated mouse clicks in the installed Tk window were inconclusive.
- Closed the synthetic test applications, restored the owner's original session file byte-for-byte with its original permissions and modification time, and unmounted the DMG. No official conversation was conducted, and no ChatGPT or exporter operation occurred. Model options remain unchanged; GPT-6 addition remains deferred until the formal GPT-5.6 closeout and availability to ChatGPT Plus subscribers in regular Chat at chatgpt.com.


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
