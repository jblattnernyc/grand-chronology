#!/usr/bin/env python3
"""Controlled temporary-copy Excel conformity campaign.

This program is intentionally anchored to the single authorized 2026-08-13
Grand Chronology campaign.  It never writes to the repository and never opens
an active workbook in Excel.
"""

from __future__ import annotations

import argparse
import base64
import csv
import ctypes
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import time
import unicodedata
import zipfile
from copy import copy
from pathlib import Path, PurePosixPath
from typing import Any
from xml.etree import ElementTree as ET

from openpyxl import load_workbook
from openpyxl.utils import get_column_letter, range_boundaries
from PIL import Image, ImageDraw


ROOT = Path("/Users/john-blattner/Documents/GRAND CHRONOLOGY")
BATCH = Path("/Users/john-blattner/Documents/GC-EXCEL-BATCH-STAGING-20260813.p8S2b3")
AUDIT = ROOT / "GC ARCHIVE/GC 2026/GC EXCEL CONFORMITY ROLLOUT PREFLIGHT AUDIT - 2026-08-13"
PLAN = AUDIT / "ROLLOUT_AND_VALIDATION_PLAN.md"
MANIFEST_PATH = AUDIT / "WORKBOOK_MANIFEST.json"
PACKAGE_PATH = AUDIT / "PACKAGE_INVENTORY.json"
COHORTS_PATH = AUDIT / "STRUCTURAL_COHORTS.csv"
BASELINE = "631310ee4609bbcf93ad1a757cf87e194cb5d470"
ACTIONS_RUN = "31728610455"
PRIOR_FAILED = Path("/Users/john-blattner/Documents/GC-C01-ORDER1-20260813.NCDFww")
STATE_PATH = BATCH / "campaign_state.json"
BATCH_MANIFEST_PATH = BATCH / "batch_manifest.json"
STATUS_CSV = BATCH / "workbook_status.csv"
SUMMARY_MD = BATCH / "BATCH_SUMMARY.md"
FINAL_GATE_PATH = BATCH / "FINAL_GATE.json"
SAVE_SCRIPT = BATCH / "excel_save.applescript"
READBACK_SCRIPT = BATCH / "excel_readback.applescript"
ADDIN_PROBE = BATCH / "addin_probe.applescript"
UI_PROBE = BATCH / "ui_probe.applescript"

ELIGIBLE_ORDERS = list(range(1, 25)) + list(range(26, 43))
PILOT_COHORTS = {"C01", "C02", "C08"}
CONDITIONAL_REP = {
    "C09": 26, "C10": 30, "C07": 31, "C03": 34, "C04": 38,
    "C06": 39, "C05": 40, "C13": 41, "C14": 42,
}
REQUIRED_VISUAL_ORDERS = {1, 4, 11, 24, 26, 30, 31, 34, 38, 39, 40, 41, 42}
PRESERVED = [
    "GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/GC COSMOLOGY.xlsx",
    "GC TEXT FILES/GC GPT-5.6/GC MUSIC/GC MUSIC.xlsx",
    "GC TEXT FILES/GC GPT-5.6/GC FIELDS/GC FIELDS.xlsx",
    "GC TEXT FILES/GC GPT-5.6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx",
]
ALLOWED_TEMP_XATTRS = {
    "com.apple.quarantine", "com.apple.lastuseddate#PS",
    "com.apple.provenance", "com.apple.decmpfs",
}
NATIVE_CHANGED_PART_ALLOWLIST = {
    "[Content_Types].xml", "_rels/.rels", "docProps/app.xml",
    "docProps/core.xml", "xl/workbook.xml", "xl/worksheets/sheet1.xml",
    "xl/styles.xml",
}
FORBIDDEN_PART_PATTERNS = (
    "webextension", "taskpane", "customxml", "externallink", "connection",
    "querytable", "vbaproject", "macrosheet", "dialogsheet", "embedding",
    "activex", "drawing", "chart", "comments", "threadedcomment", "pivot",
    "slicer", "printersettings", "officescript", "person.xml",
)
TRANSIENT_APPLESCRIPT_CODES = {-1712, -609, -600}

SEMANTIC_POINT_TARGETS = {
    "TOPIC": 180.0, "DATE": 70.0, "TIMESTAMP (ISO 8601)": None,
    "AUTO-GENERATED TITLE": 180.0, "CONVERSATION ID": 240.0,
    "FILE NAME": 260.0, "NOTES": 360.0,
}
POINT_TO_EXCEL_WIDTH = {
    180.0: 30.0, 70.0: 11.6640625, 170.0: 28.33203125,
    150.0: 25.0, 240.0: 40.0, 260.0: 43.33203125,
    360.0: 60.0,
}


class CampaignStop(RuntimeError):
    pass


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def run(cmd: list[str], cwd: Path | None = None, check: bool = True,
        timeout: int = 180) -> subprocess.CompletedProcess[str]:
    p = subprocess.run(cmd, cwd=str(cwd) if cwd else None, text=True,
                       capture_output=True, timeout=timeout)
    if check and p.returncode:
        raise CampaignStop(
            f"Command failed ({p.returncode}): {' '.join(cmd)}\n"
            f"stdout={p.stdout}\nstderr={p.stderr}"
        )
    return p


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def json_write(path: Path, data: Any) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n")
    os.replace(tmp, path)


def load_json(path: Path) -> Any:
    return json.loads(path.read_text())


def slug(order: int, cohort: str, relative: str) -> str:
    stem = Path(relative).stem
    clean = re.sub(r"[^A-Za-z0-9]+", "-", stem).strip("-")[:52]
    return f"ORDER-{order:02d}_{cohort}_{clean}"


def parse_plan() -> list[dict[str, Any]]:
    lines = PLAN.read_text().splitlines()
    order_rows: dict[int, dict[str, Any]] = {}
    semantic_rows: dict[int, dict[str, Any]] = {}
    section = None
    for line in lines:
        if line.startswith("## Exact proposed workbook order"):
            section = "order"
            continue
        if line.startswith("## Per-workbook semantic mapping"):
            section = "semantic"
            continue
        if line.startswith("## ") and section:
            section = None
        if not re.match(r"^\|\s*\d+\s*\|", line):
            continue
        cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line)[1:-1]]
        if section == "order" and len(cells) >= 5:
            o = int(cells[0])
            order_rows[o] = {"order": o, "cohort": cells[1], "relative_path": cells[2],
                             "disposition": cells[3], "required_action": cells[4]}
        elif section == "semantic" and len(cells) >= 9:
            o = int(cells[0])
            semantic_rows[o] = {
                "semantic_mapping": cells[2], "title_range": cells[3],
                "header_range": cells[4], "body_range": cells[5],
                "intended_widths": cells[6], "wrapping_rule": cells[7],
                "autofit_range": cells[8],
            }
    rows = []
    for o in ELIGIBLE_ORDERS:
        if o not in order_rows or o not in semantic_rows:
            raise CampaignStop(f"Plan parsing failed for order {o}")
        row = order_rows[o] | semantic_rows[o]
        mapping = []
        for item in row["semantic_mapping"].split("|"):
            m = re.match(r"\s*([A-Z]+)=([^→]+)→(.+?)\s*$", item)
            if not m:
                raise CampaignStop(f"Malformed semantic mapping order {o}: {item}")
            mapping.append({"column": m.group(1), "historical": m.group(2).strip(),
                            "semantic": m.group(3).strip()})
        row["mapping"] = mapping
        row["columns"] = [m["column"] for m in mapping]
        rows.append(row)
    if [r["order"] for r in rows] != ELIGIBLE_ORDERS or len({r["relative_path"] for r in rows}) != 41:
        raise CampaignStop("Exact campaign population mismatch")
    return rows


# macOS xattr access for the bundled Python build.
_libc = ctypes.CDLL("/usr/lib/libSystem.B.dylib", use_errno=True)
_libc.listxattr.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_size_t, ctypes.c_int]
_libc.listxattr.restype = ctypes.c_ssize_t
_libc.getxattr.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_void_p,
                           ctypes.c_size_t, ctypes.c_uint32, ctypes.c_int]
_libc.getxattr.restype = ctypes.c_ssize_t


def xattrs(path: Path) -> dict[str, str]:
    pb = os.fsencode(path)
    n = _libc.listxattr(pb, None, 0, 0)
    if n < 0:
        raise OSError(ctypes.get_errno(), os.strerror(ctypes.get_errno()), str(path))
    if n == 0:
        return {}
    buf = ctypes.create_string_buffer(n)
    got = _libc.listxattr(pb, buf, n, 0)
    if got < 0:
        raise OSError(ctypes.get_errno(), os.strerror(ctypes.get_errno()), str(path))
    names = [os.fsdecode(v) for v in bytes(buf.raw[:got]).split(b"\0") if v]
    result = {}
    for name in names:
        nb = os.fsencode(name)
        size = _libc.getxattr(pb, nb, None, 0, 0, 0)
        if size < 0:
            raise OSError(ctypes.get_errno(), os.strerror(ctypes.get_errno()), str(path))
        value = ctypes.create_string_buffer(size) if size else None
        got2 = _libc.getxattr(pb, nb, value, size, 0, 0)
        if got2 < 0:
            raise OSError(ctypes.get_errno(), os.strerror(ctypes.get_errno()), str(path))
        raw = b"" if size == 0 else bytes(value.raw[:got2])
        result[name] = base64.b64encode(raw).decode()
    return dict(sorted(result.items()))


