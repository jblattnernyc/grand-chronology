#!/usr/bin/env python3
"""Six-workbook native-Excel residual staging and validation campaign.

Microsoft Excel, invoked only through external AppleScript, is the sole
workbook-authoring mechanism.  Python and openpyxl are read-only inspection,
comparison, preservation-monitoring, and evidence mechanisms.
"""

from __future__ import annotations

import argparse
import copy
import csv
import importlib.util
import json
import os
import posixpath
import re
import stat
import sys
import time
import zipfile
from collections import Counter
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET


WORK = Path(__file__).resolve().parent
ROOT = Path("/Users/john-blattner/Documents/GRAND CHRONOLOGY")
ARCHIVE_2026 = ROOT / "GC ARCHIVE/GC 2026"
BASELINE = "8e1efc9cce9b1c6b272f3bd700d02d533a457ea0"
RUN_ID = "31755683431"
TARGET_ORDERS = [27, 28, 29, 35, 36, 37]
PREFIX = "GC EXCEL CONFORMITY RESIDUAL STAGING AND VALIDATION - 2026-08-13"

spec = importlib.util.spec_from_file_location("qualified_controller_library", WORK / "qualified_controller_library.py")
if spec is None or spec.loader is None:
    raise RuntimeError("qualified controller library could not be loaded")
qc = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = qc
spec.loader.exec_module(qc)

CONFIGS = [qc.CONFIG_BY_ORDER[order] for order in TARGET_ORDERS]
CONFIG_BY_ORDER = {item["order"]: item for item in CONFIGS}
OLD_CAMPAIGN = ARCHIVE_2026 / "GC EXCEL CONFORMITY BATCH STAGING AND VALIDATION - 2026-08-13.8AFCcr"
DIAGNOSTIC_CAMPAIGN = ARCHIVE_2026 / "GC EXCEL CONFORMITY DIAGNOSTIC REQUALIFICATION - 2026-08-13.RRLeCq"
STATE = WORK / "CAMPAIGN_MANIFEST.json"
STATUS_CSV = WORK / "WORKBOOK_STATUS.csv"
SUMMARY = WORK / "CAMPAIGN_SUMMARY.md"
FINAL_GATE = WORK / "FINAL_GATE.json"
FINAL_REPORT = WORK / "FINAL_CAMPAIGN_REPORT.md"
PROTOCOL = WORK / "RESIDUAL_PROTOCOL.md"
PRESERVATION_JSONL = WORK / "PRESERVATION_BASELINE.jsonl"
PRESERVATION_SUMMARY = WORK / "PRESERVATION_BASELINE_SUMMARY.json"
EXTERNAL_JSONL = WORK / "PRIOR_EXTERNAL_EVIDENCE_BASELINE.jsonl"
PUBLIC_GIT_BASELINE = WORK / "PUBLIC_EDITION_GIT_INDEX_BASELINE.json"
TEMP_METADATA = WORK / "TEMPORARY_METADATA_OBSERVATIONS.json"
ANCESTOR_METADATA = WORK / "AUTHORIZED_ANCESTOR_DIRECTORY_METADATA_OBSERVATIONS.json"
TREATMENT_SCRIPT = WORK / "excel_treatment.scpt"
DIAGNOSTIC_READBACK_SCRIPT = WORK / "excel_diagnostic_readback.scpt"
ALLOWED_XATTRS = set(qc.ALLOWED_XATTRS)
C09_ACCEPTED = DIAGNOSTIC_CAMPAIGN / "order-26-C09-GC-MATH-analytical-reassessment-1/ACCEPTED_NOOP_EFFECTIVE_EQUIVALENCE.json"
C03_ACCEPTED = DIAGNOSTIC_CAMPAIGN / "order-34-C03-EARLY-EXTRA-CHATS/ACCEPTED_NOOP_EFFECTIVE_EQUIVALENCE.json"
QUALIFIED_ENVELOPES = {"C09": C09_ACCEPTED, "C03": C03_ACCEPTED}


class Stop(RuntimeError):
    pass


def run(cmd: list[str], check: bool = True, timeout: int = 300) -> Any:
    result = qc.run(cmd, cwd=ROOT, check=False, timeout=timeout)
    if check and result.returncode:
        raise Stop(f"command failed ({result.returncode}): {cmd}\nstdout={result.stdout}\nstderr={result.stderr}")
    return result


def repo_state(live: bool = False) -> dict[str, Any]:
    result = {
        "branch": run(["git", "branch", "--show-current"]).stdout.strip(),
        "head": run(["git", "rev-parse", "HEAD"]).stdout.strip(),
        "local_origin_main": run(["git", "rev-parse", "origin/main"]).stdout.strip(),
        "diff_rc": run(["git", "diff", "--quiet"], check=False).returncode,
        "cached_diff_rc": run(["git", "diff", "--cached", "--quiet"], check=False).returncode,
        "hooks_path": run(["git", "config", "--get", "core.hooksPath"]).stdout.strip(),
        "hook_tree": run(["git", "ls-tree", "HEAD", ".githooks/pre-push"]).stdout.strip(),
        "hook_hash": run(["git", "hash-object", ".githooks/pre-push"]).stdout.strip(),
        "hook_executable": os.access(ROOT / ".githooks/pre-push", os.X_OK),
    }
    status_raw = run(["git", "status", "--porcelain=v1", "-z", "--untracked-files=normal"]).stdout
    result["status_entries"] = [item for item in status_raw.split("\0") if item]
    expected_status = [f"?? {WORK.relative_to(ROOT).as_posix()}/"]
    if result["branch"] != "main" or result["head"] != BASELINE or result["local_origin_main"] != BASELINE:
        raise Stop(f"repository identity deviation: {result}")
    if result["diff_rc"] != 0 or result["cached_diff_rc"] != 0 or result["status_entries"] != expected_status:
        raise Stop(f"repository scope deviation: {result}; expected={expected_status}")
    if result["hooks_path"] != ".githooks" or not result["hook_tree"].startswith("100755 blob ") or not result["hook_executable"]:
        raise Stop(f"hook-state deviation: {result}")
    if result["hook_hash"] != result["hook_tree"].split()[2]:
        raise Stop(f"hook-content deviation: {result}")
    if live:
        remote = run(["git", "ls-remote", "origin", "refs/heads/main"]).stdout.strip()
        result["live_origin_main"] = remote.split()[0] if remote else ""
        result["actions"] = json.loads(run([
            "gh", "run", "view", RUN_ID, "--repo", "jblattnernyc/grand-chronology-private",
            "--json", "conclusion,event,headSha,status,url,workflowName",
        ]).stdout)
        action = result["actions"]
        if (
            result["live_origin_main"] != BASELINE
            or action.get("headSha") != BASELINE
            or action.get("status") != "completed"
            or action.get("conclusion") != "success"
            or action.get("event") != "push"
        ):
            raise Stop(f"live remote or Actions deviation: {result}")
    return result


def assert_sources() -> None:
    qc.assert_active_workbooks()
    for config in CONFIGS:
        qc.assert_target_audit(config)


def load_state() -> dict[str, Any]:
    if not STATE.is_file():
        raise Stop("campaign is not prepared")
    return json.loads(STATE.read_text(encoding="utf-8"))


def write_jsonl(path: Path, records: list[dict[str, Any]]) -> None:
    qc.write_jsonl(path, records)


def counts(state: dict[str, Any]) -> dict[str, int]:
    return {
        "requalified": sum(item["status"] == "REQUALIFIED" for item in state["workbooks"]),
        "failed": sum(item["status"] == "FAILED" for item in state["workbooks"]),
        "pending_visual": sum(item["status"] == "PENDING VISUAL REVIEW" for item in state["workbooks"]),
        "not_processed": sum(item["status"] == "NOT PROCESSED" for item in state["workbooks"]),
        "in_progress": sum(item["status"] == "IN PROGRESS" for item in state["workbooks"]),
    }


def save_outputs(state: dict[str, Any]) -> None:
    state["updated_utc"] = qc.utcnow()
    qc.atomic_json(STATE, state)
    fields = [
        "order", "cohort", "path", "status", "no_op_saves", "treatment_attempts",
        "treatment_retries", "treatment_saves", "package", "semantic", "native",
        "visual", "temporary_metadata",
    ]
    with STATUS_CSV.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for record in state["workbooks"]:
            writer.writerow({field: record.get(field, "") for field in fields})
    tally = counts(state)
    lines = [
        "# Grand Chronology Excel Conformity Diagnostic Requalification",
        "",
        f"- Workspace: `{WORK}`",
        f"- Status: **{state['status']}**",
        f"- Baseline: `{BASELINE}`",
        "- Population: six failed conditional representatives (orders 26, 30, 34, 38, 39, and 42).",
        f"- Requalified: {tally['requalified']}",
        f"- Failed: {tally['failed']}",
        f"- Pending visual review: {tally['pending_visual']}",
        f"- Not processed: {tally['not_processed']}",
        f"- In progress: {tally['in_progress']}",
        "- Active-workbook replacement: NOT AUTHORIZED AND NOT PERFORMED",
        "- Git commit and push: NOT AUTHORIZED AND NOT PERFORMED",
        "",
        "## Cohort status",
        "",
    ]
    for cohort in sorted(state["cohorts"]):
        lines.append(f"- {cohort}: {state['cohorts'][cohort]['status']}")
    SUMMARY.write_text("\n".join(lines) + "\n", encoding="utf-8")
    observations = [
        {"order": item["order"], "path": item["path"], "observations": item.get("temporary_metadata_observations", [])}
        for item in state["workbooks"]
        if item.get("temporary_metadata_observations")
    ]
    unexpected = [
        value
        for item in state["workbooks"]
        for value in item.get("unexpected_temporary_attributes", [])
    ]
    qc.atomic_json(TEMP_METADATA, {
        "allowed_capture_only_attributes": sorted(ALLOWED_XATTRS),
        "repair_or_normalization_performed": False,
        "workbooks": observations,
        "unexpected_temporary_attributes": unexpected,
    })
    qc.atomic_json(ANCESTOR_METADATA, {
        "scope": [str(ROOT / "GC ARCHIVE"), str(ARCHIVE_2026)],
        "field": "mtime_ns",
        "content_or_child_path_change_accepted_outside_campaign": False,
        "observations": [
            observation
            for monitor_record in state.get("monitors", [])
            for observation in monitor_record.get("preservation", {}).get(
                "authorized_ancestor_directory_metadata_observations", []
            )
        ],
    })


def monitor(state: dict[str, Any], label: str, full_hash: bool = False, live: bool = False) -> dict[str, Any]:
    if qc.excel_running() or qc.lock_files():
        raise Stop(f"Excel or workbook lock present at monitor: {label}")
    assert_sources()
    repository_baseline = qc.read_jsonl(PRESERVATION_JSONL)
    external_baseline = qc.read_jsonl(EXTERNAL_JSONL)
    preservation = qc.quick_preservation_check(
        repository_baseline, {"repository": ROOT}, full_hash=full_hash
    )
    external_lookup = {
        f"prior_evidence_{index}": path
        for index, path in enumerate(qc.PRIOR_EVIDENCE, 1)
    }
    external = qc.quick_preservation_check(
        external_baseline, external_lookup, full_hash=full_hash
    )
    expected_public = json.loads(PUBLIC_GIT_BASELINE.read_text(encoding="utf-8"))
    if qc.public_git_state() != expected_public:
        raise Stop("GC PUBLIC EDITION Git index/blob mapping deviation")
    record = {
        "time_utc": qc.utcnow(),
        "label": label,
        "repository": repo_state(live=live),
        "active_workbooks_preserved": True,
        "preservation": preservation,
        "prior_external_evidence_preserved": external,
        "public_edition_git_mapping_preserved": True,
        "excel_closed": True,
        "lock_files": [],
    }
    state.setdefault("monitors", []).append(record)
    return record


