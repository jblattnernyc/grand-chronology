#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cd "$SCRIPT_DIR"

# shellcheck source=release_metadata.sh
source "$SCRIPT_DIR/release_metadata.sh"
"$SCRIPT_DIR/verify_release_metadata.sh"

APP_PATH="${1:-dist/${RELEASE_APP_NAME}.app}"
DMG_NAME="${2:-$RELEASE_DMG_NAME}"
BG_IMAGE="${BG_IMAGE:-./dmg_background.png}"
ICON_SIZE="${ICON_SIZE:-128}"
APP_POS="${APP_POS:-{140,260}}"
APP_LINK_POS="${APP_LINK_POS:-{520,260}}"
WINDOW_BOUNDS="${WINDOW_BOUNDS:-{100,100,1000,600}}"

[[ -d "$APP_PATH" ]] || { echo "[error] App not found: $APP_PATH"; exit 1; }

APP_BASENAME="$(basename "$APP_PATH")"
VOLNAME="${VOLNAME:-${DMG_NAME%.dmg}}"

WORKDIR="$(pwd)"
BUILD_DIR=""
RELEASE_DIR="$WORKDIR/release"
DMG_TMP="$RELEASE_DIR/tmp_${VOLNAME}.dmg"
DMG_OUT="$RELEASE_DIR/${DMG_NAME}"
BG_DST_REL=".background/bg.png"
DEV_NAME=""

cleanup() {
  if [[ -n "${DEV_NAME:-}" ]]; then
    hdiutil detach "$DEV_NAME" -quiet >/dev/null 2>&1 \
      || hdiutil detach "$DEV_NAME" -force -quiet >/dev/null 2>&1 \
      || true
  fi

  rm -f "$DMG_TMP"
  if [[ -n "${BUILD_DIR:-}" ]]; then
    rm -rf "$BUILD_DIR"
  fi
}

trap cleanup EXIT

mkdir -p "$RELEASE_DIR"

# Remove existing DMG to allow overwrites (confirm)
if [[ -f "$DMG_OUT" ]]; then
  read -r -p "DMG exists at $DMG_OUT. Overwrite? [y/N] " CONFIRM
  if [[ ! "$CONFIRM" =~ ^[Yy]$ ]]; then
    echo "[info] Cancelled."
    exit 1
  fi
  rm -f "$DMG_OUT"
fi

BUILD_DIR=$(mktemp -d "${TMPDIR:-/tmp}/gc_runner_dmg.XXXXXX")
mkdir -p "$BUILD_DIR/.background"

# Background
if [[ -f "$BG_IMAGE" ]]; then
  cp "$BG_IMAGE" "$BUILD_DIR/$BG_DST_REL"
elif [[ -f "dmg_background.png" ]]; then
  cp "dmg_background.png" "$BUILD_DIR/$BG_DST_REL"
fi

ditto --noextattr --noqtn "$APP_PATH" "$BUILD_DIR/$APP_BASENAME"
if command -v codesign >/dev/null 2>&1; then
  xattr -cr "$BUILD_DIR/$APP_BASENAME" 2>/dev/null || true
  codesign --verify --deep --strict "$BUILD_DIR/$APP_BASENAME"
fi
ln -s /Applications "$BUILD_DIR/Applications"

# Create writable DMG from folder (compatible form)
hdiutil create -ov -volname "$VOLNAME" -srcfolder "$BUILD_DIR" -fs HFS+ -format UDRW "$DMG_TMP" >/dev/null

# Mount
ATTACH_OUTPUT="$(hdiutil attach -readwrite -noautoopen "$DMG_TMP")"
DEV_NAME="$(echo "$ATTACH_OUTPUT" | awk '/Apple_HFS/ {print $1; exit}')"
MOUNT_POINT="/Volumes/$VOLNAME"
[[ -d "$MOUNT_POINT" ]] || { echo "[error] Failed to mount DMG"; exit 1; }

# Layout
osascript <<OSA
tell application "Finder"
  tell disk "$VOLNAME"
    open
    set current view of container window to icon view
    set toolbar visible of container window to false
    set statusbar visible of container window to false
    delay 0.2
    set the bounds of container window to $WINDOW_BOUNDS
    set viewOptions to the icon view options of container window
    set arrangement of viewOptions to not arranged
    set icon size of viewOptions to $ICON_SIZE
    try
      set background picture of viewOptions to file "$BG_DST_REL"
    end try
    delay 0.2
    try
      set position of item "$APP_BASENAME" to $APP_POS
    end try
    try
      set position of item "Applications" to $APP_LINK_POS
    end try
    update without registering applications
    delay 0.4
    close
  end tell
end tell
OSA

if command -v codesign >/dev/null 2>&1; then
  xattr -cr "$MOUNT_POINT/$APP_BASENAME" 2>/dev/null || true
  codesign --verify --deep --strict "$MOUNT_POINT/$APP_BASENAME"
fi

sync

# Detach (retry once)
if ! hdiutil detach "$DEV_NAME" -quiet; then
  echo "[warn] detach busy; retrying..."
  sleep 2
  hdiutil detach "$DEV_NAME" -quiet
fi
DEV_NAME=""

# Compress
hdiutil convert "$DMG_TMP" -format UDZO -imagekey zlib-level=9 -o "$DMG_OUT" >/dev/null
hdiutil verify "$DMG_OUT" >/dev/null
echo "[done] DMG created: $DMG_OUT"
