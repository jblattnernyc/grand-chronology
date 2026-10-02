#!/usr/bin/env python3
"""Single-workbook, temporary-copy-only Excel controller requalification."""

from __future__ import annotations

import argparse
import base64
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
import zipfile
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET

from openpyxl import load_workbook


ROOT = Path("/Users/john-blattner/Documents/GRAND CHRONOLOGY")
WORK = Path("/Users/john-blattner/Documents/GC-EXCEL-CONTROLLER-REQUALIFICATION-20260813.QjIp5W")
REL = "GC TEXT FILES/GC GPT-4.1/GC AI/GC GPT-4.1 AI.xlsx"
SOURCE = ROOT / REL
AUDIT = ROOT / "GC ARCHIVE/GC 2026/GC EXCEL CONFORMITY ROLLOUT PREFLIGHT AUDIT - 2026-08-13"
MANIFEST = AUDIT / "WORKBOOK_MANIFEST.json"
BASELINE = "631310ee4609bbcf93ad1a757cf87e194cb5d470"
RUN_ID = "31728610455"
STATE = WORK / "state.json"
SUMMARY = WORK / "REQUALIFICATION_SUMMARY.md"
FINAL = WORK / "FINAL_GATE.json"
SOURCE_REFERENCE = WORK / "source_reference_UNOPENED.xlsx"
TREATMENT_SCRIPT = WORK / "excel_treatment.applescript"
READBACK_SCRIPT = WORK / "excel_readback.applescript"
PROBE_SCRIPT = WORK / "excel_environment_probe.applescript"

EXPECTED_SHA = "c9fc40f46ac0512f31cf81480365c8ecd32d3af6204382542e95fefc10afb982"
EXPECTED_BYTES = 5571
EXPECTED_GIT_OBJECT = "4c7699b6be2732c0521958bb95efb42a23a72bce"
ALLOWED_XATTRS = {"com.apple.quarantine", "com.apple.lastuseddate#PS", "com.apple.provenance", "com.apple.decmpfs"}
ALLOWED_CHANGED_PARTS = {
    "[Content_Types].xml", "_rels/.rels", "docProps/app.xml", "docProps/core.xml",
    "xl/workbook.xml", "xl/styles.xml", "xl/worksheets/sheet1.xml",
}
FORBIDDEN_TOKENS = (
    "webextension", "taskpane", "customxml", "externallink", "connection",
    "querytable", "vbaproject", "macrosheet", "dialogsheet", "embedding",
    "activex", "drawing", "chart", "comments", "threadedcomment", "pivot",
    "slicer", "printersettings", "officescript", "person.xml",
)


class Stop(RuntimeError):
    pass


def utcnow() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def run(cmd: list[str], cwd: Path | None = None, check: bool = True, timeout: int = 180) -> subprocess.CompletedProcess[str]:
    p = subprocess.run(cmd, cwd=str(cwd) if cwd else None, text=True, capture_output=True, timeout=timeout)
    if check and p.returncode:
        raise Stop(f"command failed ({p.returncode}): {' '.join(cmd)}\nstdout={p.stdout}\nstderr={p.stderr}")
    return p


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def write_json(path: Path, value: Any) -> None:
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n")
    os.replace(temp, path)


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
    _libc.listxattr(raw_path, buffer, size, 0)
    result = {}
    for raw_name in bytes(buffer.raw[:size]).split(b"\0"):
        if not raw_name:
            continue
        value_size = _libc.getxattr(raw_path, raw_name, None, 0, 0, 0)
        value = ctypes.create_string_buffer(value_size)
        _libc.getxattr(raw_path, raw_name, value, value_size, 0, 0)
        result[os.fsdecode(raw_name)] = base64.b64encode(bytes(value.raw[:value_size])).decode()
    return dict(sorted(result.items()))


def file_snapshot(path: Path) -> dict[str, Any]:
    s = path.lstat()
    return {
        "path": str(path), "sha256": digest(path), "byte_count": s.st_size,
        "device": s.st_dev, "inode": s.st_ino, "uid": s.st_uid, "gid": s.st_gid,
        "mode_octal": oct(stat.S_IMODE(s.st_mode)), "flags": getattr(s, "st_flags", 0),
        "mtime_ns": s.st_mtime_ns, "regular": stat.S_ISREG(s.st_mode),
        "symlink": stat.S_ISLNK(s.st_mode), "xattrs_base64": xattrs(path),
    }


