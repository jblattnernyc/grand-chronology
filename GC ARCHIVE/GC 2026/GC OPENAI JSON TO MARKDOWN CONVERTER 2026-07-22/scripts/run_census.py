#!/usr/bin/env python3
"""Run an in-memory compatibility census over the official OpenAI export."""

from __future__ import annotations

import csv
import hashlib
import json
import time
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

from converter_core import (
    DEFAULT_EXPORT_DIR,
    DEFAULT_EXPORT_ZIP,
    EXPECTED_EXPORT_ZIP_SHA256,
    VERSION,
    WORKSPACE_ROOT,
    active_branch,
    build_conversion,
    get_conversation_id,
    iter_conversations,
    sha256_file,
    utc_now,
    write_json,
    write_text,
)


CONTROL_IDS = {
    "6a5d0dd7-9a68-83ea-bf7b-c03aeffb1908": "Lexington positive control",
    "6a5fb132-a034-83ea-ba7e-5dd245f14940": "Bunker Hill positive control",
}


def require_workspace_path(path: Path) -> Path:
    resolved = path.resolve()
    if WORKSPACE_ROOT.resolve() not in resolved.parents:
        raise ValueError(f"Refusing census write outside workspace: {resolved}")
    return resolved


def write_csv(path: Path, rows: Iterable[dict[str, Any]], fields: list[str]) -> None:
    destination = require_workspace_path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def timestamp_iso(value: Any) -> str:
    if not isinstance(value, (int, float)):
        return ""
    try:
        return datetime.fromtimestamp(float(value), timezone.utc).isoformat().replace(
            "+00:00", "Z"
        )
    except (OverflowError, OSError, ValueError):
        return ""


def creation_year(value: Any) -> str:
    iso = timestamp_iso(value)
    return iso[:4] if iso else "UNKNOWN"


def model_family(slug: str) -> str:
    value = slug.lower()
    mappings = [
        ("gpt-5-6", "GPT-5.6"),
        ("gpt-5-5", "GPT-5.5"),
        ("gpt-5-4", "GPT-5.4"),
        ("gpt-5-2", "GPT-5.2"),
        ("gpt-5", "GPT-5"),
        ("gpt-4-1", "GPT-4.1"),
        ("gpt-4o", "GPT-4o"),
        ("gpt-4", "GPT-4"),
        ("o4", "o4"),
        ("o3", "o3"),
        ("o1", "o1"),
    ]
    for prefix, label in mappings:
        if prefix in value:
            return label
    return slug or "UNKNOWN"


def assistant_length_band(character_count: int) -> str:
    """Return a stable transcript-level assistant-response length band."""
    if character_count < 10_000:
        return "SHORT_UNDER_10K"
    if character_count < 50_000:
        return "MEDIUM_10K_TO_49K"
    if character_count < 200_000:
        return "LONG_50K_TO_199K"
    return "VERY_LONG_200K_PLUS"


def active_metadata_counts(
    conversation: dict[str, Any],
) -> tuple[Counter[str], Counter[str]]:
    content_types: Counter[str] = Counter()
    reference_types: Counter[str] = Counter()
    for _, node in active_branch(conversation):
        message = node.get("message") or {}
        if not isinstance(message, dict):
            continue
        content = message.get("content") or {}
        if isinstance(content, dict):
            content_types[str(content.get("content_type") or "NONE")] += 1
        metadata = message.get("metadata") or {}
        if not isinstance(metadata, dict):
            continue
        references = metadata.get("content_references") or []
        if isinstance(references, list):
            for reference in references:
                if isinstance(reference, dict):
                    reference_types[str(reference.get("type") or "NONE")] += 1
    return content_types, reference_types


def compact_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def failure_categories(manifest: dict[str, Any]) -> list[str]:
    failures: list[str] = []
    diagnostics = manifest["diagnostics"]
    validation = manifest["validation"]
    if diagnostics["no_visible_messages"]:
        failures.append("NO_VISIBLE_MESSAGES")
    if diagnostics["unsupported_visible_parts"]:
        failures.append("UNSUPPORTED_VISIBLE_CONTENT")
    if diagnostics.get("missing_asset_count", 0):
        failures.append("MISSING_VISIBLE_ASSET")
    if diagnostics.get("asset_validation_failure_count", 0) > diagnostics.get(
        "missing_asset_count", 0
    ):
        failures.append("ASSET_MEDIA_VALIDATION_FAILURE")
    if (
        manifest["citation_summary"]["unresolved_wrapper_count"]
        or manifest["citation_summary"].get("source_citation_without_url_count", 0)
        or validation["unresolved_internal_reference_count"]
        or validation["missing_expected_source_urls"]
    ):
        failures.append("UNRESOLVED_CITATION")
    if validation["content_fidelity"] != "EXACT":
        failures.append("ROUND_TRIP_DEFECT")
    return failures


