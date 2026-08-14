#!/usr/bin/env python3
"""Controlled six-workbook residual Excel conformity campaign library.

Workbook authoring is performed only by native Microsoft Excel through the
compiled external AppleScripts stored beside this controller. Python and
openpyxl are used only for copying, inspection, comparison, and evidence.
"""

from __future__ import annotations

import argparse
import base64
import copy
import csv
import ctypes
import datetime as dt
import hashlib
import importlib.util
import json
import os
import posixpath
import re
import shutil
import stat
import subprocess
import sys
import time
import unicodedata
import zipfile
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET

from openpyxl import load_workbook


ROOT = Path("/Users/john-blattner/Documents/GRAND CHRONOLOGY")
WORK = Path(__file__).resolve().parent
ARCHIVE_2026 = ROOT / "GC ARCHIVE/GC 2026"
PREFIX = "GC EXCEL CONFORMITY RESIDUAL STAGING AND VALIDATION - 2026-08-13"
AUDIT = ARCHIVE_2026 / "GC EXCEL CONFORMITY ROLLOUT PREFLIGHT AUDIT - 2026-08-13"
REQUAL = Path("/Users/john-blattner/Documents/GC-EXCEL-CONTROLLER-REQUALIFICATION-20260813.QjIp5W")
PRIOR_EVIDENCE = [
    Path("/Users/john-blattner/Documents/GC-C01-ORDER1-20260813.NCDFww"),
    Path("/Users/john-blattner/Documents/GC-EXCEL-BATCH-STAGING-20260813.p8S2b3"),
    REQUAL,
    ARCHIVE_2026 / "GC EXCEL CONFORMITY BATCH STAGING AND VALIDATION - 2026-08-13.8AFCcr",
    ARCHIVE_2026 / "GC EXCEL CONFORMITY DIAGNOSTIC REQUALIFICATION - 2026-08-13.RRLeCq",
]
PLAN = AUDIT / "ROLLOUT_AND_VALIDATION_PLAN.md"
AUDIT_MANIFEST = AUDIT / "WORKBOOK_MANIFEST.json"
AUDIT_PACKAGE = AUDIT / "PACKAGE_INVENTORY.json"
BASELINE = "8e1efc9cce9b1c6b272f3bd700d02d533a457ea0"
RUN_ID = "31755683431"
STATE = WORK / "CAMPAIGN_MANIFEST.json"
STATUS_CSV = WORK / "WORKBOOK_STATUS.csv"
SUMMARY = WORK / "CAMPAIGN_SUMMARY.md"
FINAL = WORK / "FINAL_GATE.json"
FINAL_REPORT = WORK / "FINAL_CAMPAIGN_REPORT.md"
PRESERVATION_JSONL = WORK / "PRESERVATION_BASELINE.jsonl"
PRESERVATION_SUMMARY = WORK / "PRESERVATION_BASELINE_SUMMARY.json"
EXTERNAL_JSONL = WORK / "PRIOR_EVIDENCE_PRESERVATION_BASELINE.jsonl"
TEMP_METADATA = WORK / "TEMPORARY_METADATA_OBSERVATIONS.json"
PUBLIC_GIT_BASELINE = WORK / "PUBLIC_EDITION_GIT_INDEX_BASELINE.json"
ANCESTOR_METADATA = WORK / "AUTHORIZED_ANCESTOR_DIRECTORY_METADATA_OBSERVATIONS.json"
NOOP_SCRIPT = WORK / "excel_noop.scpt"
TREATMENT_SCRIPT = WORK / "excel_treatment.scpt"
READBACK_SCRIPT = WORK / "excel_readback.scpt"
ALLOWED_XATTRS = {
    "com.apple.quarantine",
    "com.apple.lastuseddate#PS",
    "com.apple.provenance",
    "com.apple.decmpfs",
}
TARGET_ORDERS = list(range(1, 25)) + list(range(26, 43))
PRESERVED = [
    "GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/GC COSMOLOGY.xlsx",
    "GC TEXT FILES/GC GPT-5.6/GC MUSIC/GC MUSIC.xlsx",
    "GC TEXT FILES/GC GPT-5.6/GC FIELDS/GC FIELDS.xlsx",
    "GC TEXT FILES/GC GPT-5.6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx",
]
CONDITIONAL_REPRESENTATIVES = {
    "C09": "GC TEXT FILES/GC GPT-5.6/GC MATH/GC MATH.xlsx",
    "C10": "GC TEXT FILES/GC GPT-5.6/GC EXTRA CHATS/GC EXTRA CHATS.xlsx",
    "C07": "GC TEXT FILES/GC GPT-5.4/GC SUPPLEMENTARY MATERIALS/GC PROTOCOL ERRORS/GC PROTOCOL ERRORS.xlsx",
    "C03": "GC TEXT FILES/GC GPT-4/EARLY EXTRA CHATS/EARLY EXTRA CHATS.xlsx",
    "C04": "GC TEXT FILES/GC GPT-4/EARLY COSMIC CHATS/EARLY COSMIC CHATS DIRECTORY.xlsx",
    "C06": "GC TEXT FILES/GC GPT-4/EXTRA CHATS DIRECTORY/EXTRA CHATS DIRECTORY.xlsx",
    "C05": "GC TEXT FILES/GC GPT-4/EARLY TEST DIRECTORY/EARLY TEST DIRECTORY.xlsx",
    "C13": "GC TEXT FILES/GC GPT-OSS-20B/GC EXTRA CHATS/GC EXTRA CHATS.xlsx",
    "C14": "GC TEXT FILES/GC GPT-OSS-20B/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx",
}
LARGEST_VISUAL = {
    "C01": "GC TEXT FILES/GC GPT-5.5/GC EXPERIMENTAL/GC EXPERIMENTAL.xlsx",
    "C02": "GC TEXT FILES/GC GPT-4/EARLY GPT-4 DIRECTORY/EARLY GPT-4 DIRECTORY.xlsx",
    "C03": CONDITIONAL_REPRESENTATIVES["C03"],
    "C04": CONDITIONAL_REPRESENTATIVES["C04"],
    "C05": CONDITIONAL_REPRESENTATIVES["C05"],
    "C06": CONDITIONAL_REPRESENTATIVES["C06"],
    "C07": CONDITIONAL_REPRESENTATIVES["C07"],
    "C08": "GC TEXT FILES/GC GPT-5.5/GC FIELDS/GC FIELDS.xlsx",
    "C09": CONDITIONAL_REPRESENTATIVES["C09"],
    "C10": CONDITIONAL_REPRESENTATIVES["C10"],
    "C13": CONDITIONAL_REPRESENTATIVES["C13"],
    "C14": CONDITIONAL_REPRESENTATIVES["C14"],
}
VISUAL_ALWAYS = set(LARGEST_VISUAL.values()) | set(CONDITIONAL_REPRESENTATIVES.values()) | {
    "GC TEXT FILES/GC GPT-4.1/GC AI/GC GPT-4.1 AI.xlsx"
}
POINT_TO_SETTER = {
    180.0: 29.1640625,
    70.0: 10.83203125,
    170.0: 27.5,
    150.0: 24.16796875,
    240.0: 39.16796875,
    260.0: 42.5,
    360.0: 59.16796875,
}
POINT_TO_STORED = {
    180.0: 30.0,
    70.0: 11.6640625,
    170.0: 28.33203125,
    150.0: 25.0,
    240.0: 40.0,
    260.0: 43.33203125,
    360.0: 60.0,
}
ORDER1_CHANGED_PARTS = {
    "[Content_Types].xml",
    "_rels/.rels",
    "xl/_rels/workbook.xml.rels",
    "xl/sharedStrings.xml",
    "xl/styles.xml",
    "xl/theme/theme1.xml",
    "xl/workbook.xml",
    "xl/worksheets/sheet1.xml",
}
PROPERTY_REL_TYPES = {
    "http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties",
    "http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties",
}
OBJECT_RISK_KEYS = {
    "web_extensions", "task_panes", "custom_xml", "external_links", "connections",
    "query_tables", "vba_projects", "macro_sheets", "dialog_sheets", "embedded_packages",
    "ole_objects", "activex_controls", "drawings", "charts", "tables", "comments",
    "threaded_comments", "defined_names", "pivot_tables", "pivot_caches", "slicers",
    "printer_settings", "office_script_indicators", "unknown_relationships",
    "external_relationships", "unknown_content_types", "unknown_package_entries",
    "unknown_workbook_objects", "unexplained_binary_parts", "unknown_defined_names",
    "duplicate_zip_entries", "non_normalized_paths", "traversal_paths", "malformed_xml",
    "invalid_or_ambiguous_worksheet_targets",
}


class Stop(RuntimeError):
    pass


def utcnow() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def run(cmd: list[str], cwd: Path | None = None, check: bool = True, timeout: int = 300) -> subprocess.CompletedProcess[str]:
    process = subprocess.run(cmd, cwd=str(cwd or ROOT), text=True, capture_output=True, timeout=timeout)
    if check and process.returncode:
        raise Stop(f"command failed ({process.returncode}): {cmd}\nstdout={process.stdout}\nstderr={process.stderr}")
    return process


def digest(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()


def atomic_json(path: Path, value: Any) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(temporary, path)


_libc = ctypes.CDLL("/usr/lib/libSystem.B.dylib", use_errno=True)
_libc.listxattr.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_size_t, ctypes.c_int]
_libc.listxattr.restype = ctypes.c_ssize_t
_libc.getxattr.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_void_p, ctypes.c_size_t, ctypes.c_uint32, ctypes.c_int]
_libc.getxattr.restype = ctypes.c_ssize_t


def xattrs(path: Path) -> dict[str, str]:
    raw_path = os.fsencode(path)
    size = _libc.listxattr(raw_path, None, 0, 0)
    if size < 0:
        raise OSError(ctypes.get_errno(), os.strerror(ctypes.get_errno()), str(path))
    if size == 0:
        return {}
    buffer = ctypes.create_string_buffer(size)
    if _libc.listxattr(raw_path, buffer, size, 0) < 0:
        raise OSError(ctypes.get_errno(), os.strerror(ctypes.get_errno()), str(path))
    result: dict[str, str] = {}
    for raw_name in bytes(buffer.raw[:size]).split(b"\0"):
        if not raw_name:
            continue
        value_size = _libc.getxattr(raw_path, raw_name, None, 0, 0, 0)
        if value_size < 0:
            raise OSError(ctypes.get_errno(), os.strerror(ctypes.get_errno()), str(path))
        value = ctypes.create_string_buffer(value_size)
        if _libc.getxattr(raw_path, raw_name, value, value_size, 0, 0) < 0:
            raise OSError(ctypes.get_errno(), os.strerror(ctypes.get_errno()), str(path))
        result[os.fsdecode(raw_name)] = base64.b64encode(bytes(value.raw[:value_size])).decode()
    return dict(sorted(result.items()))


def file_snapshot(path: Path, include_hash: bool = True) -> dict[str, Any]:
    status = path.lstat()
    record = {
        "path": str(path),
        "byte_count": status.st_size,
        "device": status.st_dev,
        "inode": status.st_ino,
        "uid": status.st_uid,
        "gid": status.st_gid,
        "mode_octal": oct(stat.S_IMODE(status.st_mode)),
        "flags": getattr(status, "st_flags", 0),
        "mtime_ns": status.st_mtime_ns,
        "regular": stat.S_ISREG(status.st_mode),
        "directory": stat.S_ISDIR(status.st_mode),
        "symlink": stat.S_ISLNK(status.st_mode),
        "xattrs_base64": xattrs(path),
    }
    if include_hash and record["regular"]:
        record["sha256"] = digest(path)
    if record["symlink"]:
        record["link_target"] = os.readlink(path)
    return record


