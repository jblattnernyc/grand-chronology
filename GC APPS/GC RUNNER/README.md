# Grand Chronology Runner (v4.1.0)

**January 1, 2027 · Runner 4.1.0 accepted.** John Blattner reviewed the source interface, then tested and accepted the installed application at `/Applications/Grand Chronology Runner.app`. Version 4.1.0 supersedes 4.0.0. The disk image passed checksum verification. The packaged and installed applications passed strict signature verification. The application is ad-hoc signed and has no notarization. See the [release record](CHANGELOG.md#410---2027-01-01).

**Previous release · December 19, 2026 · Runner 4.0.0.** John Blattner approved the interface and confirmed operation after installation and verification in `/Applications` on the project Mac.

Build and package the Grand Chronology Runner v4.1.0 macOS application from `gc_runner.py` using PyInstaller, with optional DMG creation.

## Prompt #35 timestamp workflow

Beginning with Runner `3.0.0`, each Copy action for Prompt #35 generates the complete terminal timestamp line from one system-clock reading. Eastern Time is derived through `America/New_York`, including automatic daylight saving transitions. The human-readable, RFC 2822, UTC ISO 8601, and Unix fields represent the same instant at second-level precision. The existing archival marker and closing summary request remain on the final line.

Time Stamper is no longer required once you actually use the updated Runner source or application build. Older installed builds retain their previous behavior. The separately maintained private Draft Runner adopts the same copy-time timestamp workflow beginning with `0.8.0-personal`. Use the Runner’s Copy button or its copy-current-prompt shortcut outside text fields, and paste promptly. If delayed before submission, copy again and replace the unsent block. The timestamp records copying time, not submission time. Confirm that the computer clock is correct.

The preview retains an explicit copy-time placeholder. Selecting and copying preview text directly does not generate a timestamp. Generated timestamps are never saved as reusable session state or presented as live previews. Copies within the same second may legitimately agree.

## Active Build Location
`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/GC RUNNER BUILDER`

## Active Build Files
- `gc_runner.py` (source): `GC APPS/GC RUNNER/gc_runner.py`
- `build_all.sh` — clean, build, package DMG, and pause for drag-and-drop steps
- `build_mac_app_pyinstaller.sh` — build script for the `.app` bundle
- `clean_old_builds.sh` — move old build artifacts to Trash (with confirmation)
- `make_app_dmg.sh` — DMG packager
- `release_metadata.sh` — derive release, bundle, and DMG identity from `gc_runner.py`
- `verify_release_metadata.sh` — fail-fast consistency check for source, builder, specification, changelog, and user documentation
- `Grand Chronology Runner.spec` — PyInstaller spec for the current app
- `icon-windowed.icns` — app icon
- `dmg_background.png` — DMG background image

## Requirements
- macOS with Xcode Command Line Tools
- An existing managed builder environment at `GC RUNNER BUILDER/.venv`, or an explicitly selected external Python for first-time environment creation
- Current tested builder runtime: Python 3.14.5 with Tcl/Tk 9.0.4 on arm64

Install CLI tools if needed:
```bash
xcode-select --install
```

## Read-Only Archive Policy

Grand Chronology Runner does not maintain or repair archived transcript files. Existing archived transcript files under `GC TEXT FILES`, including official Markdown exports and preserved legacy text exports, are immutable preservation records. They must not be modified, overwritten, renamed, moved, or deleted by the Runner workflow, builder scripts, Makefile targets, or agents.

## Current Session Behavior

- A single Topic (`x`) controls every applicable prompt in the canonical sequence.
- Prompt #1 uses the exact `What is …?` frame and the same topic as the remaining topic-dependent prompts.
- Prompt #35 always emits the quoted `AI-GENERATED TITLE`, followed immediately by `CONVERSATION ID`. A blank ID produces the explicit nonfinal placeholder `(ENTER FULL CHATGPT CONVERSATION UUID HERE)`; a supplied value is preserved exactly and must pass canonical lowercase UUID validation before Prompt #35 can be copied or marked complete.
- Copy-time timestamps, Conversation ID validation, and the fixed 35-prompt sequence remain unchanged.
- State saving remains debounced and atomic; navigation, resets, and closing save immediately.

GPT-6 became the active routine-workflow generation on October 8, 2026, under the owner-invoked activation authorization, with accepted Runner 3.3.0 and private Draft Runner 0.10.0-personal. John Blattner accepted both source interfaces on October 8, 2026. Runner 3.3.0 was subsequently built, packaged, installed at `/Applications/Grand Chronology Runner.app`, and verified; all 36 tests passed against its installed embedded code using synthetic state. The DMG and installed application passed strict ad-hoc signature verification; the application is not notarized. Draft Runner remains an unpackaged script. John Blattner inspected the installed Runner and updated Draft Runner, confirmed that their interfaces and saved settings appeared correct, and explicitly accepted the completed result for GPT-6 activation on October 8, 2026. The active generation tree is `GC TEXT FILES/GC GPT-6`, containing the eleven previously transitioned workbooks. GPT-5.6 closeout remains accepted and closed; retaining GPT-5.6 Sol as a selectable model does not reopen that cohort. No new-session, exporter, workbook, SQLite, Git, or archival-accession authority follows from this activation.

Historical release record: the owner-authorized Runner `3.2.0` source revision (October 1, 2026) uses the supplied October 1 settings screenshots and the approved design. Source validation is complete, and John Blattner accepted the source interface, including the completed-button color, on October 1, 2026. The source phase is complete. Under separate authorization, the 3.2.0 application and DMG were built and validated across October 1–2, 2026. Runner 3.2.0 was installed from the verified DMG on October 2, 2026; installed version, complete file contents, and strict signature verification passed. The application was not launched during installation. On October 2, 2026, John Blattner confirmed that the installed application displays his saved settings and updated interface correctly, completing owner acceptance. The DMG application also passes strict signature verification. The repository build copy retains the documented macOS metadata-related signature limitation. The previously accepted 3.1.0 application was built on September 26 and installed on September 27, 2026.

The completed revision folder was moved and verified on October 2, 2026, at [GC ARCHIVE/GC 2026/CHATGPT PLUS SETTINGS REVISION - 2026-10-01](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/CHATGPT PLUS SETTINGS REVISION - 2026-10-01>). Its contents are immutable historical evidence; continuing Runner maintenance remains in `GC APPS/GC RUNNER`.

Assistant, Model and Developer remain visible in their existing positions as single-option, preselected radio buttons for `ChatGPT`, `GPT-6.2 Sol` and `OpenAI`. Prompt #35 enforces those identities independently of saved legacy values. The Assistant line retains the fixed model in parentheses, matching the separate `MODEL` line. User remains editable. `MODEL` and `THINKING EFFORT` appear after the identity fields and before `SETTINGS`; they describe composer selections. `GENERAL` records the app UI language followed by Automatic Higher Intelligence. `PERSONALIZATION` contains these groups, in order:

1. `CHATGPT MEMORY`: `ENABLE MEMORY`.
2. `WRITING`: `REFERENCE MY WRITING STYLE`.
3. `CHATGPT CHARACTERISTICS`: `BASE STYLE AND TONE`, `WARMTH`, `ENTHUSIASM`, `EMOJI`, `VISUAL ANSWERS`, `HEADERS AND LISTS`.
4. `CUSTOM INSTRUCTIONS`: `CHATGPT CUSTOM INSTRUCTIONS`, `NICKNAME`, `OCCUPATION`, `MORE ABOUT YOU`.
5. `ADDITIONAL CHATGPT SETTINGS`: `FAST ANSWERS`, `PERSONALIZED SUGGESTIONS`, `REFERENCE RECORD HISTORY`, `WEB SEARCH`, `CHATGPT VOICE`, `SPACE SEARCH`, `CONNECTOR SEARCH`.

The completed Chat–Work merger experiments used an external handoff and a limited manual timestamp exception. That procedure is closed. The optional Notes control uses Runner’s automatic copy-time timestamp.

Beginning December 19, 2026, the source forms and Prompt #35 use `AUTOMATIC HIGHER INTELLIGENCE` in place of `HIGHER INTELLIGENCE` after LANGUAGE in GENERAL. This renames one of the 21 settings. Preserve historical labels. Record Personalized suggestions after Fast answers. Select On or Off from the observed Web setting. Automatic Higher Intelligence defaults to On and Personalized suggestions defaults to Off. Fresh state and Hard reset use these presets. When loading a working file, a missing, blank, or previously unavailable value takes the preset for that control. An explicit current On or Off is retained. Reopening the same session or resetting progress retains explicit selections. When starting another conversation, check the retained selections against its settings. The current observations use independent keys, `observed_higher_intelligence` and `personalized_suggestions`. The legacy `higher_intelligence` and `suggested_prompts` values remain preserved.

Runner 4.1.0 preserves the accepted interface conventions: radio buttons, uppercase setting labels, the original None/Custom text controls, two-column layout, and existing navigation. Prompt #35 uses uppercase labels and recognized setting values; model names and custom text retain their capitalization. Canvas is omitted from the current form. The former INTELLIGENCE, ABOUT YOU, RECORD MODE, and ADVANCED groupings are retired from this standard form. Appearance and Pets remain supported pages but are excluded by scope; Account settings are also excluded. Memory summary / Manage is an action, not a toggle.

Enable Dictation is on the separate Voice settings page in the October 1 evidence. That page is excluded from the standard Runner form and new Prompt #35 output. The existing `CHATGPT VOICE` toggle under Additional ChatGPT Settings remains included. Codex custom instructions and both reference-photo controls are excluded; `MORE ABOUT YOU` remains supported and is visible in the October 8 evidence. The approved October 8 presets apply only to fresh state, Hard reset, and missing fields; existing supported selections remain unchanged. Screenshot custom instructions and profile text are not imported as defaults.

The saved `assistant_name`, `assistant_model`, `developer_name`, and `enable_dictation` values are retained exactly as inactive compatibility data through loading, unrelated edits, ordinary saves, and Reset progress. They do not control the current identities or produce a dictation metadata line. Hard reset deliberately clears retained data and restores defaults. The revised order and VISUAL ANSWERS field apply prospectively to Runner 3.4.0 and Draft Runner 0.11.0-personal; earlier session records remain unchanged. Draft Runner also adopts the fixed identity controls, inactive dictation preservation, and completed-button color introduced in Runner 3.2.0, while retaining its six-prompt profile and fixed Notes.

Runner 4.1.0 and Draft Runner 0.14.0-personal offer only explicit conversational GPT-6.2 Sol. The first effort row contains Instant and Medium, the second High and Extra High. Fresh state and Hard reset select Extra High with Automatic Higher Intelligence On. Confirm the checked Web model and manual effort independently. Default and Sol Work are outside this selection. Stop on ambiguous or mixed attribution. Neither a picker setting nor an exporter identifier proves which model produced a response.

Language retains the owner-selected subset Auto-detect and English (preset), not the complete ChatGPT language catalog. Base style and tone offers Default, Professional (preset), Friendly, Candid, Quirky, Efficient, and Cynical. Warmth, Enthusiasm, Emoji, and Headers and lists offer More, Default, and Less; their presets are Less, Less, Less, and More, respectively. Visual answers offers Default and Simple (preset). Web search defaults to On. Automatic Higher Intelligence defaults to On and Personalized suggestions defaults to Off. The remaining toggles default to Off. Text inclusion remains None (preset) or Custom with empty initial text. These are the owner's preferred application presets, not universal ChatGPT defaults. Neither application reads or changes ChatGPT settings or accesses an external service.

GPT-6.2 Sol is always selected alongside the fixed ChatGPT and OpenAI controls. Both ASSISTANT and MODEL in Prompt #35 always identify GPT-6.2 Sol. A previous `assistant_model` string remains inactive saved data. It cannot change the radio button, display a model warning or block Copy or Mark asked. This does not establish which model an earlier conversation used. Before finalizing an unfinished session, verify that the actual selection matches the fixed identity. Stop if it differs or cannot be confirmed.

Supported efforts, progress, Custom Instructions and other settings survive reload. A settings-only file with no effort uses Extra High. A started session with no recorded effort opens with no effort selected. Missing or unsupported efforts require a valid choice before final Copy or Mark asked. Reset progress retains settings. Space search uses its own saved key, `adv_space_search`, preset to Off independently of the historical `adv_library_search` value. Visual answers retains the `layout_visuals` key and its saved selection.

Saved `English (US)` and `ENGLISH (US)` migrate to `English`, emitted as `ENGLISH`. Recognized setting spellings normalize to their radio values. Unsupported thinking-effort, base-style, and layout values are retained exactly, with no selected radio; Copy and Mark asked for Prompt #35 show a warning until the owner selects supported values. Other prompts and navigation remain available. The retired Nerdy selection requires a supported replacement before copying or completing Prompt #35. The new saved field is `layout_visuals`; missing values use `SIMPLE`. Unknown language values remain intact and do not become English.

The active Runner provides only the ChatGPT session form. Legacy profile/runtime keys remain inert saved data. Historical Local Ollama metadata rules and preserved transcripts remain unchanged; they do not add a profile selector or local-runtime workflow to the Runner. The dated semantic-contract release remains unchanged. The September 8 semantic contract's General/Advanced ordering is a historical baseline; a separately authorized successor should incorporate this revision.

### Optional Notes in Runner 4.1.0

The following rules apply to official Runner. The separately accepted [Draft Runner 0.14.0-personal](<docs/GC DRAFT RUNNER/README.md#draft-notes>) always includes its draft declaration and separates it from populated Custom text with exactly one blank line.

The permanent **NOTES** row follows **CONNECTOR SEARCH** and precedes the numbering checkbox. It shares the MORE ABOUT YOU editor, styling, word wrapping and None/Custom behavior. The preview and Copy omit the section entirely for None or blank Custom text. Populated Custom text contributes one `NOTES:` block before the automatic timestamp. The four profile fields retain their usual `NONE` output.

The state keys are `notes_mode` and `notes_text`. A missing mode defaults to `NONE`. Existing text remains visible when disabled. Any superseded experimental keys are inert under normal unknown-key preservation. All five controls keep text and mode through completion, both progress restart actions, conversation ID changes and reload. Only Hard reset clears all five. **Review Custom notes for each conversation.**

There is no Notes-specific ID association, confirmation, content filter or final-action restriction. Existing general checks still apply. Role headings or metadata fragments in free text can confuse downstream parsing. The optional Verifier retains the raw block, while its parsed Notes value covers only the first line. See the [operator guide](USER_GUIDE.md#optional-session-notes) and [canonical rule](../../GC_GUIDELINES.md#optional-session-notes-in-prompt-35).

Run `make check` for the ordinary source checks. Run `GC_RUNNER_GUI_TESTS=1 python3 -m unittest test_gc_runner.py` to include the isolated Tk tests. Neither command packages the application.

### Saved-state compatibility

Runner 4.1.0 reads existing JSON state without changing the file during loading. Existing field keys remain stable: `intelligence_level` now supplies Thinking effort, `warm` supplies Warmth, `enthusiastic` supplies Enthusiasm, and `headers_lists` supplies Headers and Lists. Retired appearance, contrast, accent color, pet, legacy Higher Intelligence, Suggested prompts, and Canvas values remain stored but are not displayed or emitted. Unknown keys, including old memory and icon-color fields, survive subsequent saves. Explicit Enable memory takes precedence; if absent, any ON among the three legacy memory keys yields ON while preserving the original keys. Missing fields use documented Runner presets subject to the model and effort rules above.

Unknown settings and model aliases remain intact. The explicit English migration and recognized enum normalization described above are the only setting-value translations. Malformed JSON, invalid field types or progress, and unrecognized legacy memory values without an explicit current memory setting stop loading before autosave. Reset progress retains settings; Hard reset deliberately clears all state, including retained legacy values. The personal state path remains `~/.grand_chronology_state.json`.

## Local Makefile Workflow

From this folder:

```bash
make help
make check
make test
make run
make build
make build-app
make build-dmg
make release-metadata-check
make clean-preview
```

`make test` runs the focused prompt-generation, permissive-workflow, and state-persistence regressions. `make release-metadata-check` confirms that the application source, builder, PyInstaller specification, changelog, and user documentation declare one release identity. `make check` includes that fail-fast release check along with active paths, documentation strings, Python syntax, and regression tests without launching the GUI or running a build. Build targets delegate to the existing scripts in `GC RUNNER BUILDER`.

## Build the .app
```bash
cd "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/GC RUNNER BUILDER"
./build_mac_app_pyinstaller.sh
```

The builder creates or reuses a local `.venv` inside the builder folder. For an ordinary build, leaving `VENV_PYTHON` unset automatically reuses `.venv/bin/python`; this prevents the build from accidentally selecting Apple's older `/usr/bin/python3` through `PATH`. The script verifies that an explicitly requested interpreter matches any existing `.venv` by Python implementation, version, and architecture. If the runtimes differ, the build stops before dependency installation or PyInstaller execution.

The first build, or a forced recreation, requires the absolute path to an external Python interpreter. Unqualified commands such as `VENV_PYTHON=python3` are rejected so that `PATH` cannot silently select Apple's system or developer-tools Python. The current tested recreation command is:

```bash
VENV_PYTHON="/Users/john-blattner/.pyenv/versions/3.14.5/bin/python3" RECREATE_VENV=1 ./build_mac_app_pyinstaller.sh
```

`build_all.sh` and the Makefile build targets inherit `VENV_PYTHON` and `RECREATE_VENV` when those variables are supplied. Do not set `RECREATE_VENV=1` for an ordinary build with the existing managed environment.

Output:
- `dist/Grand Chronology Runner.app`

Bundle metadata defaults:
- Version: `4.1.0`
- Bundle ID: `com.johnblattner.grandchronology.v4_1`

## Recommended: Build Everything
```bash
cd "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/GC RUNNER BUILDER"
./build_all.sh
```

This workflow:
1. Verifies synchronized release metadata before any cleanup occurs.
2. Cleans old build artifacts (with confirmation).
3. Builds, signs, and verifies the `.app`.
4. Builds and verifies `release/Grand Chronology Runner v4.1.0.dmg`.
5. Opens only the completed DMG.
6. Waits for the user to drag the app into Applications and press Enter before the workflow finishes.

## Optional: Clean Only
```bash
cd "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/GC RUNNER BUILDER"
./clean_old_builds.sh
```

## Optional: DMG Only
```bash
cd "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/GC RUNNER BUILDER"
./make_app_dmg.sh
```

Output:
- `release/Grand Chronology Runner v4.1.0.dmg`

## Release Metadata and Customization

`APP_VERSION` in `gc_runner.py` is the single release-version authority. `release_metadata.sh` reads it and derives the versioned DMG name and bundle identifier. All app and DMG build entry points run `verify_release_metadata.sh` before modifying build artifacts. Do not hard-code a second current release version in a builder script.

Non-version build settings such as the entry point and icon remain in `build_mac_app_pyinstaller.sh`.

## Troubleshooting
- App version incorrect in Finder:
  - Run `make release-metadata-check`, confirm `APP_VERSION` in `gc_runner.py`, and rebuild.
- DMG already exists:
  - Re-run and approve overwrite when prompted.
- Gatekeeper warning after install:
  ```bash
  xattr -dr com.apple.quarantine "/Applications/Grand Chronology Runner.app"
  ```

## Archival Note
Legacy v2 builder assets are retained under Runner documentation/archive locations and are not used by the active v4.1.0 build pipeline.

## Completed checklist buttons

Prompts marked asked retain their number and check mark and gain a muted green button face. Unasked buttons retain the native appearance. The same saved progress controls both the check mark and color; Reset progress restores the original appearance. The six-column arrangement, dimensions, spacing, and click-to-navigate behavior are preserved. A style limited to completed checklist buttons supplies the color because the native macOS button face ignores background-color settings. The application theme and ttk.Button widgets remain unchanged.

Shared interface policy (owner-confirmed October 8, 2026): Draft Runner must match official Runner in shared appearance and behavior. Differences are limited to the six-prompt workflow and its identification, the draft-specific final prompt, and required state and operational separation. The October 1 accepted Runner conventions remain the baseline. Radio groups retain their established maximum columns and reflow only when necessary to fit; long custom-instruction captions wrap at narrow widths. Prompt viewers fit the available right pane. The common closing guidance retains its explicit sentence break. The applications remain independently maintained; regression checks compare their shared controls without importing Runner into the Draft application at runtime.
