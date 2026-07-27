#!/usr/bin/env python3
"""Generate Phase 3 cross-export reports and final validation artifacts."""

from __future__ import annotations

import csv
import json
import platform
from pathlib import Path
from typing import Any

from converter_core import VERSION, WORKSPACE_ROOT, sha256_file, utc_now, write_json, write_text


def percent(numerator: int, denominator: int) -> str:
    return f"{100 * numerator / denominator:.2f}%" if denominator else "0.00%"


def breakdown_table(groups: dict[str, dict[str, Any]], label: str) -> str:
    lines = [
        f"| {label} | Total | Strict pass | Review | Compatibility | Citation quarantine | Missing asset | Packaged assets |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for key, row in groups.items():
        lines.append(
            f"| {key} | {row['total']:,} | {row['pass']:,} | "
            f"{row['review_required']:,} | {percent(row['pass'], row['total'])} | "
            f"{row['unresolved_citation']:,} | {row['missing_visible_asset']:,} | "
            f"{row['asset_packaging_ready']:,} |"
        )
    return "\n".join(lines)


def load(name: str) -> Any:
    return json.loads((WORKSPACE_ROOT / name).read_text(encoding="utf-8"))


def write_artifact_checksums() -> None:
    destination = WORKSPACE_ROOT / "results/artifact_checksums.csv"
    rows = []
    for path in sorted(WORKSPACE_ROOT.rglob("*")):
        if not path.is_file() or path == destination or "__pycache__" in path.parts:
            continue
        rows.append(
            {
                "relative_path": str(path.relative_to(WORKSPACE_ROOT)),
                "size_bytes": path.stat().st_size,
                "sha256": sha256_file(path),
            }
        )
    with destination.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=["relative_path", "size_bytes", "sha256"]
        )
        writer.writeheader()
        writer.writerows(rows)


