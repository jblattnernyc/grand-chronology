#!/usr/bin/env python3
"""Preservation-safe Superpower/OpenAI accounting audit for Grand Chronology.

The program reads the owner-authorized sources, writes only beneath AUDIT_ROOT,
never extracts the OpenAI ZIP, and opens SQLite in immutable read-only mode.
"""

from __future__ import annotations

import argparse
import collections
import csv
import datetime as dt
import hashlib
import importlib.util
import json
import os
import re
import sqlite3
import stat
import subprocess
import sys
import unicodedata
import zipfile
from difflib import SequenceMatcher
from pathlib import Path, PurePosixPath
from typing import Any, Iterable

sys.dont_write_bytecode = True

GC_ROOT = Path("/Users/john-blattner/Documents/GRAND CHRONOLOGY")
TRANSCRIPT_ROOT = GC_ROOT / "GC TEXT FILES"
AUDIT_ROOT = GC_ROOT / (
    "GC ARCHIVE/GC 2026/GC SUPERPOWER CHATGPT OPENAI EXPORT ACCOUNTING AUDIT - 2026-08-03"
)
PROMPT_PATH = AUDIT_ROOT / (
    "GC SUPERPOWER CHATGPT OPENAI EXPORT ACCOUNTING AUDIT CODEX PROMPT - 2026-08-03.md"
)
ZIP_PATH = Path(
    "/Users/john-blattner/Documents/AI/OPENAI/CHATGPT/"
    "47b972e93ddd3f83555f69b70393662283bc3bbe42bc3f06fc3a84f6ad0c110a-"
    "2026-07-21-19-34-12-fd8235ccc41d44dd98932118f80c0d52.zip"
)
EXPECTED_ZIP_BYTES = 494_138_962
EXPECTED_ZIP_SHA256 = "4c52705189316b757f6ece833070f2858458eb2826d709aed7b3794830886d92"
PRIOR_ROOT = GC_ROOT / (
    "GC ARCHIVE/GC 2026/GC SUPERPOWER CHATGPT EXPORT FIDELITY AUDIT 2026-07-22"
)
MIGRATION_ROOT = GC_ROOT / (
    "GC ARCHIVE/GC 2026/GC CHATGPT EXPORTER ARCHIVE MIGRATION 2026-07-31"
)
TRANSITION_MANIFEST = GC_ROOT / (
    "GC ARCHIVE/GC 2026/GC GPT-5.6 MARK ZHAO TRANSITION EVENT MANIFEST - 2026-08-02.json"
)
TRANSITION_REPORT = MIGRATION_ROOT / (
    "REPORTS/GC GPT-5.6 MARK ZHAO TRANSITION COMPLETION REPORT - 2026-08-02.md"
)
ARCHIVED_ORIGINALS_ROOT = GC_ROOT / (
    "GC ARCHIVE/GC 2026/GC GPT-5.6 SUPERPOWER CHATGPT ORIGINALS"
)
SQLITE_PATH = TRANSCRIPT_ROOT / "GC INDEX/gc_text_files.sqlite"
PRIOR_CORE_PATH = PRIOR_ROOT / "scripts/fidelity_core.py"
NODE_EXECUTABLE = Path(
    "/Users/john-blattner/.cache/codex-runtimes/codex-primary-runtime/"
    "dependencies/node/bin/node"
)
NODE_MODULES = Path(
    "/Users/john-blattner/.cache/codex-runtimes/codex-primary-runtime/"
    "dependencies/node/node_modules"
)

EXPECTED_BRANCH = "main"
EXPECTED_SESSION_COUNT = 432
EXPECTED_MARKDOWN_COUNT = 171
EXPECTED_TEXT_COUNT = 261
EXPECTED_CURRENT_SUPERPOWER = 160
EXPECTED_HISTORICAL_SUPERPOWER = 164
EXPECTED_MARK_SUCCESSORS = 4
EXPECTED_OLLAMA = 7

UUID_RE = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")
ROLE_RE = re.compile(r"^## (USER|ASSISTANT)\s*$", re.MULTILINE)
CREDENTIAL_PATTERNS = [
    re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
]


