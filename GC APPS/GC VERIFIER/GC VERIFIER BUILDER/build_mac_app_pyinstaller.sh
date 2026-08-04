#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cd "$SCRIPT_DIR"

# shellcheck source=release_metadata.sh
source "$SCRIPT_DIR/release_metadata.sh"
"$SCRIPT_DIR/verify_release_metadata.sh"

# === Settings you can tweak ===
APP_NAME="$RELEASE_APP_NAME"
APP_VERSION="$RELEASE_APP_VERSION"
ENTRY="../gc_verifier.py"
REQUIREMENTS="../requirements.txt"
BUNDLE_ID="$RELEASE_BUNDLE_ID"
ICON_PATH="Grand_Chronology_Verifier.icns"

# === Create or reuse a local venv ===
VENV_DIR=".venv"
VENV_PYTHON="${VENV_PYTHON:-}"
RECREATE_VENV="${RECREATE_VENV:-0}"

resolve_external_python() {
  local requested_python="$1"
  local resolved_executable
  if [[ "$requested_python" != /* ]]; then
    echo "[error] VENV_PYTHON must be an absolute path, not a PATH-resolved command: $requested_python" >&2
    exit 1
  fi
  if [[ ! -x "$requested_python" ]]; then
    echo "[error] Requested Python not found: $requested_python" >&2
    exit 1
  fi
  resolved_executable=$("$requested_python" - <<'PY'
import os
import sys

print(os.path.realpath(sys.executable))
PY
)
  case "$resolved_executable" in
    /usr/bin/*|/System/*|/Library/Developer/CommandLineTools/*|/Applications/Xcode.app/*)
      echo "[error] Refusing to build with Apple's system or developer-tools Python: $resolved_executable" >&2
      echo "[error] Select a separately managed Python installation through an absolute VENV_PYTHON path." >&2
      exit 1
      ;;
  esac
  printf '%s\n' "$requested_python"
}

python_identity() {
  "$1" - <<'PY'
import platform
import sys

print(f"{sys.implementation.name} {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro} ({platform.machine()})")
PY
}

echo "[step] Preparing virtual environment..."
if [[ -n "$VENV_PYTHON" ]]; then
  VENV_PYTHON_BIN=$(resolve_external_python "$VENV_PYTHON")
  PYTHON_SELECTION="explicit VENV_PYTHON"
elif [[ "$RECREATE_VENV" == "1" ]]; then
  echo "[error] RECREATE_VENV=1 requires an explicit external VENV_PYTHON."
  echo "[error] The managed interpreter cannot recreate the virtual environment that contains it."
  echo "[error] Example: VENV_PYTHON=/path/to/python3 RECREATE_VENV=1 ./build_mac_app_pyinstaller.sh"
  exit 1
elif [[ -x "$VENV_DIR/bin/python" ]]; then
  VENV_PYTHON_BIN="$VENV_DIR/bin/python"
  PYTHON_SELECTION="existing managed virtual environment"
elif [[ -d "$VENV_DIR" ]]; then
  echo "[error] Existing virtual environment is incomplete: $VENV_DIR"
  echo "[error] Rerun with an explicit external VENV_PYTHON and RECREATE_VENV=1."
  exit 1
else
  echo "[error] No managed virtual environment exists at $VENV_DIR."
  echo "[error] Set VENV_PYTHON to an external supported interpreter for the first build."
  echo "[error] Example: VENV_PYTHON=/path/to/python3 ./build_mac_app_pyinstaller.sh"
  exit 1
fi
EXPECTED_PYTHON_ID=$(python_identity "$VENV_PYTHON_BIN")
echo "[info] Builder Python ($PYTHON_SELECTION): $VENV_PYTHON_BIN ($EXPECTED_PYTHON_ID)"
if [[ -d "$VENV_DIR" ]]; then
  chflags nouchg "$VENV_DIR" 2>/dev/null || true
  chflags -R nouchg "$VENV_DIR" 2>/dev/null || true
  chmod -R u+w "$VENV_DIR" 2>/dev/null || true
  if [[ "$RECREATE_VENV" == "1" ]]; then
    echo "[info] RECREATE_VENV=1; removing existing virtual environment: $VENV_DIR"
    rm -rf "$VENV_DIR"
  elif [[ ! -x "$VENV_DIR/bin/python" ]]; then
    echo "[error] Existing virtual environment is incomplete: $VENV_DIR"
    echo "[error] Rerun with an explicit external VENV_PYTHON and RECREATE_VENV=1."
    exit 1
  else
    ACTUAL_PYTHON_ID=$(python_identity "$VENV_DIR/bin/python")
    if [[ "$ACTUAL_PYTHON_ID" != "$EXPECTED_PYTHON_ID" ]]; then
      echo "[error] Existing virtual environment uses $ACTUAL_PYTHON_ID."
      echo "[error] Requested Python resolves to $EXPECTED_PYTHON_ID."
      echo "[error] Refusing to reuse $VENV_DIR because it was built with a different Python."
      echo "[error] Rerun with an explicit external VENV_PYTHON and RECREATE_VENV=1."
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
  SIGNING_DIR=$(mktemp -d "${TMPDIR:-/tmp}/gc_verifier_sign.XXXXXX")
  SIGNING_APP="$SIGNING_DIR/$APP_NAME.app"

  cleanup_signing_dir() {
    if [[ -n "${SIGNING_DIR:-}" && -d "$SIGNING_DIR" ]]; then
      rm -rf -- "$SIGNING_DIR"
    fi
  }
  trap cleanup_signing_dir EXIT

  # File Provider workspaces can attach non-removable provenance metadata to
  # newly built files. Sign an extended-attribute-free local staging copy,
  # then copy the verified signed bundle back into dist.
  ditto --noextattr --noqtn "$APP_BUNDLE" "$SIGNING_APP"
  xattr -cr "$SIGNING_APP" 2>/dev/null || true
  codesign --force --deep -s - "$SIGNING_APP"
  codesign --verify --deep --strict "$SIGNING_APP"

  rm -rf -- "$APP_BUNDLE"
  ditto --noextattr --noqtn "$SIGNING_APP" "$APP_BUNDLE"
  cleanup_signing_dir
  SIGNING_DIR=""
  trap - EXIT
fi

echo "✅ Built: dist/$APP_NAME.app"