def repo_state(live: bool) -> dict[str, Any]:
    data = {
        "branch": run(["git", "branch", "--show-current"], ROOT).stdout.strip(),
        "head": run(["git", "rev-parse", "HEAD"], ROOT).stdout.strip(),
        "local_origin_main": run(["git", "rev-parse", "origin/main"], ROOT).stdout.strip(),
        "status": run(["git", "status", "--porcelain=v1", "--untracked-files=all"], ROOT).stdout,
        "cached_diff_rc": run(["git", "diff", "--cached", "--quiet"], ROOT, check=False).returncode,
        "hooks_path": run(["git", "config", "--get", "core.hooksPath"], ROOT).stdout.strip(),
        "hook_tree": run(["git", "ls-tree", "HEAD", ".githooks/pre-push"], ROOT).stdout.strip(),
        "hook_hash": run(["git", "hash-object", ".githooks/pre-push"], ROOT).stdout.strip(),
        "hook_executable": os.access(ROOT / ".githooks/pre-push", os.X_OK),
    }
    if data["branch"] != "main" or data["head"] != BASELINE or data["local_origin_main"] != BASELINE:
        raise Stop(f"repository baseline deviation: {data}")
    if data["status"] or data["cached_diff_rc"] != 0:
        raise Stop(f"repository is not completely clean: {data}")
    if data["hooks_path"] != ".githooks" or not data["hook_tree"].startswith("100755 blob ") or data["hook_hash"] != "e8e5829f580504cd02cf25865fb989d9154e266b" or not data["hook_executable"]:
        raise Stop(f"tracked pre-push hook deviation: {data}")
    if live:
        remote_line = run(["git", "ls-remote", "origin", "refs/heads/main"], ROOT).stdout.strip()
        data["live_origin_main"] = remote_line.split()[0] if remote_line else ""
        data["actions"] = json.loads(run(["gh", "run", "view", RUN_ID, "--json", "conclusion,event,headSha,status,url"], ROOT).stdout)
        a = data["actions"]
        if data["live_origin_main"] != BASELINE or a.get("headSha") != BASELINE or a.get("status") != "completed" or a.get("conclusion") != "success" or a.get("event") != "push":
            raise Stop(f"live remote or Actions deviation: {data}")
    return data


def excel_running() -> bool:
    return run(["pgrep", "-x", "Microsoft Excel"], check=False).returncode == 0


def lock_files() -> list[str]:
    return sorted(str(p) for p in (ROOT / "GC TEXT FILES").rglob("~$*.xls*"))


def tree_digest(kind: str) -> dict[str, Any]:
    if kind == "archive":
        base = ROOT / "GC ARCHIVE"; predicate = lambda p: True
    elif kind == "transcripts":
        base = ROOT / "GC TEXT FILES"; predicate = lambda p: p.suffix.lower() in {".md", ".txt"}
    elif kind == "public":
        base = ROOT / "GC PUBLIC EDITION"; predicate = lambda p: True
    else:
        raise ValueError(kind)
    h = hashlib.sha256(); count = 0
    if not base.exists():
        return {"kind": kind, "exists": False, "count": 0, "digest": None}
    for root, dirs, files in os.walk(base, followlinks=False):
        dirs.sort(); files.sort()
        for name in files:
            p = Path(root) / name
            if not predicate(p):
                continue
            s = p.lstat()
            h.update(str(p.relative_to(base)).encode("utf-8", "surrogateescape"))
            h.update(f"\0{s.st_size}\0{s.st_mtime_ns}\0{s.st_ino}\0{s.st_mode}\0".encode())
            count += 1
    return {"kind": kind, "exists": True, "count": count, "digest": h.hexdigest()}


def all_active_workbook_snapshots() -> dict[str, Any]:
    output = run(["git", "ls-files", "GC TEXT FILES/**/*.xlsx"], ROOT).stdout.splitlines()
    paths = sorted(x for x in output if x.lower().endswith(".xlsx"))
    if len(paths) != 45:
        raise Stop(f"active workbook population is {len(paths)}, expected 45")
    return {rel: file_snapshot(ROOT / rel) for rel in paths}