def parse_markdown_row(line: str) -> list[str]:
    if not line.startswith("|"):
        return []
    cells: list[str] = []
    current: list[str] = []
    escaped = False
    for character in line[1:]:
        if escaped:
            current.append(character)
            escaped = False
        elif character == "\\":
            escaped = True
        elif character == "|":
            cells.append("".join(current).strip())
            current = []
        else:
            current.append(character)
    return cells


def load_campaign_configuration() -> tuple[list[dict[str, Any]], dict[str, Any], dict[str, Any], dict[str, Any]]:
    text = PLAN.read_text(encoding="utf-8")
    order_section = text.split("## Exact proposed workbook order", 1)[1].split("## Per-workbook semantic mapping and range plan", 1)[0]
    order_rows: dict[int, dict[str, str]] = {}
    for line in order_section.splitlines():
        cells = parse_markdown_row(line)
        if cells and cells[0].isdigit():
            order_rows[int(cells[0])] = {"cohort": cells[1], "path": cells[2]}
    semantic_section = text.split("## Per-workbook semantic mapping and range plan", 1)[1].split("The five-column widths", 1)[0]
    semantic_rows: dict[int, list[str]] = {}
    for line in semantic_section.splitlines():
        cells = parse_markdown_row(line)
        if cells and cells[0].isdigit():
            semantic_rows[int(cells[0])] = cells
    if sorted(order_rows) != list(range(1, 44)) or sorted(semantic_rows) != list(range(1, 44)):
        raise Stop("documented workbook-order or semantic table is incomplete")
    manifest_data = json.loads(AUDIT_MANIFEST.read_text(encoding="utf-8"))
    package_data = json.loads(AUDIT_PACKAGE.read_text(encoding="utf-8"))
    manifest = {item["repository_relative_path"]: item for item in manifest_data["workbooks"]}
    package = {item["repository_relative_path"]: item for item in package_data["workbooks"]}
    configurations: list[dict[str, Any]] = []
    for order in TARGET_ORDERS:
        order_item = order_rows[order]
        cells = semantic_rows[order]
        if cells[1] != order_item["path"] or len(cells) != 9:
            raise Stop(f"order {order} semantic-table path or field-count mismatch")
        mapping_items = [part.strip() for part in cells[2].split("|")]
        semantic_columns = []
        for item in mapping_items:
            match = re.fullmatch(r"([A-Z]+)=([^→]+)→(.+)", item)
            if not match:
                raise Stop(f"order {order} malformed semantic mapping: {item}")
            semantic_columns.append({"letter": match.group(1), "raw": match.group(2).strip(), "semantic": match.group(3).strip()})
        width_items = [part.strip() for part in cells[6].split(";")]
        if len(width_items) != len(semantic_columns):
            raise Stop(f"order {order} width/mapping count mismatch")
        widths: dict[str, float | str] = {}
        for column, item in zip(semantic_columns, width_items):
            value = item.rsplit(":", 1)[1].strip()
            widths[column["letter"]] = "PRESERVE" if value == "PRESERVE" else float(value.removesuffix(" pt"))
        structural = manifest[cells[1]]["structural_and_semantic_capture"]
        sheet = structural["worksheets"][0]
        body = cells[5]
        body_start = 0
        body_end = -1
        topic_range = "NONE"
        if body != "none":
            match = re.fullmatch(r"[A-Z]+(\d+):[A-Z]+(\d+)", body)
            if not match:
                raise Stop(f"order {order} malformed body range")
            body_start, body_end = int(match.group(1)), int(match.group(2))
            topic_letter = next(item["letter"] for item in semantic_columns if item["semantic"] == "TOPIC")
            topic_range = f"{topic_letter}{body_start}:{topic_letter}{body_end}"
        wrapping = "TOPIC_ONLY" if order_item["cohort"] in {"C01", "C02", "C08"} else ("NONE" if body == "none" else "ALL_BODY")
        config = {
            "order": order,
            "cohort": order_item["cohort"],
            "path": cells[1],
            "title_range": cells[3],
            "header_range": cells[4],
            "body_range": "NONE" if body == "none" else body,
            "autofit_range": "NONE" if cells[8] == "none" else cells[8],
            "topic_range": topic_range,
            "body_start": body_start,
            "body_end": body_end,
            "semantic_columns": semantic_columns,
            "width_points": widths,
            "wrapping_mode": wrapping,
            "sheet_name": sheet["worksheet_name"],
            "used_range": sheet["actual_populated_cell_extent"],
            "conditional_representative": CONDITIONAL_REPRESENTATIVES.get(order_item["cohort"]) == cells[1],
            "no_op_required": CONDITIONAL_REPRESENTATIVES.get(order_item["cohort"]) == cells[1],
            "visual_mandatory": cells[1] in VISUAL_ALWAYS,
            "documented_wrapping_rule": cells[7],
        }
        setter_pairs = []
        stored_widths = {}
        native_widths = {}
        for column in semantic_columns:
            letter = column["letter"]
            point = widths[letter]
            if point == "PRESERVE":
                continue
            numeric = float(point)
            if numeric not in POINT_TO_SETTER:
                raise Stop(f"order {order} has unqualified width {numeric}")
            setter_pairs.append(f"{letter}:{POINT_TO_SETTER[numeric]}")
            stored_widths[letter] = POINT_TO_STORED[numeric]
            native_widths[letter] = numeric
        config["setter_spec"] = ";".join(setter_pairs)
        config["expected_stored_widths"] = stored_widths
        config["expected_native_widths"] = native_widths
        configurations.append(config)
    if [item["order"] for item in configurations] != TARGET_ORDERS or len({item["path"] for item in configurations}) != 41:
        raise Stop("authorized campaign population is not exactly the documented 41")
    return configurations, manifest, package, manifest_data


CONFIGS, AUDITED, AUDITED_PACKAGES, AUDITED_MANIFEST_DATA = load_campaign_configuration()
CONFIG_BY_ORDER = {item["order"]: item for item in CONFIGS}
CONFIG_BY_PATH = {item["path"]: item for item in CONFIGS}
REQUAL_STATE = json.loads((REQUAL / "state.json").read_text(encoding="utf-8"))
ACTIVE_BASELINE = REQUAL_STATE["preflight"]["active_workbooks"]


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
    entries = [item for item in status_raw.split("\0") if item]
    expected = f"?? {WORK.relative_to(ROOT).as_posix()}/"
    result["status_entries"] = entries
    if result["branch"] != "main" or result["head"] != BASELINE or result["local_origin_main"] != BASELINE:
        raise Stop(f"repository baseline deviation: {result}")
    if result["diff_rc"] != 0 or result["cached_diff_rc"] != 0 or entries != [expected]:
        raise Stop(f"repository tracked/index/status boundary deviation: {result}, expected={expected!r}")
    if result["hooks_path"] != ".githooks" or not result["hook_tree"].startswith("100755 blob ") or not result["hook_executable"]:
        raise Stop(f"pre-push hook deviation: {result}")
    if result["hook_hash"] != result["hook_tree"].split()[2]:
        raise Stop(f"pre-push hook content deviation: {result}")
    if live:
        line = run(["git", "ls-remote", "origin", "refs/heads/main"]).stdout.strip()
        result["live_origin_main"] = line.split()[0] if line else ""
        result["actions"] = json.loads(run(["gh", "run", "view", RUN_ID, "--json", "conclusion,event,headSha,status,url,workflowName"]).stdout)
        action = result["actions"]
        if result["live_origin_main"] != BASELINE or action.get("headSha") != BASELINE or action.get("status") != "completed" or action.get("conclusion") != "success" or action.get("event") != "push":
            raise Stop(f"live remote or Actions deviation: {result}")
    return result


def excel_running() -> bool:
    return run(["pgrep", "-x", "Microsoft Excel"], cwd=WORK, check=False).returncode == 0


def lock_files() -> list[str]:
    return sorted(str(path) for path in (ROOT / "GC TEXT FILES").rglob("~$*.xls*"))


def assert_active_workbooks() -> None:
    for relpath, expected in ACTIVE_BASELINE.items():
        current = file_snapshot(ROOT / relpath)
        for key in ("sha256", "byte_count", "device", "inode", "uid", "gid", "mode_octal", "flags", "mtime_ns", "regular", "symlink", "xattrs_base64"):
            if current.get(key) != expected.get(key):
                raise Stop(f"active workbook deviation: {relpath}: {key}")


def assert_target_audit(config: dict[str, Any]) -> None:
    relpath = config["path"]
    expected = AUDITED[relpath]
    current = file_snapshot(ROOT / relpath)
    mapping = {
        "sha256": "sha256", "byte_count": "byte_count", "device": "filesystem_device",
        "inode": "filesystem_inode", "uid": "uid", "gid": "gid", "mode_octal": "mode_octal",
        "flags": "bsd_flags_numeric", "mtime_ns": "modification_time_ns", "regular": "is_regular_file",
        "symlink": "is_symbolic_link", "xattrs_base64": "extended_attributes_base64",
    }
    for actual_key, audit_key in mapping.items():
        if current[actual_key] != expected[audit_key]:
            raise Stop(f"audited active-source deviation: order {config['order']} {relpath}: {actual_key}")
    git_object = run(["git", "rev-parse", f"HEAD:{relpath}"]).stdout.strip()
    if git_object != expected["git_object"]:
        raise Stop(f"audited Git-object deviation: order {config['order']}")


def preservation_record(path: Path, base: Path, label: str, include_hash: bool = True) -> dict[str, Any]:
    snapshot = file_snapshot(path, include_hash=include_hash)
    relative = path.relative_to(base).as_posix()
    snapshot.update({
        "root_label": label,
        "relative_path": relative,
        "is_archive_path": base == ROOT and (relative == "GC ARCHIVE" or relative.startswith("GC ARCHIVE/")),
        "is_archived_transcript": base == ROOT and relative.startswith("GC TEXT FILES/") and path.suffix.lower() in {".md", ".txt"},
        "is_active_workbook": base == ROOT and relative in ACTIVE_BASELINE,
        "is_public_edition_path": base == ROOT and (relative == "GC PUBLIC EDITION" or relative.startswith("GC PUBLIC EDITION/")),
    })
    return snapshot


def walk_records(
    base: Path,
    exclude: Path | None = None,
    label: str = "repository",
    include_hash: bool = True,
) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for root, directories, files in os.walk(base, topdown=True, followlinks=False):
        root_path = Path(root)
        directories.sort()
        files.sort()
        if base == ROOT and root_path == ROOT:
            directories[:] = [name for name in directories if name != ".git"]
        if exclude is not None:
            directories[:] = [name for name in directories if (root_path / name).resolve() != exclude.resolve()]
        for name in directories + files:
            path = root_path / name
            if exclude is not None and (path == exclude or exclude in path.parents):
                continue
            records.append(preservation_record(path, base, label, include_hash=include_hash))
    return records


def selected_repository_records(include_hash: bool = True) -> list[dict[str, Any]]:
    """Snapshot the fixed repository preservation boundary.

    The repository-wide portion is the complete tracked tree.  The complete
    archive, archived transcripts, active workbooks, and GC PUBLIC EDITION are
    then added independently so that their required preservation does not rely
    on Git tracking.  Ignored dependency and build-product trees are excluded
    under the repository policy and are not campaign evidence.
    """
    paths: set[Path] = set()

    def add_with_parents(path: Path) -> None:
        if path == WORK or WORK in path.parents:
            return
        current = path
        while current != ROOT:
            paths.add(current)
            current = current.parent

    tracked = run(["git", "ls-files", "-z"]).stdout
    for relative in (item for item in tracked.split("\0") if item):
        path = ROOT / relative
        if path.exists() or path.is_symlink():
            add_with_parents(path)

    for base in (ROOT / "GC ARCHIVE", ROOT / "GC PUBLIC EDITION"):
        if not base.exists() or base.is_symlink():
            raise Stop(f"required preservation tree identity deviation: {base}")
        add_with_parents(base)
        for path in base.rglob("*"):
            if path == WORK or WORK in path.parents:
                continue
            add_with_parents(path)

    transcript_root = ROOT / "GC TEXT FILES"
    for path in transcript_root.rglob("*"):
        relative = path.relative_to(ROOT).as_posix()
        if (path.is_file() and path.suffix.lower() in {".md", ".txt"}) or relative in ACTIVE_BASELINE:
            add_with_parents(path)

    records = []
    for path in sorted(paths, key=lambda item: item.relative_to(ROOT).as_posix()):
        relative = path.relative_to(ROOT).as_posix()
        # GC PUBLIC EDITION is a separate, excluded repository and can contain
        # remote-backed worktree files.  Preserve every path's complete fixed
        # metadata here and preserve the native Git index/blob mapping below,
        # without materializing those worktree files.
        hash_content = include_hash and not (relative == "GC PUBLIC EDITION" or relative.startswith("GC PUBLIC EDITION/"))
        records.append(preservation_record(path, ROOT, "repository", include_hash=hash_content))
    return records


