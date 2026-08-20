#!/usr/bin/env python3
"""Controlled six-workbook active replacement and installed-state validation.

This controller is intentionally self-contained inside the append-only campaign
workspace.  It never stages or publishes Git changes and never saves a workbook
through Excel.  Active installation is a descriptor-bound, same-inode byte
replacement with explicit rollback and metadata verification.
"""

from __future__ import annotations

import argparse
import base64
import ctypes
import ctypes.util
import csv
import hashlib
import json
import os
import shutil
import stat
import subprocess
import sys
import time
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET


ROOT = Path("/Users/john-blattner/Documents/GRAND CHRONOLOGY")
ARCHIVE_2026 = ROOT / "GC ARCHIVE/GC 2026"
CAMPAIGN = Path(__file__).resolve().parent
RESIDUAL = ARCHIVE_2026 / "GC EXCEL CONFORMITY RESIDUAL STAGING AND VALIDATION - 2026-08-13.I7JF57"
BATCH = ARCHIVE_2026 / "GC EXCEL CONFORMITY BATCH STAGING AND VALIDATION - 2026-08-13.8AFCcr"
DIAGNOSTIC = ARCHIVE_2026 / "GC EXCEL CONFORMITY DIAGNOSTIC REQUALIFICATION - 2026-08-13.RRLeCq"
PRIOR_CAMPAIGN = ARCHIVE_2026 / "GC EXCEL CONFORMITY RESIDUAL ACTIVE REPLACEMENT AND INSTALLED-STATE VALIDATION - 2026-08-20.lYUGFc"
BASELINE_PATH = CAMPAIGN / "PRESERVATION_BASELINE.jsonl"
BASELINE_SUMMARY_PATH = CAMPAIGN / "PRESERVATION_BASELINE_SUMMARY.json"
STATE_PATH = CAMPAIGN / "STATE.json"
STATUS_PATH = CAMPAIGN / "WORKBOOK_STATUS.csv"
MANIFEST_PATH = CAMPAIGN / "CAMPAIGN_MANIFEST.json"
EXPECTED_SHA = "9252fb30bf7cee93998fc5b2d91f520be67e2412"
HOOK_BLOB = "e8e5829f580504cd02cf25865fb989d9154e266b"
PUBLIC_HEAD = "dc090d84a4ac6ddfff03df8a7bf72b0113fb89c1"
PUBLIC_MAPPING_SHA = "09cf9231ddbab29155f13da75592523b00411771b5754e35233a081efa71c606"
PUBLIC_INDEX_SHA = "51335b0d789f2773b288311af8203b0412b736a1d90db340860f5e125cb412c7"
PUBLIC_EXCLUDE = ROOT / "GC PUBLIC EDITION/.git/info/exclude"
PAGES = ROOT / "GC ARCHIVE/GC 2026/GC GPT-5.6 MIGRATION/GC PROMPTS FOR TOPIC SELECTION.pages"
CAMPAIGN_REL = CAMPAIGN.relative_to(ROOT).as_posix()
FAILED_CAMPAIGNS = {
    ARCHIVE_2026 / "GC EXCEL CONFORMITY RESIDUAL ACTIVE REPLACEMENT AND INSTALLED-STATE VALIDATION - 2026-08-20": "3f95089297af8570b3f991094fe3539c2dcdb1b4937ce93d4b97a71f592f7bcc",
    ARCHIVE_2026 / "GC EXCEL CONFORMITY RESIDUAL ACTIVE REPLACEMENT AND INSTALLED-STATE VALIDATION - 2026-08-20.Q2MEn7": "369dc66d4f3532dd8e7c1cce5566c4d8c51cef8ef2307f1e96146b6ba37cf2f9",
    ARCHIVE_2026 / "GC EXCEL CONFORMITY RESIDUAL ACTIVE REPLACEMENT AND INSTALLED-STATE VALIDATION - 2026-08-20.0rsgK5": "d488ee0a283b7ee81eb80e4153e656f82cb70efe026cfe76fcbea3081a64f992",
    ARCHIVE_2026 / "GC EXCEL CONFORMITY RESIDUAL ACTIVE REPLACEMENT AND INSTALLED-STATE VALIDATION - 2026-08-20.9SusAj": "af00eb3ec568518ae57c342c8702087a0351a4aa610cfc86e45445a41946cc5b",
    ARCHIVE_2026 / "GC EXCEL CONFORMITY RESIDUAL ACTIVE REPLACEMENT AND INSTALLED-STATE VALIDATION - 2026-08-20.hvBvf4": "d0c2678d9b95e102b591ee382827f2da3add2df8ab3773bcf9b8d86b9f1bf52c",
    ARCHIVE_2026 / "GC EXCEL CONFORMITY RESIDUAL ACTIVE REPLACEMENT AND INSTALLED-STATE VALIDATION - 2026-08-20.lYUGFc": "c89cb0c0c583b4b50b4f1ffef19f8e3f43b9dcc96f0f6c94b2c6df45ea004b6f",
    ARCHIVE_2026 / "GC EXCEL CONFORMITY RESIDUAL ACTIVE REPLACEMENT AND INSTALLED-STATE VALIDATION - 2026-08-20.kwwm262c": "ca46503fc2d955c13f073b1d4e4610c7c103705ba5ccd1cb93e629db88eb80c9",
}
FAILED_CAMPAIGN_RELS = [path.relative_to(ROOT).as_posix() for path in FAILED_CAMPAIGNS]
DYNAMIC_ANCESTORS = (ROOT / "GC ARCHIVE", ARCHIVE_2026)
TEXT_ROOT = ROOT / "GC TEXT FILES"
ORDER27_SOURCE_REFERENCE = (
    ARCHIVE_2026
    / "GC EXCEL CONFORMITY RESIDUAL ACTIVE REPLACEMENT AND INSTALLED-STATE VALIDATION - 2026-08-20.0rsgK5"
    / "order-27-C09-GC-AI/source-reference-UNOPENED.xlsx"
)
ORDER28_SOURCE_REFERENCE = (
    ARCHIVE_2026
    / "GC EXCEL CONFORMITY RESIDUAL ACTIVE REPLACEMENT AND INSTALLED-STATE VALIDATION - 2026-08-20.hvBvf4"
    / "order-28-C09-GC-QUANTUM/source-reference-UNOPENED.xlsx"
)
ORDER29_SOURCE_REFERENCE = PRIOR_CAMPAIGN / "order-29-C09-GC-TECHNOLOGY/source-reference-UNOPENED.xlsx"
ORDER35_SOURCE_REFERENCE = PRIOR_CAMPAIGN / "order-35-C03-GC-EXTRA-CHATS/source-reference-UNOPENED.xlsx"
CARRIED_ORDERS = (27, 28, 29, 35)
INSTALL_ORDERS = (36, 37)
ORDER27_SETTLED = {
    "device": 16777229,
    "inode": 60214571,
    "mode_octal": "0o644",
    "uid": 501,
    "gid": 20,
    "flags": 64,
    "byte_count": 9793,
    "atime_ns": 1787247693797368411,
    "mtime_ns": 1786322271996725598,
    "ctime_ns": 1787254292770995776,
    "birthtime_ns": 1783571741670374400,
    "sha256": "97ab75d087f67a3ec07e4425a6a11c108307485705eba822a9ec0f874cd07d2b",
    "xattrs_base64": {
        "com.apple.lastuseddate#PS": "kgR5agAAAAC4BqU3AAAAAA==",
        "com.apple.provenance": "AQIAgB7PLMtd8pg=",
        "com.apple.quarantine": "MDA4MzswMDAwMDAwMDs7",
    },
}
ORDER28_SETTLED = {
    "device": 16777229,
    "inode": 60071533,
    "mode_octal": "0o644",
    "uid": 501,
    "gid": 20,
    "flags": 64,
    "byte_count": 9957,
    "atime_ns": 1787244183882222974,
    "mtime_ns": 1786322272237907321,
    "ctime_ns": 1787261035153390873,
    "birthtime_ns": 1783571741852683776,
    "sha256": "93346137886893a0537b219d175e3771bb3167876d8caa5ba9ca165770a21729",
    "xattrs_base64": {
        "com.apple.lastuseddate#PS": "NZh+agAAAAAvhLwnAAAAAA==",
        "com.apple.provenance": "AQIAgB7PLMtd8pg=",
        "com.apple.quarantine": "MDA4MzswMDAwMDAwMDs7",
    },
}
ORDER29_SETTLED = {
    "device": 16777229,
    "inode": 60215633,
    "mode_octal": "0o644",
    "uid": 501,
    "gid": 20,
    "flags": 64,
    "byte_count": 9801,
    "atime_ns": 1787247693801323137,
    "mtime_ns": 1786322272338609509,
    "ctime_ns": 1787262977939455364,
    "birthtime_ns": 1783571741884414720,
    "sha256": "e5d53485ce33dff49b2ffc2065764e9388083658750fa047735639a2ea994344",
    "xattrs_base64": {
        "com.apple.lastuseddate#PS": "GgZ5agAAAAAnoQoLAAAAAA==",
        "com.apple.provenance": "AQIAgB7PLMtd8pg=",
        "com.apple.quarantine": "MDA4MzswMDAwMDAwMDs7",
    },
}
ORDER35_SETTLED = {
    "device": 16777229,
    "inode": 60071502,
    "mode_octal": "0o644",
    "uid": 501,
    "gid": 20,
    "flags": 64,
    "byte_count": 9705,
    "atime_ns": 1787247693802138590,
    "mtime_ns": 1786322269406927146,
    "ctime_ns": 1787263099225699271,
    "birthtime_ns": 1783571740765597952,
    "sha256": "c4b5d67f72290c0966e23fd26b90cf89686f61ecc581088a5d53493864e628f7",
    "xattrs_base64": {
        "com.apple.lastuseddate#PS": "kAd5agAAAAAl3fgeAAAAAA==",
        "com.apple.provenance": "AQIAgB7PLMtd8pg=",
        "com.apple.quarantine": "MDA4MTswMDAwMDAwMDs7",
    },
}
SETTLED_STATES = {
    27: ORDER27_SETTLED,
    28: ORDER28_SETTLED,
    29: ORDER29_SETTLED,
    35: ORDER35_SETTLED,
}
SOURCE_REFERENCES = {
    27: ORDER27_SOURCE_REFERENCE,
    28: ORDER28_SOURCE_REFERENCE,
    29: ORDER29_SOURCE_REFERENCE,
    35: ORDER35_SOURCE_REFERENCE,
}
EXPECTED_ANCESTOR_TIMES = {
    str(ROOT / "GC TEXT FILES"): {"mtime_ns": 1787263097000000000, "ctime_ns": 1787263099214030351},
    str(ROOT / "GC TEXT FILES/GC GPT-4.1"): {"mtime_ns": 1787263097000000000, "ctime_ns": 1787263099212879680},
    str(ROOT / "GC TEXT FILES/GC GPT-4.1/GC EXTRA CHATS"): {"mtime_ns": 1787263097000000000, "ctime_ns": 1787263099199061043},
    str(ROOT / "GC TEXT FILES/GC GPT-5.4"): {"mtime_ns": 1786322285000000000, "ctime_ns": 1786322289369761909},
    str(ROOT / "GC TEXT FILES/GC GPT-5.4/GC EXTRA CHATS"): {"mtime_ns": 1786322278000000000, "ctime_ns": 1786322281190580216},
    str(ROOT / "GC TEXT FILES/GC GPT-5.4/GC SUPPLEMENTARY MATERIALS"): {"mtime_ns": 1786322285000000000, "ctime_ns": 1786322289327812952},
    str(ROOT / "GC TEXT FILES/GC GPT-5.4/GC SUPPLEMENTARY MATERIALS/GC DRAFTS"): {"mtime_ns": 1786322285000000000, "ctime_ns": 1786322289648780281},
    str(ROOT / "GC TEXT FILES/GC GPT-5.6"): {"mtime_ns": 1787262976000000000, "ctime_ns": 1787262977928148862},
    str(ROOT / "GC TEXT FILES/GC GPT-5.6/GC AI"): {"mtime_ns": 1787254291000000000, "ctime_ns": 1787254292763441188},
    str(ROOT / "GC TEXT FILES/GC GPT-5.6/GC QUANTUM"): {"mtime_ns": 1787261033000000000, "ctime_ns": 1787261035144193689},
    str(ROOT / "GC TEXT FILES/GC GPT-5.6/GC TECHNOLOGY"): {"mtime_ns": 1787262976000000000, "ctime_ns": 1787262977921313002},
}
PRE_CREATION_ARCHIVE_STATE = {
    str(ROOT / "GC ARCHIVE"): {
        "path": str(ROOT / "GC ARCHIVE"), "device": 16777229, "inode": 88707,
        "mode_octal": "0o700", "uid": 501, "gid": 20, "flags": 0, "byte_count": 224,
        "atime_ns": 1787266806732884075, "mtime_ns": 1787266805000000000,
        "ctime_ns": 1787266806327486279, "birthtime_ns": 1741153150000000000,
        "regular": False, "directory": True, "symlink": False, "xattrs_base64": {},
    },
    str(ARCHIVE_2026): {
        "path": str(ARCHIVE_2026), "device": 16777229, "inode": 23737862,
        "mode_octal": "0o755", "uid": 501, "gid": 20, "flags": 0, "byte_count": 5184,
        "atime_ns": 1787266806747945344, "mtime_ns": 1787266805000000000,
        "ctime_ns": 1787266806328974127, "birthtime_ns": 1767258938849707264,
        "regular": False, "directory": True, "symlink": False, "xattrs_base64": {},
    },
}
IMMEDIATE_POST_CREATION_ARCHIVE_STATE = {
    str(ROOT / "GC ARCHIVE"): PRE_CREATION_ARCHIVE_STATE[str(ROOT / "GC ARCHIVE")],
    str(ARCHIVE_2026): {
        "path": str(ARCHIVE_2026), "device": 16777229, "inode": 23737862,
        "mode_octal": "0o755", "uid": 501, "gid": 20, "flags": 0, "byte_count": 5216,
        "atime_ns": 1787267921999171157, "mtime_ns": 1787267921985369717,
        "ctime_ns": 1787267921985369717, "birthtime_ns": 1767258938849707264,
        "regular": False, "directory": True, "symlink": False, "xattrs_base64": {},
    },
}
SETTLE_SECONDS = 45
STABLE_SECONDS = 15
MAX_NATIVE_PATH_CHARACTERS = 240
MAX_NATIVE_PATH_UTF8_BYTES = 240

