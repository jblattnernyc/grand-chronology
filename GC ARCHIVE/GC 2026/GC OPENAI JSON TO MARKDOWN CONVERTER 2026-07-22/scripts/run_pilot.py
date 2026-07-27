#!/usr/bin/env python3
"""Run the representative converter pilot and preserve staged evidence."""

from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

from converter_core import (
    DEFAULT_EXPORT_DIR,
    DEFAULT_EXPORT_ZIP,
    EXPECTED_EXPORT_ZIP_SHA256,
    WORKSPACE_ROOT,
    active_branch,
    build_conversion,
    find_conversation,
    sha256_file,
    utc_now,
    write_json,
    write_text,
)


CONTROL_EVIDENCE = {
    "6a5d0dd7-9a68-83ea-bf7b-c03aeffb1908": {
        "superpower_markdown": Path(
            "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/"
            "SUPERPOWER CHATGPT TEMPORARY STAGING/2026-07-22-conversations/"
            "2026-7-19 13-48-28-Battles_of_Lexington_and_Concord.md"
        ),
        "recovered_phrase": (
            "Ray Raphael published *The First American Revolution: Before Lexington and Concord* in 2002"
        ),
    },
    "6a5fb132-a034-83ea-ba7e-5dd245f14940": {
        "superpower_markdown": Path(
            "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/"
            "SUPERPOWER CHATGPT TEMPORARY STAGING/2026-07-22-conversations (1)/"
            "2026-7-21 13-49-43-Battle_of_Bunker_Hill.md"
        ),
        "recovered_phrase": "British regulars then launched repeated frontal assaults uphill",
    },
}


