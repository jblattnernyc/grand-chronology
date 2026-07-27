#!/usr/bin/env python3
"""Run a full converter regression across the July 6 and July 21 exports."""

from __future__ import annotations

import csv
import json
import time
import zipfile
from collections import Counter
from pathlib import Path
from typing import Any

from converter_core import (
    DEFAULT_EXPORT_DIR,
    DEFAULT_EXPORT_ZIP,
    EXPECTED_EXPORT_ZIP_SHA256,
    VERSION,
    WORKSPACE_ROOT,
    conversation_shards,
    get_conversation_id,
    iter_conversations,
    sha256_file,
    utc_now,
    write_json,
)
from run_census import census_row, compact_json, write_csv


PRIOR_EXPORT_DIR = Path(
    "/Users/john-blattner/Documents/AI/OPENAI/CHATGPT/"
    "47b972e93ddd3f83555f69b70393662283bc3bbe42bc3f06fc3a84f6ad0c110a-"
    "2026-07-06-14-53-30-0520ecb14eec4c2f8d92bd088c67c15b"
)
PRIOR_EXPORT_ZIP = Path(str(PRIOR_EXPORT_DIR) + ".zip")
EXPECTED_PRIOR_ZIP_SHA256 = (
    "db35d5ccb3821af324f2a002e2b64d753af950b2e3263c5a6c534d144dc00d0d"
)


def schema_profile(export_dir: Path) -> dict[str, Any]:
    top_level_keys: Counter[str] = Counter()
    node_keys: Counter[str] = Counter()
    message_keys: Counter[str] = Counter()
    content_keys: Counter[str] = Counter()
    content_types: Counter[str] = Counter()
    part_shapes: Counter[str] = Counter()
    reference_types: Counter[str] = Counter()
    conversations = 0
    mapping_nodes = 0
    messages = 0
    for _, conversation in iter_conversations(export_dir):
        conversations += 1
        top_level_keys.update(map(str, conversation.keys()))
        mapping = conversation.get("mapping") or {}
        if not isinstance(mapping, dict):
            continue
        for node in mapping.values():
            if not isinstance(node, dict):
                continue
            mapping_nodes += 1
            node_keys.update(map(str, node.keys()))
            message = node.get("message")
            if not isinstance(message, dict):
                continue
            messages += 1
            message_keys.update(map(str, message.keys()))
            content = message.get("content")
            if isinstance(content, dict):
                content_keys.update(map(str, content.keys()))
                content_types[str(content.get("content_type") or "NONE")] += 1
                parts = content.get("parts")
                if isinstance(parts, list):
                    for part in parts:
                        if isinstance(part, str):
                            part_shapes["str"] += 1
                        elif isinstance(part, dict):
                            part_shapes[
                                "dict:"
                                + str(part.get("content_type") or "NONE")
                            ] += 1
                        else:
                            part_shapes[type(part).__name__] += 1
            metadata = message.get("metadata")
            if isinstance(metadata, dict):
                references = metadata.get("content_references")
                if isinstance(references, list):
                    for reference in references:
                        if isinstance(reference, dict):
                            reference_types[
                                str(reference.get("type") or "NONE")
                            ] += 1
    return {
        "conversations": conversations,
        "mapping_nodes": mapping_nodes,
        "messages": messages,
        "top_level_key_presence_counts": dict(sorted(top_level_keys.items())),
        "node_key_presence_counts": dict(sorted(node_keys.items())),
        "message_key_presence_counts": dict(sorted(message_keys.items())),
        "content_key_presence_counts": dict(sorted(content_keys.items())),
        "content_type_counts": dict(sorted(content_types.items())),
        "part_shape_counts": dict(sorted(part_shapes.items())),
        "content_reference_type_counts": dict(sorted(reference_types.items())),
    }


def key_diff(prior: dict[str, Any], current: dict[str, Any]) -> dict[str, Any]:
    dimensions = [
        "top_level_key_presence_counts",
        "node_key_presence_counts",
        "message_key_presence_counts",
        "content_key_presence_counts",
        "content_type_counts",
        "part_shape_counts",
        "content_reference_type_counts",
    ]
    result = {}
    for dimension in dimensions:
        before = set(prior[dimension])
        after = set(current[dimension])
        result[dimension] = {
            "added_in_july21": sorted(after - before),
            "absent_from_july21": sorted(before - after),
            "shared": len(before & after),
        }
    return result