def file_snapshot(path: Path, include_hash: bool = True) -> dict[str, Any]:
    s = path.lstat()
    return {
        "path": str(path), "sha256": sha256(path) if include_hash else None,
        "byte_count": s.st_size, "device": s.st_dev, "inode": s.st_ino,
        "uid": s.st_uid, "gid": s.st_gid, "mode_octal": oct(stat.S_IMODE(s.st_mode)),
        "flags": getattr(s, "st_flags", 0), "mtime_ns": s.st_mtime_ns,
        "is_regular": stat.S_ISREG(s.st_mode), "is_symlink": stat.S_ISLNK(s.st_mode),
        "xattrs_base64": xattrs(path),
    }


def compare_manifest_snapshot(entry: dict[str, Any], snap: dict[str, Any]) -> list[str]:
    checks = {
        "sha256": entry["sha256"], "byte_count": entry["byte_count"],
        "device": entry["filesystem_device"], "inode": entry["filesystem_inode"],
        "uid": entry["uid"], "gid": entry["gid"], "mode_octal": entry["mode_octal"],
        "flags": entry["bsd_flags_numeric"], "mtime_ns": entry["modification_time_ns"],
        "is_regular": entry["is_regular_file"], "is_symlink": entry["is_symbolic_link"],
        "xattrs_base64": entry["extended_attributes_base64"],
    }
    return [k for k, v in checks.items() if snap.get(k) != v]


def boundary_digest(kind: str) -> dict[str, Any]:
    h = hashlib.sha256()
    count = 0
    if kind == "archive":
        base = ROOT / "GC ARCHIVE"
        predicate = lambda p: True
    elif kind == "transcripts":
        base = ROOT / "GC TEXT FILES"
        predicate = lambda p: p.suffix.lower() in {".md", ".txt"}
    elif kind == "public":
        base = ROOT / "GC PUBLIC EDITION"
        predicate = lambda p: True
    else:
        raise ValueError(kind)
    if not base.exists():
        return {"kind": kind, "exists": False, "count": 0, "digest": None}
    for root, dirs, files in os.walk(base, followlinks=False):
        dirs.sort()
        files.sort()
        for name in files:
            p = Path(root) / name
            if not predicate(p):
                continue
            s = p.lstat()
            rel = str(p.relative_to(base))
            h.update(rel.encode("utf-8", "surrogateescape"))
            h.update(f"\0{s.st_size}\0{s.st_mtime_ns}\0{s.st_ino}\0{s.st_mode}\0".encode())
            count += 1
    return {"kind": kind, "exists": True, "count": count, "digest": h.hexdigest()}


def excel_running() -> bool:
    return run(["pgrep", "-x", "Microsoft Excel"], check=False).returncode == 0


def lock_files() -> list[str]:
    found = []
    for base in [ROOT, BATCH.parent]:
        for root, dirs, files in os.walk(base, followlinks=False):
            # Never enter the prior failed evidence directory or this batch when scanning Documents.
            dirs[:] = [d for d in dirs if not (Path(root) / d == PRIOR_FAILED)]
            for name in files:
                if name.startswith("~$") and name.lower().endswith((".xlsx", ".xlsm", ".xls")):
                    found.append(str(Path(root) / name))
            if base == BATCH.parent and Path(root) == BATCH.parent:
                # Only ordinary top-level Documents workbook locks are relevant; ROOT is scanned fully above.
                dirs[:] = []
    return sorted(set(found))


def probe_excel_environment() -> dict[str, Any]:
    if excel_running():
        raise CampaignStop("Excel was already running before the environment probe")
    p1 = run(["osascript", str(ADDIN_PROBE)])
    p2 = run(["osascript", str(UI_PROBE)])
    if excel_running():
        run(["osascript", "-e", 'tell application "Microsoft Excel" to quit'], check=False)
        time.sleep(1)
    text = p1.stdout + "\n" + p2.stdout
    low = text.lower()
    if "workbook_count=0" not in low or "|true" in low or "web_area_count=0" not in low:
        raise CampaignStop(f"Excel add-in/task-pane probe was not clean:\n{text}")
    if lock_files():
        raise CampaignStop(f"Workbook lock files exist: {lock_files()}")
    return {"time": now(), "addin_probe": p1.stdout.strip(), "ui_probe": p2.stdout.strip()}


def repository_check(live: bool = False) -> dict[str, Any]:
    branch = run(["git", "branch", "--show-current"], ROOT).stdout.strip()
    head = run(["git", "rev-parse", "HEAD"], ROOT).stdout.strip()
    local = run(["git", "rev-parse", "origin/main"], ROOT).stdout.strip()
    status = run(["git", "status", "--porcelain=v1", "--untracked-files=all"], ROOT).stdout
    staged = run(["git", "diff", "--cached", "--quiet"], ROOT, check=False).returncode
    hooks = run(["git", "config", "--get", "core.hooksPath"], ROOT).stdout.strip()
    hook = ROOT / ".githooks/pre-push"
    hook_obj = run(["git", "rev-parse", f"HEAD:{hook.relative_to(ROOT)}"], ROOT).stdout.strip()
    hook_worktree = run(["git", "hash-object", str(hook)], ROOT).stdout.strip()
    hook_mode = run(["git", "ls-tree", "HEAD", str(hook.relative_to(ROOT))], ROOT).stdout.strip().split()[0]
    result = {
        "branch": branch, "head": head, "local_origin_main": local,
        "status": status, "staged_diff_returncode": staged,
        "hooks_path": hooks, "hook_object": hook_obj,
        "hook_worktree_object": hook_worktree, "hook_mode": hook_mode,
        "hook_executable": os.access(hook, os.X_OK),
    }
    if branch != "main" or head != BASELINE or local != BASELINE or status or staged != 0:
        raise CampaignStop(f"Repository state deviation: {result}")
    if hooks != ".githooks" or hook_obj != hook_worktree or hook_mode != "100755" or not result["hook_executable"]:
        raise CampaignStop(f"Pre-push hook deviation: {result}")
    if live:
        remote_line = run(["git", "ls-remote", "origin", "refs/heads/main"], ROOT).stdout.strip()
        remote = remote_line.split()[0] if remote_line else ""
        gh = load_json_from_text(run(["gh", "run", "view", ACTIONS_RUN, "--json",
                                     "conclusion,event,headSha,status,url"], ROOT).stdout)
        result["live_origin_main"] = remote
        result["actions_run"] = gh
        if remote != BASELINE or gh.get("headSha") != BASELINE or gh.get("status") != "completed" or gh.get("conclusion") != "success" or gh.get("event") != "push":
            raise CampaignStop(f"Live remote or Actions deviation: {result}")
    return result


def load_json_from_text(text: str) -> Any:
    return json.loads(text)


def zip_integrity(path: Path) -> dict[str, Any]:
    errors = []
    names = []
    with zipfile.ZipFile(path) as z:
        bad = z.testzip()
        if bad:
            errors.append(f"CRC:{bad}")
        for info in z.infolist():
            names.append(info.filename)
            if info.filename.endswith("/"):
                continue
            pp = PurePosixPath(info.filename)
            if pp.is_absolute() or ".." in pp.parts or str(pp) != info.filename:
                errors.append(f"unsafe-name:{info.filename}")
            data = z.read(info.filename)
            if info.filename.lower().endswith((".xml", ".rels")):
                try:
                    ET.fromstring(data)
                except ET.ParseError as e:
                    errors.append(f"xml:{info.filename}:{e}")
    return {"zip_readable": True, "crc_valid": not any(e.startswith("CRC:") for e in errors),
            "xml_valid": not any(e.startswith("xml:") for e in errors),
            "names": names, "errors": errors}