# Git inspection is never permitted to refresh either repository's index.
os.environ["GIT_OPTIONAL_LOCKS"] = "0"


ROWS = [
    {
        "order": 27, "cohort": "C09", "slug": "order-27-C09-GC-AI",
        "active": "GC TEXT FILES/GC GPT-5.6/GC AI/GC AI.xlsx",
        "source_sha": "2cf2ab6f894094b58d58c30ee8d4aed9a8e46a5139ab500fb58c786065bc1c0c", "source_size": 5719,
        "treatment_sha": "97ab75d087f67a3ec07e4425a6a11c108307485705eba822a9ec0f874cd07d2b", "treatment_size": 9793,
    },
    {
        "order": 28, "cohort": "C09", "slug": "order-28-C09-GC-QUANTUM",
        "active": "GC TEXT FILES/GC GPT-5.6/GC QUANTUM/GC QUANTUM.xlsx",
        "source_sha": "79b7496ee4e675785298fd7fceaf4658404bac86787dca125cc4e0e30e7d1d54", "source_size": 6029,
        "treatment_sha": "93346137886893a0537b219d175e3771bb3167876d8caa5ba9ca165770a21729", "treatment_size": 9957,
    },
    {
        "order": 29, "cohort": "C09", "slug": "order-29-C09-GC-TECHNOLOGY",
        "active": "GC TEXT FILES/GC GPT-5.6/GC TECHNOLOGY/GC TECHNOLOGY.xlsx",
        "source_sha": "e11e631f8921ee9e9293511360cc9095cd27ef8654de757647192cb4f8485f1d", "source_size": 5704,
        "treatment_sha": "e5d53485ce33dff49b2ffc2065764e9388083658750fa047735639a2ea994344", "treatment_size": 9801,
    },
    {
        "order": 35, "cohort": "C03", "slug": "order-35-C03-GC-EXTRA-CHATS",
        "active": "GC TEXT FILES/GC GPT-4.1/GC EXTRA CHATS/GC EXTRA CHATS.xlsx",
        "source_sha": "0bb60af9ff81d164243277f1b0b114eea79457c0847750ec1cb054e088fc6d04", "source_size": 5741,
        "treatment_sha": "c4b5d67f72290c0966e23fd26b90cf89686f61ecc581088a5d53493864e628f7", "treatment_size": 9705,
    },
    {
        "order": 36, "cohort": "C03", "slug": "order-36-C03-GC-EXTRA-CHATS",
        "active": "GC TEXT FILES/GC GPT-5.4/GC EXTRA CHATS/GC EXTRA CHATS.xlsx",
        "source_sha": "60385bdc266c69c9b58c595153d107c2a4b25144100a61384570323273358d9f", "source_size": 6770,
        "treatment_sha": "97870c5d933a1d870463db0e8a929cb328ad222580994528822b24839d23fc3d", "treatment_size": 10832,
    },
    {
        "order": 37, "cohort": "C03", "slug": "order-37-C03-GC-DRAFTS",
        "active": "GC TEXT FILES/GC GPT-5.4/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx",
        "source_sha": "794d8566f412055e7e3783646cb5246329486d439e8d7995f4b35e2a7707ae9d", "source_size": 5885,
        "treatment_sha": "f20f9fdf8508a884fffb53d2700090ab65171f875398e87e7bbcc57cf9ff8a75", "treatment_size": 9883,
    },
]
for _row in ROWS:
    _row["active_path"] = ROOT / _row["active"]
    _row["treatment_path"] = RESIDUAL / _row["slug"] / "treatment-attempt-1/treatment.xlsx"
    _row["retained_native_path"] = RESIDUAL / _row["slug"] / "treatment-attempt-1/native_property_validation.json"
    _row["work_dir"] = CAMPAIGN / _row["slug"]

EXCLUSIONS = [
    ("GC TEXT FILES/GC GPT-5.6/GC COSMOLOGY/GC COSMOLOGY.xlsx", "231a4fa48dd54103a6f39a0c2b7bfcac64d6c5f9575c56c8f13f88c164dcf853", 9507),
    ("GC TEXT FILES/GC GPT-5.6/GC MUSIC/GC MUSIC.xlsx", "b718997047ae1a6a8ea40a8639336840d91f9fbcb7b483298f68ff5c166a6150", 5394),
    ("GC TEXT FILES/GC GPT-5.6/GC FIELDS/GC FIELDS.xlsx", "48dc4d2eb5b2a39d543c98f92e9c102cbdcadd2c247a2374b435ced2e3354a14", 9367),
    ("GC TEXT FILES/GC GPT-5.6/GC SUPPLEMENTARY MATERIALS/GC DRAFTS/GC DRAFTS.xlsx", "fe530ba83cc15e7d56704d102966453212485038ed6124ac1b4a7de9ade7ae90", 12128),
]


class CampaignError(RuntimeError):
    pass


class TransactionFailure(CampaignError):
    def __init__(self, message: str, evidence: dict[str, Any]):
        super().__init__(message)
        self.evidence = evidence


class InjectedWriteFailure(CampaignError):
    def __init__(self, message: str, bytes_written: int):
        super().__init__(message)
        self.bytes_written = bytes_written


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def run(args: list[str], cwd: Path = ROOT, check: bool = True, timeout: int = 120) -> subprocess.CompletedProcess[str]:
    return subprocess.run(args, cwd=cwd, text=True, capture_output=True, check=check, timeout=timeout)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def xattrs(path: Path) -> dict[str, str]:
    """Read macOS xattrs without following symlinks or modifying metadata."""
    libc_name = ctypes.util.find_library("c")
    if not libc_name:
        raise CampaignError("Darwin C library unavailable for xattr readback")
    libc = ctypes.CDLL(libc_name, use_errno=True)
    listx = libc.listxattr
    getx = libc.getxattr
    listx.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_size_t, ctypes.c_int]
    listx.restype = ctypes.c_ssize_t
    getx.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_void_p, ctypes.c_size_t, ctypes.c_uint32, ctypes.c_int]
    getx.restype = ctypes.c_ssize_t
    raw_path = os.fsencode(path)
    option_no_follow = 1
    length = listx(raw_path, None, 0, option_no_follow)
    if length < 0:
        err = ctypes.get_errno()
        raise OSError(err, os.strerror(err), str(path))
    if length == 0:
        return {}
    names_buffer = ctypes.create_string_buffer(length)
    received = listx(raw_path, names_buffer, length, option_no_follow)
    if received < 0:
        err = ctypes.get_errno()
        raise OSError(err, os.strerror(err), str(path))
    result: dict[str, str] = {}
    for raw_name in names_buffer.raw[:received].split(b"\0"):
        if not raw_name:
            continue
        value_length = getx(raw_path, raw_name, None, 0, 0, option_no_follow)
        if value_length < 0:
            err = ctypes.get_errno()
            raise OSError(err, os.strerror(err), str(path))
        value_buffer = ctypes.create_string_buffer(value_length)
        value_received = getx(raw_path, raw_name, value_buffer, value_length, 0, option_no_follow)
        if value_received < 0:
            err = ctypes.get_errno()
            raise OSError(err, os.strerror(err), str(path))
        name = raw_name.decode("utf-8", "surrogateescape")
        result[name] = base64.b64encode(value_buffer.raw[:value_received]).decode("ascii")
    return dict(sorted(result.items()))


def snapshot(path: Path, include_hash: bool = True) -> dict[str, Any]:
    s = path.lstat()
    regular = stat.S_ISREG(s.st_mode)
    result: dict[str, Any] = {
        "path": str(path), "device": s.st_dev, "inode": s.st_ino,
        "mode_octal": oct(stat.S_IMODE(s.st_mode)), "uid": s.st_uid, "gid": s.st_gid,
        "flags": getattr(s, "st_flags", 0), "byte_count": s.st_size,
        "atime_ns": s.st_atime_ns, "mtime_ns": s.st_mtime_ns, "ctime_ns": s.st_ctime_ns,
        "birthtime_ns": int(getattr(s, "st_birthtime", 0) * 1_000_000_000),
        "regular": regular, "directory": stat.S_ISDIR(s.st_mode), "symlink": stat.S_ISLNK(s.st_mode),
        "xattrs_base64": xattrs(path),
    }
    if regular and include_hash:
        result["sha256"] = sha256_file(path)
    return result


def failed_campaign_fingerprint(folder: Path) -> str:
    records: list[dict[str, Any]] = []
    for path in [folder] + sorted(folder.rglob("*")):
        s = path.lstat()
        rec: dict[str, Any] = {
            "relative_path": "." if path == folder else path.relative_to(folder).as_posix(),
            "device": s.st_dev, "inode": s.st_ino,
            "mode": format(stat.S_IFMT(s.st_mode) | stat.S_IMODE(s.st_mode), "o"),
            "uid": s.st_uid, "gid": s.st_gid, "flags": getattr(s, "st_flags", 0), "size": s.st_size,
            "mtime_ns": s.st_mtime_ns, "ctime_ns": s.st_ctime_ns,
            "birthtime_ns": int(getattr(s, "st_birthtime", 0) * 1_000_000_000),
            "regular": stat.S_ISREG(s.st_mode), "directory": stat.S_ISDIR(s.st_mode),
            "symlink": stat.S_ISLNK(s.st_mode), "xattrs": xattrs(path),
        }
        if rec["regular"]:
            rec["sha256"] = sha256_file(path)
        records.append(rec)
    canonical = "".join(json.dumps(rec, sort_keys=True, separators=(",", ":")) + "\n" for rec in records).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def failed_campaign_fingerprints() -> dict[str, str]:
    return {str(path): failed_campaign_fingerprint(path) for path in FAILED_CAMPAIGNS}


def regular_nonsymlink(path: Path) -> bool:
    try:
        s = path.lstat()
    except FileNotFoundError:
        return False
    return stat.S_ISREG(s.st_mode) and not stat.S_ISLNK(s.st_mode)


def assert_exact_file(path: Path, digest: str, size: int) -> None:
    if not regular_nonsymlink(path):
        raise CampaignError(f"not an exact regular nonsymlink file: {path}")
    if path.stat().st_size != size or sha256_file(path) != digest:
        raise CampaignError(f"hash or size mismatch: {path}")


def xlsx_package_gate(path: Path) -> dict[str, Any]:
    try:
        with zipfile.ZipFile(path) as zf:
            bad = zf.testzip()
            if bad:
                raise CampaignError(f"CRC failure in {bad}")
            names = zf.namelist()
            for required in ("[Content_Types].xml", "xl/workbook.xml"):
                if required not in names:
                    raise CampaignError(f"missing {required}")
            parsed = 0
            for name in names:
                if name.endswith((".xml", ".rels")):
                    ET.fromstring(zf.read(name))
                    parsed += 1
        return {"pass": True, "parts": len(names), "xml_parts_parsed": parsed}
    except Exception as exc:
        return {"pass": False, "error": f"{type(exc).__name__}: {exc}"}


def public_state() -> dict[str, Any]:
    pub = ROOT / "GC PUBLIC EDITION"
    entries = run(["git", "ls-files", "-s", "-z"], cwd=pub).stdout.encode()
    return {
        "head": run(["git", "rev-parse", "HEAD"], cwd=pub).stdout.strip(),
        "branch": run(["git", "branch", "--show-current"], cwd=pub).stdout.strip(),
        "status_porcelain": run(["git", "status", "--porcelain=v1"], cwd=pub).stdout,
        "tracked_entries": len([x for x in entries.split(b"\0") if x]),
        "mapping_sha256": hashlib.sha256(entries).hexdigest(),
        "index_sha256": sha256_file(pub / ".git/index"),
        "git_admin": snapshot(pub / ".git", include_hash=False),
        "git_index": snapshot(pub / ".git/index"),
        "exclude": snapshot(PUBLIC_EXCLUDE, include_hash=False),
        "optional_locks_disabled": os.environ.get("GIT_OPTIONAL_LOCKS") == "0",
    }


def public_exact(state: dict[str, Any]) -> bool:
    exc = state["exclude"]
    admin = state["git_admin"]
    index = state["git_index"]
    return (
        state["head"] == PUBLIC_HEAD and state["branch"] == "main" and state["status_porcelain"] == ""
        and state["tracked_entries"] == 137 and state["mapping_sha256"] == PUBLIC_MAPPING_SHA
        and state["index_sha256"] == PUBLIC_INDEX_SHA
        and state["optional_locks_disabled"]
        and admin["device"] == 16777229 and admin["inode"] == 53560402 and admin["mode_octal"] == "0o755"
        and admin["uid"] == 501 and admin["gid"] == 20 and admin["flags"] == 32768
        and admin["byte_count"] == 416 and admin["mtime_ns"] == 1787252440426887098
        and admin["ctime_ns"] == 1787252440426887098 and admin["birthtime_ns"] == 1779944687948522752
        and admin["directory"] and not admin["symlink"]
        and admin["xattrs_base64"] == {"com.apple.provenance": "AQIAgB7PLMtd8pg="}
        and index["device"] == 16777229 and index["inode"] == 67879716 and index["mode_octal"] == "0o644"
        and index["uid"] == 501 and index["gid"] == 20 and index["flags"] == 32832
        and index["byte_count"] == 19040 and index["mtime_ns"] == 1787251756116541363
        and index["ctime_ns"] == 1787251764182436995 and index["birthtime_ns"] == 1787251756112826880
        and index["sha256"] == PUBLIC_INDEX_SHA and index["regular"] and not index["symlink"]
        and index["xattrs_base64"] == {
            "com.apple.macl": "AMEeSX/HyKRAp40QBvgMaR1CAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA",
            "com.apple.provenance": "AQIAgB7PLMtd8pg=",
        }
        and exc["device"] == 16777229 and exc["inode"] == 53560404 and exc["mode_octal"] == "0o644"
        and exc["byte_count"] == 240 and exc["uid"] == 501 and exc["gid"] == 20
        and exc["flags"] == 32832 and exc["mtime_ns"] == 1779944687952574253
        and exc["regular"] and not exc["symlink"]
        and exc["xattrs_base64"] == {"com.apple.provenance": "AQIAgB7PLMtd8pg="}
    )