def summarize(rows: list[dict[str, Any]]) -> dict[str, Any]:
    failures = Counter(
        "+".join(row["strict_failure_categories"]) or "PASS" for row in rows
    )
    return {
        "conversations": len(rows),
        "unique_ids": len({row["conversation_id"] for row in rows}),
        "strict_pass": sum(row["strict_status"] == "PASS" for row in rows),
        "review_required": sum(
            row["strict_status"] == "REVIEW_REQUIRED" for row in rows
        ),
        "structural_errors": sum(
            row["strict_status"] == "STRUCTURAL_ERROR" for row in rows
        ),
        "exact_content_round_trips": sum(
            row["content_fidelity"] == "EXACT" for row in rows
        ),
        "citation_quarantine_conversations": sum(
            "UNRESOLVED_CITATION" in row["strict_failure_categories"]
            for row in rows
        ),
        "missing_asset_conversations": sum(
            "MISSING_VISIBLE_ASSET" in row["strict_failure_categories"]
            for row in rows
        ),
        "asset_media_validation_failure_conversations": sum(
            "ASSET_MEDIA_VALIDATION_FAILURE" in row["strict_failure_categories"]
            for row in rows
        ),
        "visible_asset_instances": sum(row["visible_asset_count"] for row in rows),
        "signature_validated_asset_instances": sum(
            row["signature_validated_asset_count"] for row in rows
        ),
        "missing_asset_instances": sum(row["missing_asset_count"] for row in rows),
        "failure_combinations": dict(sorted(failures.items())),
    }


def source_record(
    label: str, export_dir: Path, source_zip: Path, expected_zip_sha256: str
) -> dict[str, Any]:
    shards = conversation_shards(export_dir)
    zip_hash = sha256_file(source_zip)
    with zipfile.ZipFile(source_zip) as archive:
        bad_member = archive.testzip()
    return {
        "label": label,
        "export_directory": str(export_dir),
        "source_zip": str(source_zip),
        "source_zip_size_bytes": source_zip.stat().st_size,
        "expected_zip_sha256": expected_zip_sha256,
        "actual_zip_sha256": zip_hash,
        "checksum_match": zip_hash == expected_zip_sha256,
        "zip_integrity_pass": bad_member is None,
        "zip_first_bad_member": bad_member or "",
        "conversation_shards": len(shards),
        "shard_hashes": {path.name: sha256_file(path) for path in shards},
    }