def package_snapshot(path: Path) -> dict[str, Any]:
    parts = {}; rels = []; content_types = []; risks = []; xml_errors = []
    with zipfile.ZipFile(path) as z:
        bad = z.testzip()
        if bad:
            raise Stop(f"CRC failure in {path}: {bad}")
        names = [i.filename for i in z.infolist() if not i.is_dir()]
        if len(names) != len(set(names)):
            raise Stop(f"duplicate ZIP entries in {path}")
        for name in names:
            data = z.read(name); parts[name] = hashlib.sha256(data).hexdigest()
            low = name.lower()
            if any(token in low for token in FORBIDDEN_TOKENS):
                risks.append(f"part:{name}")
            if low.endswith((".xml", ".rels")):
                try:
                    root = ET.fromstring(data)
                except Exception as e:
                    xml_errors.append({"part": name, "error": str(e)}); continue
                if low.endswith(".rels"):
                    for item in root:
                        record = {"container": name, "id": item.attrib.get("Id"), "type": item.attrib.get("Type"), "target": item.attrib.get("Target"), "mode": item.attrib.get("TargetMode")}
                        rels.append(record)
                        haystack = ((record["type"] or "") + " " + (record["target"] or "")).lower()
                        if record["mode"] == "External" or any(token in haystack for token in FORBIDDEN_TOKENS):
                            risks.append(f"relationship:{record}")
                if name == "[Content_Types].xml":
                    for item in root:
                        content_types.append({"tag": item.tag.rsplit("}", 1)[-1], **dict(sorted(item.attrib.items()))})
                if name == "xl/workbook.xml":
                    for item in root.iter():
                        if item.tag.rsplit("}", 1)[-1] == "definedName":
                            risks.append(f"defined-name:{item.attrib.get('name')}")
    if xml_errors or risks:
        raise Stop(f"package structural/risk failure in {path}: xml={xml_errors}, risks={risks}")
    return {
        "path": str(path), "sha256": digest(path), "byte_count": path.stat().st_size,
        "parts": parts, "part_names": sorted(parts),
        "relationships": sorted(rels, key=lambda x: json.dumps(x, sort_keys=True)),
        "content_types": sorted(content_types, key=lambda x: json.dumps(x, sort_keys=True)),
        "risks": risks, "xml_errors": xml_errors,
    }


def val(value: Any) -> Any:
    if isinstance(value, (dt.datetime, dt.date, dt.time)):
        return {"type": type(value).__name__, "iso": value.isoformat()}
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    return repr(value)


def color(c: Any) -> Any:
    if c is None:
        return None
    return {k: val(getattr(c, k, None)) for k in ("type", "rgb", "indexed", "auto", "theme", "tint")}


def side(s: Any) -> Any:
    if s is None:
        return None
    return {"style": s.style, "color": color(s.color)}


def style(c: Any) -> dict[str, Any]:
    f, fill, b, a, p = c.font, c.fill, c.border, c.alignment, c.protection
    return {
        "font": {"name": f.name, "size": f.sz, "bold": f.b, "italic": f.i, "underline": f.u, "strike": f.strike, "color": color(f.color), "vertAlign": f.vertAlign, "charset": f.charset, "family": f.family, "scheme": f.scheme, "outline": f.outline, "shadow": f.shadow},
        "fill": {"type": fill.fill_type, "fg": color(fill.fgColor), "bg": color(fill.bgColor)},
        "border": {k: side(getattr(b, k)) for k in ("left", "right", "top", "bottom", "diagonal", "vertical", "horizontal")} | {"diagonalUp": b.diagonalUp, "diagonalDown": b.diagonalDown, "outline": b.outline},
        "number_format": c.number_format,
        "alignment": {k: val(getattr(a, k, None)) for k in ("horizontal", "vertical", "textRotation", "wrap_text", "shrink_to_fit", "indent", "relativeIndent", "justifyLastLine", "readingOrder")},
        "protection": {"locked": p.locked, "hidden": p.hidden},
        "quotePrefix": getattr(c, "quotePrefix", None),
    }


def semantic_snapshot(path: Path) -> dict[str, Any]:
    wb = load_workbook(path, data_only=False, keep_links=True)
    cached = load_workbook(path, data_only=True, keep_links=True)
    sheets = []
    for ws, cw in zip(wb.worksheets, cached.worksheets):
        cells = {}
        for row in ws.iter_rows():
            for c in row:
                if c.value is not None or c.has_style:
                    cells[c.coordinate] = {"value": val(c.value), "cached": val(cw[c.coordinate].value), "data_type": c.data_type, "style": style(c)}
        rows = {str(k): {"height": v.height, "hidden": v.hidden, "outlineLevel": v.outlineLevel, "collapsed": v.collapsed, "thickTop": getattr(v, "thickTop", None), "thickBottom": getattr(v, "thickBot", None)} for k, v in ws.row_dimensions.items()}
        cols = {str(k): {"width": v.width, "hidden": v.hidden, "bestFit": v.bestFit, "outlineLevel": v.outlineLevel, "collapsed": v.collapsed, "min": v.min, "max": v.max} for k, v in ws.column_dimensions.items()}
        freeze = ws.freeze_panes.coordinate if hasattr(ws.freeze_panes, "coordinate") else ws.freeze_panes
        sheets.append({
            "name": ws.title, "state": ws.sheet_state, "dimension": ws.calculate_dimension(), "max_row": ws.max_row, "max_column": ws.max_column,
            "merges": sorted(str(x) for x in ws.merged_cells.ranges), "freeze": freeze,
            "auto_filter": ws.auto_filter.ref, "tables": sorted(ws.tables.keys()),
            "data_validations": len(ws.data_validations.dataValidation), "conditional_formatting": len(ws.conditional_formatting),
            "protection": repr(ws.protection), "cells": cells, "rows": rows, "columns": cols,
        })
    result = {"path": str(path), "sheet_names": wb.sheetnames, "worksheet_count": len(wb.worksheets), "defined_names": sorted(str(x) for x in wb.defined_names.values()), "sheets": sheets}
    wb.close(); cached.close()
    return result


