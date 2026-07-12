#!/usr/bin/env zsh
# Usage:
#   ./update_app_icon.sh "/Applications/Grand Chronology Verifier.app" "/path/to/icon.icns"
# It will back up Info.plist, copy the .icns into Resources, set Info.plist keys,
# ad-hoc codesign, and refresh Finder/Dock icon caches.
set -euo pipefail

if [[ $# -ne 2 ]]; then
  echo "Usage: $0 \"/path/to/AppName.app\" \"/path/to/icon.icns\"" >&2
  exit 2
fi

APP="$1"
ICNS="$2"

if [[ ! -d "$APP" ]]; then
  echo "Error: App not found at: $APP" >&2
  exit 1
fi
if [[ ! -f "$ICNS" ]]; then
  echo "Error: .icns not found at: $ICNS" >&2
  exit 1
fi

INFO="$APP/Contents/Info.plist"
RES="$APP/Contents/Resources"
NAME_NOEXT="$(basename "$ICNS" .icns)"

echo "→ Backing up Info.plist"
cp -f "$INFO" "$INFO.bak.$(date +%s)"

echo "→ Installing icon to Resources as ${NAME_NOEXT}.icns"
mkdir -p "$RES"
cp -f "$ICNS" "$RES/${NAME_NOEXT}.icns"

echo "→ Setting CFBundleIconFile and CFBundleIcons"
# Set CFBundleIconFile
/usr/libexec/PlistBuddy -c "Set :CFBundleIconFile ${NAME_NOEXT}" "$INFO" 2>/dev/null \
  || /usr/libexec/PlistBuddy -c "Add :CFBundleIconFile string ${NAME_NOEXT}" "$INFO"

# Ensure nested keys exist
/usr/libexec/PlistBuddy -c "Add :CFBundleIcons dict" "$INFO" 2>/dev/null || true
/usr/libexec/PlistBuddy -c "Add :CFBundleIcons:CFBundlePrimaryIcon dict" "$INFO" 2>/dev/null || true
/usr/libexec/PlistBuddy -c "Add :CFBundleIcons:CFBundlePrimaryIcon:CFBundleIconFiles array" "$INFO" 2>/dev/null || true

# Clear existing array contents to avoid duplicates
INDEX=0
while /usr/libexec/PlistBuddy -c "Print :CFBundleIcons:CFBundlePrimaryIcon:CFBundleIconFiles:$INDEX" "$INFO" >/dev/null 2>&1; do
  /usr/libexec/PlistBuddy -c "Delete :CFBundleIcons:CFBundlePrimaryIcon:CFBundleIconFiles:$INDEX" "$INFO" 2>/dev/null || true
  INDEX=$((INDEX+1))
done

/usr/libexec/PlistBuddy -c "Add :CFBundleIcons:CFBundlePrimaryIcon:CFBundleIconFiles:0 string ${NAME_NOEXT}" "$INFO"

echo "→ Codesigning (ad-hoc)"
codesign --force --deep --sign - "$APP" || true

echo "→ Refreshing icon caches"
touch "$APP"
/System/Library/Frameworks/CoreServices.framework/Frameworks/LaunchServices.framework/Support/lsregister -f "$APP" >/dev/null 2>&1 || true
killall Dock Finder >/dev/null 2>&1 || true

echo "✅ Done. New icon should now be visible for:"
echo "   $APP"