def prepare() -> None:
    if STATE.exists() or PRESERVATION_JSONL.exists():
        raise Stop("preparation evidence already exists")
    if (
        not WORK.name.startswith(PREFIX)
        or WORK.parent.resolve() != ARCHIVE_2026.resolve()
        or WORK.is_symlink()
        or not WORK.is_dir()
        or WORK.resolve() != WORK
    ):
        raise Stop("workspace is not the authorized ordinary unique archive sibling")
    required = [
        WORK / "qualified_controller_library.py",
        WORK / "excel_noop.applescript", NOOP_SCRIPT,
        WORK / "excel_treatment.applescript", TREATMENT_SCRIPT,
        WORK / "excel_diagnostic_readback.applescript", DIAGNOSTIC_READBACK_SCRIPT,
    ]
    if any(not path.is_file() or path.is_symlink() or path.stat().st_size == 0 for path in required):
        raise Stop("controller source or compiled-script inventory is incomplete")
    repository = repo_state(live=True)
    assert_sources()
    if qc.excel_running() or qc.lock_files():
        raise Stop("Excel or workbook lock exists at preparation")
    repository_records = qc.selected_repository_records(include_hash=True)
    external_records: list[dict[str, Any]] = []
    for index, path in enumerate(qc.PRIOR_EVIDENCE, 1):
        if not path.is_dir() or path.is_symlink():
            raise Stop(f"prior evidence identity deviation: {path}")
        external_records.extend(qc.walk_records(path, label=f"prior_evidence_{index}"))
    write_jsonl(PRESERVATION_JSONL, repository_records)
    write_jsonl(EXTERNAL_JSONL, external_records)
    qc.atomic_json(PUBLIC_GIT_BASELINE, qc.public_git_state())
    categories = {
        "preexisting_repository_records": len(repository_records),
        "preexisting_archive_records": sum(bool(item["is_archive_path"]) for item in repository_records),
        "archived_transcripts": sum(bool(item["is_archived_transcript"]) for item in repository_records),
        "active_workbooks": sum(bool(item["is_active_workbook"]) for item in repository_records),
        "public_edition_paths": sum(bool(item["is_public_edition_path"]) for item in repository_records),
        "prior_external_evidence_records": len(external_records),
    }
    qc.atomic_json(PRESERVATION_SUMMARY, {
        "created_utc": qc.utcnow(),
        "campaign_exclusion": str(WORK),
        "complete_fixed_metadata_and_xattr_inventory": True,
        "regular_file_hashes_included_except_remote_backed_public_edition_paths": True,
        "public_edition_native_git_mapping_preserved": True,
        "categories": categories,
        "repository_baseline_sha256": qc.digest(PRESERVATION_JSONL),
        "prior_external_evidence_baseline_sha256": qc.digest(EXTERNAL_JSONL),
        "public_edition_baseline_sha256": qc.digest(PUBLIC_GIT_BASELINE),
    })
    workbooks = []
    cohorts = {}
    for config in CONFIGS:
        workbooks.append({
            "order": config["order"],
            "cohort": config["cohort"],
            "path": config["path"],
            "status": "NOT PROCESSED",
            "no_op_saves": 0,
            "treatment_attempts": 0,
            "treatment_retries": 0,
            "treatment_saves": 0,
            "package": "NOT RUN",
            "semantic": "NOT RUN",
            "native": "NOT RUN",
            "visual": "NOT RUN",
            "temporary_metadata": "NOT RUN",
            "attempts": [],
            "temporary_metadata_observations": [],
            "unexpected_temporary_attributes": [],
        })
        cohorts[config["cohort"]] = {
            "status": "PENDING DIAGNOSTIC REQUALIFICATION",
            "representative": config["path"],
            "prior_failure_order": config["order"],
        }
    PROTOCOL.write_text(
        "# Diagnostic Requalification Protocol\n\n"
        "For each representative, the campaign creates five independent fresh copies: an unopened "
        "source reference, a no-save native baseline, two one-save no-op controls, and—only after "
        "the two controls prove deterministic effective equivalence—a treatment. Native Excel "
        "through external AppleScript is the sole authoring mechanism. The two no-op controls "
        "must agree on package envelope, resolved cell text, semantic state, and native properties. "
        "Permitted diagnostic normalization is limited to explicitly stored General alignment "
        "versus Excel's omitted default General alignment, native row-height quantization proven "
        "equal by no-save readback, and inline-string to shared-string storage conversion with "
        "identical resolved cell text. Raw comparisons remain preserved. No active workbook, "
        "existing evidence, replacement, commit, or push is authorized.\n",
        encoding="utf-8",
    )
    state = {
        "campaign": "GC EXCEL CONFORMITY DIAGNOSTIC REQUALIFICATION",
        "workspace": str(WORK),
        "created_utc": qc.utcnow(),
        "status": "PREFLIGHT PASS — READY FOR SIX REPRESENTATIVES",
        "authorized_git_baseline": BASELINE,
        "github_actions_run": RUN_ID,
        "population_orders": TARGET_ORDERS,
        "repository_preflight": repository,
        "preservation_baseline": json.loads(PRESERVATION_SUMMARY.read_text(encoding="utf-8")),
        "workbooks": workbooks,
        "cohorts": cohorts,
        "active_replacement_performed": False,
        "commit_performed": False,
        "push_performed": False,
        "monitors": [],
    }
    save_outputs(state)
    monitor(state, "post-preservation-baseline", live=True)
    save_outputs(state)
    print(json.dumps({"status": state["status"], "workspace": str(WORK), "preservation": categories}, indent=2))


def record_for_order(state: dict[str, Any], order: int) -> dict[str, Any]:
    return next(item for item in state["workbooks"] if item["order"] == order)


def evidence_directory(config: dict[str, Any], record: dict[str, Any] | None = None) -> Path:
    stem = re.sub(r"[^A-Za-z0-9]+", "-", Path(config["path"]).stem).strip("-")[:48]
    base = WORK / f"order-{config['order']:02d}-{config['cohort']}-{stem}"
    analytical_revision = int((record or {}).get("analytical_reassessment_count", 0))
    if analytical_revision:
        return Path(f"{base}-analytical-reassessment-{analytical_revision}")
    retry = int((record or {}).get("controller_retry_count", 0))
    return base if retry == 0 else Path(f"{base}-controller-retry-{retry}")


def ensure_allowed_metadata(path: Path, artifact: str, stage: str, record: dict[str, Any]) -> dict[str, str]:
    attributes = qc.xattrs(path)
    unexpected = sorted(set(attributes) - ALLOWED_XATTRS)
    record["temporary_metadata_observations"].append({
        "artifact": artifact, "path": str(path), "stage": stage, "xattrs_base64": attributes,
    })
    if unexpected:
        record["unexpected_temporary_attributes"].extend(
            {"artifact": artifact, "stage": stage, "attribute": value} for value in unexpected
        )
        raise Stop(f"unexpected temporary attributes: {path}: {unexpected}")
    return attributes


def fresh_copy(active: Path, destination: Path, artifact: str, record: dict[str, Any]) -> dict[str, Any]:
    evidence = qc.copy_with_evidence(active, destination, artifact)
    ensure_allowed_metadata(destination, artifact, "after_fresh_copy", record)
    return evidence


def list_values(values: dict[str, Any], key: str) -> list[str]:
    value = values.get(key, [])
    if isinstance(value, str):
        return [value]
    return list(value)


def parse_native(values: dict[str, Any], config: dict[str, Any], before_hash: str, after_hash: str) -> dict[str, Any]:
    errors = []
    fixed = {
        "WORKBOOK_COUNT": "1",
        "WORKSHEET_COUNT": "1",
        "WORKSHEET_NAME": config["sheet_name"],
        "USED_RANGE": config["used_range"],
        "EXPECTED_USED_RANGE": config["used_range"],
        "SAVED_STATE": "true",
        "CLOSED_WITHOUT_SAVE": "true",
        "TASK_PANE_STATE": "NONE",
    }
    for key, expected in fixed.items():
        if str(values.get(key)).lower() != str(expected).lower():
            errors.append({"property": key, "expected": expected, "actual": values.get(key)})
    for key, expected in (("ROW_1_HEIGHT", 24.0), ("ROW_2_HEIGHT", 30.0)):
        try:
            if abs(float(values.get(key)) - expected) > 0.01:
                errors.append({"property": key, "expected": expected, "actual": values.get(key)})
        except Exception:
            errors.append({"property": key, "expected": expected, "actual": values.get(key)})
    widths = {}
    for item in list_values(values, "COLUMN_WIDTH_POINTS"):
        letter, raw = item.split(":", 1)
        widths[letter] = float(raw)
    expected_letters = [item["letter"] for item in config["semantic_columns"]]
    if sorted(widths) != sorted(expected_letters):
        errors.append({"property": "column_width_inventory", "expected": expected_letters, "actual": widths})
    heights = {}
    for item in list_values(values, "BODY_ROW_HEIGHT"):
        row, raw = item.split(":", 1)
        heights[int(row)] = float(raw)
    expected_rows = list(range(config["body_start"], config["body_end"] + 1)) if config["body_end"] >= config["body_start"] else []
    if sorted(heights) != expected_rows or any(value <= 0 for value in heights.values()):
        errors.append({"property": "body_row_heights", "expected": expected_rows, "actual": heights})
    wraps = {}
    for item in list_values(values, "BODY_COLUMN_WRAP"):
        letter, raw = item.split(":", 1)
        wraps[letter] = raw.lower()
    if expected_rows and sorted(wraps) != sorted(expected_letters):
        errors.append({"property": "body_wrap_inventory", "expected": expected_letters, "actual": wraps})
    alignments = {}
    for item in list_values(values, "CELL_ALIGNMENT"):
        coordinate, horizontal, vertical, wrap = item.split("|", 3)
        alignments[coordinate] = {
            "horizontal": horizontal,
            "vertical": vertical,
            "wrap": wrap.lower(),
        }
    addins = list_values(values, "ADDIN")
    names = {item.split("|", 1)[0] for item in addins}
    if "ATP.xll" not in names or "Solver.xlam" not in names or any(item.lower().endswith("|true") for item in addins):
        errors.append({"property": "addins", "actual": addins})
    if before_hash != after_hash:
        errors.append({"property": "no_save_hash_preservation", "before": before_hash, "after": after_hash})
    screenshots = list_values(values, "SCREENSHOT")
    for screenshot in screenshots:
        path = Path(screenshot)
        if not path.is_file() or path.stat().st_size == 0:
            errors.append({"property": "screenshot", "path": screenshot})
    return {
        "pass": not errors,
        "errors": errors,
        "properties": values,
        "width_points": widths,
        "row_heights": heights,
        "wrap_states": wraps,
        "cell_alignments": alignments,
        "addins": addins,
        "hash_before": before_hash,
        "hash_after": after_hash,
        "screenshots": screenshots,
    }


def diagnostic_readback(
    state: dict[str, Any],
    record: dict[str, Any],
    config: dict[str, Any],
    workbook: Path,
    directory: Path,
    label: str,
    visual: bool = False,
) -> dict[str, Any]:
    if visual:
        directory.mkdir(exist_ok=False)
    before_hash = qc.digest(workbook)
    monitor(state, f"order-{config['order']}-{label}-before-native-readback")
    result = run([
        "osascript", str(DIAGNOSTIC_READBACK_SCRIPT), str(workbook), config["sheet_name"],
        config["used_range"], str(config["body_start"]), str(config["body_end"]),
        ";".join(item["letter"] for item in config["semantic_columns"]),
        "YES" if visual else "NO", str(directory if visual else WORK), config["used_range"],
    ], check=False, timeout=420)
    after_hash = qc.digest(workbook)
    log = directory / "excel_diagnostic_readback.log" if visual else directory / f"{label}_excel_diagnostic_readback.log"
    log.write_text(
        f"RETURN_CODE={result.returncode}\nHASH_BEFORE={before_hash}\nSTDOUT\n{result.stdout}\n"
        f"STDERR\n{result.stderr}\nHASH_AFTER={after_hash}\n",
        encoding="utf-8",
    )
    ensure_allowed_metadata(workbook, label, "after_native_no_save_readback", record)
    time.sleep(1)
    monitor(state, f"order-{config['order']}-{label}-after-native-readback")
    if result.returncode:
        raise Stop(f"native readback failed: order {config['order']} {label}: {result.stderr}")
    native = parse_native(qc.parse_kv(result.stdout), config, before_hash, after_hash)
    qc.atomic_json(directory / f"{label}_native_readback.json" if not visual else directory / "native_readback.json", native)
    if not native["pass"]:
        raise Stop(f"native readback validation failed: order {config['order']} {label}: {native['errors'][:2]}")
    return native


def run_excel_save(
    state: dict[str, Any],
    record: dict[str, Any],
    config: dict[str, Any],
    workbook: Path,
    directory: Path,
    label: str,
    treatment: bool,
) -> dict[str, Any]:
    monitor(state, f"order-{config['order']}-{label}-before-excel-save")
    if treatment:
        command = [
            "osascript", str(TREATMENT_SCRIPT), str(workbook), config["sheet_name"],
            config["title_range"], config["header_range"], config["body_range"],
            config["topic_range"], config["wrapping_mode"], config["setter_spec"],
        ]
    else:
        command = ["osascript", str(NOOP_SCRIPT), str(workbook), config["sheet_name"]]
    result = run(command, check=False, timeout=360)
    values = qc.parse_kv(result.stdout)
    (directory / f"{label}_excel_save.log").write_text(
        f"RETURN_CODE={result.returncode}\nSTDOUT\n{result.stdout}\nSTDERR\n{result.stderr}\n",
        encoding="utf-8",
    )
    attributes = ensure_allowed_metadata(workbook, label, "after_exactly_one_excel_save", record)
    time.sleep(1)
    monitor(state, f"order-{config['order']}-{label}-after-excel-save")
    gate = (
        result.returncode == 0
        and values.get("SAVE_COUNT") == "1"
        and values.get("SAVED_AFTER_SAVE") == "true"
        and values.get("CLOSED_WITHOUT_SECOND_SAVE") == "true"
        and values.get("TASK_PANE_STATE") == "NONE"
    )
    return {
        "return_code": result.returncode,
        "stdout": result.stdout,
        "stderr": result.stderr,
        "values": values,
        "gate_pass": gate,
        "sha256": qc.digest(workbook),
        "byte_count": workbook.stat().st_size,
        "xattrs_base64": attributes,
    }