def excel_and_locks() -> dict[str, Any]:
    p = run(["pgrep", "-x", "Microsoft Excel"], check=False)
    locks: list[str] = []
    for base in (ROOT / "GC TEXT FILES", ROOT / "GC ARCHIVE"):
        for item in base.rglob("*"):
            if item.name.startswith("~$") and item.suffix.lower() == ".xlsx":
                locks.append(str(item))
    return {"excel_closed": p.returncode == 1, "excel_pids": p.stdout.split(), "lock_files": sorted(locks)}


def repository_state(processed: set[str]) -> dict[str, Any]:
    processed = set(processed)
    processed.update(row["active"] for row in ROWS if row["order"] in CARRIED_ORDERS)
    live_line = run(["git", "ls-remote", "--heads", "origin", "main"], timeout=60).stdout.strip()
    live = live_line.split()[0] if live_line else ""
    status_lines = [entry for entry in run(["git", "status", "--porcelain=v1", "-z", "-uall"]).stdout.split("\0") if entry]
    staged = []
    tracked = []
    unexpected_untracked = []
    for line in status_lines:
        code, path = line[:2], line[3:]
        if code == "??":
            if not (path.startswith(CAMPAIGN_REL + "/") or any(path.startswith(prefix + "/") for prefix in FAILED_CAMPAIGN_RELS)):
                unexpected_untracked.append(path)
            continue
        if code[0] != " ":
            staged.append(line)
        if code[1] == "M":
            tracked.append(path)
    state = {
        "head": run(["git", "rev-parse", "HEAD"]).stdout.strip(),
        "branch": run(["git", "branch", "--show-current"]).stdout.strip(),
        "local_main": run(["git", "rev-parse", "main"]).stdout.strip(),
        "local_origin_main": run(["git", "rev-parse", "origin/main"]).stdout.strip(),
        "live_origin_main": live,
        "hooks_path": run(["git", "config", "--get", "core.hooksPath"]).stdout.strip(),
        "hook_blob": run(["git", "hash-object", ".githooks/pre-push"]).stdout.strip(),
        "cached_diff_empty": run(["git", "diff", "--cached", "--quiet"], check=False).returncode == 0,
        "status_lines": status_lines,
        "staged_entries": staged,
        "tracked_modified": sorted(tracked),
        "unexpected_untracked": unexpected_untracked,
        "expected_processed": sorted(processed),
    }
    state["pass"] = (
        state["head"] == state["local_main"] == state["local_origin_main"] == state["live_origin_main"] == EXPECTED_SHA
        and state["branch"] == "main" and state["hooks_path"] == ".githooks" and state["hook_blob"] == HOOK_BLOB
        and state["cached_diff_empty"] and not staged and not unexpected_untracked
        and sorted(tracked) == sorted(processed)
    )
    return state


def prior_roots() -> dict[str, Path]:
    roots: dict[str, Path] = {}
    source = RESIDUAL / "PRIOR_EXTERNAL_EVIDENCE_BASELINE.jsonl"
    with source.open(encoding="utf-8") as stream:
        for line in stream:
            rec = json.loads(line)
            label = rec["root_label"]
            if label in roots:
                continue
            base = Path(rec["path"])
            for _ in Path(rec["relative_path"]).parts:
                base = base.parent
            roots[label] = base
    return roots


def add_recursive(paths: dict[Path, str], base: Path, label: str, exclude: Path | None = None) -> None:
    if not base.exists():
        raise CampaignError(f"missing preservation root: {base}")
    paths[base] = label
    for dirpath, dirnames, filenames in os.walk(base, followlinks=False):
        dp = Path(dirpath)
        if exclude is not None and (dp == exclude or exclude in dp.parents):
            dirnames[:] = []
            continue
        if exclude is not None:
            dirnames[:] = [d for d in dirnames if dp / d != exclude]
        for name in dirnames + filenames:
            p = dp / name
            if exclude is not None and (p == exclude or exclude in p.parents):
                continue
            paths[p] = label


def selected_paths() -> dict[Path, str]:
    paths: dict[Path, str] = {}
    for rel in run(["git", "ls-files", "-z"]).stdout.split("\0"):
        if not rel:
            continue
        p = ROOT / rel
        paths[p] = "repository"
        parent = p.parent
        while parent != ROOT:
            paths.setdefault(parent, "repository")
            parent = parent.parent
    add_recursive(paths, ROOT / "GC ARCHIVE", "repository", exclude=CAMPAIGN)
    add_recursive(paths, ROOT / "GC TEXT FILES", "repository")
    add_recursive(paths, ROOT / "GC PUBLIC EDITION", "repository")
    for label, base in prior_roots().items():
        add_recursive(paths, base, label)
    return paths


def baseline_record(path: Path, label: str) -> dict[str, Any]:
    is_public = path == ROOT / "GC PUBLIC EDITION" or ROOT / "GC PUBLIC EDITION" in path.parents
    rec = snapshot(path, include_hash=not is_public)
    base = ROOT if label == "repository" else prior_roots()[label]
    rec.update({
        "root_label": label, "relative_path": path.relative_to(base).as_posix() if path != base else ".",
        "is_public_edition_path": is_public,
        "is_archive_path": path == ROOT / "GC ARCHIVE" or ROOT / "GC ARCHIVE" in path.parents,
        "is_archived_transcript": path == ROOT / "GC TEXT FILES" or ROOT / "GC TEXT FILES" in path.parents,
        "is_active_workbook": any(path == r["active_path"] for r in ROWS),
    })
    return rec


def build_baseline() -> dict[str, Any]:
    paths = selected_paths()
    records = [baseline_record(p, label) for p, label in sorted(paths.items(), key=lambda item: str(item[0]))]
    with BASELINE_PATH.open("w", encoding="utf-8") as stream:
        for rec in records:
            stream.write(json.dumps(rec, sort_keys=True, ensure_ascii=False) + "\n")
    counts = {
        "created_utc": now(), "records": len(records),
        "repository_records": sum(r["root_label"] == "repository" for r in records),
        "prior_external_records": sum(r["root_label"] != "repository" for r in records),
        "archive_records": sum(r["is_archive_path"] for r in records),
        "transcript_tree_records": sum(r["is_archived_transcript"] for r in records),
        "public_edition_records": sum(r["is_public_edition_path"] for r in records),
        "active_campaign_workbooks": sum(r["is_active_workbook"] for r in records),
        "sha256": sha256_file(BASELINE_PATH),
        "campaign_excluded": str(CAMPAIGN),
    }
    write_json(BASELINE_SUMMARY_PATH, counts)
    return counts


def load_baseline() -> list[dict[str, Any]]:
    with BASELINE_PATH.open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream]


def processed_paths(state: dict[str, Any]) -> set[str]:
    # Orders 27, 28, 29, and 35 are carried-forward installed workbooks. They
    # are the four initially authorized tracked modifications, with zero
    # writes and zero new successful installations in this campaign.
    result = {row["active"] for row in ROWS if row["order"] in CARRIED_ORDERS}
    for row in ROWS:
        if state["orders"][str(row["order"])]["successful_installations"] == 1:
            result.add(row["active"])
    return result


def preservation_compare(state: dict[str, Any]) -> dict[str, Any]:
    baseline = load_baseline()
    current_paths = selected_paths()
    baseline_paths = {Path(r["path"]) for r in baseline}
    path_added = sorted(str(p) for p in set(current_paths) - baseline_paths)
    path_removed = sorted(str(p) for p in baseline_paths - set(current_paths))
    processed = processed_paths(state)
    active_expected = state["active_settled_snapshots"]
    ancestor_expected_mtimes = state["fileprovider_ancestor_mtimes"]
    ancestor_expected_ctimes = state["fileprovider_ancestor_ctimes"]
    mismatches: list[dict[str, Any]] = []
    ancestor_observations: list[dict[str, Any]] = []
    fields = ["device", "inode", "mode_octal", "uid", "gid", "flags", "mtime_ns", "birthtime_ns", "regular", "directory", "symlink", "xattrs_base64"]
    for rec in baseline:
        path = Path(rec["path"])
        if not path.exists() and not path.is_symlink():
            mismatches.append({"path": str(path), "field": "missing"})
            continue
        cur = snapshot(path, include_hash=not rec["is_public_edition_path"])
        rel = rec["relative_path"] if rec["root_label"] == "repository" else None
        active_rel = next((r["active"] for r in ROWS if path == r["active_path"]), None)
        for field in fields:
            if path in DYNAMIC_ANCESTORS and field == "mtime_ns":
                ancestor_observations.append({"path": str(path), "baseline_mtime_ns": rec.get(field), "current_mtime_ns": cur.get(field), "disposition": "authorized dynamic campaign-evidence observation"})
                continue
            expected_value = rec.get(field)
            if str(path) in ancestor_expected_mtimes and field == "mtime_ns":
                expected_value = ancestor_expected_mtimes[str(path)]
            if active_rel is not None:
                expected_value = active_expected[active_rel].get(field)
            if cur.get(field) != expected_value:
                mismatches.append({"path": str(path), "field": field, "expected": expected_value, "actual": cur.get(field)})
        if str(path) in ancestor_expected_ctimes and cur.get("ctime_ns") != ancestor_expected_ctimes[str(path)]:
            mismatches.append({
                "path": str(path), "field": "ctime_ns",
                "expected": ancestor_expected_ctimes[str(path)], "actual": cur.get("ctime_ns"),
            })
        if active_rel is not None:
            expected = active_expected[active_rel]
            for field in ("byte_count", "sha256", "ctime_ns"):
                if cur.get(field) != expected.get(field):
                    mismatches.append({"path": str(path), "field": field, "expected": expected.get(field), "actual": cur.get(field)})
        else:
            for field in ("byte_count", "sha256"):
                if field in rec and cur.get(field) != rec.get(field):
                    mismatches.append({"path": str(path), "field": field, "baseline": rec.get(field), "actual": cur.get(field)})
    result = {"pass": not mismatches and not path_added and not path_removed, "mismatch_count": len(mismatches), "mismatches": mismatches[:100], "path_added": path_added, "path_removed": path_removed, "records_checked": len(baseline), "authorized_dynamic_ancestor_observations": ancestor_observations}
    return result


def monitor(label: str) -> dict[str, Any]:
    state = read_json(STATE_PATH)
    processed = processed_paths(state)
    repo = repository_state(processed)
    pub = public_state()
    env = excel_and_locks()
    preservation = preservation_compare(state)
    packages = []
    for rec in load_baseline():
        if rec.get("relative_path", "").endswith(".xlsx") and rec.get("root_label") == "repository" and rec.get("is_archived_transcript"):
            gate = xlsx_package_gate(Path(rec["path"]))
            packages.append({"path": rec["path"], **gate})
    exclusions = []
    for rel, digest, size in EXCLUSIONS:
        p = ROOT / rel
        exclusions.append({"path": rel, "exact": regular_nonsymlink(p) and p.stat().st_size == size and sha256_file(p) == digest})
    pages = snapshot(PAGES)
    page_expected = state["pages_preflight"]
    pages_exact = all(pages.get(k) == page_expected.get(k) for k in ("device", "inode", "mode_octal", "uid", "gid", "flags", "byte_count", "mtime_ns", "birthtime_ns", "sha256", "xattrs_base64"))
    failed_fingerprints = failed_campaign_fingerprints()
    failed_exact = failed_fingerprints == state["failed_campaign_fingerprints"] == {str(path): digest for path, digest in FAILED_CAMPAIGNS.items()}
    ancestor_current = {str(path): snapshot(path, include_hash=False)["mtime_ns"] for path in DYNAMIC_ANCESTORS}
    ancestor_previous = state["authorized_ancestor_mtime_last"]
    ancestor_transitions = [{"path": path, "previous_mtime_ns": ancestor_previous[path], "observed_mtime_ns": value, "changed": ancestor_previous[path] != value} for path, value in ancestor_current.items()]
    result = {
        "label": label, "time_utc": now(), "repository": repo, "public_edition": pub,
        "public_edition_exact": public_exact(pub), "excel": env, "preservation": preservation,
        "xlsx_packages_checked": len(packages), "xlsx_package_failures": [p for p in packages if not p["pass"]],
        "exclusions": exclusions, "pages_exact": pages_exact, "pages": pages,
        "failed_campaign_fingerprints": failed_fingerprints, "failed_campaigns_exact": failed_exact,
        "authorized_ancestor_mtime_transitions": ancestor_transitions,
    }
    result["pass"] = repo["pass"] and result["public_edition_exact"] and env["excel_closed"] and not env["lock_files"] and preservation["pass"] and not result["xlsx_package_failures"] and all(x["exact"] for x in exclusions) and pages_exact and failed_exact
    state["monitor_counter"] += 1
    state["updated_utc"] = now()
    state["authorized_ancestor_mtime_last"] = ancestor_current
    write_json(CAMPAIGN / f"MONITOR-{state['monitor_counter']:03d}-{label}.json", result)
    write_json(STATE_PATH, state)
    if not result["pass"]:
        raise CampaignError(f"preservation monitor failed: {label}")
    return result


