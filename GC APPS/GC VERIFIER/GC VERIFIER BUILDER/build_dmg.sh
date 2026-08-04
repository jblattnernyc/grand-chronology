#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cd "$SCRIPT_DIR"

# shellcheck source=release_metadata.sh
source "$SCRIPT_DIR/release_metadata.sh"
"$SCRIPT_DIR/verify_release_metadata.sh"

APP_NAME="$RELEASE_APP_NAME"
APP_PATH="dist/${APP_NAME}.app"
VOL_NAME="${APP_NAME}"
BG_IMG="dmg_background.png"
DMG_NAME="$RELEASE_DMG_NAME"

if [[ ! -d "$APP_PATH" ]]; then
  echo "[error] App not found: $APP_PATH"
  echo "Build the .app first with build_mac_app_pyinstaller.sh."
  exit 1
fi
if [[ ! -f "$BG_IMG" ]]; then
  echo "[error] Background image not found: $BG_IMG"
  exit 1
fi
STAGE=""
TMP_DMG="dist/${APP_NAME}.temp.dmg"
FINAL_DMG="dist/${DMG_NAME}"
DEVICE=""
BUILD_SUCCEEDED=0

cleanup_build() {
  if [[ -n "${DEVICE:-}" ]]; then
    hdiutil detach "$DEVICE" >/dev/null 2>&1 \
      || hdiutil detach "$DEVICE" -force >/dev/null 2>&1 \
      || true
  fi

  rm -f "$TMP_DMG"
  if [[ -n "${STAGE:-}" ]]; then
    rm -rf "$STAGE"
  fi
  if [[ "$BUILD_SUCCEEDED" != "1" ]]; then
    rm -f "$FINAL_DMG"
  fi
}
trap cleanup_build EXIT

rm -f "$TMP_DMG" "$FINAL_DMG"
STAGE=$(mktemp -d "${TMPDIR:-/tmp}/gc_verifier_dmg.XXXXXX")
mkdir -p "$STAGE/.background"
ditto --noextattr --noqtn "$APP_PATH" "$STAGE/${APP_NAME}.app"
if command -v codesign >/dev/null 2>&1; then
  xattr -cr "$STAGE/${APP_NAME}.app" 2>/dev/null || true
  codesign --verify --deep --strict "$STAGE/${APP_NAME}.app"
fi
cp "$BG_IMG" "$STAGE/.background/"
ln -s /Applications "$STAGE/Applications"

hdiutil create -srcfolder "$STAGE" -volname "$VOL_NAME" -fs HFS+ -format UDRW "$TMP_DMG" >/dev/null
ATTACH_OUTPUT=$(hdiutil attach -readwrite -noverify -noautoopen "$TMP_DMG")
MOUNT_DIR=$(echo "$ATTACH_OUTPUT" | awk -F'\t' 'END{print $NF}' | sed 's/[[:space:]]*$//')
DEVICE=$(echo "$ATTACH_OUTPUT" | awk 'END{print $1}')
if [[ -z "$MOUNT_DIR" || ! -d "$MOUNT_DIR" ]]; then
  echo "[error] Failed to determine mount point."
  echo "$ATTACH_OUTPUT"
  exit 1
fi

if command -v SetFile >/dev/null 2>&1; then
  SetFile -a V "$MOUNT_DIR/.background" || true
fi

osascript <<EOF
tell application "Finder"
  tell disk "$VOL_NAME"
    open
    set containerWindow to container window
    set current view of containerWindow to icon view
    set toolbar visible of containerWindow to false
    set statusbar visible of containerWindow to false
    set the bounds of containerWindow to {100, 100, 760, 520}
    set viewOptions to icon view options of containerWindow
    set arrangement of viewOptions to not arranged
    set icon size of viewOptions to 128
    set background picture of viewOptions to file ".background:$BG_IMG"
    set position of item "${APP_NAME}.app" of containerWindow to {180, 190}
    set position of item "Applications" of containerWindow to {520, 190}
    update without registering applications
    delay 0.4
    close
  end tell
end tell
EOF

if command -v codesign >/dev/null 2>&1; then
  STAGED_APP="$MOUNT_DIR/${APP_NAME}.app"
  xattr -cr "$STAGED_APP" 2>/dev/null || true
  codesign --verify --deep --strict "$STAGED_APP"
fi

sync
if ! hdiutil detach "$DEVICE" >/dev/null 2>&1; then
  sleep 1
  hdiutil detach "$DEVICE" -force >/dev/null
fi
DEVICE=""
hdiutil convert "$TMP_DMG" -format UDZO -imagekey zlib-level=9 -o "$FINAL_DMG" >/dev/null
hdiutil verify "$FINAL_DMG" >/dev/null
BUILD_SUCCEEDED=1

echo "✅ DMG created: $FINAL_DMG"