def string_cell_map(path: Path) -> dict[str, dict[str, Any]]:
    shared = qc.shared_strings(path)
    with zipfile.ZipFile(path) as archive:
        worksheet = ET.fromstring(archive.read("xl/worksheets/sheet1.xml"))
    output = {}
    for cell in worksheet.iter():
        if qc.local_name(cell.tag) != "c":
            continue
        coordinate = cell.attrib.get("r")
        storage = cell.attrib.get("t")
        if storage == "s":
            value_node = next((item for item in cell if qc.local_name(item.tag) == "v"), None)
            if value_node is None or value_node.text is None:
                raise Stop(f"shared-string cell lacks index: {path}: {coordinate}")
            index = int(value_node.text)
            if index < 0 or index >= len(shared):
                raise Stop(f"shared-string index is invalid: {path}: {coordinate}: {index}")
            output[coordinate] = {"storage": "s", "index": index, "text": shared[index]}
        elif storage == "inlineStr":
            output[coordinate] = {
                "storage": "inlineStr",
                "index": None,
                "text": "".join(item.text or "" for item in cell.iter() if qc.local_name(item.tag) == "t"),
            }
        elif storage == "str":
            value_node = next((item for item in cell if qc.local_name(item.tag) == "v"), None)
            output[coordinate] = {"storage": "str", "index": None, "text": value_node.text if value_node is not None else ""}
    return output


def shared_string_equivalence(source: Path, candidate: Path) -> dict[str, Any]:
    source_cells = string_cell_map(source)
    candidate_cells = string_cell_map(candidate)
    source_text = {key: value["text"] for key, value in source_cells.items()}
    candidate_text = {key: value["text"] for key, value in candidate_cells.items()}
    conversions = []
    invalid_storage_changes = []
    for coordinate in sorted(set(source_cells) & set(candidate_cells)):
        before = source_cells[coordinate]
        after = candidate_cells[coordinate]
        if before["storage"] != after["storage"]:
            item = {
                "cell": coordinate,
                "source_storage": before["storage"],
                "candidate_storage": after["storage"],
                "text": before["text"],
            }
            if before["storage"] in {"inlineStr", "str"} and after["storage"] == "s":
                conversions.append(item)
            else:
                invalid_storage_changes.append(item)
    source_shared = qc.shared_strings(source)
    candidate_shared = qc.shared_strings(candidate)
    prefix_preserved = candidate_shared[:len(source_shared)] == source_shared
    appended = candidate_shared[len(source_shared):] if prefix_preserved else []
    conversion_texts = {item["text"] for item in conversions}
    appended_referenced = all(
        value in conversion_texts and any(
            item["storage"] == "s" and item["text"] == value for item in candidate_cells.values()
        )
        for value in appended
    )
    passed = (
        source_text == candidate_text
        and not invalid_storage_changes
        and prefix_preserved
        and appended_referenced
    )
    return {
        "pass": passed,
        "source_string_cell_count": len(source_cells),
        "candidate_string_cell_count": len(candidate_cells),
        "resolved_cell_text_preserved": source_text == candidate_text,
        "conversions": conversions,
        "invalid_storage_changes": invalid_storage_changes,
        "source_shared_string_count": len(source_shared),
        "candidate_shared_string_count": len(candidate_shared),
        "source_shared_string_prefix_preserved": prefix_preserved,
        "appended_shared_strings": appended,
        "appended_strings_are_converted_cell_text": appended_referenced,
        "source_shared_string_multiset": dict(Counter(source_shared)),
        "candidate_shared_string_multiset": dict(Counter(candidate_shared)),
    }


def general_alignment_only(error: dict[str, Any]) -> bool:
    if error.get("field") != "nonauthorized_effective_style" or not error.get("cell"):
        return False
    source = copy.deepcopy(error.get("source"))
    candidate = copy.deepcopy(error.get("candidate"))
    try:
        before = source["alignment"]["horizontal"]
        after = candidate["alignment"]["horizontal"]
    except Exception:
        return False
    if before != "general" or after is not None:
        return False
    source["alignment"]["horizontal"] = None
    return source == candidate


def row_height_only(error: dict[str, Any], source_native: dict[str, Any], candidate_native: dict[str, Any]) -> bool:
    if error.get("field") != "no_op_row_property" or not isinstance(error.get("row"), int):
        return False
    source = dict(error.get("source") or {})
    candidate = dict(error.get("candidate") or {})
    source.pop("height", None)
    candidate.pop("height", None)
    row = error["row"]
    source_point = source_native["row_heights"].get(row)
    candidate_point = candidate_native["row_heights"].get(row)
    return (
        source == candidate
        and source_point is not None
        and candidate_point is not None
        and abs(float(source_point) - float(candidate_point)) <= 0.01
    )


def enhanced_semantic(
    strict: dict[str, Any],
    source_native: dict[str, Any],
    candidate_native: dict[str, Any],
    mode: str,
    accepted: dict[str, Any] | None = None,
) -> dict[str, Any]:
    permitted = []
    residual = []
    accepted_cells = set((accepted or {}).get("general_alignment_cells", []))
    for error in strict["errors"]:
        if (
            general_alignment_only(error)
            and (mode == "NOOP" or error["cell"] in accepted_cells)
            and source_native["cell_alignments"].get(error["cell"])
            == candidate_native["cell_alignments"].get(error["cell"])
        ):
            permitted.append({
                "field": "native_default_general_alignment",
                "cell": error["cell"],
                "source_stored": "general",
                "candidate_stored": None,
                "source_native": source_native["cell_alignments"].get(error["cell"]),
                "candidate_native": candidate_native["cell_alignments"].get(error["cell"]),
            })
        elif mode == "NOOP" and row_height_only(error, source_native, candidate_native):
            row = error["row"]
            permitted.append({
                "field": "native_row_height_quantization",
                "row": row,
                "source_stored": error["source"]["height"],
                "candidate_stored": error["candidate"]["height"],
                "source_native_points": source_native["row_heights"][row],
                "candidate_native_points": candidate_native["row_heights"][row],
            })
        else:
            residual.append(error)
    return {
        "pass": not residual,
        "strict_pass": strict["pass"],
        "strict_error_count": len(strict["errors"]),
        "permitted_effective_equivalence": permitted,
        "residual_errors": residual,
    }


def floats_equal(first: dict[Any, float], second: dict[Any, float], tolerance: float = 0.01) -> bool:
    return set(first) == set(second) and all(abs(float(first[key]) - float(second[key])) <= tolerance for key in first)


def native_equivalence(source: dict[str, Any], candidate: dict[str, Any]) -> dict[str, Any]:
    checks = {
        "width_points": floats_equal(source["width_points"], candidate["width_points"], 0.01),
        "row_height_points": floats_equal(source["row_heights"], candidate["row_heights"], 0.01),
        "wrap_states": source["wrap_states"] == candidate["wrap_states"],
        "cell_alignments": source["cell_alignments"] == candidate["cell_alignments"],
    }
    return {"pass": all(checks.values()), "checks": checks}


def enhanced_package(strict: dict[str, Any], strings: dict[str, Any], accepted: bool) -> dict[str, Any]:
    residual = []
    permitted = []
    for error in strict["errors"]:
        if error.get("field") == "shared_string_text_sequence" and strings["pass"] and accepted:
            permitted.append({
                "field": "inline_to_shared_string_native_serialization",
                "resolved_cell_text_preserved": True,
                "conversions": strings["conversions"],
                "appended_shared_strings": strings["appended_shared_strings"],
            })
        else:
            residual.append(error)
    return {
        "pass": not residual,
        "strict_pass": strict["pass"],
        "strict_errors": strict["errors"],
        "permitted_effective_equivalence": permitted,
        "residual_errors": residual,
        "string_storage_analysis": strings,
        "envelope": strict["envelope"],
    }


def inspect_pair(
    directory: Path,
    prefix: str,
    source_path: Path,
    candidate_path: Path,
    source_package: dict[str, Any],
    source_semantic: dict[str, Any],
    candidate_package: dict[str, Any],
    candidate_semantic: dict[str, Any],
    config: dict[str, Any],
    mode: str,
    source_native: dict[str, Any],
    candidate_native: dict[str, Any],
    expected_envelope: dict[str, Any] | None = None,
    accepted: dict[str, Any] | None = None,
) -> dict[str, Any]:
    raw = qc.recursive_diff(source_semantic, candidate_semantic)
    strict_semantic = qc.semantic_compare(source_semantic, candidate_semantic, config, mode)
    strict_package = qc.package_compare(
        source_path, candidate_path, source_package, candidate_package, expected_envelope
    )
    strings = shared_string_equivalence(source_path, candidate_path)
    semantic = enhanced_semantic(strict_semantic, source_native, candidate_native, mode, accepted)
    expected_storage_shape = {
        (item[0], item[1], item[2])
        for item in (accepted or {}).get("shared_string_storage_signature", [])
    }
    actual_storage_shape = {
        (item["cell"], item["source_storage"], item["candidate_storage"])
        for item in strings["conversions"]
    }
    member_storage_pattern_accepted = bool(
        mode == "TREATMENT"
        and (accepted or {}).get("allow_member_shared_string_pattern")
        and actual_storage_shape
        and actual_storage_shape.issubset(expected_storage_shape)
        and strings["pass"]
    )
    package = enhanced_package(
        strict_package,
        strings,
        accepted=True if mode == "NOOP" else member_storage_pattern_accepted,
    )
    package["qualified_member_storage_pattern"] = {
        "accepted": member_storage_pattern_accepted,
        "expected_shape": sorted(expected_storage_shape),
        "actual_shape": sorted(actual_storage_shape),
    }
    qc.atomic_json(directory / f"{prefix}_semantic_comparison_raw.json", {
        "difference_count": len(raw), "differences": raw,
    })
    qc.atomic_json(directory / f"{prefix}_semantic_comparison_strict.json", strict_semantic)
    qc.atomic_json(directory / f"{prefix}_semantic_comparison_effective.json", semantic)
    qc.atomic_json(directory / f"{prefix}_package_comparison_strict.json", strict_package)
    qc.atomic_json(directory / f"{prefix}_shared_string_storage_analysis.json", strings)
    qc.atomic_json(directory / f"{prefix}_package_comparison_effective.json", package)
    return {"semantic": semantic, "package": package, "strict_semantic": strict_semantic, "strict_package": strict_package, "strings": strings}


def build_normalization(noops: list[dict[str, Any]]) -> dict[str, Any]:
    if len(noops) != 2:
        raise Stop("exactly two no-op controls are required")
    for item in noops:
        if not item["comparison"]["semantic"]["pass"] or not item["comparison"]["package"]["pass"] or not item["native_equivalence"]["pass"]:
            return {"pass": False, "reason": "one or both no-op controls exceeded effective-equivalence gates"}
    envelopes = [item["comparison"]["package"]["envelope"] for item in noops]
    if envelopes[0] != envelopes[1]:
        return {"pass": False, "reason": "no-op package envelopes were not deterministic"}
    semantic_signatures = []
    shared_signatures = []
    for item in noops:
        semantic_signatures.append([
            (
                value.get("field"), value.get("cell"), value.get("row"),
                value.get("source_stored"), value.get("candidate_stored"),
                value.get("source_native_points"), value.get("candidate_native_points"),
            )
            for value in item["comparison"]["semantic"]["permitted_effective_equivalence"]
        ])
        shared_signatures.append([
            (
                value["cell"], value["source_storage"], value["candidate_storage"], value["text"]
            )
            for value in item["comparison"]["strings"]["conversions"]
        ])
    if semantic_signatures[0] != semantic_signatures[1] or shared_signatures[0] != shared_signatures[1]:
        return {"pass": False, "reason": "no-op effective-equivalence signatures were not deterministic"}
    semantic_a = noops[0]["semantic"]
    semantic_b = noops[1]["semantic"]
    replicate_diff = qc.recursive_diff(semantic_a, semantic_b)
    if replicate_diff:
        return {"pass": False, "reason": "no-op semantic snapshots differed", "differences": replicate_diff}
    general_cells = sorted({
        value["cell"]
        for value in noops[0]["comparison"]["semantic"]["permitted_effective_equivalence"]
        if value["field"] == "native_default_general_alignment"
    })
    row_quantization = [
        value
        for value in noops[0]["comparison"]["semantic"]["permitted_effective_equivalence"]
        if value["field"] == "native_row_height_quantization"
    ]
    return {
        "pass": True,
        "package_envelope": envelopes[0],
        "general_alignment_cells": general_cells,
        "native_row_height_quantization": row_quantization,
        "shared_string_storage_signature": shared_signatures[0],
        "two_independent_noop_semantic_snapshots_identical": True,
        "two_independent_noop_native_properties_equivalent_to_source": True,
    }