def census_row(
    shard: Path,
    conversation: dict[str, Any],
    export_dir: Path = DEFAULT_EXPORT_DIR,
) -> tuple[dict[str, Any], str | None, dict[str, Any] | None]:
    conversation_id = get_conversation_id(conversation)
    base = {
        "conversation_id": conversation_id,
        "title": str(conversation.get("title") or ""),
        "source_shard": shard.name,
        "create_time": conversation.get("create_time"),
        "create_time_utc": timestamp_iso(conversation.get("create_time")),
        "creation_year": creation_year(conversation.get("create_time")),
        "update_time": conversation.get("update_time"),
        "default_model_slug": str(conversation.get("default_model_slug") or ""),
    }
    try:
        branch = active_branch(conversation)
        content_types, reference_types = active_metadata_counts(conversation)
        markdown, manifest = build_conversion(
            conversation,
            strict=False,
            asset_mode="package",
            export_dir=export_dir,
        )
        messages = manifest["message_inventory"]
        assets = [
            asset for message in messages for asset in message.get("assets", [])
        ]
        roles = [message["role"] for message in messages]
        user_source_characters = sum(
            int(message["source_characters"])
            for message in messages
            if message["role"] == "user"
        )
        assistant_source_characters = sum(
            int(message["source_characters"])
            for message in messages
            if message["role"] == "assistant"
        )
        consecutive_assistant = sum(
            roles[index - 1] == roles[index] == "assistant"
            for index in range(1, len(roles))
        )
        unsupported_signatures = Counter(
            (
                item["content_type"],
                item["part_type"],
                ",".join(item.get("keys") or []),
            )
            for item in manifest["diagnostics"]["unsupported_visible_parts"]
        )
        failures = failure_categories(manifest)
        strict_status = "PASS" if not failures else "REVIEW_REQUIRED"
        row = {
            **base,
            "model_family": model_family(
                str(conversation.get("default_model_slug") or "")
                or (manifest["visible_model_slugs"][0] if manifest["visible_model_slugs"] else "")
            ),
            "visible_model_slugs": manifest["visible_model_slugs"],
            "mapping_node_count": len(conversation.get("mapping") or {}),
            "active_branch_node_count": len(branch),
            "inactive_node_count": len(conversation.get("mapping") or {}) - len(branch),
            "visible_message_count": manifest["diagnostics"]["visible_message_count"],
            "user_message_count": sum(role == "user" for role in roles),
            "assistant_message_count": sum(role == "assistant" for role in roles),
            "user_source_character_count": user_source_characters,
            "assistant_source_character_count": assistant_source_characters,
            "assistant_length_band": assistant_length_band(
                assistant_source_characters
            ),
            "consecutive_assistant_transitions": consecutive_assistant,
            "escaped_role_marker_line_count": manifest["diagnostics"][
                "escaped_role_marker_line_count"
            ],
            "visible_content_types": dict(Counter(message["content_type"] for message in messages)),
            "active_content_types": dict(content_types),
            "content_reference_types": dict(reference_types),
            "unsupported_visible_part_count": len(
                manifest["diagnostics"]["unsupported_visible_parts"]
            ),
            "unsupported_visible_signatures": [
                {
                    "content_type": key[0],
                    "part_type": key[1],
                    "keys": key[2],
                    "count": count,
                }
                for key, count in sorted(unsupported_signatures.items())
            ],
            "excluded_reason_counts": manifest["diagnostics"]["excluded_reason_counts"],
            "visible_asset_count": manifest["asset_summary"]["visible_asset_count"],
            "resolved_asset_count": manifest["asset_summary"]["resolved_asset_count"],
            "missing_asset_count": manifest["asset_summary"]["missing_asset_count"],
            "asset_validation_failure_count": manifest["asset_summary"][
                "asset_validation_failure_count"
            ],
            "signature_validated_asset_count": manifest["asset_summary"][
                "signature_validated_asset_count"
            ],
            "asset_packaging_ready": manifest["asset_summary"]["packaging_ready"],
            "asset_quarantine_category_counts": manifest["asset_summary"][
                "quarantine_category_counts"
            ],
            "declared_asset_media_type_counts": dict(
                Counter(asset.get("declared_media_type") or "NONE" for asset in assets)
            ),
            "detected_asset_media_type_counts": dict(
                Counter(asset.get("detected_media_type") or "NONE" for asset in assets)
            ),
            "asset_signature_family_counts": dict(
                Counter(asset.get("signature_family") or "NONE" for asset in assets)
            ),
            "asset_signature_status_counts": dict(
                Counter(
                    asset.get("signature_validation_status") or "NONE"
                    for asset in assets
                )
            ),
            "citation_wrapper_count": manifest["citation_summary"]["wrapper_count"],
            "resolved_citation_wrapper_count": manifest["citation_summary"][
                "resolved_wrapper_count"
            ],
            "unresolved_citation_wrapper_count": manifest["citation_summary"][
                "unresolved_wrapper_count"
            ],
            "source_citation_without_url_count": manifest["citation_summary"][
                "source_citation_without_url_count"
            ],
            "raw_internal_reference_count": manifest["citation_summary"][
                "raw_internal_reference_count"
            ],
            "citation_quarantine_item_count": manifest["citation_summary"][
                "quarantine_item_count"
            ],
            "citation_quarantine_category_counts": manifest["citation_summary"][
                "quarantine_category_counts"
            ],
            "unresolved_internal_reference_count": manifest["validation"][
                "unresolved_internal_reference_count"
            ],
            "expected_inline_source_url_count": manifest["citation_summary"][
                "expected_inline_source_url_count"
            ],
            "all_primary_metadata_url_count": manifest["citation_summary"][
                "all_primary_metadata_url_count"
            ],
            "missing_expected_source_url_count": len(
                manifest["validation"]["missing_expected_source_urls"]
            ),
            "citation_profile": (
                "UNRESOLVED"
                if "UNRESOLVED_CITATION" in failures
                else "RESOLVED"
                if manifest["citation_summary"]["wrapper_count"]
                else "NO_INTERNAL_CITATION_WRAPPERS"
            ),
            "content_fidelity": manifest["validation"]["content_fidelity"],
            "citation_fidelity": manifest["validation"]["citation_fidelity"],
            "strict_status": strict_status,
            "strict_failure_categories": failures,
            "rendered_markdown_size_bytes": len(markdown.encode("utf-8")),
            "generated_markdown_sha256": hashlib.sha256(
                markdown.encode("utf-8")
            ).hexdigest(),
            "canonical_conversation_json_sha256": hashlib.sha256(
                compact_json(conversation).encode("utf-8")
            ).hexdigest(),
            "source_character_count": sum(
                int(message["source_characters"]) for message in messages
            ),
            "exception_type": "",
            "exception_message": "",
        }
        return row, markdown, manifest
    except Exception as exc:  # Preserve a complete census row for malformed records.
        row = {
            **base,
            "model_family": model_family(str(conversation.get("default_model_slug") or "")),
            "visible_model_slugs": [],
            "mapping_node_count": len(conversation.get("mapping") or {}),
            "active_branch_node_count": 0,
            "inactive_node_count": 0,
            "visible_message_count": 0,
            "user_message_count": 0,
            "assistant_message_count": 0,
            "user_source_character_count": 0,
            "assistant_source_character_count": 0,
            "assistant_length_band": "UNASSESSED",
            "consecutive_assistant_transitions": 0,
            "escaped_role_marker_line_count": 0,
            "visible_content_types": {},
            "active_content_types": {},
            "content_reference_types": {},
            "unsupported_visible_part_count": 0,
            "unsupported_visible_signatures": [],
            "excluded_reason_counts": {},
            "visible_asset_count": 0,
            "resolved_asset_count": 0,
            "missing_asset_count": 0,
            "asset_validation_failure_count": 0,
            "signature_validated_asset_count": 0,
            "asset_packaging_ready": False,
            "asset_quarantine_category_counts": {},
            "declared_asset_media_type_counts": {},
            "detected_asset_media_type_counts": {},
            "asset_signature_family_counts": {},
            "asset_signature_status_counts": {},
            "citation_wrapper_count": 0,
            "resolved_citation_wrapper_count": 0,
            "unresolved_citation_wrapper_count": 0,
            "source_citation_without_url_count": 0,
            "raw_internal_reference_count": 0,
            "citation_quarantine_item_count": 0,
            "citation_quarantine_category_counts": {},
            "unresolved_internal_reference_count": 0,
            "expected_inline_source_url_count": 0,
            "all_primary_metadata_url_count": 0,
            "missing_expected_source_url_count": 0,
            "citation_profile": "UNASSESSED",
            "content_fidelity": "UNASSESSED",
            "citation_fidelity": "UNASSESSED",
            "strict_status": "STRUCTURAL_ERROR",
            "strict_failure_categories": ["STRUCTURAL_ERROR"],
            "rendered_markdown_size_bytes": 0,
            "generated_markdown_sha256": "",
            "canonical_conversation_json_sha256": "",
            "source_character_count": 0,
            "exception_type": type(exc).__name__,
            "exception_message": str(exc),
        }
        return row, None, None