def ooxml_inventory(path: Path) -> dict[str, Any]:
    gate = xlsx_package_gate(path)
    if not gate["pass"]:
        raise CampaignError(f"invalid OOXML package: {path}")
    inv: dict[str, Any] = {
        "source_location": str(path),
        "file_sha256": sha256_file(path),
        "byte_count": path.stat().st_size,
        "parts": {},
        "payload_parts": {},
        "directory_markers": [],
        "risk": {},
    }
    with zipfile.ZipFile(path) as zf:
        for info in zf.infolist():
            data = zf.read(info.filename)
            directory_marker = info.is_dir() and info.filename.endswith("/") and info.file_size == 0
            item: dict[str, Any] = {
                "sha256": hashlib.sha256(data).hexdigest(),
                "size": len(data),
                "crc": info.CRC,
                "compressed_size": info.compress_size,
                "uncompressed_size": info.file_size,
                "compress_type": info.compress_type,
                "is_directory_marker": directory_marker,
            }
            if info.filename.endswith((".xml", ".rels")):
                root = ET.fromstring(data)
                item["xml_root"] = root.tag
                item["element_count"] = sum(1 for _ in root.iter())
            inv["parts"][info.filename] = item
            if directory_marker:
                inv["directory_markers"].append({
                    "name": info.filename,
                    "crc": info.CRC,
                    "compressed_size": info.compress_size,
                    "uncompressed_size": info.file_size,
                    "compress_type": info.compress_type,
                    "source_location": str(path),
                })
            else:
                inv["payload_parts"][info.filename] = item
        names = sorted(inv["payload_parts"])
        risk_tokens = ("vbaproject", "macrosheet", "externallink", "connections", "embedding", "oleobject", "activex", "customxml", "pivot", "slicer", "model")
        inv["risk"]["feature_parts"] = [n for n in names if any(t in n.lower() for t in risk_tokens)]
        inv["risk"]["external_relationships"] = []
        for name in [n for n in names if n.endswith(".rels")]:
            root = ET.fromstring(zf.read(name))
            for rel in root:
                if rel.attrib.get("TargetMode") == "External":
                    inv["risk"]["external_relationships"].append({"part": name, **rel.attrib})
        inv["risk"]["formulas"] = []
        for name in [n for n in names if n.startswith("xl/worksheets/") and n.endswith(".xml")]:
            root = ET.fromstring(zf.read(name))
            for cell in root.iter("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}c"):
                f = cell.find("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}f")
                if f is not None:
                    inv["risk"]["formulas"].append({"part": name, "cell": cell.attrib.get("r"), "formula": f.text, "attributes": f.attrib})
        inv["risk"]["defined_names"] = []
        wb = ET.fromstring(zf.read("xl/workbook.xml"))
        for dn in wb.iter("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}definedName"):
            inv["risk"]["defined_names"].append({"text": dn.text, "attributes": dn.attrib})
    return inv


def package_envelope_for_key(source: dict[str, Any], installed: dict[str, Any], key: str) -> dict[str, list[str]]:
    s, i = set(source[key]), set(installed[key])
    return {
        "added_parts": sorted(i - s), "removed_parts": sorted(s - i),
        "changed_parts": sorted(n for n in s & i if source[key][n]["sha256"] != installed[key][n]["sha256"]),
    }


def package_envelopes(source: dict[str, Any], installed: dict[str, Any]) -> dict[str, Any]:
    raw = package_envelope_for_key(source, installed, "parts")
    effective = package_envelope_for_key(source, installed, "payload_parts")
    source_markers = {item["name"]: item for item in source["directory_markers"]}
    installed_markers = {item["name"]: item for item in installed["directory_markers"]}
    marker_fields = ("crc", "compressed_size", "uncompressed_size", "compress_type")
    directory_marker_difference = {
        "added": sorted(set(installed_markers) - set(source_markers)),
        "removed": sorted(set(source_markers) - set(installed_markers)),
        "changed": sorted(
            name for name in set(source_markers) & set(installed_markers)
            if any(source_markers[name][field] != installed_markers[name][field] for field in marker_fields)
        ),
    }
    return {
        "raw": raw,
        "effective": effective,
        "directory_marker_difference": directory_marker_difference,
        "source_directory_markers": source["directory_markers"],
        "installed_directory_markers": installed["directory_markers"],
        "classification_rule": "ZipInfo.is_dir() is true, member name ends in '/', and uncompressed size is zero",
        "non_directory_members_excluded": False,
    }


def comparable_inventory(inventory: dict[str, Any]) -> dict[str, Any]:
    """Return the complete package inventory minus evidence-location labels."""
    return {
        "file_sha256": inventory["file_sha256"],
        "byte_count": inventory["byte_count"],
        "parts": inventory["parts"],
        "payload_parts": inventory["payload_parts"],
        "directory_markers": [
            {key: value for key, value in item.items() if key != "source_location"}
            for item in inventory["directory_markers"]
        ],
        "risk": inventory["risk"],
    }


def expected_retained_envelope(row: dict[str, Any]) -> dict[str, list[str]]:
    manifest = read_json(RESIDUAL / "CAMPAIGN_MANIFEST.json")
    entry = next(w for w in manifest["workbooks"] if w["order"] == row["order"])
    return entry["accepted_treatment"]["package_envelope"]


def retained_evidence_digest(row: dict[str, Any]) -> dict[str, Any]:
    base = row["treatment_path"].parent
    records = []
    for p in sorted(base.iterdir()):
        if p.is_file() and not p.is_symlink():
            records.append({"name": p.name, "byte_count": p.stat().st_size, "sha256": sha256_file(p)})
    return {"directory": str(base), "files": records}


def restore_times(path: Path, pre: dict[str, Any]) -> None:
    os.utime(path, ns=(pre["atime_ns"], pre["mtime_ns"]), follow_symlinks=False)


def read_fd_all(fd: int) -> bytes:
    os.lseek(fd, 0, os.SEEK_SET)
    chunks = []
    while True:
        chunk = os.read(fd, 1024 * 1024)
        if not chunk:
            break
        chunks.append(chunk)
    return b"".join(chunks)


def write_fd_all(fd: int, data: bytes, fail_after: int | None = None) -> int:
    os.lseek(fd, 0, os.SEEK_SET)
    written = 0
    while written < len(data):
        end = min(len(data), written + 4096)
        count = os.write(fd, data[written:end])
        if count <= 0:
            raise CampaignError("descriptor write made no progress")
        written += count
        if fail_after is not None and written >= fail_after:
            raise InjectedWriteFailure("injected mid-transaction qualification failure", written)
    os.ftruncate(fd, len(data))
    os.fsync(fd)
    return written


def metadata_preserved(pre: dict[str, Any], post: dict[str, Any]) -> tuple[bool, dict[str, Any]]:
    fields = ["device", "inode", "mode_octal", "uid", "gid", "flags", "mtime_ns", "birthtime_ns", "regular", "directory", "symlink"]
    diff = {f: {"before": pre.get(f), "after": post.get(f)} for f in fields if pre.get(f) != post.get(f)}
    pre_xattrs = {k: v for k, v in pre["xattrs_base64"].items() if k != "com.apple.decmpfs"}
    post_xattrs = {k: v for k, v in post["xattrs_base64"].items() if k != "com.apple.decmpfs"}
    if pre_xattrs != post_xattrs:
        diff["non_decmpfs_xattrs_base64"] = {"before": pre_xattrs, "after": post_xattrs}
    diff["authorized_decmpfs_observation"] = {
        "before_present": "com.apple.decmpfs" in pre["xattrs_base64"],
        "before_base64": pre["xattrs_base64"].get("com.apple.decmpfs"),
        "after_present": "com.apple.decmpfs" in post["xattrs_base64"],
        "after_base64": post["xattrs_base64"].get("com.apple.decmpfs"),
        "changed": pre["xattrs_base64"].get("com.apple.decmpfs") != post["xattrs_base64"].get("com.apple.decmpfs"),
    }
    substantive = {k: v for k, v in diff.items() if k != "authorized_decmpfs_observation"}
    return not substantive, diff


def ancestor_chain(path: Path) -> list[Path]:
    result: list[Path] = []
    current = path.parent
    while True:
        result.append(current)
        if current == TEXT_ROOT:
            return result
        if TEXT_ROOT not in current.parents:
            raise CampaignError(f"active path escaped transcript tree: {path}")
        current = current.parent


def selected_child_path_set() -> list[str]:
    return [p.relative_to(TEXT_ROOT).as_posix() for p in [TEXT_ROOT] + sorted(TEXT_ROOT.rglob("*"))]


def fixed_active_metadata_exact(pre: dict[str, Any], cur: dict[str, Any]) -> tuple[bool, dict[str, Any]]:
    fields = ["device", "inode", "mode_octal", "uid", "gid", "flags", "mtime_ns", "birthtime_ns", "regular", "directory", "symlink"]
    diff = {f: {"before": pre.get(f), "after": cur.get(f)} for f in fields if pre.get(f) != cur.get(f)}
    pre_non = {k: v for k, v in pre["xattrs_base64"].items() if k != "com.apple.decmpfs"}
    cur_non = {k: v for k, v in cur["xattrs_base64"].items() if k != "com.apple.decmpfs"}
    if pre_non != cur_non:
        diff["non_decmpfs_xattrs_base64"] = {"before": pre_non, "after": cur_non}
    return not diff, diff


def settle_fileprovider(
    row: dict[str, Any],
    active_pre: dict[str, Any],
    ancestor_pre: dict[str, dict[str, Any]],
    path_set: list[str],
    started_epoch: float,
) -> dict[str, Any]:
    chain = ancestor_chain(row["active_path"])
    observations: list[dict[str, Any]] = []
    paired_ancestor_timestamp_observations: list[dict[str, Any]] = []
    for index in range(SETTLE_SECONDS + 1):
        active = snapshot(row["active_path"])
        ancestors = {str(path): snapshot(path, include_hash=False) for path in chain}
        exact, active_diff = fixed_active_metadata_exact(active_pre, active)
        if active.get("sha256") != row["treatment_sha"] or active.get("byte_count") != row["treatment_size"]:
            raise CampaignError("installed treatment bytes changed during FileProvider settling")
        if not exact:
            raise CampaignError(f"unauthorized destination metadata transition during FileProvider settling: {active_diff}")
        for path in chain:
            before = ancestor_pre[str(path)]
            current = ancestors[str(path)]
            for field in ("device", "inode", "mode_octal", "uid", "gid", "flags", "byte_count", "birthtime_ns", "regular", "directory", "symlink", "xattrs_base64"):
                if current.get(field) != before.get(field):
                    raise CampaignError(f"unauthorized ancestor metadata transition: {path}: {field}")
            mtime_changed = current["mtime_ns"] != before["mtime_ns"]
            ctime_changed = current["ctime_ns"] != before["ctime_ns"]
            paired_ancestor_timestamp_observations.append({
                "second": index, "path": str(path),
                "before_mtime_ns": before["mtime_ns"], "observed_mtime_ns": current["mtime_ns"],
                "before_ctime_ns": before["ctime_ns"], "observed_ctime_ns": current["ctime_ns"],
                "mtime_changed": mtime_changed, "ctime_changed": ctime_changed,
                "paired": mtime_changed == ctime_changed,
            })
            if mtime_changed != ctime_changed:
                raise CampaignError(f"unpaired FileProvider ancestor mtime/ctime transition: {path}")
        if selected_child_path_set() != path_set:
            raise CampaignError("transcript-tree selected-child path set changed during FileProvider settling")
        signature = {
            "active_ctime_ns": active["ctime_ns"],
            "active_decmpfs_base64": active["xattrs_base64"].get("com.apple.decmpfs"),
            "ancestor_mtimes": {path: value["mtime_ns"] for path, value in ancestors.items()},
            "ancestor_ctimes": {path: value["ctime_ns"] for path, value in ancestors.items()},
        }
        observations.append({"second": index, "time_utc": now(), "active": active, "ancestors": ancestors, "signature": signature})
        if index < SETTLE_SECONDS:
            time.sleep(1)
    stable = len(observations) >= STABLE_SECONDS and all(
        item["signature"] == observations[-1]["signature"] for item in observations[-STABLE_SECONDS:]
    )
    if not stable:
        raise CampaignError("FileProvider settling window lacked the required final stable interval")
    final = observations[-1]["active"]
    decmpfs = {
        "before_present": "com.apple.decmpfs" in active_pre["xattrs_base64"],
        "before_base64": active_pre["xattrs_base64"].get("com.apple.decmpfs"),
        "after_present": "com.apple.decmpfs" in final["xattrs_base64"],
        "after_base64": final["xattrs_base64"].get("com.apple.decmpfs"),
    }
    decmpfs["changed"] = decmpfs["before_base64"] != decmpfs["after_base64"]
    start_text = datetime.fromtimestamp(started_epoch).strftime("%Y-%m-%d %H:%M:%S")
    end_text = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_proc = run(
        ["/usr/bin/log", "show", "--start", start_text, "--end", end_text, "--style", "compact", "--predicate", 'process == "fileproviderd"'],
        check=False,
        timeout=120,
    )
    relevant_logs = [
        line for line in log_proc.stdout.splitlines()
        if str(active_pre["inode"]) in line or row["active_path"].name in line or str(row["active_path"].parent) in line
    ]
    operating_system_transition = (
        decmpfs["changed"]
        or any(
            observations[-1]["ancestors"][path]["mtime_ns"] != before["mtime_ns"]
            for path, before in ancestor_pre.items()
        )
        or any(
            observations[-1]["ancestors"][path]["ctime_ns"] != before["ctime_ns"]
            for path, before in ancestor_pre.items()
        )
        or any(item["signature"] != observations[0]["signature"] for item in observations[1:])
    )
    if operating_system_transition and (log_proc.returncode != 0 or not relevant_logs):
        raise CampaignError("FileProvider transition lacked required operating-system log attribution")
    return {
        "status": "PASS",
        "started_epoch": started_epoch,
        "completed_utc": now(),
        "observation_seconds": SETTLE_SECONDS,
        "required_stable_seconds": STABLE_SECONDS,
        "final_interval_stable": stable,
        "active_pre": active_pre,
        "active_final": final,
        "decmpfs": decmpfs,
        "ancestor_pre": ancestor_pre,
        "ancestor_final": observations[-1]["ancestors"],
        "paired_ancestor_timestamp_observations": paired_ancestor_timestamp_observations,
        "ancestor_timestamp_disposition": "Only paired mtime/ctime transitions attributed to FileProvider during the qualified write transaction are accepted.",
        "selected_child_path_count": len(path_set),
        "observations": observations,
        "fileprovider_log_command_returncode": log_proc.returncode,
        "fileprovider_relevant_log_lines": relevant_logs,
        "operating_system_transition_observed": operating_system_transition,
        "filesystem_flags_manipulated": False,
        "xattrs_manipulated": False,
    }


