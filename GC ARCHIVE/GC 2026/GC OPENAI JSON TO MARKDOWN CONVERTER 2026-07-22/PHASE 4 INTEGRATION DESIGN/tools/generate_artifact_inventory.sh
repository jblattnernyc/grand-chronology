#!/usr/bin/env bash
set -euo pipefail

PHASE4_ROOT="/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC OPENAI JSON TO MARKDOWN CONVERTER 2026-07-22/PHASE 4 INTEGRATION DESIGN"
TEMP_RECORDS="$(mktemp "$PHASE4_ROOT/validation/.artifact-records.XXXXXX")"
trap 'rm -f "$TEMP_RECORDS"' EXIT

while IFS= read -r -d '' artifact_path; do
  relative_path="${artifact_path#"$PHASE4_ROOT/"}"
  size_bytes="$(stat -f '%z' "$artifact_path")"
  sha256="$(shasum -a 256 "$artifact_path" | awk '{print $1}')"
  jq -cn \
    --arg path "$relative_path" \
    --arg sha256 "$sha256" \
    --argjson size_bytes "$size_bytes" \
    '{path: $path, size_bytes: $size_bytes, sha256: $sha256}' \
    >> "$TEMP_RECORDS"
done < <(
  find "$PHASE4_ROOT" -type f \
    ! -path "$PHASE4_ROOT/artifact_inventory.json" \
    ! -path "$PHASE4_ROOT/CHECKSUMS.sha256" \
    ! -path "$TEMP_RECORDS" \
    -print0 | sort -z
)

jq -s \
  --arg generated_at_utc "$(date -u '+%Y-%m-%dT%H:%M:%SZ')" \
  '{
    record_type: "phase4_artifact_inventory",
    schema_version: "1.0",
    generated_at_utc: $generated_at_utc,
    checksum_algorithm: "SHA-256",
    self_inventory_exclusions: ["artifact_inventory.json", "CHECKSUMS.sha256"],
    artifact_count: length,
    artifacts: .
  }' "$TEMP_RECORDS" > "$PHASE4_ROOT/artifact_inventory.json"

rm -f "$TEMP_RECORDS"
trap - EXIT

cd "$PHASE4_ROOT"
find . -type f ! -path './CHECKSUMS.sha256' -print0 \
  | sort -z \
  | xargs -0 shasum -a 256 \
  > CHECKSUMS.sha256