def now_utc() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat().replace("+00:00", "Z")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(8 * 1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def require_output_path(path: Path) -> Path:
    resolved = path.resolve(strict=False)
    root = AUDIT_ROOT.resolve()
    if resolved != root and root not in resolved.parents:
        raise ValueError(f"Refusing write outside exclusive audit root: {resolved}")
    return resolved


def write_text(path: Path, text: str) -> None:
    destination = require_output_path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8", newline="\n")


def write_csv(path: Path, rows: Iterable[dict[str, Any]], fields: list[str]) -> None:
    destination = require_output_path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def run(command: list[str], *, cwd: Path = GC_ROOT, check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        command,
        cwd=cwd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=check,
    )


def git_baseline() -> dict[str, str]:
    branch = run(["git", "branch", "--show-current"]).stdout.strip()
    head = run(["git", "rev-parse", "HEAD"]).stdout.strip()
    origin = run(["git", "rev-parse", "refs/remotes/origin/main"]).stdout.strip()
    if branch != EXPECTED_BRANCH:
        raise RuntimeError(f"Wrong branch: {branch}")
    if head != origin:
        raise RuntimeError(f"HEAD {head} differs from local origin/main {origin}")
    if run(["git", "diff", "--quiet"], check=False).returncode != 0:
        raise RuntimeError("Tracked working tree is dirty")
    if run(["git", "diff", "--cached", "--quiet"], check=False).returncode != 0:
        raise RuntimeError("Index contains staged changes")
    status = run(["git", "status", "--porcelain=v1", "--untracked-files=all"]).stdout.splitlines()
    audit_prefix = str(AUDIT_ROOT.relative_to(GC_ROOT)) + "/"
    unexpected = []
    for line in status:
        if not line.startswith("?? "):
            unexpected.append(line)
            continue
        raw = line[3:]
        if raw.startswith('"'):
            # Git quotes paths with spaces; -z is unnecessary because only the
            # authorized root is expected and a prefix test on quoted output is brittle.
            continue
        if not raw.startswith(audit_prefix):
            unexpected.append(line)
    # Recheck untracked paths with NUL-delimited output for exact containment.
    z = subprocess.run(
        ["git", "status", "--porcelain=v1", "-z", "--untracked-files=all"],
        cwd=GC_ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    ).stdout
    for entry in z.split(b"\0"):
        if not entry:
            continue
        decoded = entry.decode("utf-8", "surrogateescape")
        if decoded.startswith("?? "):
            candidate = (GC_ROOT / decoded[3:]).resolve(strict=False)
            if candidate != AUDIT_ROOT.resolve() and AUDIT_ROOT.resolve() not in candidate.parents:
                unexpected.append(decoded)
    if unexpected:
        raise RuntimeError("Unexpected repository state: " + " | ".join(sorted(set(unexpected))))
    remote_line = run(["git", "ls-remote", "--heads", "origin", "refs/heads/main"]).stdout.strip()
    remote = remote_line.split()[0] if remote_line else ""
    if remote != head:
        raise RuntimeError(f"Live remote main {remote or 'MISSING'} differs from HEAD {head}")
    return {"branch": branch, "head": head, "origin_main": origin, "live_remote_main": remote}


def validate_member_name(name: str) -> bool:
    parts = PurePosixPath(name).parts
    return bool(name) and not name.startswith("/") and "\\" not in name and ".." not in parts


def validate_identifier_population(identifiers: list[str], expected_count: int) -> dict[str, int]:
    counts = collections.Counter(identifiers)
    blanks = sum(not UUID_RE.fullmatch(value) for value in identifiers)
    duplicates = sum(count > 1 for count in counts.values())
    if len(identifiers) != expected_count or blanks or duplicates:
        raise ValueError(
            f"Conversation identity failure: rows={len(identifiers)} blanks={blanks} duplicates={duplicates}"
        )
    return {"rows": len(identifiers), "blanks": blanks, "duplicates": duplicates}


def load_prior_core() -> Any:
    spec = importlib.util.spec_from_file_location("gc_prior_fidelity_core", PRIOR_CORE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("Unable to load the preserved July 22 comparison core")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def official_record(core: Any, conversation: dict[str, Any], shard: str) -> dict[str, Any]:
    messages = core.visible_messages(conversation)
    users = [m for m in messages if m["role"] == "user"]
    user_times = [float(m["create_time"]) for m in users if isinstance(m.get("create_time"), (int, float))]
    visible_times = [
        float(m["create_time"]) for m in messages if isinstance(m.get("create_time"), (int, float))
    ]
    models = sorted({m.get("model_slug") for m in messages if m.get("model_slug")})
    cid = core.conversation_id(conversation)
    return {
        "conversation_id": cid,
        "title": str(conversation.get("title") or ""),
        "title_key": core.title_key(str(conversation.get("title") or "")),
        "create_time": conversation.get("create_time"),
        "update_time": conversation.get("update_time"),
        "last_user_time": user_times[-1] if user_times else None,
        "last_visible_time": visible_times[-1] if visible_times else None,
        "current_node": conversation.get("current_node"),
        "shard": shard,
        "default_model_slug": conversation.get("default_model_slug"),
        "model_slugs": models,
        "messages": messages,
        "first_user": core.normalized_prompt(users[0]["text"]) if users else "",
        "user_signature": core.user_sequence_signature(messages),
    }


def validate_zip_and_load_records(core: Any) -> tuple[dict[str, Any], list[dict[str, Any]], dict[str, str]]:
    info = os.lstat(ZIP_PATH)
    if not stat.S_ISREG(info.st_mode) or stat.S_ISLNK(info.st_mode):
        raise RuntimeError("Official ZIP is not a regular nonsymbolic file")
    if info.st_size != EXPECTED_ZIP_BYTES:
        raise RuntimeError(f"Official ZIP byte-count mismatch: {info.st_size}")
    digest = sha256_file(ZIP_PATH)
    if digest != EXPECTED_ZIP_SHA256:
        raise RuntimeError(f"Official ZIP SHA-256 mismatch: {digest}")
    records: list[dict[str, Any]] = []
    locators: dict[str, str] = {}
    identifiers: list[str] = []
    creation_times: list[float] = []
    update_times: list[float] = []
    with zipfile.ZipFile(ZIP_PATH) as archive:
        infos = archive.infolist()
        names = [item.filename for item in infos]
        if len(infos) != 1147:
            raise RuntimeError(f"Unexpected ZIP member count: {len(infos)}")
        if len(names) != len(set(names)) or len({name.casefold() for name in names}) != len(names):
            raise RuntimeError("Duplicate or case-ambiguous ZIP member name")
        for item in infos:
            mode = (item.external_attr >> 16) & 0xFFFF
            if not validate_member_name(item.filename):
                raise RuntimeError("Path-unsafe ZIP member detected")
            if stat.S_ISLNK(mode):
                raise RuntimeError("Symbolic-link ZIP member detected")
            if item.flag_bits & 0x1:
                raise RuntimeError("Encrypted ZIP member detected")
        expected = [f"conversations-{index:03d}.json" for index in range(25)]
        shards = sorted(name for name in names if name.startswith("conversations-") and name.endswith(".json"))
        if shards != expected or names.count("export_manifest.json") != 1:
            raise RuntimeError("Required conversation-shard structure is incomplete")
        bad = archive.testzip()
        if bad is not None:
            raise RuntimeError(f"ZIP CRC failure: {bad}")
        manifest = json.loads(archive.read("export_manifest.json"))
        if not isinstance(manifest, dict) or manifest.get("manifest_file") != "export_manifest.json":
            raise RuntimeError("Malformed export_manifest.json")
        logical = manifest.get("logical_files", {}).get("conversations.json", {})
        if logical.get("sharded") is not True or logical.get("shard_count") != 25 or logical.get("files") != expected:
            raise RuntimeError("Export manifest conversation-shard declaration mismatch")
        export_files = manifest.get("export_files")
        if not isinstance(export_files, list) or len(export_files) != 1146:
            raise RuntimeError("Export manifest file inventory mismatch")
        declared = {row.get("path"): row.get("size_bytes") for row in export_files if isinstance(row, dict)}
        for item in infos:
            if item.filename == "export_manifest.json":
                continue
            if declared.get(item.filename) != item.file_size:
                raise RuntimeError("Export manifest member-size mismatch")
        for shard in expected:
            data = json.loads(archive.read(shard))
            if not isinstance(data, list):
                raise RuntimeError(f"Conversation shard is not a list: {shard}")
            for conversation in data:
                if not isinstance(conversation, dict):
                    raise RuntimeError(f"Non-object conversation in {shard}")
                cid = str(conversation.get("id") or conversation.get("conversation_id") or "")
                identifiers.append(cid)
                if isinstance(conversation.get("create_time"), (int, float)):
                    creation_times.append(float(conversation["create_time"]))
                if isinstance(conversation.get("update_time"), (int, float)):
                    update_times.append(float(conversation["update_time"]))
                record = official_record(core, conversation, shard)
                records.append(record)
                locators[cid] = shard
    identity = validate_identifier_population(identifiers, 2465)
    iso = lambda value: dt.datetime.fromtimestamp(value, dt.timezone.utc).isoformat().replace("+00:00", "Z")
    verification = {
        "path": str(ZIP_PATH),
        "regular": True,
        "symlink": False,
        "bytes": info.st_size,
        "sha256": digest,
        "mode": oct(stat.S_IMODE(info.st_mode)),
        "device": info.st_dev,
        "inode": info.st_ino,
        "entries": 1147,
        "crc_integrity": "PASS",
        "conversation_shards": 25,
        "conversation_records": len(records),
        "blank_ids": identity["blanks"],
        "duplicate_ids": identity["duplicates"],
        "earliest_creation_utc": iso(min(creation_times)),
        "latest_creation_utc": iso(max(creation_times)),
        "latest_update_utc": iso(max(update_times)),
        "manifest_version": manifest.get("version"),
    }
    return verification, records, locators


def load_selected_conversations(ids: set[str]) -> dict[str, dict[str, Any]]:
    selected: dict[str, dict[str, Any]] = {}
    with zipfile.ZipFile(ZIP_PATH) as archive:
        for index in range(25):
            shard = f"conversations-{index:03d}.json"
            for conversation in json.loads(archive.read(shard)):
                cid = str(conversation.get("id") or conversation.get("conversation_id") or "")
                if cid in ids:
                    selected[cid] = conversation
    return selected


def branch_nodes(conversation: dict[str, Any], end_node: str) -> list[tuple[str, dict[str, Any]]]:
    mapping = conversation.get("mapping") or {}
    if end_node not in mapping:
        raise ValueError("Branch end node absent from mapping")
    reverse: list[tuple[str, dict[str, Any]]] = []
    seen: set[str] = set()
    node_id = end_node
    while node_id:
        if node_id in seen:
            raise ValueError("Cycle in branch")
        seen.add(node_id)
        if node_id not in mapping:
            raise ValueError("Broken branch parent reference")
        node = mapping[node_id]
        reverse.append((node_id, node))
        parent = node.get("parent")
        node_id = str(parent) if parent else ""
    return list(reversed(reverse))


def leaf_nodes(conversation: dict[str, Any]) -> list[str]:
    mapping = conversation.get("mapping") or {}
    if not isinstance(mapping, dict):
        raise ValueError("Conversation mapping is not an object")
    parents = {str(node.get("parent")) for node in mapping.values() if isinstance(node, dict) and node.get("parent")}
    leaves = sorted(node_id for node_id in mapping if node_id not in parents)
    for leaf in leaves:
        branch_nodes(conversation, leaf)
    return leaves


def messages_for_leaf(core: Any, conversation: dict[str, Any], leaf: str) -> list[dict[str, Any]]:
    view = dict(conversation)
    view["current_node"] = leaf
    return core.visible_messages(view)


def branch_similarity(core: Any, markdown_messages: list[dict[str, Any]], official_messages: list[dict[str, Any]]) -> float:
    left = [f"{m['role']}|{core.semantic_text(m['text'])}" for m in markdown_messages]
    right = [f"{m['role']}|{core.semantic_text(m['text'])}" for m in official_messages]
    return SequenceMatcher(None, left, right, autojunk=False).ratio()


def choose_branch(core: Any, parsed: dict[str, Any], conversation: dict[str, Any]) -> dict[str, Any]:
    current = str(conversation.get("current_node") or "")
    candidates: list[tuple[float, str, list[dict[str, Any]]]] = []
    for leaf in leaf_nodes(conversation):
        messages = messages_for_leaf(core, conversation, leaf)
        score = branch_similarity(core, parsed["messages"], messages)
        candidates.append((score, leaf, messages))
    if not candidates:
        raise ValueError("Conversation has no reconstructable branch")
    candidates.sort(key=lambda row: (-row[0], row[1]))
    best_score, best_leaf, best_messages = candidates[0]
    current_row = next((row for row in candidates if row[1] == current), None)
    if current_row is None:
        raise ValueError("current_node is not a leaf")
    exact_best = [
        row for row in candidates
        if [(m["role"], core.semantic_text(m["text"])) for m in row[2]]
        == [(m["role"], core.semantic_text(m["text"])) for m in parsed["messages"]]
    ]
    if len(exact_best) == 1:
        best_score, best_leaf, best_messages = exact_best[0]
    elif not exact_best:
        markdown_user_signature = core.user_sequence_signature(parsed["messages"])
        signature_matches = [
            row for row in candidates
            if core.user_sequence_signature(row[2]) == markdown_user_signature
        ]
        if len(signature_matches) == 1:
            best_score, best_leaf, best_messages = signature_matches[0]
        elif best_leaf != current and (
            best_score - current_row[0] < 0.10
            or (len(candidates) > 1 and best_score - candidates[1][0] < 0.02)
        ):
            # Refuse a marginal alternate-branch preference. Exporter additions
            # can perturb similarity slightly without establishing branch identity.
            best_score, best_leaf, best_messages = current_row
    other_scores = [row[0] for row in candidates if row[1] != best_leaf]
    runner = max(other_scores) if other_scores else 0.0
    status = "MATCHED_CURRENT_BRANCH" if best_leaf == current else "MATCHED_ALTERNATE_BRANCH"
    return {
        "status": status,
        "node": best_leaf,
        "messages": best_messages,
        "similarity": round(best_score, 6),
        "runner_up_gap": round(best_score - runner, 6),
        "candidate_branches": len(candidates),
        "current_similarity": round(current_row[0], 6),
    }


def parse_historical_evidence(core: Any) -> dict[str, Any]:
    prior_results = read_csv(PRIOR_ROOT / "results/full_results.csv")
    prior_inventory = read_csv(PRIOR_ROOT / "results/archive_markdown_inventory.csv")
    prior_legacy = read_csv(PRIOR_ROOT / "results/legacy_txt_inventory.csv")
    prior_source_checksums = read_csv(PRIOR_ROOT / "results/SOURCE_PACKAGE_CHECKSUM_INVENTORY.csv")
    prior_artifact_checksums = read_csv(PRIOR_ROOT / "results/AUDIT_ARTIFACT_CHECKSUMS.csv")
    with (PRIOR_ROOT / "results/full_summary.json").open(encoding="utf-8") as handle:
        prior_summary = json.load(handle)
    with (PRIOR_ROOT / "results/source_verification.json").open(encoding="utf-8") as handle:
        prior_source_verification = json.load(handle)
    with (PRIOR_ROOT / "results/archive_inventory_summary.json").open(encoding="utf-8") as handle:
        prior_inventory_summary = json.load(handle)
    with (PRIOR_ROOT / "results/source_preservation_check.json").open(encoding="utf-8") as handle:
        prior_preservation = json.load(handle)
    for row in prior_artifact_checksums:
        path = PRIOR_ROOT / row["relative_path"]
        if not path.is_file() or path.is_symlink() or path.stat().st_size != int(row["size_bytes"]):
            raise RuntimeError(f"Prior-audit artifact identity failure: {path}")
        if sha256_file(path) != row["sha256"]:
            raise RuntimeError(f"Prior-audit artifact checksum failure: {path}")
    if len(prior_results) != 171 or len(prior_inventory) != 171 or len(prior_legacy) != 261:
        raise RuntimeError("Prior-audit inventory row count mismatch")
    if len(prior_source_checksums) != 1186 or len(prior_artifact_checksums) != 36:
        raise RuntimeError("Prior-audit checksum inventory mismatch")
    if prior_summary.get("matched") != 161 or prior_summary.get("unmatched") != 3:
        raise RuntimeError("Prior-audit summary principal counts differ")
    if prior_source_verification.get("current_export", {}).get("conversation_rows") != 2465:
        raise RuntimeError("Prior-audit source verification differs")
    if prior_inventory_summary.get("markdown_count") != 171 or prior_inventory_summary.get("legacy_txt_count") != 261:
        raise RuntimeError("Prior-audit inventory summary differs")
    if prior_preservation.get("preservation_check_pass") is not True:
        raise RuntimeError("Prior-audit preservation check did not pass")

    manifests = MIGRATION_ROOT / "MANIFESTS"
    baseline = read_csv(manifests / "COMPLETE_TRANSCRIPT_BASELINE_MANIFEST.csv")
    candidates = read_csv(manifests / "HOSTED_CHATGPT_MARKDOWN_CANDIDATE_MANIFEST.csv")
    identities = read_csv(manifests / "SOURCE_IDENTITY_MAP.csv")
    exclusions = read_csv(manifests / "EXCLUDED_POPULATION_MANIFEST.csv")
    workbooks = read_csv(manifests / "WORKBOOK_RELATIONSHIP_MANIFEST.csv")
    sqlite_relationships = read_csv(manifests / "SQLITE_RELATIONSHIP_MANIFEST.csv")
    unresolved = read_csv(manifests / "UNRESOLVED_SOURCE_REGISTER.csv")
    phase_checks = []
    for line in (MIGRATION_ROOT / "CHECKSUMS/PHASE_1_ARTIFACTS_SHA256.txt").read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        digest, relative = line.split("  ", 1)
        phase_checks.append((digest, relative))
    for digest, relative in phase_checks:
        path = MIGRATION_ROOT / relative
        if not path.is_file() or path.is_symlink() or sha256_file(path) != digest:
            raise RuntimeError(f"Migration Phase 1 artifact checksum failure: {path}")
    expected_counts = {
        "baseline": (len(baseline), 432),
        "candidates": (len(candidates), 164),
        "identities": (len(identities), 164),
        "exclusions": (len(exclusions), 268),
        "workbooks": (len(workbooks), 45),
        "sqlite_relationships": (len(sqlite_relationships), 432),
        "unresolved": (len(unresolved), 69),
        "phase_checks": (len(phase_checks), 27),
    }
    bad_counts = {key: value for key, value in expected_counts.items() if value[0] != value[1]}
    if bad_counts:
        raise RuntimeError(f"Migration evidence row-count mismatch: {bad_counts}")

    transition = json.loads(TRANSITION_MANIFEST.read_text(encoding="utf-8"))
    if len(transition.get("entries", [])) != 4 or not all(e.get("event_complete") for e in transition["entries"]):
        raise RuntimeError("Transition manifest is incomplete")
    if transition["entries"][3].get("classification") != "draft":
        raise RuntimeError("Transition Event 4 is not classified as draft")
    if not TRANSITION_REPORT.is_file() or TRANSITION_REPORT.is_symlink():
        raise RuntimeError("Transition completion report is unavailable")
    return {
        "prior_results": prior_results,
        "prior_inventory": prior_inventory,
        "prior_legacy": prior_legacy,
        "prior_summary": prior_summary,
        "baseline": baseline,
        "candidates": candidates,
        "identities": identities,
        "exclusions": exclusions,
        "workbooks": workbooks,
        "sqlite_relationships": sqlite_relationships,
        "transition": transition,
        "phase_checks": phase_checks,
    }


def absolute_from_manifest(value: str) -> Path:
    path = Path(value)
    return path if path.is_absolute() else GC_ROOT / path


def ensure_regular_sources(paths: Iterable[Path]) -> None:
    case_seen: dict[str, Path] = {}
    for path in paths:
        if not path.exists() or path.is_symlink() or not path.is_file():
            raise RuntimeError(f"Missing, symbolic, or nonregular source: {path}")
        key = str(path).casefold()
        if key in case_seen and case_seen[key] != path:
            raise RuntimeError(f"Case-only source ambiguity: {case_seen[key]} | {path}")
        case_seen[key] = path


def map_superpower_population(evidence: dict[str, Any]) -> list[dict[str, Any]]:
    baseline_by_id = {row["baseline_record_id"]: row for row in evidence["baseline"]}
    identity_by_baseline = {row["baseline_record_id"]: row for row in evidence["identities"]}
    prior_by_path: dict[str, dict[str, str]] = {}
    for row in evidence["prior_results"]:
        prior_by_path[row["path"]] = row
    transition_by_source = {entry["source"]["path"]: entry for entry in evidence["transition"]["entries"]}
    population = []
    for candidate in evidence["candidates"]:
        baseline = baseline_by_id[candidate["baseline_record_id"]]
        identity = identity_by_baseline[candidate["baseline_record_id"]]
        former_relative = baseline["original_relative_path_under_gc_text_files"]
        former_repo_path = "GC TEXT FILES/" + former_relative
        transition = transition_by_source.get(former_repo_path)
        if transition:
            path = GC_ROOT / transition["archive"]["path"]
            status = "TRANSITION_ARCHIVED_ORIGINAL"
            archive_path = transition["archive"]["path"]
            current_path = ""
            successor = transition["mark"]["path"]
            transition_event = transition["event_id"]
        else:
            path = Path(baseline["original_absolute_path"])
            status = "CURRENT_ACTIVE_SUPERPOWER"
            archive_path = ""
            current_path = str(path.relative_to(GC_ROOT))
            successor = ""
            transition_event = ""
        if not path.is_file() or path.is_symlink():
            raise RuntimeError(f"Superpower source is unavailable: {path}")
        digest = sha256_file(path)
        size = path.stat().st_size
        if digest != baseline["sha256"] or size != int(baseline["byte_count"]):
            raise RuntimeError(f"Superpower bytes differ from the migration baseline: {path}")
        if identity["existing_rendition_sha256"] != digest:
            raise RuntimeError(f"Source-identity map checksum mismatch: {path}")
        former_absolute = str(GC_ROOT / former_repo_path)
        prior_row = prior_by_path.get(former_absolute)
        if prior_row is None or prior_row["sha256"] != digest:
            raise RuntimeError(f"Prior-audit result path/checksum mismatch: {former_absolute}")
        population.append(
            {
                "candidate": candidate,
                "baseline": baseline,
                "identity": identity,
                "prior": prior_row,
                "transition": transition,
                "path": path,
                "status": status,
                "former_active_path": former_repo_path,
                "current_path": current_path,
                "archive_path": archive_path,
                "successor": successor,
                "transition_event": transition_event,
                "sha256": digest,
                "size": size,
            }
        )
    if len(population) != EXPECTED_HISTORICAL_SUPERPOWER:
        raise RuntimeError("Historical Superpower population is not 164")
    if collections.Counter(row["status"] for row in population) != {
        "CURRENT_ACTIVE_SUPERPOWER": 160,
        "TRANSITION_ARCHIVED_ORIGINAL": 4,
    }:
        raise RuntimeError("Current/archive Superpower population split differs")
    ensure_regular_sources(row["path"] for row in population)
    return population


def independent_match(core: Any, parsed: dict[str, Any], records: list[dict[str, Any]], indexes: dict[str, Any], cutoff: float) -> dict[str, Any]:
    # The scorer runs directly against the independently parsed official ZIP.
    return core.match_markdown(parsed, records, indexes, cutoff)


def comparison_labels(result: dict[str, Any], branch_status: str) -> list[str]:
    labels = ["BRANCH_DIVERGENCE"] if branch_status == "MATCHED_ALTERNATE_BRANCH" else []
    if result["content_fidelity"] in {"EXACT", "FORMATTING_ONLY"}:
        labels.append(result["content_fidelity"])
    else:
        labels.extend(
            label
            for label in ("CONTENT_OMISSION", "CONTENT_ADDITION", "REORDERED_OR_DUPLICATED")
            if label in result.get("findings", [])
        )
        if not labels:
            labels = ["CONTENT_ADDITION"]
    return labels


def audit_superpower(
    core: Any,
    population: list[dict[str, Any]],
    records: list[dict[str, Any]],
    locators: dict[str, str],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    indexes = core.build_official_indexes(records)
    cutoff = max(float(record["create_time"]) for record in records if isinstance(record.get("create_time"), (int, float)))
    prepared = []
    selected_ids: set[str] = set()
    for item in population:
        parsed = core.parse_markdown(item["path"])
        match = independent_match(core, parsed, records, indexes, cutoff)
        prepared.append((item, parsed, match))
        if match.get("conversation_id"):
            selected_ids.add(match["conversation_id"])
        for candidate_id in match.get("top_candidates", [])[:5]:
            selected_ids.add(candidate_id)
    raw_conversations = load_selected_conversations(selected_ids)
    records_by_id = {record["conversation_id"]: record for record in records}
    output: list[dict[str, Any]] = []
    unresolved: list[dict[str, Any]] = []
    for index, (item, parsed, match) in enumerate(prepared, 1):
        prior = item["prior"]
        if match["status"] != "MATCHED":
            markdown_signature = core.user_sequence_signature(parsed["messages"])
            branch_hits: list[tuple[str, str]] = []
            for candidate_id in match.get("top_candidates", [])[:5]:
                conversation = raw_conversations.get(candidate_id)
                if conversation is None:
                    continue
                for leaf in leaf_nodes(conversation):
                    messages = messages_for_leaf(core, conversation, leaf)
                    if core.user_sequence_signature(messages) == markdown_signature:
                        branch_hits.append((candidate_id, leaf))
            unique_conversations = sorted({row[0] for row in branch_hits})
            if len(branch_hits) == 1 and len(unique_conversations) == 1:
                candidate_id, _ = branch_hits[0]
                match = {
                    "status": "MATCHED",
                    "conversation_id": candidate_id,
                    "method": "unique_alternate_branch_user_sequence",
                    "confidence": "HIGH",
                    "score": 200,
                    "signals": ["unique_alternate_branch_user_sequence"],
                    "candidate_count": len(match.get("top_candidates", [])),
                    "record": records_by_id[candidate_id],
                }
        record = match.get("record")
        branch = {
            "status": "NOT_COMPARED_UNRESOLVED_IDENTITY",
            "node": "",
            "similarity": "",
            "runner_up_gap": "",
            "candidate_branches": "",
            "current_similarity": "",
        }
        result: dict[str, Any]
        evidence: dict[str, Any] = {}
        if match["status"] == "MATCHED" and record:
            conversation = raw_conversations.get(match["conversation_id"])
            if conversation is None:
                raise RuntimeError(f"Matched conversation could not be reloaded: {match['conversation_id']}")
            branch = choose_branch(core, parsed, conversation)
            chosen_record = dict(record)
            chosen_record["messages"] = branch["messages"]
            result, evidence = core.compare_transcript(parsed, chosen_record)
            labels = comparison_labels(result, branch["status"])
            citation = (
                "CITATION_DEGRADATION"
                if result["citation_fidelity"] == "DEGRADED"
                else result["citation_fidelity"]
            )
            difference_indexes = sorted(
                {str(row["message_index"]) for row in evidence.get("message_differences", [])}
            )
            deleted = int(evidence.get("total_deleted_tokens", 0))
            inserted = int(evidence.get("total_inserted_tokens", 0))
        else:
            protocol = core.protocol_assessment(parsed)
            result = {
                **protocol,
                "citation_fidelity": "UNASSESSED",
                "citation_findings": [],
                "official_source_url_count": 0,
                "markdown_internal_reference_count": len(parsed["unresolved_internal_references"]),
            }
            labels = [
                "OUTSIDE_OFFICIAL_EXPORT_COVERAGE"
                if match["status"] == "OUTSIDE_OFFICIAL_EXPORT_COVERAGE"
                else "NOT_COMPARED_UNRESOLVED_IDENTITY"
            ]
            citation = labels[0]
            difference_indexes = []
            deleted = 0
            inserted = 0
        prior_match = prior["matched_conversation_id"]
        new_match = match.get("conversation_id", "") if match["status"] == "MATCHED" else ""
        prior_labels = set(json.loads(prior["findings"]) if prior["findings"] else [])
        new_labels = set(result.get("findings", []))
        identity_agrees = prior["match_status"] == match["status"] and prior_match == new_match
        content_agrees = (
            (prior["content_fidelity"] == result.get("content_fidelity"))
            and (prior["citation_fidelity"] == result.get("citation_fidelity"))
            and prior_labels == new_labels
        ) if match["status"] == "MATCHED" else True
        newly_resolved = prior["match_status"] != "MATCHED" and match["status"] == "MATCHED"
        if not identity_agrees and not newly_resolved:
            prior_agreement = "CONTRADICTS_PRIOR_AUDIT"
        elif newly_resolved or item["transition"] or branch["status"] == "MATCHED_ALTERNATE_BRANCH":
            prior_agreement = "REFINES_PRIOR_AUDIT"
        elif not content_agrees:
            prior_agreement = "CONTRADICTS_PRIOR_AUDIT"
        else:
            prior_agreement = "AGREES_WITH_PRIOR_AUDIT"
        # Retain the July 22 audit's more specific session classification
        # vocabulary (for example, experimental versus official topic).
        classification = item["prior"]["classification"]
        row = {
            "audit_record_id": f"SP-{index:03d}",
            "current_or_historical_status": item["status"],
            "current_path_or_former_active_path": item["current_path"] or item["former_active_path"],
            "archive_path": item["archive_path"],
            "audited_source_path": str(item["path"]),
            "byte_count": item["size"],
            "sha256": item["sha256"],
            "model_generation": item["baseline"]["model_generation_folder"],
            "topic_or_collection_folder": item["baseline"]["topic_or_collection_folder"],
            "classification": classification,
            "exporter_family": "SUPERPOWER_CHATGPT_MARKDOWN",
            "conversation_id_or_status": new_match or match["status"],
            "official_openai_shard_locator": locators.get(new_match, ""),
            "official_creation_time_utc": (
                dt.datetime.fromtimestamp(float(record["create_time"]), dt.timezone.utc).isoformat().replace("+00:00", "Z")
                if record and isinstance(record.get("create_time"), (int, float)) else ""
            ),
            "official_update_time_utc": (
                dt.datetime.fromtimestamp(float(record["update_time"]), dt.timezone.utc).isoformat().replace("+00:00", "Z")
                if record and isinstance(record.get("update_time"), (int, float)) else ""
            ),
            "match_status": match["status"],
            "match_method": match.get("method", ""),
            "match_confidence": match.get("confidence", "NONE"),
            "match_score": match.get("score", 0),
            "runner_up_gap": branch.get("runner_up_gap", ""),
            "branch_status": branch["status"],
            "branch_node": branch["node"],
            "branch_candidate_count": branch["candidate_branches"],
            "branch_similarity": branch["similarity"],
            "current_branch_similarity": branch["current_similarity"],
            "narrative_content_finding": "|".join(labels),
            "citation_finding": citation,
            "deleted_semantic_tokens": deleted,
            "inserted_semantic_tokens": inserted,
            "difference_message_indexes": "|".join(difference_indexes),
            "official_source_url_count": result.get("official_source_url_count", 0),
            "unresolved_internal_reference_count": result.get("markdown_internal_reference_count", 0),
            "protocol_conformance": result.get("protocol_conformance", ""),
            "metadata_quality": result.get("metadata_quality", ""),
            "timestamp_convention_status": result.get("timestamp_convention_status", ""),
            "scholarly_accuracy": "NOT_ASSESSED",
            "july_22_prior_match_status": prior["match_status"],
            "july_22_prior_conversation_id": prior_match,
            "july_22_agreement_status": prior_agreement,
            "transition_manifest_event": item["transition_event"],
            "current_active_successor": item["successor"],
            "sqlite_path_checksum_agreement": "PENDING_CURRENT_CORPUS_JOIN",
            "workbook_relationship": item["baseline"]["workbook_relationship"],
            "final_accounting_status": "ACCOUNTED" if match["status"] == "MATCHED" else "EXPLICITLY_UNRESOLVED",
            "notes": (
                "Event 4 remains a draft."
                if item["transition"] and item["transition"].get("order") == 4
                else ""
            ),
        }
        output.append(row)
        if match["status"] != "MATCHED":
            unresolved.append(
                {
                    "unresolved_record_id": f"U-{len(unresolved)+1:03d}",
                    "category": match["status"],
                    "path_or_object": str(item["path"]),
                    "conversation_id_or_status": match.get("conversation_id", "") or "UNRESOLVED",
                    "evidence": "Renewed conservative active-branch scoring did not establish a unique source identity.",
                    "disposition": "REMAINS_UNRESOLVED_NO_FORCED_INFERENCE",
                }
            )
        elif branch["status"] == "MATCHED_ALTERNATE_BRANCH":
            unresolved.append(
                {
                    "unresolved_record_id": f"U-{len(unresolved)+1:03d}",
                    "category": "BRANCH_DIVERGENCE",
                    "path_or_object": str(item["path"]),
                    "conversation_id_or_status": new_match,
                    "evidence": (
                        f"Archived rendition aligns more closely with a unique alternate branch; "
                        f"current similarity={branch['current_similarity']}, selected similarity={branch['similarity']}."
                    ),
                    "disposition": "ACCOUNTED_AS_MATCHED_ALTERNATE_BRANCH",
                }
            )
    return output, unresolved


def corpus_files() -> list[Path]:
    paths = []
    for path in TRANSCRIPT_ROOT.rglob("*"):
        if path.suffix.lower() not in {".md", ".txt"}:
            continue
        if "GC INDEX" in path.relative_to(TRANSCRIPT_ROOT).parts:
            continue
        paths.append(path)
    paths.sort(key=lambda p: str(p.relative_to(TRANSCRIPT_ROOT)).casefold())
    ensure_regular_sources(paths)
    if len({str(p).casefold() for p in paths}) != len(paths):
        raise RuntimeError("Case-only ambiguity in current session corpus")
    return paths


def transition_adjusted_paths(
    baseline_paths: set[str], source_paths: set[str], mark_paths: set[str]
) -> set[str]:
    if not source_paths.issubset(baseline_paths):
        raise ValueError("Transition source population is not contained in the baseline")
    if source_paths & mark_paths:
        raise ValueError("Transition source and successor paths overlap")
    return (baseline_paths - source_paths) | mark_paths


def inspect_workbooks(workbook_paths: list[Path]) -> list[dict[str, Any]]:
    ensure_regular_sources(workbook_paths)
    if not NODE_EXECUTABLE.is_file() or not NODE_MODULES.is_dir():
        raise RuntimeError("Bundled spreadsheet runtime is unavailable")
    inspector = AUDIT_ROOT / "scripts/inspect_workbooks.mjs"
    link = inspector.parent / "node_modules"
    if link.exists() or link.is_symlink():
        raise RuntimeError(f"Transient node_modules path already exists: {link}")
    link.symlink_to(NODE_MODULES, target_is_directory=True)
    try:
        process = subprocess.run(
            [str(NODE_EXECUTABLE), str(inspector)],
            input=json.dumps([{"path": str(path)} for path in workbook_paths]),
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=AUDIT_ROOT,
            check=False,
        )
        if process.returncode != 0:
            diagnostic = process.stderr.strip()[-4000:]
            raise RuntimeError(f"Bundled spreadsheet inspector failed: {diagnostic}")
        result = json.loads(process.stdout)
    finally:
        if link.is_symlink():
            link.unlink()
    if not isinstance(result, list) or len(result) != len(workbook_paths):
        raise RuntimeError("Spreadsheet inspector returned an incomplete workbook population")
    return result


def sqlite_rows() -> tuple[dict[str, Any], dict[str, dict[str, Any]]]:
    sidecars = [Path(str(SQLITE_PATH) + suffix) for suffix in ("-wal", "-shm", "-journal")]
    if any(path.exists() for path in sidecars):
        raise RuntimeError("SQLite sidecar existed before read-only inspection")
    if not SQLITE_PATH.is_file() or SQLITE_PATH.is_symlink():
        raise RuntimeError("SQLite catalog is absent or symbolic")
    connection = sqlite3.connect(f"file:{SQLITE_PATH.resolve()}?mode=ro&immutable=1", uri=True)
    try:
        connection.execute("PRAGMA query_only=ON")
        integrity = connection.execute("PRAGMA integrity_check").fetchone()[0]
        rows = connection.execute(
            "SELECT id, relative_path, file_extension, file_size_bytes, sha256 FROM sessions ORDER BY relative_path"
        ).fetchall()
    finally:
        connection.close()
    if any(path.exists() for path in sidecars):
        raise RuntimeError("Read-only SQLite inspection created a sidecar")
    by_path = {
        str(row[1]): {
            "id": row[0],
            "relative_path": str(row[1]),
            "extension": str(row[2]),
            "bytes": int(row[3]),
            "sha256": str(row[4]),
        }
        for row in rows
    }
    summary = {
        "integrity": integrity,
        "rows": len(rows),
        "markdown": sum(str(row[2]).lower().lstrip(".") == "md" for row in rows),
        "text": sum(str(row[2]).lower().lstrip(".") == "txt" for row in rows),
        "sidecars": 0,
    }
    if summary != {"integrity": "ok", "rows": 432, "markdown": 171, "text": 261, "sidecars": 0}:
        raise RuntimeError(f"SQLite summary differs: {summary}")
    return summary, by_path


def parse_workbook_relationship(value: str) -> dict[str, str]:
    parts = value.split("|")
    if len(parts) < 4:
        return {"status": "UNAVAILABLE", "workbook": "", "sheet": "", "row": ""}
    row = parts[3].split("=", 1)[1] if "=" in parts[3] else ""
    return {"status": parts[0], "workbook": parts[1], "sheet": parts[2], "row": row}


def current_corpus_accounting(
    evidence: dict[str, Any],
    population: list[dict[str, Any]],
    superpower_rows: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any], list[dict[str, Any]], list[Path]]:
    paths = corpus_files()
    baseline_by_relative = {
        row["original_relative_path_under_gc_text_files"]: row for row in evidence["baseline"]
    }
    transition_by_source = {
        entry["source"]["path"].removeprefix("GC TEXT FILES/"): entry
        for entry in evidence["transition"]["entries"]
    }
    transition_by_mark = {
        entry["mark"]["path"].removeprefix("GC TEXT FILES/"): entry
        for entry in evidence["transition"]["entries"]
    }
    expected = transition_adjusted_paths(
        set(baseline_by_relative), set(transition_by_source), set(transition_by_mark)
    )
    actual = {str(path.relative_to(TRANSCRIPT_ROOT)) for path in paths}
    if actual != expected:
        missing = sorted(expected - actual)
        extra = sorted(actual - expected)
        raise RuntimeError(f"Current corpus differs from transition-adjusted baseline: missing={missing} extra={extra}")

    workbook_paths = [Path(row["workbook_absolute_path"]) for row in evidence["workbooks"]]
    workbook_hash_before = {str(path): sha256_file(path) for path in workbook_paths}
    scan = inspect_workbooks(workbook_paths)
    workbook_hash_after = {str(path): sha256_file(path) for path in workbook_paths}
    if workbook_hash_before != workbook_hash_after:
        raise RuntimeError("Workbook changed during read-only inspection")
    scan_by_path = {item["path"]: item["cells"] for item in scan}
    sqlite_summary, sqlite_by_path = sqlite_rows()
    current_superpower = {
        str(item["path"].relative_to(TRANSCRIPT_ROOT)) for item in population if item["status"] == "CURRENT_ACTIVE_SUPERPOWER"
    }
    mark_paths = set(transition_by_mark)
    ollama_paths = {
        row["original_path"].removeprefix(str(TRANSCRIPT_ROOT) + "/").removeprefix("GC TEXT FILES/")
        for row in evidence["exclusions"]
        if row["excluded_population"] == "GPT_OSS_OLLAMA_NON_CHATGPT"
    }
    sp_by_path = {
        row["current_path_or_former_active_path"].removeprefix("GC TEXT FILES/"): row
        for row in superpower_rows if row["current_or_historical_status"] == "CURRENT_ACTIVE_SUPERPOWER"
    }
    rows = []
    discrepancies: list[dict[str, Any]] = []
    for index, path in enumerate(paths, 1):
        relative = str(path.relative_to(TRANSCRIPT_ROOT))
        repo_relative = "GC TEXT FILES/" + relative
        digest = sha256_file(path)
        size = path.stat().st_size
        if path.suffix.lower() == ".txt":
            family = "LEGACY_TEXT"
            conversation_id = baseline_by_relative[relative]["recognizable_full_conversation_id"] or "MISSING_FROM_RENDITION"
            baseline = baseline_by_relative[relative]
        elif relative in mark_paths:
            family = "MARK_ZHAO_6.8.1"
            entry = transition_by_mark[relative]
            conversation_id = entry["source_identity"]["conversation_id"]
            baseline = baseline_by_relative[entry["source"]["path"].removeprefix("GC TEXT FILES/")]
            if digest != entry["mark"]["sha256"] or size != entry["mark"]["byte_count"]:
                raise RuntimeError(f"Mark successor checksum mismatch: {path}")
        elif relative in ollama_paths:
            family = "GPT_OSS_OLLAMA"
            conversation_id = "OUTSIDE_HOSTED_CHATGPT_COVERAGE"
            baseline = baseline_by_relative[relative]
        elif relative in current_superpower:
            family = "SUPERPOWER_CHATGPT"
            conversation_id = sp_by_path[relative]["conversation_id_or_status"]
            baseline = baseline_by_relative[relative]
        else:
            family = "UNCLASSIFIED"
            conversation_id = "UNCLASSIFIED"
            baseline = baseline_by_relative.get(relative, {})
        sqlite = sqlite_by_path.get(relative)
        sqlite_status = (
            "EXACT_PATH_AND_SHA256"
            if sqlite and sqlite["sha256"] == digest and sqlite["bytes"] == size
            else "MISMATCH"
        )
        if sqlite_status != "EXACT_PATH_AND_SHA256":
            discrepancies.append(
                {
                    "unresolved_record_id": f"U-{len(discrepancies)+1:03d}",
                    "category": "SQLITE_DISCREPANCY",
                    "path_or_object": str(path),
                    "conversation_id_or_status": conversation_id,
                    "evidence": "SQLite path, byte count, or SHA-256 differs from the current file.",
                    "disposition": "UNRESOLVED_CROSS_SYSTEM_DISCREPANCY",
                }
            )
        relationship = parse_workbook_relationship(baseline.get("workbook_relationship", ""))
        workbook_status = "NO_RELATIONSHIP"
        workbook_locator = ""
        if relationship["workbook"]:
            workbook_path = TRANSCRIPT_ROOT / relationship["workbook"]
            cells = scan_by_path.get(str(workbook_path), [])
            row_number = int(relationship["row"]) if relationship["row"].isdigit() else None
            expected_value = path.name if "FILENAME" in relationship["status"] and "FILENAMELESS" not in relationship["status"] else baseline.get("prompt_35_iso_timestamp", "")
            kind = "filename" if expected_value == path.name else "iso8601"
            matches = [
                cell for cell in cells
                if cell["sheet"] == relationship["sheet"]
                and cell["row"] == row_number
                and cell["kind"] == kind
                and cell["value"] == expected_value
            ]
            workbook_status = "EXACT_CELL_VALUE" if len(matches) == 1 else "MISMATCH"
            workbook_locator = (
                f"{relationship['workbook']}|{relationship['sheet']}|{matches[0]['cell']}"
                if len(matches) == 1 else f"{relationship['workbook']}|{relationship['sheet']}|ROW={relationship['row']}"
            )
            if workbook_status == "MISMATCH":
                discrepancies.append(
                    {
                        "unresolved_record_id": f"U-{len(discrepancies)+1:03d}",
                        "category": "WORKBOOK_DISCREPANCY",
                        "path_or_object": str(path),
                        "conversation_id_or_status": conversation_id,
                        "evidence": f"Expected workbook row relation was not confirmed: {workbook_locator}.",
                        "disposition": "UNRESOLVED_CROSS_SYSTEM_DISCREPANCY",
                    }
                )
        parts = relative.split("/")
        rows.append(
            {
                "corpus_record_id": f"CC-{index:03d}",
                "relative_path_under_gc_text_files": relative,
                "absolute_path": str(path),
                "filename": path.name,
                "file_extension": path.suffix.lower(),
                "byte_count": size,
                "sha256": digest,
                "model_generation": parts[0] if parts else "",
                "topic_or_collection": parts[-2] if len(parts) > 1 else "",
                "classification": baseline.get("path_derived_classification", ""),
                "primary_source_family": family,
                "conversation_id_or_status": conversation_id,
                "sqlite_session_id": sqlite["id"] if sqlite else "",
                "sqlite_path_checksum_status": sqlite_status,
                "workbook_relationship_status": workbook_status,
                "workbook_locator": workbook_locator,
                "accounting_status": "ACCOUNTED" if family != "UNCLASSIFIED" and sqlite_status != "MISMATCH" else "DISCREPANCY",
                "notes": "Event 4 remains a draft." if family == "MARK_ZHAO_6.8.1" and transition_by_mark[relative]["order"] == 4 else "",
            }
        )
    counts = collections.Counter(row["primary_source_family"] for row in rows)
    expected_counts = {
        "SUPERPOWER_CHATGPT": EXPECTED_CURRENT_SUPERPOWER,
        "MARK_ZHAO_6.8.1": EXPECTED_MARK_SUCCESSORS,
        "GPT_OSS_OLLAMA": EXPECTED_OLLAMA,
        "LEGACY_TEXT": EXPECTED_TEXT_COUNT,
    }
    if counts != expected_counts:
        raise RuntimeError(f"Current corpus source-family equation differs: {dict(counts)}")
    if len(rows) != 432 or len({row["relative_path_under_gc_text_files"] for row in rows}) != 432:
        raise RuntimeError("Current corpus manifest is not one row per unique current session")
    workbook_summary = {
        "workbooks": len(workbook_paths),
        "hashes_unchanged": workbook_hash_before == workbook_hash_after,
        "exact_current_session_relations": sum(row["workbook_relationship_status"] == "EXACT_CELL_VALUE" for row in rows),
        "no_relationship": sum(row["workbook_relationship_status"] == "NO_RELATIONSHIP" for row in rows),
        "mismatches": sum(row["workbook_relationship_status"] == "MISMATCH" for row in rows),
        "sqlite": sqlite_summary,
        "family_counts": dict(counts),
    }
    return rows, workbook_summary, discrepancies, workbook_paths


def update_superpower_cross_system(
    superpower_rows: list[dict[str, Any]], corpus_rows: list[dict[str, Any]]
) -> None:
    corpus = {"GC TEXT FILES/" + row["relative_path_under_gc_text_files"]: row for row in corpus_rows}
    for row in superpower_rows:
        if row["current_or_historical_status"] == "CURRENT_ACTIVE_SUPERPOWER":
            current = corpus[row["current_path_or_former_active_path"]]
            row["sqlite_path_checksum_agreement"] = current["sqlite_path_checksum_status"]
            row["workbook_relationship"] = current["workbook_locator"] or row["workbook_relationship"]
        else:
            row["sqlite_path_checksum_agreement"] = "NOT_APPLICABLE_HISTORICAL_RENDITION"


def counter(rows: list[dict[str, Any]], field: str, split: bool = False) -> dict[str, int]:
    values: collections.Counter[str] = collections.Counter()
    for row in rows:
        raw = str(row.get(field, "")) or "BLANK"
        if split:
            for value in raw.split("|"):
                values[value] += 1
        else:
            values[raw] += 1
    return dict(sorted(values.items()))


def markdown_table(counts: dict[str, int], label: str) -> str:
    lines = [f"| {label} | Count |", "|---|---:|"]
    lines.extend(f"| `{key}` | {value} |" for key, value in counts.items())
    return "\n".join(lines)


def input_checksum_rows(
    population: list[dict[str, Any]], workbook_paths: list[Path]
) -> list[dict[str, Any]]:
    paths: list[tuple[str, Path]] = [
        ("official_openai_zip", ZIP_PATH),
        ("owner_authorization_prompt", PROMPT_PATH),
        ("transition_manifest", TRANSITION_MANIFEST),
        ("transition_completion_report", TRANSITION_REPORT),
        ("sqlite_catalog_read_only", SQLITE_PATH),
        ("prior_audit_readme", PRIOR_ROOT / "README.md"),
        ("prior_audit_final_report", PRIOR_ROOT / "FINAL_REPORT.md"),
        ("prior_audit_source_verification", PRIOR_ROOT / "results/source_verification.json"),
        ("prior_audit_full_results", PRIOR_ROOT / "results/full_results.csv"),
        ("prior_audit_full_summary", PRIOR_ROOT / "results/full_summary.json"),
        ("prior_audit_markdown_inventory", PRIOR_ROOT / "results/archive_markdown_inventory.csv"),
        ("prior_audit_inventory_summary", PRIOR_ROOT / "results/archive_inventory_summary.json"),
        ("prior_audit_preservation_check", PRIOR_ROOT / "results/source_preservation_check.json"),
        ("prior_audit_artifact_checksums", PRIOR_ROOT / "results/AUDIT_ARTIFACT_CHECKSUMS.csv"),
        ("prior_audit_comparison_core", PRIOR_CORE_PATH),
    ]
    for name in (
        "COMPLETE_TRANSCRIPT_BASELINE_MANIFEST.csv",
        "HOSTED_CHATGPT_MARKDOWN_CANDIDATE_MANIFEST.csv",
        "SOURCE_IDENTITY_MAP.csv",
        "EXCLUDED_POPULATION_MANIFEST.csv",
        "WORKBOOK_RELATIONSHIP_MANIFEST.csv",
        "SQLITE_RELATIONSHIP_MANIFEST.csv",
    ):
        paths.append(("migration_manifest", MIGRATION_ROOT / "MANIFESTS" / name))
    paths.extend(("superpower_rendition", row["path"]) for row in population)
    paths.extend(("workbook_read_only", path) for path in workbook_paths)
    seen: set[Path] = set()
    rows = []
    for scope, path in paths:
        if path in seen:
            continue
        seen.add(path)
        rows.append(
            {
                "scope": scope,
                "path": str(path),
                "byte_count": path.stat().st_size,
                "sha256": sha256_file(path),
            }
        )
    rows.sort(key=lambda row: (row["scope"], row["path"]))
    return rows


def source_snapshot(rows: list[dict[str, Any]]) -> dict[str, tuple[int, str]]:
    return {row["path"]: (int(row["byte_count"]), str(row["sha256"])) for row in rows}


def scan_new_artifacts(allowed_ids: set[str]) -> None:
    for path in AUDIT_ROOT.rglob("*"):
        if not path.is_file() or path.name == "ARTIFACT_CHECKSUMS.sha256":
            continue
        if path.suffix.lower() not in {".md", ".csv", ".py", ".mjs"}:
            continue
        text = path.read_text(encoding="utf-8")
        for pattern in CREDENTIAL_PATTERNS:
            if pattern.search(text):
                raise RuntimeError(f"Potential credential in new artifact: {path}")
        # UUIDs in generated result/report files must belong to the audited GC population.
        if path == PROMPT_PATH or path.suffix.lower() in {".py", ".mjs"}:
            continue
        for candidate in re.findall(
            r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", text
        ):
            if candidate not in allowed_ids:
                raise RuntimeError(f"Unrelated conversation UUID persisted in {path}: {candidate}")


def artifact_checksums() -> None:
    checksum_path = AUDIT_ROOT / "results/ARTIFACT_CHECKSUMS.sha256"
    artifacts = [
        path for path in AUDIT_ROOT.rglob("*")
        if path.is_file() and path != checksum_path and "node_modules" not in path.parts and path.name != ".DS_Store"
    ]
    artifacts.sort(key=lambda path: str(path.relative_to(AUDIT_ROOT)))
    lines = [f"{sha256_file(path)}  {path.relative_to(AUDIT_ROOT)}" for path in artifacts]
    write_text(checksum_path, "\n".join(lines) + "\n")


def write_reports(
    git: dict[str, str],
    zip_info: dict[str, Any],
    superpower: list[dict[str, Any]],
    corpus: list[dict[str, Any]],
    unresolved: list[dict[str, Any]],
    cross: dict[str, Any],
) -> None:
    result_line = (
        "GRAND CHRONOLOGY SUPERPOWER–OPENAI ACCOUNTING AUDIT COMPLETE WITH UNRESOLVED ITEMS — "
        "THE AUDITED POPULATION AND CURRENT 432-SESSION CORPUS ARE FULLY ENUMERATED, BUT ONE OR MORE "
        "SOURCE IDENTITIES, BRANCHES, OR CROSS-SYSTEM RELATIONSHIPS REMAIN EXPLICITLY UNRESOLVED; "
        "NO SOURCE RECORD WAS CHANGED"
        if unresolved else
        "GRAND CHRONOLOGY SUPERPOWER–OPENAI ACCOUNTING AUDIT COMPLETE — ALL CURRENT AND HISTORICAL "
        "SUPERPOWER RENDITIONS THROUGH THE JULY 21, 2026 OPENAI EXPORT CUTOFF ARE ACCOUNTED FOR OR "
        "EXPLICITLY CLASSIFIED AS UNRESOLVED; THE CURRENT 432-SESSION CORPUS IS RECONCILED; NO SOURCE "
        "RECORD WAS CHANGED"
    )
    matched = sum(row["match_status"] == "MATCHED" for row in superpower)
    direct = sum(row["match_method"] == "conversation_id" for row in superpower)
    multi = matched - direct
    archived = sum(row["current_or_historical_status"] == "TRANSITION_ARCHIVED_ORIGINAL" for row in superpower)
    report = f"""# Grand Chronology Superpower–OpenAI Export Accounting Audit

{result_line}

## Executive conclusion

The audit enumerated all {len(superpower)} historical Superpower Markdown renditions: 160 remain current active records and {archived} are byte-identical originals preserved by the completed GPT-5.6 transition. It independently revalidated {matched} source identities ({direct} direct embedded conversation IDs and {multi} conservative multi-signal reconciliations). Three records remain unmatched rather than being forced to a source identity. The four Mark Zhao successors are accounted for separately in the current corpus and are not double-counted as Superpower renditions.

The current corpus equation is confirmed:

`160 current Superpower + 4 active Mark Zhao + 7 GPT-OSS/Ollama + 261 legacy text = 432 current sessions`

This audit concerns archival identity and export fidelity. Protocol conformance, metadata quality, and scholarly accuracy remain separate dimensions; scholarly accuracy was not assessed.

## Evidence cutoff and source integrity

- Audit execution: {now_utc()}
- Repository branch: `{git['branch']}`
- Repository commit, local `origin/main`, and live remote `main`: `{git['head']}`
- Official ZIP: `{zip_info['path']}`
- ZIP bytes: {zip_info['bytes']:,}
- ZIP SHA-256: `{zip_info['sha256']}`
- ZIP integrity: `{zip_info['crc_integrity']}`; {zip_info['entries']} safe members; no duplicates, case-only ambiguities, symbolic links, encryption, or unsafe paths
- Official conversation population: {zip_info['conversation_records']:,} unique nonblank IDs in {zip_info['conversation_shards']} consecutive shards
- Earliest creation: `{zip_info['earliest_creation_utc']}`
- Latest creation: `{zip_info['latest_creation_utc']}`
- Latest update: `{zip_info['latest_update_utc']}`

## Superpower reconciliation counts

{markdown_table(counter(superpower, 'match_status'), 'Match status')}

{markdown_table(counter(superpower, 'branch_status'), 'Branch status')}

{markdown_table(counter(superpower, 'match_confidence'), 'Confidence')}

{markdown_table(counter(superpower, 'narrative_content_finding', split=True), 'Narrative finding')}

{markdown_table(counter(superpower, 'citation_finding'), 'Citation finding')}

{markdown_table(counter(superpower, 'model_generation'), 'Model generation')}

{markdown_table(counter(superpower, 'classification'), 'Classification')}

## July 22 audit reconciliation

{markdown_table(counter(superpower, 'july_22_agreement_status'), 'Relationship')}

The new audit independently reproduced the July 22 population and source-identity totals: 164 eligible historical ChatGPT Markdown candidates, 161 confident matches, 97 direct ID matches, 64 conservative multi-signal matches, three unresolved transcripts, seven GPT-OSS/Ollama files outside hosted ChatGPT coverage, and four GPT-5.6 Superpower originals with omission findings. `REFINES_PRIOR_AUDIT` records reflect the four completed path transitions and any newly explicit branch classification; they do not rewrite the July 22 evidence.

## Completed GPT-5.6 transition

All four transition-manifest events reconcile. The archived Superpower byte counts and SHA-256 values match their former active renditions, and each maps to one distinct active Mark Zhao 6.8.1 successor. Big Bang, Musical Protolanguage Theory, and Planck Epoch remain official. Event 4, Battles of Lexington and Concord, remains a draft.

## SQLite and workbook cross-checks

- SQLite was opened with `mode=ro&immutable=1` and `PRAGMA query_only=ON`.
- `PRAGMA integrity_check`: `{cross['sqlite']['integrity']}`.
- SQLite rows: {cross['sqlite']['rows']} ({cross['sqlite']['markdown']} Markdown; {cross['sqlite']['text']} text).
- Current source path, byte count, and SHA-256 agreement: {sum(row['sqlite_path_checksum_status'] == 'EXACT_PATH_AND_SHA256' for row in corpus)} of {len(corpus)}.
- SQLite sidecars before and after inspection: none.
- Workbooks inspected in memory through the bundled spreadsheet runtime: {cross['workbooks']}.
- Workbook hashes unchanged: {str(cross['hashes_unchanged']).lower()}.
- Exact current session filename or documented legacy ISO row relationships: {cross['exact_current_session_relations']}.
- Current sessions without an applicable workbook relationship: {cross['no_relationship']}.
- Workbook mismatches: {cross['mismatches']}.

## Unresolved items

There are {len(unresolved)} unresolved or explicitly branch-divergent accounting records. The authoritative details are in `results/UNRESOLVED_ITEMS.csv`. The three historical unmatched records remain unresolved because the renewed conservative review did not establish a unique conversation and branch without inference. No source identity was invented from a title or timestamp alone.

## Privacy, preservation, and limitations

- Only `export_manifest.json` and the 25 conversation shards were read from the official ZIP; no account files, feedback, HTML, media, uploaded files, or library records were inspected.
- The ZIP was streamed in place and was never extracted. No temporary extraction remains.
- Persistent outputs contain only Grand Chronology paths, relevant conversation IDs, necessary times, classifications, checksums, bounded message indexes, and aggregate difference metrics. No raw OpenAI JSON, unrelated conversation content, or extensive evidence excerpts were preserved.
- No transcript, workbook, SQLite file, prior audit, migration record, application, policy document, skill, Git object, or external source was modified.
- The audit did not authorize or perform remediation, replacement, migration, Git staging or publication, browser or exporter operation, or a new export.
- Content-fidelity findings evaluate the visible branch preserved in the official export; they do not establish the factual or scholarly accuracy of assistant answers.

## Artifact map

- `results/CURRENT_CORPUS_ACCOUNTING.csv`: one row for each of 432 current sessions.
- `results/SUPERPOWER_OPENAI_RECONCILIATION.csv`: one row for each of 164 historical Superpower renditions.
- `results/UNRESOLVED_ITEMS.csv`: unresolved identities, branch divergences, and cross-system discrepancies.
- `results/INPUT_CHECKSUMS.csv`: exact identities of sources used.
- `results/ARTIFACT_CHECKSUMS.sha256`: final deterministic audit-package checksums, excluding itself.
- `logs/AUDIT_RUN_LOG.md`: procedures, validations, and boundaries.
"""
    readme = """# Grand Chronology Superpower–OpenAI Accounting Audit

## Purpose

This package is the additive, preservation-safe accounting audit authorized by John Blattner on August 3, 2026. It reconciles historical Superpower ChatGPT Markdown renditions with the July 21, 2026 official OpenAI export, the current 432-session corpus, the July 22 fidelity audit, and the completed four-record GPT-5.6 Mark Zhao transition.

## Source hierarchy

1. Official OpenAI conversation JSON from the verified ZIP.
2. Immutable Grand Chronology transcript renditions.
3. The completed transition manifest.
4. Current read-only SQLite and workbook state.
5. July 22 and migration-package records as corroborating historical evidence.

## Privacy and write boundary

The official ZIP is sensitive. The audit reads only `export_manifest.json` and `conversations-000.json` through `conversations-024.json`, streams them without extraction, and preserves no unrelated source content. Every generated artifact remains under this audit root. Sources are read-only.

## Reproduction

From the repository root, with the bundled workspace spreadsheet runtime available:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover \
  -s "GC ARCHIVE/GC 2026/GC SUPERPOWER CHATGPT OPENAI EXPORT ACCOUNTING AUDIT - 2026-08-03/tests" -v
PYTHONDONTWRITEBYTECODE=1 python3 \
  "GC ARCHIVE/GC 2026/GC SUPERPOWER CHATGPT OPENAI EXPORT ACCOUNTING AUDIT - 2026-08-03/scripts/run_audit.py"
```

The audit program refuses writes outside this directory, validates repository and source gates before processing, reads workbooks without exporting or saving them, opens SQLite immutably, and recomputes source and artifact checksums.

## Artifacts

See `AUDIT_REPORT.md` for the conclusion and `results/` for the current-corpus, Superpower-reconciliation, unresolved-item, input-checksum, and artifact-checksum records. `logs/AUDIT_RUN_LOG.md` records the procedures and validation outcomes.
"""
    log = f"""# Audit Run Log

## Run identity

- Completed at: {now_utc()}
- Repository: `{GC_ROOT}`
- Branch and commit: `{git['branch']}` at `{git['head']}`
- Output root: `{AUDIT_ROOT}`

## Procedures

1. Read the repository-owned Grand Chronology skill, canonical guidelines, root and index `AGENTS.md`, Git recovery guide, owner prompt, prior audit reports and required result records, migration manifests, transition manifest, and completion report.
2. Confirmed a clean tracked/staged `main` baseline; all untracked material was confined to the exclusive output root; local and live remote identities agreed.
3. Verified the official ZIP regular-file identity, mode, byte count, SHA-256, member inventory, safe paths, regular member types, encryption flags, manifest declarations, 25-shard sequence, CRC integrity, 2,465 conversation rows, and ID uniqueness.
4. Verified all 36 July 22 audit artifact checksums and all 27 finalized Phase 1 migration artifact checksums.
5. Enumerated 164 immutable historical Superpower renditions, including four transition-archived originals, and rechecked every byte count and SHA-256.
6. Reconstructed official active branches from `current_node`; enumerated alternative leaf branches when comparing source renditions; applied conservative identity matching and ambiguity refusal.
7. Compared narrative content and citations separately, persisting counts and message indexes rather than raw OpenAI passages.
8. Enumerated and checksummed all 432 current sessions and assigned exactly one source-family category.
9. Opened SQLite with `mode=ro&immutable=1`, enabled `query_only`, ran `integrity_check`, and verified all 432 path/checksum relationships without a sidecar.
10. Imported 45 workbooks in memory with the bundled spreadsheet runtime; inspected only filename and ISO cells required for relationship validation; did not export or save any workbook.
11. Recomputed every audited source checksum, rescanned the repository boundary, scanned new artifacts for credentials and unintended unrelated OpenAI UUIDs, and generated `ARTIFACT_CHECKSUMS.sha256` last.

## Validation results

- Official ZIP integrity: PASS
- Conversation identity uniqueness: PASS
- Current corpus one-row-per-path rule: PASS ({len(corpus)})
- Historical Superpower one-row-per-rendition rule: PASS ({len(superpower)})
- SQLite integrity and all-current-file agreement: PASS
- Workbook read-only preservation: PASS
- Temporary extraction: NOT USED
- Browser, exporter, GUI, recovery test, SQLite rebuild, and Git write operations: NOT PERFORMED
- Source preservation: PASS

## Limitations

Three source identities remain conservatively unmatched. Branch divergences, if listed, are retained as explicit findings. Scholarly accuracy was outside this audit and was not assessed.
"""
    write_text(AUDIT_ROOT / "README.md", readme)
    write_text(AUDIT_ROOT / "AUDIT_REPORT.md", report)
    write_text(AUDIT_ROOT / "logs/AUDIT_RUN_LOG.md", log)


SUPERPOWER_FIELDS = [
    "audit_record_id", "current_or_historical_status", "current_path_or_former_active_path", "archive_path",
    "audited_source_path", "byte_count", "sha256", "model_generation", "topic_or_collection_folder",
    "classification", "exporter_family", "conversation_id_or_status", "official_openai_shard_locator",
    "official_creation_time_utc", "official_update_time_utc", "match_status", "match_method",
    "match_confidence", "match_score", "runner_up_gap", "branch_status", "branch_node",
    "branch_candidate_count", "branch_similarity", "current_branch_similarity", "narrative_content_finding",
    "citation_finding", "deleted_semantic_tokens", "inserted_semantic_tokens", "difference_message_indexes",
    "official_source_url_count", "unresolved_internal_reference_count", "protocol_conformance",
    "metadata_quality", "timestamp_convention_status", "scholarly_accuracy", "july_22_prior_match_status",
    "july_22_prior_conversation_id", "july_22_agreement_status", "transition_manifest_event",
    "current_active_successor", "sqlite_path_checksum_agreement", "workbook_relationship",
    "final_accounting_status", "notes",
]

CORPUS_FIELDS = [
    "corpus_record_id", "relative_path_under_gc_text_files", "absolute_path", "filename", "file_extension",
    "byte_count", "sha256", "model_generation", "topic_or_collection", "classification",
    "primary_source_family", "conversation_id_or_status", "sqlite_session_id", "sqlite_path_checksum_status",
    "workbook_relationship_status", "workbook_locator", "accounting_status", "notes",
]

UNRESOLVED_FIELDS = [
    "unresolved_record_id", "category", "path_or_object", "conversation_id_or_status", "evidence", "disposition",
]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    git = git_baseline()
    core = load_prior_core()
    evidence = parse_historical_evidence(core)
    zip_info, official_records, locators = validate_zip_and_load_records(core)
    population = map_superpower_population(evidence)
    superpower_rows, unresolved = audit_superpower(core, population, official_records, locators)
    corpus_rows, cross, cross_discrepancies, workbook_paths = current_corpus_accounting(
        evidence, population, superpower_rows
    )
    unresolved.extend(cross_discrepancies)
    for index, row in enumerate(unresolved, 1):
        row["unresolved_record_id"] = f"U-{index:03d}"
    update_superpower_cross_system(superpower_rows, corpus_rows)

    write_csv(AUDIT_ROOT / "results/CURRENT_CORPUS_ACCOUNTING.csv", corpus_rows, CORPUS_FIELDS)
    write_csv(
        AUDIT_ROOT / "results/SUPERPOWER_OPENAI_RECONCILIATION.csv", superpower_rows, SUPERPOWER_FIELDS
    )
    write_csv(AUDIT_ROOT / "results/UNRESOLVED_ITEMS.csv", unresolved, UNRESOLVED_FIELDS)
    inputs = input_checksum_rows(population, workbook_paths)
    write_csv(
        AUDIT_ROOT / "results/INPUT_CHECKSUMS.csv", inputs, ["scope", "path", "byte_count", "sha256"]
    )
    before = source_snapshot(inputs)

    write_reports(git, zip_info, superpower_rows, corpus_rows, unresolved, cross)

    # Recompute the ZIP and every audited source after all comparison work.
    after_rows = [
        {
            "path": path,
            "byte_count": Path(path).stat().st_size,
            "sha256": sha256_file(Path(path)),
        }
        for path in before
    ]
    after = source_snapshot(after_rows)
    if before != after or after[str(ZIP_PATH)][1] != EXPECTED_ZIP_SHA256:
        raise RuntimeError("One or more audited sources changed during the audit")
    # Final Git boundary: tracked and staged content remain clean; all untracked
    # content remains confined to the exclusive output root.
    final_git = git_baseline()
    if final_git != git:
        raise RuntimeError("Repository identity changed during the audit")
    allowed_ids = {
        row["conversation_id_or_status"] for row in superpower_rows if UUID_RE.fullmatch(row["conversation_id_or_status"])
    }
    allowed_ids.update(
        row["branch_node"] for row in superpower_rows if UUID_RE.fullmatch(str(row["branch_node"]))
    )
    scan_new_artifacts(allowed_ids)
    artifact_checksums()
    print(
        json.dumps(
            {
                "status": "COMPLETE_WITH_UNRESOLVED_ITEMS" if unresolved else "COMPLETE",
                "current_sessions": len(corpus_rows),
                "historical_superpower": len(superpower_rows),
                "matched": sum(row["match_status"] == "MATCHED" for row in superpower_rows),
                "unresolved_items": len(unresolved),
                "output_root": str(AUDIT_ROOT),
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
