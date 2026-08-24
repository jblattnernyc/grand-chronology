#!/usr/bin/env python3
"""Read-only preservation checkpoint after the mandatory audit stop."""

import base64
import hashlib
import json
import os
import stat
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path("/Users/john-blattner/Documents/GRAND CHRONOLOGY")
AUDIT = ROOT / "GC ARCHIVE/GC 2026/GC EXCEL CONFORMITY RECONCILIATION AUDIT - 2026-08-22.CGbYLf"
BASELINE = ROOT / "GC ARCHIVE/GC 2026/GC EXCEL CONFORMITY RESIDUAL CONTINUATION - 2026-08-20.jv4v6bws/PRESERVATION_BASELINE.jsonl"
CHECKPOINT_1 = AUDIT / "PRESERVATION_CHECKPOINT_001_IMMEDIATE_POST_CREATION.json"
INVENTORY = AUDIT / "WORKBOOK_INVENTORY.json"
OUTPUT = AUDIT / "PRESERVATION_CHECKPOINT_002_FAILURE_STOP.json"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def xattrs(path):
    result = {}
    for name in sorted(os.listxattr(path, follow_symlinks=False)):
        value = os.getxattr(path, name, follow_symlinks=False)
        result[name] = base64.b64encode(value).decode("ascii")
    return result


checkpoint_1 = json.loads(CHECKPOINT_1.read_text(encoding="utf-8"))
roots = [Path(x) for x in checkpoint_1["authorized_roots"]]
historical = []
with BASELINE.open(encoding="utf-8") as handle:
    for line in handle:
        record = json.loads(line)
        path = Path(record["path"])
        if any(path == root or root in path.parents for root in roots):
            historical.append(record)

current_paths = []
for root in roots:
    current_paths.append(str(root))
    current_paths.extend(str(path) for path in root.rglob("*"))
current_paths = sorted(current_paths)
historical_by_path = {x["path"]: x for x in historical}
current_set = set(current_paths)
historical_set = set(historical_by_path)
missing = sorted(historical_set - current_set)
added = sorted(current_set - historical_set)
differences = []
device_counts = {}
xattr_errors = []
for path_text in sorted(historical_set & current_set):
    expected = historical_by_path[path_text]
    path = Path(path_text)
    st = os.lstat(path)
    device_counts[str(st.st_dev)] = device_counts.get(str(st.st_dev), 0) + 1
    observed = {
        "directory": stat.S_ISDIR(st.st_mode),
        "regular": stat.S_ISREG(st.st_mode),
        "symlink": stat.S_ISLNK(st.st_mode),
        "inode": st.st_ino,
        "mode_octal": oct(stat.S_IMODE(st.st_mode)),
        "uid": st.st_uid,
        "gid": st.st_gid,
        "flags": getattr(st, "st_flags", 0),
        "byte_count": st.st_size,
        "mtime_ns": st.st_mtime_ns,
        "birthtime_ns": int(st.st_birthtime * 1_000_000_000),
    }
    if stat.S_ISREG(st.st_mode):
        observed["sha256"] = sha256(path)
    try:
        observed["xattrs_base64"] = xattrs(path)
    except Exception as exc:
        xattr_errors.append({"path": path_text, "error": str(exc)})
    expected_fields = {
        key: expected.get(key)
        for key in (
            "directory", "regular", "symlink", "inode", "mode_octal", "uid", "gid",
            "flags", "byte_count", "mtime_ns", "birthtime_ns", "xattrs_base64", "sha256"
        )
        if key in expected
    }
    for key, expected_value in expected_fields.items():
        observed_value = observed.get(key)
        if observed_value != expected_value:
            differences.append({"path": path_text, "field": key, "expected": expected_value, "observed": observed_value})

inventory = json.loads(INVENTORY.read_text(encoding="utf-8"))
active_differences = []
for workbook in inventory:
    path = Path(workbook["active_path"])
    st = os.lstat(path)
    expected = workbook["active"]
    observed = {
        "sha256": sha256(path),
        "byte_count": st.st_size,
        "device": st.st_dev,
        "inode": st.st_ino,
        "mode_octal": oct(stat.S_IMODE(st.st_mode)),
        "uid": st.st_uid,
        "gid": st.st_gid,
        "mtime_ns": st.st_mtime_ns,
    }
    for key, expected_value in expected.items():
        if key == "path":
            continue
        if observed.get(key) != expected_value:
            active_differences.append({"path": str(path), "field": key, "expected": expected_value, "observed": observed.get(key)})

result = {
    "checkpoint": "mandatory_failure_stop",
    "observed_utc": datetime.now(timezone.utc).isoformat(),
    "historical_baseline": str(BASELINE),
    "historical_path_count": len(historical),
    "current_path_count": len(current_paths),
    "missing_paths": missing,
    "added_paths": added,
    "current_st_dev_values": device_counts,
    "authorized_uniform_device_transition": {"historical": 16777229, "current": 16777228, "path_count": 618},
    "non_device_differences": differences,
    "xattr_read_errors": xattr_errors,
    "active_workbook_count": len(inventory),
    "active_workbook_differences_from_pre_structural_inventory": active_differences,
    "pass": (
        len(historical) == 618
        and len(current_paths) == 618
        and not missing
        and not added
        and device_counts == {"16777228": 618}
        and not differences
        and not xattr_errors
        and len(inventory) == 45
        and not active_differences
    ),
}
OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
print(json.dumps({k: result[k] for k in ("pass", "historical_path_count", "current_path_count", "current_st_dev_values")}, sort_keys=True))
raise SystemExit(0 if result["pass"] else 2)
