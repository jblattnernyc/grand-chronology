#!/usr/bin/env python3
"""Inventory active-branch image asset pointers without copying source assets."""

from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path
from typing import Any

from converter_core import (
    DEFAULT_EXPORT_DIR,
    WORKSPACE_ROOT,
    active_branch,
    get_conversation_id,
    iter_conversations,
    load_asset_catalog,
    resolve_asset_part,
    utc_now,
    write_json,
)


def main() -> int:
    output_json = WORKSPACE_ROOT / "results/asset_pointer_inventory.json"
    output_csv = WORKSPACE_ROOT / "results/asset_pointer_inventory.csv"
    catalog = load_asset_catalog(DEFAULT_EXPORT_DIR)
    source_files = catalog["source_files"]
    rows: list[dict[str, Any]] = []

    for shard, conversation in iter_conversations(DEFAULT_EXPORT_DIR):
        for node_id, node in active_branch(conversation):
            message = node.get("message") or {}
            if not isinstance(message, dict):
                continue
            role = str((message.get("author") or {}).get("role") or "")
            if role not in {"user", "assistant"}:
                continue
            content = message.get("content") or {}
            if not isinstance(content, dict):
                continue
            parts = content.get("parts") or []
            if not isinstance(parts, list):
                continue
            for part_index, part in enumerate(parts):
                if not isinstance(part, dict):
                    continue
                if part.get("content_type") != "image_asset_pointer":
                    continue
                pointer = str(part.get("asset_pointer") or "")
                asset = resolve_asset_part(part, len(rows) + 1, catalog)
                rows.append(
                    {
                        "conversation_id": get_conversation_id(conversation),
                        "title": str(conversation.get("title") or ""),
                        "source_shard": shard.name,
                        "node_id": node_id,
                        "role": role,
                        "part_index": part_index,
                        **asset,
                    }
                )

    unique_pointers = {row["asset_pointer"] for row in rows}
    unique_files = {row["resolved_export_filename"] for row in rows if row["resolved_export_filename"]}
    summary = {
        "generated_at_utc": utc_now(),
        "active_visible_image_pointer_instances": len(rows),
        "unique_asset_pointers": len(unique_pointers),
        "resolved_pointer_instances": sum(row["source_exists"] for row in rows),
        "unresolved_pointer_instances": sum(not row["source_exists"] for row in rows),
        "signature_validated_instances": sum(
            row["signature_validation_status"] == "MATCH" for row in rows
        ),
        "asset_validation_failure_instances": sum(
            bool(row["quarantine_category"]) for row in rows
        ),
        "unique_resolved_export_files": len(unique_files),
        "pointer_scheme_counts": dict(
            sorted(Counter(row["pointer_scheme"] for row in rows).items())
        ),
        "instances_with_original_filename": sum(
            bool(row["original_filename"]) for row in rows
        ),
        "instances_without_original_filename": sum(
            not row["original_filename"] for row in rows
        ),
        "declared_media_type_counts": dict(
            sorted(Counter(row["declared_media_type"] or "NONE" for row in rows).items())
        ),
        "detected_media_type_counts": dict(
            sorted(Counter(row["detected_media_type"] or "NONE" for row in rows).items())
        ),
        "signature_family_counts": dict(
            sorted(Counter(row["signature_family"] or "NONE" for row in rows).items())
        ),
        "signature_status_counts": dict(
            sorted(
                Counter(row["signature_validation_status"] for row in rows).items()
            )
        ),
        "quarantine_category_counts": dict(
            sorted(
                Counter(
                    row["quarantine_category"]
                    for row in rows
                    if row["quarantine_category"]
                ).items()
            )
        ),
        "total_referenced_asset_bytes_unique": sum(
            source_files[filename].stat().st_size for filename in unique_files
        ),
        "source_export_directory": str(DEFAULT_EXPORT_DIR),
        "source_files_copied": 0,
        "authorized_for_gc_text_files": False,
    }
    write_json(output_json, {"summary": summary, "rows": rows})
    output_csv.parent.mkdir(parents=True, exist_ok=True)
    with output_csv.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=list(rows[0]) if rows else [],
        )
        if rows:
            writer.writeheader()
            writer.writerows(rows)
    write_json(WORKSPACE_ROOT / "results/asset_pointer_summary.json", summary)
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
