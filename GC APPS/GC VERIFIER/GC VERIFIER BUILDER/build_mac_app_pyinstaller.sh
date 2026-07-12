#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cd "$SCRIPT_DIR"

# === Settings you can tweak ===
APP_NAME="Grand Chronology Verifier"
APP_VERSION="2.4.3"
ENTRY="../gc_verifier.py"
REQUIREMENTS="../requirements.txt"
BUNDLE_ID="com.johnblattner.grandchronology.verifier"
ICON_PATH="Grand_Chronology_Verifier.icns"

# === Create or reuse a local venv ===
VENV_DIR=".venv"
VENV_PYTHON="${VENV_PYTHON:-python3}"
RECREATE_VENV="${RECREATE_VENV:-0}"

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

# === Ensure build/runtime deps (install only if missing) ===
RUNTIME_MISSING=$(python - <<'PY'
import importlib
missing = []
for mod, pkg in [
    ("reportlab", "reportlab"),
]:
    try:
        importlib.import_module(mod)
    except Exception:
        missing.append(pkg)
print(" ".join(missing))
PY
)
BUILD_MISSING=$(python - <<'PY'
import importlib
try:
    importlib.import_module("PyInstaller")
    print("")
except Exception:
    print("pyinstaller")
PY
)
if [[ -n "$RUNTIME_MISSING" ]]; then
  if [[ -f "$REQUIREMENTS" ]]; then
    python -m pip install -r "$REQUIREMENTS"
  else
    read -r -a RUNTIME_PACKAGES <<< "$RUNTIME_MISSING"
    python -m pip install "${RUNTIME_PACKAGES[@]}"
  fi
fi
if [[ -n "$BUILD_MISSING" ]]; then
  python -m pip install pyinstaller pyinstaller-hooks-contrib
fi

# === Build the .app ===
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

# === Stamp version into Info.plist (Finder uses this) ===
INFO_PLIST="dist/$APP_NAME.app/Contents/Info.plist"
if [[ -f "$INFO_PLIST" ]]; then
  /usr/libexec/PlistBuddy -c "Set :CFBundleShortVersionString $APP_VERSION" "$INFO_PLIST" 2>/dev/null \
    || /usr/libexec/PlistBuddy -c "Add :CFBundleShortVersionString string $APP_VERSION" "$INFO_PLIST"
  /usr/libexec/PlistBuddy -c "Set :CFBundleVersion $APP_VERSION" "$INFO_PLIST" 2>/dev/null \
    || /usr/libexec/PlistBuddy -c "Add :CFBundleVersion string $APP_VERSION" "$INFO_PLIST"
fi

# Optional: ad-hoc sign to quiet some warnings (still not notarized)
if command -v codesign >/dev/null 2>&1; then
  APP_BUNDLE="dist/$APP_NAME.app"
  xattr -cr "$APP_BUNDLE" 2>/dev/null || true
  codesign --force --deep -s - "$APP_BUNDLE"
  xattr -d com.apple.FinderInfo "$APP_BUNDLE" 2>/dev/null || true
  codesign --verify --deep --strict "$APP_BUNDLE"
fi

echo "✅ Built: dist/$APP_NAME.app"