def write_csv(path: Path, rows: list[dict]) -> None:
    path = path.resolve()
    if WORKSPACE_ROOT.resolve() not in path.parents:
        raise ValueError(f"Refusing CSV write outside workspace: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = list(rows[0]) if rows else []
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    sample = json.loads((WORKSPACE_ROOT / "pilot_sample.json").read_text(encoding="utf-8"))
    pilot_root = WORKSPACE_ROOT / "staging/pilot"
    result_root = WORKSPACE_ROOT / "results"
    zip_hash_before = sha256_file(DEFAULT_EXPORT_ZIP)
    rows: list[dict] = []
    manifests: list[dict] = []
    for entry in sample:
        conversation_id = entry["conversation_id"]
        shard, conversation = find_conversation(DEFAULT_EXPORT_DIR, conversation_id)
        shard_hash_before = sha256_file(shard)
        markdown, manifest = build_conversion(conversation, strict=False)
        markdown_path = pilot_root / f"{conversation_id}.md"
        manifest_path = pilot_root / f"{conversation_id}.manifest.json"
        write_text(markdown_path, markdown)
        branch_ids = {node_id for node_id, _ in active_branch(conversation)}
        inactive_count = len(conversation.get("mapping") or {}) - len(branch_ids)
        control = CONTROL_EVIDENCE.get(conversation_id)
        control_result = None
        if control:
            superpower_path = control["superpower_markdown"]
            control_result = {
                "superpower_markdown_path": str(superpower_path),
                "superpower_markdown_sha256": sha256_file(superpower_path),
                "superpower_markdown_size_bytes": superpower_path.stat().st_size,
                "converter_markdown_size_bytes": len(markdown.encode("utf-8")),
                "known_omitted_passage_recovered": control["recovered_phrase"] in markdown,
                "recovered_phrase": control["recovered_phrase"],
            }
        manifest.update(
            {
                "pilot_criteria": entry["criteria"],
                "source": {
                    "export_directory": str(DEFAULT_EXPORT_DIR),
                    "source_zip": str(DEFAULT_EXPORT_ZIP),
                    "source_zip_sha256": zip_hash_before,
                    "source_shard": str(shard),
                    "source_shard_sha256_before": shard_hash_before,
                    "source_shard_sha256_after": sha256_file(shard),
                },
                "branch_diagnostics": {
                    "mapping_node_count": len(conversation.get("mapping") or {}),
                    "active_branch_node_count": len(branch_ids),
                    "inactive_node_count": inactive_count,
                },
                "positive_control_evidence": control_result,
                "output": {
                    "markdown_path": str(markdown_path.resolve()),
                    "markdown_sha256": sha256_file(markdown_path),
                    "markdown_size_bytes": markdown_path.stat().st_size,
                    "manifest_path": str(manifest_path.resolve()),
                },
            }
        )
        manifest["source"]["source_unchanged"] = (
            manifest["source"]["source_shard_sha256_before"]
            == manifest["source"]["source_shard_sha256_after"]
        )
        write_json(manifest_path, manifest)
        manifests.append(manifest)
        rows.append(
            {
                "conversation_id": conversation_id,
                "title": conversation.get("title") or "",
                "criteria": ";".join(entry["criteria"]),
                "model_slugs": ";".join(manifest["visible_model_slugs"]),
                "visible_messages": manifest["diagnostics"]["visible_message_count"],
                "inactive_nodes": inactive_count,
                "citation_wrappers": manifest["citation_summary"]["wrapper_count"],
                "resolved_citation_wrappers": manifest["citation_summary"]["resolved_wrapper_count"],
                "unresolved_citation_wrappers": manifest["citation_summary"]["unresolved_wrapper_count"],
                "source_citations_without_usable_urls": manifest["citation_summary"][
                    "source_citation_without_url_count"
                ],
                "inline_source_urls": manifest["citation_summary"]["expected_inline_source_url_count"],
                "unsupported_visible_parts": len(manifest["diagnostics"]["unsupported_visible_parts"]),
                "content_fidelity": manifest["validation"]["content_fidelity"],
                "citation_fidelity": manifest["validation"]["citation_fidelity"],
                "prototype_status": manifest["prototype_status"],
                "source_unchanged": manifest["source"]["source_unchanged"],
                "known_omitted_passage_recovered": (
                    control_result["known_omitted_passage_recovered"] if control_result else ""
                ),
                "markdown_path": str(markdown_path.resolve()),
                "manifest_path": str(manifest_path.resolve()),
            }
        )
    zip_hash_after = sha256_file(DEFAULT_EXPORT_ZIP)
    summary = {
        "run_at_utc": utc_now(),
        "sample_size": len(rows),
        "prototype_pass": sum(row["prototype_status"] == "PASS" for row in rows),
        "review_required": sum(row["prototype_status"] == "REVIEW_REQUIRED" for row in rows),
        "exact_content": sum(row["content_fidelity"] == "EXACT" for row in rows),
        "citation_preserved": sum(row["citation_fidelity"] == "PRESERVED" for row in rows),
        "citation_degraded": sum(row["citation_fidelity"] == "DEGRADED" for row in rows),
        "unsupported_visible_parts": sum(int(row["unsupported_visible_parts"]) for row in rows),
        "unresolved_citation_wrappers": sum(int(row["unresolved_citation_wrappers"]) for row in rows),
        "source_citations_without_usable_urls": sum(
            int(row["source_citations_without_usable_urls"]) for row in rows
        ),
        "status_counts": dict(Counter(row["prototype_status"] for row in rows)),
        "positive_controls_recovered": all(
            manifest["positive_control_evidence"]["known_omitted_passage_recovered"]
            for manifest in manifests
            if manifest["positive_control_evidence"] is not None
        ),
        "source_zip_expected_sha256": EXPECTED_EXPORT_ZIP_SHA256,
        "source_zip_sha256_before": zip_hash_before,
        "source_zip_sha256_after": zip_hash_after,
        "source_zip_unchanged": zip_hash_before == zip_hash_after,
        "all_source_shards_unchanged": all(
            manifest["source"]["source_unchanged"] for manifest in manifests
        ),
        "authorized_for_gc_text_files": False,
    }
    write_csv(result_root / "pilot_results.csv", rows)
    write_json(result_root / "pilot_results.json", {"summary": summary, "rows": rows})
    write_json(result_root / "pilot_manifests.json", manifests)
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