def breakdown(rows: list[dict[str, Any]], key: str) -> dict[str, Any]:
    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        groups[str(row.get(key) or "UNKNOWN")].append(row)
    answer = {}
    for value, group in sorted(groups.items()):
        passes = sum(row["strict_status"] == "PASS" for row in group)
        answer[value] = {
            "total": len(group),
            "pass": passes,
            "review_required": sum(
                row["strict_status"] == "REVIEW_REQUIRED" for row in group
            ),
            "structural_error": sum(
                row["strict_status"] == "STRUCTURAL_ERROR" for row in group
            ),
            "unresolved_citation": sum(
                "UNRESOLVED_CITATION" in row["strict_failure_categories"] for row in group
            ),
            "unsupported_visible_content": sum(
                "UNSUPPORTED_VISIBLE_CONTENT" in row["strict_failure_categories"]
                for row in group
            ),
            "missing_visible_asset": sum(
                "MISSING_VISIBLE_ASSET" in row["strict_failure_categories"]
                for row in group
            ),
            "asset_media_validation_failure": sum(
                "ASSET_MEDIA_VALIDATION_FAILURE"
                in row["strict_failure_categories"]
                for row in group
            ),
            "asset_packaging_ready": sum(
                row["visible_asset_count"] > 0
                and row["asset_packaging_ready"]
                for row in group
            ),
            "no_visible_messages": sum(
                "NO_VISIBLE_MESSAGES" in row["strict_failure_categories"] for row in group
            ),
            "compatibility_rate": round(passes / len(group), 6) if group else 0,
        }
    return answer