def write_checksum_inventory(sources: list[dict[str, Any]]) -> None:
    destination = WORKSPACE_ROOT / "results/phase3_source_checksums.csv"
    rows: list[dict[str, Any]] = []
    for source in sources:
        export_dir = Path(source["export_directory"])
        source_zip = Path(source["source_zip"])
        rows.append(
            {
                "export_label": source["label"],
                "relative_path": "SOURCE_ZIP",
                "size_bytes": source_zip.stat().st_size,
                "sha256": source["actual_zip_sha256"],
            }
        )
        for path in sorted(export_dir.rglob("*")):
            if path.is_file():
                rows.append(
                    {
                        "export_label": source["label"],
                        "relative_path": str(path.relative_to(export_dir)),
                        "size_bytes": path.stat().st_size,
                        "sha256": sha256_file(path),
                    }
                )
    with destination.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["export_label", "relative_path", "size_bytes", "sha256"],
        )
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    started = time.perf_counter()
    run_at = utc_now()
    current_rows = json.loads(
        (WORKSPACE_ROOT / "results/census_results.json").read_text(encoding="utf-8")
    )
    if not current_rows or current_rows[0].get("generated_markdown_sha256") is None:
        raise RuntimeError("Run the Phase 3 July 21 census before cross-export validation")

    prior_zip_before = sha256_file(PRIOR_EXPORT_ZIP)
    prior_shards = conversation_shards(PRIOR_EXPORT_DIR)
    prior_shards_before = {path.name: sha256_file(path) for path in prior_shards}
    prior_rows: list[dict[str, Any]] = []
    for index, (shard, conversation) in enumerate(
        iter_conversations(PRIOR_EXPORT_DIR), start=1
    ):
        row, _, _ = census_row(shard, conversation, PRIOR_EXPORT_DIR)
        prior_rows.append(row)
        if index % 250 == 0:
            print(f"prior_processed={index}", flush=True)

    current_by_id = {row["conversation_id"]: row for row in current_rows}
    prior_by_id = {row["conversation_id"]: row for row in prior_rows}
    shared_ids = sorted(set(prior_by_id) & set(current_by_id))
    comparisons: list[dict[str, Any]] = []
    for conversation_id in shared_ids:
        before = prior_by_id[conversation_id]
        after = current_by_id[conversation_id]
        raw_same = (
            before["canonical_conversation_json_sha256"]
            == after["canonical_conversation_json_sha256"]
        )
        markdown_same = (
            before["generated_markdown_sha256"]
            == after["generated_markdown_sha256"]
        )
        status_same = before["strict_status"] == after["strict_status"]
        category_same = (
            before["strict_failure_categories"]
            == after["strict_failure_categories"]
        )
        if raw_same and markdown_same and status_same and category_same:
            classification = "UNCHANGED_SOURCE_AND_CONVERSION"
        elif markdown_same and status_same and category_same:
            classification = "SOURCE_METADATA_CHANGED_CONVERSION_STABLE"
        elif status_same and category_same:
            classification = "VISIBLE_CONVERSION_CHANGED_CLASSIFICATION_STABLE"
        else:
            classification = "CONVERSION_CLASSIFICATION_CHANGED"
        comparisons.append(
            {
                "conversation_id": conversation_id,
                "title_july6": before["title"],
                "title_july21": after["title"],
                "comparison_classification": classification,
                "canonical_conversation_json_identical": raw_same,
                "generated_markdown_identical": markdown_same,
                "strict_status_identical": status_same,
                "failure_categories_identical": category_same,
                "strict_status_july6": before["strict_status"],
                "strict_status_july21": after["strict_status"],
                "failure_categories_july6": before["strict_failure_categories"],
                "failure_categories_july21": after["strict_failure_categories"],
                "visible_messages_july6": before["visible_message_count"],
                "visible_messages_july21": after["visible_message_count"],
                "visible_assets_july6": before["visible_asset_count"],
                "visible_assets_july21": after["visible_asset_count"],
                "markdown_sha256_july6": before["generated_markdown_sha256"],
                "markdown_sha256_july21": after["generated_markdown_sha256"],
            }
        )

    prior_schema = schema_profile(PRIOR_EXPORT_DIR)
    current_schema = schema_profile(DEFAULT_EXPORT_DIR)
    sources = [
        source_record(
            "JULY_6", PRIOR_EXPORT_DIR, PRIOR_EXPORT_ZIP, EXPECTED_PRIOR_ZIP_SHA256
        ),
        source_record(
            "JULY_21",
            DEFAULT_EXPORT_DIR,
            DEFAULT_EXPORT_ZIP,
            EXPECTED_EXPORT_ZIP_SHA256,
        ),
    ]
    prior_zip_after = sha256_file(PRIOR_EXPORT_ZIP)
    prior_shards_after = {path.name: sha256_file(path) for path in prior_shards}
    comparison_counts = Counter(
        row["comparison_classification"] for row in comparisons
    )
    summary = {
        "run_at_utc": run_at,
        "converter_version": VERSION,
        "elapsed_seconds": round(time.perf_counter() - started, 3),
        "july6": summarize(prior_rows),
        "july21": summarize(current_rows),
        "id_retention": {
            "july6_ids": len(prior_by_id),
            "july21_ids": len(current_by_id),
            "shared_ids": len(shared_ids),
            "july6_ids_absent_from_july21": sorted(set(prior_by_id) - set(current_by_id)),
            "july21_additional_ids": sorted(set(current_by_id) - set(prior_by_id)),
        },
        "retained_conversation_comparison_counts": dict(
            sorted(comparison_counts.items())
        ),
        "unchanged_source_conversion_determinism_pass": all(
            not row["canonical_conversation_json_identical"]
            or row["generated_markdown_identical"]
            for row in comparisons
        ),
        "classification_regressions": sum(
            not row["strict_status_identical"]
            or not row["failure_categories_identical"]
            for row in comparisons
        ),
        "schema_key_diff": key_diff(prior_schema, current_schema),
        "source_packages": sources,
        "prior_source_unchanged_during_run": prior_zip_before == prior_zip_after
        and prior_shards_before == prior_shards_after,
        "authorized_for_gc_text_files": False,
    }

    write_json(WORKSPACE_ROOT / "results/phase3_july6_census_results.json", prior_rows)
    write_csv(
        WORKSPACE_ROOT / "results/phase3_july6_census_results.csv",
        prior_rows,
        sorted({key for row in prior_rows for key in row}),
    )
    write_json(WORKSPACE_ROOT / "results/phase3_cross_export_comparison.json", comparisons)
    write_csv(
        WORKSPACE_ROOT / "results/phase3_cross_export_comparison.csv",
        comparisons,
        list(comparisons[0]) if comparisons else [],
    )
    write_json(WORKSPACE_ROOT / "results/phase3_schema_july6.json", prior_schema)
    write_json(WORKSPACE_ROOT / "results/phase3_schema_july21.json", current_schema)
    write_json(WORKSPACE_ROOT / "results/phase3_cross_export_summary.json", summary)
    write_checksum_inventory(sources)
    print(json.dumps(summary, indent=2))

    passed = (
        sources[0]["checksum_match"]
        and sources[0]["zip_integrity_pass"]
        and sources[1]["checksum_match"]
        and sources[1]["zip_integrity_pass"]
        and not summary["id_retention"]["july6_ids_absent_from_july21"]
        and summary["unchanged_source_conversion_determinism_pass"]
        and summary["july6"]["structural_errors"] == 0
        and summary["july21"]["structural_errors"] == 0
        and summary["july6"]["asset_media_validation_failure_conversations"] == 0
        and summary["july21"]["asset_media_validation_failure_conversations"] == 0
    )
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