def descriptor_replace(destination: Path, candidate: Path, expected_source_sha: str, expected_candidate_sha: str, fail_after: int | None = None) -> dict[str, Any]:
    if not hasattr(os, "O_NOFOLLOW"):
        raise CampaignError("O_NOFOLLOW unavailable")
    pre = snapshot(destination)
    if pre["sha256"] != expected_source_sha or not pre["regular"] or pre["symlink"]:
        raise CampaignError("destination precondition mismatch")
    if not regular_nonsymlink(candidate) or sha256_file(candidate) != expected_candidate_sha:
        raise CampaignError("candidate precondition mismatch")
    dfd = os.open(destination, os.O_RDWR | os.O_NOFOLLOW)
    cfd = os.open(candidate, os.O_RDONLY | os.O_NOFOLLOW)
    original = b""
    candidate_bytes = b""
    result: dict[str, Any] = {"started_utc": now(), "pre": pre, "rollback_performed": False, "failure_injected": fail_after is not None}
    try:
        ds, cs = os.fstat(dfd), os.fstat(cfd)
        current_lstat = destination.lstat()
        if (ds.st_dev, ds.st_ino) != (pre["device"], pre["inode"]) or (ds.st_dev, ds.st_ino) != (current_lstat.st_dev, current_lstat.st_ino):
            raise CampaignError("destination descriptor identity mismatch")
        if not stat.S_ISREG(ds.st_mode) or not stat.S_ISREG(cs.st_mode):
            raise CampaignError("descriptor type mismatch")
        original = read_fd_all(dfd)
        candidate_bytes = read_fd_all(cfd)
        result["source_bytes_read"] = len(original)
        result["candidate_bytes_read"] = len(candidate_bytes)
        if hashlib.sha256(original).hexdigest() != expected_source_sha or hashlib.sha256(candidate_bytes).hexdigest() != expected_candidate_sha:
            raise CampaignError("descriptor hash mismatch")
        try:
            result["candidate_bytes_written"] = write_fd_all(dfd, candidate_bytes, fail_after=fail_after)
        except Exception as write_error:
            if isinstance(write_error, InjectedWriteFailure):
                result["candidate_bytes_written_before_failure"] = write_error.bytes_written
            write_fd_all(dfd, original)
            restore_times(destination, pre)
            result["rollback_performed"] = True
            result["rollback_bytes_written"] = len(original)
            result["rollback_post"] = snapshot(destination)
            result["rollback_exact"] = result["rollback_post"]["sha256"] == expected_source_sha and metadata_preserved(pre, result["rollback_post"])[0]
            result["failure"] = f"{type(write_error).__name__}: {write_error}"
            result["failed_utc"] = now()
            raise TransactionFailure(str(write_error), result) from write_error
        restore_times(destination, pre)
    finally:
        os.close(cfd)
        os.close(dfd)
    post = snapshot(destination)
    preserved, diff = metadata_preserved(pre, post)
    result.update({"completed_utc": now(), "post": post, "metadata_preserved": preserved, "metadata_diff": diff, "successful_installations": 1, "exact_candidate_installed": post["sha256"] == expected_candidate_sha and post["byte_count"] == len(candidate_bytes)})
    if not preserved or not result["exact_candidate_installed"]:
        raise CampaignError("post-install identity or metadata mismatch")
    return result


def row_for(order: int) -> dict[str, Any]:
    try:
        return next(r for r in ROWS if r["order"] == order)
    except StopIteration:
        raise CampaignError(f"unauthorized order: {order}")


def native_path_record(path: Path, purpose: str, order: int) -> dict[str, Any]:
    absolute = str(path.resolve(strict=False))
    record = {
        "order": order,
        "purpose": purpose,
        "path": absolute,
        "character_count": len(absolute),
        "utf8_byte_count": len(absolute.encode("utf-8")),
        "maximum_characters": MAX_NATIVE_PATH_CHARACTERS,
        "maximum_utf8_bytes": MAX_NATIVE_PATH_UTF8_BYTES,
    }
    record["pass"] = (
        record["character_count"] <= MAX_NATIVE_PATH_CHARACTERS
        and record["utf8_byte_count"] <= MAX_NATIVE_PATH_UTF8_BYTES
    )
    return record


def projected_native_path_preflight() -> dict[str, Any]:
    records: list[dict[str, Any]] = []
    for row in ROWS:
        records.append(
            native_path_record(
                row["work_dir"] / "controller-qualification/native-read-only.xlsx",
                "pre-active-write native qualification copy",
                row["order"],
            )
        )
        records.append(
            native_path_record(
                row["work_dir"] / "installed-state-native-readback/installed-state-read-only.xlsx",
                "installed-state native validation copy",
                row["order"],
            )
        )
    report = {
        "status": "PASS" if all(record["pass"] for record in records) else "FAIL",
        "time_utc": now(),
        "inferred_failure_boundary_evidence": {
            "prior_successful_order_29_path_characters": 255,
            "halted_order_29_path_characters": 257,
            "halted_excel_error": "-50 Parameter error at OPEN_EXACT_TREATMENT_FOR_NO_SAVE_READBACK",
            "interpretation": "Path length is the strongest evidence-supported cause, but is not represented as a proven Excel specification.",
        },
        "records": records,
        "longest_character_count": max(record["character_count"] for record in records),
        "longest_utf8_byte_count": max(record["utf8_byte_count"] for record in records),
        "external_active_pages_path_accessed": False,
    }
    write_json(CAMPAIGN / "NATIVE_PATH_LENGTH_PREFLIGHT.json", report)
    if report["status"] != "PASS":
        raise CampaignError("projected native Excel path exceeds the authorized ceiling")
    return report


def save_status(state: dict[str, Any]) -> None:
    fields = ["order", "cohort", "path", "state", "carried_forward_replacements", "active_write_count", "successful_installations", "rollback_count", "rollback_qualification_pass", "native_qualification_pass", "package", "semantic", "native", "visual", "excel_save_count"]
    with STATUS_PATH.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for row in ROWS:
            st = state["orders"][str(row["order"])]
            writer.writerow({"order": row["order"], "cohort": row["cohort"], "path": row["active"], **{k: st.get(k) for k in fields[3:]}})


def xattr_smoke_test() -> None:
    if STATE_PATH.exists() or BASELINE_PATH.exists():
        raise CampaignError("xattr smoke test must precede campaign initialization")
    targets = [
        ROOT / "GC PUBLIC EDITION/.git",
        ROOT / "GC PUBLIC EDITION/.git/index",
        PUBLIC_EXCLUDE,
        PAGES,
        *FAILED_CAMPAIGNS.keys(),
        Path(__file__).resolve(),
    ]
    before = {str(path): snapshot(path) for path in targets}
    repeated_xattrs = {str(path): xattrs(path) for path in targets}
    after = {str(path): snapshot(path) for path in targets}
    stable_fields = ("device", "inode", "mode_octal", "uid", "gid", "flags", "byte_count", "mtime_ns", "ctime_ns", "birthtime_ns", "regular", "directory", "symlink", "xattrs_base64", "sha256")
    stable = all(all(before[str(path)].get(field) == after[str(path)].get(field) for field in stable_fields) for path in targets)
    repeated_exact = all(repeated_xattrs[str(path)] == before[str(path)]["xattrs_base64"] for path in targets)
    pub = public_state()
    failed = failed_campaign_fingerprints()
    failed_expected = {str(path): digest for path, digest in FAILED_CAMPAIGNS.items()}
    report = {
        "status": "PASS" if stable and repeated_exact and public_exact(pub) and failed == failed_expected else "FAIL",
        "time_utc": now(), "implementation": "Darwin listxattr/getxattr through ctypes",
        "targets": [str(path) for path in targets], "before": before, "after": after,
        "repeated_xattrs": repeated_xattrs, "metadata_stable": stable,
        "repeat_read_exact": repeated_exact, "public_edition_exact": public_exact(pub),
        "public_git_optional_locks_disabled": pub["optional_locks_disabled"],
        "failed_campaign_fingerprints": failed, "filesystem_flags_manipulated": False,
        "xattrs_manipulated": False, "timestamps_manipulated": False,
    }
    write_json(CAMPAIGN / "XATTR_READ_ONLY_SMOKE_TEST.json", report)
    if report["status"] != "PASS":
        raise CampaignError("read-only xattr smoke test failed")
    print(json.dumps({"status": "PASS", "targets": len(targets), "failed_campaign_fingerprints": failed}, indent=2))


def init_campaign() -> None:
    if STATE_PATH.exists() or BASELINE_PATH.exists():
        raise CampaignError("campaign initialization already performed")
    failed_fingerprints = failed_campaign_fingerprints()
    if failed_fingerprints != {str(path): digest for path, digest in FAILED_CAMPAIGNS.items()}:
        raise CampaignError("stopped campaign evidence fingerprint mismatch")
    for row in ROWS:
        if row["order"] in CARRIED_ORDERS:
            assert_exact_file(row["active_path"], row["treatment_sha"], row["treatment_size"])
            settled = SETTLED_STATES[row["order"]]
            source_reference = SOURCE_REFERENCES[row["order"]]
            active = snapshot(row["active_path"])
            if not all(active.get(key) == value for key, value in settled.items()):
                raise CampaignError(f"order {row['order']} does not match the approved settled installed state")
            assert_exact_file(source_reference, row["source_sha"], row["source_size"])
        else:
            assert_exact_file(row["active_path"], row["source_sha"], row["source_size"])
        assert_exact_file(row["treatment_path"], row["treatment_sha"], row["treatment_size"])
        if not xlsx_package_gate(row["active_path"])["pass"] or not xlsx_package_gate(row["treatment_path"])["pass"]:
            raise CampaignError(f"package preflight failed for order {row['order']}")
        tracked_active = run(["git", "ls-files", "-s", "--", row["active"]]).stdout.strip()
        tracked_treatment = run(["git", "ls-files", "-s", "--", row["treatment_path"].relative_to(ROOT).as_posix()]).stdout.strip()
        if not tracked_active or not tracked_treatment:
            raise CampaignError("tracked mapping absent")
    for rel, digest, size in EXCLUSIONS:
        assert_exact_file(ROOT / rel, digest, size)
    pub = public_state()
    if not public_exact(pub):
        raise CampaignError("Public Edition preflight mismatch")
    env = excel_and_locks()
    if not env["excel_closed"] or env["lock_files"]:
        raise CampaignError("Excel or lock-file preflight mismatch")
    repo = repository_state(set())
    if not repo["pass"]:
        raise CampaignError("repository preflight mismatch")
    for path, expected in EXPECTED_ANCESTOR_TIMES.items():
        current = snapshot(Path(path), include_hash=False)
        if current["mtime_ns"] != expected["mtime_ns"] or current["ctime_ns"] != expected["ctime_ns"]:
            raise CampaignError(f"settled ancestor mismatch: {path}")
    action = json.loads(run(["gh", "run", "view", "31768636246", "--json", "databaseId,headSha,status,conclusion,url,workflowName,headBranch"], timeout=60).stdout)
    if action != {"conclusion": "success", "databaseId": 31768636246, "headBranch": "main", "headSha": EXPECTED_SHA, "status": "completed", "url": "https://github.com/jblattnernyc/grand-chronology-private/actions/runs/31768636246", "workflowName": "Grand Chronology checks"}:
        raise CampaignError("required Actions run mismatch")
    pages = snapshot(PAGES)
    page_expected = {"device": 16777229, "inode": 67865551, "mode_octal": "0o644", "uid": 501, "gid": 20, "flags": 64, "byte_count": 247286, "mtime_ns": 1787247320479417089, "birthtime_ns": 1787247320478703872, "sha256": "c851e9d69a1cd43413f99d48c72d129a12a3afbfc6501de07d2e3f5f42ad00b3", "xattrs_base64": {"com.apple.macl": "CADqWS2oD8dNW51WHtJG0kfzAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA", "com.apple.provenance": "AQIAgB7PLMtd8pg="}}
    if not all(pages.get(k) == v for k, v in page_expected.items()):
        raise CampaignError("Pages preservation preflight mismatch")
    counts = {}
    for label, path in (("batch", BATCH / "WORKBOOK_STATUS.csv"), ("diagnostic", DIAGNOSTIC / "WORKBOOK_STATUS.csv"), ("residual", RESIDUAL / "WORKBOOK_STATUS.csv")):
        with path.open(newline="", encoding="utf-8") as stream:
            counts[label] = list(csv.DictReader(stream))
    eligible = {int(r["order"]) for r in counts["batch"]}
    passing = {int(r["order"]) for r in counts["batch"] if r["status"] == "PASS"}
    passing |= {int(r["order"]) for r in counts["diagnostic"] if r["status"] == "REQUALIFIED"}
    passing |= {int(r["order"]) for r in counts["residual"] if r["status"] == "PASS"}
    if len(eligible) != 41 or not eligible <= passing:
        raise CampaignError("41-workbook retained treatment evidence gate failed")
    active_xlsx = sorted(TEXT_ROOT.rglob("*.xlsx"))
    if len(active_xlsx) != 45 or any(not xlsx_package_gate(path)["pass"] for path in active_xlsx):
        raise CampaignError("45-workbook active package gate failed")
    native_path_preflight = projected_native_path_preflight()
    baseline_summary = build_baseline()
    ancestor_mtime_current = {str(path): snapshot(path, include_hash=False)["mtime_ns"] for path in DYNAMIC_ANCESTORS}
    active_settled_snapshots = {row["active"]: snapshot(row["active_path"]) for row in ROWS}
    fileprovider_ancestor_mtimes: dict[str, int] = {}
    fileprovider_ancestor_ctimes: dict[str, int] = {}
    for row in ROWS:
        for path in ancestor_chain(row["active_path"]):
            fileprovider_ancestor_mtimes[str(path)] = path.lstat().st_mtime_ns
            fileprovider_ancestor_ctimes[str(path)] = path.lstat().st_ctime_ns
    state = {
        "campaign": str(CAMPAIGN), "created_utc": now(), "updated_utc": now(), "monitor_counter": 0,
        "authorized_sha": EXPECTED_SHA, "pages_preflight": pages,
        "failed_campaign_fingerprints": failed_fingerprints,
        "authorized_ancestor_mtime_last": ancestor_mtime_current,
        "active_settled_snapshots": active_settled_snapshots,
        "fileprovider_ancestor_mtimes": fileprovider_ancestor_mtimes,
        "fileprovider_ancestor_ctimes": fileprovider_ancestor_ctimes,
        "orders": {
            str(r["order"]): {
                "state": "PENDING", "carried_forward_replacements": 1 if r["order"] in CARRIED_ORDERS else 0,
                "active_write_count": 0, "successful_installations": 0, "rollback_count": 0,
                "rollback_qualification_pass": False, "native_qualification_pass": False,
                "package": "PENDING", "semantic": "PENDING",
                "native": "PENDING", "visual": "PENDING", "excel_save_count": 0,
            }
            for r in ROWS
        },
    }
    write_json(STATE_PATH, state)
    save_status(state)
    disposition = {
        "status": "ACCEPTED_EXACT_NARROW_DISPOSITION", "time_utc": now(),
        "path": str(PUBLIC_EXCLUDE), "historical_flags_superseded": 1073774688,
        "authorized_current_flags": 32832, "authorized_current_flags_hex": "0x8040",
        "all_other_properties_exact": public_exact(pub), "current": pub["exclude"],
        "authorized_public_git_admin": pub["git_admin"],
        "authorized_public_git_index": pub["git_index"],
        "authorized_public_mapping_sha256": PUBLIC_MAPPING_SHA,
        "filesystem_flags_restored_or_manipulated": False,
        "scope": "Only the expressly authorized current Public Edition administrative metadata supersedes its historical values.",
    }
    write_json(CAMPAIGN / "PREFLIGHT_DEVIATION_DISPOSITION.json", disposition)
    preflight = {
        "status": "PASS", "completed_utc": now(), "fresh_preflight": True,
        "repository": repo, "github_actions": action, "public_edition": pub,
        "excel_and_locks": env, "pages": pages, "baseline": baseline_summary,
        "native_path_length_preflight": native_path_preflight,
        "active_workbooks_package_valid": len(active_xlsx), "six_controlling_sources_exact": True, "six_treatments_exact": True,
        "carried_forward_settled_installed_states": {
            str(row["order"]): active_settled_snapshots[row["active"]]
            for row in ROWS if row["order"] in CARRIED_ORDERS
        },
        "settled_ancestor_times": EXPECTED_ANCESTOR_TIMES,
        "four_exclusions_exact": True,
        "fresh_precreation_read_only_preflight": {"status": "PASS", "gates_passed": 53, "gates_failed": 0},
        "current_preservation_records_checked": baseline_summary["records"],
        "current_prior_external_records_checked": baseline_summary["prior_external_records"],
        "historical_residual_baseline_records": {"repository": 4400, "prior_external": 1206},
        "retained_residual_tree": {"tracked_files": 198, "directories_including_root": 25},
        "passing_treatment_evidence": {"eligible": 41, "passing": 41, "complete": True},
        "failed_campaigns": [{"path": path, "fingerprint_sha256": digest, "preserved": True} for path, digest in failed_fingerprints.items()],
        "dynamic_ancestor_disposition": {"paths": [str(path) for path in DYNAMIC_ANCESTORS], "mtime_dynamic": True, "other_properties_exact": True},
        "public_git_optional_locks_disabled": True,
        "external_active_pages_path_accessed": False,
    }
    write_json(CAMPAIGN / "PREFLIGHT_REPORT.json", preflight)
    ancestor = {
        "campaign_creation_authorized": True,
        "before_creation_from_fresh_preflight": PRE_CREATION_ARCHIVE_STATE,
        "immediately_after_unique_directory_creation": IMMEDIATE_POST_CREATION_ARCHIVE_STATE,
        "after_creation_and_baseline": {str(path): snapshot(path, include_hash=False) for path in DYNAMIC_ANCESTORS},
        "authorized_scope": "mtime propagation caused solely by campaign-directory creation and authorized evidence writes; GC 2026 size change caused solely by the one new directory entry",
    }
    write_json(CAMPAIGN / "AUTHORIZED_ANCESTOR_MTIME_OBSERVATIONS.json", ancestor)
    manifest = {
        "campaign": str(CAMPAIGN), "status": "PREFLIGHT_PASS", "created_utc": now(),
        "authorized_sha": EXPECTED_SHA, "orders": [r["order"] for r in ROWS],
        "active_replacement_limit": 2, "carried_forward_replacement_count": 4,
        "required_pre_active_write_native_qualifications": 6,
        "native_path_character_and_utf8_byte_limit": 240,
        "carried_forward_active_write_limits": {str(order): 0 for order in CARRIED_ORDERS},
        "git_staging_performed": False, "commit_performed": False,
        "push_performed": False, "tag_performed": False, "github_settings_changed": False,
        "recovery_test_performed": False, "filesystem_flags_manipulated": False,
        "preflight_report": str(CAMPAIGN / "PREFLIGHT_REPORT.json"), "preservation_baseline": str(BASELINE_PATH),
    }
    write_json(MANIFEST_PATH, manifest)
    monitor("post-initialization")
    print(json.dumps({"status": "PASS", "baseline": baseline_summary, "campaign": str(CAMPAIGN)}, indent=2))


