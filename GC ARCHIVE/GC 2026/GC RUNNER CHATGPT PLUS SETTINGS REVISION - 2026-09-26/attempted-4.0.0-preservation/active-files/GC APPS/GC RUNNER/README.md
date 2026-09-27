# Grand Chronology Runner (v4.0.0)

Build and package the Grand Chronology Runner v4.0.0 macOS application from `gc_runner.py` using PyInstaller, with optional DMG creation.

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

Beginning with Runner `4.0.0` (September 26, 2026), the standard ChatGPT Plus form follows the September 25 account-interface evidence. `MODEL` and `THINKING EFFORT` appear after the identity fields and before `SETTINGS`; they describe composer selections. `GENERAL` contains `LANGUAGE` and `ENABLE DICTATION`. `PERSONALIZATION` contains these groups, in order:

1. `CHATGPT MEMORY`: `ENABLE MEMORY`.
2. `CUSTOM INSTRUCTIONS`: `CHATGPT CUSTOM INSTRUCTIONS`, `NICKNAME`, `OCCUPATION`, `MORE ABOUT YOU`.
3. `WRITING`: `REFERENCE MY WRITING STYLE`.
4. `CHATGPT CHARACTERISTICS`: `BASE STYLE AND TONE`, `WARMTH`, `ENTHUSIASM`, `HEADERS AND LISTS`, `EMOJI`.
5. `ADDITIONAL CHATGPT SETTINGS`: `FAST ANSWERS`, `SUGGESTED PROMPTS`, `REFERENCE RECORD HISTORY`, `WEB SEARCH`, `CHATGPT VOICE`, `LIBRARY SEARCH`, `CONNECTOR SEARCH`.

The interface uses the web labels' capitalization; Prompt #35 retains uppercase labels for parseability. Higher Intelligence and Canvas are absent from the observed Plus settings and are omitted, not recorded as OFF. The former INTELLIGENCE, ABOUT YOU, RECORD MODE, and ADVANCED groupings are retired from this standard form. Appearance and Pets remain supported pages but are excluded by scope; Account settings are also excluded. Memory summary / Manage is an action, not a toggle.

All values are manually recorded. Runner presets (including default-off Library search and Writing) are not universal ChatGPT defaults and must be checked against the actual session. The model choices evidenced are GPT-5.6 Sol and GPT-5.5. The screenshots verify High effort and English; they do not reveal every dropdown choice. Existing Instant/Medium effort, style, characteristic, and Auto-detect conveniences are retained without claiming an exhaustive current product catalog. Model, Thinking effort, Language, and Base style and tone allow manual entry. Unfamiliar selections are preserved; they are never replaced with a default. Older `English (US)` values remain unchanged until manually revised. The Runner does not read or change ChatGPT settings or access an external service.

Local Ollama retains its approved identity/title exception and local runtime metadata, without Plus-specific fields. Existing archived transcripts and the dated semantic-contract release remain unchanged. The September 8 semantic contract's General/Advanced ordering is a historical baseline; a separately authorized successor should incorporate this revision.

### Saved-state compatibility

Runner 4.0.0 reads existing JSON state without changing the file during loading. Existing field keys remain stable: `intelligence_level` now supplies Thinking effort, `warm` supplies Warmth, `enthusiastic` supplies Enthusiasm, and `headers_lists` supplies Headers and Lists. Retired appearance, contrast, accent color, pet, Higher Intelligence, and Canvas values remain stored but are not displayed or emitted. Unknown keys, including old memory and icon-color fields, survive subsequent saves. Explicit Enable memory takes precedence; if absent, any ON among the three legacy memory keys yields ON while preserving the original keys. Missing fields use documented Runner presets.

Model, effort, language, and other stored strings are preserved exactly. Legacy aliases are not upgraded to newer models. Malformed JSON, invalid field types, unsupported profiles, and invalid saved progress stop loading with an error before the file can be overwritten. Correct such a file separately; do not interpret a load error as a successful migration. Reset progress retains settings; Hard reset deliberately clears all state, including retained legacy values. Switching profiles preserves their values. The personal state path remains `~/.grand_chronology_state.json`.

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
- Version: `4.0.0`
- Bundle ID: `com.johnblattner.grandchronology.v4_0`

## Recommended: Build Everything
```bash
cd "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/GC RUNNER BUILDER"
./build_all.sh
```

This workflow:
1. Verifies synchronized release metadata before any cleanup occurs.
2. Cleans old build artifacts (with confirmation).
3. Builds, signs, and verifies the `.app`.
4. Builds and verifies `release/Grand Chronology Runner v4.0.0.dmg`.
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
- `release/Grand Chronology Runner v4.0.0.dmg`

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
Legacy v2 builder assets are retained under Runner documentation/archive locations and are not used by the active v4.0.0 build pipeline.