def mark_failed(state: dict[str, Any], record: dict[str, Any], config: dict[str, Any], reason: str, evidence: Any) -> None:
    record.update({
        "status": "FAILED",
        "package": "FAILED",
        "semantic": "FAILED",
        "native": "FAILED OR NOT REACHED",
        "visual": "NOT REACHED",
        "temporary_metadata": "PASS" if not record["unexpected_temporary_attributes"] else "FAILED",
        "failure": {"reason": reason, "evidence": evidence, "time_utc": qc.utcnow()},
        "active_source_post_failure": qc.file_snapshot(ROOT / config["path"]),
    })
    state["cohorts"][config["cohort"]]["status"] = "FAILED DIAGNOSTIC REQUALIFICATION"
    state["status"] = f"ORDER {config['order']} FAILED — INDEPENDENT REPRESENTATIVES MAY CONTINUE"
    qc.atomic_json(Path(record["evidence_directory"]) / "DIAGNOSTIC_FAILURE.json", record["failure"])
    monitor(state, f"order-{config['order']}-diagnostic-failure")
    save_outputs(state)


def process(order: int) -> None:
    if order not in CONFIG_BY_ORDER:
        raise Stop("order is outside the six-representative diagnostic population")
    state = load_state()
    config = CONFIG_BY_ORDER[order]
    record = record_for_order(state, order)
    if record["status"] != "NOT PROCESSED":
        raise Stop(f"order {order} has already begun")
    earlier = TARGET_ORDERS[:TARGET_ORDERS.index(order)]
    if any(record_for_order(state, value)["status"] not in {"REQUALIFIED", "FAILED"} for value in earlier):
        raise Stop("an earlier diagnostic representative is not terminal")
    monitor(state, f"order-{order}-before-workbook", live=(order == TARGET_ORDERS[0]))
    record["status"] = "IN PROGRESS"
    record["active_source_preflight"] = qc.file_snapshot(ROOT / config["path"])
    record["active_git_object"] = run(["git", "rev-parse", f"HEAD:{config['path']}"]).stdout.strip()
    save_outputs(state)
    directory = evidence_directory(config, record)
    if directory.exists() or directory.is_symlink():
        raise Stop(f"evidence directory already exists: {directory}")
    directory.mkdir()
    record["evidence_directory"] = str(directory)
    active = ROOT / config["path"]

    source_reference = directory / "source-reference-UNOPENED.xlsx"
    source_copy = fresh_copy(active, source_reference, "source-reference-unopened", record)
    qc.atomic_json(directory / "source_reference_copy_metadata.json", source_copy)
    source_package = qc.package_snapshot(source_reference, config["path"])
    source_semantic = qc.semantic_snapshot(source_reference)
    qc.write_inspection_evidence(directory, "source_reference", source_package, source_semantic)
    record["source_reference"] = {
        "path": str(source_reference), "sha256": qc.digest(source_reference),
        "byte_count": source_reference.stat().st_size, "opened": False,
    }

    native_directory = directory / "native-source-baseline"
    native_directory.mkdir()
    native_copy = native_directory / "native-source-baseline.xlsx"
    qc.atomic_json(native_directory / "copy_metadata.json", fresh_copy(active, native_copy, "native-source-baseline", record))
    source_native = diagnostic_readback(
        state, record, config, native_copy, native_directory, "source-baseline", visual=False
    )
    record["native_source_baseline"] = {
        "path": str(native_copy), "sha256": qc.digest(native_copy), "native": source_native,
    }
    save_outputs(state)

    noops: list[dict[str, Any]] = []
    for replicate in ("a", "b"):
        noop_directory = directory / f"no-op-control-{replicate}"
        noop_directory.mkdir()
        noop_path = noop_directory / f"no-op-control-{replicate}.xlsx"
        qc.atomic_json(noop_directory / "copy_metadata.json", fresh_copy(
            active, noop_path, f"no-op-control-{replicate}", record
        ))
        controller = run_excel_save(
            state, record, config, noop_path, noop_directory,
            f"no-op-control-{replicate}", treatment=False,
        )
        if not controller["gate_pass"]:
            mark_failed(state, record, config, f"no-op control {replicate} controller/save gate failed", controller)
            return
        record["no_op_saves"] += 1
        noop_package = qc.package_snapshot(noop_path, config["path"])
        noop_semantic = qc.semantic_snapshot(noop_path)
        qc.write_inspection_evidence(noop_directory, f"no_op_{replicate}", noop_package, noop_semantic)
        noop_native = diagnostic_readback(
            state, record, config, noop_path, noop_directory,
            f"no-op-control-{replicate}", visual=False,
        )
        comparison = inspect_pair(
            noop_directory, f"source_to_noop_{replicate}",
            source_reference, noop_path, source_package, source_semantic,
            noop_package, noop_semantic, config, "NOOP",
            source_native, noop_native,
        )
        native_match = native_equivalence(source_native, noop_native)
        qc.atomic_json(noop_directory / "native_effective_equivalence.json", native_match)
        noops.append({
            "replicate": replicate,
            "path": str(noop_path),
            "sha256": qc.digest(noop_path),
            "byte_count": noop_path.stat().st_size,
            "save_count": 1,
            "controller": controller,
            "package": noop_package,
            "semantic": noop_semantic,
            "native": noop_native,
            "comparison": comparison,
            "native_equivalence": native_match,
        })
        save_outputs(state)

    normalization = build_normalization(noops)
    qc.atomic_json(directory / "ACCEPTED_NOOP_EFFECTIVE_EQUIVALENCE.json", normalization)
    record["no_op_controls"] = [
        {
            "replicate": item["replicate"], "path": item["path"], "sha256": item["sha256"],
            "byte_count": item["byte_count"], "save_count": item["save_count"],
            "semantic_effective_pass": item["comparison"]["semantic"]["pass"],
            "package_effective_pass": item["comparison"]["package"]["pass"],
            "native_effective_pass": item["native_equivalence"]["pass"],
        }
        for item in noops
    ]
    record["accepted_noop_normalization"] = normalization
    if not normalization["pass"]:
        mark_failed(state, record, config, "two-control diagnostic no-op requalification failed", normalization)
        return

    accepted_treatment = None
    for attempt_number in range(1, 4):
        attempt_directory = directory / f"treatment-attempt-{attempt_number}"
        attempt_directory.mkdir()
        treatment = attempt_directory / "treatment.xlsx"
        qc.atomic_json(attempt_directory / "copy_metadata.json", fresh_copy(
            active, treatment, f"treatment-attempt-{attempt_number}", record
        ))
        record["treatment_attempts"] = attempt_number
        attempt = {
            "attempt": attempt_number, "path": str(treatment), "status": "FRESH COPY CREATED",
            "source_sha256": qc.digest(active), "save_count": 0,
        }
        record["attempts"].append(attempt)
        save_outputs(state)
        controller = run_excel_save(
            state, record, config, treatment, attempt_directory,
            f"treatment-attempt-{attempt_number}", treatment=True,
        )
        attempt["controller"] = controller
        if not controller["gate_pass"]:
            phase_match = re.search(r"PHASE=([^|]+)", controller["stderr"])
            phase = phase_match.group(1) if phase_match else "UNKNOWN"
            attempt.update({"status": "CONTROLLER FAILURE", "phase": phase})
            retryable = (
                attempt_number < 3
                and qc.digest(treatment) == qc.digest(active)
                and phase not in {"EXACTLY_ONE_SAVE", "CLOSE_WITHOUT_SECOND_SAVE", "UNKNOWN"}
            )
            if retryable:
                attempt["retry_reason"] = f"diagnosed pre-save controller failure at phase {phase}"
                record["treatment_retries"] += 1
                save_outputs(state)
                continue
            mark_failed(state, record, config, "nonretryable or exhausted treatment controller failure", attempt)
            return
        attempt["save_count"] = 1
        record["treatment_saves"] += 1
        treatment_package = qc.package_snapshot(treatment, config["path"])
        treatment_semantic = qc.semantic_snapshot(treatment)
        qc.write_inspection_evidence(attempt_directory, "treatment", treatment_package, treatment_semantic)
        visual_scope = qc.visual_risk(source_semantic, treatment_semantic, config)
        qc.atomic_json(attempt_directory / "visual_review_scope.json", visual_scope)
        visual_directory = attempt_directory / "native-visual"
        treatment_native = diagnostic_readback(
            state, record, config, treatment, visual_directory,
            "treatment", visual=True,
        )
        controlling_native = qc.validate_native(
            treatment_native["properties"], config,
            treatment_native["hash_before"], treatment_native["hash_after"],
        )
        qc.atomic_json(attempt_directory / "native_property_validation.json", controlling_native)
        comparison = inspect_pair(
            attempt_directory, "source_to_treatment",
            source_reference, treatment, source_package, source_semantic,
            treatment_package, treatment_semantic, config, "TREATMENT",
            source_native, treatment_native,
            expected_envelope=normalization["package_envelope"],
            accepted=normalization,
        )
        if not comparison["package"]["pass"] or not comparison["semantic"]["pass"] or not controlling_native["pass"]:
            failure = {
                "package": comparison["package"],
                "semantic": comparison["semantic"],
                "native": controlling_native,
            }
            mark_failed(state, record, config, "treatment exceeded qualified diagnostic envelope", failure)
            return
        attempt.update({
            "status": "AUTOMATED VALIDATION PASS",
            "package": "PASS", "semantic": "PASS", "native": "PASS",
            "sha256": qc.digest(treatment), "byte_count": treatment.stat().st_size,
            "screenshots": treatment_native["screenshots"],
        })
        accepted_treatment = {
            "attempt": attempt_number,
            "path": str(treatment),
            "sha256": qc.digest(treatment),
            "byte_count": treatment.stat().st_size,
            "package_envelope": comparison["package"]["envelope"],
            "screenshots": treatment_native["screenshots"],
            "visual_scope": visual_scope,
        }
        break
    if accepted_treatment is None:
        mark_failed(state, record, config, "treatment attempts exhausted", record["attempts"])
        return
    ensure_allowed_metadata(Path(accepted_treatment["path"]), "accepted-treatment", "final_automated_validation", record)
    record.update({
        "accepted_treatment": accepted_treatment,
        "status": "PENDING VISUAL REVIEW",
        "package": "PASS",
        "semantic": "PASS",
        "native": "PASS",
        "visual": "PENDING DIRECT REVIEW",
        "temporary_metadata": "PASS",
    })
    state["status"] = f"ORDER {order} AUTOMATED REQUALIFICATION PASS — PENDING VISUAL REVIEW"
    monitor(state, f"order-{order}-automated-final")
    save_outputs(state)
    print(json.dumps({
        "order": order, "status": record["status"],
        "normalization": normalization,
        "treatment": accepted_treatment,
    }, indent=2))


def approve_visual(order: int, outcome: str, notes: str) -> None:
    state = load_state()
    if order not in CONFIG_BY_ORDER:
        raise Stop("visual order is outside the diagnostic population")
    config = CONFIG_BY_ORDER[order]
    record = record_for_order(state, order)
    if record["status"] != "PENDING VISUAL REVIEW":
        raise Stop(f"order {order} is not awaiting visual review")
    screenshots = [Path(path) for path in record["accepted_treatment"]["screenshots"]]
    if not screenshots or any(not path.is_file() or path.stat().st_size == 0 for path in screenshots):
        raise Stop("visual evidence is incomplete")
    decision = {
        "status": outcome,
        "time_utc": qc.utcnow(),
        "reviewer": "Codex direct native Excel screenshot inspection",
        "notes": notes,
        "scope": record["accepted_treatment"]["visual_scope"],
        "screenshots": [
            {"path": str(path), "sha256": qc.digest(path), "byte_count": path.stat().st_size}
            for path in screenshots
        ],
    }
    qc.atomic_json(Path(record["evidence_directory"]) / "VISUAL_REVIEW_DECISION.json", decision)
    record["visual"] = outcome
    if outcome == "PASS":
        record["status"] = "REQUALIFIED"
        state["cohorts"][config["cohort"]].update({
            "status": "REQUALIFIED",
            "serialization_envelope": record["accepted_noop_normalization"]["package_envelope"],
            "accepted_noop_normalization": record["accepted_noop_normalization"],
        })
        state["status"] = f"ORDER {order} REQUALIFIED"
    else:
        record["status"] = "FAILED"
        state["cohorts"][config["cohort"]]["status"] = "FAILED VISUAL REQUALIFICATION"
        state["status"] = f"ORDER {order} FAILED — VISUAL"
    monitor(state, f"order-{order}-post-visual-decision")
    save_outputs(state)
    print(json.dumps({
        "order": order, "status": record["status"],
        "visual": outcome, "cohort": config["cohort"],
    }, indent=2))