def public_git_state() -> dict[str, Any]:
    public = ROOT / "GC PUBLIC EDITION"
    mapping = run(["env", "GIT_OPTIONAL_LOCKS=0", "git", "-C", str(public), "ls-files", "--stage", "-z"]).stdout
    return {
        "head": run(["env", "GIT_OPTIONAL_LOCKS=0", "git", "-C", str(public), "rev-parse", "HEAD"]).stdout.strip(),
        "main": run(["env", "GIT_OPTIONAL_LOCKS=0", "git", "-C", str(public), "rev-parse", "refs/heads/main"]).stdout.strip(),
        "tracked_entry_count": len([item for item in mapping.split("\0") if item]),
        "tracked_index_mapping_sha256": hashlib.sha256(mapping.encode("utf-8", "surrogateescape")).hexdigest(),
        "index_file_sha256": digest(public / ".git/index"),
    }


def write_jsonl(path: Path, records: list[dict[str, Any]]) -> None:
    with path.open("w", encoding="utf-8") as stream:
        for record in records:
            stream.write(json.dumps(record, sort_keys=True, ensure_ascii=False) + "\n")


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    with path.open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def quick_preservation_check(records: list[dict[str, Any]], base_lookup: dict[str, Path], full_hash: bool = False) -> dict[str, Any]:
    mismatches = []
    normalized_observations = []
    authorized_campaign_ancestors = {"GC ARCHIVE", "GC ARCHIVE/GC 2026"}
    expected_paths: dict[str, set[str]] = {}
    for record in records:
        expected_paths.setdefault(record["root_label"], set()).add(record["relative_path"])
        path = base_lookup[record["root_label"]] / record["relative_path"]
        if not path.exists() and not path.is_symlink():
            mismatches.append({"path": str(path), "field": "missing"})
            continue
        compare_hash = full_hash and "sha256" in record
        current = file_snapshot(path, include_hash=compare_hash)
        keys = ["byte_count", "device", "inode", "uid", "gid", "mode_octal", "flags", "mtime_ns", "regular", "directory", "symlink", "xattrs_base64", "link_target"]
        if compare_hash:
            keys.append("sha256")
        for key in keys:
            if current.get(key) != record.get(key):
                if (
                    record["root_label"] == "repository"
                    and record["relative_path"] in authorized_campaign_ancestors
                    and record.get("directory") is True
                    and key == "mtime_ns"
                ):
                    normalized_observations.append({
                        "path": str(path), "field": key, "baseline": record.get(key),
                        "observed": current.get(key),
                        "reason": "native directory-mtime propagation from authorized writes within the new campaign descendant",
                    })
                    continue
                mismatches.append({"path": str(path), "field": key, "expected": record.get(key), "actual": current.get(key)})
                break
    # Detect new paths outside the campaign as well as removals.
    for label, base in base_lookup.items():
        if base == ROOT:
            current_records = selected_repository_records(include_hash=False)
        else:
            current_records = walk_records(base, label=label, include_hash=False)
        current_paths = {item["relative_path"] for item in current_records}
        if current_paths != expected_paths[label]:
            mismatches.append({"root": label, "field": "path_set", "added": sorted(current_paths - expected_paths[label]), "removed": sorted(expected_paths[label] - current_paths)})
    if mismatches:
        raise Stop(f"preservation baseline deviation: {mismatches[:3]}")
    return {
        "record_count": len(records), "full_hash": full_hash, "mismatches": [],
        "authorized_ancestor_directory_metadata_observations": normalized_observations,
    }


def load_state() -> dict[str, Any]:
    if not STATE.exists():
        raise Stop("campaign has not been prepared")
    return json.loads(STATE.read_text(encoding="utf-8"))


def save_outputs(state: dict[str, Any]) -> None:
    state["updated_utc"] = utcnow()
    atomic_json(STATE, state)
    fields = ["order", "cohort", "path", "status", "attempt_count", "retry_count", "save_count", "package", "semantic", "native", "visual", "temporary_metadata"]
    with STATUS_CSV.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for record in state["workbooks"]:
            writer.writerow({key: record.get(key, "") for key in fields})
    counts = {status: sum(1 for item in state["workbooks"] if item["status"] == status) for status in ("PASS", "FAILED", "BLOCKED", "NOT PROCESSED")}
    pending = sum(1 for item in state["workbooks"] if item["status"] not in counts)
    lines = [
        "# Grand Chronology Excel Conformity Batch Staging and Validation",
        "",
        f"- Campaign folder: `{WORK}`",
        f"- Campaign status: **{state['status']}**",
        f"- Authorized Git baseline: `{BASELINE}`",
        f"- Population: 41 eligible workbooks (orders 1–24 and 26–42)",
        f"- Passed: {counts['PASS']}",
        f"- Failed: {counts['FAILED']}",
        f"- Blocked: {counts['BLOCKED']}",
        f"- Not processed: {counts['NOT PROCESSED']}",
        f"- In progress or pending review: {pending}",
        "- Active-workbook replacement: NOT AUTHORIZED AND NOT PERFORMED",
        "",
        "## Cohort qualification",
        "",
    ]
    for cohort in sorted(state["cohorts"]):
        lines.append(f"- {cohort}: {state['cohorts'][cohort]['status']}")
    SUMMARY.write_text("\n".join(lines) + "\n", encoding="utf-8")
    observations = []
    unexpected = []
    for record in state["workbooks"]:
        if record.get("temporary_metadata_observations"):
            observations.append({"order": record["order"], "path": record["path"], "observations": record["temporary_metadata_observations"]})
        unexpected.extend(record.get("unexpected_temporary_attributes", []))
    atomic_json(TEMP_METADATA, {
        "allowed_capture_only_attributes": sorted(ALLOWED_XATTRS),
        "workbooks": observations,
        "unexpected_temporary_attributes": unexpected,
        "repair_or_normalization_performed": False,
    })
    atomic_json(ANCESTOR_METADATA, {
        "scope": [str(ROOT / "GC ARCHIVE"), str(ARCHIVE_2026)],
        "field": "mtime_ns",
        "content_or_child_path_change_accepted_outside_campaign": False,
        "observations": [
            item
            for monitor_record in state.get("monitors", [])
            for item in monitor_record.get("preservation", {}).get("authorized_ancestor_directory_metadata_observations", [])
        ],
    })


def monitor(state: dict[str, Any], label: str, full_hash: bool = False, live: bool = False) -> dict[str, Any]:
    if excel_running() or lock_files():
        raise Stop(f"Excel or workbook lock present at preservation monitor {label}")
    assert_active_workbooks()
    baseline = read_jsonl(PRESERVATION_JSONL)
    external = read_jsonl(EXTERNAL_JSONL)
    preservation = quick_preservation_check(baseline, {"repository": ROOT}, full_hash=full_hash)
    external_lookup = {f"prior_evidence_{index}": path for index, path in enumerate(PRIOR_EVIDENCE, 1)}
    external_result = quick_preservation_check(external, external_lookup, full_hash=full_hash)
    expected_public_git = json.loads(PUBLIC_GIT_BASELINE.read_text(encoding="utf-8"))
    current_public_git = public_git_state()
    if current_public_git != expected_public_git:
        raise Stop("GC PUBLIC EDITION native Git index/blob mapping deviation")
    record = {
        "time_utc": utcnow(), "label": label, "repository": repo_state(live=live),
        "active_workbooks_preserved": True, "preservation": preservation,
        "prior_evidence_preserved": external_result, "public_edition_git_mapping_preserved": True,
        "excel_closed": True, "lock_files": [],
    }
    state.setdefault("monitors", []).append(record)
    return record


def prepare() -> None:
    if STATE.exists() or PRESERVATION_JSONL.exists():
        raise Stop("campaign preparation evidence already exists")
    if not WORK.name.startswith(PREFIX) or WORK.parent.resolve() != ARCHIVE_2026.resolve() or WORK.is_symlink() or not WORK.is_dir() or WORK.resolve() != WORK:
        raise Stop("campaign workspace identity is not the authorized ordinary archive sibling")
    if any(not script.exists() for script in (NOOP_SCRIPT, TREATMENT_SCRIPT, READBACK_SCRIPT)):
        raise Stop("compiled controller scripts are incomplete")
    repository = repo_state(live=True)
    assert_active_workbooks()
    for config in CONFIGS:
        assert_target_audit(config)
    casefold = [item["path"].casefold() for item in CONFIGS]
    nfc = [unicodedata.normalize("NFC", item["path"]) for item in CONFIGS]
    nfd = [unicodedata.normalize("NFD", item["path"]) for item in CONFIGS]
    if any(len(items) != len(set(items)) for items in (casefold, nfc, nfd)):
        raise Stop("authorized target path collision under case or Unicode normalization")
    if excel_running() or lock_files():
        raise Stop("Excel or workbook lock present before preservation baseline")
    repository_records = selected_repository_records(include_hash=True)
    external_records: list[dict[str, Any]] = []
    for index, path in enumerate(PRIOR_EVIDENCE, 1):
        if not path.is_dir() or path.is_symlink():
            raise Stop(f"retained prior evidence identity deviation: {path}")
        external_records.extend(walk_records(path, label=f"prior_evidence_{index}"))
    write_jsonl(PRESERVATION_JSONL, repository_records)
    write_jsonl(EXTERNAL_JSONL, external_records)
    atomic_json(PUBLIC_GIT_BASELINE, public_git_state())
    categories = {
        "all_preexisting_repository_and_archive_paths": len(repository_records),
        "preexisting_archive_paths": sum(bool(item["is_archive_path"]) for item in repository_records),
        "archived_transcripts": sum(bool(item["is_archived_transcript"]) for item in repository_records),
        "active_workbooks": sum(bool(item["is_active_workbook"]) for item in repository_records),
        "public_edition_paths": sum(bool(item["is_public_edition_path"]) for item in repository_records),
        "retained_prior_evidence_paths": len(external_records),
    }
    atomic_json(PRESERVATION_SUMMARY, {
        "created_utc": utcnow(), "campaign_exclusion": str(WORK), "git_directory_excluded": True,
        "content_hashes_included_for_every_regular_file_except_remote_backed_public_edition": True,
        "public_edition_complete_fixed_metadata_and_native_git_index_blob_mapping": True,
        "complete_lstat_and_xattr_inventory": True,
        "categories": categories,
        "repository_baseline_sha256": digest(PRESERVATION_JSONL),
        "prior_evidence_baseline_sha256": digest(EXTERNAL_JSONL),
        "public_edition_git_index_baseline_sha256": digest(PUBLIC_GIT_BASELINE),
    })
    workbooks = []
    for config in CONFIGS:
        workbooks.append({
            "order": config["order"], "cohort": config["cohort"], "path": config["path"],
            "status": "NOT PROCESSED", "attempt_count": 0, "retry_count": 0, "save_count": 0,
            "package": "NOT RUN", "semantic": "NOT RUN", "native": "NOT RUN", "visual": "NOT RUN",
            "temporary_metadata": "NOT RUN", "attempts": [],
        })
    cohorts = {}
    for cohort in sorted({item["cohort"] for item in CONFIGS}):
        if cohort in {"C01", "C02", "C08"}:
            status = "PENDING ORDER-1 CONTROLLER QUALIFICATION"
        else:
            status = "PENDING CONDITIONAL REPRESENTATIVE"
        cohorts[cohort] = {"status": status, "representative": CONDITIONAL_REPRESENTATIVES.get(cohort), "serialization_envelope": None}
    state = {
        "campaign": "GC EXCEL CONFORMITY BATCH STAGING AND VALIDATION",
        "workspace": str(WORK), "created_utc": utcnow(), "status": "PREFLIGHT PASS — READY FOR ORDER 1",
        "authorized_git_baseline": BASELINE, "github_actions_run": RUN_ID,
        "repository_preflight": repository, "population_orders": TARGET_ORDERS,
        "preserved_workbooks": PRESERVED, "workbooks": workbooks, "cohorts": cohorts,
        "order_1_repeated_from_fresh_copies": False, "active_replacement_performed": False,
        "preservation_baseline": json.loads(PRESERVATION_SUMMARY.read_text(encoding="utf-8")),
        "monitors": [],
    }
    save_outputs(state)
    monitor(state, "post-preservation-baseline", live=True)
    save_outputs(state)
    print(json.dumps({"status": state["status"], "workspace": str(WORK), "preservation": categories}, indent=2))