def source_population_check(state: dict[str, Any], live: bool = False) -> dict[str, Any]:
    repo = repository_check(live=live)
    errors = []
    snapshots = {}
    for rel, entry in state["audited_targets"].items():
        p = ROOT / rel
        snap = file_snapshot(p)
        snapshots[rel] = snap
        differences = compare_manifest_snapshot(entry, snap)
        if differences:
            errors.append({"path": rel, "metadata_differences": differences})
        zi = zip_integrity(p)
        if zi["errors"]:
            errors.append({"path": rel, "package_errors": zi["errors"]})
    for rel, expected in state["preserved_snapshots"].items():
        snap = file_snapshot(ROOT / rel)
        snapshots[rel] = snap
        if snap != expected:
            errors.append({"path": rel, "preserved_deviation": True})
    boundary = {k: boundary_digest(k) for k in ("archive", "transcripts", "public")}
    if state.get("boundary_baseline") and boundary != state["boundary_baseline"]:
        errors.append({"boundary_deviation": {"expected": state["boundary_baseline"], "actual": boundary}})
    if errors:
        raise CampaignStop(f"Active-source or preservation-boundary deviation: {errors[:10]}")
    return {"time": now(), "repository": repo, "active_count": len(state["audited_targets"]),
            "preserved_count": len(state["preserved_snapshots"]), "boundary": boundary}


def temp_xattr_capture(path: Path, stage: str) -> dict[str, Any]:
    attrs = xattrs(path)
    unexpected = sorted(set(attrs) - ALLOWED_TEMP_XATTRS)
    return {"time": now(), "stage": stage, "path": str(path), "xattrs_base64": attrs,
            "unexpected": unexpected}


def package_snapshot(path: Path) -> dict[str, Any]:
    result: dict[str, Any] = {"path": str(path), "sha256": sha256(path), "byte_count": path.stat().st_size}
    parts: dict[str, str] = {}
    relationships = []
    content_types = []
    risk = []
    xml_errors = []
    with zipfile.ZipFile(path) as z:
        bad = z.testzip()
        if bad:
            raise CampaignStop(f"CRC failure in {path}: {bad}")
        for info in z.infolist():
            if info.is_dir():
                continue
            name = info.filename
            data = z.read(name)
            parts[name] = hashlib.sha256(data).hexdigest()
            low = name.lower()
            if any(token in low for token in FORBIDDEN_PART_PATTERNS):
                risk.append(name)
            if low.endswith((".xml", ".rels")):
                try:
                    root = ET.fromstring(data)
                except ET.ParseError as e:
                    xml_errors.append({"part": name, "error": str(e)})
                    continue
                if low.endswith(".rels"):
                    for e in root:
                        relationships.append({"part": name, "id": e.attrib.get("Id"),
                                              "type": e.attrib.get("Type"), "target": e.attrib.get("Target"),
                                              "target_mode": e.attrib.get("TargetMode")})
                        t = (e.attrib.get("Type") or "").lower()
                        if any(token in t for token in FORBIDDEN_PART_PATTERNS):
                            risk.append(f"relationship:{name}:{t}")
                if name == "[Content_Types].xml":
                    for e in root:
                        content_types.append({"tag": e.tag.rsplit("}", 1)[-1], **dict(sorted(e.attrib.items()))})
                if name == "xl/workbook.xml":
                    for e in root.iter():
                        if e.tag.rsplit("}", 1)[-1] == "definedName":
                            risk.append(f"defined-name:{e.attrib.get('name')}")
    if xml_errors or risk:
        raise CampaignStop(f"Package contamination or structural error in {path}: xml={xml_errors}, risk={risk}")
    result.update({"parts": parts, "part_names": sorted(parts),
                   "relationships": sorted(relationships, key=lambda x: json.dumps(x, sort_keys=True)),
                   "content_types": sorted(content_types, key=lambda x: json.dumps(x, sort_keys=True)),
                   "risk_indicators": risk, "xml_errors": xml_errors})
    return result


def json_value(value: Any) -> Any:
    if isinstance(value, (dt.datetime, dt.date, dt.time)):
        return {"type": type(value).__name__, "iso": value.isoformat()}
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    return {"type": type(value).__name__, "repr": repr(value)}


def side_dict(obj: Any) -> dict[str, Any]:
    if obj is None:
        return {}
    return {k: json_value(getattr(obj, k, None)) for k in
            ("style", "color", "tint")}


def color_dict(color: Any) -> Any:
    if color is None:
        return None
    return {k: json_value(getattr(color, k, None)) for k in ("type", "rgb", "indexed", "auto", "theme", "tint")}


def cell_style(cell: Any) -> dict[str, Any]:
    a = cell.alignment
    f = cell.font
    fill = cell.fill
    b = cell.border
    p = cell.protection
    return {
        "font": {"name": f.name, "size": f.sz, "bold": f.b, "italic": f.i,
                 "underline": f.u, "strike": f.strike, "color": color_dict(f.color),
                 "vertAlign": f.vertAlign, "charset": f.charset, "family": f.family,
                 "scheme": f.scheme, "outline": f.outline, "shadow": f.shadow,
                 "condense": f.condense, "extend": f.extend},
        "fill": {"fill_type": fill.fill_type, "fgColor": color_dict(fill.fgColor),
                 "bgColor": color_dict(fill.bgColor)},
        "border": {k: side_dict(getattr(b, k)) for k in
                   ("left", "right", "top", "bottom", "diagonal", "vertical", "horizontal")} |
                  {"diagonalUp": b.diagonalUp, "diagonalDown": b.diagonalDown,
                   "outline": b.outline},
        "number_format": cell.number_format,
        "alignment": {k: json_value(getattr(a, k, None)) for k in
                      ("horizontal", "vertical", "textRotation", "wrap_text", "shrink_to_fit",
                       "indent", "relativeIndent", "justifyLastLine", "readingOrder")},
        "protection": {"locked": p.locked, "hidden": p.hidden},
        "quotePrefix": getattr(cell, "quotePrefix", None),
    }


def semantic_snapshot(path: Path) -> dict[str, Any]:
    wb = load_workbook(path, read_only=False, data_only=False, keep_links=True)
    cached = load_workbook(path, read_only=False, data_only=True, keep_links=True)
    result: dict[str, Any] = {
        "path": str(path), "worksheet_count": len(wb.worksheets),
        "worksheet_names": wb.sheetnames,
        "defined_names": sorted(str(x) for x in wb.defined_names.values()),
        "calculation": repr(wb.calculation), "worksheets": [],
    }
    for ws, ws_cached in zip(wb.worksheets, cached.worksheets):
        cells = {}
        for row in ws.iter_rows():
            for c in row:
                if c.value is not None or c.has_style:
                    cells[c.coordinate] = {
                        "value": json_value(c.value), "cached": json_value(ws_cached[c.coordinate].value),
                        "data_type": c.data_type, "style": cell_style(c),
                    }
        rows = {str(k): {"height": v.height, "hidden": v.hidden, "outlineLevel": v.outlineLevel,
                         "collapsed": v.collapsed, "thickTop": getattr(v, "thickTop", None),
                         "thickBottom": getattr(v, "thickBot", None)}
                for k, v in ws.row_dimensions.items()}
        cols = {str(k): {"width": v.width, "hidden": v.hidden, "bestFit": v.bestFit,
                         "outlineLevel": v.outlineLevel, "collapsed": v.collapsed,
                         "min": v.min, "max": v.max}
                for k, v in ws.column_dimensions.items()}
        pane = ws.freeze_panes.coordinate if hasattr(ws.freeze_panes, "coordinate") else ws.freeze_panes
        result["worksheets"].append({
            "title": ws.title, "sheet_state": ws.sheet_state, "dimension": ws.calculate_dimension(),
            "max_row": ws.max_row, "max_column": ws.max_column,
            "merged_ranges": sorted(str(x) for x in ws.merged_cells.ranges),
            "freeze_panes": pane, "auto_filter": ws.auto_filter.ref,
            "tables": sorted(ws.tables.keys()), "data_validations": len(ws.data_validations.dataValidation),
            "conditional_formatting_count": len(ws.conditional_formatting),
            "sheet_protection": repr(ws.protection), "sheet_format": repr(ws.sheet_format),
            "print_area": str(ws.print_area), "print_title_rows": ws.print_title_rows,
            "print_title_cols": ws.print_title_cols, "sheet_view_count": len(ws.views.sheetView),
            "cells": cells, "rows": rows, "columns": cols,
        })
    wb.close()
    cached.close()
    return result


