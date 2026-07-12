#!/usr/bin/env bash
set -euo pipefail
shopt -s nullglob || true

CANDIDATES=(
  "Grand Chronology Verifier.app"
  "Grand Chronology Verifier.dmg"
  "release"
  "dist"
  "build"
  "__pycache__"
  "Grand Chronology Verifier CLI"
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

TRASH="$HOME/.Trash/GC_CLEAN_$(date +%Y%m%d_%H%M%S)"
mkdir -p "$TRASH"
for f in "${FOUND[@]}"; do
  mv -f "$f" "$TRASH/"
done
echo "[done] Moved to Trash: $TRASH"