def local_name(name: str) -> str:
    return name.rsplit("}", 1)[-1]


def zip_xml(path: Path, part: str) -> ET.Element:
    with zipfile.ZipFile(path) as archive:
        return ET.fromstring(archive.read(part))


def shared_strings(path: Path) -> list[str]:
    root = zip_xml(path, "xl/sharedStrings.xml")
    return ["".join(node.text or "" for node in item.iter() if local_name(node.tag) == "t") for item in root if local_name(item.tag) == "si"]


def flatten_xml(element: ET.Element, parent: str = "") -> list[tuple[str, tuple[tuple[str, str], ...], str]]:
    current = parent + "/" + local_name(element.tag)
    values = [(current, tuple(sorted((local_name(key), value) for key, value in element.attrib.items())), element.text or "")]
    for child in element:
        values.extend(flatten_xml(child, current))
    return values


def normalized_theme(path: Path) -> list[tuple[str, tuple[tuple[str, str], ...], str]]:
    result = []
    for item in flatten_xml(zip_xml(path, "xl/theme/theme1.xml")):
        if item[0] in {"/theme/objectDefaults", "/theme/extraClrSchemeLst"} and not item[1] and not item[2]:
            continue
        result.append(item)
    return result


def relationship_signature(path: Path) -> list[tuple[str, str, str | None]]:
    output = []
    with zipfile.ZipFile(path) as archive:
        for info in archive.infolist():
            if info.is_dir() or not info.filename.endswith(".rels"):
                continue
            root = ET.fromstring(archive.read(info.filename))
            base = "" if info.filename == "_rels/.rels" else posixpath.dirname(posixpath.dirname(info.filename))
            for item in root:
                rel_type = item.attrib.get("Type", "")
                target = item.attrib.get("Target", "")
                mode = item.attrib.get("TargetMode")
                if mode == "External":
                    resolved = target
                elif target.startswith("/"):
                    resolved = target.lstrip("/")
                else:
                    resolved = posixpath.normpath(posixpath.join(base, target))
                output.append((rel_type, resolved, mode))
    return sorted(output)


def content_type_map(path: Path) -> dict[str, str | None]:
    root = zip_xml(path, "[Content_Types].xml")
    defaults = {}
    overrides = {}
    for item in root:
        if local_name(item.tag) == "Default":
            defaults[item.attrib["Extension"]] = item.attrib["ContentType"]
        else:
            overrides[item.attrib["PartName"].lstrip("/")] = item.attrib["ContentType"]
    with zipfile.ZipFile(path) as archive:
        names = [item.filename for item in archive.infolist() if not item.is_dir() and item.filename != "[Content_Types].xml"]
    return {name: overrides.get(name, defaults.get(name.rsplit(".", 1)[-1] if "." in name else "")) for name in names}


def workbook_sheet_signature(path: Path) -> list[dict[str, Any]]:
    root = zip_xml(path, "xl/workbook.xml")
    output = []
    for item in root.iter():
        if local_name(item.tag) == "sheet":
            relationship_id = next((value for key, value in item.attrib.items() if local_name(key) == "id"), None)
            output.append({"name": item.attrib.get("name"), "sheet_id": item.attrib.get("sheetId"), "state": item.attrib.get("state", "visible"), "relationship_id_present": relationship_id is not None})
    return output


def load_audit_module():
    specification = importlib.util.spec_from_file_location("gc_read_only_audit", AUDIT / "READ_ONLY_AUDIT.py")
    module = importlib.util.module_from_spec(specification)
    assert specification.loader is not None
    specification.loader.exec_module(module)
    return module


AUDIT_MODULE = load_audit_module()


def package_snapshot(path: Path, label: str) -> dict[str, Any]:
    with zipfile.ZipFile(path) as archive:
        bad = archive.testzip()
        if bad:
            raise Stop(f"CRC failure: {path}: {bad}")
        infos = archive.infolist()
        if len([item.filename for item in infos]) != len({item.filename for item in infos}):
            raise Stop(f"duplicate ZIP entries: {path}")
        parts = {item.filename: hashlib.sha256(archive.read(item.filename)).hexdigest() for item in infos if not item.is_dir()}
        for item in infos:
            if not item.is_dir() and item.filename.lower().endswith((".xml", ".rels")):
                ET.fromstring(archive.read(item.filename))
    audit_package, structural = AUDIT_MODULE.inspect_workbook(path, label, {"sha256": digest(path)})
    if not audit_package.get("zip_readable") or audit_package.get("zip_test_result") != "PASS" or not audit_package.get("ooxml_structural_validity"):
        raise Stop(f"OOXML structural validation failed: {path}")
    return {
        "path": str(path), "sha256": digest(path), "byte_count": path.stat().st_size,
        "parts": parts, "part_names": sorted(parts), "relationships_resolved": relationship_signature(path),
        "content_types_resolved": content_type_map(path), "shared_strings": shared_strings(path),
        "normalized_theme": normalized_theme(path), "workbook_sheet_signature": workbook_sheet_signature(path),
        "audit_package": audit_package, "structural": structural,
    }


def val(value: Any) -> Any:
    if isinstance(value, (dt.datetime, dt.date, dt.time)):
        return {"type": type(value).__name__, "iso": value.isoformat()}
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    return repr(value)


def color(value: Any) -> Any:
    if value is None:
        return None
    return {key: val(getattr(value, key, None)) for key in ("type", "rgb", "indexed", "auto", "theme", "tint")}


def side(value: Any) -> Any:
    if value is None:
        return None
    return {"style": value.style, "color": color(value.color)}


def cell_style(cell: Any) -> dict[str, Any]:
    font, fill, border, alignment, protection = cell.font, cell.fill, cell.border, cell.alignment, cell.protection
    return {
        "font": {"name": font.name, "size": font.sz, "bold": font.b, "italic": font.i, "underline": font.u, "strike": font.strike, "color": color(font.color), "vertAlign": font.vertAlign, "charset": font.charset, "family": font.family, "scheme": font.scheme, "outline": font.outline, "shadow": font.shadow},
        "fill": {"type": fill.fill_type, "fg": color(fill.fgColor), "bg": color(fill.bgColor)},
        "border": {key: side(getattr(border, key)) for key in ("left", "right", "top", "bottom", "diagonal", "vertical", "horizontal")} | {"diagonalUp": border.diagonalUp, "diagonalDown": border.diagonalDown, "outline": border.outline},
        "number_format": cell.number_format,
        "alignment": {key: val(getattr(alignment, key, None)) for key in ("horizontal", "vertical", "textRotation", "wrap_text", "shrink_to_fit", "indent", "relativeIndent", "justifyLastLine", "readingOrder")},
        "protection": {"locked": protection.locked, "hidden": protection.hidden},
        "quotePrefix": getattr(cell, "quotePrefix", None),
    }


def semantic_snapshot(path: Path) -> dict[str, Any]:
    before = digest(path)
    workbook = load_workbook(path, data_only=False, keep_links=True)
    cached = load_workbook(path, data_only=True, keep_links=True)
    sheets = []
    for worksheet, cached_worksheet in zip(workbook.worksheets, cached.worksheets):
        cells = {}
        for row in worksheet.iter_rows():
            for cell in row:
                if cell.value is not None or cell.has_style:
                    cells[cell.coordinate] = {"value": val(cell.value), "cached": val(cached_worksheet[cell.coordinate].value), "data_type": cell.data_type, "style": cell_style(cell)}
        rows = {str(key): {"height": value.height, "hidden": value.hidden, "outlineLevel": value.outlineLevel, "collapsed": value.collapsed, "thickTop": getattr(value, "thickTop", None), "thickBottom": getattr(value, "thickBot", None)} for key, value in worksheet.row_dimensions.items()}
        columns = {str(key): {"width": value.width, "hidden": value.hidden, "bestFit": value.bestFit, "outlineLevel": value.outlineLevel, "collapsed": value.collapsed, "min": value.min, "max": value.max} for key, value in worksheet.column_dimensions.items()}
        freeze = worksheet.freeze_panes.coordinate if hasattr(worksheet.freeze_panes, "coordinate") else worksheet.freeze_panes
        sheets.append({
            "name": worksheet.title, "state": worksheet.sheet_state, "dimension": worksheet.calculate_dimension(), "max_row": worksheet.max_row, "max_column": worksheet.max_column,
            "merges": sorted(str(item) for item in worksheet.merged_cells.ranges), "freeze": freeze,
            "auto_filter": worksheet.auto_filter.ref, "tables": sorted(worksheet.tables.keys()),
            "data_validations": len(worksheet.data_validations.dataValidation), "conditional_formatting": len(worksheet.conditional_formatting),
            "protection": repr(worksheet.protection), "cells": cells, "rows": rows, "columns": columns,
        })
    result = {"path": str(path), "sheet_names": workbook.sheetnames, "worksheet_count": len(workbook.worksheets), "defined_names": sorted(str(item) for item in workbook.defined_names.values()), "sheets": sheets}
    workbook.close()
    cached.close()
    if before != digest(path):
        raise Stop(f"read-only semantic inspection changed workbook hash: {path}")
    return result


def normalize_style(value: dict[str, Any]) -> dict[str, Any]:
    result = copy.deepcopy(value)
    if result["font"].get("family") in {2, 2.0}:
        result["font"]["family"] = None
    for key in ("left", "right", "top", "bottom", "diagonal", "vertical", "horizontal"):
        item = result["border"].get(key)
        if isinstance(item, dict) and item.get("style") is None and item.get("color") is None:
            result["border"][key] = None
    result["number_format"] = str(result["number_format"]).replace("\\-", "-")
    return result


def recursive_diff(source: Any, candidate: Any, path: str = "") -> list[dict[str, Any]]:
    output = []
    if type(source) is not type(candidate):
        return [{"path": path, "source": source, "candidate": candidate}]
    if isinstance(source, dict):
        for key in sorted(set(source) | set(candidate)):
            if key == "path" and path == "":
                continue
            if key not in source or key not in candidate:
                output.append({"path": f"{path}/{key}", "source": source.get(key), "candidate": candidate.get(key)})
            else:
                output.extend(recursive_diff(source[key], candidate[key], f"{path}/{key}"))
    elif isinstance(source, list):
        if source != candidate:
            output.append({"path": path, "source": source, "candidate": candidate})
    elif source != candidate:
        output.append({"path": path, "source": source, "candidate": candidate})
    return output