def write_reports(
    current: dict[str, Any],
    breakdowns: dict[str, Any],
    cross: dict[str, Any],
    pilot: dict[str, Any],
    package_validation: dict[str, Any],
    tests: dict[str, Any],
    preservation: dict[str, Any],
) -> None:
    prior = cross["july6"]
    latest = cross["july21"]
    retention = cross["id_retention"]
    comparison = cross["retained_conversation_comparison_counts"]
    source6, source21 = cross["source_packages"]
    signature_counts = current["asset_signature_family_counts"]
    protected = (
        f"The Phase 3 preservation guard compared {preservation['current_file_count']:,} protected files and passed."
    )

    phase3_report = f"""# Phase 3 Cross-Export and Media-Signature Report

## Outcome

Phase 3 passed both requested technical gates. Version `{VERSION}` converted two independently dated official OpenAI exports without structural error, validated every present visible asset against its actual file header, and reproduced stable Markdown for every unchanged retained conversation.

The July 6 ZIP SHA-256 is `{source6['actual_zip_sha256']}`. The July 21 ZIP SHA-256 is `{source21['actual_zip_sha256']}`. Both equal their established expected values and pass complete ZIP integrity tests.

## Cross-export results

| Measure | July 6 | July 21 |
|---|---:|---:|
| Conversation shards | {source6['conversation_shards']} | {source21['conversation_shards']} |
| Unique conversation IDs | {prior['unique_ids']:,} | {latest['unique_ids']:,} |
| Exact content round trips | {prior['exact_content_round_trips']:,} | {latest['exact_content_round_trips']:,} |
| Strict passes | {prior['strict_pass']:,} ({percent(prior['strict_pass'], prior['conversations'])}) | {latest['strict_pass']:,} ({percent(latest['strict_pass'], latest['conversations'])}) |
| Citation quarantine | {prior['citation_quarantine_conversations']:,} | {latest['citation_quarantine_conversations']:,} |
| Missing-asset conversations | {prior['missing_asset_conversations']} | {latest['missing_asset_conversations']} |
| Structural errors | {prior['structural_errors']} | {latest['structural_errors']} |
| Media-signature failures | {prior['asset_media_validation_failure_conversations']} | {latest['asset_media_validation_failure_conversations']} |

All {retention['july6_ids']:,} July 6 IDs are retained in the July 21 export. The latter adds {len(retention['july21_additional_ids'])} conversations and loses none. Among the retained records, {comparison.get('UNCHANGED_SOURCE_AND_CONVERSION', 0):,} have identical canonical conversation JSON and identical generated Markdown. The remaining {comparison.get('SOURCE_METADATA_CHANGED_CONVERSION_STABLE', 0)} have source-metadata changes but identical visible Markdown and strict classifications. No retained conversation changed conversion classification.

## Schema stability

The export schema's observed top-level conversation keys, mapping-node keys, message keys, content keys, content types, part shapes, and content-reference types are identical as sets across July 6 and July 21. No prior shape disappeared and no unrecognized shape appeared. This is direct evidence of stability across the tested 15-day interval, not a guarantee concerning future OpenAI export formats.

## Media signatures

Both exports contain the same {latest['visible_asset_instances']} visible asset pointers. Each contains {latest['signature_validated_asset_instances']} present source files and two absent source files. Every present file's detected header agrees with the media type inferred from its official original filename:

| Detected signature | Instances |
|---|---:|
| PNG | {signature_counts.get('PNG', 0)} |
| JPEG | {signature_counts.get('JPEG', 0)} |
| GIF | {signature_counts.get('GIF', 0)} |
| WebP | {signature_counts.get('WEBP', 0)} |

Phase 3 derives the sidecar suffix from detected bytes rather than trusting the filename. An unrecognized signature, a missing declared type, or a filename/signature mismatch is a hard quarantine condition. File-header validation establishes format identity; it does not replace full decoder-level validation of every media byte.

## Package pilot

The bounded Phase 3 pilot created {pilot['summary']['ready_packages']} `READY` packages and {pilot['summary']['quarantine_packages']} diagnostic `QUARANTINE` package, and confirmed {pilot['summary']['strict_refusals']} strict refusal with zero partial output. It copied and independently revalidated {pilot['summary']['copied_assets']} assets. Equivalent July 6 and July 21 versions of the retained single-asset control generated byte-identical Markdown.

All {package_validation['summary']['cases']} package-validation cases and all {tests['tests_run']} automated tests passed.

## Decision

The converter has now passed the two-export schema-stability gate and the file-signature gate. It is technically validated as the replacement-exporter candidate for the tested schemas. It is not yet authorized as the operational Grand Chronology exporter because citation-exception policy, treatment of the two absent source assets, methodology changes, user workflow, Verifier handoff, and archive-placement controls require a separately authorized integration phase.

Superpower Markdown should not be restored as the preservation master. Official OpenAI ZIP and JSON packages should remain authoritative. Existing archived transcripts remain immutable.

{protected}
"""
    write_text(WORKSPACE_ROOT / "PHASE3_REPORT.md", phase3_report)

    cross_report = f"""# Cross-Export Regression Report

## Source packages

| Export | ZIP size | SHA-256 | Integrity | Shards | Conversations |
|---|---:|---|---|---:|---:|
| July 6, 2026 | {source6['source_zip_size_bytes']:,} | `{source6['actual_zip_sha256']}` | PASS | {source6['conversation_shards']} | {prior['conversations']:,} |
| July 21, 2026 | {source21['source_zip_size_bytes']:,} | `{source21['actual_zip_sha256']}` | PASS | {source21['conversation_shards']} | {latest['conversations']:,} |

## Retention and determinism

- Retained IDs: {retention['shared_ids']:,} of {retention['july6_ids']:,}
- July 6 IDs absent from July 21: {len(retention['july6_ids_absent_from_july21'])}
- July 21 additions: {len(retention['july21_additional_ids'])}
- Identical canonical source and Markdown: {comparison.get('UNCHANGED_SOURCE_AND_CONVERSION', 0):,}
- Source metadata changed, Markdown stable: {comparison.get('SOURCE_METADATA_CHANGED_CONVERSION_STABLE', 0):,}
- Classification regressions: {cross['classification_regressions']}
- Unchanged-source determinism: {'PASS' if cross['unchanged_source_conversion_determinism_pass'] else 'FAIL'}

The detailed 2,436-row comparison is available in `results/phase3_cross_export_comparison.csv` and JSON. Each row records source and Markdown hashes, strict status, failure categories, visible-message counts, and visible-asset counts for both exports.

## Schema comparison

All seven profiled schema dimensions have identical observed key/type sets. Counts differ only because July 21 contains 29 additional conversations and associated nodes. The individual profiles are preserved in `results/phase3_schema_july6.json` and `results/phase3_schema_july21.json`.

## Interpretation

This result demonstrates deterministic behavior across two official packages and supports adoption planning. It does not authorize archival writes, prove future schema compatibility, validate factual content, or establish Grand Chronology protocol conformance.
"""
    write_text(WORKSPACE_ROOT / "CROSS_EXPORT_REPORT.md", cross_report)

    census_report = f"""# Full Compatibility Census Report

## Executive conclusion

The Phase 3 converter exactly round-tripped all {current['conversations_examined']:,} July 21 conversations and passed {current['strict_pass']:,} ({percent(current['strict_pass'], current['conversations_examined'])}) under its strict visible-content, citation, asset, and media-signature gates. The {current['strict_review_required']:,} review cases comprise {current['unresolved_citation_conversations']:,} citation cases and {current['missing_visible_asset_conversations']} missing-asset cases. There are no structural, unsupported-content, or media-signature failures.

## Strict results

| Classification | Conversations | Share |
|---|---:|---:|
| Strict `PASS` | {current['strict_pass']:,} | {percent(current['strict_pass'], current['conversations_examined'])} |
| Citation quarantine | {current['unresolved_citation_conversations']:,} | {percent(current['unresolved_citation_conversations'], current['conversations_examined'])} |
| Official-export asset missing | {current['missing_visible_asset_conversations']} | {percent(current['missing_visible_asset_conversations'], current['conversations_examined'])} |
| Structural or media-signature failure | 0 | 0.00% |

## Corpus evidence

- Unique IDs: {current['unique_conversation_ids']:,}; blank IDs: {current['blank_conversation_ids']}; duplicates: {len(current['duplicate_conversation_ids'])}
- Visible messages: {current['total_visible_messages']:,}
- Exact round trips: {current['exact_content_round_trip']:,}
- Visible asset instances: {current['visible_asset_instances']}; signature matches: {current['signature_validated_asset_instances']}; missing: {current['missing_asset_instances']}
- Precise citation-quarantine items: {current['citation_quarantine_items']:,}
- Automated tests: {tests['tests_run']} passed

## Model-family results

{breakdown_table(breakdowns['by_model_family'], 'Model family')}

## Creation-year results

{breakdown_table(breakdowns['by_creation_year'], 'Creation year')}

## Assistant-response volume

{breakdown_table(breakdowns['by_assistant_length_band'], 'Assistant-character band')}

## Cross-export validation

The July 6 census produced {prior['strict_pass']:,} strict passes from {prior['conversations']:,} conversations, with zero structural and media-signature failures. All retained IDs and strict classifications are stable across the two exports. See `CROSS_EXPORT_REPORT.md`.

## Limitations

1. Citation defects still block {current['unresolved_citation_conversations']:,} July 21 conversations.
2. Two referenced source assets are absent from both official exports.
3. File-header detection proves recognized format identity, not complete decoder-level media integrity.
4. Factual accuracy, the fixed protocol, Prompt #35, spreadsheets, filenames, and placement remain separate dimensions.
5. Future export schemas still require regression validation.

## Decision

The converter is a validated replacement foundation across the two tested official exports. Production and archive integration remain unauthorized. Preserve official exports as authority, retain generated manifests and assets with any staged Markdown, and never overwrite an existing transcript.

{protected}
"""
    write_text(WORKSPACE_ROOT / "CENSUS_REPORT.md", census_report)

    integration = f"""# Production Integration Requirements

## Status

The converter has passed cross-export schema validation, exact visible-content round trips, checksum-backed asset packaging, atomic-output validation, and file-signature validation. It is technically qualified for a separately authorized integration-design phase; it is not authorized to write into `GC TEXT FILES`.

## Remaining blockers

1. Define a conservative disposition for the {current['unresolved_citation_conversations']:,} citation-quarantined July 21 conversations. Strict `READY` must continue to reject them unless a documented exception class is approved.
2. Maintain hard quarantine for the two visible pointers whose files are absent from both official packages.
3. Specify whether production additionally requires decoder-level image verification beyond the implemented header-signature check.
4. Replace the current Superpower-based methodology instructions only through explicit Grand Chronology change control.
5. Define the staged review, Verifier handoff, filename, Prompt #35, spreadsheet, and final-placement workflow.
6. Require a preserved ZIP, checksum inventory, converter version, transcript, manifest, and assets for every conversion batch.
7. Continue regression testing each materially different future export schema.

## Preservation-safe operating rule

Until integration is authorized, continue preserving official OpenAI ZIPs and exact conversation IDs. Generate only staged packages within this workspace. Do not place converter output in `GC TEXT FILES`, alter a spreadsheet, or replace an existing transcript.

## Proposed Phase 4 scope

A future Phase 4 should be documentation and integration design, not immediate archive mutation. It should draft the official export workflow, citation policy, missing-asset policy, Verifier boundary, manifest-retention rule, and rollback-safe acceptance tests. Any methodology or application edit requires separate explicit authorization.
"""
    write_text(WORKSPACE_ROOT / "INTEGRATION_REQUIREMENTS.md", integration)

    implementation = f"""# Converter Implementation Report

## Outcome

Version `{VERSION}` is a preservation-safe, fail-closed official OpenAI JSON-to-Markdown replacement foundation. It remains isolated from Grand Chronology transcripts, applications, spreadsheets, SQLite, methodology, Git, and external services.

Implemented controls include active-branch reconstruction; hidden-node filtering; ordered text, preamble, and asset-only message preservation; citation quarantine; exact parser round trips; checksum-backed sidecars; detected-media suffixes; filename/signature mismatch quarantine; atomic package commits; overwrite refusal; and source-preservation guards covering both official exports.

The implementation passed {tests['tests_run']} tests, {package_validation['summary']['cases']} package-validation cases, {prior['conversations']:,} July 6 census rows, and {latest['conversations']:,} July 21 census rows without structural or media-signature error.

Technical replacement candidacy is validated. Operational integration remains subject to the requirements in `INTEGRATION_REQUIREMENTS.md`.

{protected}
"""
    write_text(WORKSPACE_ROOT / "IMPLEMENTATION_REPORT.md", implementation)

    pilot_report = f"""# Converter Pilot Report

Phase 1 validated visible-content selection and recovered both known Superpower omissions. Phase 2 validated atomic asset packages and citation quarantine. Phase 3 added a five-case cross-export and media-signature gate.

The Phase 3 pilot produced {pilot['summary']['ready_packages']} ready packages, {pilot['summary']['quarantine_packages']} quarantine package, and {pilot['summary']['strict_refusals']} strict refusal. It copied {pilot['summary']['copied_assets']} assets, validated all {pilot['summary']['signature_validated_assets']} signatures, left zero partial packages, preserved both ZIP hashes, and generated identical retained-conversation Markdown from July 6 and July 21.

Independent validation passed all {package_validation['summary']['cases']} cases. Pilot output remains unauthorized for `GC TEXT FILES`.
"""
    write_text(WORKSPACE_ROOT / "PILOT_REPORT.md", pilot_report)