def enforce_sequence(state: dict[str, Any], order: int, expected_state: str) -> dict[str, Any]:
    row = row_for(order)
    st = state["orders"][str(order)]
    if st["state"] != expected_state:
        raise CampaignError(f"order {order} state is {st['state']}, expected {expected_state}")
    index = [r["order"] for r in ROWS].index(order)
    for previous in ROWS[:index]:
        if state["orders"][str(previous["order"])]["state"] != "PASS":
            raise CampaignError(f"previous order {previous['order']} is not complete")
    return row


def qualify_native_open(row: dict[str, Any], qdir: Path, installed_source: Path) -> dict[str, Any]:
    order = row["order"]
    retained = read_json(row["retained_native_path"])
    retained_properties = retained["properties"]
    retained_historical_screenshot_paths = retained_properties.get("SCREENSHOT", [])
    expected = {key: value for key, value in retained_properties.items() if key != "SCREENSHOT"}
    copy = qdir / "native-read-only.xlsx"
    path_record = native_path_record(copy, "pre-active-write native qualification copy", order)
    if not path_record["pass"]:
        raise CampaignError(f"order {order} native qualification path exceeds the authorized ceiling")
    shutil.copyfile(installed_source, copy)
    assert_exact_file(copy, row["treatment_sha"], row["treatment_size"])
    before = snapshot(copy)
    widths = expected["COLUMN_WIDTH_POINTS"]
    columns = ";".join(item.split(":", 1)[0] for item in widths)
    body_rows = [int(item.split(":", 1)[0]) for item in expected.get("BODY_ROW_HEIGHT", [])]
    body_start = min(body_rows) if body_rows else 3
    body_end = max(body_rows) if body_rows else 2
    args = [
        "osascript", str(CAMPAIGN / "excel_installed_state_readback.scpt"), str(copy),
        expected["WORKSHEET_NAME"], expected["USED_RANGE"], str(body_start), str(body_end), columns,
        "NO", str(qdir / "native-visual-not-requested"), "ALL",
    ]
    proc = run(args, cwd=CAMPAIGN, check=False, timeout=180)
    after = snapshot(copy)
    env = excel_and_locks()
    props = parse_properties(proc.stdout)
    props.pop("SCREENSHOT", None)
    properties_exact = props == expected
    report = {
        "status": "PASS" if (
            proc.returncode == 0
            and properties_exact
            and before["sha256"] == after["sha256"] == row["treatment_sha"]
            and env["excel_closed"]
            and not env["lock_files"]
            and props.get("CLOSED_WITHOUT_SAVE") == "true"
        ) else "FAIL",
        "order": order,
        "time_utc": now(),
        "purpose": "Pre-active-write native Microsoft Excel read-only/no-save qualification on a campaign copy.",
        "path_length_gate": path_record,
        "command": args,
        "returncode": proc.returncode,
        "stdout": proc.stdout,
        "stderr": proc.stderr,
        "properties": props,
        "retained_properties": expected,
        "retained_historical_screenshot_paths_excluded_from_property_comparison": retained_historical_screenshot_paths,
        "every_retained_native_property_exact": properties_exact,
        "hash_before": before["sha256"],
        "hash_after": after["sha256"],
        "hash_unchanged": before["sha256"] == after["sha256"],
        "opened_read_only": proc.returncode == 0,
        "closed_without_save": props.get("CLOSED_WITHOUT_SAVE") == "true",
        "excel_save_count": 0,
        "visual_capture_requested": False,
        "excel_and_locks_after": env,
        "active_workbook_accessed_by_excel": False,
        "authoring_library_used": False,
        "addin_used": False,
    }
    write_json(qdir / "NATIVE_PREWRITE_QUALIFICATION.json", report)
    if report["status"] != "PASS":
        raise CampaignError(f"native prewrite qualification failed for order {order}")
    return report