def aggregate_counters(
    rows: list[dict[str, Any]], field: str
) -> dict[str, int]:
    counter: Counter[str] = Counter()
    for row in rows:
        value = row.get(field) or {}
        if isinstance(value, dict):
            counter.update({str(key): int(count) for key, count in value.items()})
    return dict(sorted(counter.items()))


def choose_evidence(rows: list[dict[str, Any]]) -> dict[str, list[str]]:
    reasons: dict[str, list[str]] = defaultdict(list)

    def add(row: dict[str, Any] | None, reason: str) -> None:
        if row and row["conversation_id"]:
            reasons[row["conversation_id"]].append(reason)

    by_id = {row["conversation_id"]: row for row in rows}
    for conversation_id, reason in CONTROL_IDS.items():
        add(by_id.get(conversation_id), reason)
    passing = [row for row in rows if row["strict_status"] == "PASS"]
    add(
        max(passing, key=lambda row: row["citation_wrapper_count"], default=None),
        "Highest citation-wrapper count among passing conversations",
    )
    add(
        max(passing, key=lambda row: row["inactive_node_count"], default=None),
        "Highest inactive-node count among passing conversations",
    )
    add(
        max(
            passing,
            key=lambda row: row["consecutive_assistant_transitions"],
            default=None,
        ),
        "Highest consecutive-assistant count among passing conversations",
    )
    passing_with_assets = [
        row for row in passing if row.get("visible_asset_count", 0) > 0
    ]
    add(
        max(
            passing_with_assets,
            key=lambda row: row.get("visible_asset_count", 0),
            default=None,
        ),
        "Highest visible-asset count among package-ready conversations",
    )
    unresolved = [
        row
        for row in rows
        if "UNRESOLVED_CITATION" in row["strict_failure_categories"]
    ]
    add(
        max(unresolved, key=lambda row: row["unresolved_citation_wrapper_count"], default=None),
        "Highest unresolved citation-wrapper count",
    )
    unsupported = [
        row
        for row in rows
        if "UNSUPPORTED_VISIBLE_CONTENT" in row["strict_failure_categories"]
    ]
    add(
        max(unsupported, key=lambda row: row["unsupported_visible_part_count"], default=None),
        "Highest unsupported visible-part count",
    )
    missing_assets = [
        row
        for row in rows
        if "MISSING_VISIBLE_ASSET" in row["strict_failure_categories"]
    ]
    add(
        missing_assets[0] if missing_assets else None,
        "Visible asset missing from official export",
    )
    both = [
        row
        for row in rows
        if {"UNRESOLVED_CITATION", "MISSING_VISIBLE_ASSET"}.issubset(
            row["strict_failure_categories"]
        )
    ]
    add(both[0] if both else None, "Combined citation and missing-asset blocker")
    empty = [
        row for row in rows if "NO_VISIBLE_MESSAGES" in row["strict_failure_categories"]
    ]
    add(empty[0] if empty else None, "No-visible-message blocker")
    structural = [row for row in rows if row["strict_status"] == "STRUCTURAL_ERROR"]
    add(structural[0] if structural else None, "Structural-error blocker")
    return dict(reasons)