def compare_semantics(source: dict[str, Any], treatment: dict[str, Any]) -> dict[str, Any]:
    differences = []
    for key in ("sheet_names", "worksheet_count", "defined_names"):
        if source[key] != treatment[key]: differences.append({"field": key, "source": source[key], "treatment": treatment[key]})
    if len(source["sheets"]) != 1 or len(treatment["sheets"]) != 1:
        differences.append({"field": "single_sheet_required"}); return {"pass": False, "differences": differences}
    a, b = source["sheets"][0], treatment["sheets"][0]
    for key in ("name", "state", "dimension", "max_row", "max_column", "merges", "freeze", "auto_filter", "tables", "data_validations", "conditional_formatting", "protection"):
        if a[key] != b[key]: differences.append({"field": key, "source": a[key], "treatment": b[key]})
    if set(a["cells"]) != set(b["cells"]): differences.append({"field": "cell_reference_set"})
    for coordinate in sorted(set(a["cells"]) & set(b["cells"])):
        ca, cb = a["cells"][coordinate], b["cells"][coordinate]
        for key in ("value", "cached", "data_type"):
            if ca[key] != cb[key]: differences.append({"cell": coordinate, "field": key, "source": ca[key], "treatment": cb[key]})
        sa = json.loads(json.dumps(ca["style"])); sb = json.loads(json.dumps(cb["style"]))
        match = re.match(r"([A-Z]+)(\d+)", coordinate)
        body = bool(match and 3 <= int(match.group(2)) <= 10 and match.group(1) in {"A", "B", "C", "D", "E"})
        if body:
            expected_wrap = match.group(1) == "A"
            if bool(sb["alignment"]["wrap_text"]) != expected_wrap:
                differences.append({"cell": coordinate, "field": "wrap_text", "expected": expected_wrap, "actual": sb["alignment"]["wrap_text"]})
            sa["alignment"]["wrap_text"] = sb["alignment"]["wrap_text"]
        if sa != sb: differences.append({"cell": coordinate, "field": "unauthorized_style", "source": sa, "treatment": sb})
    expected_widths = {"A": 30.0, "B": 11.6640625, "C": 28.33203125, "D": 30.0, "E": 43.33203125}
    for col, expected in expected_widths.items():
        actual = b["columns"].get(col, {}).get("width")
        if actual is None or abs(actual - expected) > 0.02: differences.append({"column": col, "field": "width", "expected": expected, "actual": actual})
        src_dim = dict(a["columns"].get(col, {})); dst_dim = dict(b["columns"].get(col, {})); src_dim["width"] = dst_dim.get("width")
        if src_dim != dst_dim: differences.append({"column": col, "field": "unauthorized_column_property", "source": src_dim, "treatment": dst_dim})
    for row, expected in ((1, 24.0), (2, 30.0)):
        actual = b["rows"].get(str(row), {}).get("height")
        if actual is None or abs(actual - expected) > 0.01: differences.append({"row": row, "field": "height", "expected": expected, "actual": actual})
    for row in range(3, 11):
        ra = dict(a["rows"].get(str(row), {})); rb = dict(b["rows"].get(str(row), {})); ra["height"] = rb.get("height")
        if ra != rb: differences.append({"row": row, "field": "unauthorized_row_property", "source": ra, "treatment": rb})
    formulas = [coord for coord, c in b["cells"].items() if c["data_type"] == "f"]
    errors = [coord for coord, c in b["cells"].items() if c["data_type"] == "e" or (isinstance(c["cached"], str) and c["cached"].startswith("#"))]
    if formulas: differences.append({"field": "unexpected_formulas", "cells": formulas})
    if errors: differences.append({"field": "stored_formula_errors", "cells": errors})
    return {"pass": not differences, "differences": differences, "formula_count": len(formulas), "stored_error_count": len(errors)}