def compare_semantics(source: dict[str, Any], other: dict[str, Any], row: dict[str, Any],
                      treatment: bool) -> dict[str, Any]:
    diffs = []
    top_keys = ("worksheet_count", "worksheet_names", "defined_names")
    for k in top_keys:
        if source[k] != other[k]:
            diffs.append({"field": k, "source": source[k], "other": other[k]})
    if len(source["worksheets"]) != len(other["worksheets"]):
        return {"pass": False, "differences": diffs}
    body = row["body_range"]
    body_bounds = None if body == "none" else range_boundaries(body)
    pilot = row["cohort"] in PILOT_COHORTS
    for si, (a, b) in enumerate(zip(source["worksheets"], other["worksheets"]), start=1):
        for k in ("title", "sheet_state", "dimension", "max_row", "max_column", "merged_ranges",
                  "freeze_panes", "auto_filter", "tables", "data_validations",
                  "conditional_formatting_count", "sheet_protection", "print_area",
                  "print_title_rows", "print_title_cols"):
            if a[k] != b[k]:
                diffs.append({"sheet": si, "field": k, "source": a[k], "other": b[k]})
        if set(a["cells"]) != set(b["cells"]):
            diffs.append({"sheet": si, "field": "cell_reference_set"})
        for coord in sorted(set(a["cells"]) & set(b["cells"])):
            ca, cb = a["cells"][coord], b["cells"][coord]
            for k in ("value", "cached", "data_type"):
                if ca[k] != cb[k]:
                    diffs.append({"sheet": si, "cell": coord, "field": k,
                                  "source": ca[k], "other": cb[k]})
            sa, sb = copy(ca["style"]), copy(cb["style"])
            sa["alignment"] = copy(sa["alignment"])
            sb["alignment"] = copy(sb["alignment"])
            col_idx, row_idx = range_boundaries(f"{coord}:{coord}")[0], range_boundaries(f"{coord}:{coord}")[1]
            in_body = bool(body_bounds and body_bounds[0] <= col_idx <= body_bounds[2] and
                           body_bounds[1] <= row_idx <= body_bounds[3])
            if treatment and pilot and in_body:
                expected_wrap = col_idx == 1
                if bool(sb["alignment"].get("wrap_text")) != expected_wrap:
                    diffs.append({"sheet": si, "cell": coord, "field": "wrap_text_expected",
                                  "expected": expected_wrap, "other": sb["alignment"].get("wrap_text")})
                sa["alignment"]["wrap_text"] = sb["alignment"]["wrap_text"]
            if sa != sb:
                diffs.append({"sheet": si, "cell": coord, "field": "unauthorized_style",
                              "source": sa, "other": sb})
        # Row properties: treatment may change only body heights; title/header heights fixed.
        rows_a, rows_b = copy(a["rows"]), copy(b["rows"])
        if treatment:
            for rnum in ("1", "2"):
                expected = 24.0 if rnum == "1" else 30.0
                actual = (rows_b.get(rnum) or {}).get("height")
                if actual is None or abs(actual - expected) > 0.01:
                    diffs.append({"sheet": si, "row": rnum, "field": "height", "expected": expected,
                                  "other": actual})
            if body_bounds:
                for n in range(body_bounds[1], body_bounds[3] + 1):
                    ka, kb = str(n), str(n)
                    va = copy(rows_a.get(ka, {})); vb = copy(rows_b.get(kb, {}))
                    va["height"] = vb.get("height")
                    if va != vb:
                        diffs.append({"sheet": si, "row": n, "field": "unauthorized_row_property",
                                      "source": va, "other": vb})
                for n in range(body_bounds[1], body_bounds[3] + 1):
                    rows_a.pop(str(n), None); rows_b.pop(str(n), None)
            for rnum in ("1", "2"):
                va = copy(rows_a.get(rnum, {})); vb = copy(rows_b.get(rnum, {}))
                va["height"] = vb.get("height")
                rows_a[rnum] = va; rows_b[rnum] = vb
        if rows_a != rows_b:
            diffs.append({"sheet": si, "field": "row_dimensions_outside_authorization",
                          "source": rows_a, "other": rows_b})
        # Columns: treatment widths only; all other dimension properties invariant.
        if treatment:
            ca2, cb2 = copy(a["columns"]), copy(b["columns"])
            for m in row["mapping"]:
                letter = m["column"]
                if letter not in cb2:
                    diffs.append({"sheet": si, "column": letter, "field": "missing_column_dimension"})
                    continue
                semantic = m["semantic"]
                source_width = ca2.get(letter, {}).get("width")
                target_points = width_points(row, semantic)
                expected_width = source_width if target_points is None else POINT_TO_EXCEL_WIDTH[target_points]
                actual = cb2[letter].get("width")
                if actual is None or expected_width is None or abs(actual - expected_width) > 0.02:
                    diffs.append({"sheet": si, "column": letter, "field": "width",
                                  "expected": expected_width, "other": actual})
                if letter in ca2:
                    ca2[letter] = copy(ca2[letter]); cb2[letter] = copy(cb2[letter])
                    ca2[letter]["width"] = cb2[letter]["width"]
            if ca2 != cb2:
                diffs.append({"sheet": si, "field": "column_dimensions_outside_authorization",
                              "source": ca2, "other": cb2})
        elif a["rows"] != b["rows"] or a["columns"] != b["columns"]:
            diffs.append({"sheet": si, "field": "noop_dimensions_changed"})
    return {"pass": not diffs, "differences": diffs}


def width_points(row: dict[str, Any], semantic: str) -> float | None:
    if semantic == "MODEL":
        return None
    if semantic == "TIMESTAMP (ISO 8601)":
        return 150.0 if any(m["semantic"] == "CONVERSATION ID" for m in row["mapping"]) else 170.0
    return SEMANTIC_POINT_TARGETS[semantic]


def package_compare(source: dict[str, Any], other: dict[str, Any]) -> dict[str, Any]:
    a, b = source["parts"], other["parts"]
    added = sorted(set(b) - set(a)); removed = sorted(set(a) - set(b))
    changed = sorted(k for k in set(a) & set(b) if a[k] != b[k])
    unchanged = sorted(k for k in set(a) & set(b) if a[k] == b[k])
    unexpected = sorted((set(added) | set(removed) | set(changed)) - NATIVE_CHANGED_PART_ALLOWLIST)
    return {"added": added, "removed": removed, "changed": changed,
            "unchanged_count": len(unchanged), "unexpected_changed_parts": unexpected,
            "pass": not unexpected and not removed}


def parse_kv(text: str) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for line in text.splitlines():
        if "=" not in line:
            continue
        k, v = line.split("=", 1)
        if k in out:
            out[k] = out[k] + [v] if isinstance(out[k], list) else [out[k], v]
        else:
            out[k] = v
    return out


def applescript_error_code(text: str) -> int | None:
    hits = re.findall(r"\((-?\d+)\)|error number\s+(-?\d+)", text)
    for pair in hits:
        for x in pair:
            if x:
                return int(x)
    return None


def run_save(mode: str, path: Path, row: dict[str, Any], log_path: Path) -> dict[str, Any]:
    width_spec = []
    for m in row["mapping"]:
        points = width_points(row, m["semantic"])
        if points is not None:
            width_spec.append(f"{m['column']}={POINT_TO_EXCEL_WIDTH[points]}")
    body = "none" if row["body_range"] == "none" else row["body_range"]
    topic = "none" if body == "none" else f"A{range_boundaries(body)[1]}:A{range_boundaries(body)[3]}"
    cmd = ["osascript", str(SAVE_SCRIPT), mode, str(path), ",".join(width_spec), body,
           topic, row["title_range"], row["header_range"]]
    p = run(cmd, check=False, timeout=180)
    log_path.write_text(
        f"COMMAND={json.dumps(cmd)}\nRETURN_CODE={p.returncode}\nSTDOUT_BEGIN\n{p.stdout}"
        f"STDOUT_END\nSTDERR_BEGIN\n{p.stderr}STDERR_END\n"
    )
    if p.returncode:
        code = applescript_error_code(p.stderr + p.stdout)
        raise RuntimeError(json.dumps({"kind": "applescript", "code": code,
                                       "stdout": p.stdout, "stderr": p.stderr}))
    kv = parse_kv(p.stdout)
    if kv.get("SAVE_COUNT") != "1" or kv.get("CLOSED_WITHOUT_SECOND_SAVE") != "true":
        raise CampaignStop(f"Unexplained save-count behavior for {path}: {kv}")
    return {"command": cmd, "returncode": p.returncode, "stdout": p.stdout,
            "stderr": p.stderr, "properties": kv, "save_count": 1}


def scroll_rows_for(row: dict[str, Any], source_semantic: dict[str, Any]) -> list[int]:
    if row["body_range"] == "none":
        return [1]
    bounds = range_boundaries(row["body_range"])
    start, end = bounds[1], bounds[3]
    rows = {1, start}
    for n in range(start, end + 1, 10):
        rows.add(n)
    rows.add(max(start, end - 8))
    # Explicitly revisit each long TOPIC/NOTES row.
    ws = source_semantic["worksheets"][0]
    sem_by_col = {m["column"]: m["semantic"] for m in row["mapping"]}
    for coord, c in ws["cells"].items():
        m = re.match(r"([A-Z]+)(\d+)$", coord)
        if not m or int(m.group(2)) < start:
            continue
        sem = sem_by_col.get(m.group(1))
        value = c["value"]
        if isinstance(value, str) and ((sem == "TOPIC" and len(value) > 60) or
                                      (sem == "NOTES" and len(value) > 350)):
            rows.add(int(m.group(2)))
    return sorted(rows)


