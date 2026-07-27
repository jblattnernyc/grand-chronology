#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="/Users/john-blattner/Documents/GRAND CHRONOLOGY"
PHASE_ROOT="$PROJECT_ROOT/GC ARCHIVE/GC 2026/GC OPENAI JSON TO MARKDOWN CONVERTER 2026-07-22"
PHASE4_ROOT="$PHASE_ROOT/PHASE 4 INTEGRATION DESIGN"
OUTPUT_DIR="$PHASE4_ROOT/baseline"

mkdir -p "$OUTPUT_DIR"

cd "$PROJECT_ROOT"
git status --short --branch > "$OUTPUT_DIR/git_status_short.txt"
git status --porcelain=v2 --branch > "$OUTPUT_DIR/git_status_porcelain_v2.txt"
git diff --stat > "$OUTPUT_DIR/git_diff_stat.txt"
git diff --binary | shasum -a 256 > "$OUTPUT_DIR/git_diff_binary.sha256"

: > "$OUTPUT_DIR/tracked_worktree.sha256"
while IFS= read -r -d '' tracked_path; do
  if [[ -f "$tracked_path" ]]; then
    shasum -a 256 "$tracked_path" >> "$OUTPUT_DIR/tracked_worktree.sha256"
  elif [[ -e "$tracked_path" ]]; then
    printf 'NONREGULAR *%s\n' "$tracked_path" >> "$OUTPUT_DIR/tracked_worktree.sha256"
  else
    printf 'MISSING *%s\n' "$tracked_path" >> "$OUTPUT_DIR/tracked_worktree.sha256"
  fi
done < <(git ls-files -z)

: > "$OUTPUT_DIR/untracked_worktree.sha256"
while IFS= read -r -d '' untracked_path; do
  if [[ -f "$untracked_path" ]]; then
    shasum -a 256 "$untracked_path" >> "$OUTPUT_DIR/untracked_worktree.sha256"
  fi
done < <(git ls-files --others --exclude-standard -z)

find "$PHASE_ROOT" -type f ! -path "$PHASE4_ROOT/*" -print0 \
  | sort -z \
  | xargs -0 shasum -a 256 \
  > "$OUTPUT_DIR/prior_converter_artifacts.sha256"

{
  printf 'baseline_created_utc=%s\n' "$(date -u '+%Y-%m-%dT%H:%M:%SZ')"
  printf 'baseline_created_local=%s\n' "$(date '+%Y-%m-%dT%H:%M:%S%z')"
  printf 'project_root=%s\n' "$PROJECT_ROOT"
  printf 'phase4_root=%s\n' "$PHASE4_ROOT"
  printf 'git_head=%s\n' "$(git rev-parse HEAD)"
  printf 'git_branch=%s\n' "$(git branch --show-current)"
  printf 'tracked_inventory_entries=%s\n' "$(wc -l < "$OUTPUT_DIR/tracked_worktree.sha256" | tr -d ' ')"
  printf 'untracked_inventory_entries=%s\n' "$(wc -l < "$OUTPUT_DIR/untracked_worktree.sha256" | tr -d ' ')"
  printf 'prior_converter_inventory_entries=%s\n' "$(wc -l < "$OUTPUT_DIR/prior_converter_artifacts.sha256" | tr -d ' ')"
} > "$OUTPUT_DIR/baseline_metadata.txt"

find "$OUTPUT_DIR" -maxdepth 1 -type f ! -name 'BASELINE_CHECKSUMS.sha256' -print0 \
  | sort -z \
  | xargs -0 shasum -a 256 \
  > "$OUTPUT_DIR/BASELINE_CHECKSUMS.sha256"