def package_compare(source: dict[str, Any], treatment: dict[str, Any]) -> dict[str, Any]:
    a, b = source["parts"], treatment["parts"]
    added = sorted(set(b) - set(a)); removed = sorted(set(a) - set(b)); changed = sorted(k for k in set(a) & set(b) if a[k] != b[k])
    touched = set(added) | set(removed) | set(changed)
    unexpected = sorted(touched - ALLOWED_CHANGED_PARTS)
    pass_result = not removed and not unexpected and set(added) == {"docProps/app.xml", "docProps/core.xml"}
    return {"pass": pass_result, "added": added, "removed": removed, "changed": changed, "unexpected": unexpected, "source_parts": len(a), "treatment_parts": len(b), "source_relationships": source["relationships"], "treatment_relationships": treatment["relationships"], "source_content_types": source["content_types"], "treatment_content_types": treatment["content_types"]}


def parse_kv(text: str) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for line in text.splitlines():
        if "=" not in line: continue
        key, value = line.split("=", 1)
        if key in result:
            if not isinstance(result[key], list): result[key] = [result[key]]
            result[key].append(value)
        else: result[key] = value
    return result


def validate_native(kv: dict[str, Any]) -> dict[str, Any]:
    errors = []
    fixed = {"WORKBOOK_COUNT": "1", "WORKSHEET_COUNT": "1", "WORKSHEET_NAME": "Sheet 1 - GRAND CHRONOLOGY - AI", "USED_RANGE": "A1:E10", "SAVED_STATE": "true", "CLOSED_WITHOUT_SAVE": "true", "TASK_PANE_STATE": "NONE"}
    for key, expected in fixed.items():
        if str(kv.get(key)).lower() != expected.lower(): errors.append({"property": key, "expected": expected, "actual": kv.get(key)})
    for key, expected in (("ROW_1_HEIGHT", 24.0), ("ROW_2_HEIGHT", 30.0)):
        try:
            if abs(float(kv.get(key)) - expected) > 0.01: errors.append({"property": key, "expected": expected, "actual": kv.get(key)})
        except Exception: errors.append({"property": key, "expected": expected, "actual": kv.get(key)})
    widths = kv.get("COLUMN_WIDTH_POINTS", []); widths = [widths] if isinstance(widths, str) else widths
    width_map = {x.split(":", 1)[0]: float(x.split(":", 1)[1]) for x in widths}
    for col, expected in {"A": 180.0, "B": 70.0, "C": 170.0, "D": 180.0, "E": 260.0}.items():
        if col not in width_map or abs(width_map[col] - expected) > 0.1: errors.append({"property": f"width:{col}", "expected": expected, "actual": width_map.get(col)})
    wraps = kv.get("BODY_COLUMN_WRAP", []); wraps = [wraps] if isinstance(wraps, str) else wraps
    wrap_map = {x.split(":", 1)[0]: x.split(":", 1)[1].lower() for x in wraps}
    for col in "ABCDE":
        expected = "true" if col == "A" else "false"
        if wrap_map.get(col) != expected: errors.append({"property": f"wrap:{col}", "expected": expected, "actual": wrap_map.get(col)})
    heights = kv.get("BODY_ROW_HEIGHT", []); heights = [heights] if isinstance(heights, str) else heights
    height_map = {int(x.split(":", 1)[0]): float(x.split(":", 1)[1]) for x in heights}
    if sorted(height_map) != list(range(3, 11)) or any(v <= 0 or v > 126 for v in height_map.values()): errors.append({"property": "body_row_heights", "actual": height_map})
    addins = kv.get("ADDIN", []); addins = [addins] if isinstance(addins, str) else addins
    if any(x.lower().endswith("|true") for x in addins): errors.append({"property": "addins", "actual": addins})
    return {"pass": not errors, "errors": errors, "width_points": width_map, "wrap_states": wrap_map, "body_row_heights": height_map, "addins": addins}


def monitor(state: dict[str, Any], label: str, live: bool = False) -> dict[str, Any]:
    current_source = file_snapshot(SOURCE)
    if current_source != state["preflight"]["source"]: raise Stop(f"active source changed at {label}")
    active = all_active_workbook_snapshots()
    if active != state["preflight"]["active_workbooks"]: raise Stop(f"an active workbook changed at {label}")
    boundary = {k: tree_digest(k) for k in ("archive", "transcripts", "public")}
    if boundary != state["preflight"]["boundaries"]: raise Stop(f"preservation boundary changed at {label}")
    repo = repo_state(live=live)
    if excel_running() or lock_files(): raise Stop(f"Excel or lock file present at {label}")
    record = {"time": utcnow(), "label": label, "repository": repo, "source_preserved": True, "active_workbooks_preserved": True, "boundaries_preserved": True, "excel_closed": True, "locks": []}
    state.setdefault("monitors", []).append(record)
    return record


