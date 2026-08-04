#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cd "$SCRIPT_DIR"

chmod +x clean_old_builds.sh build_mac_app_pyinstaller.sh make_app_dmg.sh verify_release_metadata.sh

# shellcheck source=release_metadata.sh
source "$SCRIPT_DIR/release_metadata.sh"

echo "[step] Verifying release metadata..."
./verify_release_metadata.sh

echo "[step] Cleaning old builds..."
./clean_old_builds.sh

echo "[step] Building and signing application..."
./build_mac_app_pyinstaller.sh

echo "[step] Building and verifying DMG..."
./make_app_dmg.sh "dist/${RELEASE_APP_NAME}.app" "$RELEASE_DMG_NAME"

DMG_PATH="release/$RELEASE_DMG_NAME"
if [[ ! -f "$DMG_PATH" ]]; then
  echo "[error] Expected DMG was not created: $DMG_PATH"
  exit 1
fi

echo "[step] Opening completed DMG for installation..."
open "$DMG_PATH"

read -r -p "Drag Grand Chronology Runner into Applications, then press Enter to finish. " _

echo "[done] Build all completed."
echo "[info] Eject the mounted DMG when installation is complete."