def expected_wrap(config: dict[str, Any], letter: str) -> bool:
    if config["wrapping_mode"] == "TOPIC_ONLY":
        semantic = next(item["semantic"] for item in config["semantic_columns"] if item["letter"] == letter)
        return semantic == "TOPIC"
    return config["wrapping_mode"] == "ALL_BODY"


def semantic_compare(source: dict[str, Any], candidate: dict[str, Any], config: dict[str, Any], mode: str) -> dict[str, Any]:
    errors = []
    normalizations = {"font_family_default": 0, "empty_border_side_elements": 0, "escaped_date_format_literals": 0}
    authorized = {"body_wrap_cells": [], "column_widths": {}, "body_row_heights": {}}
    for key in ("sheet_names", "worksheet_count", "defined_names"):
        if source[key] != candidate[key]:
            errors.append({"field": key, "source": source[key], "candidate": candidate[key]})
    if len(source["sheets"]) != 1 or len(candidate["sheets"]) != 1:
        return {"pass": False, "errors": errors + [{"field": "single_sheet_required"}]}
    first, second = source["sheets"][0], candidate["sheets"][0]
    for key in ("name", "state", "dimension", "max_row", "max_column", "merges", "freeze", "auto_filter", "tables", "data_validations", "conditional_formatting", "protection"):
        if first[key] != second[key]:
            errors.append({"field": key, "source": first[key], "candidate": second[key]})
    if set(first["cells"]) != set(second["cells"]):
        errors.append({"field": "cell_reference_set", "source": sorted(first["cells"]), "candidate": sorted(second["cells"])})
    column_letters = {item["letter"] for item in config["semantic_columns"]}
    for coordinate in sorted(set(first["cells"]) & set(second["cells"])):
        before = first["cells"][coordinate]
        after = second["cells"][coordinate]
        for key in ("value", "cached", "data_type"):
            if before[key] != after[key]:
                errors.append({"cell": coordinate, "field": key, "source": before[key], "candidate": after[key]})
        source_style = copy.deepcopy(before["style"])
        candidate_style = copy.deepcopy(after["style"])
        match = re.fullmatch(r"([A-Z]+)(\d+)", coordinate)
        if match and config["body_start"] <= int(match.group(2)) <= config["body_end"] and match.group(1) in column_letters:
            if mode == "TREATMENT":
                wrap = expected_wrap(config, match.group(1))
            else:
                wrap = bool(source_style["alignment"]["wrap_text"])
            if bool(candidate_style["alignment"]["wrap_text"]) != wrap:
                errors.append({"cell": coordinate, "field": "wrap_text", "expected": wrap, "actual": candidate_style["alignment"]["wrap_text"]})
            if source_style["alignment"]["wrap_text"] != candidate_style["alignment"]["wrap_text"]:
                authorized["body_wrap_cells"].append(coordinate)
            source_style["alignment"]["wrap_text"] = candidate_style["alignment"]["wrap_text"]
        if source_style["font"].get("family") is None and candidate_style["font"].get("family") in {2, 2.0}:
            normalizations["font_family_default"] += 1
        for key in ("left", "right", "top", "bottom", "diagonal", "vertical", "horizontal"):
            item = candidate_style["border"].get(key)
            if source_style["border"].get(key) is None and isinstance(item, dict) and item.get("style") is None and item.get("color") is None:
                normalizations["empty_border_side_elements"] += 1
        if str(source_style["number_format"]).replace("\\-", "-") == str(candidate_style["number_format"]).replace("\\-", "-") and source_style["number_format"] != candidate_style["number_format"]:
            normalizations["escaped_date_format_literals"] += 1
        if normalize_style(source_style) != normalize_style(candidate_style):
            errors.append({"cell": coordinate, "field": "nonauthorized_effective_style", "source": normalize_style(source_style), "candidate": normalize_style(candidate_style)})
    for column in config["semantic_columns"]:
        letter = column["letter"]
        expected = first["columns"].get(letter, {}).get("width") if mode == "NOOP" or config["width_points"][letter] == "PRESERVE" else config["expected_stored_widths"][letter]
        actual = second["columns"].get(letter, {}).get("width")
        authorized["column_widths"][letter] = actual
        if actual is None or expected is None or abs(float(actual) - float(expected)) > 0.02:
            errors.append({"column": letter, "field": "stored_width", "expected": expected, "actual": actual})
        source_props = dict(first["columns"].get(letter, {}))
        candidate_props = dict(second["columns"].get(letter, {}))
        source_props["width"] = candidate_props.get("width")
        if source_props != candidate_props:
            errors.append({"column": letter, "field": "nonauthorized_column_property", "source": source_props, "candidate": candidate_props})
    for row, expected in ((1, 24.0), (2, 30.0)):
        actual = second["rows"].get(str(row), {}).get("height")
        if actual is None or abs(float(actual) - expected) > 0.01:
            errors.append({"row": row, "field": "fixed_height", "expected": expected, "actual": actual})
    if config["body_end"] >= config["body_start"]:
        for row in range(config["body_start"], config["body_end"] + 1):
            source_props = dict(first["rows"].get(str(row), {}))
            candidate_props = dict(second["rows"].get(str(row), {}))
            authorized["body_row_heights"][str(row)] = candidate_props.get("height")
            if mode == "NOOP":
                if source_props != candidate_props:
                    errors.append({"row": row, "field": "no_op_row_property", "source": source_props, "candidate": candidate_props})
            else:
                if candidate_props.get("height") is None or float(candidate_props["height"]) <= 0:
                    errors.append({"row": row, "field": "autofit_height", "actual": candidate_props.get("height")})
                source_props["height"] = candidate_props.get("height")
                if source_props != candidate_props:
                    errors.append({"row": row, "field": "nonauthorized_row_property", "source": source_props, "candidate": candidate_props})
    formulas = [coordinate for coordinate, cell in second["cells"].items() if cell["data_type"] == "f"]
    stored_errors = [coordinate for coordinate, cell in second["cells"].items() if cell["data_type"] == "e" or (isinstance(cell["cached"], str) and cell["cached"].startswith("#"))]
    if formulas:
        errors.append({"field": "unexpected_formulas", "cells": formulas})
    if stored_errors:
        errors.append({"field": "stored_formula_errors", "cells": stored_errors})
    return {"pass": not errors, "errors": errors, "authorized_differences": authorized, "native_serialization_normalizations": normalizations, "formula_count": len(formulas), "stored_formula_error_count": len(stored_errors)}


def package_compare(source_path: Path, candidate_path: Path, source: dict[str, Any], candidate: dict[str, Any], expected_envelope: dict[str, Any] | None) -> dict[str, Any]:
    source_parts = set(source["parts"])
    candidate_parts = set(candidate["parts"])
    added = sorted(candidate_parts - source_parts)
    removed = sorted(source_parts - candidate_parts)
    changed = sorted(part for part in source_parts & candidate_parts if source["parts"][part] != candidate["parts"][part])
    errors = []
    if added != ["docProps/app.xml", "docProps/core.xml"]:
        errors.append({"field": "added_parts", "expected": ["docProps/app.xml", "docProps/core.xml"], "actual": added})
    if removed:
        errors.append({"field": "removed_parts", "actual": removed})
    if expected_envelope is not None:
        for field, actual in (("added_parts", added), ("removed_parts", removed), ("changed_parts", changed)):
            if actual != expected_envelope[field]:
                errors.append({"field": f"cohort_envelope_{field}", "expected": expected_envelope[field], "actual": actual})
    source_relationships = source["relationships_resolved"]
    candidate_without_properties = sorted(item for item in candidate["relationships_resolved"] if item[0] not in PROPERTY_REL_TYPES)
    if source_relationships != candidate_without_properties:
        errors.append({"field": "resolved_relationship_inventory", "source": source_relationships, "candidate_without_properties": candidate_without_properties})
    source_types = source["content_types_resolved"]
    candidate_types = candidate["content_types_resolved"]
    differences = {part: {"source": source_types.get(part), "candidate": candidate_types.get(part)} for part in sorted(source_parts & candidate_parts) if part != "[Content_Types].xml" and source_types.get(part) != candidate_types.get(part)}
    if differences:
        errors.append({"field": "resolved_content_types", "differences": differences})
    if candidate_types.get("docProps/app.xml") != "application/vnd.openxmlformats-officedocument.extended-properties+xml" or candidate_types.get("docProps/core.xml") != "application/vnd.openxmlformats-package.core-properties+xml":
        errors.append({"field": "native_property_content_types"})
    if source["shared_strings"] != candidate["shared_strings"]:
        errors.append({"field": "shared_string_text_sequence"})
    if source["normalized_theme"] != candidate["normalized_theme"]:
        errors.append({"field": "theme_semantics"})
    if source["workbook_sheet_signature"] != candidate["workbook_sheet_signature"]:
        errors.append({"field": "workbook_sheet_inventory"})
    source_risk = source["audit_package"]["risk_indicators"]
    candidate_risk = candidate["audit_package"]["risk_indicators"]
    risk_changes = {}
    for key in sorted(OBJECT_RISK_KEYS):
        if source_risk.get(key) != candidate_risk.get(key):
            risk_changes[key] = {"source": source_risk.get(key), "candidate": candidate_risk.get(key)}
    if risk_changes:
        errors.append({"field": "package_feature_or_risk_inventory", "differences": risk_changes})
    envelope = {"added_parts": added, "removed_parts": removed, "changed_parts": changed}
    return {
        "pass": not errors, "errors": errors, "envelope": envelope,
        "source_part_count": len(source_parts), "candidate_part_count": len(candidate_parts),
        "added_parts": added, "removed_parts": removed, "changed_parts": changed,
        "relationships_equivalent_after_native_id_and_target_normalization": source_relationships == candidate_without_properties,
        "resolved_content_types_preserved": not differences,
        "shared_string_text_sequence_preserved": source["shared_strings"] == candidate["shared_strings"],
        "theme_semantics_preserved": source["normalized_theme"] == candidate["normalized_theme"],
        "workbook_sheet_inventory_preserved": source["workbook_sheet_signature"] == candidate["workbook_sheet_signature"],
        "feature_inventory_preserved": not risk_changes,
        "zip_crc_xml_structural_validation": "PASS",
    }


def parse_kv(text: str) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for line in text.splitlines():
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        if key in result:
            if not isinstance(result[key], list):
                result[key] = [result[key]]
            result[key].append(value)
        else:
            result[key] = value
    return result