def write_summary(state: dict[str, Any]) -> None:
    lines = ["# Order 1 Excel Controller Requalification", "", f"- Workspace: `{WORK}`", f"- Active source: `{REL}`", f"- Status: **{state['status']}**", f"- Treatment attempts: {len(state.get('attempts', []))}", f"- Accepted treatment: `{state.get('accepted_treatment', {}).get('path', 'NONE')}`", "", "## Validation", ""]
    for key in ("package_validation", "semantic_validation", "native_validation", "visual_validation", "final_preservation"):
        value = state.get(key, {"status": "NOT RUN"})
        result = value.get("status", "PASS" if value.get("pass") else "NOT RUN")
        lines.append(f"- {key.replace('_', ' ').title()}: {result}")
    lines += ["", "## Attempts", ""]
    for a in state.get("attempts", []): lines.append(f"- Attempt {a['attempt']}: {a['status']} — `{a['path']}`")
    if state.get("failure"): lines += ["", "## Failure", "", f"`{state['failure']}`"]
    SUMMARY.write_text("\n".join(lines) + "\n")


def save_state(state: dict[str, Any]) -> None:
    state["updated"] = utcnow(); write_json(STATE, state); write_summary(state)


def initial_preflight() -> dict[str, Any]:
    if WORK.resolve() != WORK or WORK.is_symlink() or not WORK.is_dir(): raise Stop("workspace identity invalid")
    if ROOT.resolve() in WORK.resolve().parents: raise Stop("workspace lies inside repository")
    manifest = json.loads(MANIFEST.read_text()); entry = next(x for x in manifest["workbooks"] if x["repository_relative_path"] == REL)
    source = file_snapshot(SOURCE)
    expected = {"sha256": entry["sha256"], "byte_count": entry["byte_count"], "device": entry["filesystem_device"], "inode": entry["filesystem_inode"], "uid": entry["uid"], "gid": entry["gid"], "mode_octal": entry["mode_octal"], "flags": entry["bsd_flags_numeric"], "mtime_ns": entry["modification_time_ns"], "regular": entry["is_regular_file"], "symlink": entry["is_symbolic_link"], "xattrs_base64": entry["extended_attributes_base64"]}
    differences = [k for k, v in expected.items() if source.get(k) != v]
    if differences or source["sha256"] != EXPECTED_SHA or source["byte_count"] != EXPECTED_BYTES: raise Stop(f"source identity deviation: {differences}")
    git_object = run(["git", "rev-parse", f"HEAD:{REL}"], ROOT).stdout.strip()
    if git_object != EXPECTED_GIT_OBJECT: raise Stop("source Git object deviation")
    package = package_snapshot(SOURCE); semantic = semantic_snapshot(SOURCE)
    sheet = semantic["sheets"][0]
    headers = [sheet["cells"][f"{c}2"]["value"] for c in "ABCDE"]
    if semantic["worksheet_count"] != 1 or sheet["name"] != "Sheet 1 - GRAND CHRONOLOGY - AI" or sheet["dimension"] != "A1:E10" or sheet["merges"] != ["A1:E1"] or sheet["freeze"] != "A3" or headers != ["TOPIC", "DATE", "TIMESTAMP (ISO 8601)", "AUTO-GENERATED TITLE", "FILE NAME"]:
        raise Stop("source deterministic semantic signature deviation")
    if package["risks"] or package["xml_errors"] or len(package["parts"]) != 8: raise Stop("source package signature deviation")
    if excel_running() or lock_files(): raise Stop("Excel or workbook lock present before requalification")
    return {"time": utcnow(), "repository": repo_state(live=True), "source": source, "source_git_object": git_object, "source_package": package, "source_semantic": semantic, "active_workbooks": all_active_workbook_snapshots(), "boundaries": {k: tree_digest(k) for k in ("archive", "transcripts", "public")}}