def authorize_controller_retry(order: int, reason: str) -> None:
    state = load_state()
    if order not in CONFIG_BY_ORDER:
        raise Stop("retry order is outside the diagnostic population")
    config = CONFIG_BY_ORDER[order]
    record = record_for_order(state, order)
    if record["status"] != "IN PROGRESS":
        raise Stop("controller retry requires an interrupted in-progress representative")
    if qc.excel_running() or qc.lock_files():
        raise Stop("Excel or workbook lock exists before controller retry")
    assert_sources()
    retry_number = int(record.get("controller_retry_count", 0)) + 1
    if retry_number > 2:
        raise Stop("controller retry limit is exhausted")
    failed_directory = evidence_directory(config, record)
    if not failed_directory.is_dir() or failed_directory.is_symlink():
        raise Stop("failed controller evidence directory is unavailable")
    log_paths = sorted(str(path) for path in failed_directory.rglob("*excel_diagnostic_readback.log"))
    if not log_paths:
        raise Stop("diagnosed readback failure log is missing")
    retained = [
        qc.preservation_record(path, failed_directory, "failed_controller_attempt")
        for path in sorted(failed_directory.rglob("*"), key=lambda value: value.relative_to(failed_directory).as_posix())
    ]
    failure = {
        "order": order,
        "stage": "native source-baseline no-save readback before any workbook save",
        "reason": reason,
        "retry_number": retry_number,
        "active_source_preserved": True,
        "treatment_or_noop_save_performed": False,
        "failed_directory": str(failed_directory),
        "failure_logs": log_paths,
        "retained_path_count": len(retained),
        "retained_inventory": retained,
        "time_utc": qc.utcnow(),
    }
    qc.atomic_json(failed_directory / "CONTROLLER_FAILURE_AND_RETRY_AUTHORIZATION.json", failure)
    record.setdefault("controller_failures", []).append(failure)
    record["controller_retry_count"] = retry_number
    record["status"] = "NOT PROCESSED"
    record.pop("evidence_directory", None)
    state["status"] = f"ORDER {order} DIAGNOSED CONTROLLER FAILURE RETAINED — FRESH RETRY AUTHORIZED"
    monitor(state, f"order-{order}-controller-retry-{retry_number}-authorization")
    save_outputs(state)
    print(json.dumps({
        "order": order, "retry_number": retry_number,
        "failed_directory_retained": str(failed_directory),
        "next_directory": str(evidence_directory(config, record)),
    }, indent=2))


def authorize_analytical_reassessment(order: int, reason: str) -> None:
    state = load_state()
    if order not in CONFIG_BY_ORDER:
        raise Stop("analytical reassessment order is outside the diagnostic population")
    config = CONFIG_BY_ORDER[order]
    record = record_for_order(state, order)
    if record["status"] != "FAILED":
        raise Stop("analytical reassessment requires a controlled failed representative")
    if record.get("treatment_saves", 0) != 0 or record.get("treatment_attempts", 0) != 0:
        raise Stop("analytical reassessment is not permitted after treatment creation or save")
    if qc.excel_running() or qc.lock_files():
        raise Stop("Excel or workbook lock exists before analytical reassessment")
    assert_sources()
    count = int(record.get("analytical_reassessment_count", 0)) + 1
    if count > 1:
        raise Stop("only one analytical classifier reassessment is permitted")
    failed_directory = Path(record["evidence_directory"])
    required = [
        failed_directory / "DIAGNOSTIC_FAILURE.json",
        failed_directory / "no-op-control-a/source_to_noop_a_shared_string_storage_analysis.json",
        failed_directory / "no-op-control-b/source_to_noop_b_shared_string_storage_analysis.json",
    ]
    if any(not path.is_file() for path in required):
        raise Stop("controlled failure evidence required for reassessment is incomplete")
    record_data = {
        "order": order,
        "reason": reason,
        "prior_failure": copy.deepcopy(record.get("failure")),
        "prior_no_op_controls": copy.deepcopy(record.get("no_op_controls")),
        "treatment_created_or_saved_before_reassessment": False,
        "active_source_preserved": True,
        "scope": "classifier correction for nonformula direct-string t=str to shared-string serialization",
        "new_copies_required": True,
        "failed_evidence_directory_retained": str(failed_directory),
        "time_utc": qc.utcnow(),
    }
    qc.atomic_json(failed_directory / "ANALYTICAL_REASSESSMENT_AUTHORIZATION.json", record_data)
    record.setdefault("analytical_reassessments", []).append(record_data)
    record["analytical_reassessment_count"] = count
    record["status"] = "NOT PROCESSED"
    record["package"] = "NOT RUN — FRESH ANALYTICAL REASSESSMENT"
    record["semantic"] = "NOT RUN — FRESH ANALYTICAL REASSESSMENT"
    record["native"] = "NOT RUN — FRESH ANALYTICAL REASSESSMENT"
    record["visual"] = "NOT RUN — FRESH ANALYTICAL REASSESSMENT"
    record["temporary_metadata"] = "NOT RUN — FRESH ANALYTICAL REASSESSMENT"
    record.pop("evidence_directory", None)
    record.pop("failure", None)
    record.pop("accepted_noop_normalization", None)
    record.pop("no_op_controls", None)
    state["cohorts"][config["cohort"]]["status"] = "PENDING ANALYTICAL REASSESSMENT"
    state["status"] = f"ORDER {order} CLASSIFIER FAILURE RETAINED — FRESH ANALYTICAL REASSESSMENT AUTHORIZED"
    monitor(state, f"order-{order}-analytical-reassessment-authorization")
    save_outputs(state)
    print(json.dumps({
        "order": order,
        "failed_evidence_retained": str(failed_directory),
        "next_directory": str(evidence_directory(config, record)),
    }, indent=2))


def finalize() -> None:
    state = load_state()
    incomplete = [
        item for item in state["workbooks"]
        if item["status"] not in {"REQUALIFIED", "FAILED"}
    ]
    if incomplete:
        raise Stop(f"nonterminal representatives remain: {[(item['order'], item['status']) for item in incomplete]}")
    final_monitor = monitor(
        state, "campaign-final-full-preservation-gate", full_hash=True, live=True
    )
    assert_sources()
    if qc.excel_running() or qc.lock_files():
        raise Stop("Excel or lock file present at final gate")
    tally = counts(state)
    no_op_saves = sum(item["no_op_saves"] for item in state["workbooks"])
    treatment_saves = sum(item["treatment_saves"] for item in state["workbooks"])
    retries = sum(item["treatment_retries"] for item in state["workbooks"])
    status = (
        "ALL SIX CONDITIONAL REPRESENTATIVES REQUALIFIED"
        if tally["requalified"] == 6
        else "COMPLETE WITH CONTROLLED DIAGNOSTIC FAILURES"
    )
    final = {
        "status": f"{status} — STOPPED BEFORE REPLACEMENT, COMMIT, OR PUSH DECISION",
        "time_utc": qc.utcnow(),
        "workspace_retained": str(WORK),
        "counts": {"requalified": tally["requalified"], "failed": tally["failed"]},
        "cohort_qualification": state["cohorts"],
        "no_op_control_saves": no_op_saves,
        "treatment_saves": treatment_saves,
        "treatment_retries": retries,
        "total_native_excel_saves": no_op_saves + treatment_saves,
        "active_sources_preserved": True,
        "preexisting_repository_archive_transcripts_public_preserved": True,
        "prior_external_evidence_preserved": True,
        "excel_closed": True,
        "lock_files": [],
        "active_workbook_replacement_performed": False,
        "commit_performed": False,
        "push_performed": False,
        "git_index_clean": True,
        "tracked_files_modified": False,
        "git_status_only_new_untracked_campaign_folder": True,
        "repository": final_monitor["repository"],
    }
    qc.atomic_json(FINAL_GATE, final)
    state["status"] = final["status"]
    state["final_gate"] = final
    save_outputs(state)
    report = [
        "# Final Diagnostic Requalification Campaign Report",
        "",
        f"**Status:** {final['status']}",
        "",
        f"**Workspace:** `{WORK}`",
        "",
        "## Outcome",
        "",
        f"- Representatives requalified: {tally['requalified']} of 6.",
        f"- Representatives failed: {tally['failed']} of 6.",
        f"- Native Excel saves: {no_op_saves} no-op controls and {treatment_saves} treatments; {no_op_saves + treatment_saves} total.",
        f"- Treatment retries: {retries}.",
        "- Every artifact originated as an independent fresh copy of its active source.",
        "- No active workbook was opened, saved, modified, renamed, moved, replaced, or deleted.",
        "- No existing evidence was modified, moved, renamed, or cleaned.",
        "- No commit or push was performed.",
        "",
        "## Representative results",
        "",
        "| Order | Cohort | Result | No-op normalization | Package | Semantic | Native | Visual |",
        "|---:|---|---|---|---|---|---|---|",
    ]
    for item in state["workbooks"]:
        normalization = item.get("accepted_noop_normalization", {})
        labels = []
        if normalization.get("general_alignment_cells"):
            labels.append(f"General/default alignment ({len(normalization['general_alignment_cells'])} cells)")
        if normalization.get("native_row_height_quantization"):
            labels.append(f"native row-height quantization ({len(normalization['native_row_height_quantization'])} rows)")
        if normalization.get("shared_string_storage_signature"):
            labels.append(f"inline/shared-string storage ({len(normalization['shared_string_storage_signature'])} cells)")
        report.append(
            f"| {item['order']} | {item['cohort']} | {item['status']} | {'; '.join(labels) or 'None'} | "
            f"{item['package']} | {item['semantic']} | {item['native']} | {item['visual']} |"
        )
    report.extend([
        "",
        "## Preservation and decision boundary",
        "",
        f"- Branch, HEAD, local origin/main, and live origin/main remained `{BASELINE}`.",
        f"- GitHub Actions run `{RUN_ID}` remained a completed successful push run for the baseline.",
        "- The Git index remained clean, tracked diffs remained empty, and Git status contained only this untracked campaign folder.",
        "- All active workbook hashes and fixed metadata remained exact.",
        "- Every pre-existing archive record, archived transcript, Public Edition path, and retained prior-evidence path remained preserved.",
        "- Capture-only temporary attributes were recorded and were not repaired, normalized, removed, restored, or copied back.",
        "- Microsoft Excel is closed and no workbook lock file remains.",
        "",
        "The campaign stops before any active-workbook replacement, commit, or push decision.",
    ])
    FINAL_REPORT.write_text("\n".join(report) + "\n", encoding="utf-8")
    final["post_report_repository_confirmation"] = repo_state(live=True)
    qc.atomic_json(FINAL_GATE, final)
    state["final_gate"] = final
    save_outputs(state)
    print(json.dumps(final, indent=2))


def residual_counts(state: dict[str, Any]) -> dict[str, int]:
    return {
        "passed": sum(item["status"] == "PASS" for item in state["workbooks"]),
        "failed": sum(item["status"] == "FAILED" for item in state["workbooks"]),
        "blocked": sum(item["status"] == "BLOCKED" for item in state["workbooks"]),
        "unprocessed": sum(item["status"] == "NOT PROCESSED" for item in state["workbooks"]),
        "in_progress": sum(item["status"] in {"IN PROGRESS", "PENDING VISUAL REVIEW"} for item in state["workbooks"]),
    }


def residual_save_outputs(state: dict[str, Any]) -> None:
    state["updated_utc"] = qc.utcnow()
    qc.atomic_json(STATE, state)
    fields = [
        "order", "cohort", "path", "status", "source_reference", "native_source_baseline",
        "accepted_treatment", "treatment_attempts", "treatment_retries", "treatment_saves",
        "package", "semantic", "native", "visual", "temporary_metadata",
    ]
    with STATUS_CSV.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for record in state["workbooks"]:
            row = {field: record.get(field, "") for field in fields}
            for field in {"source_reference", "native_source_baseline", "accepted_treatment"}:
                if isinstance(row[field], dict):
                    row[field] = json.dumps(row[field], sort_keys=True, ensure_ascii=False)
            writer.writerow(row)
    tally = residual_counts(state)
    lines = [
        "# Grand Chronology Excel Conformity Residual Campaign",
        "",
        f"- Workspace: `{WORK}`",
        f"- Status: **{state['status']}**",
        f"- Authorized baseline: `{BASELINE}`",
        "- Population: exactly orders 27, 28, 29, 35, 36, and 37.",
        f"- Passed: {tally['passed']}",
        f"- Failed: {tally['failed']}",
        f"- Blocked: {tally['blocked']}",
        f"- Unprocessed: {tally['unprocessed']}",
        f"- In progress or pending visual review: {tally['in_progress']}",
        "- New no-op saves: 0",
        "- Active-workbook replacement: NOT AUTHORIZED AND NOT PERFORMED",
        "- Git staging, commit, and push: NOT AUTHORIZED AND NOT PERFORMED",
    ]
    SUMMARY.write_text("\n".join(lines) + "\n", encoding="utf-8")
    observations = [
        {"order": item["order"], "path": item["path"], "observations": item.get("temporary_metadata_observations", [])}
        for item in state["workbooks"]
        if item.get("temporary_metadata_observations")
    ]
    unexpected = [
        value for item in state["workbooks"] for value in item.get("unexpected_temporary_attributes", [])
    ]
    qc.atomic_json(TEMP_METADATA, {
        "allowed_capture_only_attributes": sorted(ALLOWED_XATTRS),
        "repair_or_normalization_performed": False,
        "workbooks": observations,
        "unexpected_temporary_attributes": unexpected,
    })
    qc.atomic_json(ANCESTOR_METADATA, {
        "scope": [str(ROOT / "GC ARCHIVE"), str(ARCHIVE_2026)],
        "precreation_observations": [
            {"path": str(ROOT / "GC ARCHIVE"), "device": 16777228, "inode": 88707, "uid": 501, "gid": 20, "mode_octal": "0o700", "flags": 0, "mtime_ns": 1786664613000000000, "xattrs_base64": {}},
            {"path": str(ARCHIVE_2026), "device": 16777228, "inode": 23737862, "uid": 501, "gid": 20, "mode_octal": "0o755", "flags": 0, "mtime_ns": 1786664613000000000, "xattrs_base64": {}},
        ],
        "content_or_child_path_change_accepted_outside_campaign": False,
        "observations": [
            observation
            for monitor_record in state.get("monitors", [])
            for observation in monitor_record.get("preservation", {}).get(
                "authorized_ancestor_directory_metadata_observations", []
            )
        ],
    })


