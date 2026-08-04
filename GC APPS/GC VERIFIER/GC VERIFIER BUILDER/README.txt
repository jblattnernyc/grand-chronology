GC VERIFIER BUILDER

Purpose
  This folder contains the active assets and build scripts for the current
  Grand Chronology Verifier GUI application.

What to do
  1) Recommended: run ./build_all.sh
  2) The workflow builds and verifies the application and DMG.
  3) Only the completed DMG opens for installation.
  4) Drag the application into Applications, then press Enter in Terminal.

Component commands
  - Verify synchronized release metadata: ./verify_release_metadata.sh
  - Build only the application: ./build_mac_app_pyinstaller.sh
  - Build only the DMG from an existing application: ./build_dmg.sh

Builder runtime
  - Ordinary builds automatically reuse .venv/bin/python.
  - The tested managed runtime is Python 3.14.5 with Tcl/Tk 9.0.4 on arm64.
  - First-time creation or forced recreation requires an absolute external
    VENV_PYTHON path; unqualified commands and Apple-controlled Python
    runtimes are rejected.
  - Current recreation command:
      VENV_PYTHON="/Users/john-blattner/.pyenv/versions/3.14.5/bin/python3" \
        RECREATE_VENV=1 ./build_mac_app_pyinstaller.sh

Included assets
  - Grand_Chronology_Verifier.iconset
  - Grand_Chronology_Verifier.icns
  - clean_old_builds.sh
  - build_dmg.sh
  - build_all.sh
  - release_metadata.sh
  - verify_release_metadata.sh
  - dmg_background.png
  - update_app_icon.sh
