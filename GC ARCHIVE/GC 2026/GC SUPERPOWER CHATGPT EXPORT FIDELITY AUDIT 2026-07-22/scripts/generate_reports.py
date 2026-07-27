#!/usr/bin/env python3
"""Generate the pilot report, final report, pattern artifacts, and defect draft."""

from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from fidelity_core import AUDIT_ROOT, CONTROL_PATHS, sha256_file, write_csv, write_json, write_text


RESULTS = AUDIT_ROOT / "results"


def load(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def percent(numerator: int, denominator: int) -> str:
    return f"{(100 * numerator / denominator):.1f}%" if denominator else "0.0%"


def table(rows: list[list[Any]], headers: list[str]) -> str:
    rendered = [[str(value) for value in row] for row in rows]
    answer = ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
    answer.extend("| " + " | ".join(row) + " |" for row in rendered)
    return "\n".join(answer)


def breakdown_rows(breakdown: dict[str, dict[str, int]]) -> list[list[Any]]:
    rows = []
    for key, counts in breakdown.items():
        rows.append(
            [
                key,
                counts["examined"],
                counts["matched"],
                counts["exact"],
                counts["formatting_only"],
                counts["defective"],
                counts["citation_degradation"],
                counts["unmatched_or_ambiguous"],
            ]
        )
    return rows


def build_analysis() -> dict[str, Any]:
    full = load(RESULTS / "full_results.json")
    summary = load(RESULTS / "full_summary.json")
    evidence = [
        json.loads(line)
        for line in (RESULTS / "full_difference_evidence.jsonl").read_text(encoding="utf-8").splitlines()
        if line
    ]
    evidence_by_path = {row["path"]: row for row in evidence}
    matched = [row for row in full if row["match_status"] == "MATCHED"]
    eligible = [row for row in full if "GPT-OSS" not in row["apparent_model_generation"]]
    additions = [row for row in matched if "CONTENT_ADDITION" in row["findings"]]
    hidden_thought_additions = []
    other_additions = []
    for row in additions:
        raw = Path(row["path"]).read_text(encoding="utf-8")
        destination = hidden_thought_additions if re.search(
            r"^##\s+(?:Thoughts|Analysis|Reasoning)\s*$", raw, re.MULTILINE | re.IGNORECASE
        ) else other_additions
        destination.append(row)

    by_year: dict[str, dict[str, int]] = {}
    year_groups: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for row in matched:
        year = datetime.fromtimestamp(float(row["official_create_time"]), timezone.utc).year
        year_groups[year].append(row)
    for year, group in sorted(year_groups.items()):
        by_year[str(year)] = {
            "matched": len(group),
            "exact": sum(row["content_fidelity"] == "EXACT" for row in group),
            "formatting_only": sum(row["content_fidelity"] == "FORMATTING_ONLY" for row in group),
            "defective": sum(row["content_fidelity"] == "DEFECTIVE" for row in group),
            "citation_degradation": sum(row["citation_fidelity"] == "DEGRADED" for row in group),
        }

    omissions = []
    for row in matched:
        if "CONTENT_OMISSION" not in row["findings"]:
            continue
        item = evidence_by_path[row["path"]]
        omissions.append(
            {
                "path": row["path"],
                "model_generation": row["apparent_model_generation"],
                "classification": row["classification"],
                "deleted_tokens": item.get("total_deleted_tokens", 0),
                "inserted_tokens": item.get("total_inserted_tokens", 0),
                "findings": row["findings"],
            }
        )
    fully_acceptable = [
        row
        for row in matched
        if row["content_fidelity"] in {"EXACT", "FORMATTING_ONLY"}
        and row["citation_fidelity"] != "DEGRADED"
    ]
    analysis = {
        "corpus": {
            "markdown_inventory": len(full),
            "eligible_chatgpt_markdown": len(eligible),
            "gpt_oss_outside_coverage": sum(
                row["match_status"] == "OUTSIDE_OFFICIAL_EXPORT_COVERAGE" for row in full
            ),
            "matched": len(matched),
            "unmatched": sum(row["match_status"] == "UNMATCHED" for row in full),
            "ambiguous": sum(row["match_status"] == "AMBIGUOUS" for row in full),
            "eligible_match_rate": round(len(matched) / len(eligible), 6),
            "high_confidence_matches": sum(row["match_confidence"] == "HIGH" for row in matched),
            "medium_confidence_matches": sum(row["match_confidence"] == "MEDIUM" for row in matched),
            "direct_id_matches": sum(row["match_method"] == "conversation_id" for row in matched),
            "reconciled_matches": sum(row["match_method"] != "conversation_id" for row in matched),
        },
        "fidelity": {
            "exact": summary["exact_content"],
            "formatting_only": summary["formatting_only_content"],
            "defective": summary["defective_content"],
            "content_omission": summary["content_omission"],
            "content_addition": summary["content_addition"],
            "reordered_or_duplicated": summary["reordered_or_duplicated"],
            "citation_degradation": summary["citation_degradation"],
            "fully_acceptable_content_and_citations": len(fully_acceptable),
        },
        "mechanisms": {
            "content_additions_with_hidden_thought_heading": len(hidden_thought_additions),
            "other_content_additions": len(other_additions),
            "other_content_addition_paths": [row["path"] for row in other_additions],
            "branch_divergence_or_order_findings": [
                row["path"] for row in matched if "REORDERED_OR_DUPLICATED" in row["findings"]
            ],
            "omissions": omissions,
        },
        "citations": {
            "citation_bearing_matched_transcripts": sum(
                row["citation_fidelity"] != "NOT_APPLICABLE" for row in matched
            ),
            "degraded_citation_transcripts": sum(row["citation_fidelity"] == "DEGRADED" for row in matched),
            "markdown_with_any_usable_external_url": sum(
                row.get("markdown_usable_source_url_count", 0) > 0 for row in matched
            ),
            "markdown_with_any_official_url_overlap": sum(
                row.get("surviving_official_source_url_count", 0) > 0 for row in matched
            ),
        },
        "metadata": {
            "quality": dict(Counter(row["metadata_quality"] for row in full)),
            "timestamp_convention": dict(
                Counter(row.get("timestamp_convention_status", "UNKNOWN") for row in full)
            ),
            "protocol_pass": summary["protocol_pass"],
            "protocol_fail": summary["protocol_fail"],
        },
        "by_year": by_year,
        "by_model_generation": summary["by_model_generation"],
        "by_classification": summary["by_classification"],
        "by_response_length": summary["by_response_length"],
        "unmatched_paths": [row["path"] for row in full if row["match_status"] == "UNMATCHED"],
        "outside_coverage_paths": [
            row["path"] for row in full if row["match_status"] == "OUTSIDE_OFFICIAL_EXPORT_COVERAGE"
        ],
    }
    return analysis


def write_pattern_artifacts(analysis: dict[str, Any]) -> None:
    write_json(RESULTS / "full_pattern_analysis.json", analysis)
    rows = []
    for dimension in ("by_model_generation", "by_classification", "by_response_length", "by_year"):
        for value, counts in analysis[dimension].items():
            rows.append({"dimension": dimension, "value": value, **counts})
    write_csv(RESULTS / "full_pattern_analysis.csv", rows)


def write_audit_artifact_checksums() -> None:
    destination = RESULTS / "AUDIT_ARTIFACT_CHECKSUMS.csv"
    rows = []
    for path in sorted(AUDIT_ROOT.rglob("*")):
        if not path.is_file() or path == destination or "__pycache__" in path.parts:
            continue
        rows.append(
            {
                "relative_path": str(path.relative_to(AUDIT_ROOT)),
                "size_bytes": path.stat().st_size,
                "sha256": sha256_file(path),
            }
        )
    write_csv(destination, rows)


def pilot_report() -> str:
    summary = load(RESULTS / "pilot_summary.json")
    source = load(RESULTS / "source_verification.json")
    gate = load(RESULTS / "validation_gate.json")
    controls = source["positive_controls"]
    control_rows = []
    for row in controls:
        md = row["markdown_comparison"]
        evidence = load(AUDIT_ROOT / f"evidence/control_{row['conversation_id']}_difference_evidence.json")
        control_rows.append(
            [
                row["title"],
                row["conversation_id"],
                "Yes" if row["json_comparison"]["visible_role_and_text_exact"] else "No",
                evidence.get("total_deleted_tokens", 0),
                md["markdown_internal_reference_count"],
                f"{md['surviving_official_source_url_count']}/{md['official_source_url_count']}",
            ]
        )
    gate_rows = [[key.replace("_", " ").title(), "PASS" if value else "FAIL"] for key, value in gate["checks"].items()]
    return f"""# Pilot Report

## Scope and result

The stratified pilot examined {summary['transcripts_examined']} Markdown transcripts, including both user-designated positive controls. It represented seven ChatGPT model-generation folders; official topic sessions, drafts, extra chats, experimental/test material, and a protocol-error session; direct-ID and conservative reconciled matches; web-cited and non-web sessions; and short, medium, and long response sets. Twelve pilot items used title/time reconciliation corroborated by prompt or content evidence.

All {summary['matched']} pilot transcripts matched an official conversation. Narrative-content results were {summary['exact_content']} `EXACT`, {summary['formatting_only_content']} `FORMATTING_ONLY`, and {summary['defective_content']} defective. The pilot detected {summary['content_omission']} omissions, {summary['content_addition']} additions, and {summary['citation_degradation']} citation-degraded transcripts. Multiple findings may apply to one transcript.

## Positive controls

{table(control_rows, ['Control', 'Conversation ID', 'Superpower JSON visible text exact', 'Markdown deleted tokens', 'Unresolved internal refs', 'Official URLs surviving'])}

Both controls independently reproduced the prior finding: visible user/assistant role and text content in Superpower JSON exactly equals the official OpenAI JSON after active-branch filtering, while Superpower Markdown omits substantive passages and degrades citations. The Superpower manifests do not record the extension version; 8.3.0 is user-supplied provenance.

## Manual review

- Exact representative: the GPT-5.0 Planck Epoch transcript contains 70 visible messages and is surface-exact after documented citation-wrapper normalization.
- Formatting-only representative: the GPT-5.5 clarification transcript differs by a harmless double-space versus single-space change, without semantic or structural loss.
- Defective representatives: both controls omit hundreds of semantic tokens. An early GPT-4 test transcript also includes hidden `## Thoughts` material that is absent from the official visible branch, establishing an addition pattern independent of truncation.

The review confirmed that normalization removes only demonstrably presentational syntax and does not remove names, dates, numbers, word choices, or prose. Match ties remain ambiguous rather than forced.

## Validation gate

{table(gate_rows, ['Gate condition', 'Status'])}

The gate passed. The baseline preservation comparison covered {gate['preservation']['baseline_files']} source files and found no changed, missing, or added source file. Expansion to the full Markdown census was therefore authorized under the user's instructions.

## Protocol and metadata distinction

The pilot's supplementary protocol audit is independent of export fidelity. It does not invoke or claim a Grand Chronology Verifier result. Drafts, test material, the six-turn controls, historical timestamp conventions, and known protocol errors predictably differ from current official-session requirements. A structurally valid transcript can still be export-defective, and an exact export can still be protocol-incomplete.
"""


def final_report(analysis: dict[str, Any]) -> str:
    corpus = analysis["corpus"]
    fidelity = analysis["fidelity"]
    citations = analysis["citations"]
    mechanisms = analysis["mechanisms"]
    matched = corpus["matched"]
    model_table = table(
        breakdown_rows(analysis["by_model_generation"]),
        ["Model generation", "Examined", "Matched", "Exact", "Formatting only", "Defective", "Citation degraded", "Unmatched/ambiguous"],
    )
    type_table = table(
        breakdown_rows(analysis["by_classification"]),
        ["Transcript type", "Examined", "Matched", "Exact", "Formatting only", "Defective", "Citation degraded", "Unmatched/ambiguous"],
    )
    length_table = table(
        breakdown_rows(analysis["by_response_length"]),
        ["Response length", "Examined", "Matched", "Exact", "Formatting only", "Defective", "Citation degraded", "Unmatched/ambiguous"],
    )
    year_rows = [
        [year, values["matched"], values["exact"], values["formatting_only"], values["defective"], values["citation_degradation"]]
        for year, values in analysis["by_year"].items()
    ]
    omissions_rows = [
        [
            Path(row["path"]).name,
            row["model_generation"],
            row["classification"],
            row["deleted_tokens"],
            row["inserted_tokens"],
            "Yes" if "REORDERED_OR_DUPLICATED" in row["findings"] else "No",
        ]
        for row in mechanisms["omissions"]
    ]
    unmatched_list = "\n".join(f"- `{path}`" for path in analysis["unmatched_paths"])
    metadata_rows = [
        ["Metadata quality", key, value]
        for key, value in sorted(analysis["metadata"]["quality"].items())
    ] + [
        ["Timestamp convention", key, value]
        for key, value in sorted(analysis["metadata"]["timestamp_convention"].items())
    ]
    return f"""# Final Report

## Executive finding

Superpower ChatGPT Markdown is not sufficiently reliable to remain the sole or default Grand Chronology preservation exporter. Among {matched} confidently matched archived ChatGPT Markdown transcripts, only {fidelity['exact']} ({percent(fidelity['exact'], matched)}) are narrative-content exact and {fidelity['formatting_only']} ({percent(fidelity['formatting_only'], matched)}) differ only presentationally; {fidelity['defective']} ({percent(fidelity['defective'], matched)}) contain substantive content defects. Citation fidelity is worse: all {citations['citation_bearing_matched_transcripts']} citation-bearing matched transcripts are degraded. Only {fidelity['fully_acceptable_content_and_citations']} ({percent(fidelity['fully_acceptable_content_and_citations'], matched)}) are exact or formatting-only and also free of citation degradation.

The two Superpower 8.3.0 controls provide especially strong evidence. Their Superpower JSON visible content exactly matches official OpenAI JSON, but their Markdown omits 805 and 713 semantic tokens, preserves zero of 61 and 70 official cited URLs, and leaves 25 and 30 unresolved internal references. This establishes a current Markdown defect independently of historical archive patterns.

## Corpus and official-export coverage

- Archive inventory: {corpus['markdown_inventory']} Markdown transcripts and 261 legacy `.txt` transcripts. Legacy text files were inventoried and deferred, as directed.
- Eligible ChatGPT Markdown: {corpus['eligible_chatgpt_markdown']}. Seven GPT-OSS files were classified outside official ChatGPT export coverage because no independent official ChatGPT match exists.
- Confident matches: {corpus['matched']} of {corpus['eligible_chatgpt_markdown']} ({percent(corpus['matched'], corpus['eligible_chatgpt_markdown'])}).
- Match confidence: {corpus['high_confidence_matches']} high and {corpus['medium_confidence_matches']} medium. There are no ambiguous forced matches.
- Match method: {corpus['direct_id_matches']} direct conversation-ID matches and {corpus['reconciled_matches']} conservative content/title/time reconciliations.
- Unresolved: {corpus['unmatched']} unmatched ChatGPT Markdown transcripts ({percent(corpus['unmatched'], corpus['eligible_chatgpt_markdown'])}); no archive-wide fidelity conclusion is assigned to them.

Unmatched records:

{unmatched_list}

The official ZIP SHA-256 is `4c52705189316b757f6ece833070f2858458eb2826d709aed7b3794830886d92`; it equals the supplied expected value and passes a complete ZIP integrity test. The July 21 export contains 25 shards and 2,465 unique IDs, with no duplicate or blank IDs. It retains all 2,436 IDs from July 6 and adds 29 conversations; its latest conversation creation time is July 21, 2026.

## Fidelity findings

Narrative-content findings among matched transcripts:

- `EXACT`: {fidelity['exact']} ({percent(fidelity['exact'], matched)})
- `FORMATTING_ONLY`: {fidelity['formatting_only']} ({percent(fidelity['formatting_only'], matched)})
- Content-defective: {fidelity['defective']} ({percent(fidelity['defective'], matched)})
- `CONTENT_ADDITION`: {fidelity['content_addition']} ({percent(fidelity['content_addition'], matched)})
- `CONTENT_OMISSION`: {fidelity['content_omission']} ({percent(fidelity['content_omission'], matched)})
- `REORDERED_OR_DUPLICATED`: {fidelity['reordered_or_duplicated']} ({percent(fidelity['reordered_or_duplicated'], matched)})
- `CITATION_DEGRADATION`: {fidelity['citation_degradation']} ({percent(fidelity['citation_degradation'], matched)})

Multiple findings may coexist. Narrative `EXACT` excludes citation wrappers from the content dimension; citation degradation is reported separately.

### Verified failure mechanisms

Hidden-reasoning leakage is the dominant addition pattern: {mechanisms['content_additions_with_hidden_thought_heading']} of {fidelity['content_addition']} addition cases contain `## Thoughts`, `## Analysis`, or `## Reasoning` material that the official visible active branch excludes. These passages were not normalized away because they are substantive added text in the evaluated Markdown.

The remaining two addition cases also contain omission and order findings. Their newest official `current_node` branch differs materially from the archived Markdown branch. They are valid discrepancies against the required current-branch reference, but they cannot safely be attributed to Superpower alone because the conversations may have been edited or branched after the archival export.

The direct omission set is:

{table(omissions_rows, ['Transcript', 'Model generation', 'Type', 'Deleted tokens', 'Inserted tokens', 'Branch/order divergence'])}

The four GPT-5.6 records without branch/order divergence show direct Markdown omissions. The two GPT-5.5 branch-divergent records are retained as omission/addition/order findings but are excluded from a narrow claim that Superpower truncated the same branch.

### Citation fidelity

All {citations['citation_bearing_matched_transcripts']} citation-bearing matched transcripts are degraded. Only {citations['markdown_with_any_usable_external_url']} contain any usable external URL, and only {citations['markdown_with_any_official_url_overlap']} retain at least one URL that overlaps the official cited-reference set. The principal pattern is unresolved internal references such as `turn…search…`, `turn…view…`, and `turn…academia…`, frequently accompanied by omitted cited URLs.

## Failure patterns

### By model generation

{model_table}

GPT-4.1 has the strongest narrative-content performance in this corpus (46 exact of 48 matched), though eight GPT-4.1 transcripts still have citation degradation. GPT-5.2 is uniformly defective in narrative content and citations in the matched set, chiefly because hidden thoughts are exported. GPT-5.6 contains direct narrative omissions in all four archived matches. These are corpus observations, not universal product-version rates; model generation is confounded with export date and likely extension-version history.

### By official conversation year

{table(year_rows, ['Official creation year', 'Matched', 'Exact', 'Formatting only', 'Defective', 'Citation degraded'])}

Defect prevalence rises sharply in the 2026 subset. This date pattern substantially overlaps the transition to later model generations and exporter behavior, so date is descriptive rather than independently causal.

### By transcript type

{type_table}

Official-topic status does not guarantee export fidelity: 67 of 109 matched official-topic transcripts are content-defective and 72 are citation-degraded. Conversely, a draft may be export-exact even when it is protocol-incomplete.

### By response length

{length_table}

Long responses are disproportionately affected: 81 of 102 are content-defective and 90 are citation-degraded. This association is consistent with both hidden-thought accumulation and truncation risk, but it is not a controlled causal estimate.

## Protocol conformance and metadata quality

The supplementary audit records 54 protocol-conforming and 117 nonconforming Markdown files across the complete 171-file inventory.

{table(metadata_rows, ['Dimension', 'Status', 'Count'])}

These results are separate from fidelity and are not Grand Chronology Verifier determinations. A current Verifier `PASS` would establish structural validity under its rules, not export fidelity or factual accuracy.

## Reliability judgments

### Superpower JSON

Superpower JSON is reliable for the two paired 8.3.0 controls in the limited sense tested: after excluding hidden system/tool nodes and following the active branch, visible user/assistant roles and text exactly match official OpenAI JSON. This is strong control evidence but not a statistically broad validation of every Superpower JSON export.

### Superpower Markdown

Superpower Markdown is not reliable as a preservation master. It fails both 8.3.0 controls through substantive omission and citation degradation, and the historical census identifies hidden-thought additions, direct omissions, unresolved references, and branch/order discrepancies. Narrative fidelity alone is inconsistent; citation fidelity is systematically inadequate in the citation-bearing set.

### Default-exporter recommendation

Superpower Markdown should not remain the default or sole Grand Chronology exporter unless a future version passes equivalent positive controls and a representative regression suite. Superpower JSON may remain a secondary evidence source, but the official OpenAI export should remain primary.

## Recommended preservation and future-export workflow

1. Retain each official OpenAI ZIP unchanged, verify its package checksum and ZIP integrity, and preserve the numbered conversation shards as the primary content reference.
2. Generate Markdown in a temporary staging area with a controlled, read-only converter that follows `current_node`, retains visible user/assistant preambles and multi-message responses, and writes a conversation ID plus source-package hash into a sidecar manifest.
3. Compare staged Markdown automatically against official JSON before archival. Require exact or reviewed formatting-only narrative content, zero unresolved internal references, and a documented source-URL preservation policy.
4. When Superpower is used, export JSON and Markdown together. Treat Superpower JSON as a cross-check and Superpower Markdown as untrusted until it passes the comparison gate.
5. Preserve the official export, generated Markdown, manifest, checksums, match method, confidence, comparison findings, and tool version as one reproducible export event.
6. Do not use a protocol `PASS` as a substitute for content or citation comparison.

## Preservation-safe treatment of existing defective transcripts

Do not modify, rename, move, unlock, reformat, or delete an archived transcript. Retain every existing Markdown file as evidence of what the exporter produced. Use this audit's external CSV/JSON findings as additive annotations; if a reliable human-readable replacement is needed, generate it as a new separately named derivative or conduct a replacement Grand Chronology session under the official workflow. Any future spreadsheet or SQLite annotations require separate authorization and must refer to, rather than rewrite, the immutable record.

## Limitations

- Three ChatGPT Markdown transcripts remain unmatched; no fidelity classification is asserted for them.
- Seven GPT-OSS files are outside official ChatGPT export coverage; their content fidelity was not audited.
- Only two paired Superpower JSON/Markdown controls have user-supplied 8.3.0 provenance. Historical archived Markdown files may have been produced by earlier extension versions that are not recorded in their manifests.
- The official export's current active branch can differ from the branch active when an older Markdown file was exported. Two branch-divergent cases are therefore discrepancies, not conclusive exporter defects.
- Citation URLs are drawn from official visible-message `content_references`; unrelated search-result candidates are excluded.
- The audit evaluates transcript preservation, not the factual or scholarly correctness of assistant answers.
- Legacy `.txt` transcripts were inventoried but not content-audited.

## Preservation confirmation

The final checksum gate must be read together with `results/source_preservation_check.json`. No spreadsheet, SQLite database, Grand Chronology application, methodology document, project skill, Git history, external service, source export, or archived transcript was intentionally modified by this audit.
"""


def defect_report() -> str:
    source = load(RESULTS / "source_verification.json")
    controls = source["positive_controls"]
    rows = []
    for row in controls:
        comparison = row["markdown_comparison"]
        evidence = load(AUDIT_ROOT / f"evidence/control_{row['conversation_id']}_difference_evidence.json")
        rows.append(
            [
                row["title"],
                row["conversation_id"],
                row["json_comparison"]["official_visible_message_count"],
                "Yes" if row["json_comparison"]["visible_role_and_text_exact"] else "No",
                evidence["total_deleted_tokens"],
                comparison["markdown_internal_reference_count"],
                f"{comparison['surviving_official_source_url_count']}/{comparison['official_source_url_count']}",
            ]
        )
    return f"""# Draft Superpower ChatGPT Defect Report

**Status:** Draft only; not sent externally.  
**Product/version provenance:** Superpower ChatGPT 8.3.0, supplied by the user. The export manifests do not record the extension version.  
**Severity:** High data-integrity risk for archival Markdown export.  
**Reference package:** Official OpenAI data export dated July 21, 2026; verified ZIP SHA-256 `4c52705189316b757f6ece833070f2858458eb2826d709aed7b3794830886d92`.

## Summary

For two independently identified ChatGPT conversations, Superpower JSON preserves visible user/assistant role and text content exactly when compared with the official OpenAI active branch. The Markdown files produced in the same Superpower export event omit substantive passages, leave unresolved internal citation references, and preserve none of the official cited source URLs. This makes the Markdown unsuitable as a lossless archival representation.

## Verified controls

{table(rows, ['Conversation', 'Conversation ID', 'Visible messages', 'Superpower JSON exact', 'Markdown deleted tokens', 'Unresolved refs', 'Official URLs surviving'])}

## Expected behavior

Markdown export should preserve, in order, every visible user and assistant message on the active conversation branch, including assistant preambles and multiple consecutive assistant messages. It should not omit or truncate narrative paragraphs. Citations should resolve to usable source links or be represented through a documented, lossless sidecar; internal identifiers should not appear as unresolved reader-facing text.

## Actual behavior

- Superpower JSON: exact visible role/text content for both controls.
- Superpower Markdown: substantive omissions of 805 and 713 semantic tokens, respectively.
- Superpower Markdown: 25 and 30 unresolved internal references, respectively.
- Superpower Markdown: zero overlap with 61 and 70 official cited URLs, respectively.
- The omissions include complete explanatory and historiographical passages, not merely whitespace or citation wrappers.

## Reproduction

1. Open conversation `6a5d0dd7-9a68-83ea-bf7b-c03aeffb1908` or `6a5fb132-a034-83ea-ba7e-5dd245f14940`.
2. With Superpower ChatGPT 8.3.0 enabled, export the conversation once as JSON and once as Markdown.
3. Export official OpenAI account data containing the same conversation IDs.
4. Follow `current_node` through parent relationships in both JSON sources; retain visible user and assistant text and exclude hidden system/tool nodes.
5. Compare visible role/text sequences. They agree between the JSON sources.
6. Parse Markdown at `## USER` and `## ASSISTANT` boundaries and compare with the official visible sequence after citation-wrapper and harmless-whitespace normalization.
7. Observe omitted narrative passages and unresolved `turn…` citation identifiers in Markdown.

## Requested correction

1. Make Markdown serialization operate from the same visible-message sequence used by the JSON export.
2. Preserve all visible text without length-dependent truncation or omission.
3. Preserve consecutive assistant preambles and answers in order.
4. Resolve citations to usable URLs or provide a lossless reference manifest.
5. Add regression tests using the two conversation IDs above, long web-cited responses, tables, headings, lists, and multiple assistant messages.
6. Record the Superpower extension version in the export manifest.

## Attachments available locally

- `results/source_verification.json`
- `evidence/control_6a5d0dd7-9a68-83ea-bf7b-c03aeffb1908_difference_evidence.json`
- `evidence/control_6a5fb132-a034-83ea-ba7e-5dd245f14940_difference_evidence.json`
- `results/pilot_results.csv`
- `PILOT_REPORT.md`

The attached historical full-census findings may help regression testing, but only the two controls are specifically attributed to user-supplied version 8.3.0 provenance.
"""


def main() -> None:
    analysis = build_analysis()
    write_pattern_artifacts(analysis)
    write_text(AUDIT_ROOT / "PILOT_REPORT.md", pilot_report())
    write_text(AUDIT_ROOT / "FINAL_REPORT.md", final_report(analysis))
    write_text(AUDIT_ROOT / "SUPERPOWER_CHATGPT_DEFECT_REPORT_DRAFT.md", defect_report())
    write_audit_artifact_checksums()
    print(json.dumps({"reports_generated": True, "analysis": analysis}, indent=2))


if __name__ == "__main__":
    main()