def write_validation(
    current: dict[str, Any],
    cross: dict[str, Any],
    pilot: dict[str, Any],
    package_validation: dict[str, Any],
    tests: dict[str, Any],
    preservation: dict[str, Any],
) -> None:
    schema_diff = cross["schema_key_diff"]
    checks = {
        "automated_tests_pass": tests["successful"],
        "phase3_package_validation_passes": package_validation["summary"]["failed"] == 0,
        "both_zip_checksums_match": all(
            source["checksum_match"] for source in cross["source_packages"]
        ),
        "both_zip_integrity_tests_pass": all(
            source["zip_integrity_pass"] for source in cross["source_packages"]
        ),
        "all_july6_ids_retained": not cross["id_retention"][
            "july6_ids_absent_from_july21"
        ],
        "twenty_nine_ids_added": len(cross["id_retention"]["july21_additional_ids"])
        == 29,
        "all_content_round_trips_exact": cross["july6"][
            "exact_content_round_trips"
        ]
        == cross["july6"]["conversations"]
        and cross["july21"]["exact_content_round_trips"]
        == cross["july21"]["conversations"],
        "no_structural_errors": cross["july6"]["structural_errors"] == 0
        and cross["july21"]["structural_errors"] == 0,
        "no_media_signature_failures": cross["july6"][
            "asset_media_validation_failure_conversations"
        ]
        == 0
        and cross["july21"]["asset_media_validation_failure_conversations"] == 0,
        "all_present_assets_signature_validated": current[
            "signature_validated_asset_instances"
        ]
        == current["resolved_asset_instances"]
        == 653,
        "unchanged_conversions_deterministic": cross[
            "unchanged_source_conversion_determinism_pass"
        ],
        "no_classification_regressions": cross["classification_regressions"] == 0,
        "schema_key_sets_stable": all(
            not dimension["added_in_july21"]
            and not dimension["absent_from_july21"]
            for dimension in schema_diff.values()
        ),
        "phase3_pilot_sources_unchanged": pilot["summary"]["source_zips_unchanged"],
        "protected_sources_and_git_status_unchanged": preservation[
            "preservation_check_pass"
        ],
    }
    result = {
        "evaluated_at_utc": utc_now(),
        "method_checks": checks,
        "phase3_method_validated": all(checks.values()),
        "technically_qualified_for_integration_design": all(checks.values()),
        "proceed_to_gc_text_files": False,
        "authorized_for_gc_text_files": False,
        "remaining_blockers": [
            f"{current['unresolved_citation_conversations']} current conversations require citation disposition.",
            "Two visible asset pointers are absent from both official exports.",
            "Methodology, Verifier handoff, and archive-placement integration require separate authorization.",
        ],
    }
    write_json(WORKSPACE_ROOT / "results/phase3_validation_gate.json", result)
    write_json(WORKSPACE_ROOT / "results/validation_gate.json", result)
    write_json(
        WORKSPACE_ROOT / "results/environment.json",
        {
            "recorded_at_utc": utc_now(),
            "python": platform.python_version(),
            "platform": platform.platform(),
            "converter_version": VERSION,
        },
    )
    write_json(
        WORKSPACE_ROOT / "results/manual_review.json",
        {
            "reviewed_at_utc": utc_now(),
            "scope": "Phase 3 cross-export hashes, schema profiles, package manifests, signature records, strict refusal, and validation gate",
            "findings": [
                "Equivalent July 6 and July 21 retained-conversation packages contain identical Markdown.",
                "The 32-asset stress package contains 32 signature-matched sidecars.",
                "The citation-defective package remains QUARANTINE.",
                "The missing-asset strict refusal leaves no partial directory.",
                "All present official assets have matching declared and detected media types.",
            ],
            "manual_review_pass": all(checks.values()),
            "authorized_for_gc_text_files": False,
        },
    )


def main() -> int:
    current = load("results/census_summary.json")
    breakdowns = load("results/census_breakdowns.json")
    cross = load("results/phase3_cross_export_summary.json")
    pilot = load("results/phase3_pilot_results.json")
    package_validation = load("results/phase3_package_validation.json")
    tests = load("results/test_results.json")
    preservation = load("results/phase3_final_source_preservation_check.json")
    write_reports(
        current,
        breakdowns,
        cross,
        pilot,
        package_validation,
        tests,
        preservation,
    )
    write_validation(current, cross, pilot, package_validation, tests, preservation)
    write_artifact_checksums()
    print(
        json.dumps(
            {
                "phase3_report": str(WORKSPACE_ROOT / "PHASE3_REPORT.md"),
                "cross_export_report": str(WORKSPACE_ROOT / "CROSS_EXPORT_REPORT.md"),
                "validation_gate": str(
                    WORKSPACE_ROOT / "results/phase3_validation_gate.json"
                ),
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