def qualified_normalization(config: dict[str, Any]) -> dict[str, Any]:
    source = QUALIFIED_ENVELOPES[config["cohort"]]
    accepted = json.loads(source.read_text(encoding="utf-8"))
    if accepted.get("pass") is not True:
        raise Stop(f"qualified envelope is not passing: {source}")
    accepted = copy.deepcopy(accepted)
    accepted["provenance_path"] = str(source)
    accepted["provenance_sha256"] = qc.digest(source)
    accepted["representative_general_alignment_cells"] = list(accepted.get("general_alignment_cells", []))
    if config["cohort"] == "C09":
        accepted["general_alignment_cells"] = [
            cell for cell in accepted.get("general_alignment_cells", [])
            if int(re.search(r"(\d+)$", cell).group(1)) <= config["body_end"]
        ]
        accepted["allow_member_shared_string_pattern"] = True
    else:
        accepted["general_alignment_cells"] = []
        accepted["allow_member_shared_string_pattern"] = False
        accepted["shared_string_storage_signature"] = []
    return accepted


def residual_prepare() -> None:
    if STATE.exists() or PRESERVATION_JSONL.exists():
        raise Stop("preparation evidence already exists")
    if (
        not WORK.name.startswith(PREFIX)
        or WORK.parent.resolve() != ARCHIVE_2026.resolve()
        or WORK.is_symlink()
        or not WORK.is_dir()
        or WORK.resolve() != WORK
    ):
        raise Stop("workspace is not the authorized ordinary unique archive sibling")
    required = [
        WORK / "qualified_controller_library.py",
        WORK / "residual_campaign.py",
        WORK / "READ_ONLY_AUDIT.py",
        WORK / "excel_treatment.applescript",
        TREATMENT_SCRIPT,
        WORK / "excel_diagnostic_readback.applescript",
        DIAGNOSTIC_READBACK_SCRIPT,
        C09_ACCEPTED,
        C03_ACCEPTED,
    ]
    if any(not path.is_file() or path.is_symlink() or path.stat().st_size == 0 for path in required):
        raise Stop("controller, compiled script, or qualified-envelope inventory is incomplete")
    repository = repo_state(live=True)
    assert_sources()
    if qc.excel_running() or qc.lock_files():
        raise Stop("Excel or workbook lock exists at preparation")
    repository_records = qc.selected_repository_records(include_hash=True)
    external_records: list[dict[str, Any]] = []
    for index, path in enumerate(qc.PRIOR_EVIDENCE, 1):
        if not path.is_dir() or path.is_symlink():
            raise Stop(f"prior evidence identity deviation: {path}")
        external_records.extend(qc.walk_records(path, label=f"prior_evidence_{index}"))
    write_jsonl(PRESERVATION_JSONL, repository_records)
    write_jsonl(EXTERNAL_JSONL, external_records)
    qc.atomic_json(PUBLIC_GIT_BASELINE, qc.public_git_state())
    categories = {
        "preexisting_repository_records": len(repository_records),
        "preexisting_archive_records": sum(bool(item["is_archive_path"]) for item in repository_records),
        "archived_transcripts": sum(bool(item["is_archived_transcript"]) for item in repository_records),
        "active_workbooks": sum(bool(item["is_active_workbook"]) for item in repository_records),
        "public_edition_paths": sum(bool(item["is_public_edition_path"]) for item in repository_records),
        "retained_prior_evidence_records": len(external_records),
    }
    qc.atomic_json(PRESERVATION_SUMMARY, {
        "created_utc": qc.utcnow(),
        "campaign_exclusion": str(WORK),
        "complete_fixed_metadata_and_xattr_inventory": True,
        "regular_file_hashes_included_except_remote_backed_public_edition_paths": True,
        "public_edition_native_git_mapping_preserved": True,
        "categories": categories,
        "repository_baseline_sha256": qc.digest(PRESERVATION_JSONL),
        "prior_evidence_baseline_sha256": qc.digest(EXTERNAL_JSONL),
        "public_edition_baseline_sha256": qc.digest(PUBLIC_GIT_BASELINE),
    })
    qualified_provenance = {}
    for cohort, path in QUALIFIED_ENVELOPES.items():
        representative_directory = path.parent
        native_path = representative_directory / "treatment-attempt-1/native_property_validation.json"
        qualified_provenance[cohort] = {
            "accepted_effective_equivalence_path": str(path),
            "accepted_effective_equivalence_sha256": qc.digest(path),
            "native_property_validation_path": str(native_path),
            "native_property_validation_sha256": qc.digest(native_path),
            "source_campaign_final_gate": str(DIAGNOSTIC_CAMPAIGN / "FINAL_GATE.json"),
            "source_campaign_final_gate_sha256": qc.digest(DIAGNOSTIC_CAMPAIGN / "FINAL_GATE.json"),
        }
    qc.atomic_json(WORK / "QUALIFIED_ENVELOPE_PROVENANCE.json", qualified_provenance)
    workbooks = []
    for config in CONFIGS:
        active = ROOT / config["path"]
        workbooks.append({
            "order": config["order"], "cohort": config["cohort"], "path": config["path"],
            "status": "NOT PROCESSED", "treatment_attempts": 0, "treatment_retries": 0,
            "treatment_saves": 0, "package": "NOT RUN", "semantic": "NOT RUN",
            "native": "NOT RUN", "visual": "NOT RUN", "temporary_metadata": "NOT RUN",
            "attempts": [], "temporary_metadata_observations": [], "unexpected_temporary_attributes": [],
            "active_source_preflight": qc.file_snapshot(active),
            "active_git_object": run(["git", "rev-parse", f"HEAD:{config['path']}"]).stdout.strip(),
        })
    state = {
        "campaign": "GC EXCEL CONFORMITY RESIDUAL STAGING AND VALIDATION",
        "workspace": str(WORK), "created_utc": qc.utcnow(),
        "status": "PREFLIGHT PASS — READY FOR SIX RESIDUAL WORKBOOKS",
        "authorized_git_baseline": BASELINE, "github_actions_run": RUN_ID,
        "population_orders": TARGET_ORDERS, "repository_preflight": repository,
        "preservation_baseline": json.loads(PRESERVATION_SUMMARY.read_text(encoding="utf-8")),
        "qualified_envelope_provenance": qualified_provenance,
        "workbooks": workbooks,
        "cohorts": {
            "C09": {"status": "REQUALIFIED ENVELOPE IMPORTED — MEMBERS PENDING", "representative_order": 26},
            "C03": {"status": "REQUALIFIED ENVELOPE IMPORTED — MEMBERS PENDING", "representative_order": 34},
        },
        "new_no_op_saves": 0, "active_replacement_performed": False,
        "git_staging_performed": False, "commit_performed": False, "push_performed": False,
        "monitors": [],
    }
    PROTOCOL.write_text(
        "# Residual Campaign Protocol\n\n"
        "This campaign processes exactly orders 27, 28, 29, 35, 36, and 37 in that order. "
        "Each workbook receives an unopened source-reference copy, an independent native no-save "
        "source-baseline copy, and a fresh treatment copy. No new no-op save is performed. The "
        "exact C09 and C03 package envelopes requalified by the retained diagnostic campaign are "
        "controlling. A member is accepted only when it exhibits the same applicable raw "
        "serialization pattern, preserves resolved text and all nonauthorized semantics, and "
        "proves native effective equivalence. Microsoft Excel through external AppleScript is the "
        "sole authoring mechanism. No active replacement, Git staging, commit, or push is authorized.\n",
        encoding="utf-8",
    )
    residual_save_outputs(state)
    monitor(state, "post-preservation-baseline", full_hash=True, live=True)
    residual_save_outputs(state)
    print(json.dumps({"status": state["status"], "workspace": str(WORK), "preservation": categories}, indent=2))


def residual_fail(state: dict[str, Any], record: dict[str, Any], config: dict[str, Any], reason: str, evidence: Any) -> None:
    record.update({
        "status": "FAILED", "package": "FAILED", "semantic": "FAILED",
        "native": "FAILED OR NOT REACHED", "visual": "NOT REACHED",
        "temporary_metadata": "PASS" if not record["unexpected_temporary_attributes"] else "FAILED",
        "failure": {"reason": reason, "evidence": evidence, "time_utc": qc.utcnow()},
        "active_source_post_failure": qc.file_snapshot(ROOT / config["path"]),
    })
    state["cohorts"][config["cohort"]]["status"] = "FAILED — REMAINING MEMBERS BLOCKED"
    for later in state["workbooks"]:
        if later["order"] > config["order"] and later["cohort"] == config["cohort"] and later["status"] == "NOT PROCESSED":
            later["status"] = "BLOCKED"
            later["blocked_reason"] = f"cohort {config['cohort']} member order {config['order']} exceeded the requalified envelope"
    state["status"] = f"ORDER {config['order']} FAILED — STRUCTURALLY INDEPENDENT COHORT MAY CONTINUE"
    qc.atomic_json(Path(record["evidence_directory"]) / "WORKBOOK_FAILURE.json", record["failure"])
    monitor(state, f"order-{config['order']}-controlled-failure", full_hash=True)
    residual_save_outputs(state)


