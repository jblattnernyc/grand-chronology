#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="/Users/john-blattner/Documents/GRAND CHRONOLOGY"
PHASE_ROOT="$PROJECT_ROOT/GC ARCHIVE/GC 2026/GC OPENAI JSON TO MARKDOWN CONVERTER 2026-07-22"
PHASE4_ROOT="$PHASE_ROOT/PHASE 4 INTEGRATION DESIGN"
BASELINE_DIR="$PHASE4_ROOT/baseline"
CURRENT_DIR="$PHASE4_ROOT/validation/final_snapshot"
RESULT_FILE="$PHASE4_ROOT/validation/PRESERVATION_COMPARISON.txt"

mkdir -p "$CURRENT_DIR"

cd "$PROJECT_ROOT"
git status --short --branch > "$CURRENT_DIR/git_status_short.txt"
git status --porcelain=v2 --branch > "$CURRENT_DIR/git_status_porcelain_v2.txt"
git diff --stat > "$CURRENT_DIR/git_diff_stat.txt"
git diff --binary | shasum -a 256 > "$CURRENT_DIR/git_diff_binary.sha256"

: > "$CURRENT_DIR/tracked_worktree.sha256"
while IFS= read -r -d '' tracked_path; do
  if [[ -f "$tracked_path" ]]; then
    shasum -a 256 "$tracked_path" >> "$CURRENT_DIR/tracked_worktree.sha256"
  elif [[ -e "$tracked_path" ]]; then
    printf 'NONREGULAR *%s\n' "$tracked_path" >> "$CURRENT_DIR/tracked_worktree.sha256"
  else
    printf 'MISSING *%s\n' "$tracked_path" >> "$CURRENT_DIR/tracked_worktree.sha256"
  fi
done < <(git ls-files -z)

: > "$CURRENT_DIR/untracked_worktree.sha256"
while IFS= read -r -d '' untracked_path; do
  if [[ -f "$untracked_path" ]]; then
    shasum -a 256 "$untracked_path" >> "$CURRENT_DIR/untracked_worktree.sha256"
  fi
done < <(git ls-files --others --exclude-standard -z)

find "$PHASE_ROOT" -type f ! -path "$PHASE4_ROOT/*" -print0 \
  | sort -z \
  | xargs -0 shasum -a 256 \
  > "$CURRENT_DIR/prior_converter_artifacts.sha256"

comparison_status="PASS"
: > "$RESULT_FILE"
for inventory_name in \
  git_status_short.txt \
  git_status_porcelain_v2.txt \
  git_diff_stat.txt \
  git_diff_binary.sha256 \
  tracked_worktree.sha256 \
  untracked_worktree.sha256 \
  prior_converter_artifacts.sha256; do
  if cmp -s "$BASELINE_DIR/$inventory_name" "$CURRENT_DIR/$inventory_name"; then
    printf 'PASS %s\n' "$inventory_name" >> "$RESULT_FILE"
  else
    printf 'FAIL %s\n' "$inventory_name" >> "$RESULT_FILE"
    comparison_status="FAIL"
  fi
done
printf 'FINAL_STATUS %s\n' "$comparison_status" >> "$RESULT_FILE"
printf 'comparison_completed_utc=%s\n' "$(date -u '+%Y-%m-%dT%H:%M:%SZ')" >> "$RESULT_FILE"
printf 'comparison_completed_local=%s\n' "$(date '+%Y-%m-%dT%H:%M:%S%z')" >> "$RESULT_FILE"

find "$CURRENT_DIR" -maxdepth 1 -type f ! -name 'FINAL_SNAPSHOT_CHECKSUMS.sha256' -print0 \
  | sort -z \
  | xargs -0 shasum -a 256 \
  > "$CURRENT_DIR/FINAL_SNAPSHOT_CHECKSUMS.sha256"

if [[ "$comparison_status" != "PASS" ]]; then
  exit 1
fi