def write_evidence(
    reasons: dict[str, list[str]],
    conversations: dict[str, tuple[Path, dict[str, Any]]],
) -> list[dict[str, Any]]:
    evidence_root = WORKSPACE_ROOT / "staging/phase2_census_evidence"
    records: list[dict[str, Any]] = []
    for conversation_id, why in sorted(reasons.items()):
        shard, conversation = conversations[conversation_id]
        row, markdown, manifest = census_row(shard, conversation)
        record: dict[str, Any] = {
            "conversation_id": conversation_id,
            "title": row["title"],
            "selection_reasons": why,
            "strict_status": row["strict_status"],
            "strict_failure_categories": row["strict_failure_categories"],
            "source_shard": str(shard),
            "source_shard_sha256": sha256_file(shard),
            "authorized_for_gc_text_files": False,
        }
        if markdown is not None and manifest is not None:
            markdown_path = evidence_root / f"{conversation_id}.md"
            manifest_path = evidence_root / f"{conversation_id}.manifest.json"
            assets_materialized = not manifest["asset_summary"]["visible_asset_count"]
            if assets_materialized:
                write_text(markdown_path, markdown)
            manifest.update(
                {
                    "census_evidence_selection_reasons": why,
                    "census_strict_status": row["strict_status"],
                    "census_strict_failure_categories": row[
                        "strict_failure_categories"
                    ],
                    "source_shard": str(shard),
                    "source_shard_sha256": record["source_shard_sha256"],
                    "output_markdown_path": (
                        str(markdown_path.resolve()) if assets_materialized else ""
                    ),
                    "output_markdown_sha256": (
                        sha256_file(markdown_path) if assets_materialized else ""
                    ),
                    "assets_materialized": assets_materialized,
                    "derivative_omitted_reason": (
                        ""
                        if assets_materialized
                        else "ASSET_SIDECAR_NOT_MATERIALIZED_BY_CENSUS"
                    ),
                    "authorized_for_gc_text_files": False,
                }
            )
            write_json(manifest_path, manifest)
            record.update(
                {
                    "markdown_path": (
                        str(markdown_path.resolve()) if assets_materialized else ""
                    ),
                    "markdown_sha256": (
                        sha256_file(markdown_path) if assets_materialized else ""
                    ),
                    "manifest_path": str(manifest_path.resolve()),
                    "assets_materialized": assets_materialized,
                }
            )
        else:
            record.update(
                {
                    "markdown_path": "",
                    "markdown_sha256": "",
                    "manifest_path": "",
                    "exception_type": row["exception_type"],
                    "exception_message": row["exception_message"],
                }
            )
        records.append(record)
    write_json(WORKSPACE_ROOT / "results/census_evidence_manifest.json", records)
    return records