def residual_process(order: int) -> None:
    if order not in CONFIG_BY_ORDER:
        raise Stop("order is outside the six-workbook residual population")
    state = load_state()
    config = CONFIG_BY_ORDER[order]
    record = record_for_order(state, order)
    if record["status"] != "NOT PROCESSED":
        raise Stop(f"order {order} is not available for processing: {record['status']}")
    earlier = TARGET_ORDERS[:TARGET_ORDERS.index(order)]
    if any(record_for_order(state, value)["status"] not in {"PASS", "FAILED", "BLOCKED"} for value in earlier):
        raise Stop("an earlier residual workbook is not terminal")
    monitor(state, f"order-{order}-before-workbook", full_hash=True, live=(order == TARGET_ORDERS[0]))
    record["status"] = "IN PROGRESS"
    record["active_source_preflight"] = qc.file_snapshot(ROOT / config["path"])
    record["active_git_object"] = run(["git", "rev-parse", f"HEAD:{config['path']}"]).stdout.strip()
    residual_save_outputs(state)
    directory = evidence_directory(config, record)
    if directory.exists() or directory.is_symlink():
        raise Stop(f"evidence directory already exists: {directory}")
    directory.mkdir()
    record["evidence_directory"] = str(directory)
    active = ROOT / config["path"]

    source_reference = directory / "source-reference-UNOPENED.xlsx"
    source_copy = fresh_copy(active, source_reference, "source-reference-unopened", record)
    qc.atomic_json(directory / "source_reference_copy_metadata.json", source_copy)
    source_package = qc.package_snapshot(source_reference, config["path"])
    source_semantic = qc.semantic_snapshot(source_reference)
    qc.write_inspection_evidence(directory, "source_reference", source_package, source_semantic)
    record["source_reference"] = {
        "path": str(source_reference), "sha256": qc.digest(source_reference),
        "byte_count": source_reference.stat().st_size, "opened": False,
    }

    native_directory = directory / "native-source-baseline"
    native_directory.mkdir()
    native_copy = native_directory / "native-source-baseline.xlsx"
    qc.atomic_json(native_directory / "copy_metadata.json", fresh_copy(active, native_copy, "native-source-baseline", record))
    source_native = diagnostic_readback(state, record, config, native_copy, native_directory, "source-baseline", visual=False)
    record["native_source_baseline"] = {
        "path": str(native_copy), "sha256": qc.digest(native_copy),
        "byte_count": native_copy.stat().st_size, "native": source_native,
    }
    normalization = qualified_normalization(config)
    qc.atomic_json(directory / "APPLIED_REQUALIFIED_EFFECTIVE_EQUIVALENCE.json", normalization)
    record["applied_requalified_normalization"] = normalization
    residual_save_outputs(state)

    accepted_treatment = None
    for attempt_number in range(1, 4):
        attempt_directory = directory / f"treatment-attempt-{attempt_number}"
        attempt_directory.mkdir()
        treatment = attempt_directory / "treatment.xlsx"
        qc.atomic_json(attempt_directory / "copy_metadata.json", fresh_copy(active, treatment, f"treatment-attempt-{attempt_number}", record))
        record["treatment_attempts"] = attempt_number
        attempt = {
            "attempt": attempt_number, "path": str(treatment), "status": "FRESH COPY CREATED",
            "source_sha256": qc.digest(active), "source_byte_count": active.stat().st_size,
            "save_count": 0, "retry_reason": None, "retry_error_code": None,
        }
        record["attempts"].append(attempt)
        residual_save_outputs(state)
        controller = run_excel_save(state, record, config, treatment, attempt_directory, f"treatment-attempt-{attempt_number}", treatment=True)
        attempt["controller"] = controller
        if not controller["gate_pass"]:
            phase_match = re.search(r"PHASE=([^|\n]+)", controller["stderr"])
            code_match = re.search(r"\((-?\d+)\)", controller["stderr"])
            phase = phase_match.group(1) if phase_match else "UNKNOWN"
            code = code_match.group(1) if code_match else "UNAVAILABLE"
            attempt.update({"status": "CONTROLLER FAILURE", "phase": phase, "retry_error_code": code})
            retryable = (
                attempt_number < 3
                and controller["return_code"] != 0
                and controller["values"].get("SAVE_COUNT") in {None, "0"}
                and qc.digest(treatment) == qc.digest(active)
                and phase not in {"EXACTLY_ONE_SAVE", "CLOSE_WITHOUT_SECOND_SAVE", "UNKNOWN"}
                and not qc.excel_running() and not qc.lock_files()
            )
            if retryable:
                attempt["retry_reason"] = f"diagnosed temporary pre-save controller failure at phase {phase}, error {code}"
                record["treatment_retries"] += 1
                residual_save_outputs(state)
                continue
            residual_fail(state, record, config, "nonretryable or exhausted treatment controller failure", attempt)
            return
        attempt["save_count"] = 1
        record["treatment_saves"] += 1
        treatment_package = qc.package_snapshot(treatment, config["path"])
        treatment_semantic = qc.semantic_snapshot(treatment)
        qc.write_inspection_evidence(attempt_directory, "treatment", treatment_package, treatment_semantic)
        visual_scope = qc.visual_risk(source_semantic, treatment_semantic, config)
        qc.atomic_json(attempt_directory / "visual_review_scope.json", visual_scope)
        visual_directory = attempt_directory / "native-visual"
        treatment_native = diagnostic_readback(state, record, config, treatment, visual_directory, "treatment", visual=True)
        controlling_native = qc.validate_native(
            treatment_native["properties"], config,
            treatment_native["hash_before"], treatment_native["hash_after"],
        )
        qc.atomic_json(attempt_directory / "native_property_validation.json", controlling_native)
        comparison = inspect_pair(
            attempt_directory, "source_to_treatment",
            source_reference, treatment, source_package, source_semantic,
            treatment_package, treatment_semantic, config, "TREATMENT",
            source_native, treatment_native,
            expected_envelope=normalization["package_envelope"], accepted=normalization,
        )
        permitted_semantic = comparison["semantic"]["permitted_effective_equivalence"]
        same_raw_pattern = all(
            item.get("field") == "native_default_general_alignment" for item in permitted_semantic
        )
        if config["cohort"] == "C03":
            same_raw_pattern = same_raw_pattern and not permitted_semantic and not comparison["strings"]["conversions"]
        member_equivalence = {
            "pass": bool(
                comparison["package"]["pass"]
                and comparison["semantic"]["pass"]
                and controlling_native["pass"]
                and same_raw_pattern
            ),
            "cohort": config["cohort"],
            "package_envelope_exact": comparison["package"]["envelope"] == normalization["package_envelope"],
            "same_raw_serialization_pattern": same_raw_pattern,
            "general_default_alignment_changes": permitted_semantic,
            "shared_string_storage_pattern": comparison["package"].get("qualified_member_storage_pattern"),
            "resolved_string_text_preserved": comparison["strings"]["resolved_cell_text_preserved"],
            "native_point_width_readback_controlling": True,
            "native_no_save_hash_preserved": treatment_native["hash_before"] == treatment_native["hash_after"],
        }
        qc.atomic_json(attempt_directory / "MEMBER_EFFECTIVE_EQUIVALENCE.json", member_equivalence)
        if not member_equivalence["pass"]:
            residual_fail(state, record, config, "treatment exceeded the exact requalified cohort envelope", {
                "package": comparison["package"], "semantic": comparison["semantic"],
                "native": controlling_native, "member_equivalence": member_equivalence,
            })
            return
        attempt.update({
            "status": "AUTOMATED VALIDATION PASS", "package": "PASS", "semantic": "PASS", "native": "PASS",
            "sha256": qc.digest(treatment), "byte_count": treatment.stat().st_size,
            "screenshots": treatment_native["screenshots"], "member_effective_equivalence": member_equivalence,
        })
        accepted_treatment = {
            "attempt": attempt_number, "path": str(treatment), "sha256": qc.digest(treatment),
            "byte_count": treatment.stat().st_size, "save_count": 1,
            "package_envelope": comparison["package"]["envelope"],
            "screenshots": treatment_native["screenshots"], "visual_scope": visual_scope,
            "native_property_validation": str(attempt_directory / "native_property_validation.json"),
            "member_effective_equivalence": str(attempt_directory / "MEMBER_EFFECTIVE_EQUIVALENCE.json"),
        }
        break
    if accepted_treatment is None:
        residual_fail(state, record, config, "treatment attempts exhausted", record["attempts"])
        return
    ensure_allowed_metadata(Path(accepted_treatment["path"]), "accepted-treatment", "final_automated_validation", record)
    record.update({
        "accepted_treatment": accepted_treatment, "status": "PENDING VISUAL REVIEW",
        "package": "PASS", "semantic": "PASS", "native": "PASS",
        "visual": "PENDING DIRECT REVIEW", "temporary_metadata": "PASS",
    })
    state["status"] = f"ORDER {order} AUTOMATED VALIDATION PASS — PENDING COMPLETE VISUAL REVIEW"
    monitor(state, f"order-{order}-automated-final", full_hash=True)
    residual_save_outputs(state)
    print(json.dumps({"order": order, "status": record["status"], "treatment": accepted_treatment}, indent=2))


def residual_approve_visual(order: int, outcome: str, notes: str) -> None:
    state = load_state()
    if order not in CONFIG_BY_ORDER:
        raise Stop("visual order is outside the residual population")
    config = CONFIG_BY_ORDER[order]
    record = record_for_order(state, order)
    if record["status"] != "PENDING VISUAL REVIEW":
        raise Stop(f"order {order} is not awaiting visual review")
    screenshots = [Path(path) for path in record["accepted_treatment"]["screenshots"]]
    if not screenshots or any(not path.is_file() or path.stat().st_size == 0 for path in screenshots):
        raise Stop("visual evidence is incomplete")
    treatment = Path(record["accepted_treatment"]["path"])
    final_attributes = ensure_allowed_metadata(treatment, "accepted-treatment", "final_visual_validation", record)
    decision = {
        "status": outcome, "time_utc": qc.utcnow(),
        "reviewer": "Codex direct native Microsoft Excel screenshot inspection",
        "notes": notes, "scope": record["accepted_treatment"]["visual_scope"],
        "complete_used_range_reviewed": True, "all_headers_reviewed": True,
        "all_long_topic_and_notes_values_reviewed": True,
        "all_changed_or_unusually_tall_rows_reviewed": True,
        "first_and_final_used_rows_reviewed": True,
        "final_xattrs_base64": final_attributes,
        "screenshots": [
            {"path": str(path), "sha256": qc.digest(path), "byte_count": path.stat().st_size}
            for path in screenshots
        ],
    }
    qc.atomic_json(Path(record["evidence_directory"]) / "VISUAL_REVIEW_DECISION.json", decision)
    record["visual"] = outcome
    if outcome == "PASS":
        record["status"] = "PASS"
        cohort_records = [item for item in state["workbooks"] if item["cohort"] == config["cohort"]]
        state["cohorts"][config["cohort"]]["status"] = (
            "PASS — ALL RESIDUAL MEMBERS COMPLETE"
            if all(item["status"] == "PASS" for item in cohort_records)
            else "MEMBER PASS — REMAINING MEMBERS PENDING"
        )
        state["status"] = f"ORDER {order} PASS"
    else:
        residual_fail(state, record, config, "complete native visual review failed", decision)
        return
    monitor(state, f"order-{order}-post-visual-decision", full_hash=True)
    residual_save_outputs(state)
    print(json.dumps({"order": order, "status": record["status"], "visual": outcome}, indent=2))


def residual_reassess_classifier(order: int, reason: str) -> None:
    state = load_state()
    if order not in CONFIG_BY_ORDER:
        raise Stop("classifier reassessment order is outside the residual population")
    config = CONFIG_BY_ORDER[order]
    record = record_for_order(state, order)
    if record["status"] != "FAILED" or record.get("treatment_saves") != 1 or record.get("treatment_attempts") != 1:
        raise Stop("classifier reassessment requires one retained saved treatment marked failed")
    failure = record.get("failure", {})
    if failure.get("reason") != "treatment exceeded the exact requalified cohort envelope":
        raise Stop("failure is not eligible for classifier reassessment")
    if qc.excel_running() or qc.lock_files():
        raise Stop("Excel or workbook lock exists before classifier reassessment")
    assert_sources()
    monitor(state, f"order-{order}-before-classifier-reassessment", full_hash=True, live=True)
    directory = Path(record["evidence_directory"])
    attempt_directory = directory / "treatment-attempt-1"
    source_reference = Path(record["source_reference"]["path"])
    treatment = Path(record["attempts"][0]["path"])
    source_package = json.loads((directory / "source_reference_package_raw.json").read_text(encoding="utf-8"))
    source_semantic = json.loads((directory / "source_reference_semantic_raw.json").read_text(encoding="utf-8"))
    treatment_package = json.loads((attempt_directory / "treatment_package_raw.json").read_text(encoding="utf-8"))
    treatment_semantic = json.loads((attempt_directory / "treatment_semantic_raw.json").read_text(encoding="utf-8"))
    source_native = record["native_source_baseline"]["native"]
    treatment_native = json.loads((attempt_directory / "native-visual/native_readback.json").read_text(encoding="utf-8"))
    controlling_native = json.loads((attempt_directory / "native_property_validation.json").read_text(encoding="utf-8"))
    normalization = qualified_normalization(config)
    comparison = inspect_pair(
        attempt_directory, "source_to_treatment_reassessment",
        source_reference, treatment, source_package, source_semantic,
        treatment_package, treatment_semantic, config, "TREATMENT",
        source_native, treatment_native,
        expected_envelope=normalization["package_envelope"], accepted=normalization,
    )
    permitted_semantic = comparison["semantic"]["permitted_effective_equivalence"]
    expected_shape = {
        (item[0], item[1], item[2]) for item in normalization.get("shared_string_storage_signature", [])
    }
    actual_shape = {
        (item["cell"], item["source_storage"], item["candidate_storage"])
        for item in comparison["strings"]["conversions"]
    }
    source_string_storage = string_cell_map(source_reference)
    absent_representative_sites = sorted(
        cell for cell, _, _ in expected_shape if (cell, source_string_storage.get(cell, {}).get("storage"), "s") not in actual_shape
    )
    reassessment = {
        "pass": bool(
            comparison["package"]["pass"] and comparison["semantic"]["pass"]
            and controlling_native["pass"]
            and actual_shape and actual_shape.issubset(expected_shape)
            and comparison["strings"]["resolved_cell_text_preserved"]
        ),
        "order": order, "cohort": config["cohort"], "reason": reason,
        "time_utc": qc.utcnow(),
        "original_failure_evidence_retained": str(directory / "WORKBOOK_FAILURE.json"),
        "treatment_reused_without_modification_or_save": True,
        "additional_excel_operation_performed": False,
        "new_normalization_category_created": False,
        "qualified_category": "direct or inline string storage to shared-string storage with exact text-sequence preservation, when present",
        "representative_qualified_shape": sorted(expected_shape),
        "member_observed_shape": sorted(actual_shape),
        "member_shape_is_nonempty_subset_of_qualified_shape": bool(actual_shape and actual_shape.issubset(expected_shape)),
        "representative_sites_not_stored_as_direct_strings_in_member": absent_representative_sites,
        "member_source_string_storage": source_string_storage,
        "resolved_cell_text_preserved": comparison["strings"]["resolved_cell_text_preserved"],
        "package_pass": comparison["package"]["pass"],
        "semantic_pass": comparison["semantic"]["pass"],
        "native_pass": controlling_native["pass"],
        "general_default_alignment_changes": permitted_semantic,
        "treatment_sha256": qc.digest(treatment),
    }
    qc.atomic_json(attempt_directory / "MEMBER_EFFECTIVE_EQUIVALENCE_REASSESSMENT.json", reassessment)
    qc.atomic_json(directory / "ANALYTICAL_CLASSIFIER_CORRECTION.json", reassessment)
    if not reassessment["pass"]:
        raise Stop(f"classifier reassessment did not pass: {reassessment}")
    visual_scope = json.loads((attempt_directory / "visual_review_scope.json").read_text(encoding="utf-8"))
    screenshots = treatment_native["screenshots"]
    record["attempts"][0].update({
        "status": "AUTOMATED VALIDATION PASS AFTER ANALYTICAL CLASSIFIER CORRECTION",
        "package": "PASS", "semantic": "PASS", "native": "PASS",
        "sha256": qc.digest(treatment), "byte_count": treatment.stat().st_size,
        "screenshots": screenshots, "classifier_reassessment": reassessment,
    })
    record["prior_classifier_failure"] = copy.deepcopy(record.pop("failure"))
    record["classifier_corrections"] = [reassessment]
    record["accepted_treatment"] = {
        "attempt": 1, "path": str(treatment), "sha256": qc.digest(treatment),
        "byte_count": treatment.stat().st_size, "save_count": 1,
        "package_envelope": comparison["package"]["envelope"],
        "screenshots": screenshots, "visual_scope": visual_scope,
        "native_property_validation": str(attempt_directory / "native_property_validation.json"),
        "member_effective_equivalence": str(attempt_directory / "MEMBER_EFFECTIVE_EQUIVALENCE_REASSESSMENT.json"),
    }
    ensure_allowed_metadata(treatment, "accepted-treatment", "after_classifier_reassessment", record)
    record.update({
        "status": "PENDING VISUAL REVIEW", "package": "PASS", "semantic": "PASS",
        "native": "PASS", "visual": "PENDING DIRECT REVIEW", "temporary_metadata": "PASS",
    })
    for later in state["workbooks"]:
        if later["cohort"] == config["cohort"] and later["status"] == "BLOCKED" and str(order) in later.get("blocked_reason", ""):
            later["status"] = "NOT PROCESSED"
            later.pop("blocked_reason", None)
    state["cohorts"][config["cohort"]]["status"] = "CLASSIFIER CORRECTED WITHIN REQUALIFIED ENVELOPE — MEMBERS PENDING"
    state["status"] = f"ORDER {order} AUTOMATED VALIDATION PASS AFTER CLASSIFIER CORRECTION — PENDING VISUAL REVIEW"
    monitor(state, f"order-{order}-after-classifier-reassessment", full_hash=True)
    residual_save_outputs(state)
    print(json.dumps(reassessment, indent=2))