def validate_native(values: dict[str, Any], config: dict[str, Any], before_hash: str, after_hash: str) -> dict[str, Any]:
    errors = []
    fixed = {"WORKBOOK_COUNT": "1", "WORKSHEET_COUNT": "1", "WORKSHEET_NAME": config["sheet_name"], "USED_RANGE": config["used_range"], "EXPECTED_USED_RANGE": config["used_range"], "SAVED_STATE": "true", "CLOSED_WITHOUT_SAVE": "true", "TASK_PANE_STATE": "NONE"}
    for key, expected in fixed.items():
        if str(values.get(key)).lower() != str(expected).lower():
            errors.append({"property": key, "expected": expected, "actual": values.get(key)})
    for key, expected in (("ROW_1_HEIGHT", 24.0), ("ROW_2_HEIGHT", 30.0)):
        try:
            if abs(float(values.get(key)) - expected) > 0.01:
                errors.append({"property": key, "expected": expected, "actual": values.get(key)})
        except Exception:
            errors.append({"property": key, "expected": expected, "actual": values.get(key)})
    width_values = values.get("COLUMN_WIDTH_POINTS", [])
    width_values = [width_values] if isinstance(width_values, str) else width_values
    width_map = {item.split(":", 1)[0]: float(item.split(":", 1)[1]) for item in width_values}
    source_struct = AUDITED[config["path"]]["structural_and_semantic_capture"]["worksheets"][0]
    source_width_by_letter = {item["column_letter"]: float(item["stored_width"]) for item in source_struct["stored_column_widths"]}
    for column in config["semantic_columns"]:
        letter = column["letter"]
        if config["width_points"][letter] == "PRESERVE":
            # MODEL is controlled by unchanged stored width and native readback is recorded without prescribing a target.
            if letter not in width_map:
                errors.append({"property": f"width:{letter}", "expected": "recorded preserved width", "actual": None})
        else:
            expected = config["expected_native_widths"][letter]
            if letter not in width_map or abs(width_map[letter] - expected) > 0.1:
                errors.append({"property": f"width:{letter}", "expected": expected, "actual": width_map.get(letter)})
    wrap_values = values.get("BODY_COLUMN_WRAP", [])
    wrap_values = [wrap_values] if isinstance(wrap_values, str) else wrap_values
    wrap_map = {item.split(":", 1)[0]: item.split(":", 1)[1].lower() for item in wrap_values}
    if config["body_end"] >= config["body_start"]:
        for column in config["semantic_columns"]:
            expected = "true" if expected_wrap(config, column["letter"]) else "false"
            if wrap_map.get(column["letter"]) != expected:
                errors.append({"property": f"wrap:{column['letter']}", "expected": expected, "actual": wrap_map.get(column["letter"])})
    height_values = values.get("BODY_ROW_HEIGHT", [])
    height_values = [height_values] if isinstance(height_values, str) else height_values
    height_map = {int(item.split(":", 1)[0]): float(item.split(":", 1)[1]) for item in height_values}
    expected_rows = list(range(config["body_start"], config["body_end"] + 1)) if config["body_end"] >= config["body_start"] else []
    if sorted(height_map) != expected_rows or any(value <= 0 for value in height_map.values()):
        errors.append({"property": "body_row_heights", "expected_rows": expected_rows, "actual": height_map})
    addins = values.get("ADDIN", [])
    addins = [addins] if isinstance(addins, str) else addins
    if any(item.lower().endswith("|true") for item in addins):
        errors.append({"property": "addins", "actual": addins})
    names = {item.split("|", 1)[0] for item in addins}
    if "ATP.xll" not in names or "Solver.xlam" not in names:
        errors.append({"property": "required_addin_state_retrieval", "actual": addins})
    if before_hash != after_hash:
        errors.append({"property": "no_save_hash_preservation", "before": before_hash, "after": after_hash})
    screenshots = values.get("SCREENSHOT", [])
    screenshots = [screenshots] if isinstance(screenshots, str) else screenshots
    for screenshot in screenshots:
        path = Path(screenshot)
        if not path.is_file() or path.stat().st_size == 0:
            errors.append({"property": "screenshot", "path": screenshot})
    return {"pass": not errors, "errors": errors, "properties": values, "width_points": width_map, "source_stored_widths": source_width_by_letter, "wrap_states": wrap_map, "body_row_heights": height_map, "addins": addins, "hash_before": before_hash, "hash_after": after_hash, "screenshots": screenshots}


def visual_risk(source_semantic: dict[str, Any], treatment_semantic: dict[str, Any], config: dict[str, Any]) -> dict[str, Any]:
    sheet = treatment_semantic["sheets"][0]
    semantic_by_letter = {item["letter"]: item["semantic"] for item in config["semantic_columns"]}
    max_lengths = {"TOPIC": 0, "NOTES": 0}
    flagged_cells = []
    for coordinate, cell in sheet["cells"].items():
        match = re.fullmatch(r"([A-Z]+)(\d+)", coordinate)
        if not match or not (config["body_start"] <= int(match.group(2)) <= config["body_end"]):
            continue
        semantic = semantic_by_letter.get(match.group(1))
        if semantic in max_lengths and isinstance(cell["value"], str):
            length = len(cell["value"])
            max_lengths[semantic] = max(max_lengths[semantic], length)
            threshold = 70 if semantic == "TOPIC" else 300
            if length > threshold:
                flagged_cells.append({"cell": coordinate, "semantic": semantic, "length": length, "reason": "long value"})
    tall_rows = []
    for row in range(config["body_start"], config["body_end"] + 1):
        height = sheet["rows"].get(str(row), {}).get("height")
        if height is not None and float(height) > 126:
            tall_rows.append({"row": row, "height": height, "reason": "unusually tall AutoFit result"})
    reasons = []
    if config["visual_mandatory"]:
        reasons.append("user-mandated largest-package, conditional-representative, or order-1 visual review")
    if flagged_cells:
        reasons.append("long TOPIC or NOTES value")
    if tall_rows:
        reasons.append("unusually tall body row")
    return {"required": bool(reasons), "reasons": reasons, "max_lengths": max_lengths, "flagged_cells": flagged_cells, "tall_rows": tall_rows, "clipping_risk_screen": "native AutoFit and wrapping readback required; direct review required when flagged"}


def record_for_order(state: dict[str, Any], order: int) -> dict[str, Any]:
    return next(item for item in state["workbooks"] if item["order"] == order)


def workbook_directory(config: dict[str, Any]) -> Path:
    safe = re.sub(r"[^A-Za-z0-9]+", "-", Path(config["path"]).stem).strip("-")[:50]
    return WORK / f"order-{config['order']:02d}-{config['cohort']}-{safe}"


def copy_with_evidence(source: Path, destination: Path, stage: str) -> dict[str, Any]:
    if destination.exists() or destination.is_symlink():
        raise Stop(f"copy destination already exists: {destination}")
    before_source = file_snapshot(source)
    before_destination = {"path": str(destination), "exists": False}
    shutil.copyfile(source, destination, follow_symlinks=False)
    after_source = file_snapshot(source)
    after_destination = file_snapshot(destination)
    if before_source != after_source or before_source["sha256"] != after_destination["sha256"] or before_source["byte_count"] != after_destination["byte_count"]:
        raise Stop(f"copy identity or active-source preservation failure: {stage}")
    unexpected = sorted(set(after_destination["xattrs_base64"]) - ALLOWED_XATTRS)
    if unexpected:
        raise Stop(f"unexpected temporary attributes after copy: {stage}: {unexpected}")
    return {"stage": stage, "before_source": before_source, "before_destination": before_destination, "after_source": after_source, "after_destination": after_destination, "unexpected_temporary_attributes": []}


def write_inspection_evidence(directory: Path, prefix: str, package: dict[str, Any], semantic: dict[str, Any]) -> None:
    atomic_json(directory / f"{prefix}_package_raw.json", package)
    atomic_json(directory / f"{prefix}_semantic_raw.json", semantic)


