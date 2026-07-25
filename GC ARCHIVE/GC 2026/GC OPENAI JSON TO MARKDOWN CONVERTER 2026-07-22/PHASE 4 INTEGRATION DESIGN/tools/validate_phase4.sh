#!/usr/bin/env bash
set -euo pipefail

PHASE4_ROOT="/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC OPENAI JSON TO MARKDOWN CONVERTER 2026-07-22/PHASE 4 INTEGRATION DESIGN"
REPORT="$PHASE4_ROOT/validation/PHASE4_VALIDATION_REPORT.txt"
JSON_REPORT="$PHASE4_ROOT/validation/PHASE4_VALIDATION_REPORT.json"

required_files=(
  README.md
  CHANGELOG.md
  EXECUTIVE_DECISION_MEMO.md
  TARGET_WORKFLOW_SPECIFICATION.md
  STANDARD_OPERATING_PROCEDURE_DRAFT.md
  CITATION_QUARANTINE_POLICY.md
  ASSET_AND_MEDIA_POLICY.md
  PACKAGE_AND_MANIFEST_RETENTION_POLICY.md
  STAGING_REVIEW_AND_ACCEPTANCE_GATES.md
  VERIFIER_HANDOFF_SPECIFICATION.md
  EXISTING_TRANSCRIPT_TREATMENT.md
  PROPOSED_METHODOLOGY_CHANGES.md
  PROPOSED_APPLICATION_CHANGES.md
  ACCEPTANCE_TEST_PLAN.md
  ROLLBACK_AND_RECOVERY_PLAN.md
  IMPLEMENTATION_SEQUENCE.md
  RISK_REGISTER.md
  TRACEABILITY_MATRIX.md
  PHASE4_FINAL_REPORT.md
  PRESERVATION_BASELINE.md
  decisions.json
  requirements.json
  traceability_matrix.csv
  manual_review_record_template.json
  acceptance_request_template.json
  refusal_record_template.json
)

mkdir -p "$PHASE4_ROOT/validation"
: > "$REPORT"
status="PASS"

for relative_path in "${required_files[@]}"; do
  if [[ -s "$PHASE4_ROOT/$relative_path" ]]; then
    printf 'PASS required_file %s\n' "$relative_path" >> "$REPORT"
  else
    printf 'FAIL required_file %s\n' "$relative_path" >> "$REPORT"
    status="FAIL"
  fi
done

for json_file in \
  decisions.json \
  requirements.json \
  manual_review_record_template.json \
  acceptance_request_template.json \
  refusal_record_template.json; do
  if jq empty "$PHASE4_ROOT/$json_file"; then
    printf 'PASS json_valid %s\n' "$json_file" >> "$REPORT"
  else
    printf 'FAIL json_valid %s\n' "$json_file" >> "$REPORT"
    status="FAIL"
  fi
done

requirement_count="$(jq '.requirements | length' "$PHASE4_ROOT/requirements.json")"
unique_requirement_count="$(jq '[.requirements[].requirement_id] | unique | length' "$PHASE4_ROOT/requirements.json")"
complete_requirement_count="$(jq '[.requirements[] | select(
  (.requirement_id | length > 0) and
  (.policy_area | length > 0) and
  (.statement | length > 0) and
  (.phase3_evidence | length > 0) and
  (.responsible_component_or_role | length > 0) and
  (.acceptance_criterion | length > 0) and
  (.failure_or_quarantine_behavior | length > 0) and
  (.separate_authorization_required | type == "boolean") and
  (.authorization_stage | length > 0)
)] | length' "$PHASE4_ROOT/requirements.json")"
invalid_evidence_count="$(jq '[. as $root | .requirements[].phase3_evidence[] | select($root.evidence_catalog[.] == null)] | length' "$PHASE4_ROOT/requirements.json")"

if [[ "$requirement_count" -eq 50 && "$unique_requirement_count" -eq 50 && "$complete_requirement_count" -eq 50 && "$invalid_evidence_count" -eq 0 ]]; then
  printf 'PASS requirements count=50 unique=50 complete=50 evidence_valid=50\n' >> "$REPORT"
else
  printf 'FAIL requirements count=%s unique=%s complete=%s invalid_evidence=%s\n' "$requirement_count" "$unique_requirement_count" "$complete_requirement_count" "$invalid_evidence_count" >> "$REPORT"
  status="FAIL"
fi

