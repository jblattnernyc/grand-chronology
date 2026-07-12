#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cd "$SCRIPT_DIR"

# === Settings you can tweak ===
APP_NAME="Grand Chronology Runner"
APP_VERSION="2.6.0"
ENTRY="../gc_runner.py"
BUNDLE_ID="com.johnblattner.grandchronology.v2_6"
ICON_PATH="icon-windowed.icns"
VENV_DIR=".venv"
VENV_PYTHON="${VENV_PYTHON:-python3}"
RECREATE_VENV="${RECREATE_VENV:-0}"

if [[ ! -f "$ENTRY" ]]; then
  echo "[error] Entry script not found: $ENTRY"
  exit 1
fi

resolve_venv_python() {
  if ! command -v "$VENV_PYTHON" >/dev/null 2>&1; then
    echo "[error] Requested Python not found: $VENV_PYTHON" >&2
    exit 1
  fi
  command -v "$VENV_PYTHON"
}

python_identity() {
  "$1" - <<'PY'
import platform
import sys

print(f"{sys.implementation.name} {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro} ({platform.machine()})")
PY
}

# === Prepare a local venv and install PyInstaller if needed ===
# A reused builder venv may carry the macOS immutable flag from archival moves.
echo "[step] Preparing virtual environment..."
VENV_PYTHON_BIN=$(resolve_venv_python)
EXPECTED_PYTHON_ID=$(python_identity "$VENV_PYTHON_BIN")
echo "[info] Requested Python: $VENV_PYTHON_BIN ($EXPECTED_PYTHON_ID)"
if [[ -d "$VENV_DIR" ]]; then
  chflags nouchg "$VENV_DIR" 2>/dev/null || true
  chflags -R nouchg "$VENV_DIR" 2>/dev/null || true
  chmod -R u+w "$VENV_DIR" 2>/dev/null || true
  if [[ "$RECREATE_VENV" == "1" ]]; then
    echo "[info] RECREATE_VENV=1; removing existing virtual environment: $VENV_DIR"
    rm -rf "$VENV_DIR"
  elif [[ ! -x "$VENV_DIR/bin/python" ]]; then
    echo "[error] Existing virtual environment is incomplete: $VENV_DIR"
    echo "[error] Remove it manually or rerun with RECREATE_VENV=1."
    exit 1
  else
    ACTUAL_PYTHON_ID=$(python_identity "$VENV_DIR/bin/python")
    if [[ "$ACTUAL_PYTHON_ID" != "$EXPECTED_PYTHON_ID" ]]; then
      echo "[error] Existing virtual environment uses $ACTUAL_PYTHON_ID."
      echo "[error] Requested Python resolves to $EXPECTED_PYTHON_ID."
      echo "[error] Refusing to reuse $VENV_DIR because it was built with a different Python."
      echo "[error] Rerun with RECREATE_VENV=1 to rebuild it, or remove $VENV_DIR manually."
      exit 1
    fi
    echo "[info] Reusing existing virtual environment: $VENV_DIR ($ACTUAL_PYTHON_ID)"
  fi
fi
if [[ ! -d "$VENV_DIR" ]]; then
  "$VENV_PYTHON_BIN" -m venv "$VENV_DIR"
  echo "[info] Created virtual environment: $VENV_DIR ($EXPECTED_PYTHON_ID)"
fi
# The local virtual environment is created above.
# shellcheck disable=SC1091
source "$VENV_DIR/bin/activate"

echo "[step] Ensuring build dependencies are installed..."
if ! python -m pip show pyinstaller >/dev/null 2>&1; then
  python -m pip install --upgrade pip wheel pyinstaller
else
  echo "[info] PyInstaller already present in $VENV_DIR"
fi

# === Build the .app ===
echo "[step] Running PyInstaller..."
PYI_ARGS=(
  --noconfirm
  --windowed
  --name "$APP_NAME"
  --osx-bundle-identifier "$BUNDLE_ID"
)
if [[ -n "$ICON_PATH" && -f "$ICON_PATH" ]]; then
  PYI_ARGS+=( --icon "$ICON_PATH" )
fi

pyinstaller "${PYI_ARGS[@]}" "$ENTRY"

PLIST="dist/$APP_NAME.app/Contents/Info.plist"
/usr/libexec/PlistBuddy -c "Set :CFBundleName $APP_NAME" "$PLIST" || \
  /usr/libexec/PlistBuddy -c "Add :CFBundleName string $APP_NAME" "$PLIST"
/usr/libexec/PlistBuddy -c "Set :CFBundleDisplayName $APP_NAME" "$PLIST" || \
  /usr/libexec/PlistBuddy -c "Add :CFBundleDisplayName string $APP_NAME" "$PLIST"
/usr/libexec/PlistBuddy -c "Set :CFBundleShortVersionString $APP_VERSION" "$PLIST" || \
  /usr/libexec/PlistBuddy -c "Add :CFBundleShortVersionString string $APP_VERSION" "$PLIST"
/usr/libexec/PlistBuddy -c "Set :CFBundleVersion $APP_VERSION" "$PLIST" || \
  /usr/libexec/PlistBuddy -c "Add :CFBundleVersion string $APP_VERSION" "$PLIST"

# Optional: ad-hoc sign to quiet some warnings (still not notarized)
if command -v codesign >/dev/null 2>&1; then
  xattr -cr "dist/$APP_NAME.app" 2>/dev/null || true
  codesign --force --deep -s - "dist/$APP_NAME.app"
  xattr -d com.apple.FinderInfo "dist/$APP_NAME.app" 2>/dev/null || true
  codesign --verify --deep --strict "dist/$APP_NAME.app"
fi

echo "Built: dist/$APP_NAME.app"