def process(order: int) -> None:
    if order not in CONFIG_BY_ORDER:
        raise Stop(f"order {order} is not in the authorized population")
    state = load_state()
    config = CONFIG_BY_ORDER[order]
    record = record_for_order(state, order)
    if record["status"] != "NOT PROCESSED":
        raise Stop(f"order {order} has already begun: {record['status']}")
    earlier = [item for item in state["workbooks"] if item["order"] < order and item["order"] in TARGET_ORDERS]
    if any(item["status"] not in {"PASS", "FAILED", "BLOCKED"} for item in earlier):
        raise Stop(f"an earlier order is incomplete before order {order}")
    if order != 1 and state["workbooks"][0]["status"] != "PASS":
        raise Stop("order-1 controller qualification has not passed")
    if config["cohort"] not in {"C01", "C02", "C08"} and not config["conditional_representative"]:
        if state["cohorts"][config["cohort"]]["status"] != "QUALIFIED":
            raise Stop(f"conditional cohort {config['cohort']} is not qualified")
    assert_target_audit(config)
    monitor(state, f"order-{order}-before-workbook", live=(order == 1))
    record["status"] = "IN PROGRESS"
    save_outputs(state)
    directory = workbook_directory(config)
    if directory.exists():
        raise Stop(f"workbook evidence directory already exists: {directory}")
    directory.mkdir()
    active = ROOT / config["path"]
    record["evidence_directory"] = str(directory)
    record["active_source_preflight"] = file_snapshot(active)
    record["active_git_object"] = run(["git", "rev-parse", f"HEAD:{config['path']}"]).stdout.strip()
    metadata_observations = []
    unexpected_attributes = []

    source_reference = directory / "source-reference-UNOPENED.xlsx"
    copy_evidence = copy_with_evidence(active, source_reference, "source-reference")
    atomic_json(directory / "source_reference_copy_metadata.json", copy_evidence)
    metadata_observations.append({"artifact": str(source_reference), "stage": "after_copy", "xattrs": copy_evidence["after_destination"]["xattrs_base64"]})
    record["source_reference"] = {"path": str(source_reference), "sha256": digest(source_reference), "byte_count": source_reference.stat().st_size}
    source_package = package_snapshot(source_reference, config["path"])
    source_semantic = semantic_snapshot(source_reference)
    write_inspection_evidence(directory, "source_reference", source_package, source_semantic)

    expected_envelope: dict[str, Any] | None = None
    if config["no_op_required"]:
        noop_dir = directory / "no-op-control"
        noop_dir.mkdir()
        noop_path = noop_dir / "no-op-control.xlsx"
        noop_copy = copy_with_evidence(active, noop_path, "no-op-control")
        atomic_json(noop_dir / "copy_metadata.json", noop_copy)
        metadata_observations.append({"artifact": str(noop_path), "stage": "after_copy", "xattrs": noop_copy["after_destination"]["xattrs_base64"]})
        monitor(state, f"order-{order}-before-no-op-excel")
        controller = run(["osascript", str(NOOP_SCRIPT), str(noop_path), config["sheet_name"]], cwd=WORK, check=False, timeout=300)
        (noop_dir / "excel_noop.log").write_text(f"RETURN_CODE={controller.returncode}\nSTDOUT\n{controller.stdout}\nSTDERR\n{controller.stderr}", encoding="utf-8")
        noop_values = parse_kv(controller.stdout)
        after_noop = file_snapshot(noop_path)
        metadata_observations.append({"artifact": str(noop_path), "stage": "after_excel_save", "xattrs": after_noop["xattrs_base64"]})
        unexpected = sorted(set(after_noop["xattrs_base64"]) - ALLOWED_XATTRS)
        if unexpected:
            raise Stop(f"unexpected no-op temporary attributes: {unexpected}")
        if controller.returncode or noop_values.get("SAVE_COUNT") != "1" or noop_values.get("SAVED_AFTER_SAVE") != "true" or noop_values.get("CLOSED_WITHOUT_SECOND_SAVE") != "true" or noop_values.get("TASK_PANE_STATE") != "NONE":
            raise Stop(f"no-op controller or exact-save gate failed: order {order}: {controller.stderr}")
        time.sleep(1)
        monitor(state, f"order-{order}-after-no-op-excel")
        noop_package = package_snapshot(noop_path, config["path"])
        noop_semantic = semantic_snapshot(noop_path)
        write_inspection_evidence(noop_dir, "no_op", noop_package, noop_semantic)
        raw_diff = recursive_diff(source_semantic, noop_semantic)
        atomic_json(noop_dir / "semantic_comparison_raw.json", {"difference_count": len(raw_diff), "differences": raw_diff})
        semantic_result = semantic_compare(source_semantic, noop_semantic, config, "NOOP")
        package_result = package_compare(source_reference, noop_path, source_package, noop_package, None)
        atomic_json(noop_dir / "semantic_comparison_normalized.json", semantic_result)
        atomic_json(noop_dir / "package_comparison_normalized.json", package_result)
        if not semantic_result["pass"] or not package_result["pass"]:
            raise Stop(f"conditional representative no-op envelope failed without retry: order {order}")
        expected_envelope = package_result["envelope"]
        record["no_op_control"] = {"path": str(noop_path), "sha256": digest(noop_path), "byte_count": noop_path.stat().st_size, "save_count": 1, "package": "PASS", "semantic": "PASS", "envelope": expected_envelope}
    elif config["cohort"] in {"C01", "C02", "C08"}:
        expected_envelope = {"added_parts": ["docProps/app.xml", "docProps/core.xml"], "removed_parts": [], "changed_parts": sorted(ORDER1_CHANGED_PARTS)}
    else:
        expected_envelope = state["cohorts"][config["cohort"]]["serialization_envelope"]
        if expected_envelope is None:
            raise Stop(f"missing qualified cohort envelope for order {order}")

    accepted = None
    for attempt_number in range(1, 4):
        monitor(state, f"order-{order}-attempt-{attempt_number}-before-copy")
        attempt_dir = directory / f"attempt-{attempt_number}"
        attempt_dir.mkdir()
        treatment = attempt_dir / "treatment.xlsx"
        treatment_copy = copy_with_evidence(active, treatment, f"treatment-attempt-{attempt_number}")
        atomic_json(attempt_dir / "copy_metadata.json", treatment_copy)
        metadata_observations.append({"artifact": str(treatment), "stage": "after_copy", "xattrs": treatment_copy["after_destination"]["xattrs_base64"]})
        attempt = {"attempt": attempt_number, "path": str(treatment), "status": "FRESH COPY CREATED", "source_sha256": digest(active), "save_count": 0}
        record["attempts"].append(attempt)
        record["attempt_count"] = attempt_number
        save_outputs(state)
        monitor(state, f"order-{order}-attempt-{attempt_number}-before-treatment-excel")
        controller = run([
            "osascript", str(TREATMENT_SCRIPT), str(treatment), config["sheet_name"], config["title_range"],
            config["header_range"], config["body_range"], config["topic_range"], config["wrapping_mode"], config["setter_spec"],
        ], cwd=WORK, check=False, timeout=300)
        (attempt_dir / "excel_treatment.log").write_text(f"RETURN_CODE={controller.returncode}\nSTDOUT\n{controller.stdout}\nSTDERR\n{controller.stderr}", encoding="utf-8")
        values = parse_kv(controller.stdout)
        attempt.update({"controller_return_code": controller.returncode, "controller_stdout": controller.stdout, "controller_stderr": controller.stderr, "hash_after_controller": digest(treatment), "xattrs_after_controller": xattrs(treatment)})
        metadata_observations.append({"artifact": str(treatment), "stage": "after_excel_save", "xattrs": attempt["xattrs_after_controller"]})
        unexpected = sorted(set(attempt["xattrs_after_controller"]) - ALLOWED_XATTRS)
        if unexpected:
            unexpected_attributes.extend({"attempt": attempt_number, "attribute": item} for item in unexpected)
            raise Stop(f"unexpected treatment temporary attributes: {unexpected}")
        time.sleep(1)
        monitor(state, f"order-{order}-attempt-{attempt_number}-after-treatment-excel")
        if controller.returncode:
            phase_match = re.search(r"PHASE=([^|]+)", controller.stderr)
            phase = phase_match.group(1) if phase_match else "UNKNOWN"
            attempt.update({"status": "CONTROLLER FAILURE", "phase": phase})
            retryable = attempt_number < 3 and digest(treatment) == digest(active) and phase not in {"EXACTLY_ONE_SAVE", "CLOSE_WITHOUT_SECOND_SAVE", "UNKNOWN"}
            if retryable:
                attempt["retry_reason"] = f"specifically diagnosed temporary controller failure before save at phase {phase}"
                record["retry_count"] += 1
                save_outputs(state)
                continue
            raise Stop(f"non-retryable or exhausted treatment-controller failure: order {order}: {controller.stderr}")
        if values.get("SAVE_COUNT") != "1" or values.get("SAVED_AFTER_SAVE") != "true" or values.get("CLOSED_WITHOUT_SECOND_SAVE") != "true" or values.get("TASK_PANE_STATE") != "NONE":
            raise Stop(f"unexplained save-count, saved-state, closure, or task-pane result: order {order}")
        attempt["save_count"] = 1
        record["save_count"] += 1
        treatment_package = package_snapshot(treatment, config["path"])
        treatment_semantic = semantic_snapshot(treatment)
        write_inspection_evidence(attempt_dir, "treatment", treatment_package, treatment_semantic)
        raw_diff = recursive_diff(source_semantic, treatment_semantic)
        atomic_json(attempt_dir / "semantic_comparison_raw.json", {"difference_count": len(raw_diff), "differences": raw_diff})
        package_result = package_compare(source_reference, treatment, source_package, treatment_package, expected_envelope)
        semantic_result = semantic_compare(source_semantic, treatment_semantic, config, "TREATMENT")
        atomic_json(attempt_dir / "package_comparison_normalized.json", package_result)
        atomic_json(attempt_dir / "semantic_comparison_normalized.json", semantic_result)
        if not package_result["pass"]:
            raise Stop(f"package divergence outside authority; no retry: order {order}: {package_result['errors'][:2]}")
        if not semantic_result["pass"]:
            raise Stop(f"semantic divergence outside authority; no retry: order {order}: {semantic_result['errors'][:2]}")
        visual = visual_risk(source_semantic, treatment_semantic, config)
        atomic_json(attempt_dir / "visual_review_scope.json", visual)
        visual_directory = attempt_dir / "native-visual"
        if visual["required"]:
            visual_directory.mkdir()
        before_readback = digest(treatment)
        monitor(state, f"order-{order}-attempt-{attempt_number}-before-native-readback")
        readback = run([
            "osascript", str(READBACK_SCRIPT), str(treatment), config["sheet_name"], config["used_range"],
            str(config["body_start"]), str(config["body_end"]), ";".join(item["letter"] for item in config["semantic_columns"]),
            "YES" if visual["required"] else "NO", str(visual_directory if visual["required"] else WORK),
        ], cwd=WORK, check=False, timeout=360)
        after_readback = digest(treatment)
        (attempt_dir / "excel_readback.log").write_text(f"RETURN_CODE={readback.returncode}\nHASH_BEFORE={before_readback}\nSTDOUT\n{readback.stdout}\nSTDERR\n{readback.stderr}\nHASH_AFTER={after_readback}\n", encoding="utf-8")
        metadata_after_readback = xattrs(treatment)
        metadata_observations.append({"artifact": str(treatment), "stage": "after_native_no_save_review", "xattrs": metadata_after_readback})
        unexpected = sorted(set(metadata_after_readback) - ALLOWED_XATTRS)
        if unexpected:
            unexpected_attributes.extend({"attempt": attempt_number, "attribute": item} for item in unexpected)
            raise Stop(f"unexpected native-readback temporary attributes: {unexpected}")
        time.sleep(1)
        monitor(state, f"order-{order}-attempt-{attempt_number}-after-native-readback")
        if readback.returncode:
            raise Stop(f"native readback failure; treatment retained without retry: order {order}: {readback.stderr}")
        native = validate_native(parse_kv(readback.stdout), config, before_readback, after_readback)
        atomic_json(attempt_dir / "native_readback.json", native)
        if not native["pass"]:
            raise Stop(f"native property validation failure; no treatment adjustment: order {order}: {native['errors'][:2]}")
        final_metadata = xattrs(treatment)
        metadata_observations.append({"artifact": str(treatment), "stage": "final_validation", "xattrs": final_metadata})
        attempt.update({"status": "AUTOMATED VALIDATION PASS", "package": "PASS", "semantic": "PASS", "native": "PASS", "visual_required": visual["required"], "visual_scope": visual, "screenshot_paths": native["screenshots"], "sha256": digest(treatment), "byte_count": treatment.stat().st_size})
        accepted = {"attempt": attempt_number, "path": str(treatment), "sha256": digest(treatment), "byte_count": treatment.stat().st_size, "package_envelope": package_result["envelope"], "visual_required": visual["required"], "visual_scope": visual, "screenshots": native["screenshots"]}
        record["package"] = "PASS"
        record["semantic"] = "PASS"
        record["native"] = "PASS"
        record["temporary_metadata"] = "PASS"
        record["visual"] = "PENDING DIRECT REVIEW" if visual["required"] else "NOT REQUIRED — NO MANDATED REPRESENTATIVE OR AUTOMATED ANOMALY FLAG"
        record["status"] = "PENDING VISUAL REVIEW" if visual["required"] else "PASS"
        record["accepted_treatment"] = accepted
        record["temporary_metadata_observations"] = metadata_observations
        record["unexpected_temporary_attributes"] = unexpected_attributes
        break
    if accepted is None:
        raise Stop(f"treatment attempts exhausted: order {order}")
    if order == 1:
        state["order_1_repeated_from_fresh_copies"] = True
    if record["status"] == "PASS":
        qualify_after_pass(state, config, accepted)
    state["status"] = f"ORDER {order} AUTOMATED VALIDATION COMPLETE" if record["status"] != "PASS" else f"ORDER {order} PASS"
    monitor(state, f"order-{order}-final-workbook-monitor")
    save_outputs(state)
    print(json.dumps({"order": order, "status": record["status"], "visual": record["visual"], "attempts": record["attempt_count"], "retries": record["retry_count"], "evidence_directory": str(directory), "screenshots": accepted["screenshots"]}, indent=2))


def qualify_after_pass(state: dict[str, Any], config: dict[str, Any], accepted: dict[str, Any]) -> None:
    cohort = config["cohort"]
    if config["order"] == 1:
        for pilot in ("C01", "C02", "C08"):
            state["cohorts"][pilot]["status"] = "QUALIFIED"
            state["cohorts"][pilot]["serialization_envelope"] = accepted["package_envelope"]
    if config["conditional_representative"]:
        state["cohorts"][cohort]["status"] = "QUALIFIED"
        state["cohorts"][cohort]["serialization_envelope"] = accepted["package_envelope"]


def record_noop_representative_failure(order: int) -> None:
    state = load_state()
    config = CONFIG_BY_ORDER.get(order)
    if config is None or not config["conditional_representative"]:
        raise Stop("no-op failure recording is limited to a documented conditional representative")
    record = record_for_order(state, order)
    if record["status"] != "IN PROGRESS":
        raise Stop(f"order {order} is not an interrupted representative no-op operation")
    directory = workbook_directory(config)
    source_reference = directory / "source-reference-UNOPENED.xlsx"
    noop_path = directory / "no-op-control/no-op-control.xlsx"
    package_path = directory / "no-op-control/package_comparison_normalized.json"
    semantic_path = directory / "no-op-control/semantic_comparison_normalized.json"
    required = (source_reference, noop_path, package_path, semantic_path)
    if any(not path.is_file() for path in required):
        raise Stop("representative failure evidence is incomplete")
    package = json.loads(package_path.read_text(encoding="utf-8"))
    semantic = json.loads(semantic_path.read_text(encoding="utf-8"))
    if package.get("pass") is not False and semantic.get("pass") is not False:
        raise Stop("representative no-op evidence does not contain a failed comparison")
    noop_snapshot = file_snapshot(noop_path)
    unexpected = sorted(set(noop_snapshot["xattrs_base64"]) - ALLOWED_XATTRS)
    if unexpected:
        raise Stop(f"unexpected temporary attributes on failed no-op control: {unexpected}")
    failure = {
        "status": "FAILED",
        "scope": "conditional representative no-op control",
        "reason": "source-to-no-op native serialization exceeded the permitted semantic/package envelope",
        "retry_permitted": False,
        "treatment_created_or_opened": False,
        "package_errors": package.get("errors", []),
        "semantic_errors": semantic.get("errors", []),
        "raw_evidence_retained": True,
        "time_utc": utcnow(),
    }
    atomic_json(directory / "REPRESENTATIVE_NOOP_FAILURE.json", failure)
    record.update({
        "evidence_directory": str(directory),
        "source_reference": {"path": str(source_reference), "sha256": digest(source_reference), "byte_count": source_reference.stat().st_size},
        "no_op_control": {
            "path": str(noop_path), "sha256": digest(noop_path), "byte_count": noop_path.stat().st_size,
            "save_count": 1, "package": "FAIL" if package.get("pass") is False else "PASS",
            "semantic": "FAIL" if semantic.get("pass") is False else "PASS",
        },
        "status": "FAILED", "attempt_count": 0, "retry_count": 0, "save_count": 1,
        "package": "FAILED — REPRESENTATIVE NO-OP" if package.get("pass") is False else "PASS",
        "semantic": "FAILED — REPRESENTATIVE NO-OP" if semantic.get("pass") is False else "PASS",
        "native": "NOT RUN — TREATMENT NOT CREATED", "visual": "NOT RUN — TREATMENT NOT CREATED",
        "temporary_metadata": "PASS", "failure": failure,
        "temporary_metadata_observations": [
            {"artifact": str(source_reference), "stage": "retained_unopened_source_reference", "xattrs": xattrs(source_reference)},
            {"artifact": str(noop_path), "stage": "retained_after_exactly_one_native_noop_save", "xattrs": noop_snapshot["xattrs_base64"]},
        ],
        "unexpected_temporary_attributes": [],
        "active_source_post_failure": file_snapshot(ROOT / config["path"]),
    })
    cohort = config["cohort"]
    state["cohorts"][cohort]["status"] = "BLOCKED BY REPRESENTATIVE NO-OP FAILURE"
    state["cohorts"][cohort]["serialization_envelope"] = None
    for remaining in state["workbooks"]:
        if remaining["cohort"] == cohort and remaining["order"] != order and remaining["status"] == "NOT PROCESSED":
            remaining.update({
                "status": "BLOCKED", "package": "NOT RUN", "semantic": "NOT RUN", "native": "NOT RUN",
                "visual": "NOT RUN", "temporary_metadata": "NOT RUN", "attempt_count": 0,
                "retry_count": 0, "save_count": 0,
                "blocked_reason": f"cohort {cohort} representative order {order} failed its no-op serialization envelope",
            })
    state["status"] = f"ORDER {order} FAILED — COHORT {cohort} BLOCKED; INDEPENDENT COHORTS MAY CONTINUE"
    monitor(state, f"order-{order}-representative-noop-failure")
    save_outputs(state)
    print(json.dumps({
        "order": order, "status": record["status"], "cohort": cohort,
        "cohort_status": state["cohorts"][cohort]["status"],
        "treatment_created_or_opened": False,
        "blocked_orders": [item["order"] for item in state["workbooks"] if item["cohort"] == cohort and item["status"] == "BLOCKED"],
    }, indent=2))