decision_count="$(jq '.decisions | length' "$PHASE4_ROOT/decisions.json")"
unique_decision_count="$(jq '[.decisions[].decision_id] | unique | length' "$PHASE4_ROOT/decisions.json")"
if [[ "$decision_count" -eq 13 && "$unique_decision_count" -eq 13 ]]; then
  printf 'PASS decisions count=13 unique=13\n' >> "$REPORT"
else
  printf 'FAIL decisions count=%s unique=%s\n' "$decision_count" "$unique_decision_count" >> "$REPORT"
  status="FAIL"
fi

csv_line_count="$(wc -l < "$PHASE4_ROOT/traceability_matrix.csv" | tr -d ' ')"
if [[ "$csv_line_count" -eq 51 ]]; then
  printf 'PASS traceability_csv rows=50 header=1\n' >> "$REPORT"
else
  printf 'FAIL traceability_csv line_count=%s\n' "$csv_line_count" >> "$REPORT"
  status="FAIL"
fi

for category in \
  RAW_INTERNAL_REFERENCE \
  SOURCE_CITATION_INVALID_URL_PLACEHOLDER \
  SOURCE_CITATION_WITHOUT_USABLE_URL \
  UNRESOLVED_WRAPPER_NO_MATCHING_REFERENCE \
  UNRESOLVED_WRAPPER_UNPARSEABLE_TOKEN \
  UNRESOLVED_WRAPPER_NO_CONTENT_REFERENCES; do
  if rg -q "$category" "$PHASE4_ROOT/CITATION_QUARANTINE_POLICY.md"; then
    printf 'PASS citation_category %s\n' "$category" >> "$REPORT"
  else
    printf 'FAIL citation_category %s\n' "$category" >> "$REPORT"
    status="FAIL"
  fi
done

for category in \
  ASSET_POINTER_SCHEME_UNSUPPORTED \
  ASSET_SOURCE_MISSING \
  ASSET_SIGNATURE_UNRECOGNIZED \
  ASSET_DECLARED_MEDIA_TYPE_MISSING \
  ASSET_SIGNATURE_MEDIA_TYPE_MISMATCH \
  ASSET_DECODER_FAILURE; do
  if rg -q "$category" "$PHASE4_ROOT/ASSET_AND_MEDIA_POLICY.md"; then
    printf 'PASS asset_category %s\n' "$category" >> "$REPORT"
  else
    printf 'FAIL asset_category %s\n' "$category" >> "$REPORT"
    status="FAIL"
  fi
done

if find "$PHASE4_ROOT" -type l -print -quit | grep -q .; then
  printf 'FAIL symlink_present\n' >> "$REPORT"
  status="FAIL"
else
  printf 'PASS no_symlinks\n' >> "$REPORT"
fi

if find "$PHASE4_ROOT" -type f \( -name '*.xlsx' -o -name '*.numbers' -o -name '*.sqlite' -o -name '*.db' \) -print -quit | grep -q .; then
  printf 'FAIL prohibited_artifact_type\n' >> "$REPORT"
  status="FAIL"
else
  printf 'PASS no_spreadsheet_or_database_artifacts\n' >> "$REPORT"
fi

if rg -n '\b(TODO|TBD)\b' "$PHASE4_ROOT" -g '*.md' -g '*.json' -g '*.csv' >/dev/null; then
  printf 'FAIL unresolved_todo_or_tbd\n' >> "$REPORT"
  status="FAIL"
else
  printf 'PASS no_unresolved_todo_or_tbd\n' >> "$REPORT"
fi

printf 'FINAL_STATUS %s\n' "$status" >> "$REPORT"
printf 'validated_at_utc=%s\n' "$(date -u '+%Y-%m-%dT%H:%M:%SZ')" >> "$REPORT"

jq -n \
  --arg status "$status" \
  --arg validated_at_utc "$(date -u '+%Y-%m-%dT%H:%M:%SZ')" \
  --argjson required_file_count "${#required_files[@]}" \
  --argjson requirement_count "$requirement_count" \
  --argjson decision_count "$decision_count" \
  --argjson csv_requirement_rows "$((csv_line_count - 1))" \
  '{
    record_type: "phase4_validation_report",
    status: $status,
    validated_at_utc: $validated_at_utc,
    required_file_count: $required_file_count,
    requirement_count: $requirement_count,
    decision_count: $decision_count,
    csv_requirement_rows: $csv_requirement_rows
  }' > "$JSON_REPORT"

if [[ "$status" != "PASS" ]]; then
  exit 1
fi
