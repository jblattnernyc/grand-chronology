#!/usr/bin/env bash
set -euo pipefail
shopt -s nullglob || true

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cd "$SCRIPT_DIR"

# shellcheck source=release_metadata.sh
source "$SCRIPT_DIR/release_metadata.sh"

CANDIDATES=(
  "Grand Chronology Runner.app"
  "Grand Chronology Runner v2.app"
  "Grand Chronology Runner v2.1.app"
  "Grand Chronology Runner v2.2.app"
  "Grand Chronology Runner v2.3.app"
  "Grand Chronology Runner v2.4.app"
  "Grand Chronology Runner v2.5.app"
  "Grand Chronology Runner v2.dmg"
  "Grand Chronology Runner v2.1.dmg"
  "Grand Chronology Runner v2.2.dmg"
  "Grand Chronology Runner v2.3.dmg"
  "Grand Chronology Runner v2.4.dmg"
  "Grand Chronology Runner v2.5.dmg"
  "Grand Chronology Runner v2.5.1.dmg"
  "Grand Chronology Runner v2.5.2.dmg"
  "Grand Chronology Runner v2.6.0.dmg"
  "Grand Chronology Runner v2.7.0.dmg"
  "$RELEASE_DMG_NAME"
  "Grand Chronology Runner 2.0.0.dmg"
  "Grand Chronology Runner 2.1.0.dmg"
  "Grand Chronology Runner 2.2.0.dmg"
  "Grand Chronology Runner 2.3.0.dmg"
  "Grand Chronology Runner 2.4.0.dmg"
  "Grand Chronology Runner 2.5.0.dmg"
  "release"
  "dist"
  "build"
  "__pycache__"
  ".dmg_stage"
)

FOUND=()
for p in "${CANDIDATES[@]}"; do
  [[ -e "$p" ]] && FOUND+=("$p")
done
if [[ ${#FOUND[@]} -eq 0 ]]; then
  echo "[info] No old build artifacts found. You're clean."
  exit 0
fi

echo "[info] Will remove the following:"
for f in "${FOUND[@]}"; do echo "  - $f"; done
read -r -p "Move these to Trash? [y/N] " ans
ans_lc=$(printf "%s" "$ans" | tr '[:upper:]' '[:lower:]')
if [[ "$ans_lc" != "y" ]]; then
  echo "[info] Aborted; nothing removed."
  exit 0
fi

TRASH="$HOME/.Trash/GC_RUNNER_BUILD_CLEAN_$(date +%Y%m%d_%H%M%S)"
mkdir -p "$TRASH"
for f in "${FOUND[@]}"; do
  mv -f "$f" "$TRASH/"
done
echo "[done] Moved to Trash: $TRASH"
