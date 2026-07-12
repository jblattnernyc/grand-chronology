# Grand Chronology Runner Builder (v2.6.0)

Build and package the Grand Chronology Runner v2.6.0 macOS application from `gc_runner.py` using PyInstaller, with optional DMG creation.

## Active Build Location
`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/Grand Chronology Runner Builder`

## Active Build Files
- `gc_runner.py` (source): `GC APPS/GC RUNNER/gc_runner.py`
- `build_all.sh` — clean, build, package DMG, and pause for drag-and-drop steps
- `build_mac_app_pyinstaller.sh` — build script for the `.app` bundle
- `clean_old_builds.sh` — move old build artifacts to Trash (with confirmation)
- `make_app_dmg.sh` — DMG packager
- `Grand Chronology Runner.spec` — PyInstaller spec for the current app
- `icon-windowed.icns` — app icon
- `dmg_background.png` — DMG background image

## Requirements
- macOS with Xcode Command Line Tools
- Python 3.x on PATH; current tested builder runtime is Python 3.14.5 on arm64

Install CLI tools if needed:
```bash
xcode-select --install
```

## Read-Only Archive Policy

Grand Chronology Runner does not maintain or repair archived transcript files. Existing archived transcript files under `GC TEXT FILES`, including official Markdown exports and preserved legacy text exports, are immutable preservation records. They must not be modified, overwritten, renamed, moved, or deleted by the Runner workflow, builder scripts, Makefile targets, or agents.

## Current Session Behavior

- A single Topic (`x`) controls every applicable prompt in the canonical sequence.
- Prompt #1 uses the exact `What is …?` frame and the same topic as the remaining topic-dependent prompts.
- Prompt #35 always emits the quoted `AI-GENERATED TITLE` field and the current ChatGPT settings hierarchy, including General appearance settings, GPT-5.5/GPT-5.6 Sol Intelligence choices, and Pet.
- The default Intelligence selection is GPT-5.6 Sol with the High level.
- Advanced includes Web Search, Canvas, ChatGPT Voice, and Connector Search; the removed Advanced Voice setting is not emitted.
- Copy and Mark asked & Next remain permissive; structural compliance is assessed by the Verifier.
- Ordinary field edits use debounced atomic persistence to `~/.grand_chronology_state.json`; navigation, progress changes, resets, and application close save immediately.
- Hard reset synchronizes both saved state and every visible control.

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
make clean-preview
```

`make test` runs the focused prompt-generation, permissive-workflow, and state-persistence regressions. `make check` validates active paths, documentation strings, Python syntax, and those tests without launching the GUI or running a build. Build targets delegate to the existing scripts in `Grand Chronology Runner Builder`.

## Build the .app
```bash
cd "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/Grand Chronology Runner Builder"
./build_mac_app_pyinstaller.sh
```

The builder creates or reuses a local `.venv` inside the builder folder. By default, `VENV_PYTHON` resolves to `python3`. The script verifies that any existing `.venv` was created with the same Python implementation, version, and architecture as the requested interpreter. If the versions differ, the build stops before dependency installation or PyInstaller execution.

To force a fresh builder environment with the current Python:

```bash
RECREATE_VENV=1 VENV_PYTHON=python3 ./build_mac_app_pyinstaller.sh
```

Output:
- `dist/Grand Chronology Runner.app`

Bundle metadata defaults:
- Version: `2.6.0`
- Bundle ID: `com.johnblattner.grandchronology.v2_6`

## Recommended: Build Everything
```bash
cd "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/Grand Chronology Runner Builder"
./build_all.sh
```

This workflow:
1. Cleans old build artifacts (with confirmation).
2. Builds, signs, and verifies the `.app`.
3. Builds and verifies `release/Grand Chronology Runner v2.6.0.dmg`.
4. Opens only the completed DMG.
5. Waits for the user to drag the app into Applications and press Enter before the workflow finishes.

## Optional: Clean Only
```bash
cd "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/Grand Chronology Runner Builder"
./clean_old_builds.sh
```

## Optional: DMG Only
```bash
cd "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/Grand Chronology Runner Builder"
./make_app_dmg.sh "dist/Grand Chronology Runner.app" "Grand Chronology Runner v2.6.0.dmg"
```

Output:
- `release/Grand Chronology Runner v2.6.0.dmg`

## Customization
Edit variables at the top of `build_mac_app_pyinstaller.sh`:
- `APP_NAME`
- `APP_VERSION`
- `ENTRY`
- `BUNDLE_ID`
- `ICON_PATH`

## Troubleshooting
- App version incorrect in Finder:
  - Rebuild after confirming `APP_VERSION` in `build_mac_app_pyinstaller.sh`.
- DMG already exists:
  - Re-run and approve overwrite when prompted.
- Gatekeeper warning after install:
  ```bash
  xattr -dr com.apple.quarantine "/Applications/Grand Chronology Runner.app"
  ```

## Archival Note
Legacy v2 builder assets are retained under Runner documentation/archive locations and are not used by the active v2.6.0 build pipeline.