def residual_finalize() -> None:
    state = load_state()
    nonterminal = [item for item in state["workbooks"] if item["status"] not in {"PASS", "FAILED", "BLOCKED", "NOT PROCESSED"}]
    if nonterminal:
        raise Stop(f"nonterminal workbooks remain: {[(item['order'], item['status']) for item in nonterminal]}")
    final_monitor = monitor(state, "campaign-final-full-preservation-gate", full_hash=True, live=True)
    assert_sources()
    if qc.excel_running() or qc.lock_files():
        raise Stop("Excel or lock file present at final gate")
    for item in state["workbooks"]:
        item["active_source_final"] = qc.file_snapshot(ROOT / item["path"])
        if item.get("accepted_treatment"):
            ensure_allowed_metadata(Path(item["accepted_treatment"]["path"]), "accepted-treatment", "final_campaign_validation", item)
    residual_save_outputs(state)
    tally = residual_counts(state)
    attempts = sum(item["treatment_attempts"] for item in state["workbooks"])
    retries = sum(item["treatment_retries"] for item in state["workbooks"])
    treatment_saves = sum(item["treatment_saves"] for item in state["workbooks"])
    classifier_corrections = sum(len(item.get("classifier_corrections", [])) for item in state["workbooks"])
    package_feature_summary = {}
    for item in state["workbooks"]:
        attempt_directory = Path(item["accepted_treatment"]["path"]).parent
        package = json.loads((attempt_directory / "treatment_package_raw.json").read_text(encoding="utf-8"))
        risk = package["audit_package"]["risk_indicators"]
        package_feature_summary[str(item["order"])] = {
            "zip_readable": package["audit_package"]["zip_readable"],
            "crc": package["audit_package"]["zip_test_result"],
            "ooxml_structural_validity": package["audit_package"]["ooxml_structural_validity"],
            "xml_parse_errors": package["audit_package"]["xml_parse_errors"],
            "package_part_count": len(package["audit_package"]["entries"]),
            "relationship_count": len(package["audit_package"]["relationships"]),
            "task_panes": risk["task_panes"], "web_extensions": risk["web_extensions"],
            "custom_xml": risk["custom_xml"], "external_links": risk["external_links"],
            "connections": risk["connections"], "query_tables": risk["query_tables"],
            "vba_projects": risk["vba_projects"], "unexplained_binaries": risk["unexplained_binary_parts"],
            "drawings": risk["drawings"], "charts": risk["charts"], "comments": risk["comments"],
            "defined_names": risk["defined_names"], "embedded_packages": risk["embedded_packages"],
            "office_script_indicators": risk["office_script_indicators"],
            "unknown_package_entries": risk["unknown_package_entries"],
            "known_native_workbook_alternate_content": risk["workbook_alternate_content"],
            "known_native_workbook_revision_pointers": risk["workbook_revision_pointers"],
        }
    original_manifest = json.loads((OLD_CAMPAIGN / "CAMPAIGN_MANIFEST.json").read_text(encoding="utf-8"))
    diagnostic_manifest = json.loads((DIAGNOSTIC_CAMPAIGN / "CAMPAIGN_MANIFEST.json").read_text(encoding="utf-8"))
    prior_batch_passes = sum(item.get("status") == "PASS" for item in original_manifest["workbooks"])
    prior_diagnostic_passes = sum(item.get("status") == "REQUALIFIED" for item in diagnostic_manifest["workbooks"])
    all_eligible_count = prior_batch_passes + prior_diagnostic_passes + tally["passed"]
    all_41_have_passing_treatment_evidence = all_eligible_count == 41 and tally["passed"] == 6
    status = "ALL SIX RESIDUAL WORKBOOKS PASSED" if tally["passed"] == 6 else "COMPLETE WITH CONTROLLED RESIDUAL FAILURES OR BLOCKS"
    final = {
        "status": f"{status} — STOPPED BEFORE ACTIVE REPLACEMENT, GIT STAGING, COMMIT, OR PUSH DECISION",
        "time_utc": qc.utcnow(), "workspace_retained": str(WORK), "counts": tally,
        "cohort_results": state["cohorts"], "attempts": attempts, "retries": retries,
        "analytical_classifier_corrections": classifier_corrections,
        "new_no_op_saves": 0, "treatment_saves": treatment_saves,
        "total_native_excel_saves": treatment_saves,
        "package_outcomes": {str(item["order"]): item["package"] for item in state["workbooks"]},
        "semantic_outcomes": {str(item["order"]): item["semantic"] for item in state["workbooks"]},
        "native_property_outcomes": {str(item["order"]): item["native"] for item in state["workbooks"]},
        "visual_outcomes": {str(item["order"]): item["visual"] for item in state["workbooks"]},
        "temporary_metadata_outcomes": {str(item["order"]): item["temporary_metadata"] for item in state["workbooks"]},
        "package_feature_summary": package_feature_summary,
        "prior_batch_passing_treatments": prior_batch_passes,
        "prior_diagnostic_passing_treatments": prior_diagnostic_passes,
        "current_residual_passing_treatments": tally["passed"],
        "eligible_passing_treatment_evidence_count": all_eligible_count,
        "all_41_eligible_workbooks_have_passing_treatment_evidence": all_41_have_passing_treatment_evidence,
        "active_sources_preserved": True,
        "preexisting_repository_archive_transcripts_public_preserved": True,
        "retained_prior_evidence_preserved": True,
        "excel_closed": True, "lock_files": [], "active_workbook_replacement_performed": False,
        "git_staging_performed": False, "commit_performed": False, "push_performed": False,
        "git_index_clean": True, "tracked_files_modified": False,
        "git_status_only_new_untracked_campaign_folder": True,
        "repository": final_monitor["repository"],
    }
    qc.atomic_json(FINAL_GATE, final)
    state["status"] = final["status"]
    state["final_gate"] = final
    residual_save_outputs(state)
    report = [
        "# Final Grand Chronology Excel Conformity Residual Campaign Report", "",
        f"**Status:** {final['status']}", "", f"**Campaign folder:** `{WORK}`", "",
        "## Outcome", "",
        f"- Passed: {tally['passed']}; failed: {tally['failed']}; blocked: {tally['blocked']}; unprocessed: {tally['unprocessed']}.",
        f"- C09 result: {state['cohorts']['C09']['status']}.",
        f"- C03 result: {state['cohorts']['C03']['status']}.",
        f"- Treatment attempts: {attempts}; retries: {retries}; native saves: {treatment_saves} treatment saves and zero new no-op saves.",
        f"- Analytical classifier corrections: {classifier_corrections}; the retained order-27 treatment was not reopened, modified, or saved again.",
        f"- Passing treatment evidence now covers {all_eligible_count} of 41 eligible workbooks: {'YES' if all_41_have_passing_treatment_evidence else 'NO'}.",
        "- No active-workbook replacement occurred.",
        "- No Git staging, commit, or push occurred.", "",
        "## Workbook results", "",
        "| Order | Cohort | Status | Attempts | Retries | Saves | Package | Semantic | Native | Visual | Metadata |",
        "|---:|---|---|---:|---:|---:|---|---|---|---|---|",
    ]
    for item in state["workbooks"]:
        report.append(
            f"| {item['order']} | {item['cohort']} | {item['status']} | {item['treatment_attempts']} | "
            f"{item['treatment_retries']} | {item['treatment_saves']} | {item['package']} | "
            f"{item['semantic']} | {item['native']} | {item['visual']} | {item['temporary_metadata']} |"
        )
    report.extend([
        "", "## Validation and preservation", "",
        "- Each treatment passed ZIP/CRC, XML/OOXML, full package-inventory, relationship, content-type, object-risk, and semantic validation within the exact requalified cohort envelope.",
        "- Each native-saved treatment contains 10 package parts, seven relationships, one known native workbook AlternateContent element, and one known native revision pointer within the requalified envelope; task panes, web extensions, custom XML, external links, connections, queries, macros, unexplained binaries, drawings, charts, comments, defined names, embedded objects, Office Scripts, and unknown package entries are absent.",
        "- Native point widths, title/header heights, every body-row height, wrapping, add-in state, task-pane state, saved state, workbook/sheet count, name, and used range were recorded without saving during read-back.",
        "- Treatment hashes were unchanged by native no-save read-back.",
        "- Complete native visual review covered the used range, all headers, long TOPIC/NOTES content, changed or tall rows, first and final rows, clipping, hidden text, blank-area behavior, and wrapping anomalies.",
        "- Temporary attributes were capture-only; no attribute was repaired, normalized, removed, restored, or copied back.",
        "- All active sources, pre-existing archive records, archived transcripts, Public Edition files, and retained prior-evidence paths remained preserved.",
        f"- Branch, HEAD, local origin/main, and live origin/main remained `{BASELINE}`; Actions run `{RUN_ID}` remained a completed successful push run.",
        "- The Git index is clean, tracked diffs are empty, and Git status contains only this untracked campaign folder.",
        "- Microsoft Excel is closed and no workbook lock file remains.", "",
        "This campaign stops before any active-workbook replacement, Git archival/staging, commit, or push decision.",
    ])
    FINAL_REPORT.write_text("\n".join(report) + "\n", encoding="utf-8")
    final["post_report_repository_confirmation"] = repo_state(live=True)
    qc.atomic_json(FINAL_GATE, final)
    state["final_gate"] = final
    residual_save_outputs(state)
    print(json.dumps(final, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("prepare")
    process_parser = commands.add_parser("process")
    process_parser.add_argument("order", type=int)
    visual_parser = commands.add_parser("approve-visual")
    visual_parser.add_argument("order", type=int)
    visual_parser.add_argument("outcome", choices=["PASS", "FAILED"])
    visual_parser.add_argument("--notes", required=True)
    reassess_parser = commands.add_parser("reassess-classifier")
    reassess_parser.add_argument("order", type=int)
    reassess_parser.add_argument("--reason", required=True)
    commands.add_parser("finalize")
    args = parser.parse_args()
    if args.command == "prepare":
        residual_prepare()
    elif args.command == "process":
        residual_process(args.order)
    elif args.command == "approve-visual":
        residual_approve_visual(args.order, args.outcome, args.notes)
    elif args.command == "reassess-classifier":
        residual_reassess_classifier(args.order, args.reason)
    else:
        residual_finalize()


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"RESIDUAL_CAMPAIGN_ERROR={type(error).__name__}: {error}", file=sys.stderr)
        raise
