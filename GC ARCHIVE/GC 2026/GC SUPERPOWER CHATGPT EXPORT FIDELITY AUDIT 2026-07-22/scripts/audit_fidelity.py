#!/usr/bin/env python3
"""Command-line driver for the preservation-safe Superpower Markdown audit."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from fidelity_core import (
    AUDIT_ROOT,
    CONTROL_PATHS,
    CURRENT_EXPORT,
    CURRENT_ZIP,
    EXPECTED_CURRENT_ZIP_SHA256,
    PRIOR_EXPORT,
    PRIOR_ZIP,
    STAGING_ROOT,
    TRANSCRIPT_ROOT,
    audit_one,
    build_official_indexes,
    build_official_records,
    citation_assessment,
    compare_transcript,
    conversation_id,
    flatten_result_for_csv,
    inventory_row,
    iter_conversation_shards,
    list_archive_transcripts,
    load_json,
    match_markdown,
    parse_markdown,
    public_match_fields,
    sha256_file,
    summarize_results,
    visible_messages,
    write_csv,
    write_json,
    write_jsonl,
    write_text,
)


RESULTS = AUDIT_ROOT / "results"
EVIDENCE = AUDIT_ROOT / "evidence"
LOGS = AUDIT_ROOT / "logs"


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def append_log(event: str, details: dict[str, Any]) -> None:
    path = LOGS / "audit_runs.jsonl"
    rows: list[dict[str, Any]] = []
    if path.exists():
        rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]
    rows.append({"time_utc": utc_now(), "event": event, **details})
    write_jsonl(path, rows)


def package_inventory_paths() -> list[tuple[str, Path]]:
    paths: list[tuple[str, Path]] = [("official_current_zip", CURRENT_ZIP)]
    paths.extend(("official_current_extracted", path) for path in sorted(CURRENT_EXPORT.rglob("*")) if path.is_file())
    if PRIOR_ZIP.exists():
        paths.append(("official_prior_zip", PRIOR_ZIP))
    paths.extend(("official_prior_conversation_shard", path) for path in sorted(PRIOR_EXPORT.glob("conversations-*.json")))
    paths.extend(("superpower_8.3.0_user_supplied_provenance", path) for path in sorted(STAGING_ROOT.rglob("*")) if path.is_file())
    return paths


def source_baseline_rows() -> list[dict[str, Any]]:
    markdown, legacy_text = list_archive_transcripts()
    paths: list[tuple[str, Path]] = []
    paths.extend(("immutable_archive_markdown", path) for path in markdown)
    paths.extend(("immutable_archive_legacy_text", path) for path in legacy_text)
    paths.extend(package_inventory_paths())
    return [
        {
            "scope": scope,
            "path": str(path),
            "size_bytes": path.stat().st_size,
            "sha256": sha256_file(path),
        }
        for scope, path in paths
    ]


def conversation_set_facts(root: Path) -> dict[str, Any]:
    shards = sorted(root.glob("conversations-*.json"))
    ids: list[str] = []
    create_times: list[float] = []
    for _, conversation in iter_conversation_shards(root):
        ids.append(conversation_id(conversation))
        create_time = conversation.get("create_time")
        if isinstance(create_time, (int, float)):
            create_times.append(float(create_time))
    unique = set(ids)
    return {
        "root": str(root),
        "shard_count": len(shards),
        "conversation_rows": len(ids),
        "unique_conversation_ids": len(unique),
        "blank_conversation_ids": ids.count(""),
        "duplicate_conversation_rows": len(ids) - len(unique),
        "earliest_create_time_utc": datetime.fromtimestamp(min(create_times), timezone.utc).isoformat()
        if create_times
        else None,
        "latest_create_time_utc": datetime.fromtimestamp(max(create_times), timezone.utc).isoformat()
        if create_times
        else None,
        "latest_create_time_epoch": max(create_times) if create_times else None,
        "ids": unique,
    }


def compare_control_json(official: dict[str, Any], superpower: dict[str, Any]) -> dict[str, Any]:
    official_visible = visible_messages(official)
    superpower_visible = visible_messages(superpower)
    official_pairs = [(row["role"], row["text"]) for row in official_visible]
    superpower_pairs = [(row["role"], row["text"]) for row in superpower_visible]
    mismatches = []
    for index in range(max(len(official_pairs), len(superpower_pairs))):
        left = official_pairs[index] if index < len(official_pairs) else None
        right = superpower_pairs[index] if index < len(superpower_pairs) else None
        if left != right:
            mismatches.append(
                {
                    "index": index,
                    "official_role": left[0] if left else None,
                    "superpower_role": right[0] if right else None,
                    "official_sha256": sha256_file_bytes(left[1].encode("utf-8")) if left else None,
                    "superpower_sha256": sha256_file_bytes(right[1].encode("utf-8")) if right else None,
                }
            )
    return {
        "official_visible_message_count": len(official_visible),
        "superpower_visible_message_count": len(superpower_visible),
        "visible_role_and_text_exact": official_pairs == superpower_pairs,
        "mismatch_count": len(mismatches),
        "mismatches": mismatches,
        "official_active_branch_node_count": len(official.get("mapping") or {}),
        "superpower_active_branch_mapping_node_count": len(superpower.get("mapping") or {}),
    }


def sha256_file_bytes(value: bytes) -> str:
    import hashlib

    return hashlib.sha256(value).hexdigest()


def verify_sources() -> None:
    current = conversation_set_facts(CURRENT_EXPORT)
    prior = conversation_set_facts(PRIOR_EXPORT)
    current_ids = current.pop("ids")
    prior_ids = prior.pop("ids")
    zip_hash = sha256_file(CURRENT_ZIP)
    zip_test = subprocess.run(
        ["unzip", "-tq", str(CURRENT_ZIP)],
        check=False,
        capture_output=True,
        text=True,
    )
    facts = {
        "generated_at_utc": utc_now(),
        "official_zip_path": str(CURRENT_ZIP),
        "official_zip_sha256": zip_hash,
        "expected_official_zip_sha256": EXPECTED_CURRENT_ZIP_SHA256,
        "official_zip_checksum_matches": zip_hash == EXPECTED_CURRENT_ZIP_SHA256,
        "official_zip_integrity_exit_code": zip_test.returncode,
        "official_zip_integrity_pass": zip_test.returncode == 0,
        "official_zip_integrity_output": (zip_test.stdout + zip_test.stderr).strip(),
        "current_export": current,
        "prior_export": prior,
        "old_ids_retained": len(current_ids & prior_ids),
        "old_ids_missing": sorted(prior_ids - current_ids),
        "additional_conversations": len(current_ids - prior_ids),
        "additional_conversation_ids": sorted(current_ids - prior_ids),
        "user_supplied_superpower_version_provenance": "8.3.0",
        "superpower_manifest_records_extension_version": False,
    }

    records = build_official_records()
    by_id = {record["conversation_id"]: record for record in records}
    official_raw = {
        conversation_id(conversation): conversation
        for _, conversation in iter_conversation_shards(CURRENT_EXPORT)
        if conversation_id(conversation) in CONTROL_PATHS
    }
    control_results: list[dict[str, Any]] = []
    for control_id, paths in CONTROL_PATHS.items():
        superpower = load_json(paths["json"])
        if isinstance(superpower, list):
            superpower = superpower[0]
        json_comparison = compare_control_json(official_raw[control_id], superpower)
        parsed = parse_markdown(paths["markdown"])
        comparison, evidence = compare_transcript(parsed, by_id[control_id])
        row = {
            "conversation_id": control_id,
            "title": paths["title"],
            "official_json_shard": by_id[control_id]["shard"],
            "superpower_json_path": str(paths["json"]),
            "superpower_markdown_path": str(paths["markdown"]),
            "json_comparison": json_comparison,
            "markdown_comparison": comparison,
        }
        control_results.append(row)
        write_json(EVIDENCE / f"control_{control_id}_difference_evidence.json", evidence)
    facts["positive_controls"] = control_results
    write_json(RESULTS / "source_verification.json", facts)

    package_rows = [
        {
            "scope": scope,
            "path": str(path),
            "size_bytes": path.stat().st_size,
            "sha256": sha256_file(path),
        }
        for scope, path in package_inventory_paths()
    ]
    write_csv(RESULTS / "SOURCE_PACKAGE_CHECKSUM_INVENTORY.csv", package_rows)
    baseline = source_baseline_rows()
    write_json(RESULTS / "source_preservation_baseline.json", baseline)
    append_log(
        "verify_sources",
        {
            "source_checksum_rows": len(package_rows),
            "baseline_rows": len(baseline),
            "controls": len(control_results),
        },
    )
    print(json.dumps({key: value for key, value in facts.items() if key != "positive_controls"}, indent=2))
    print(json.dumps({"positive_controls": control_results}, indent=2))


def inventory_archive() -> None:
    markdown, legacy_text = list_archive_transcripts()
    markdown_rows = [inventory_row(path) for path in markdown]
    legacy_rows = [inventory_row(path) for path in legacy_text]
    write_csv(RESULTS / "archive_markdown_inventory.csv", markdown_rows)
    write_csv(RESULTS / "legacy_txt_inventory.csv", legacy_rows)
    summary = {
        "generated_at_utc": utc_now(),
        "markdown_count": len(markdown_rows),
        "legacy_txt_count": len(legacy_rows),
        "markdown_by_model_generation": Counter(row["apparent_model_generation"] for row in markdown_rows),
        "markdown_by_classification": Counter(row["classification"] for row in markdown_rows),
        "legacy_txt_audit_status": "DEFERRED_NOT_AUTHORIZED",
        "gc_index_excluded": True,
    }
    write_json(RESULTS / "archive_inventory_summary.json", summary)
    append_log("inventory_archive", {"markdown": len(markdown_rows), "legacy_text": len(legacy_rows)})
    print(json.dumps(summary, indent=2, default=dict))


def pilot_traits(path: Path, parsed: dict[str, Any], match: dict[str, Any]) -> set[str]:
    traits = {
        f"model:{parsed['model_generation']}",
        f"class:{parsed['classification']}",
        "direct_id" if parsed["conversation_id"] else "reconciled_match",
        "with_internal_citations" if parsed["unresolved_internal_references"] else "without_internal_citations",
    }
    if any(
        signal.startswith("filename_time")
        or signal.startswith("derived_filename_time")
        or signal.startswith("terminal_time")
        for signal in match.get("signals", [])
    ) and not parsed["conversation_id"]:
        traits.add("title_time_reconciliation")
    record = match.get("record")
    if record:
        assistant_chars = sum(len(message["text"]) for message in record["messages"] if message["role"] == "assistant")
        traits.add("long_response" if assistant_chars >= 100_000 else "short_or_medium_response")
        official_has_citations = any(message.get("citation_marker_count") for message in record["messages"])
        traits.add("official_web_citations" if official_has_citations else "official_without_web_citations")
    return traits


def select_pilot(target: int = 26) -> None:
    records = build_official_records()
    indexes = build_official_indexes(records)
    coverage_end = max(float(record["create_time"]) for record in records if isinstance(record.get("create_time"), (int, float)))
    markdown, _ = list_archive_transcripts()
    candidates: list[dict[str, Any]] = []
    for path in markdown:
        parsed = parse_markdown(path)
        match = match_markdown(parsed, records, indexes, coverage_end)
        candidates.append(
            {
                "path": path,
                "parsed": parsed,
                "match": match,
                "traits": pilot_traits(path, parsed, match),
            }
        )

    selected: list[dict[str, Any]] = []
    for control_id, paths in CONTROL_PATHS.items():
        parsed = parse_markdown(paths["markdown"])
        match = match_markdown(parsed, records, indexes, coverage_end)
        selected.append(
            {
                "path": paths["markdown"],
                "parsed": parsed,
                "match": match,
                "traits": {"positive_control", "direct_id", "official_web_citations", "long_response"},
                "reason": f"known positive control {control_id}",
            }
        )

    desired = {
        "class:official_topic",
        "class:draft",
        "class:extra_chat",
        "class:protocol_error",
        "direct_id",
        "reconciled_match",
        "title_time_reconciliation",
        "with_internal_citations",
        "without_internal_citations",
        "official_web_citations",
        "official_without_web_citations",
        "long_response",
        "short_or_medium_response",
    }
    desired.update(
        f"model:{model}"
        for model in [
            "GC GPT-4",
            "GC GPT-4.1",
            "GC GPT-5.0",
            "GC GPT-5.2",
            "GC GPT-5.4",
            "GC GPT-5.5",
            "GC GPT-5.6",
        ]
    )
    covered = set().union(*(row["traits"] for row in selected))
    selected_paths = {row["path"] for row in selected}

    # Require several non-ID time-correlated reconciliations when the evidence permits them.
    title_time = [
        row
        for row in candidates
        if "title_time_reconciliation" in row["traits"] and row["match"]["status"] == "MATCHED"
    ]
    title_time.sort(key=lambda row: (row["parsed"]["model_generation"], str(row["path"])))
    for row in title_time[:4]:
        if row["path"] not in selected_paths:
            row["reason"] = "cautious title/time/prompt reconciliation"
            selected.append(row)
            selected_paths.add(row["path"])
            covered.update(row["traits"])

    while len(selected) < target:
        best = None
        best_key = None
        for row in candidates:
            if row["path"] in selected_paths:
                continue
            new_traits = row["traits"] & (desired - covered)
            match_bonus = 3 if row["match"]["status"] == "MATCHED" else 0
            direct_balance = 1 if ("direct_id" in row["traits"] and sum("direct_id" in item["traits"] for item in selected) < target // 2) else 0
            key = (len(new_traits) * 10 + match_bonus + direct_balance, -row["parsed"]["size_bytes"], str(row["path"]))
            if best_key is None or key > best_key:
                best_key = key
                best = row
        if best is None:
            break
        new_traits = sorted(best["traits"] & (desired - covered))
        best["reason"] = "stratified coverage: " + (", ".join(new_traits) if new_traits else "corpus diversity")
        selected.append(best)
        selected_paths.add(best["path"])
        covered.update(best["traits"])

    manifest = []
    for index, row in enumerate(selected, 1):
        parsed = row["parsed"]
        match = row["match"]
        manifest.append(
            {
                "sample_index": index,
                "path": str(row["path"]),
                "source_scope": "superpower_staging_control" if STAGING_ROOT in row["path"].parents else "gc_text_files_archive",
                "sha256": parsed["sha256"],
                "size_bytes": parsed["size_bytes"],
                "classification": parsed["classification"],
                "apparent_model_generation": parsed["model_generation"],
                "embedded_conversation_id": parsed["conversation_id"],
                **public_match_fields(match),
                "selection_traits": sorted(row["traits"]),
                "selection_reason": row["reason"],
            }
        )
    write_csv(RESULTS / "pilot_sample_manifest.csv", [flatten_result_for_csv(row) for row in manifest])
    write_json(RESULTS / "pilot_sample_manifest.json", manifest)
    diagnostics = {
        "target": target,
        "selected": len(manifest),
        "desired_traits": sorted(desired),
        "covered_traits": sorted(covered),
        "uncovered_traits": sorted(desired - covered),
        "available_title_time_reconciliations": len(title_time),
        "selected_title_time_reconciliations": sum(
            "title_time_reconciliation" in row["traits"] for row in selected
        ),
    }
    write_json(RESULTS / "pilot_selection_diagnostics.json", diagnostics)
    append_log("select_pilot", diagnostics)
    print(json.dumps(diagnostics, indent=2))


def load_pilot_paths() -> list[Path]:
    manifest = load_json(RESULTS / "pilot_sample_manifest.json")
    return [Path(row["path"]) for row in manifest]


def run_audit(label: str) -> None:
    if label == "pilot":
        paths = load_pilot_paths()
    elif label == "full":
        gate_path = RESULTS / "validation_gate.json"
        if not gate_path.exists() or not load_json(gate_path).get("proceed_to_full_census"):
            raise SystemExit("Full audit blocked: validation gate has not authorized expansion.")
        paths, _ = list_archive_transcripts()
    else:
        raise ValueError(label)
    records = build_official_records()
    indexes = build_official_indexes(records)
    coverage_end = max(float(record["create_time"]) for record in records if isinstance(record.get("create_time"), (int, float)))
    results: list[dict[str, Any]] = []
    evidence: list[dict[str, Any]] = []
    for index, path in enumerate(paths, 1):
        result, item_evidence = audit_one(path, records, indexes, coverage_end)
        result["audit_sequence"] = index
        results.append(result)
        if item_evidence is not None and result["content_fidelity"] != "EXACT":
            evidence.append(item_evidence)
        if index % 20 == 0:
            print(f"{label}: examined {index}/{len(paths)}", flush=True)
    summary = summarize_results(results)
    summary["generated_at_utc"] = utc_now()
    summary["label"] = label
    write_json(RESULTS / f"{label}_results.json", results)
    write_csv(RESULTS / f"{label}_results.csv", [flatten_result_for_csv(row) for row in results])
    write_jsonl(RESULTS / f"{label}_difference_evidence.jsonl", evidence)
    write_json(RESULTS / f"{label}_summary.json", summary)
    append_log(f"run_{label}", summary)
    print(json.dumps(summary, indent=2))


def current_source_rows() -> list[dict[str, Any]]:
    return source_baseline_rows()


def preservation_check() -> dict[str, Any]:
    baseline = load_json(RESULTS / "source_preservation_baseline.json")
    current = current_source_rows()
    baseline_map = {row["path"]: (row["size_bytes"], row["sha256"]) for row in baseline}
    current_map = {row["path"]: (row["size_bytes"], row["sha256"]) for row in current}
    changed = sorted(path for path in baseline_map.keys() & current_map.keys() if baseline_map[path] != current_map[path])
    missing = sorted(baseline_map.keys() - current_map.keys())
    added = sorted(current_map.keys() - baseline_map.keys())
    return {
        "checked_at_utc": utc_now(),
        "baseline_files": len(baseline_map),
        "current_files": len(current_map),
        "changed_files": changed,
        "missing_files": missing,
        "new_source_files": added,
        "preservation_check_pass": not changed and not missing and not added,
    }


def run_preservation_check() -> None:
    result = preservation_check()
    write_json(RESULTS / "source_preservation_check.json", result)
    append_log("preservation_check", result)
    print(json.dumps(result, indent=2))
    if not result["preservation_check_pass"]:
        raise SystemExit(1)


def evaluate_gate() -> None:
    source = load_json(RESULTS / "source_verification.json")
    pilot = load_json(RESULTS / "pilot_results.json")
    manual_path = EVIDENCE / "manual_pilot_review.json"
    manual = load_json(manual_path) if manual_path.exists() else {}
    controls_by_id = {row["conversation_id"]: row for row in source["positive_controls"]}
    controls_ok = all(
        control_id in controls_by_id
        and controls_by_id[control_id]["json_comparison"]["visible_role_and_text_exact"]
        and "CONTENT_OMISSION" in controls_by_id[control_id]["markdown_comparison"]["findings"]
        and "CITATION_DEGRADATION" in controls_by_id[control_id]["markdown_comparison"]["findings"]
        for control_id in CONTROL_PATHS
    )
    pilot_controls_matched = all(
        any(row.get("matched_conversation_id") == control_id and row.get("match_status") == "MATCHED" for row in pilot)
        for control_id in CONTROL_PATHS
    )
    preservation = preservation_check()
    manual_ok = all(
        manual.get(key)
        for key in (
            "exact_case_reviewed",
            "formatting_only_case_reviewed",
            "defective_case_reviewed",
            "normalization_rules_reviewed",
            "match_confidence_rules_reviewed",
        )
    )
    checks = {
        "official_package_checksum_and_integrity": source["official_zip_checksum_matches"]
        and source["official_zip_integrity_pass"],
        "both_controls_matched_in_pilot": pilot_controls_matched,
        "control_json_visible_text_exact": all(
            row["json_comparison"]["visible_role_and_text_exact"] for row in source["positive_controls"]
        ),
        "documented_control_omissions_and_citation_defects_detected": controls_ok,
        "manual_representative_review_complete": manual_ok,
        "source_preservation_check_pass": preservation["preservation_check_pass"],
        "match_and_normalization_rules_reproducible": bool(
            manual.get("normalization_rules_reviewed") and manual.get("match_confidence_rules_reviewed")
        ),
    }
    gate = {
        "evaluated_at_utc": utc_now(),
        "checks": checks,
        "proceed_to_full_census": all(checks.values()),
        "manual_review_file": str(manual_path),
        "preservation": preservation,
    }
    write_json(RESULTS / "validation_gate.json", gate)
    append_log("evaluate_gate", gate)
    print(json.dumps(gate, indent=2))
    if not gate["proceed_to_full_census"]:
        raise SystemExit(2)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("verify-sources")
    subparsers.add_parser("inventory")
    pilot_parser = subparsers.add_parser("select-pilot")
    pilot_parser.add_argument("--target", type=int, default=26)
    run_parser = subparsers.add_parser("run")
    run_parser.add_argument("label", choices=["pilot", "full"])
    subparsers.add_parser("gate")
    subparsers.add_parser("preservation-check")
    arguments = parser.parse_args()
    if arguments.command == "verify-sources":
        verify_sources()
    elif arguments.command == "inventory":
        inventory_archive()
    elif arguments.command == "select-pilot":
        select_pilot(arguments.target)
    elif arguments.command == "run":
        run_audit(arguments.label)
    elif arguments.command == "gate":
        evaluate_gate()
    elif arguments.command == "preservation-check":
        run_preservation_check()


if __name__ == "__main__":
    main()