def execute() -> None:
    if STATE.exists(): raise Stop("requalification state already exists")
    state = {"campaign": "ORDER-1 CONTROLLER REQUALIFICATION", "workspace": str(WORK), "source_path": REL, "authorized_attempt_limit": 3, "status": "PREFLIGHT", "attempts": []}
    try:
        state["preflight"] = initial_preflight(); save_state(state)
        probe = run(["osascript", str(PROBE_SCRIPT)], check=False)
        (WORK / "excel_environment_probe.log").write_text(f"RETURN_CODE={probe.returncode}\nSTDOUT\n{probe.stdout}\nSTDERR\n{probe.stderr}")
        if probe.returncode or "WORKBOOK_COUNT=0" not in probe.stdout or "WEB_AREA_COUNT=0" not in probe.stdout or "|true" in probe.stdout.lower(): raise Stop(f"Excel environment probe failed: {probe.stdout} {probe.stderr}")
        time.sleep(1)
        monitor(state, "after-excel-environment-probe")
        shutil.copyfile(SOURCE, SOURCE_REFERENCE, follow_symlinks=False)
        if digest(SOURCE_REFERENCE) != EXPECTED_SHA: raise Stop("source-reference copy is not byte-identical")
        source_ref_xattrs = xattrs(SOURCE_REFERENCE)
        unexpected = sorted(set(source_ref_xattrs) - ALLOWED_XATTRS)
        if unexpected: raise Stop(f"unexpected source-reference xattrs: {unexpected}")
        state["source_reference"] = file_snapshot(SOURCE_REFERENCE)
        state["source_reference_xattrs_after_copy"] = source_ref_xattrs
        monitor(state, "after-source-reference-copy")
        source_package = package_snapshot(SOURCE_REFERENCE); source_semantic = semantic_snapshot(SOURCE_REFERENCE)
        write_json(WORK / "source_package.json", source_package); write_json(WORK / "source_semantic.json", source_semantic)
        accepted = None
        for attempt_no in range(1, 4):
            monitor(state, f"attempt-{attempt_no}-before-copy")
            attempt_dir = WORK / f"attempt-{attempt_no}"; attempt_dir.mkdir()
            treatment = attempt_dir / "treatment.xlsx"; shutil.copyfile(SOURCE, treatment, follow_symlinks=False)
            if digest(treatment) != EXPECTED_SHA: raise Stop("fresh treatment copy is not byte-identical")
            before_xattrs = xattrs(treatment); unexpected = sorted(set(before_xattrs) - ALLOWED_XATTRS)
            if unexpected: raise Stop(f"unexpected treatment xattrs after copy: {unexpected}")
            record = {"attempt": attempt_no, "path": str(treatment), "status": "CREATED", "source_hash": EXPECTED_SHA, "xattrs_after_copy": before_xattrs}
            state["attempts"].append(record); save_state(state)
            controller = run(["osascript", str(TREATMENT_SCRIPT), str(treatment)], check=False, timeout=240)
            (attempt_dir / "excel_treatment.log").write_text(f"RETURN_CODE={controller.returncode}\nSTDOUT\n{controller.stdout}\nSTDERR\n{controller.stderr}")
            after_hash = digest(treatment); record["controller_return_code"] = controller.returncode; record["controller_stdout"] = controller.stdout; record["controller_stderr"] = controller.stderr; record["hash_after_controller"] = after_hash; record["xattrs_after_controller"] = xattrs(treatment)
            if sorted(set(record["xattrs_after_controller"]) - ALLOWED_XATTRS): raise Stop("unexpected temporary xattr after Excel treatment")
            time.sleep(1); monitor(state, f"attempt-{attempt_no}-after-controller")
            if controller.returncode:
                phase = re.search(r"PHASE=([^|]+)", controller.stderr)
                record["status"] = "CONTROLLER FAILURE"; record["phase"] = phase.group(1) if phase else "UNKNOWN"
                if attempt_no < 3 and after_hash == EXPECTED_SHA and record["phase"] not in {"EXACTLY_ONE_SAVE", "CLOSE_WITHOUT_SECOND_SAVE", "UNKNOWN"}:
                    record["retry_reason"] = f"diagnosed temporary controller failure before save at phase {record['phase']}"
                    save_state(state); continue
                raise Stop(f"non-retryable or exhausted controller failure: {controller.stderr.strip()}")
            kv = parse_kv(controller.stdout)
            if kv.get("SAVE_COUNT") != "1" or kv.get("SAVED_AFTER_SAVE") != "true" or kv.get("CLOSED_WITHOUT_SECOND_SAVE") != "true" or kv.get("TASK_PANE_STATE") != "NONE": raise Stop(f"save-count or closure evidence failed: {kv}")
            record["status"] = "ONE SAVE COMPLETED"; record["save_count"] = 1
            treatment_package = package_snapshot(treatment); treatment_semantic = semantic_snapshot(treatment)
            write_json(attempt_dir / "treatment_package.json", treatment_package); write_json(attempt_dir / "treatment_semantic.json", treatment_semantic)
            pcmp = package_compare(source_package, treatment_package); scmp = compare_semantics(source_semantic, treatment_semantic)
            write_json(attempt_dir / "package_comparison.json", pcmp); write_json(attempt_dir / "semantic_comparison.json", scmp)
            if not pcmp["pass"]: raise Stop(f"package validation failed: {pcmp}")
            if not scmp["pass"]: raise Stop(f"semantic validation failed: {scmp['differences'][:3]}")
            state["package_validation"] = {"status": "PASS", **pcmp}; state["semantic_validation"] = {"status": "PASS", **scmp}
            before_readback_hash = digest(treatment)
            screenshot = attempt_dir / "native_visual.png"
            readback = run(["osascript", str(READBACK_SCRIPT), str(treatment), str(screenshot)], check=False, timeout=240)
            (attempt_dir / "excel_readback.log").write_text(f"RETURN_CODE={readback.returncode}\nHASH_BEFORE={before_readback_hash}\nSTDOUT\n{readback.stdout}\nSTDERR\n{readback.stderr}")
            time.sleep(1)
            after_readback_hash = digest(treatment)
            if readback.returncode: raise Stop(f"native readback failed: {readback.stderr}")
            if before_readback_hash != after_readback_hash: raise Stop("treatment hash changed during no-save readback")
            native_kv = parse_kv(readback.stdout); native_result = validate_native(native_kv)
            native_result.update({"properties": native_kv, "hash_before": before_readback_hash, "hash_after": after_readback_hash, "screenshot": str(screenshot)})
            write_json(attempt_dir / "native_readback.json", native_result)
            if not native_result["pass"]: raise Stop(f"native-property validation failed: {native_result['errors']}")
            if not screenshot.exists() or screenshot.stat().st_size == 0: raise Stop("native visual screenshot was not captured")
            state["native_validation"] = {"status": "PASS", **native_result}
            state["visual_validation"] = {"status": "PENDING HUMAN REVIEW", "screenshot": str(screenshot), "required_scope": "complete A1:E10 used range, every header, every Topic value, and every changed-height body row"}
            record["status"] = "AUTOMATED VALIDATION PASS"
            accepted = {"path": str(treatment), "attempt": attempt_no, "sha256": digest(treatment), "byte_count": treatment.stat().st_size, "xattrs_after_validation": xattrs(treatment)}
            state["accepted_treatment"] = accepted; state["status"] = "AWAITING VISUAL REVIEW"
            monitor(state, f"attempt-{attempt_no}-after-automated-validation")
            save_state(state); return
        raise Stop("no treatment attempt completed")
    except Exception as e:
        state["status"] = "FAILED"; state["failure"] = {"time": utcnow(), "type": type(e).__name__, "message": str(e)}
        if excel_running():
            run(["osascript", "-e", 'tell application "Microsoft Excel" to quit'], check=False); time.sleep(1)
        try: state["failure_final_monitor"] = monitor(state, "failure-final", live=True)
        except Exception as monitor_error: state["failure_final_monitor_error"] = str(monitor_error)
        save_state(state); raise