def run_readback(path: Path, row: dict[str, Any], expected_used: str,
                 screenshot_dir: Path | None, visual: bool, source_semantic: dict[str, Any],
                 log_path: Path) -> dict[str, Any]:
    scrolls = scroll_rows_for(row, source_semantic) if visual else [1]
    cmd = ["osascript", str(READBACK_SCRIPT), str(path), ",".join(row["columns"]),
           "" if row["body_range"] == "none" else row["body_range"], expected_used,
           ",".join(str(x) for x in scrolls), str(screenshot_dir or ""),
           "true" if visual else "false", "75"]
    before = sha256(path)
    p = run(cmd, check=False, timeout=240)
    after = sha256(path)
    log_path.write_text(
        f"COMMAND={json.dumps(cmd)}\nRETURN_CODE={p.returncode}\nHASH_BEFORE={before}\nHASH_AFTER={after}\n"
        f"STDOUT_BEGIN\n{p.stdout}STDOUT_END\nSTDERR_BEGIN\n{p.stderr}STDERR_END\n"
    )
    if p.returncode:
        raise CampaignStop(f"Native no-save readback failed for {path}: {p.stderr}\n{p.stdout}")
    if before != after:
        raise CampaignStop(f"Treatment hash changed during no-save native review: {path}")
    kv = parse_kv(p.stdout)
    return {"command": cmd, "stdout": p.stdout, "stderr": p.stderr,
            "properties": kv, "hash_before": before, "hash_after": after,
            "visual": visual, "scroll_rows": scrolls}


def validate_readback(readback: dict[str, Any], row: dict[str, Any], source_semantic: dict[str, Any]) -> dict[str, Any]:
    p = readback["properties"]
    errors = []
    expected_used = source_semantic["worksheets"][0]["dimension"]
    expected = {"WORKBOOK_COUNT": "1", "WORKSHEET_COUNT": "1", "USED_RANGE": expected_used,
                "SAVED_STATE": "true", "TASK_PANE_STATE": "NONE",
                "CLOSED_WITHOUT_SAVE": "true"}
    for k, v in expected.items():
        if str(p.get(k)).lower() != str(v).lower():
            errors.append({"property": k, "expected": v, "actual": p.get(k)})
    for k, target in (("ROW_1_HEIGHT", 24.0), ("ROW_2_HEIGHT", 30.0)):
        try:
            if abs(float(p.get(k)) - target) > 0.01:
                errors.append({"property": k, "expected": target, "actual": p.get(k)})
        except Exception:
            errors.append({"property": k, "expected": target, "actual": p.get(k)})
    width_values = p.get("COLUMN_WIDTH_POINTS", [])
    if isinstance(width_values, str):
        width_values = [width_values]
    width_map = {}
    for item in width_values:
        if ":" in item:
            letter, val = item.split(":", 1); width_map[letter] = float(val)
    source_cols = source_semantic["worksheets"][0]["columns"]
    for m in row["mapping"]:
        points = width_points(row, m["semantic"])
        if points is None:
            # Native point width for MODEL is derived from source Excel width units.
            expected_points = source_cols[m["column"]]["width"] * 6.0
        else:
            expected_points = points
        if m["column"] not in width_map or abs(width_map[m["column"]] - expected_points) > 0.1:
            errors.append({"property": f"width:{m['column']}", "expected_points": expected_points,
                           "actual": width_map.get(m["column"])})
    wraps = p.get("BODY_COLUMN_WRAP", [])
    if isinstance(wraps, str):
        wraps = [wraps]
    wrap_map = {}
    for item in wraps:
        if ":" in item:
            letter, val = item.split(":", 1); wrap_map[letter] = val.lower()
    if row["body_range"] != "none":
        for m in row["mapping"]:
            exp = "true" if row["cohort"] not in PILOT_COHORTS or m["column"] == "A" else "false"
            if wrap_map.get(m["column"]) != exp:
                errors.append({"property": f"wrap:{m['column']}", "expected": exp,
                               "actual": wrap_map.get(m["column"])})
    for k, v in p.items():
        if k == "ADDIN" and (isinstance(v, list) and any("=true" in x.lower() for x in v)):
            errors.append({"property": "ADDIN", "actual": v})
    return {"pass": not errors, "errors": errors, "width_points": width_map,
            "wrap_states": wrap_map}


def visual_anomaly_reasons(row: dict[str, Any], semantic: dict[str, Any], readback: dict[str, Any]) -> list[str]:
    reasons = []
    if row["order"] in REQUIRED_VISUAL_ORDERS:
        reasons.append("required-largest-package-or-representative")
    if row["body_range"] != "none":
        start = range_boundaries(row["body_range"])[1]
        sem_by_col = {m["column"]: m["semantic"] for m in row["mapping"]}
        for coord, c in semantic["worksheets"][0]["cells"].items():
            m = re.match(r"([A-Z]+)(\d+)$", coord)
            if not m or int(m.group(2)) < start:
                continue
            sem = sem_by_col.get(m.group(1)); value = c["value"]
            if isinstance(value, str) and sem == "TOPIC" and len(value) > 80:
                reasons.append(f"long-TOPIC:{coord}:{len(value)}")
            if isinstance(value, str) and sem == "NOTES" and len(value) > 400:
                reasons.append(f"long-NOTES:{coord}:{len(value)}")
        heights = readback["properties"].get("BODY_ROW_HEIGHT", [])
        if isinstance(heights, str): heights = [heights]
        for item in heights:
            if ":" in item:
                r, v = item.split(":", 1)
                try:
                    if float(v) > 126.0:
                        reasons.append(f"unusually-tall-row:{r}:{v}")
                except ValueError:
                    reasons.append(f"unreadable-row-height:{item}")
    return sorted(set(reasons))


def create_contact_sheet(screenshot_dir: Path, output: Path) -> None:
    files = sorted(screenshot_dir.glob("*.png"))
    if not files:
        raise CampaignStop(f"No screenshots were captured in {screenshot_dir}")
    opened = [Image.open(p).convert("RGB") for p in files]
    max_w = max(im.width for im in opened)
    thumb_w = min(1500, max_w)
    panels = []
    for path, im in zip(files, opened):
        scale = thumb_w / im.width
        resized = im.resize((thumb_w, int(im.height * scale)))
        panel = Image.new("RGB", (thumb_w, resized.height + 28), "white")
        panel.paste(resized, (0, 28))
        ImageDraw.Draw(panel).text((8, 7), path.name, fill="black")
        panels.append(panel)
    canvas = Image.new("RGB", (thumb_w, sum(p.height for p in panels)), "white")
    y = 0
    for panel in panels:
        canvas.paste(panel, (0, y)); y += panel.height
    canvas.save(output, quality=95)
    for im in opened: im.close()


def report_files(state: dict[str, Any]) -> None:
    rows = [state["workbooks"][str(o)] for o in ELIGIBLE_ORDERS]
    fields = ["order", "cohort", "relative_path", "status", "attempt_count", "retry_reasons",
              "noop_save_count", "treatment_save_count", "package_result", "semantic_result",
              "native_result", "visual_result", "visual_reasons", "workbook_directory"]
    with STATUS_CSV.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow({k: (json.dumps(r.get(k), ensure_ascii=False) if isinstance(r.get(k), (list, dict))
                            else r.get(k, "")) for k in fields})
    counts = {s: sum(r["status"] == s for r in rows) for s in
              ("PASS", "FAILED", "BLOCKED", "NOT PROCESSED")}
    pending = sum(r["status"] not in counts for r in rows)
    cohorts = {}
    for c in sorted({r["cohort"] for r in rows}):
        cr = [r for r in rows if r["cohort"] == c]
        cohorts[c] = {"qualification": state["cohort_qualification"].get(c, "NOT REQUIRED"),
                      "pass": sum(x["status"] == "PASS" for x in cr),
                      "failed": sum(x["status"] == "FAILED" for x in cr),
                      "blocked": sum(x["status"] == "BLOCKED" for x in cr),
                      "unprocessed": sum(x["status"] == "NOT PROCESSED" for x in cr)}
    lines = ["# Grand Chronology Excel Batch Staging and Validation Campaign", "",
             f"- Batch workspace: `{BATCH}`", f"- Authorized baseline: `{BASELINE}`",
             f"- Updated: {now()}", f"- PASS: {counts['PASS']}", f"- FAILED: {counts['FAILED']}",
             f"- BLOCKED: {counts['BLOCKED']}", f"- NOT PROCESSED: {counts['NOT PROCESSED']}",
             f"- Pending visual or processing state: {pending}", "", "## Cohort qualification", ""]
    for c, v in cohorts.items():
        lines.append(f"- {c}: {v['qualification']} (PASS {v['pass']}; FAILED {v['failed']}; "
                     f"BLOCKED {v['blocked']}; NOT PROCESSED {v['unprocessed']})")
    lines += ["", "## Workbook status", "",
              "| Order | Cohort | Status | Attempts | Visual | Workbook |", "|---:|:---:|:---:|---:|:---:|---|"]
    for r in rows:
        lines.append(f"| {r['order']} | {r['cohort']} | {r['status']} | {r['attempt_count']} | "
                     f"{r.get('visual_result', 'NOT REQUIRED')} | {r['relative_path']} |")
    if state.get("systemic_stop"):
        lines += ["", "## Systemic stop", "", f"`{state['systemic_stop']}`"]
    SUMMARY_MD.write_text("\n".join(lines) + "\n")
    json_write(BATCH_MANIFEST_PATH, {
        "campaign": state["campaign"], "workbooks": rows,
        "cohort_qualification": state["cohort_qualification"],
        "systemic_stop": state.get("systemic_stop"), "updated": now(),
    })