def approve_visual(order: int, outcome: str, notes: str) -> None:
    state = load_state()
    if order not in CONFIG_BY_ORDER:
        raise Stop("visual decision order is outside the campaign")
    config = CONFIG_BY_ORDER[order]
    record = record_for_order(state, order)
    if record["status"] != "PENDING VISUAL REVIEW":
        raise Stop(f"order {order} is not awaiting visual review")
    screenshots = [Path(path) for path in record["accepted_treatment"]["screenshots"]]
    if not screenshots or any(not path.is_file() or path.stat().st_size == 0 for path in screenshots):
        raise Stop("native screenshot evidence is incomplete")
    decision = {"status": outcome, "time_utc": utcnow(), "reviewer": "Codex direct native screenshot inspection", "notes": notes, "screenshots": [{"path": str(path), "sha256": digest(path), "byte_count": path.stat().st_size} for path in screenshots], "scope": record["accepted_treatment"]["visual_scope"]}
    atomic_json(workbook_directory(config) / "VISUAL_REVIEW_DECISION.json", decision)
    record["visual"] = outcome
    if outcome == "PASS":
        record["status"] = "PASS"
        qualify_after_pass(state, config, record["accepted_treatment"])
        state["status"] = f"ORDER {order} PASS"
    else:
        record["status"] = "FAILED"
        state["status"] = f"ORDER {order} FAILED — VISUAL"
        if config["conditional_representative"]:
            state["cohorts"][config["cohort"]]["status"] = "BLOCKED BY REPRESENTATIVE VISUAL FAILURE"
    monitor(state, f"order-{order}-post-visual-decision")
    save_outputs(state)
    print(json.dumps({"order": order, "visual": outcome, "status": record["status"], "cohort": config["cohort"], "cohort_status": state["cohorts"][config["cohort"]]["status"]}, indent=2))


def finalize() -> None:
    state = load_state()
    incomplete = [item for item in state["workbooks"] if item["status"] not in {"PASS", "FAILED", "BLOCKED"}]
    if incomplete:
        raise Stop(f"campaign cannot finalize with nonterminal records: {[(item['order'], item['status']) for item in incomplete]}")
    final_monitor = monitor(state, "campaign-final-full-preservation-gate", full_hash=True, live=True)
    for config in CONFIGS:
        assert_target_audit(config)
    assert_active_workbooks()
    if excel_running() or lock_files():
        raise Stop("Excel or lock file present at final gate")
    counts = {
        "passed": sum(item["status"] == "PASS" for item in state["workbooks"]),
        "failed": sum(item["status"] == "FAILED" for item in state["workbooks"]),
        "blocked": sum(item["status"] == "BLOCKED" for item in state["workbooks"]),
        "unprocessed": sum(item["status"] == "NOT PROCESSED" for item in state["workbooks"]),
    }
    attempts = sum(item["attempt_count"] for item in state["workbooks"])
    retries = sum(item["retry_count"] for item in state["workbooks"])
    treatment_saves = sum(
        attempt.get("save_count", 0)
        for item in state["workbooks"]
        for attempt in item.get("attempts", [])
    )
    noop_saves = sum(item.get("no_op_control", {}).get("save_count", 0) for item in state["workbooks"])
    completion = "PASS" if counts["failed"] == 0 and counts["blocked"] == 0 else "COMPLETE WITH CONTROLLED FAILURES AND BLOCKED COHORT MEMBERS"
    final = {
        "status": f"{completion} — STOPPED BEFORE ACTIVE-WORKBOOK REPLACEMENT DECISION",
        "time_utc": utcnow(), "workspace_retained": str(WORK), "counts": counts,
        "attempts_used": attempts, "retries_used": retries,
        "treatment_saves": treatment_saves, "no_op_control_saves": noop_saves,
        "total_native_excel_saves": treatment_saves + noop_saves,
        "cohort_qualification": state["cohorts"], "repository": final_monitor["repository"],
        "active_sources_preserved": True, "preexisting_archive_transcripts_public_preserved": True,
        "prior_evidence_directories_preserved": True, "excel_closed": True, "lock_files": [],
        "order_1_repeated_from_fresh_active_source_copies": state["order_1_repeated_from_fresh_copies"],
        "active_workbook_replacement_performed": False,
        "git_index_clean": True, "tracked_files_modified": False,
        "git_status_only_new_untracked_campaign_folder": True,
    }
    atomic_json(FINAL, final)
    state["final_gate"] = final
    state["status"] = final["status"]
    save_outputs(state)
    report_lines = [
        "# Final Campaign Report",
        "",
        f"**Status:** {final['status']}",
        "",
        f"**Campaign folder:** `{WORK}`",
        "",
        "## Outcome",
        "",
        f"- Population: 41 eligible workbooks, orders 1–24 and 26–42.",
        f"- Passed: {counts['passed']}.",
        f"- Failed: {counts['failed']}.",
        f"- Blocked: {counts['blocked']}.",
        f"- Unprocessed: {counts['unprocessed']}.",
        f"- Treatment attempts: {attempts}; treatment retries: {retries}.",
        f"- Native Excel saves: {treatment_saves} treatment saves and {noop_saves} no-op-control saves, {treatment_saves + noop_saves} total.",
        "- Order 1 was repeated from fresh active-source copies: one unopened source reference and one independent fresh treatment.",
        "- No active workbook was opened, saved, modified, moved, renamed, replaced, or deleted.",
        "- The campaign stops before any active-workbook replacement decision.",
        "",
        "## Cohort qualification",
        "",
        "| Cohort | Result | Representative |",
        "|---|---|---|",
    ]
    for cohort in sorted(state["cohorts"]):
        item = state["cohorts"][cohort]
        report_lines.append(f"| {cohort} | {item['status']} | {item.get('representative') or 'Order-1 pilot envelope'} |")
    report_lines.extend([
        "",
        "## Workbook disposition and validation evidence",
        "",
        "| Order | Cohort | Status | Attempts | Retries | Saves | Package | Semantic | Native | Visual | Temporary metadata |",
        "|---:|---|---|---:|---:|---:|---|---|---|---|---|",
    ])
    for item in state["workbooks"]:
        report_lines.append(
            f"| {item['order']} | {item['cohort']} | {item['status']} | {item['attempt_count']} | {item['retry_count']} | {item['save_count']} | "
            f"{item['package']} | {item['semantic']} | {item['native']} | {item['visual']} | {item['temporary_metadata']} |"
        )
    report_lines.extend(["", "## Controlled failures", ""])
    for item in state["workbooks"]:
        if item["status"] != "FAILED":
            continue
        failure = item.get("failure", {})
        package_errors = failure.get("package_errors", [])
        semantic_errors = failure.get("semantic_errors", [])
        report_lines.extend([
            f"### Order {item['order']} — {item['cohort']}",
            "",
            f"- Active source: `{item['path']}`",
            "- Failure stage: conditional representative no-op control; no treatment was created or opened.",
            f"- Package errors: `{json.dumps(package_errors, ensure_ascii=False, sort_keys=True)}`",
            f"- Semantic errors: `{json.dumps(semantic_errors, ensure_ascii=False, sort_keys=True)}`",
            "- Retry: not permitted; raw and normalized comparison evidence is retained unchanged.",
            "",
        ])
    report_lines.extend([
        "## Preservation and final repository gate",
        "",
        f"- Authorized primary baseline, HEAD, local origin/main, and live origin/main: `{BASELINE}`.",
        f"- GitHub Actions run `{RUN_ID}`: completed successful push run for the exact baseline.",
        "- Branch: `main`; tracked worktree diff: empty; cached diff: empty; Git index: clean.",
        "- Git status contains only this new untracked campaign folder.",
        "- The tracked executable `.githooks/pre-push` hook remains exact.",
        "- All 45 active workbook identities and fixed metadata remain exact, including the 41 targets and four preserved exclusions.",
        "- Every pre-existing archive record, archived transcript, Public Edition path, and retained prior-evidence path remains preserved under the final full gate.",
        "- Public Edition preservation uses complete fixed metadata for every path plus its read-only native Git index/blob mapping; remote-backed worktree files were not materialized or modified.",
        "- Capture-only temporary extended attributes were observed but were not repaired, normalized, removed, restored, or copied back. No unexpected temporary attribute was accepted.",
        "- Native directory `mtime_ns` propagation on the two authorized campaign ancestor directories is retained as a raw operating-system observation; no content or child path outside the authorized campaign folder changed.",
        "- Microsoft Excel is closed and no workbook lock file remains.",
        "- All previous evidence directories and the complete new campaign folder are retained unchanged; no cleanup was performed.",
        "",
        "## Replacement boundary",
        "",
        "No active-workbook replacement occurred. This campaign makes no replacement recommendation or decision and stops at the staging-and-validation boundary.",
    ])
    FINAL_REPORT.write_text("\n".join(report_lines) + "\n", encoding="utf-8")
    # A final read-only Git confirmation after report creation proves that the
    # last evidence write remained inside the authorized untracked folder.
    final["post_report_repository_confirmation"] = repo_state(live=True)
    atomic_json(FINAL, final)
    state["final_gate"] = final
    save_outputs(state)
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
    noop_failure_parser = commands.add_parser("record-noop-failure")
    noop_failure_parser.add_argument("order", type=int)
    commands.add_parser("finalize")
    arguments = parser.parse_args()
    if arguments.command == "prepare":
        prepare()
    elif arguments.command == "process":
        process(arguments.order)
    elif arguments.command == "approve-visual":
        approve_visual(arguments.order, arguments.outcome, arguments.notes)
    elif arguments.command == "record-noop-failure":
        record_noop_representative_failure(arguments.order)
    else:
        finalize()


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"CAMPAIGN_ERROR={type(error).__name__}: {error}", file=sys.stderr)
        raise
