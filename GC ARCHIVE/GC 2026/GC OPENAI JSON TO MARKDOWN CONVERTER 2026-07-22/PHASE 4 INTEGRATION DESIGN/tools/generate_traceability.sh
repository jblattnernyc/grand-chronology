#!/usr/bin/env bash
set -euo pipefail

PHASE4_ROOT="/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC OPENAI JSON TO MARKDOWN CONVERTER 2026-07-22/PHASE 4 INTEGRATION DESIGN"

jq -r '
  ["requirement_id", "policy_area", "statement", "phase3_evidence", "responsible_component_or_role", "acceptance_criterion", "failure_or_quarantine_behavior", "separate_authorization_required", "authorization_stage"],
  (.requirements[] | [
    .requirement_id,
    .policy_area,
    .statement,
    (.phase3_evidence | join(";")),
    .responsible_component_or_role,
    .acceptance_criterion,
    .failure_or_quarantine_behavior,
    (.separate_authorization_required | tostring),
    .authorization_stage
  ])
  | @csv
' "$PHASE4_ROOT/requirements.json" > "$PHASE4_ROOT/traceability_matrix.csv"