def save_state(state: dict[str, Any]) -> None:
    state["updated"] = now()
    json_write(STATE_PATH, state)
    report_files(state)


def initialize() -> None:
    if STATE_PATH.exists():
        raise CampaignStop(f"Campaign is already initialized: {STATE_PATH}")
    if BATCH.resolve() != BATCH or BATCH.is_symlink() or not BATCH.is_dir():
        raise CampaignStop("Batch workspace identity is invalid")
    if not BATCH.name.startswith("GC-EXCEL-BATCH-STAGING-20260813."):
        raise CampaignStop("Batch workspace name violates authorization")
    forbidden_roots = [ROOT.resolve(), (ROOT / "GC TEXT FILES").resolve(), (ROOT / "GC ARCHIVE").resolve(),
                       (ROOT / "GC PUBLIC EDITION").resolve(), Path.home() / ".Trash"]
    resolved = BATCH.resolve()
    if any(resolved == x or x in resolved.parents for x in forbidden_roots):
        raise CampaignStop("Batch workspace lies inside a forbidden boundary")
    for parent in [BATCH] + list(BATCH.parents):
        if parent.is_symlink():
            raise CampaignStop(f"Symbolic-link ancestor in batch path: {parent}")
        if parent == Path("/"):
            break
    plan_rows = parse_plan()
    manifest = load_json(MANIFEST_PATH)
    manifest_by_path = {x["repository_relative_path"]: x for x in manifest["workbooks"]}
    audited_targets = {}
    for row in plan_rows:
        if row["relative_path"] not in manifest_by_path:
            raise CampaignStop(f"Target absent from audited manifest: {row['relative_path']}")
        audited_targets[row["relative_path"]] = manifest_by_path[row["relative_path"]]
    folded = [unicodedata.normalize("NFC", p).casefold() for p in audited_targets]
    nfd = [unicodedata.normalize("NFD", p) for p in audited_targets]
    if len(set(folded)) != 41 or len(set(nfd)) != 41:
        raise CampaignStop("Target paths are not unique under case-folded/NFC/NFD comparison")
    preserved_snapshots = {rel: file_snapshot(ROOT / rel) for rel in PRESERVED}
    state: dict[str, Any] = {
        "campaign": {"workspace": str(BATCH), "baseline": BASELINE, "actions_run": ACTIONS_RUN,
                     "population_orders": ELIGIBLE_ORDERS, "created": now(),
                     "prior_failed_directory": str(PRIOR_FAILED)},
        "audited_targets": audited_targets, "preserved_snapshots": preserved_snapshots,
        "boundary_baseline": {k: boundary_digest(k) for k in ("archive", "transcripts", "public")},
        "preflight": {}, "workbooks": {}, "cohort_qualification": {},
        "systemic_stop": None, "operation_monitors": [],
    }
    for row in plan_rows:
        wdir = BATCH / slug(row["order"], row["cohort"], row["relative_path"])
        state["workbooks"][str(row["order"])] = row | {
            "workbook_directory": str(wdir), "status": "NOT PROCESSED",
            "attempt_count": 0, "retry_reasons": [], "attempts": [],
            "noop_save_count": 0, "treatment_save_count": 0,
            "package_result": "NOT RUN", "semantic_result": "NOT RUN",
            "native_result": "NOT RUN", "visual_result": "NOT REQUIRED",
            "visual_reasons": [], "temporary_metadata": [],
        }
    for c in CONDITIONAL_REP:
        state["cohort_qualification"][c] = "PENDING REPRESENTATIVE"
    for c in PILOT_COHORTS:
        state["cohort_qualification"][c] = "PILOT-MATCHING"
    # Complete preflight before creating workbook subdirectories or copies.
    repo = repository_check(live=True)
    state["preflight"]["repository"] = repo
    state["preflight"]["excel_environment"] = probe_excel_environment()
    state["preflight"]["source_population"] = source_population_check(state, live=True)
    prior_stat = PRIOR_FAILED.lstat()
    state["preflight"]["prior_failed_directory"] = {
        "path": str(PRIOR_FAILED), "exists": PRIOR_FAILED.exists(), "inode": prior_stat.st_ino,
        "mtime_ns": prior_stat.st_mtime_ns, "mode": oct(stat.S_IMODE(prior_stat.st_mode)),
    }
    state["preflight"]["completed"] = now()
    json_write(BATCH / "PREFLIGHT.json", state["preflight"])
    save_state(state)


def load_state() -> dict[str, Any]:
    if not STATE_PATH.exists():
        raise CampaignStop("Campaign is not initialized")
    return load_json(STATE_PATH)


def monitor(state: dict[str, Any], label: str) -> None:
    check = source_population_check(state, live=False)
    if excel_running() or lock_files():
        raise CampaignStop(f"Excel or a workbook lock remained at monitor {label}")
    check["label"] = label
    state["operation_monitors"].append(check)


def expected_gate(state: dict[str, Any], order: int) -> None:
    if order != 1 and state["workbooks"]["1"]["status"] != "PASS":
        raise CampaignStop("Order 1 controller qualification has not passed")
    w = state["workbooks"][str(order)]
    rep = CONDITIONAL_REP.get(w["cohort"])
    if rep and order != rep and state["cohort_qualification"].get(w["cohort"]) != "PASS":
        raise CampaignStop(f"Cohort {w['cohort']} representative has not passed")
    # Preserve documented order among all earlier eligible members except those blocked by independent cohorts.
    for earlier in [o for o in ELIGIBLE_ORDERS if o < order]:
        ew = state["workbooks"][str(earlier)]
        if ew["status"] in {"AWAITING VISUAL REVIEW", "PROCESSING"}:
            raise CampaignStop(f"Earlier order {earlier} remains pending")


def validate_package_pair(source_pkg: dict[str, Any], other_pkg: dict[str, Any],
                          label: str, evidence_dir: Path) -> dict[str, Any]:
    comp = package_compare(source_pkg, other_pkg)
    comp["label"] = label
    json_write(evidence_dir / f"package_comparison_{label}.json", comp)
    if not comp["pass"]:
        raise CampaignStop(f"Unauthorized package-part divergence in {label}: {comp}")
    return comp