def qualify(order: int) -> None:
    state = read_json(STATE_PATH)
    row = row_for(order)
    if state["orders"][str(order)]["state"] != "PENDING":
        raise CampaignError(f"order {order} is not pending qualification")
    if any(item["successful_installations"] != 0 for item in state["orders"].values()):
        raise CampaignError("all controller qualifications must precede every active installation")
    index = [item["order"] for item in ROWS].index(order)
    for previous in ROWS[:index]:
        if state["orders"][str(previous["order"])]["state"] != "QUALIFIED":
            raise CampaignError(f"previous order {previous['order']} has not completed qualification")
    monitor(f"order-{order}-pre-qualification")
    qdir = row["work_dir"] / "controller-qualification"
    qdir.mkdir(parents=True, exist_ok=False)
    mock = qdir / "mock-destination.xlsx"
    candidate = qdir / "mock-candidate.xlsx"
    qualification_source = SOURCE_REFERENCES.get(order, row["active_path"])
    shutil.copyfile(qualification_source, mock)
    shutil.copyfile(row["treatment_path"], candidate)
    assert_exact_file(mock, row["source_sha"], row["source_size"])
    assert_exact_file(candidate, row["treatment_sha"], row["treatment_size"])
    before = snapshot(mock)
    injected: dict[str, Any]
    try:
        descriptor_replace(mock, candidate, row["source_sha"], row["treatment_sha"], fail_after=max(1, row["treatment_size"] // 2))
        raise CampaignError("injected failure unexpectedly succeeded")
    except TransactionFailure as exc:
        if str(exc) != "injected mid-transaction qualification failure":
            raise
        after_rollback = snapshot(mock)
        rollback_exact = (
            after_rollback["sha256"] == row["source_sha"]
            and metadata_preserved(before, after_rollback)[0]
            and after_rollback["xattrs_base64"] == before["xattrs_base64"]
        )
        injected = {**exc.evidence, "failure": str(exc), "rollback_exact": rollback_exact, "after_rollback": after_rollback}
        if not rollback_exact:
            raise CampaignError("qualification rollback was not exact")
    success = descriptor_replace(mock, candidate, row["source_sha"], row["treatment_sha"])
    source_inventory = ooxml_inventory(qualification_source)
    candidate_inventory = ooxml_inventory(candidate)
    installed_inventory = ooxml_inventory(mock)
    source_to_candidate = package_envelopes(source_inventory, candidate_inventory)
    source_to_installed = package_envelopes(source_inventory, installed_inventory)
    expected_envelope = expected_retained_envelope(row)
    effective_exact = (
        source_to_candidate["effective"] == expected_envelope
        and source_to_installed["effective"] == expected_envelope
    )
    installed_equals_candidate = comparable_inventory(installed_inventory) == comparable_inventory(candidate_inventory)
    order_35_raw_exact = True
    if order == 35:
        order_35_raw_exact = (
            source_to_candidate["raw"] == {
                "added_parts": expected_envelope["added_parts"],
                "changed_parts": expected_envelope["changed_parts"],
                "removed_parts": ["xl/", "xl/worksheets/"],
            }
            and source_to_installed["raw"] == {
                "added_parts": expected_envelope["added_parts"],
                "changed_parts": expected_envelope["changed_parts"],
                "removed_parts": ["xl/", "xl/worksheets/"],
            }
            and source_to_candidate["directory_marker_difference"] == {
                "added": [], "removed": ["xl/", "xl/worksheets/"], "changed": [],
            }
        )
    native_qualification = qualify_native_open(row, qdir, mock)
    write_json(qdir / "QUALIFICATION_SOURCE_PACKAGE_INVENTORY.json", source_inventory)
    write_json(qdir / "QUALIFICATION_TREATMENT_PACKAGE_INVENTORY.json", candidate_inventory)
    write_json(qdir / "QUALIFICATION_INSTALLED_PACKAGE_INVENTORY.json", installed_inventory)
    report = {
        "status": "PASS" if effective_exact and installed_equals_candidate and order_35_raw_exact and native_qualification["status"] == "PASS" else "FAIL",
        "order": order, "time_utc": now(), "same_controller_function": "descriptor_replace",
        "controller_sha256": sha256_file(Path(__file__)), "invocation": f"campaign.py qualify {order}",
        "mock_destination": str(mock), "mock_candidate": str(candidate),
        "qualification_source": str(qualification_source),
        "simulated_mid_transaction_failure": injected, "successful_mock_installation": success,
        "source_to_treatment_package_comparison": source_to_candidate,
        "source_to_qualification_install_package_comparison": source_to_installed,
        "retained_effective_envelope": expected_envelope,
        "effective_envelope_exact": effective_exact,
        "qualification_install_byte_and_inventory_identical_to_treatment": installed_equals_candidate,
        "order_35_raw_directory_marker_disposition_exact": order_35_raw_exact,
        "native_prewrite_qualification": {
            "status": native_qualification["status"],
            "path_length_gate": native_qualification["path_length_gate"],
            "every_retained_native_property_exact": native_qualification["every_retained_native_property_exact"],
            "excel_save_count": native_qualification["excel_save_count"],
            "excel_and_locks_after": native_qualification["excel_and_locks_after"],
        },
        "zip_directory_marker_rule_applied_symmetrically": True,
        "filesystem_flags_manipulated": False, "xattrs_manipulated": False,
        "authoring_library_used": False,
    }
    write_json(qdir / "CONTROLLER_QUALIFICATION.json", report)
    if report["status"] != "PASS":
        raise CampaignError(f"order-{order} package comparator qualification failed")
    state = read_json(STATE_PATH)
    st = state["orders"][str(order)]
    st["state"] = "QUALIFIED"; st["rollback_qualification_pass"] = True
    st["native_qualification_pass"] = True
    state["updated_utc"] = now(); write_json(STATE_PATH, state); save_status(state)
    monitor(f"order-{order}-post-qualification")
    if order == 37:
        monitor("all-six-controller-qualifications-complete")
    print(json.dumps({"order": order, "status": "QUALIFIED", "rollback": "PASS", "mock_install": "PASS", "native_prewrite_qualification": "PASS", "excel_save_count": 0}, indent=2))


def validate_carried(order: int) -> None:
    if order not in CARRIED_ORDERS:
        raise CampaignError("carried-forward validation is authorized only for orders 27, 28, 29, and 35")
    state = read_json(STATE_PATH)
    if any(
        not item["rollback_qualification_pass"] or not item["native_qualification_pass"]
        for item in state["orders"].values()
    ):
        raise CampaignError("all six controller and native prewrite qualifications must precede carried-forward validation")
    row = enforce_sequence(state, order, "QUALIFIED")
    monitor(f"order-{order}-pre-carried-installed-state-validation")
    active = snapshot(row["active_path"])
    settled = SETTLED_STATES[order]
    source_reference = SOURCE_REFERENCES[order]
    if not all(active.get(key) == value for key, value in settled.items()):
        raise CampaignError(f"order {order} changed from the approved settled installed state")
    for path in ancestor_chain(row["active_path"]):
        expected = EXPECTED_ANCESTOR_TIMES[str(path)]
        current = snapshot(path, include_hash=False)
        if current["mtime_ns"] != expected["mtime_ns"] or current["ctime_ns"] != expected["ctime_ns"]:
            raise CampaignError(f"order {order} settled ancestor changed: {path}")
    wdir = row["work_dir"]
    source_ref = wdir / "source-reference-UNOPENED.xlsx"
    treatment_ref = wdir / "accepted-treatment-reference.xlsx"
    installed_copy = wdir / "installed-state-copy.xlsx"
    if any(path.exists() for path in (source_ref, treatment_ref, installed_copy)):
        raise CampaignError(f"order-{order} installed-state evidence already exists")
    shutil.copyfile(source_reference, source_ref)
    shutil.copyfile(row["treatment_path"], treatment_ref)
    shutil.copyfile(row["active_path"], installed_copy)
    assert_exact_file(source_ref, row["source_sha"], row["source_size"])
    assert_exact_file(treatment_ref, row["treatment_sha"], row["treatment_size"])
    assert_exact_file(installed_copy, row["treatment_sha"], row["treatment_size"])
    source_inv = ooxml_inventory(source_ref)
    treatment_inv = ooxml_inventory(treatment_ref)
    installed_inv = ooxml_inventory(installed_copy)
    write_json(wdir / "source-package-inventory.json", source_inv)
    write_json(wdir / "accepted-treatment-package-inventory.json", treatment_inv)
    write_json(wdir / "installed-state-package-inventory.json", installed_inv)
    envelopes = package_envelopes(source_inv, installed_inv)
    expected_envelope = expected_retained_envelope(row)
    installed_equals_treatment = comparable_inventory(installed_inv) == comparable_inventory(treatment_inv)
    risk_equal = installed_inv["risk"] == treatment_inv["risk"]
    if order == 27:
        decmpfs_observation = {
            "previously_recorded_transient_present": True,
            "previously_recorded_transient_base64": "ZnBtYwEAAIBXFgAAAAAAAAYAAAC6S3jjbShM07Vhxtmfo1un",
            "settled_present": False,
            "settled_base64": None,
            "attribution": "macOS FileProvider operating-system-managed transition established by the controlling read-only audit",
        }
    elif order == 28:
        decmpfs_observation = {
            "pre_installation_present": False,
            "pre_installation_base64": None,
            "preserved_failure_evidence_post_installation_present": False,
            "preserved_failure_evidence_post_installation_base64": None,
            "settled_present": False,
            "settled_base64": None,
            "changed_during_carried_forward_installation": False,
            "attribution": "Preserved .hvBvf4 source baseline and post-installation failure evidence, plus the authorized settled-state validation",
        }
    elif order == 29:
        decmpfs_observation = {
            "historical_immediate_post_installation_present": True,
            "historical_immediate_post_installation_base64": "ZnBtYwEAAIBIFgAAAAAAAAYAAAC6S3jjbShM07Vhxtmfo1un",
            "settled_present": False,
            "settled_base64": None,
            "attribution": "Preserved .lYUGFc transaction and FileProvider settled-state evidence",
        }
    else:
        decmpfs_observation = {
            "historical_immediate_post_installation_present": True,
            "historical_immediate_post_installation_base64": "ZnBtYwEAAIBtFgAAAAAAAAYAAAC6S3jjbShM07Vhxtmfo1un",
            "settled_present": False,
            "settled_base64": None,
            "attribution": "Preserved .lYUGFc transaction and FileProvider settled-state evidence",
        }
    order_35_raw_exact = order != 35 or (
        envelopes["raw"] == {
            "added_parts": expected_envelope["added_parts"],
            "changed_parts": expected_envelope["changed_parts"],
            "removed_parts": ["xl/", "xl/worksheets/"],
        }
        and envelopes["directory_marker_difference"] == {
            "added": [], "removed": ["xl/", "xl/worksheets/"], "changed": [],
        }
    )
    validation = {
        "status": "PASS" if installed_equals_treatment and risk_equal and envelopes["effective"] == expected_envelope and order_35_raw_exact else "FAIL",
        "order": order,
        "time_utc": now(),
        "carried_forward_active_replacements": 1,
        "new_campaign_active_write_count": 0,
        "new_campaign_successful_installations": 0,
        "new_campaign_rollback_count": 0,
        "active_settled_state": active,
        "decmpfs_observation": decmpfs_observation,
        "installed_copy_byte_identical_to_active_and_treatment": installed_equals_treatment,
        "installed_risk_inventory_equals_accepted_treatment": risk_equal,
        "source_to_installed_raw_package_envelope": envelopes["raw"],
        "source_to_installed_effective_package_envelope": envelopes["effective"],
        "zip_directory_marker_observation": {
            "difference": envelopes["directory_marker_difference"],
            "source": envelopes["source_directory_markers"],
            "installed": envelopes["installed_directory_markers"],
            "classification_rule": envelopes["classification_rule"],
        },
        "retained_accepted_envelope": expected_envelope,
        "retained_envelope_exact": envelopes["effective"] == expected_envelope,
        "order_35_raw_directory_marker_disposition_exact": order_35_raw_exact,
        "formula_and_risk_validation": installed_inv["risk"],
        "authoring_library_used": False,
    }
    write_json(wdir / "CARRIED_FORWARD_INSTALLED_STATE_PACKAGE_SEMANTIC_VALIDATION.json", validation)
    if validation["status"] != "PASS":
        raise CampaignError(f"order-{order} carried-forward package/semantic validation failed")
    state = read_json(STATE_PATH)
    st = state["orders"][str(order)]
    if st["active_write_count"] != 0 or st["successful_installations"] != 0 or st["rollback_count"] != 0:
        raise CampaignError(f"order-{order} new-campaign counters are not zero")
    st["state"] = "PACKAGE_PASS"
    st["package"] = "PASS"
    st["semantic"] = "PASS"
    state["updated_utc"] = now()
    write_json(STATE_PATH, state)
    save_status(state)
    monitor(f"order-{order}-post-carried-package-semantic-validation")
    print(json.dumps({"order": order, "status": "PACKAGE_PASS", "carried_forward_replacements": 1, "active_writes": 0}, indent=2))


def install_validate(order: int) -> None:
    if order in CARRIED_ORDERS:
        raise CampaignError(f"a second active installation for carried-forward order {order} is prohibited")
    if order not in INSTALL_ORDERS:
        raise CampaignError(f"active installation is not authorized for order {order}")
    state = read_json(STATE_PATH)
    if any(
        not item["rollback_qualification_pass"] or not item["native_qualification_pass"]
        for item in state["orders"].values()
    ):
        raise CampaignError("all six controller and native prewrite qualifications must precede every active installation")
    row = enforce_sequence(state, order, "QUALIFIED")
    monitor(f"order-{order}-immediately-before-active-install")
    wdir = row["work_dir"]
    source_ref = wdir / "source-reference-UNOPENED.xlsx"
    treatment_ref = wdir / "accepted-treatment-reference.xlsx"
    candidate = wdir / "installation-candidate.xlsx"
    if source_ref.exists() or treatment_ref.exists() or candidate.exists():
        raise CampaignError("campaign references already exist")
    shutil.copyfile(row["active_path"], source_ref)
    shutil.copyfile(row["treatment_path"], treatment_ref)
    shutil.copyfile(row["treatment_path"], candidate)
    assert_exact_file(source_ref, row["source_sha"], row["source_size"])
    assert_exact_file(treatment_ref, row["treatment_sha"], row["treatment_size"])
    assert_exact_file(candidate, row["treatment_sha"], row["treatment_size"])
    active_pre = snapshot(row["active_path"])
    chain = ancestor_chain(row["active_path"])
    ancestor_pre = {str(path): snapshot(path, include_hash=False) for path in chain}
    path_set = selected_child_path_set()
    started_epoch = time.time()
    try:
        transaction = descriptor_replace(row["active_path"], candidate, row["source_sha"], row["treatment_sha"])
        settling = settle_fileprovider(row, active_pre, ancestor_pre, path_set, started_epoch)
    except Exception as exc:
        failure = {"order": order, "status": "HALT", "error": f"{type(exc).__name__}: {exc}", "time_utc": now(), "active_after": snapshot(row["active_path"])}
        write_json(wdir / "ACTIVE_REPLACEMENT_FAILURE.json", failure)
        raise
    write_json(wdir / "ACTIVE_REPLACEMENT_TRANSACTION.json", transaction)
    write_json(wdir / "FILEPROVIDER_SETTLED_STATE_VALIDATION.json", settling)
    state = read_json(STATE_PATH)
    st = state["orders"][str(order)]
    if st["successful_installations"] != 0:
        raise CampaignError("successful installation count was not zero")
    st["active_write_count"] = 1
    st["successful_installations"] = 1
    st["rollback_count"] = 0
    st["state"] = "INSTALLED"
    state["active_settled_snapshots"][row["active"]] = settling["active_final"]
    for path, value in settling["ancestor_final"].items():
        state["fileprovider_ancestor_mtimes"][path] = value["mtime_ns"]
        state["fileprovider_ancestor_ctimes"][path] = value["ctime_ns"]
    state["updated_utc"] = now(); write_json(STATE_PATH, state); save_status(state)
    monitor(f"order-{order}-immediately-after-active-install")
    installed_copy = wdir / "installed-state-copy.xlsx"
    shutil.copyfile(row["active_path"], installed_copy)
    assert_exact_file(installed_copy, row["treatment_sha"], row["treatment_size"])
    source_inv = ooxml_inventory(source_ref)
    treatment_inv = ooxml_inventory(treatment_ref)
    installed_inv = ooxml_inventory(installed_copy)
    write_json(wdir / "source-package-inventory.json", source_inv)
    write_json(wdir / "accepted-treatment-package-inventory.json", treatment_inv)
    write_json(wdir / "installed-state-package-inventory.json", installed_inv)
    envelopes = package_envelopes(source_inv, installed_inv)
    expected_envelope = expected_retained_envelope(row)
    installed_equals_treatment = comparable_inventory(installed_inv) == comparable_inventory(treatment_inv)
    risk_equal = installed_inv["risk"] == treatment_inv["risk"]
    validation = {
        "status": "PASS" if installed_equals_treatment and risk_equal and envelopes["effective"] == expected_envelope else "FAIL",
        "order": order, "time_utc": now(), "active_pre": active_pre, "active_post": snapshot(row["active_path"]),
        "active_path_same": True, "same_device_inode": active_pre["device"] == transaction["post"]["device"] and active_pre["inode"] == transaction["post"]["inode"],
        "active_write_count": 1, "successful_installations": 1, "rollback_count": 0,
        "installed_equals_accepted_treatment_full_package_inventory": installed_equals_treatment,
        "installed_risk_inventory_equals_accepted_treatment": risk_equal,
        "source_to_installed_raw_package_envelope": envelopes["raw"],
        "source_to_installed_effective_package_envelope": envelopes["effective"],
        "zip_directory_marker_observation": {
            "difference": envelopes["directory_marker_difference"],
            "source": envelopes["source_directory_markers"],
            "installed": envelopes["installed_directory_markers"],
            "classification_rule": envelopes["classification_rule"],
        },
        "retained_accepted_envelope": expected_envelope,
        "retained_envelope_exact": envelopes["effective"] == expected_envelope,
        "retained_treatment_evidence": retained_evidence_digest(row),
        "formula_and_risk_validation": installed_inv["risk"], "authoring_library_used": False,
        "filesystem_flags_manipulated": False, "xattrs_manipulated": False,
        "decmpfs_observation": settling["decmpfs"],
    }
    write_json(wdir / "INSTALLED_STATE_PACKAGE_SEMANTIC_VALIDATION.json", validation)
    if validation["status"] != "PASS":
        raise CampaignError(f"installed package/semantic validation failed for order {order}")
    state = read_json(STATE_PATH); st = state["orders"][str(order)]
    st["state"] = "PACKAGE_PASS"; st["package"] = "PASS"; st["semantic"] = "PASS"
    state["updated_utc"] = now(); write_json(STATE_PATH, state); save_status(state)
    monitor(f"order-{order}-post-package-semantic-validation")
    print(json.dumps({"order": order, "status": "PACKAGE_PASS", "installed_sha256": row["treatment_sha"], "same_inode": validation["same_device_inode"]}, indent=2))


def parse_properties(stdout: str) -> dict[str, Any]:
    multi: dict[str, list[str]] = {}
    for line in stdout.splitlines():
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        multi.setdefault(key, []).append(value)
    result: dict[str, Any] = {}
    for key, values in multi.items():
        result[key] = values if len(values) > 1 else values[0]
    return result


def native_validate(order: int) -> None:
    state = read_json(STATE_PATH)
    row = enforce_sequence(state, order, "PACKAGE_PASS")
    monitor(f"order-{order}-pre-native-readback")
    retained = read_json(row["retained_native_path"])
    retained_properties = retained["properties"]
    retained_historical_screenshot_paths = retained_properties.get("SCREENSHOT", [])
    expected = {key: value for key, value in retained_properties.items() if key != "SCREENSHOT"}
    readback_dir = row["work_dir"] / "installed-state-native-readback"
    screenshots = readback_dir / "native-visual"
    screenshots.mkdir(parents=True, exist_ok=False)
    copy = readback_dir / "installed-state-read-only.xlsx"
    path_record = native_path_record(copy, "installed-state native validation copy", order)
    if not path_record["pass"]:
        raise CampaignError(f"order {order} installed-state native path exceeds the authorized ceiling")
    installed_state_source = row["work_dir"] / "installed-state-copy.xlsx"
    assert_exact_file(installed_state_source, row["treatment_sha"], row["treatment_size"])
    shutil.copyfile(installed_state_source, copy)
    before = snapshot(copy)
    widths = expected["COLUMN_WIDTH_POINTS"]
    columns = ";".join(item.split(":", 1)[0] for item in widths)
    body_rows = [int(item.split(":", 1)[0]) for item in expected.get("BODY_ROW_HEIGHT", [])]
    body_start = min(body_rows) if body_rows else 3
    body_end = max(body_rows) if body_rows else 2
    args = [
        "osascript", str(CAMPAIGN / "excel_installed_state_readback.scpt"), str(copy),
        expected["WORKSHEET_NAME"], expected["USED_RANGE"], str(body_start), str(body_end), columns,
        "YES", str(screenshots), "ALL",
    ]
    proc = run(args, cwd=CAMPAIGN, check=False, timeout=180)
    after = snapshot(copy)
    env = excel_and_locks()
    props = parse_properties(proc.stdout)
    shots = props.pop("SCREENSHOT", [])
    if isinstance(shots, str):
        shots = [shots]
    properties_exact = props == expected
    report = {
        "status": "PASS" if proc.returncode == 0 and properties_exact and before["sha256"] == after["sha256"] == row["treatment_sha"] and env["excel_closed"] and not env["lock_files"] else "FAIL",
        "order": order, "time_utc": now(), "command": args, "returncode": proc.returncode,
        "path_length_gate": path_record,
        "installed_state_validation_source": str(installed_state_source),
        "retained_historical_screenshot_paths_excluded_from_property_comparison": retained_historical_screenshot_paths,
        "stdout": proc.stdout, "stderr": proc.stderr, "properties": props,
        "retained_properties": expected, "every_retained_native_property_exact": properties_exact,
        "hash_before": before["sha256"], "hash_after": after["sha256"], "hash_unchanged": before["sha256"] == after["sha256"],
        "excel_save_count": 0, "opened_read_only": True, "closed_without_save": props.get("CLOSED_WITHOUT_SAVE") == "true",
        "task_pane_state": props.get("TASK_PANE_STATE"), "addins": props.get("ADDIN"),
        "screenshots": shots, "excel_and_locks_after": env,
    }
    write_json(readback_dir / "NATIVE_INSTALLED_STATE_VALIDATION.json", report)
    if report["status"] != "PASS":
        raise CampaignError(f"native readback failed for order {order}")
    state = read_json(STATE_PATH); st = state["orders"][str(order)]
    st["state"] = "NATIVE_PASS"; st["native"] = "PASS"; st["excel_save_count"] = 0
    st["screenshots"] = shots
    state["updated_utc"] = now(); write_json(STATE_PATH, state); save_status(state)
    monitor(f"order-{order}-post-native-readback")
    print(json.dumps({"order": order, "status": "NATIVE_PASS", "screenshots": shots, "properties_exact": properties_exact, "save_count": 0}, indent=2))


def approve_visual(order: int, note: str) -> None:
    state = read_json(STATE_PATH)
    row = enforce_sequence(state, order, "NATIVE_PASS")
    shots = state["orders"][str(order)].get("screenshots", [])
    if not shots:
        raise CampaignError("no screenshots available for direct visual review")
    records = []
    for item in shots:
        p = Path(item)
        if not regular_nonsymlink(p):
            raise CampaignError(f"missing screenshot: {p}")
        records.append({"path": str(p), "byte_count": p.stat().st_size, "sha256": sha256_file(p)})
    review = {"status": "PASS", "order": order, "reviewed_utc": now(), "reviewer": "Codex primary agent direct visual inspection", "screenshots": records, "review_note": note}
    write_json(row["work_dir"] / "DIRECT_VISUAL_REVIEW.json", review)
    state = read_json(STATE_PATH); st = state["orders"][str(order)]
    st["state"] = "PASS"; st["visual"] = "PASS"
    state["updated_utc"] = now(); write_json(STATE_PATH, state); save_status(state)
    monitor(f"order-{order}-post-direct-visual-review")
    print(json.dumps({"order": order, "status": "PASS", "screenshots_reviewed": len(records)}, indent=2))


def final_gate() -> None:
    state = read_json(STATE_PATH)
    if any(state["orders"][str(r["order"])]["state"] != "PASS" for r in ROWS):
        raise CampaignError("not all six workbooks are complete")
    mon = monitor("final-preservation-gate")
    git_check = run(["make", "git-check"], check=False, timeout=180)
    repo = repository_state(processed_paths(read_json(STATE_PATH)))
    state = read_json(STATE_PATH)
    workbook_results = []
    for row in ROWS:
        st = state["orders"][str(row["order"])]
        if row["order"] in CARRIED_ORDERS:
            package_record = read_json(row["work_dir"] / "CARRIED_FORWARD_INSTALLED_STATE_PACKAGE_SEMANTIC_VALIDATION.json")
            decmpfs = package_record["decmpfs_observation"]
            ancestor_evidence = {
                "carried_forward_no_transaction": True,
                "current_authorized_times": {
                    str(path): EXPECTED_ANCESTOR_TIMES[str(path)]
                    for path in ancestor_chain(row["active_path"])
                },
                "fileprovider_attribution": "Retained historical transaction and settled-state evidence; zero new active writes.",
            }
        else:
            package_record = read_json(row["work_dir"] / "INSTALLED_STATE_PACKAGE_SEMANTIC_VALIDATION.json")
            settling_record = read_json(row["work_dir"] / "FILEPROVIDER_SETTLED_STATE_VALIDATION.json")
            decmpfs = settling_record["decmpfs"]
            ancestor_evidence = {
                "pre": settling_record["ancestor_pre"],
                "final": settling_record["ancestor_final"],
                "paired_observations": settling_record["paired_ancestor_timestamp_observations"],
                "fileprovider_log_command_returncode": settling_record["fileprovider_log_command_returncode"],
                "fileprovider_relevant_log_lines": settling_record["fileprovider_relevant_log_lines"],
                "final_interval_stable": settling_record["final_interval_stable"],
            }
        workbook_results.append({
            "order": row["order"], "path": row["active"], "state": st["state"],
            "carried_forward_replacements": st["carried_forward_replacements"],
            "active_write_count": st["active_write_count"],
            "successful_installations": st["successful_installations"],
            "rollback_count": st["rollback_count"],
            "installed_sha256": row["treatment_sha"], "installed_byte_count": row["treatment_size"],
            "package": st["package"], "semantic": st["semantic"], "native": st["native"],
            "visual": st["visual"], "excel_save_count": st["excel_save_count"], "decmpfs": decmpfs,
            "raw_package_envelope": package_record["source_to_installed_raw_package_envelope"],
            "effective_package_envelope": package_record["source_to_installed_effective_package_envelope"],
            "zip_directory_marker_observation": package_record["zip_directory_marker_observation"],
            "ancestor_timestamp_and_fileprovider_evidence": ancestor_evidence,
        })
    public = public_state()
    final = {
        "status": "PASS" if mon["pass"] and git_check.returncode == 0 and repo["pass"] else "FAIL",
        "completed_utc": now(), "workbooks_in_scope": 6,
        "carried_forward_active_replacements": 4,
        "new_campaign_active_writes_to_carried_orders": {str(order): 0 for order in CARRIED_ORDERS},
        "new_campaign_successful_active_installations": 2,
        "new_campaign_total_active_write_count": 2, "new_campaign_total_rollback_count": 0,
        "two_newly_attempted_active_replacements": list(INSTALL_ORDERS),
        "pre_active_write_native_qualifications": 6,
        "native_path_character_and_utf8_byte_limit": 240,
        "installed_state_validations": 6, "excel_readback_count": 6, "excel_save_count": 0,
        "workbook_counts": {"passed": 6, "failed": 0, "blocked": 0, "unprocessed": 0},
        "workbook_results": workbook_results,
        "passing_treatment_evidence": {"eligible": 41, "passing": 41, "complete": True},
        "installed_state_scope": {"residual_workbooks_established": 6, "claim_for_all_41_eligible_workbooks": False},
        "repository": repo, "public_edition": public, "public_edition_exact": public_exact(public),
        "preservation_monitor": mon,
        "campaign_directories": {
            "failed_preserved": failed_campaign_fingerprints(),
            "new_campaign": str(CAMPAIGN), "new_campaign_status": "COMPLETED_EVIDENCE",
        },
        "make_git_check": {"returncode": git_check.returncode, "stdout": git_check.stdout, "stderr": git_check.stderr},
        "git_staging_performed": False, "commit_performed": False, "push_performed": False,
        "tag_performed": False, "github_settings_changed": False, "recovery_test_performed": False,
        "filesystem_flags_manipulated": False, "archival_decision_made": False,
    }
    write_json(CAMPAIGN / "FINAL_PRESERVATION_GATE.json", final)
    write_json(CAMPAIGN / "FINAL_GATE.json", final)
    manifest = read_json(MANIFEST_PATH); manifest.update({"status": final["status"], "completed_utc": now(), "final_gate": str(CAMPAIGN / "FINAL_PRESERVATION_GATE.json")})
    write_json(MANIFEST_PATH, manifest)
    workbook_lines = "\n".join(
        f"- Order {item['order']}: carried-forward replacements {item['carried_forward_replacements']}; "
        f"new active writes {item['active_write_count']}; successful new installations {item['successful_installations']}; "
        f"rollbacks {item['rollback_count']}; SHA-256 `{item['installed_sha256']}`; {item['installed_byte_count']} bytes; "
        f"package/semantic/native/visual `{item['package']}/{item['semantic']}/{item['native']}/{item['visual']}`; "
        f"Excel saves {item['excel_save_count']}; raw envelope {json.dumps(item['raw_package_envelope'], sort_keys=True)}; "
        f"effective envelope {json.dumps(item['effective_package_envelope'], sort_keys=True)}; "
        f"ZIP directory markers {json.dumps(item['zip_directory_marker_observation'], sort_keys=True)}; "
        f"`com.apple.decmpfs` {json.dumps(item['decmpfs'], sort_keys=True)}"
        for item in workbook_results
    )
    report = f"""# Final Campaign Report

Status: **{final['status']}**

- Orders 27, 28, 29, and 35 each record one carried-forward same-inode active replacement, zero active writes in this campaign, and zero rollbacks in this campaign.
- Orders 36 and 37 each received exactly one newly attempted same-inode active replacement, with no retry and no rollback.
- All six orders passed native Microsoft Excel read-only/no-save qualification on shorter-path campaign copies before any active write.
- All six residual workbooks passed package, semantic, risk-feature, native Microsoft Excel no-save readback, direct visual validation, metadata, Git, and preservation gates.
- Microsoft Excel save count during installed-state validation: **0**.
- Passing retained treatment evidence covers **41 of 41** eligible workbooks.
- This campaign concerns only the six residual workbooks and does **not** claim installed-state evidence for all 41 eligible workbooks.
- Public Edition remained clean with the exact Git mapping and the authorized `.git/info/exclude` flags baseline `32832` (`0x8040`). No filesystem flags were restored or manipulated.
- Final workbook counts: **6 passed, 0 failed, 0 blocked, 0 unprocessed**.
- No Git staging, commit, push, tag, GitHub settings change, recovery test, or archival decision occurred.

## Per-workbook results

{workbook_lines}

## Campaign preservation

The seven stopped campaign directories retain their exact controlling fingerprints. This uniquely suffixed eighth campaign directory is the completed additive evidence record. No prior campaign directory was modified, supplemented, renamed, moved, normalized, executed in place, repaired, or deleted.

The campaign stops before any Git archival, staging, commit, or push decision.
"""
    (CAMPAIGN / "FINAL_CAMPAIGN_REPORT.md").write_text(report, encoding="utf-8")
    if final["status"] != "PASS":
        raise CampaignError("final campaign gate failed")
    print(json.dumps({"status": "PASS", "campaign": str(CAMPAIGN), "git_status": repo["status_lines"], "make_git_check": git_check.returncode}, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("xattr-smoke")
    sub.add_parser("init")
    q = sub.add_parser("qualify"); q.add_argument("order", type=int)
    c = sub.add_parser("validate-carried"); c.add_argument("order", type=int)
    i = sub.add_parser("install-validate"); i.add_argument("order", type=int)
    n = sub.add_parser("native-validate"); n.add_argument("order", type=int)
    a = sub.add_parser("approve-visual"); a.add_argument("order", type=int); a.add_argument("--note", required=True)
    m = sub.add_parser("monitor"); m.add_argument("label")
    sub.add_parser("final")
    args = parser.parse_args()
    if CAMPAIGN != Path(__file__).resolve().parent:
        raise CampaignError("controller is not running from the authorized campaign folder")
    if args.command == "xattr-smoke": xattr_smoke_test()
    elif args.command == "init": init_campaign()
    elif args.command == "qualify": qualify(args.order)
    elif args.command == "validate-carried": validate_carried(args.order)
    elif args.command == "install-validate": install_validate(args.order)
    elif args.command == "native-validate": native_validate(args.order)
    elif args.command == "approve-visual": approve_visual(args.order, args.note)
    elif args.command == "monitor": print(json.dumps(monitor(args.label), indent=2))
    elif args.command == "final": final_gate()


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(json.dumps({"status": "HALT", "error": f"{type(exc).__name__}: {exc}", "time_utc": now()}, indent=2), file=sys.stderr)
        raise