def approve_visual(outcome: str, notes: str) -> None:
    if not STATE.exists(): raise Stop("no state exists")
    state = json.loads(STATE.read_text())
    if state.get("status") != "AWAITING VISUAL REVIEW": raise Stop(f"state is {state.get('status')}, not awaiting visual review")
    visual = {"status": outcome, "time": utcnow(), "reviewer": "Codex direct native screenshot inspection", "notes": notes, "screenshot": state["visual_validation"]["screenshot"]}
    state["visual_validation"] = visual
    if outcome != "PASS":
        state["status"] = "FAILED"; state["failure"] = {"time": utcnow(), "type": "VisualFailure", "message": notes}
        save_state(state); return
    final_monitor = monitor(state, "final-preservation-gate", live=True)
    treatment = Path(state["accepted_treatment"]["path"])
    if digest(treatment) != state["accepted_treatment"]["sha256"]: raise Stop("accepted treatment changed before final gate")
    final = {"status": "PASS", "time": utcnow(), "repository": final_monitor["repository"], "active_source_preserved": True, "all_active_workbooks_preserved": True, "archive_transcripts_public_preserved": True, "excel_closed": not excel_running(), "lock_files": lock_files(), "accepted_treatment": state["accepted_treatment"], "source_reference": state["source_reference"], "attempts_used": len(state["attempts"]), "retries_used": max(0, len(state["attempts"]) - 1), "order_2_processed": False, "workspace_retained": str(WORK)}
    write_json(FINAL, final)
    state["final_preservation"] = final; state["status"] = "PASS — STOPPED BEFORE ORDER 2"
    save_state(state)


def main() -> None:
    parser = argparse.ArgumentParser(); sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("run")
    p = sub.add_parser("approve-visual"); p.add_argument("outcome", choices=["PASS", "FAILED"]); p.add_argument("--notes", required=True)
    args = parser.parse_args()
    if args.command == "run": execute()
    else: approve_visual(args.outcome, args.notes)


if __name__ == "__main__":
    try: main()
    except Exception as exc:
        print(f"REQUALIFICATION_ERROR={type(exc).__name__}: {exc}", file=sys.stderr)
        raise