def process_order(order: int) -> None:
    state = load_state()
    w = state["workbooks"][str(order)]
    setup_resume = (w["status"] == "FAILED" and w["attempt_count"] == 0 and
                    w.get("failure", {}).get("type") == "AttributeError")
    failure_message = w.get("failure", {}).get("message", "")
    treatment_resume = (w["status"] == "FAILED" and w["attempt_count"] < 3 and
                        ("-27010" in failure_message or "-1728" in failure_message))
    if w["status"] != "NOT PROCESSED" and not setup_resume and not treatment_resume:
        raise CampaignStop(f"Order {order} is already {w['status']}")
    if setup_resume:
        w.setdefault("setup_retry_reasons", []).append(
            "Diagnosed read-only controller property-name defect before creation or opening of a treatment copy"
        )
    if treatment_resume:
        if "-27010" in failure_message:
            reason = (f"attempt {w['attempt_count']}: diagnosed controller width-specification delimiter "
                      "failure -27010 before formatting or save")
        else:
            reason = (f"attempt {w['attempt_count']}: diagnosed AppleScript object-resolution failure -1728; "
                      "workbook closed without save and controller corrected to resolve explicit entire-column "
                      "and entire-row ranges before property operations")
        w["retry_reasons"].append(reason)
        w["attempts"][-1]["retry_authorized_reason"] = reason
    expected_gate(state, order)
    wdir = Path(w["workbook_directory"])
    wdir.mkdir(mode=0o700, exist_ok=True)
    (wdir / "attempts").mkdir(exist_ok=True)
    (wdir / "evidence").mkdir(exist_ok=True)
    log_path = wdir / ("WORKBOOK_LOG.json" if not (setup_resume or treatment_resume)
                       else f"WORKBOOK_LOG_RESUME_{len(w.get('setup_retry_reasons', [])) + len(w.get('retry_reasons', [])) + 1}.json")
    log = {"order": order, "cohort": w["cohort"], "source": w["relative_path"],
           "events": [], "started": now()}
    source = ROOT / w["relative_path"]
    w["status"] = "PROCESSING"
    save_state(state)
    try:
        monitor(state, f"order-{order}:before-copy")
        source_ref = wdir / "source_reference_UNOPENED.xlsx"
        if not source_ref.exists():
            shutil.copyfile(source, source_ref, follow_symlinks=False)
        if sha256(source_ref) != sha256(source):
            raise CampaignStop("Source-reference copy was not byte-identical")
        w["source_reference"] = file_snapshot(source_ref)
        cap = temp_xattr_capture(source_ref, "after-source-reference-copy")
        w["temporary_metadata"].append(cap)
        if cap["unexpected"]:
            raise CampaignStop(f"Unexpected temporary xattr: {cap}")
        source_pkg = package_snapshot(source_ref)
        source_sem = semantic_snapshot(source_ref)
        if not (wdir / "evidence/source_package.json").exists():
            json_write(wdir / "evidence/source_package.json", source_pkg)
        if not (wdir / "evidence/source_semantic.json").exists():
            json_write(wdir / "evidence/source_semantic.json", source_sem)
        conditional_rep = CONDITIONAL_REP.get(w["cohort"]) == order
        noop_pkg = None
        if conditional_rep:
            monitor(state, f"order-{order}:before-noop")
            noop_dir = wdir / "no_op_control"
            noop_dir.mkdir()
            noop = noop_dir / "no_op_control.xlsx"
            shutil.copyfile(source, noop, follow_symlinks=False)
            if sha256(noop) != sha256(source):
                raise CampaignStop("No-op copy was not byte-identical")
            w["temporary_metadata"].append(temp_xattr_capture(noop, "after-noop-copy"))
            noop_log = run_save("noop", noop, w, noop_dir / "excel_noop.log")
            w["noop_save_count"] = 1
            w["temporary_metadata"].append(temp_xattr_capture(noop, "after-noop-save"))
            if w["temporary_metadata"][-1]["unexpected"]:
                raise CampaignStop(f"Unexpected temporary xattr after no-op: {w['temporary_metadata'][-1]}")
            monitor(state, f"order-{order}:after-noop")
            noop_pkg = package_snapshot(noop)
            noop_sem = semantic_snapshot(noop)
            json_write(wdir / "evidence/noop_package.json", noop_pkg)
            json_write(wdir / "evidence/noop_semantic.json", noop_sem)
            noop_comp = validate_package_pair(source_pkg, noop_pkg, "source_to_noop", wdir / "evidence")
            noop_sem_comp = compare_semantics(source_sem, noop_sem, w, treatment=False)
            json_write(wdir / "evidence/semantic_comparison_source_to_noop.json", noop_sem_comp)
            if not noop_sem_comp["pass"]:
                raise CampaignStop(f"No-op semantic divergence: {noop_sem_comp['differences'][:3]}")
            w["noop_control"] = {"path": str(noop), "snapshot": file_snapshot(noop),
                                 "save": noop_log, "package_comparison": noop_comp,
                                 "semantic_comparison": noop_sem_comp}
        # Treatment attempt loop. Only diagnosed transient AppleScript failures are retryable.
        treatment = None
        treatment_pkg = None
        treatment_sem = None
        for attempt in range(w["attempt_count"] + 1, 4):
            monitor(state, f"order-{order}:attempt-{attempt}:before")
            adir = wdir / "attempts" / f"attempt-{attempt}"
            adir.mkdir()
            treatment = adir / "treatment.xlsx"
            shutil.copyfile(source, treatment, follow_symlinks=False)
            if sha256(treatment) != sha256(source):
                raise CampaignStop("Treatment copy was not byte-identical")
            w["attempt_count"] = attempt
            before_cap = temp_xattr_capture(treatment, "after-treatment-copy")
            w["temporary_metadata"].append(before_cap)
            attempt_record = {"attempt": attempt, "path": str(treatment), "created": now(),
                              "source_identical_hash": True, "before_xattrs": before_cap}
            w["attempts"].append(attempt_record)
            if before_cap["unexpected"]:
                raise CampaignStop(f"Unexpected temporary xattr: {before_cap}")
            mode = "treatment_topic_only" if w["cohort"] in PILOT_COHORTS else "treatment_preserve_wrap"
            try:
                save_log = run_save(mode, treatment, w, adir / "excel_treatment.log")
                attempt_record["excel_save"] = save_log
                attempt_record["status"] = "SAVE COMPLETED"
                w["treatment_save_count"] = 1
            except RuntimeError as e:
                info = json.loads(str(e))
                attempt_record["status"] = "AUTOMATION FAILURE"
                attempt_record["error"] = info
                monitor(state, f"order-{order}:attempt-{attempt}:automation-failure")
                if info.get("code") in TRANSIENT_APPLESCRIPT_CODES and attempt < 3:
                    reason = f"attempt {attempt}: diagnosed transient AppleScript error {info.get('code')}"
                    w["retry_reasons"].append(reason)
                    attempt_record["retry_authorized_reason"] = reason
                    save_state(state)
                    continue
                raise CampaignStop(f"Non-retryable or exhausted Excel automation failure: {info}")
            after_cap = temp_xattr_capture(treatment, "after-treatment-save")
            w["temporary_metadata"].append(after_cap)
            attempt_record["after_save_xattrs"] = after_cap
            if after_cap["unexpected"]:
                raise CampaignStop(f"Unexpected temporary xattr after treatment: {after_cap}")
            monitor(state, f"order-{order}:attempt-{attempt}:after-save")
            treatment_pkg = package_snapshot(treatment)
            treatment_sem = semantic_snapshot(treatment)
            json_write(adir / "treatment_package.json", treatment_pkg)
            json_write(adir / "treatment_semantic.json", treatment_sem)
            pkg_comp = validate_package_pair(source_pkg, treatment_pkg, "source_to_treatment",
                                             adir)
            sem_comp = compare_semantics(source_sem, treatment_sem, w, treatment=True)
            json_write(adir / "semantic_comparison_source_to_treatment.json", sem_comp)
            if not sem_comp["pass"]:
                raise CampaignStop(f"Treatment semantic divergence: {sem_comp['differences'][:3]}")
            # Cohort envelope: exact categories may not be expanded by later members.
            envelope = {"added": pkg_comp["added"], "removed": pkg_comp["removed"],
                        "changed": pkg_comp["changed"]}
            if conditional_rep:
                if noop_pkg is None:
                    raise CampaignStop("Missing no-op package for representative")
                noop_comp = package_compare(source_pkg, noop_pkg)
                # Treatment may add only the same parts as no-op and may change the worksheet/styles as authorized.
                if set(pkg_comp["added"]) != set(noop_comp["added"]) or set(pkg_comp["removed"]) != set(noop_comp["removed"]):
                    raise CampaignStop("Treatment exceeded representative no-op serialization envelope")
                state.setdefault("cohort_envelopes", {})[w["cohort"]] = envelope
            elif w["cohort"] in PILOT_COHORTS:
                existing = state.setdefault("pilot_envelope", None)
                if existing is None:
                    state["pilot_envelope"] = envelope
                else:
                    if set(envelope["added"]) != set(existing["added"]) or set(envelope["removed"]) != set(existing["removed"]):
                        raise CampaignStop("Pilot-matching workbook exceeded accepted native package envelope")
                    if not set(envelope["changed"]).issubset(set(existing["changed"]) | {"xl/styles.xml"}):
                        raise CampaignStop("Pilot-matching changed-part set exceeded accepted envelope")
            else:
                accepted = state.get("cohort_envelopes", {}).get(w["cohort"])
                if not accepted:
                    raise CampaignStop(f"No accepted envelope for cohort {w['cohort']}")
                if set(envelope["added"]) != set(accepted["added"]) or set(envelope["removed"]) != set(accepted["removed"]):
                    raise CampaignStop("Cohort member added/removed package parts outside accepted envelope")
                if not set(envelope["changed"]).issubset(set(accepted["changed"])):
                    raise CampaignStop("Cohort member changed package parts outside accepted envelope")
            # First no-save native readback without visual to determine anomaly requirements.
            expected_used = source_sem["worksheets"][0]["dimension"]
            rb = run_readback(treatment, w, expected_used, None, False, source_sem,
                              adir / "native_readback.log")
            rb_val = validate_readback(rb, w, source_sem)
            json_write(adir / "native_readback.json", rb)
            json_write(adir / "native_validation.json", rb_val)
            if not rb_val["pass"]:
                raise CampaignStop(f"Native property readback failed: {rb_val['errors']}")
            visual_reasons = visual_anomaly_reasons(w, source_sem, rb)
            if visual_reasons:
                screenshots = adir / "visual_screenshots"
                screenshots.mkdir()
                rb_visual = run_readback(treatment, w, expected_used, screenshots, True, source_sem,
                                         adir / "native_visual_capture.log")
                rb_visual_val = validate_readback(rb_visual, w, source_sem)
                json_write(adir / "native_visual_readback.json", rb_visual)
                json_write(adir / "native_visual_validation.json", rb_visual_val)
                if not rb_visual_val["pass"]:
                    raise CampaignStop(f"Native visual-capture property readback failed: {rb_visual_val['errors']}")
                contact = adir / "VISUAL_CONTACT_SHEET.jpg"
                create_contact_sheet(screenshots, contact)
                w["visual_result"] = "PENDING"
                w["visual_reasons"] = visual_reasons
                w["visual_contact_sheet"] = str(contact)
            else:
                w["visual_result"] = "NOT REQUIRED"
                w["visual_reasons"] = []
            final_cap = temp_xattr_capture(treatment, "after-validation")
            w["temporary_metadata"].append(final_cap)
            if final_cap["unexpected"]:
                raise CampaignStop(f"Unexpected temporary xattr after validation: {final_cap}")
            monitor(state, f"order-{order}:attempt-{attempt}:after-validation")
            w["accepted_treatment"] = {"path": str(treatment), "snapshot": file_snapshot(treatment),
                                       "attempt": attempt}
            w["package_result"] = "PASS"
            w["semantic_result"] = "PASS"
            w["native_result"] = "PASS"
            attempt_record["status"] = "VALIDATION PASSED"
            break
        if not treatment or not treatment_pkg or not treatment_sem:
            raise CampaignStop("No treatment attempt completed")
        w["status"] = "AWAITING VISUAL REVIEW" if w["visual_result"] == "PENDING" else "PASS"
        if w["status"] == "PASS" and conditional_rep:
            state["cohort_qualification"][w["cohort"]] = "PASS"
        log["completed"] = now(); log["status"] = w["status"]
        json_write(log_path, log | {"workbook": w})
        save_state(state)
    except Exception as e:
        w["status"] = "FAILED"
        w["failure"] = {"time": now(), "type": type(e).__name__, "message": str(e)}
        log["completed"] = now(); log["status"] = "FAILED"; log["failure"] = w["failure"]
        if CONDITIONAL_REP.get(w["cohort"]) == order:
            state["cohort_qualification"][w["cohort"]] = "FAILED — COHORT BLOCKED"
            for ow in state["workbooks"].values():
                if ow["cohort"] == w["cohort"] and ow["order"] != order and ow["status"] == "NOT PROCESSED":
                    ow["status"] = "BLOCKED"
                    ow["failure"] = {"time": now(), "message": f"Representative order {order} failed"}
        json_write(log_path, log)
        try:
            if excel_running():
                run(["osascript", "-e", 'tell application "Microsoft Excel" to quit'], check=False)
                time.sleep(1)
            monitor(state, f"order-{order}:failure-final-monitor")
        except Exception as monitor_error:
            state["systemic_stop"] = {"time": now(), "message": str(monitor_error),
                                      "trigger_order": order, "original_failure": str(e)}
        save_state(state)
        raise