def main() -> int:
    run_started_at_utc = utc_now()
    started = time.perf_counter()
    zip_hash_before = sha256_file(DEFAULT_EXPORT_ZIP)
    shard_paths = sorted(DEFAULT_EXPORT_DIR.glob("conversations-*.json"))
    shard_hashes_before = {path.name: sha256_file(path) for path in shard_paths}
    rows: list[dict[str, Any]] = []
    ids: list[str] = []
    for index, (shard, conversation) in enumerate(
        iter_conversations(DEFAULT_EXPORT_DIR), start=1
    ):
        row, _, _ = census_row(shard, conversation)
        rows.append(row)
        ids.append(row["conversation_id"])
        if index % 250 == 0:
            print(f"processed={index}", flush=True)

    evidence_reasons = choose_evidence(rows)
    wanted = set(evidence_reasons)
    evidence_conversations: dict[str, tuple[Path, dict[str, Any]]] = {}
    for shard, conversation in iter_conversations(DEFAULT_EXPORT_DIR):
        conversation_id = get_conversation_id(conversation)
        if conversation_id in wanted:
            evidence_conversations[conversation_id] = (shard, conversation)
    evidence = write_evidence(evidence_reasons, evidence_conversations)

    shard_hashes_after = {path.name: sha256_file(path) for path in shard_paths}
    zip_hash_after = sha256_file(DEFAULT_EXPORT_ZIP)
    elapsed = time.perf_counter() - started
    failure_combinations = Counter(
        "+".join(row["strict_failure_categories"]) or "PASS" for row in rows
    )
    unsupported_signatures: Counter[str] = Counter()
    for row in rows:
        for signature in row["unsupported_visible_signatures"]:
            key = (
                f"{signature['content_type']}|{signature['part_type']}|"
                f"{signature['keys']}"
            )
            unsupported_signatures[key] += int(signature["count"])

    passes = sum(row["strict_status"] == "PASS" for row in rows)
    summary = {
        "run_started_at_utc": run_started_at_utc,
        "converter_version": VERSION,
        "elapsed_seconds": round(elapsed, 3),
        "conversations_examined": len(rows),
        "unique_conversation_ids": len(set(ids)),
        "blank_conversation_ids": sum(not value for value in ids),
        "duplicate_conversation_ids": sorted(
            value for value, count in Counter(ids).items() if value and count > 1
        ),
        "strict_pass": passes,
        "strict_review_required": sum(
            row["strict_status"] == "REVIEW_REQUIRED" for row in rows
        ),
        "structural_error": sum(
            row["strict_status"] == "STRUCTURAL_ERROR" for row in rows
        ),
        "strict_compatibility_rate": round(passes / len(rows), 6) if rows else 0,
        "exact_content_round_trip": sum(
            row["content_fidelity"] == "EXACT" for row in rows
        ),
        "citation_preserved": sum(
            row["citation_fidelity"] == "PRESERVED" for row in rows
        ),
        "unresolved_citation_conversations": sum(
            "UNRESOLVED_CITATION" in row["strict_failure_categories"] for row in rows
        ),
        "unresolved_citation_wrappers": sum(
            row["unresolved_citation_wrapper_count"] for row in rows
        ),
        "source_citations_without_usable_urls": sum(
            row["source_citation_without_url_count"] for row in rows
        ),
        "unresolved_internal_references": sum(
            row["unresolved_internal_reference_count"] for row in rows
        ),
        "unsupported_visible_content_conversations": sum(
            "UNSUPPORTED_VISIBLE_CONTENT" in row["strict_failure_categories"]
            for row in rows
        ),
        "unsupported_visible_parts": sum(
            row["unsupported_visible_part_count"] for row in rows
        ),
        "conversations_with_visible_assets": sum(
            row["visible_asset_count"] > 0 for row in rows
        ),
        "asset_packaging_ready_conversations": sum(
            row["visible_asset_count"] > 0 and row["asset_packaging_ready"]
            for row in rows
        ),
        "missing_visible_asset_conversations": sum(
            "MISSING_VISIBLE_ASSET" in row["strict_failure_categories"]
            for row in rows
        ),
        "visible_asset_instances": sum(row["visible_asset_count"] for row in rows),
        "resolved_asset_instances": sum(row["resolved_asset_count"] for row in rows),
        "missing_asset_instances": sum(row["missing_asset_count"] for row in rows),
        "asset_validation_failure_instances": sum(
            row["asset_validation_failure_count"] for row in rows
        ),
        "signature_validated_asset_instances": sum(
            row["signature_validated_asset_count"] for row in rows
        ),
        "declared_asset_media_type_counts": aggregate_counters(
            rows, "declared_asset_media_type_counts"
        ),
        "detected_asset_media_type_counts": aggregate_counters(
            rows, "detected_asset_media_type_counts"
        ),
        "asset_signature_family_counts": aggregate_counters(
            rows, "asset_signature_family_counts"
        ),
        "asset_signature_status_counts": aggregate_counters(
            rows, "asset_signature_status_counts"
        ),
        "citation_quarantine_items": sum(
            row["citation_quarantine_item_count"] for row in rows
        ),
        "citation_quarantine_category_counts": aggregate_counters(
            rows, "citation_quarantine_category_counts"
        ),
        "declared_asset_media_type_counts": aggregate_counters(
            rows, "declared_asset_media_type_counts"
        ),
        "detected_asset_media_type_counts": aggregate_counters(
            rows, "detected_asset_media_type_counts"
        ),
        "asset_signature_family_counts": aggregate_counters(
            rows, "asset_signature_family_counts"
        ),
        "asset_signature_status_counts": aggregate_counters(
            rows, "asset_signature_status_counts"
        ),
        "no_visible_message_conversations": sum(
            "NO_VISIBLE_MESSAGES" in row["strict_failure_categories"] for row in rows
        ),
        "conversations_with_inactive_nodes": sum(
            row["inactive_node_count"] > 0 for row in rows
        ),
        "total_inactive_nodes": sum(row["inactive_node_count"] for row in rows),
        "conversations_with_consecutive_assistant_messages": sum(
            row["consecutive_assistant_transitions"] > 0 for row in rows
        ),
        "total_consecutive_assistant_transitions": sum(
            row["consecutive_assistant_transitions"] for row in rows
        ),
        "conversations_with_escaped_role_marker_lines": sum(
            row["escaped_role_marker_line_count"] > 0 for row in rows
        ),
        "total_escaped_role_marker_lines": sum(
            row["escaped_role_marker_line_count"] for row in rows
        ),
        "total_visible_messages": sum(row["visible_message_count"] for row in rows),
        "total_rendered_markdown_size_bytes_in_memory": sum(
            row["rendered_markdown_size_bytes"] for row in rows
        ),
        "representative_derivatives_written": sum(
            bool(record["markdown_path"]) for record in evidence
        ),
        "representative_manifests_written": sum(
            bool(record["manifest_path"]) for record in evidence
        ),
        "failure_combinations": dict(sorted(failure_combinations.items())),
        "unsupported_signature_counts": dict(sorted(unsupported_signatures.items())),
        "source": {
            "export_directory": str(DEFAULT_EXPORT_DIR),
            "source_zip": str(DEFAULT_EXPORT_ZIP),
            "expected_zip_sha256": EXPECTED_EXPORT_ZIP_SHA256,
            "zip_sha256_before": zip_hash_before,
            "zip_sha256_after": zip_hash_after,
            "zip_checksum_matches_expected": zip_hash_before
            == EXPECTED_EXPORT_ZIP_SHA256,
            "zip_unchanged": zip_hash_before == zip_hash_after,
            "shard_count": len(shard_paths),
            "shard_hashes_before": shard_hashes_before,
            "shard_hashes_after": shard_hashes_after,
            "all_shards_unchanged": shard_hashes_before == shard_hashes_after,
        },
        "authorized_for_gc_text_files": False,
    }
    breakdowns = {
        "by_model_family": breakdown(rows, "model_family"),
        "by_default_model_slug": breakdown(rows, "default_model_slug"),
        "by_creation_year": breakdown(rows, "creation_year"),
        "by_assistant_length_band": breakdown(rows, "assistant_length_band"),
        "by_citation_profile": breakdown(rows, "citation_profile"),
        "by_source_shard": breakdown(rows, "source_shard"),
        "active_content_type_counts": aggregate_counters(rows, "active_content_types"),
        "visible_content_type_counts": aggregate_counters(rows, "visible_content_types"),
        "content_reference_type_counts": aggregate_counters(
            rows, "content_reference_types"
        ),
        "citation_quarantine_category_counts": aggregate_counters(
            rows, "citation_quarantine_category_counts"
        ),
        "asset_quarantine_category_counts": aggregate_counters(
            rows, "asset_quarantine_category_counts"
        ),
    }

    json_rows = []
    for row in rows:
        json_rows.append(row)
    failures = [row for row in rows if row["strict_status"] != "PASS"]
    write_json(WORKSPACE_ROOT / "results/census_summary.json", summary)
    write_json(WORKSPACE_ROOT / "results/census_breakdowns.json", breakdowns)
    write_json(WORKSPACE_ROOT / "results/census_results.json", json_rows)
    write_json(WORKSPACE_ROOT / "results/census_failures.json", failures)

    csv_fields = [
        "conversation_id",
        "title",
        "source_shard",
        "create_time_utc",
        "creation_year",
        "default_model_slug",
        "model_family",
        "visible_model_slugs",
        "mapping_node_count",
        "active_branch_node_count",
        "inactive_node_count",
        "visible_message_count",
        "user_message_count",
        "assistant_message_count",
        "user_source_character_count",
        "assistant_source_character_count",
        "assistant_length_band",
        "consecutive_assistant_transitions",
        "escaped_role_marker_line_count",
        "visible_content_types",
        "active_content_types",
        "content_reference_types",
        "unsupported_visible_part_count",
        "unsupported_visible_signatures",
        "visible_asset_count",
        "resolved_asset_count",
        "missing_asset_count",
        "asset_validation_failure_count",
        "signature_validated_asset_count",
        "asset_packaging_ready",
        "asset_quarantine_category_counts",
        "declared_asset_media_type_counts",
        "detected_asset_media_type_counts",
        "asset_signature_family_counts",
        "asset_signature_status_counts",
        "citation_wrapper_count",
        "resolved_citation_wrapper_count",
        "unresolved_citation_wrapper_count",
        "source_citation_without_url_count",
        "raw_internal_reference_count",
        "citation_quarantine_item_count",
        "citation_quarantine_category_counts",
        "unresolved_internal_reference_count",
        "expected_inline_source_url_count",
        "all_primary_metadata_url_count",
        "missing_expected_source_url_count",
        "citation_profile",
        "content_fidelity",
        "citation_fidelity",
        "strict_status",
        "strict_failure_categories",
        "rendered_markdown_size_bytes",
        "generated_markdown_sha256",
        "canonical_conversation_json_sha256",
        "source_character_count",
        "exception_type",
        "exception_message",
    ]
    csv_rows = [
        {
            **row,
            "visible_model_slugs": compact_json(row["visible_model_slugs"]),
            "visible_content_types": compact_json(row["visible_content_types"]),
            "active_content_types": compact_json(row["active_content_types"]),
            "content_reference_types": compact_json(row["content_reference_types"]),
            "unsupported_visible_signatures": compact_json(
                row["unsupported_visible_signatures"]
            ),
            "asset_quarantine_category_counts": compact_json(
                row["asset_quarantine_category_counts"]
            ),
            "citation_quarantine_category_counts": compact_json(
                row["citation_quarantine_category_counts"]
            ),
            "strict_failure_categories": compact_json(
                row["strict_failure_categories"]
            ),
        }
        for row in rows
    ]
    failure_csv_rows = [row for row in csv_rows if row["strict_status"] != "PASS"]
    write_csv(WORKSPACE_ROOT / "results/census_results.csv", csv_rows, csv_fields)
    write_csv(
        WORKSPACE_ROOT / "results/census_failures.csv",
        failure_csv_rows,
        csv_fields,
    )
    write_json(
        WORKSPACE_ROOT / "logs/census_run.json",
        {
            "completed_at_utc": utc_now(),
            "summary_path": str(WORKSPACE_ROOT / "results/census_summary.json"),
            "results_path": str(WORKSPACE_ROOT / "results/census_results.json"),
            "evidence_manifest_path": str(
                WORKSPACE_ROOT / "results/census_evidence_manifest.json"
            ),
            "elapsed_seconds": summary["elapsed_seconds"],
        },
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