def approve_visual(order: int, outcome: str, notes: str) -> None:
    state = load_state()
    w = state["workbooks"][str(order)]
    if w["status"] != "AWAITING VISUAL REVIEW" or w["visual_result"] != "PENDING":
        raise CampaignStop(f"Order {order} is not awaiting visual review")
    record = {"time": now(), "outcome": outcome, "notes": notes,
              "contact_sheet": w.get("visual_contact_sheet")}
    json_write(Path(w["workbook_directory"]) / "evidence/VISUAL_REVIEW.json", record)
    if outcome == "PASS":
        w["visual_result"] = "PASS"
        w["status"] = "PASS"
        if CONDITIONAL_REP.get(w["cohort"]) == order:
            state["cohort_qualification"][w["cohort"]] = "PASS"
    else:
        w["visual_result"] = "FAILED"
        w["status"] = "FAILED"
        w["failure"] = {"time": now(), "message": f"Visual review failed: {notes}"}
        if CONDITIONAL_REP.get(w["cohort"]) == order:
            state["cohort_qualification"][w["cohort"]] = "FAILED — COHORT BLOCKED"
            for ow in state["workbooks"].values():
                if ow["cohort"] == w["cohort"] and ow["order"] != order and ow["status"] == "NOT PROCESSED":
                    ow["status"] = "BLOCKED"
    save_state(state)


def finalize() -> None:
    state = load_state()
    if any(w["status"] in {"PROCESSING", "AWAITING VISUAL REVIEW"} for w in state["workbooks"].values()):
        raise CampaignStop("Cannot finalize while a workbook is processing or awaiting visual review")
    if state["workbooks"]["1"]["status"] == "FAILED" and not state.get("systemic_stop"):
        state["systemic_stop"] = {
            "time": now(),
            "trigger_order": 1,
            "classification": "INITIAL CONTROLLER QUALIFICATION FAILURE",
            "message": (
                "Order 1 exhausted the authorized maximum of three fresh treatment attempts. "
                "Each attempt closed without saving; the instrumented third attempt localized "
                "AppleScript error -1728 to phase EXACTLY_ONE_SAVE. No later order was processed."
            ),
        }
        state["cohort_qualification"]["C01"] = "FAILED — CONTROLLER QUALIFICATION"
    if state.get("systemic_stop"):
        for cohort in ("C02", "C08"):
            if all(w["status"] == "NOT PROCESSED" for w in state["workbooks"].values()
                   if w["cohort"] == cohort):
                state["cohort_qualification"][cohort] = "NOT PROCESSED — SYSTEMIC STOP"
        for cohort in CONDITIONAL_REP:
            rep = state["workbooks"][str(CONDITIONAL_REP[cohort])]
            if rep["status"] == "NOT PROCESSED":
                state["cohort_qualification"][cohort] = "NOT PROCESSED — REPRESENTATIVE NOT RUN"
    final = {"time": now(), "repository": repository_check(live=True),
             "source_population": source_population_check(state, live=True),
             "excel_closed": not excel_running(), "lock_files": lock_files(),
             "prior_failed_directory": {"path": str(PRIOR_FAILED), "exists": PRIOR_FAILED.exists(),
                                        "inode": PRIOR_FAILED.lstat().st_ino,
                                        "mtime_ns": PRIOR_FAILED.lstat().st_mtime_ns},
             "batch_workspace_retained": BATCH.exists(),
             "batch_workspace": str(BATCH)}
    if not final["excel_closed"] or final["lock_files"]:
        raise CampaignStop("Final Excel/lock-file gate failed")
    original_prior = state["preflight"]["prior_failed_directory"]
    if (final["prior_failed_directory"]["inode"] != original_prior["inode"] or
            final["prior_failed_directory"]["mtime_ns"] != original_prior["mtime_ns"]):
        raise CampaignStop("Prior failed evidence directory metadata changed")
    counts = {s: sum(w["status"] == s for w in state["workbooks"].values())
              for s in ("PASS", "FAILED", "BLOCKED", "NOT PROCESSED")}
    final["counts"] = counts
    final["cohort_qualification"] = state["cohort_qualification"]
    final["retries_used"] = sum(len(w["retry_reasons"]) for w in state["workbooks"].values())
    final["temporary_xattr_names_observed"] = sorted({name for w in state["workbooks"].values()
                                                      for cap in w["temporary_metadata"]
                                                      for name in cap.get("xattrs_base64", {})})
    final["active_source_preservation"] = "PASS"
    final["repository_state"] = "CLEAN AT AUTHORIZED BASELINE"
    json_write(FINAL_GATE_PATH, final)
    state["final_gate"] = final
    save_state(state)


def main() -> None:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("init")
    p = sub.add_parser("process"); p.add_argument("order", type=int)
    p = sub.add_parser("approve-visual"); p.add_argument("order", type=int); p.add_argument("outcome", choices=["PASS", "FAILED"]); p.add_argument("--notes", required=True)
    sub.add_parser("finalize")
    sub.add_parser("status")
    args = parser.parse_args()
    if args.command == "init": initialize()
    elif args.command == "process":
        if args.order not in ELIGIBLE_ORDERS: raise CampaignStop("Order is outside the exact authorized population")
        process_order(args.order)
    elif args.command == "approve-visual": approve_visual(args.order, args.outcome, args.notes)
    elif args.command == "finalize": finalize()
    elif args.command == "status":
        state = load_state()
        print(json.dumps({str(o): {k: state["workbooks"][str(o)].get(k) for k in
                                  ("cohort", "status", "attempt_count", "visual_result")}
                          for o in ELIGIBLE_ORDERS}, indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"CAMPAIGN_ERROR={type(exc).__name__}: {exc}", file=sys.stderr)
        raise
