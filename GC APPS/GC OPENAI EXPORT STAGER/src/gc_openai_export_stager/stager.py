"""Bounded local staging for official OpenAI export conversations.

The module owns source integrity, exact-ID selection, conversion fidelity,
asset validation, atomic evidence packaging, package verification, and
incomplete review-record preparation. It deliberately performs no Grand
Chronology protocol adjudication or archive placement.
"""

from __future__ import annotations

import contextlib
import copy
import ctypes
import errno
import hashlib
import json
import os
import re
import shutil
import signal
import stat
import subprocess
import tempfile
import time
import warnings
import zipfile
import zlib
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any, Callable, Iterator
import pwd

from . import converter_core


STAGER_VERSION = "1.0.1-phase5"
MANIFEST_SCHEMA_VERSION = "1.0"
INSPECTION_SCHEMA_VERSION = "1.0"
REFUSAL_SCHEMA_VERSION = "1.0"
REVIEW_SCHEMA_VERSION = "1.0"

GC_ROOT = Path("/Users/john-blattner/Documents/GRAND CHRONOLOGY")
APPLICATION_ROOT = Path(__file__).resolve().parents[2]
EVIDENCE_ROOT = (
    GC_ROOT
    / "GC ARCHIVE/GC 2026/GC OPENAI JSON TO MARKDOWN CONVERTER 2026-07-22"
    / "PHASE 5 STAGING AND VALIDATION"
)
COMPLETED_CONVERTER_ROOT = EVIDENCE_ROOT.parent
OFFICIAL_EXPORT_ROOT = Path("/Users/john-blattner/Documents/AI/OPENAI/CHATGPT")
WORKING_EVIDENCE_ROOT = EVIDENCE_ROOT / "working-evidence"

PROTECTED_ROOTS = (
    GC_ROOT / "GC TEXT FILES",
    GC_ROOT / "GC APPS/GC RUNNER",
    GC_ROOT / "GC APPS/GC VERIFIER",
    GC_ROOT / "GC APPS/GC NLP",
    GC_ROOT / "GC APPS/GC MCP SERVER",
    OFFICIAL_EXPORT_ROOT,
)

ALLOWED_OUTPUT_ROOTS = (EVIDENCE_ROOT,)

CITATION_CATEGORIES = {
    "RAW_INTERNAL_REFERENCE",
    "SOURCE_CITATION_INVALID_URL_PLACEHOLDER",
    "SOURCE_CITATION_WITHOUT_USABLE_URL",
    "UNRESOLVED_WRAPPER_NO_MATCHING_REFERENCE",
    "UNRESOLVED_WRAPPER_UNPARSEABLE_TOKEN",
    "UNRESOLVED_WRAPPER_NO_CONTENT_REFERENCES",
}

SCHEMA_DIMENSIONS = (
    "top_level_key_presence_counts",
    "node_key_presence_counts",
    "message_key_presence_counts",
    "content_key_presence_counts",
    "content_type_counts",
    "part_shape_counts",
    "content_reference_type_counts",
)

DEFAULT_ZIP_LIMITS = {
    "max_members": 20000,
    "max_member_uncompressed_bytes": 2 * 1024 * 1024 * 1024,
    "max_total_uncompressed_bytes": 20 * 1024 * 1024 * 1024,
    "max_compression_ratio": 2000.0,
}

DEFAULT_DECODER_LIMITS = {
    "max_source_bytes": 100 * 1024 * 1024,
    "max_width": 20000,
    "max_height": 20000,
    "max_pixels_per_frame": 100_000_000,
    "max_frames": 1000,
    "max_estimated_decoded_bytes": 400 * 1024 * 1024,
    "max_decode_seconds": 30.0,
}

ACL_CHMOD_PATH = Path("/bin/chmod")
ACL_LS_PATH = Path("/bin/ls")


class StagerError(RuntimeError):
    """A controlled, fail-closed Stager outcome."""

    def __init__(self, category: str, message: str, *, details: Any = None):
        super().__init__(message)
        self.category = category
        self.details = details


class DecoderTimeoutError(TimeoutError):
    """Raised when bounded image decoding exceeds the configured time."""


@dataclass
class ExportContext:
    source_zip: Path
    source_zip_sha256_before: str
    source_zip_size_bytes: int
    source_zip_mtime_utc: str
    extraction_root: Path
    member_inventory: list[dict[str, Any]]
    integrity_status: str
    extraction_recipe: dict[str, Any]
    working_evidence_id: str


def _validated_bounded_limits(
    supplied: dict[str, int | float] | None,
    approved_maximums: dict[str, int | float],
    *,
    category: str,
    label: str,
    allow_zero: bool = False,
) -> dict[str, int | float]:
    """Return a complete, positive limit set bounded by approved maxima."""
    configured = dict(approved_maximums)
    if supplied:
        if set(supplied) - set(approved_maximums):
            raise StagerError(
                category,
                f"{label} contains an unknown resource-limit field",
                details=sorted(set(supplied) - set(approved_maximums)),
            )
        configured.update(supplied)
    if set(configured) != set(approved_maximums):
        raise StagerError(
            category,
            f"{label} does not contain the complete approved limit set",
        )
    for key, approved_maximum in approved_maximums.items():
        value = configured[key]
        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or value < 0
            or (value == 0 and not allow_zero)
            or value > approved_maximum
        ):
            raise StagerError(
                category,
                f"{label} field {key!r} is outside the approved numeric bounds",
                details={
                    "field": key,
                    "value": value,
                    "approved_maximum": approved_maximum,
                },
            )
    return configured


def validated_zip_limits(
    supplied: dict[str, int | float] | None,
) -> dict[str, int | float]:
    return _validated_bounded_limits(
        supplied,
        DEFAULT_ZIP_LIMITS,
        category="ZIP_RESOURCE_LIMIT_CONFIGURATION_INVALID",
        label="ZIP resource limits",
        allow_zero=True,
    )


def validated_decoder_limits(
    supplied: dict[str, int | float] | None,
) -> dict[str, int | float]:
    return _validated_bounded_limits(
        supplied,
        DEFAULT_DECODER_LIMITS,
        category="ASSET_RESOURCE_LIMIT_CONFIGURATION_INVALID",
        label="decoder resource limits",
    )


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def file_mtime_utc(path: Path) -> str:
    return (
        datetime.fromtimestamp(path.stat().st_mtime, timezone.utc)
        .isoformat()
        .replace("+00:00", "Z")
    )


def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def canonical_json_bytes(value: Any) -> bytes:
    return json.dumps(
        value,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")


def canonical_json_sha256(value: Any) -> str:
    return sha256_bytes(canonical_json_bytes(value))


def _is_within(path: Path, root: Path) -> bool:
    return path == root or root in path.parents


def require_output_path(
    path: Path,
    *,
    must_not_exist: bool = False,
    additional_protected_roots: tuple[Path, ...] = (),
) -> Path:
    """Resolve and authorize a Phase 5 output path before any write."""
    if not path.is_absolute():
        path = (Path.cwd() / path).resolve(strict=False)
    resolved = path.resolve(strict=False)
    allowed = tuple(root.resolve() for root in ALLOWED_OUTPUT_ROOTS)
    if not any(_is_within(resolved, root) for root in allowed):
        raise StagerError(
            "OUTPUT_BOUNDARY_ERROR",
            f"Output is outside the authorized Phase 5 staging root: {resolved}",
        )
    protected = tuple(root.resolve() for root in PROTECTED_ROOTS) + tuple(
        root.resolve(strict=False) for root in additional_protected_roots
    )
    if any(_is_within(resolved, root) for root in protected):
        raise StagerError(
            "OUTPUT_BOUNDARY_ERROR",
            f"Output resolves inside a protected root: {resolved}",
        )
    completed = COMPLETED_CONVERTER_ROOT.resolve()
    phase5 = EVIDENCE_ROOT.resolve()
    if _is_within(resolved, completed) and not _is_within(resolved, phase5):
        raise StagerError(
            "OUTPUT_BOUNDARY_ERROR",
            f"Output resolves inside completed converter evidence: {resolved}",
        )
    if resolved.suffix.lower() in {
        ".xlsx",
        ".xls",
        ".numbers",
        ".sqlite",
        ".sqlite3",
        ".db",
    }:
        raise StagerError(
            "OUTPUT_BOUNDARY_ERROR",
            f"Spreadsheet and database outputs are prohibited: {resolved}",
        )
    if must_not_exist and (resolved.exists() or resolved.is_symlink()):
        raise StagerError(
            "OUTPUT_ALREADY_EXISTS",
            f"Refusing to overwrite existing destination: {resolved}",
        )
    return resolved


def validate_source_zip(path: Path) -> Path:
    resolved = path.resolve(strict=True)
    if path.is_symlink():
        raise StagerError(
            "SOURCE_ZIP_SYMLINK_PROHIBITED",
            f"Source ZIP may not be a symlink: {path}",
        )
    if not resolved.is_file():
        raise StagerError("SOURCE_ZIP_NOT_FILE", f"Source ZIP is not a file: {resolved}")
    if resolved.suffix.lower() != ".zip":
        raise StagerError(
            "NONOFFICIAL_SOURCE",
            f"Source must be an explicitly supplied ZIP: {resolved}",
        )
    return resolved


def _prepare_working_evidence_root() -> Path:
    """Create and validate the fixed internal working root without symlinks."""
    nominal = WORKING_EVIDENCE_ROOT.absolute()
    if nominal.is_symlink():
        raise StagerError(
            "WORKING_EVIDENCE_ROOT_UNSAFE",
            f"Working-evidence root may not be a symlink: {nominal}",
        )
    if nominal.exists() and not nominal.is_dir():
        raise StagerError(
            "WORKING_EVIDENCE_ROOT_UNSAFE",
            f"Working-evidence root is not a directory: {nominal}",
        )
    parent = nominal.parent
    if parent.is_symlink() or parent.resolve() != EVIDENCE_ROOT.resolve():
        raise StagerError(
            "WORKING_EVIDENCE_ROOT_UNSAFE",
            "Working-evidence root parent does not resolve to the authorized "
            "Phase 5 evidence root",
        )
    authorized = require_output_path(nominal)
    nominal.mkdir(mode=0o700, parents=False, exist_ok=True)
    if nominal.is_symlink() or nominal.resolve() != authorized:
        raise StagerError(
            "WORKING_EVIDENCE_ROOT_UNSAFE",
            f"Working-evidence root changed during validation: {nominal}",
        )
    return authorized


def _fsync_file(path: Path) -> None:
    with path.open("rb") as handle:
        os.fsync(handle.fileno())


def _fsync_directory(path: Path) -> None:
    descriptor = os.open(path, os.O_RDONLY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def _atomic_link_file(temporary: Path, destination: Path) -> None:
    try:
        os.link(temporary, destination)
    except FileExistsError as exc:
        raise StagerError(
            "OUTPUT_ALREADY_EXISTS",
            f"Refusing to overwrite existing record: {destination}",
        ) from exc
    finally:
        if temporary.exists():
            temporary.unlink()
    _fsync_directory(destination.parent)


def write_new_json(path: Path, value: Any) -> Path:
    destination = require_output_path(path, must_not_exist=True)
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary_fd, temporary_name = tempfile.mkstemp(
        prefix=f".{destination.name}.tmp-",
        dir=str(destination.parent),
    )
    os.close(temporary_fd)
    temporary = Path(temporary_name)
    try:
        with temporary.open("w", encoding="utf-8", newline="\n") as handle:
            json.dump(value, handle, ensure_ascii=False, indent=2, sort_keys=True)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        _atomic_link_file(temporary, destination)
    except Exception:
        if temporary.exists():
            temporary.unlink()
        raise
    return destination


def _write_json_private(path: Path, value: Any) -> None:
    with path.open("x", encoding="utf-8", newline="\n") as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2, sort_keys=True)
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())


def _write_text_private(path: Path, value: str) -> None:
    with path.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(value)
        handle.flush()
        os.fsync(handle.fileno())


def _zip_member_is_symlink(info: zipfile.ZipInfo) -> bool:
    mode = (info.external_attr >> 16) & 0o170000
    return mode == stat.S_IFLNK


def _validate_member_name(name: str) -> PurePosixPath:
    if "\x00" in name or "\\" in name:
        raise StagerError("ZIP_UNSAFE_MEMBER", f"Unsafe ZIP member name: {name!r}")
    member = PurePosixPath(name)
    if member.is_absolute() or ".." in member.parts or not member.parts:
        raise StagerError("ZIP_UNSAFE_MEMBER", f"Unsafe ZIP member path: {name!r}")
    if member.parts[0].endswith(":"):
        raise StagerError("ZIP_UNSAFE_MEMBER", f"Drive-like ZIP member path: {name!r}")
    return member


def _set_tree_read_only(root: Path) -> None:
    for path in sorted(root.rglob("*"), key=lambda item: len(item.parts), reverse=True):
        if path.is_symlink():
            raise StagerError(
                "WORKING_EVIDENCE_SYMLINK",
                f"Unexpected symlink in extracted evidence: {path}",
            )
        path.chmod(0o555 if path.is_dir() else 0o444)
    root.chmod(0o555)


def _remove_working_evidence(root: Path) -> None:
    authorized = WORKING_EVIDENCE_ROOT.resolve()
    resolved = root.resolve(strict=False)
    if not _is_within(resolved, authorized) or not root.name.startswith(
        ".gc-stager-work-"
    ):
        raise StagerError(
            "CLEANUP_BOUNDARY_ERROR",
            f"Refusing cleanup outside Stager-created working evidence: {root}",
        )
    if not root.exists():
        return
    for path in sorted(root.rglob("*"), key=lambda item: len(item.parts), reverse=True):
        if path.is_symlink():
            path.unlink()
        else:
            path.chmod(0o700 if path.is_dir() else 0o600)
    root.chmod(0o700)
    shutil.rmtree(root)


def _extract_zip_safely(
    source_zip: Path,
    extraction_root: Path,
    limits: dict[str, int | float],
) -> tuple[list[dict[str, Any]], str]:
    inventory: list[dict[str, Any]] = []
    with zipfile.ZipFile(source_zip, "r") as archive:
        infos = archive.infolist()
        names = [info.filename for info in infos]
        duplicates = sorted(name for name, count in Counter(names).items() if count > 1)
        if duplicates:
            raise StagerError(
                "ZIP_DUPLICATE_MEMBER",
                "ZIP contains duplicate member names",
                details=duplicates,
            )
        if len(infos) > int(limits["max_members"]):
            raise StagerError(
                "ZIP_RESOURCE_LIMIT_EXCEEDED",
                f"ZIP member count {len(infos)} exceeds the configured limit",
            )
        total_uncompressed = sum(info.file_size for info in infos)
        if total_uncompressed > int(limits["max_total_uncompressed_bytes"]):
            raise StagerError(
                "ZIP_RESOURCE_LIMIT_EXCEEDED",
                "ZIP total uncompressed size exceeds the configured limit",
            )
        for info in infos:
            _validate_member_name(info.filename)
            if _zip_member_is_symlink(info):
                raise StagerError(
                    "ZIP_SYMLINK_MEMBER",
                    f"ZIP symlink member is prohibited: {info.filename}",
                )
            if info.flag_bits & 0x1:
                raise StagerError(
                    "ZIP_ENCRYPTED_MEMBER",
                    f"Encrypted ZIP member is unsupported: {info.filename}",
                )
            if info.file_size > int(limits["max_member_uncompressed_bytes"]):
                raise StagerError(
                    "ZIP_RESOURCE_LIMIT_EXCEEDED",
                    f"ZIP member exceeds size limit: {info.filename}",
                )
            ratio = info.file_size / max(info.compress_size, 1)
            if ratio > float(limits["max_compression_ratio"]):
                raise StagerError(
                    "ZIP_RESOURCE_LIMIT_EXCEEDED",
                    f"ZIP member compression ratio exceeds limit: {info.filename}",
                )
        corrupt_member = archive.testzip()
        if corrupt_member is not None:
            raise StagerError(
                "SOURCE_PACKAGE_INTEGRITY_FAILURE",
                f"ZIP CRC test failed for member: {corrupt_member}",
            )

        for info in infos:
            member = _validate_member_name(info.filename)
            destination = extraction_root.joinpath(*member.parts)
            resolved_destination = destination.resolve(strict=False)
            if not _is_within(resolved_destination, extraction_root.resolve()):
                raise StagerError(
                    "ZIP_UNSAFE_MEMBER",
                    f"ZIP member escapes extraction root: {info.filename}",
                )
            entry: dict[str, Any] = {
                "member_name": info.filename,
                "is_directory": info.is_dir(),
                "file_size": info.file_size,
                "compressed_size": info.compress_size,
                "crc32": f"{info.CRC:08x}",
                "compression_method": info.compress_type,
                "date_time": list(info.date_time),
                "extracted_sha256": None,
            }
            if info.is_dir():
                destination.mkdir(parents=True, exist_ok=True)
            else:
                destination.parent.mkdir(parents=True, exist_ok=True)
                written = 0
                digest = hashlib.sha256()
                with archive.open(info, "r") as source, destination.open("xb") as output:
                    while True:
                        chunk = source.read(1024 * 1024)
                        if not chunk:
                            break
                        written += len(chunk)
                        if written > int(limits["max_member_uncompressed_bytes"]):
                            raise StagerError(
                                "ZIP_RESOURCE_LIMIT_EXCEEDED",
                                f"Extracted member exceeds limit: {info.filename}",
                            )
                        output.write(chunk)
                        digest.update(chunk)
                    output.flush()
                    os.fsync(output.fileno())
                if written != info.file_size:
                    raise StagerError(
                        "SOURCE_PACKAGE_INTEGRITY_FAILURE",
                        f"Extracted byte count differs for {info.filename}",
                    )
                timestamp = datetime(*info.date_time, tzinfo=timezone.utc).timestamp()
                os.utime(destination, (timestamp, timestamp))
                entry["extracted_sha256"] = digest.hexdigest()
            inventory.append(entry)
    _set_tree_read_only(extraction_root)
    return inventory, "PASS"


@contextlib.contextmanager
def extracted_export(
    source_zip: Path,
    *,
    zip_limits: dict[str, int | float] | None = None,
) -> Iterator[ExportContext]:
    """Yield read-only extracted working evidence and clean it deterministically."""
    source = validate_source_zip(source_zip)
    source_hash_before = sha256_file(source)
    limits = validated_zip_limits(zip_limits)
    working_root = _prepare_working_evidence_root()
    extraction = Path(
        tempfile.mkdtemp(prefix=".gc-stager-work-", dir=str(working_root))
    )
    if (
        extraction.is_symlink()
        or extraction.parent.resolve() != working_root
        or not _is_within(extraction.resolve(), EVIDENCE_ROOT.resolve())
    ):
        _remove_working_evidence(extraction)
        raise StagerError(
            "WORKING_EVIDENCE_ROOT_UNSAFE",
            f"Created extraction path is outside the validated working root: {extraction}",
        )
    working_id = extraction.name.removeprefix(".gc-stager-work-")
    try:
        try:
            inventory, integrity = _extract_zip_safely(source, extraction, limits)
        except (zipfile.BadZipFile, EOFError, OSError, zlib.error) as exc:
            raise StagerError(
                "SOURCE_PACKAGE_INTEGRITY_FAILURE",
                f"ZIP integrity or extraction failed: {exc}",
            ) from exc
        context = ExportContext(
            source_zip=source,
            source_zip_sha256_before=source_hash_before,
            source_zip_size_bytes=source.stat().st_size,
            source_zip_mtime_utc=file_mtime_utc(source),
            extraction_root=extraction,
            member_inventory=inventory,
            integrity_status=integrity,
            extraction_recipe={
                "tool": "Python zipfile with Stager bounded streaming extractor",
                "python_version": ".".join(map(str, os.sys.version_info[:3])),
                "zipfile_module": "stdlib",
                "recipe_version": "1.0",
                "limits": limits,
                "source_names_preserved": True,
                "source_member_timestamps_applied": True,
                "files_read_only_during_analysis": True,
            },
            working_evidence_id=working_id,
        )
        yield context
    finally:
        source_hash_after = sha256_file(source) if source.is_file() else None
        _remove_working_evidence(extraction)
        if source_hash_after != source_hash_before:
            raise StagerError(
                "SOURCE_PACKAGE_CHANGED",
                "Source ZIP hash changed during read-only processing",
                details={
                    "source_zip_sha256_before": source_hash_before,
                    "source_zip_sha256_after": source_hash_after,
                },
            )


def discover_conversation_shards(extraction_root: Path) -> list[Path]:
    shards = [
        path
        for path in extraction_root.rglob("*.json")
        if path.name == "conversations.json"
        or re.fullmatch(r"conversations-\d+\.json", path.name)
    ]
    shards.sort(key=lambda path: path.relative_to(extraction_root).as_posix())
    if not shards:
        raise StagerError(
            "CONVERSATION_SHARDS_NOT_FOUND",
            "No conversations.json or numbered conversation shard was found",
        )
    return shards


def load_json(path: Path) -> Any:
    try:
        with path.open("r", encoding="utf-8") as handle:
            return json.load(handle)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise StagerError(
            "CONVERSATION_SHARD_INVALID_JSON",
            f"Conversation shard is not valid UTF-8 JSON: {path.name}",
        ) from exc


def select_exact_conversation(
    shards: list[Path], requested_id: str
) -> tuple[Path, dict[str, Any], list[dict[str, Any]]]:
    if not requested_id or requested_id.strip() != requested_id:
        raise StagerError(
            "CONVERSATION_ID_INVALID",
            "Conversation ID must be nonempty and supplied exactly",
        )
    matches: list[tuple[Path, dict[str, Any]]] = []
    shard_records: list[dict[str, Any]] = []
    for shard in shards:
        rows = load_json(shard)
        if not isinstance(rows, list):
            raise StagerError(
                "CONVERSATION_SHARD_NOT_LIST",
                f"Conversation shard is not a JSON list: {shard.name}",
            )
        ids: set[str] = set()
        for row in rows:
            if not isinstance(row, dict):
                continue
            conversation_id = converter_core.get_conversation_id(row)
            if conversation_id:
                ids.add(conversation_id)
            if conversation_id == requested_id:
                matches.append((shard, row))
        shard_records.append(
            {
                "relative_path": shard.name,
                "sha256": sha256_file(shard),
                "size_bytes": shard.stat().st_size,
                "conversation_records": len(rows),
                "unique_nonempty_ids": len(ids),
            }
        )
    if not matches:
        raise StagerError(
            "ID_NOT_FOUND",
            f"Exact conversation ID is absent across all shards: {requested_id}",
        )
    if len(matches) > 1:
        raise StagerError(
            "DUPLICATE_ID",
            f"Exact conversation ID occurs {len(matches)} times: {requested_id}",
        )
    return matches[0][0], matches[0][1], shard_records


def schema_profile_from_shards(shards: list[Path]) -> dict[str, Any]:
    top_level_keys: Counter[str] = Counter()
    node_keys: Counter[str] = Counter()
    message_keys: Counter[str] = Counter()
    content_keys: Counter[str] = Counter()
    content_types: Counter[str] = Counter()
    part_shapes: Counter[str] = Counter()
    reference_types: Counter[str] = Counter()
    conversations = mapping_nodes = messages = 0
    for shard in shards:
        rows = load_json(shard)
        for conversation in rows:
            if not isinstance(conversation, dict):
                continue
            conversations += 1
            top_level_keys.update(map(str, conversation.keys()))
            mapping = conversation.get("mapping") or {}
            if not isinstance(mapping, dict):
                continue
            for node in mapping.values():
                if not isinstance(node, dict):
                    continue
                mapping_nodes += 1
                node_keys.update(map(str, node.keys()))
                message = node.get("message")
                if not isinstance(message, dict):
                    continue
                messages += 1
                message_keys.update(map(str, message.keys()))
                content = message.get("content")
                if isinstance(content, dict):
                    content_keys.update(map(str, content.keys()))
                    content_types[str(content.get("content_type") or "NONE")] += 1
                    parts = content.get("parts")
                    if isinstance(parts, list):
                        for part in parts:
                            if isinstance(part, str):
                                part_shapes["str"] += 1
                            elif isinstance(part, dict):
                                part_shapes[
                                    "dict:" + str(part.get("content_type") or "NONE")
                                ] += 1
                            else:
                                part_shapes[type(part).__name__] += 1
                metadata = message.get("metadata")
                if isinstance(metadata, dict):
                    references = metadata.get("content_references")
                    if isinstance(references, list):
                        for reference in references:
                            if isinstance(reference, dict):
                                reference_types[
                                    str(reference.get("type") or "NONE")
                                ] += 1
    return {
        "conversations": conversations,
        "mapping_nodes": mapping_nodes,
        "messages": messages,
        "top_level_key_presence_counts": dict(sorted(top_level_keys.items())),
        "node_key_presence_counts": dict(sorted(node_keys.items())),
        "message_key_presence_counts": dict(sorted(message_keys.items())),
        "content_key_presence_counts": dict(sorted(content_keys.items())),
        "content_type_counts": dict(sorted(content_types.items())),
        "part_shape_counts": dict(sorted(part_shapes.items())),
        "content_reference_type_counts": dict(sorted(reference_types.items())),
    }


def load_validated_schema_profiles() -> list[dict[str, Any]]:
    return [
        load_json(APPLICATION_ROOT / "schemas/phase3_schema_july6.json"),
        load_json(APPLICATION_ROOT / "schemas/phase3_schema_july21.json"),
    ]


def compare_schema_profile(profile: dict[str, Any]) -> dict[str, Any]:
    validated = load_validated_schema_profiles()
    dimension_results: dict[str, Any] = {}
    all_unknown: list[str] = []
    for dimension in SCHEMA_DIMENSIONS:
        allowed = set().union(*(set(item.get(dimension, {})) for item in validated))
        observed = set(profile.get(dimension, {}))
        unknown = sorted(observed - allowed)
        absent = sorted(allowed - observed)
        dimension_results[dimension] = {
            "observed": sorted(observed),
            "allowed": sorted(allowed),
            "unknown": unknown,
            "validated_but_unobserved": absent,
        }
        all_unknown.extend(f"{dimension}:{value}" for value in unknown)
    return {
        "comparison_policy": "NO_UNVALIDATED_OBSERVED_KEY_OR_SHAPE",
        "validated_profile_files": [
            {
                "path": "schemas/phase3_schema_july6.json",
                "sha256": sha256_file(
                    APPLICATION_ROOT / "schemas/phase3_schema_july6.json"
                ),
            },
            {
                "path": "schemas/phase3_schema_july21.json",
                "sha256": sha256_file(
                    APPLICATION_ROOT / "schemas/phase3_schema_july21.json"
                ),
            },
        ],
        "dimensions": dimension_results,
        "unknown_items": all_unknown,
        "schema_compatibility_status": "VALIDATED" if not all_unknown else "UNVALIDATED",
    }


def _safe_relative(path: Path, root: Path) -> str:
    return path.resolve().relative_to(root.resolve()).as_posix()


def _sanitize_asset_record(asset: dict[str, Any], extraction_root: Path) -> dict[str, Any]:
    record = copy.deepcopy(asset)
    source = record.pop("source_path", "")
    if source:
        record["source_member"] = _safe_relative(Path(source), extraction_root)
    else:
        record["source_member"] = ""
    return record


def analyze_extracted_export(
    context: ExportContext,
    conversation_id: str,
) -> tuple[dict[str, Any], dict[str, Any], Path]:
    shards = discover_conversation_shards(context.extraction_root)
    shard, conversation, shard_records = select_exact_conversation(
        shards, conversation_id
    )
    profile = schema_profile_from_shards(shards)
    schema_comparison = compare_schema_profile(profile)
    _, visible_diagnostics = converter_core.visible_messages(
        conversation,
        asset_mode="package",
        export_dir=context.extraction_root,
    )
    associated_assets = [
        _sanitize_asset_record(asset, context.extraction_root)
        for asset in visible_diagnostics["visible_assets"]
    ]
    selected_shard_relative = _safe_relative(shard, context.extraction_root)
    for record, path in zip(shard_records, shards, strict=True):
        record["relative_path"] = _safe_relative(path, context.extraction_root)
    analysis = {
        "conversation_id": conversation_id,
        "match_method": "EXACT_ID_EQUALITY_ACROSS_ALL_SHARDS",
        "match_count": 1,
        "source_shard_member": selected_shard_relative,
        "source_shard_sha256": sha256_file(shard),
        "canonical_conversation_json_sha256": canonical_json_sha256(conversation),
        "canonical_json_recipe": "UTF-8; sorted keys; no insignificant whitespace",
        "title": conversation.get("title"),
        "current_node": conversation.get("current_node"),
        "conversation_shards": shard_records,
        "conversation_shard_count": len(shards),
        "schema_profile": profile,
        "schema_comparison": schema_comparison,
        "associated_assets": associated_assets,
        "associated_asset_count": len(associated_assets),
        "active_visible_branch_policy": "COPIED_PHASE3_CURRENT_NODE_TO_ROOT",
        "active_branch_node_count": visible_diagnostics["active_branch_node_count"],
        "visible_message_count": visible_diagnostics["visible_message_count"],
        "unsupported_visible_parts": visible_diagnostics[
            "unsupported_visible_parts"
        ],
    }
    return analysis, conversation, shard


def source_record(
    context: ExportContext, analysis: dict[str, Any] | None = None
) -> dict[str, Any]:
    hash_after = sha256_file(context.source_zip)
    return {
        "authority_class": "OFFICIAL_OPENAI_ZIP_PRESERVATION_MASTER",
        "source_zip": str(context.source_zip),
        "source_zip_original_filename": context.source_zip.name,
        "source_zip_size_bytes": context.source_zip_size_bytes,
        "source_zip_observed_mtime_utc": context.source_zip_mtime_utc,
        "source_zip_sha256_before": context.source_zip_sha256_before,
        "source_zip_sha256_after": hash_after,
        "source_zip_unchanged": hash_after == context.source_zip_sha256_before,
        "zip_integrity_status": context.integrity_status,
        "member_count": len(context.member_inventory),
        "member_inventory": context.member_inventory,
        "extraction": {
            **context.extraction_recipe,
            "working_evidence_identity": (
                f"zip-sha256-{context.source_zip_sha256_before[:24]}"
            ),
            "working_evidence_retained": False,
            "reproducible_from_zip_and_inventory": True,
        },
        "selection": analysis or {},
        "superpower_used_as_source": False,
    }


def inspect_export(
    source_zip: Path,
    conversation_id: str,
    record_path: Path,
    *,
    zip_limits: dict[str, int | float] | None = None,
) -> dict[str, Any]:
    destination = require_output_path(record_path, must_not_exist=True)
    source_path = source_zip.resolve(strict=False)
    source_hash_before = sha256_file(source_path) if source_path.is_file() else None
    source_evidence: dict[str, Any] | None = None
    try:
        with extracted_export(source_zip, zip_limits=zip_limits) as context:
            source_evidence = source_record(context)
            analysis, _, _ = analyze_extracted_export(context, conversation_id)
            source_evidence = source_record(context, analysis)
            record = {
                "record_type": "gc_openai_export_inspection",
                "schema_version": INSPECTION_SCHEMA_VERSION,
                "created_at_utc": utc_now(),
                "stager_version": STAGER_VERSION,
                "inspection_status": "PASS",
                "stager_status": "NOT_STAGED",
                "conversion_fidelity_status": "NOT_RUN",
                "citation_status": "NOT_RUN",
                "asset_status": "DISCOVERED",
                "package_integrity_status": "NOT_APPLICABLE",
                "protocol_review_status": "NOT_REVIEWED",
                "timestamp_convention_status": "NOT_REVIEWED",
                "session_classification": "UNDECIDED",
                "factual_review_status": "NOT_REVIEWED",
                "archive_authorization_status": "NOT_AUTHORIZED",
                "optional_advisory_evidence": [],
                "source": source_evidence,
                "responsible_role": "Phase 5 Stager",
                "authorization_identifier": "PHASE5_APPROVED_AS_WRITTEN",
                "authorized_for_gc_text_files": False,
                "verifier_invoked": False,
            }
    except StagerError as exc:
        record = inspection_refusal_record(
            source_zip,
            conversation_id,
            exc,
            source_hash_before=source_hash_before,
            source_evidence=source_evidence,
        )
    except Exception as exc:
        record = inspection_refusal_record(
            source_zip,
            conversation_id,
            StagerError("INTERNAL_STAGER_ERROR", f"Unexpected inspection failure: {exc}"),
            source_hash_before=source_hash_before,
            source_evidence=source_evidence,
        )
    write_new_json(destination, record)
    return record


def inspection_refusal_record(
    source_zip: Path,
    conversation_id: str,
    error: StagerError,
    *,
    source_hash_before: str | None = None,
    source_evidence: dict[str, Any] | None = None,
) -> dict[str, Any]:
    source_path = source_zip.resolve(strict=False)
    source_hash_after = sha256_file(source_path) if source_path.is_file() else None
    if source_hash_before is None:
        source_hash_before = source_hash_after
    if source_evidence is not None:
        source_evidence = copy.deepcopy(source_evidence)
        source_evidence["source_zip_sha256_before"] = source_hash_before
        source_evidence["source_zip_sha256_after"] = source_hash_after
        source_evidence["source_zip_unchanged"] = (
            source_hash_before == source_hash_after
        )
    return {
        "record_type": "gc_openai_export_inspection",
        "schema_version": INSPECTION_SCHEMA_VERSION,
        "created_at_utc": utc_now(),
        "stager_version": STAGER_VERSION,
        "stager_status": "REFUSED",
        "conversion_fidelity_status": "NOT_RUN",
        "citation_status": "NOT_RUN",
        "asset_status": "NOT_RUN",
        "package_integrity_status": "NOT_APPLICABLE",
        "protocol_review_status": "NOT_REVIEWED",
        "timestamp_convention_status": "NOT_REVIEWED",
        "session_classification": "UNDECIDED",
        "factual_review_status": "NOT_REVIEWED",
        "archive_authorization_status": "NOT_AUTHORIZED",
        "optional_advisory_evidence": [],
        "conversation_id": conversation_id,
        "source_zip": str(source_path),
        "source_zip_sha256": source_hash_before,
        "source_zip_sha256_before": source_hash_before,
        "source_zip_sha256_after": source_hash_after,
        "source_zip_unchanged": source_hash_before == source_hash_after,
        "source": source_evidence,
        "failure_categories": [error.category],
        "failure_message": str(error),
        "failure_details": error.details,
        "terminal_outcome": "REFUSED",
        "responsible_role": "Phase 5 Stager",
        "authorization_identifier": "PHASE5_APPROVED_AS_WRITTEN",
        "authorized_for_gc_text_files": False,
        "verifier_invoked": False,
    }


def decoder_identity() -> dict[str, Any]:
    try:
        import PIL
        from PIL import features
    except ImportError:
        return {
            "available": False,
            "decoder": "Pillow",
            "version": None,
            "python_version": ".".join(map(str, os.sys.version_info[:3])),
            "backends": {},
        }
    return {
        "available": True,
        "decoder": "Pillow",
        "version": PIL.__version__,
        "python_version": ".".join(map(str, os.sys.version_info[:3])),
        "backends": {
            name: features.version(name)
            for name in ("jpg", "zlib", "libtiff", "webp")
        },
    }


@contextlib.contextmanager
def _decode_alarm(seconds: float) -> Iterator[None]:
    if not hasattr(signal, "setitimer") or seconds <= 0:
        yield
        return
    previous_handler = signal.getsignal(signal.SIGALRM)

    def handler(signum: int, frame: Any) -> None:
        raise DecoderTimeoutError(f"Decoder exceeded {seconds} seconds")

    signal.signal(signal.SIGALRM, handler)
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous_handler)


def decode_image_fully(
    path: Path,
    *,
    expected_media_type: str,
    limits: dict[str, int | float] | None = None,
) -> dict[str, Any]:
    configured = validated_decoder_limits(limits)
    identity = decoder_identity()
    if not identity["available"]:
        raise StagerError(
            "ASSET_DECODER_UNAVAILABLE",
            "The approved local Pillow decoder is unavailable",
        )
    if path.stat().st_size > int(configured["max_source_bytes"]):
        raise StagerError(
            "ASSET_RESOURCE_LIMIT_EXCEEDED",
            f"Asset exceeds source-byte limit: {path.name}",
        )
    try:
        from PIL import Image, ImageFile
    except ImportError as exc:
        raise StagerError(
            "ASSET_DECODER_UNAVAILABLE",
            "The approved local Pillow decoder is unavailable",
        ) from exc
    started = time.monotonic()
    warning_messages: list[str] = []
    previous_truncated = ImageFile.LOAD_TRUNCATED_IMAGES
    previous_pixels = Image.MAX_IMAGE_PIXELS
    ImageFile.LOAD_TRUNCATED_IMAGES = False
    Image.MAX_IMAGE_PIXELS = int(configured["max_pixels_per_frame"])
    try:
        with warnings.catch_warnings(record=True) as captured:
            warnings.simplefilter("always")
            with _decode_alarm(float(configured["max_decode_seconds"])):
                with Image.open(path) as image:
                    detected_format = str(image.format or "").upper()
                    media_by_format = {
                        "PNG": "image/png",
                        "JPEG": "image/jpeg",
                        "GIF": "image/gif",
                        "WEBP": "image/webp",
                        "BMP": "image/bmp",
                        "TIFF": "image/tiff",
                        "AVIF": "image/avif",
                        "HEIF": "image/heic",
                        "HEIC": "image/heic",
                    }
                    decoded_media_type = media_by_format.get(detected_format, "")
                    if decoded_media_type != expected_media_type:
                        raise StagerError(
                            "ASSET_DECODED_METADATA_MISMATCH",
                            f"Decoder format {detected_format} differs from "
                            f"expected {expected_media_type}",
                        )
                    frame_count = int(getattr(image, "n_frames", 1))
                    if frame_count > int(configured["max_frames"]):
                        raise StagerError(
                            "ASSET_RESOURCE_LIMIT_EXCEEDED",
                            f"Asset frame count exceeds limit: {path.name}",
                        )
                    frames: list[dict[str, Any]] = []
                    estimated_bytes = 0
                    for frame_index in range(frame_count):
                        image.seek(frame_index)
                        width, height = image.size
                        if (
                            width > int(configured["max_width"])
                            or height > int(configured["max_height"])
                            or width * height
                            > int(configured["max_pixels_per_frame"])
                        ):
                            raise StagerError(
                                "ASSET_RESOURCE_LIMIT_EXCEEDED",
                                f"Asset dimensions exceed limit: {path.name}",
                            )
                        bands = max(len(image.getbands()), 1)
                        estimated_bytes += width * height * bands
                        if estimated_bytes > int(
                            configured["max_estimated_decoded_bytes"]
                        ):
                            raise StagerError(
                                "ASSET_RESOURCE_LIMIT_EXCEEDED",
                                f"Estimated decoded bytes exceed limit: {path.name}",
                            )
                        image.load()
                        frames.append(
                            {
                                "index": frame_index,
                                "width": width,
                                "height": height,
                                "mode": image.mode,
                            }
                        )
            warning_messages = [str(item.message) for item in captured]
    except StagerError:
        raise
    except Image.DecompressionBombError as exc:
        raise StagerError(
            "ASSET_RESOURCE_LIMIT_EXCEEDED",
            f"Asset exceeds configured decoder pixel limits: {path.name}",
        ) from exc
    except DecoderTimeoutError as exc:
        raise StagerError(
            "ASSET_RESOURCE_LIMIT_EXCEEDED",
            f"Decoder time limit exceeded for {path.name}",
        ) from exc
    except Exception as exc:
        raise StagerError(
            "ASSET_DECODER_FAILURE",
            f"Full decoder validation failed for {path.name}: {exc}",
        ) from exc
    finally:
        ImageFile.LOAD_TRUNCATED_IMAGES = previous_truncated
        Image.MAX_IMAGE_PIXELS = previous_pixels
    if warning_messages:
        raise StagerError(
            "ASSET_DECODER_FAILURE",
            f"Decoder emitted strict-mode warnings for {path.name}",
            details=warning_messages,
        )
    completed_within_time_limit = (
        time.monotonic() - started <= float(configured["max_decode_seconds"])
    )
    if not completed_within_time_limit:
        raise StagerError(
            "ASSET_RESOURCE_LIMIT_EXCEEDED",
            f"Decoder time limit exceeded for {path.name}",
        )
    return {
        "status": "PASS",
        "decoder_identity": identity,
        "limits": configured,
        "detected_format": detected_format,
        "decoded_media_type": decoded_media_type,
        "frame_count": frame_count,
        "frames": frames,
        "estimated_decoded_bytes": estimated_bytes,
        "completed_within_time_limit": True,
        "warnings": [],
        "full_stream_decoded": True,
    }


def _copy_and_validate_assets(
    asset_records: list[dict[str, Any]],
    extraction_root: Path,
    assets_dir: Path,
    *,
    decoder_limits: dict[str, int | float] | None = None,
    test_corrupt_copy: bool = False,
) -> list[dict[str, Any]]:
    copied: list[dict[str, Any]] = []
    if asset_records:
        assets_dir.mkdir()
    for asset in asset_records:
        source_path = Path(asset["source_path"])
        source_hash_before = sha256_file(source_path)
        source_decode = decode_image_fully(
            source_path,
            expected_media_type=asset["detected_media_type"],
            limits=decoder_limits,
        )
        destination = assets_dir / asset["destination_filename"]
        shutil.copyfile(source_path, destination)
        if test_corrupt_copy:
            with destination.open("ab") as handle:
                handle.write(b"\x00")
            test_corrupt_copy = False
        _fsync_file(destination)
        source_hash_after = sha256_file(source_path)
        destination_hash = sha256_file(destination)
        if (
            source_hash_before != asset["source_sha256"]
            or source_hash_after != asset["source_sha256"]
            or destination_hash != asset["source_sha256"]
            or destination.stat().st_size != source_path.stat().st_size
        ):
            raise StagerError(
                "ASSET_DESTINATION_CHECKSUM_MISMATCH",
                f"Source/destination asset checksum mismatch: {source_path.name}",
            )
        destination_signature = converter_core.detect_asset_media_signature(destination)
        if (
            destination_signature["detected_media_type"]
            != asset["detected_media_type"]
            or destination_signature["signature_family"]
            != asset["signature_family"]
        ):
            raise StagerError(
                "ASSET_DESTINATION_SIGNATURE_MISMATCH",
                f"Destination signature mismatch: {source_path.name}",
            )
        destination_decode = decode_image_fully(
            destination,
            expected_media_type=asset["detected_media_type"],
            limits=decoder_limits,
        )
        comparable_source = {
            key: source_decode[key]
            for key in (
                "detected_format",
                "decoded_media_type",
                "frame_count",
                "frames",
                "estimated_decoded_bytes",
            )
        }
        comparable_destination = {
            key: destination_decode[key] for key in comparable_source
        }
        if comparable_source != comparable_destination:
            raise StagerError(
                "ASSET_DECODED_METADATA_MISMATCH",
                f"Source/destination decoded metadata differs: {source_path.name}",
            )
        copied.append(
            {
                "asset_index": asset["asset_index"],
                "asset_pointer": asset["asset_pointer"],
                "source_member": _safe_relative(source_path, extraction_root),
                "original_filename": asset["original_filename"],
                "resolved_export_filename": asset["resolved_export_filename"],
                "declared_media_type": asset["declared_media_type"],
                "detected_media_type": asset["detected_media_type"],
                "signature_family": asset["signature_family"],
                "source_size_bytes": source_path.stat().st_size,
                "destination_size_bytes": destination.stat().st_size,
                "source_sha256_before": source_hash_before,
                "source_sha256_after": source_hash_after,
                "destination_relative_path": f"assets/{destination.name}",
                "destination_sha256": destination_hash,
                "source_decoder": source_decode,
                "destination_decoder": destination_decode,
                "unchanged_copy": True,
            }
        )
    return copied


def _status_from_conversion(manifest: dict[str, Any]) -> tuple[str, list[str]]:
    diagnostics = manifest["diagnostics"]
    validation = manifest["validation"]
    if diagnostics["no_visible_messages"]:
        return "REFUSED", ["EMPTY_VISIBLE_CONVERSATION"]
    if diagnostics["unsupported_visible_parts"]:
        return "REFUSED", ["UNSUPPORTED_VISIBLE_CONTENT"]
    if diagnostics["asset_validation_failure_count"]:
        categories = sorted(
            {
                asset["quarantine_category"]
                for asset in diagnostics["visible_assets"]
                if asset["quarantine_category"]
            }
        )
        return "REFUSED", categories
    if validation["content_fidelity"] != "EXACT":
        return "REFUSED", ["CONTENT_FIDELITY_FAILURE"]
    citation_items = manifest["citation_quarantine"]["items"]
    unknown_citations = sorted(
        {
            item["category"]
            for item in citation_items
            if item["category"] not in CITATION_CATEGORIES
        }
    )
    if unknown_citations:
        return "REFUSED", ["CITATION_CATEGORY_UNKNOWN"]
    if citation_items:
        return "QUARANTINE", sorted({item["category"] for item in citation_items})
    if validation["citation_fidelity"] != "PRESERVED":
        return "REFUSED", ["CITATION_PROVENANCE_FAILURE"]
    return "READY", []


def phase3_engine_identity() -> dict[str, Any]:
    return {
        "engine_version": converter_core.VERSION,
        "copied_working_source": "src/gc_openai_export_stager/converter_core.py",
        "copied_working_source_sha256": sha256_file(
            APPLICATION_ROOT / "src/gc_openai_export_stager/converter_core.py"
        ),
        "immutable_phase3_snapshot": "phase3_source_snapshot/converter_core.py",
        "immutable_phase3_snapshot_sha256": sha256_file(
            APPLICATION_ROOT / "phase3_source_snapshot/converter_core.py"
        ),
        "phase3_cli_snapshot_sha256": sha256_file(
            APPLICATION_ROOT
            / "phase3_source_snapshot/gc_openai_json_to_markdown.py"
        ),
        "active_branch_function": "converter_core.active_branch",
        "visible_message_function": "converter_core.visible_messages",
        "renderer_function": "converter_core.render_markdown",
        "round_trip_function": "converter_core.validate_rendered_markdown",
    }


def _sanitize_conversion_manifest(
    phase3_manifest: dict[str, Any], extraction_root: Path
) -> dict[str, Any]:
    sanitized = copy.deepcopy(phase3_manifest)
    sanitized.pop("generated_at_utc", None)
    for message in sanitized["message_inventory"]:
        message["assets"] = [
            _sanitize_asset_record(asset, extraction_root)
            for asset in message["assets"]
        ]
    sanitized["diagnostics"]["visible_assets"] = [
        _sanitize_asset_record(asset, extraction_root)
        for asset in sanitized["diagnostics"]["visible_assets"]
    ]
    return sanitized


def _package_file_inventory(root: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for path in sorted(root.rglob("*"), key=lambda item: item.relative_to(root).as_posix()):
        if path.is_symlink():
            raise StagerError(
                "PACKAGE_SYMLINK_PROHIBITED",
                f"Package contains a symlink: {path}",
            )
        if path.is_file():
            rows.append(
                {
                    "relative_path": path.relative_to(root).as_posix(),
                    "size_bytes": path.stat().st_size,
                    "sha256": sha256_file(path),
                }
            )
    return rows


def _write_checksum_file(root: Path, rows: list[dict[str, Any]]) -> None:
    lines = [
        f"{row['sha256']}  {row['relative_path']}" for row in rows
    ]
    _write_text_private(root / "PACKAGE_CHECKSUMS.sha256", "\n".join(lines) + "\n")


def _run_acl_tool(arguments: list[str], *, category: str) -> subprocess.CompletedProcess[str]:
    """Run one fixed macOS access-control tool without a shell."""
    executable = Path(arguments[0])
    if executable not in {ACL_CHMOD_PATH, ACL_LS_PATH} or not executable.is_file():
        raise StagerError(
            category,
            f"Required local access-control tool is unavailable: {executable}",
        )
    try:
        result = subprocess.run(
            arguments,
            check=False,
            capture_output=True,
            text=True,
            timeout=10,
            env={"LC_ALL": "C"},
        )
    except (OSError, subprocess.SubprocessError) as exc:
        raise StagerError(
            category,
            f"Local access-control operation failed: {exc}",
        ) from exc
    if result.returncode != 0:
        raise StagerError(
            category,
            "Local access-control operation failed",
            details={
                "executable": str(executable),
                "returncode": result.returncode,
                "stderr": result.stderr.strip(),
            },
        )
    return result


def _acl_user_name() -> str:
    return pwd.getpwuid(os.getuid()).pw_name


def _apply_deny_acl(path: Path, *, precommit_root: bool = False) -> None:
    user = _acl_user_name()
    if path.is_dir():
        permissions = (
            "write,append,writeextattr,delete_child,file_inherit,directory_inherit"
            if precommit_root
            else (
                "write,delete,append,writeattr,writeextattr,delete_child,"
                "file_inherit,directory_inherit"
            )
        )
    else:
        permissions = "write,delete,append,writeattr,writeextattr"
    _run_acl_tool(
        [
            str(ACL_CHMOD_PATH),
            "+a",
            f"{user} deny {permissions}",
            str(path),
        ],
        category="PACKAGE_IMMUTABILITY_UNAVAILABLE",
    )


def _clear_acl(path: Path) -> None:
    _run_acl_tool(
        [str(ACL_CHMOD_PATH), "-N", str(path)],
        category="CLEANUP_ACCESS_CONTROL_FAILURE",
    )


def _acl_listing(path: Path) -> str:
    return _run_acl_tool(
        [str(ACL_LS_PATH), "-lde", str(path)],
        category="PACKAGE_IMMUTABILITY_UNAVAILABLE",
    ).stdout


def _verify_deny_acl(path: Path) -> None:
    listing = _acl_listing(path)
    user_marker = f"user:{_acl_user_name()} deny "
    matching_lines = [
        line.strip() for line in listing.splitlines() if user_marker in line
    ]
    expected = (
        {
            "add_file",
            "delete",
            "add_subdirectory",
            "delete_child",
            "writeattr",
            "writeextattr",
        }
        if path.is_dir()
        else {"write", "delete", "append", "writeattr", "writeextattr"}
    )
    if not any(
        expected.issubset(set(line.split(" deny ", 1)[1].split(",")))
        for line in matching_lines
        if " deny " in line
    ):
        raise StagerError(
            "PACKAGE_IMMUTABILITY_FAILURE",
            f"Completed package path lacks the required deny ACL: {path.name}",
        )
    if os.access(path, os.W_OK):
        raise StagerError(
            "PACKAGE_IMMUTABILITY_FAILURE",
            f"Completed package path remains writable: {path.name}",
        )


def _make_package_immutable(root: Path) -> None:
    """Apply durable read-only modes and explicit deny ACLs before commit."""
    descendants = sorted(
        root.rglob("*"), key=lambda item: len(item.parts), reverse=True
    )
    for path in descendants:
        path.chmod(0o555 if path.is_dir() else 0o444)
        _apply_deny_acl(path)
    root.chmod(0o555)
    # Omitting root delete/writeattr before the atomic rename permits the
    # no-replace commit while already denying content additions and changes.
    _apply_deny_acl(root, precommit_root=True)


def _finalize_committed_package_immutability(root: Path) -> None:
    """Complete and verify the root deny ACL after the atomic rename."""
    _apply_deny_acl(root)
    for path in [root, *root.rglob("*")]:
        if not path.is_symlink():
            _verify_deny_acl(path)


def _clear_owned_tree_access_controls(root: Path) -> None:
    """Clear controls only for an already boundary-validated owned tree."""
    for path in [root, *root.rglob("*")]:
        if not path.is_symlink():
            _clear_acl(path)


def _remove_temporary_package(root: Path, authorized_parent: Path) -> None:
    resolved = root.resolve(strict=False)
    if (
        root.is_symlink()
        or resolved.parent != authorized_parent.resolve()
        or not root.name.startswith(".")
        or ".tmp-" not in root.name
        or not _is_within(resolved, EVIDENCE_ROOT.resolve())
    ):
        raise StagerError(
            "CLEANUP_BOUNDARY_ERROR",
            f"Refusing temporary-package cleanup outside authorized scope: {root}",
        )
    if not root.exists():
        return
    _clear_owned_tree_access_controls(root)
    for path in sorted(root.rglob("*"), key=lambda item: len(item.parts), reverse=True):
        if path.is_symlink():
            path.unlink()
            continue
        path.chmod(0o700 if path.is_dir() else 0o600)
    root.chmod(0o700)
    shutil.rmtree(root)


def _remove_committed_package_after_finalization_failure(
    root: Path, authorized_parent: Path
) -> None:
    resolved = root.resolve(strict=False)
    if (
        root.is_symlink()
        or resolved.parent != authorized_parent.resolve()
        or not _is_within(resolved, EVIDENCE_ROOT.resolve())
    ):
        raise StagerError(
            "CLEANUP_BOUNDARY_ERROR",
            f"Refusing committed-package rollback outside authorized scope: {root}",
        )
    if not root.exists():
        return
    _clear_owned_tree_access_controls(root)
    for path in sorted(root.rglob("*"), key=lambda item: len(item.parts), reverse=True):
        if path.is_symlink():
            path.unlink()
            continue
        path.chmod(0o700 if path.is_dir() else 0o600)
    root.chmod(0o700)
    shutil.rmtree(root)


def _rename_noreplace(source: Path, destination: Path) -> None:
    """Atomically rename a package directory without replacing a destination."""
    if destination.exists() or destination.is_symlink():
        raise StagerError(
            "OUTPUT_ALREADY_EXISTS",
            f"Package destination already exists: {destination}",
        )
    if os.sys.platform == "darwin":
        libc = ctypes.CDLL(None, use_errno=True)
        renamex_np = getattr(libc, "renamex_np", None)
        if renamex_np is None:
            raise StagerError(
                "ATOMIC_NOREPLACE_UNAVAILABLE",
                "macOS renamex_np is unavailable; refusing an unsafe fallback",
            )
        renamex_np.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_uint]
        renamex_np.restype = ctypes.c_int
        result = renamex_np(
            os.fsencode(source), os.fsencode(destination), ctypes.c_uint(0x00000004)
        )
        if result == 0:
            return
        error_number = ctypes.get_errno()
        if error_number in {errno.EEXIST, errno.ENOTEMPTY}:
            raise StagerError(
                "OUTPUT_ALREADY_EXISTS",
                f"Package destination already exists: {destination}",
            )
        raise OSError(error_number, os.strerror(error_number), str(destination))
    raise StagerError(
        "ATOMIC_NOREPLACE_UNAVAILABLE",
        "This runtime lacks an approved atomic directory no-replace primitive",
    )


def refusal_record(
    source_zip: Path,
    conversation_id: str,
    error: StagerError,
    *,
    source_hash_before: str | None = None,
    analysis: dict[str, Any] | None = None,
    source_evidence: dict[str, Any] | None = None,
) -> dict[str, Any]:
    source_path = source_zip.resolve(strict=False)
    source_hash_after = sha256_file(source_path) if source_path.is_file() else None
    if source_hash_before is None:
        source_hash_before = source_hash_after
    if source_evidence is not None:
        source_evidence = copy.deepcopy(source_evidence)
        source_evidence["source_zip_sha256_before"] = source_hash_before
        source_evidence["source_zip_sha256_after"] = source_hash_after
        source_evidence["source_zip_unchanged"] = (
            source_hash_before == source_hash_after
        )
    selection = analysis or {}
    recorded_at = utc_now()
    return {
        "record_type": "gc_openai_export_stager_refusal",
        "schema_version": REFUSAL_SCHEMA_VERSION,
        "recorded_at_utc": recorded_at,
        "stager_version": STAGER_VERSION,
        "terminal_outcome": "REFUSED",
        "stager_status": "REFUSED",
        "conversion_fidelity_status": "FAILED_OR_NOT_RUN",
        "citation_status": "NOT_READY",
        "asset_status": "NOT_READY",
        "package_integrity_status": "NO_PACKAGE",
        "protocol_review_status": "NOT_REVIEWED",
        "timestamp_convention_status": "NOT_REVIEWED",
        "session_classification": "UNDECIDED",
        "factual_review_status": "NOT_REVIEWED",
        "archive_authorization_status": "NOT_AUTHORIZED",
        "optional_advisory_evidence": [],
        "conversation_id": conversation_id,
        "official_zip": str(source_path),
        "official_zip_sha256": source_hash_before,
        "official_zip_sha256_before": source_hash_before,
        "official_zip_sha256_after": source_hash_after,
        "official_zip_unchanged": source_hash_before == source_hash_after,
        "source": source_evidence,
        "source_shard_member": selection.get("source_shard_member"),
        "source_shard_sha256": selection.get("source_shard_sha256"),
        "canonical_conversation_json_sha256": selection.get(
            "canonical_conversation_json_sha256"
        ),
        "failure_categories": [error.category],
        "failure_message": str(error),
        "failure_details": error.details,
        "lifecycle_audit": {
            "event": "STAGING_ATTEMPT_REFUSED",
            "recorded_at_utc": recorded_at,
            "responsible_role": "Phase 5 Stager",
            "stager_version": STAGER_VERSION,
            "conversation_id": conversation_id,
            "official_zip_sha256_before": source_hash_before,
            "official_zip_sha256_after": source_hash_after,
            "outcome": "REFUSED",
            "reason_categories": [error.category],
            "authorization_identifier": "PHASE5_APPROVED_AS_WRITTEN",
            "verifier_invoked": False,
        },
        "responsible_role": "Phase 5 Stager",
        "authorization_identifier": "PHASE5_APPROVED_AS_WRITTEN",
        "transcript_package_created": False,
        "authorized_for_gc_text_files": False,
        "external_retrieval_attempted": False,
        "substitution_attempted": False,
        "verifier_invoked": False,
    }


def stage_export(
    source_zip: Path,
    conversation_id: str,
    package_dir: Path,
    *,
    zip_limits: dict[str, int | float] | None = None,
    decoder_limits: dict[str, int | float] | None = None,
    _test_failure_point: str | None = None,
    _test_corrupt_copy: bool = False,
) -> dict[str, Any]:
    destination = require_output_path(package_dir)
    refusal_path = Path(str(destination) + ".refusal.json")
    require_output_path(refusal_path)
    if destination.exists() or destination.is_symlink():
        error = StagerError(
            "OUTPUT_ALREADY_EXISTS",
            f"Refusing to overwrite existing package: {destination}",
        )
        if not refusal_path.exists():
            record = refusal_record(source_zip, conversation_id, error)
            write_new_json(refusal_path, record)
            return record
        raise error
    if refusal_path.exists() or refusal_path.is_symlink():
        raise StagerError(
            "OUTPUT_ALREADY_EXISTS",
            f"Refusing to overwrite existing refusal record: {refusal_path}",
        )
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary: Path | None = None
    committed = False
    analysis: dict[str, Any] | None = None
    source_path = source_zip.resolve(strict=False)
    source_hash: str | None = (
        sha256_file(source_path) if source_path.is_file() else None
    )
    source_evidence: dict[str, Any] | None = None
    try:
        with extracted_export(source_zip, zip_limits=zip_limits) as context:
            source_hash = context.source_zip_sha256_before
            source_evidence = source_record(context)
            analysis, conversation, _ = analyze_extracted_export(
                context, conversation_id
            )
            source_evidence = source_record(context, analysis)
            if analysis["unsupported_visible_parts"]:
                raise StagerError(
                    "UNSUPPORTED_VISIBLE_CONTENT",
                    "Conversation contains a visible content shape that the "
                    "validated Phase 3 renderer cannot preserve",
                    details=analysis["unsupported_visible_parts"],
                )
            if (
                analysis["schema_comparison"]["schema_compatibility_status"]
                != "VALIDATED"
            ):
                raise StagerError(
                    "SCHEMA_UNVALIDATED",
                    "Observed export schema contains an unvalidated key or shape",
                    details=analysis["schema_comparison"]["unknown_items"],
                )
            markdown, phase3_manifest = converter_core.build_conversion(
                conversation,
                strict=False,
                asset_mode="package",
                export_dir=context.extraction_root,
            )
            technical_status, reasons = _status_from_conversion(phase3_manifest)
            if technical_status == "REFUSED":
                raise StagerError(
                    reasons[0],
                    "Conversion failed a strict technical-fidelity gate",
                    details=reasons,
                )
            asset_records = [
                asset
                for message in phase3_manifest["message_inventory"]
                for asset in message["assets"]
            ]
            temporary = Path(
                tempfile.mkdtemp(
                    prefix=f".{destination.name}.tmp-",
                    dir=str(destination.parent),
                )
            )
            if _test_failure_point == "after_temp_creation":
                raise StagerError("INJECTED_FAILURE", "Injected construction failure")
            transcript_path = temporary / "transcript.md"
            _write_text_private(transcript_path, markdown)
            copied_assets = _copy_and_validate_assets(
                asset_records,
                context.extraction_root,
                temporary / "assets",
                decoder_limits=decoder_limits,
                test_corrupt_copy=_test_corrupt_copy,
            )
            if _test_failure_point == "after_asset_copy":
                raise StagerError("INJECTED_FAILURE", "Injected post-copy failure")
            source_hash_after = sha256_file(context.source_zip)
            if source_hash_after != source_hash:
                raise StagerError(
                    "SOURCE_PACKAGE_CHANGED",
                    "Official ZIP changed during package construction",
                )
            sanitized_phase3 = _sanitize_conversion_manifest(
                phase3_manifest, context.extraction_root
            )
            manifest = {
                "record_type": "gc_openai_export_stager_evidence_package_manifest",
                "schema_version": MANIFEST_SCHEMA_VERSION,
                "stager_version": STAGER_VERSION,
                "phase3_engine": phase3_engine_identity(),
                "conversation_id": conversation_id,
                "source": source_record(context, analysis),
                "selected_source_identity": {
                    "source_shard_member": analysis["source_shard_member"],
                    "source_shard_sha256": analysis["source_shard_sha256"],
                    "canonical_conversation_json_sha256": analysis[
                        "canonical_conversation_json_sha256"
                    ],
                    "current_node": analysis["current_node"],
                },
                "stager_status": technical_status,
                "conversion_fidelity_status": phase3_manifest["validation"][
                    "content_fidelity"
                ],
                "citation_status": "CLEAR"
                if not phase3_manifest["citation_quarantine"]["items"]
                else "QUARANTINE",
                "asset_status": "NOT_APPLICABLE"
                if not phase3_manifest["diagnostics"]["visible_asset_count"]
                else "COMPLETE"
                if len(copied_assets)
                == phase3_manifest["diagnostics"]["visible_asset_count"]
                else "INCOMPLETE",
                "package_integrity_status": "CHECKSUM_INVENTORY_CREATED",
                "protocol_review_status": "NOT_REVIEWED",
                "timestamp_convention_status": "NOT_REVIEWED",
                "session_classification": "UNDECIDED",
                "factual_review_status": "NOT_REVIEWED",
                "archive_authorization_status": "NOT_AUTHORIZED",
                "optional_advisory_evidence": [],
                "conversion": sanitized_phase3,
                "assets": {
                    "same_export_only": True,
                    "visible_asset_count": phase3_manifest["diagnostics"][
                        "visible_asset_count"
                    ],
                    "copied_asset_count": len(copied_assets),
                    "decoder_identity": decoder_identity(),
                    "decoder_limits": {
                        **DEFAULT_DECODER_LIMITS,
                        **(decoder_limits or {}),
                    },
                    "items": copied_assets,
                    "silent_omission": False,
                    "external_retrieval": False,
                    "substitution": False,
                    "repair": False,
                    "transcoding": False,
                    "recompression": False,
                },
                "package": {
                    "format_version": "1.0",
                    "atomic_no_overwrite_commit": True,
                    "manifest_immutable_after_commit": True,
                    "transcript_relative_path": "transcript.md",
                    "transcript_sha256": sha256_file(transcript_path),
                    "transcript_size_bytes": transcript_path.stat().st_size,
                    "checksum_inventory": "PACKAGE_CHECKSUMS.sha256",
                    "package_inventory": "package_inventory.json",
                    "lifecycle_audit": "lifecycle.ndjson",
                },
                "authorized_for_gc_text_files": False,
                "operational_adoption_status": "NOT_AUTHORIZED",
                "verifier_invoked": False,
            }
            _write_json_private(temporary / "manifest.json", manifest)
            lifecycle = {
                "event": "PACKAGE_CREATED",
                "recorded_at_utc": utc_now(),
                "responsible_role": "Phase 5 Stager",
                "stager_version": STAGER_VERSION,
                "conversation_id": conversation_id,
                "official_zip_sha256": source_hash,
                "manifest_sha256": sha256_file(temporary / "manifest.json"),
                "transcript_sha256": sha256_file(transcript_path),
                "outcome": technical_status,
                "reason_categories": reasons,
                "authorization_identifier": "PHASE5_APPROVED_AS_WRITTEN",
                "verifier_invoked": False,
            }
            _write_text_private(
                temporary / "lifecycle.ndjson",
                json.dumps(lifecycle, sort_keys=True, separators=(",", ":")) + "\n",
            )
            initial_inventory = _package_file_inventory(temporary)
            inventory_record = {
                "record_type": "gc_openai_export_stager_package_inventory",
                "schema_version": "1.0",
                "created_at_utc": utc_now(),
                "files": initial_inventory,
                "file_count_excluding_inventory_and_checksum_file": len(
                    initial_inventory
                ),
                "checksum_file_self_excluded": True,
            }
            _write_json_private(temporary / "package_inventory.json", inventory_record)
            checksum_rows = _package_file_inventory(temporary)
            _write_checksum_file(temporary, checksum_rows)
            _fsync_directory(temporary)
            _make_package_immutable(temporary)
            _rename_noreplace(temporary, destination)
            committed = True
            temporary = None
            try:
                _finalize_committed_package_immutability(destination)
            except Exception:
                _remove_committed_package_after_finalization_failure(
                    destination, destination.parent
                )
                committed = False
                raise
            _fsync_directory(destination.parent)
            return manifest
    except StagerError as exc:
        if temporary is not None and temporary.exists():
            _remove_temporary_package(temporary, destination.parent)
        if committed and destination.exists():
            _remove_committed_package_after_finalization_failure(
                destination, destination.parent
            )
        record = refusal_record(
            source_zip,
            conversation_id,
            exc,
            source_hash_before=source_hash,
            analysis=analysis,
            source_evidence=source_evidence,
        )
        write_new_json(refusal_path, record)
        return record
    except Exception as exc:
        if temporary is not None and temporary.exists():
            _remove_temporary_package(temporary, destination.parent)
        if committed and destination.exists():
            _remove_committed_package_after_finalization_failure(
                destination, destination.parent
            )
        error = StagerError(
            "INTERNAL_STAGER_ERROR",
            f"Unexpected staging failure: {exc}",
        )
        record = refusal_record(
            source_zip,
            conversation_id,
            error,
            source_hash_before=source_hash,
            analysis=analysis,
            source_evidence=source_evidence,
        )
        write_new_json(refusal_path, record)
        return record


def _parse_checksum_file(path: Path) -> dict[str, str]:
    checksums: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line:
            continue
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if not match:
            raise StagerError(
                "PACKAGE_CHECKSUM_FILE_INVALID",
                f"Malformed checksum line: {line!r}",
            )
        relative = PurePosixPath(match.group(2))
        if relative.is_absolute() or ".." in relative.parts:
            raise StagerError(
                "PACKAGE_CHECKSUM_FILE_INVALID",
                f"Unsafe checksum path: {relative}",
            )
        if relative.as_posix() in checksums:
            raise StagerError(
                "PACKAGE_CHECKSUM_FILE_INVALID",
                f"Duplicate checksum path: {relative}",
            )
        checksums[relative.as_posix()] = match.group(1)
    return checksums


def _validate_json_schema_subset(
    value: Any, schema: dict[str, Any], *, path: str = "$"
) -> None:
    """Validate the deterministic JSON Schema subset used by Stager schemas."""
    type_name = schema.get("type")
    type_checks: dict[str, Callable[[Any], bool]] = {
        "object": lambda item: isinstance(item, dict),
        "array": lambda item: isinstance(item, list),
        "string": lambda item: isinstance(item, str),
        "boolean": lambda item: isinstance(item, bool),
        "integer": lambda item: isinstance(item, int) and not isinstance(item, bool),
        "number": lambda item: isinstance(item, (int, float))
        and not isinstance(item, bool),
        "null": lambda item: item is None,
    }
    if type_name and (
        type_name not in type_checks or not type_checks[type_name](value)
    ):
        raise StagerError(
            "PACKAGE_MANIFEST_SCHEMA_INVALID",
            f"Schema type mismatch at {path}: expected {type_name}",
        )
    if "const" in schema and value != schema["const"]:
        raise StagerError(
            "PACKAGE_MANIFEST_SCHEMA_INVALID",
            f"Schema constant mismatch at {path}",
        )
    if "enum" in schema and value not in schema["enum"]:
        raise StagerError(
            "PACKAGE_MANIFEST_SCHEMA_INVALID",
            f"Schema enum mismatch at {path}",
        )
    if isinstance(value, str) and len(value) < int(schema.get("minLength", 0)):
        raise StagerError(
            "PACKAGE_MANIFEST_SCHEMA_INVALID",
            f"Schema minimum string length failed at {path}",
        )
    if isinstance(value, list):
        if len(value) < int(schema.get("minItems", 0)):
            raise StagerError(
                "PACKAGE_MANIFEST_SCHEMA_INVALID",
                f"Schema minimum item count failed at {path}",
            )
        item_schema = schema.get("items")
        if isinstance(item_schema, dict):
            for index, item in enumerate(value):
                _validate_json_schema_subset(
                    item, item_schema, path=f"{path}[{index}]"
                )
    if isinstance(value, dict):
        required = schema.get("required", [])
        missing = sorted(set(required) - set(value))
        if missing:
            raise StagerError(
                "PACKAGE_MANIFEST_SCHEMA_INVALID",
                f"Schema required fields are missing at {path}",
                details=missing,
            )
        properties = schema.get("properties", {})
        for key, child_schema in properties.items():
            if key in value and isinstance(child_schema, dict):
                _validate_json_schema_subset(
                    value[key], child_schema, path=f"{path}.{key}"
                )
        if schema.get("additionalProperties") is False:
            unknown = sorted(set(value) - set(properties))
            if unknown:
                raise StagerError(
                    "PACKAGE_MANIFEST_SCHEMA_INVALID",
                    f"Schema contains unknown fields at {path}",
                    details=unknown,
                )


def _require_sha256(value: Any, *, label: str) -> str:
    if not isinstance(value, str) or re.fullmatch(r"[0-9a-f]{64}", value) is None:
        raise StagerError(
            "PACKAGE_MANIFEST_INCONSISTENT",
            f"{label} is not a lowercase SHA-256 digest",
        )
    return value


def _verify_package_inventory_rows(
    inventory: dict[str, Any],
    package: Path,
    expected_paths: set[str],
) -> None:
    if (
        inventory.get("record_type")
        != "gc_openai_export_stager_package_inventory"
        or inventory.get("schema_version") != "1.0"
        or inventory.get("checksum_file_self_excluded") is not True
    ):
        raise StagerError(
            "PACKAGE_INVENTORY_MISMATCH",
            "Package inventory metadata is invalid",
        )
    rows = inventory.get("files")
    if not isinstance(rows, list):
        raise StagerError(
            "PACKAGE_INVENTORY_MISMATCH",
            "Package inventory files field is not a list",
        )
    if inventory.get("file_count_excluding_inventory_and_checksum_file") != len(
        rows
    ):
        raise StagerError(
            "PACKAGE_INVENTORY_MISMATCH",
            "Package inventory file count is stale",
        )
    observed: dict[str, dict[str, Any]] = {}
    for row in rows:
        if not isinstance(row, dict):
            raise StagerError(
                "PACKAGE_INVENTORY_MISMATCH",
                "Package inventory contains a malformed row",
            )
        relative = row.get("relative_path")
        if (
            not isinstance(relative, str)
            or PurePosixPath(relative).is_absolute()
            or ".." in PurePosixPath(relative).parts
            or relative in observed
        ):
            raise StagerError(
                "PACKAGE_INVENTORY_MISMATCH",
                f"Package inventory path is invalid or duplicated: {relative!r}",
            )
        observed[relative] = row
    if set(observed) != expected_paths:
        raise StagerError(
            "PACKAGE_INVENTORY_MISMATCH",
            "Package inventory does not exactly match pre-inventory content files",
            details={
                "missing_from_inventory": sorted(expected_paths - set(observed)),
                "unexpected_in_inventory": sorted(set(observed) - expected_paths),
            },
        )
    for relative, row in observed.items():
        path = package.joinpath(*PurePosixPath(relative).parts)
        if (
            row.get("size_bytes") != path.stat().st_size
            or row.get("sha256") != sha256_file(path)
        ):
            raise StagerError(
                "PACKAGE_INVENTORY_MISMATCH",
                f"Package inventory metadata is stale for {relative}",
            )


def _verify_retained_source_zip(
    source: dict[str, Any],
    manifest: dict[str, Any],
) -> dict[str, str]:
    source_zip_value = source.get("source_zip")
    if not isinstance(source_zip_value, str) or not source_zip_value:
        raise StagerError(
            "PACKAGE_PROVENANCE_INCONSISTENT",
            "Manifest does not identify the retained source ZIP",
        )
    source_zip = Path(source_zip_value)
    try:
        resolved = source_zip.resolve(strict=True)
    except OSError as exc:
        raise StagerError(
            "PACKAGE_PROVENANCE_UNAVAILABLE",
            f"Retained source ZIP is unavailable: {source_zip}",
        ) from exc
    expected_zip_hash = source["source_zip_sha256_before"]
    if (
        source_zip.is_symlink()
        or not resolved.is_file()
        or sha256_file(resolved) != expected_zip_hash
    ):
        raise StagerError(
            "PACKAGE_PROVENANCE_INCONSISTENT",
            "Retained source ZIP path or SHA-256 differs from the manifest",
        )
    inventory = source.get("member_inventory")
    if not isinstance(inventory, list):
        raise StagerError(
            "PACKAGE_PROVENANCE_INCONSISTENT",
            "Manifest ZIP member inventory is malformed",
        )
    expected_by_name: dict[str, dict[str, Any]] = {}
    for row in inventory:
        if (
            not isinstance(row, dict)
            or not isinstance(row.get("member_name"), str)
            or row["member_name"] in expected_by_name
        ):
            raise StagerError(
                "PACKAGE_PROVENANCE_INCONSISTENT",
                "Manifest ZIP member inventory contains an invalid or duplicate name",
            )
        expected_by_name[row["member_name"]] = row
    member_hashes: dict[str, str] = {}
    try:
        with zipfile.ZipFile(resolved, "r") as archive:
            infos = archive.infolist()
            if len(infos) != len(expected_by_name):
                raise StagerError(
                    "PACKAGE_PROVENANCE_INCONSISTENT",
                    "Retained ZIP member count differs from the manifest",
                )
            if len({info.filename for info in infos}) != len(infos):
                raise StagerError(
                    "PACKAGE_PROVENANCE_INCONSISTENT",
                    "Retained ZIP contains duplicate member names",
                )
            for info in infos:
                _validate_member_name(info.filename)
                if _zip_member_is_symlink(info) or info.filename not in expected_by_name:
                    raise StagerError(
                        "PACKAGE_PROVENANCE_INCONSISTENT",
                        f"Retained ZIP member is unsafe or unexpected: {info.filename}",
                    )
                row = expected_by_name[info.filename]
                if (
                    row.get("is_directory") != info.is_dir()
                    or row.get("file_size") != info.file_size
                    or row.get("compressed_size") != info.compress_size
                    or row.get("crc32") != f"{info.CRC:08x}"
                    or row.get("compression_method") != info.compress_type
                    or row.get("date_time") != list(info.date_time)
                ):
                    raise StagerError(
                        "PACKAGE_PROVENANCE_INCONSISTENT",
                        f"Retained ZIP metadata differs for {info.filename}",
                    )
                if not info.is_dir():
                    digest = hashlib.sha256()
                    with archive.open(info, "r") as handle:
                        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                            digest.update(chunk)
                    member_hashes[info.filename] = digest.hexdigest()
                    if member_hashes[info.filename] != row.get("extracted_sha256"):
                        raise StagerError(
                            "PACKAGE_PROVENANCE_INCONSISTENT",
                            f"Retained ZIP member hash differs for {info.filename}",
                        )
            corrupt_member = archive.testzip()
            if corrupt_member is not None:
                raise StagerError(
                    "PACKAGE_PROVENANCE_INCONSISTENT",
                    f"Retained ZIP CRC test failed for {corrupt_member}",
                )

            selected = manifest["selected_source_identity"]
            shard_members = [
                info.filename
                for info in infos
                if PurePosixPath(info.filename).name == "conversations.json"
                or re.fullmatch(
                    r"conversations-\d+\.json",
                    PurePosixPath(info.filename).name,
                )
            ]
            matches: list[tuple[str, dict[str, Any]]] = []
            for member_name in shard_members:
                try:
                    rows = json.loads(
                        archive.read(member_name).decode("utf-8")
                    )
                except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                    raise StagerError(
                        "PACKAGE_PROVENANCE_INCONSISTENT",
                        f"Retained conversation shard is invalid: {member_name}",
                    ) from exc
                if not isinstance(rows, list):
                    raise StagerError(
                        "PACKAGE_PROVENANCE_INCONSISTENT",
                        f"Retained conversation shard is not a list: {member_name}",
                    )
                for conversation in rows:
                    if (
                        isinstance(conversation, dict)
                        and converter_core.get_conversation_id(conversation)
                        == manifest["conversation_id"]
                    ):
                        matches.append((member_name, conversation))
            if len(matches) != 1:
                raise StagerError(
                    "PACKAGE_PROVENANCE_INCONSISTENT",
                    "Retained ZIP no longer contains exactly one selected conversation",
                )
            selected_member, selected_conversation = matches[0]
            if (
                selected_member != selected["source_shard_member"]
                or member_hashes.get(selected_member)
                != selected["source_shard_sha256"]
                or canonical_json_sha256(selected_conversation)
                != selected["canonical_conversation_json_sha256"]
                or selected_conversation.get("current_node")
                != selected["current_node"]
            ):
                raise StagerError(
                    "PACKAGE_PROVENANCE_INCONSISTENT",
                    "Retained exact-ID conversation identity differs from the manifest",
                )
    except StagerError:
        raise
    except (zipfile.BadZipFile, EOFError, OSError, RuntimeError, zlib.error) as exc:
        raise StagerError(
            "PACKAGE_PROVENANCE_INCONSISTENT",
            f"Retained source ZIP verification failed: {exc}",
        ) from exc
    return member_hashes


def _verify_source_bound_derivative(
    manifest: dict[str, Any], package: Path
) -> None:
    """Reconstruct the derivative independently from the retained source ZIP."""
    source = manifest["source"]
    extraction = source.get("extraction")
    if not isinstance(extraction, dict):
        raise StagerError(
            "PACKAGE_PROVENANCE_INCONSISTENT",
            "Manifest extraction evidence is absent or malformed",
        )
    zip_limits = validated_zip_limits(extraction.get("limits"))
    assets_record = manifest["assets"]
    decoder_limits = validated_decoder_limits(assets_record.get("decoder_limits"))
    current_decoder = decoder_identity()
    if assets_record.get("decoder_identity") != current_decoder:
        raise StagerError(
            "PACKAGE_DECODER_EVIDENCE_INCONSISTENT",
            "Manifest decoder identity differs from the approved local runtime",
        )

    source_zip = Path(source["source_zip"])
    try:
        with extracted_export(source_zip, zip_limits=zip_limits) as context:
            analysis, conversation, _ = analyze_extracted_export(
                context, manifest["conversation_id"]
            )
            independently_observed_source = source_record(context, analysis)
            if independently_observed_source != source:
                raise StagerError(
                    "PACKAGE_PROVENANCE_INCONSISTENT",
                    "Manifest source evidence differs from independent re-extraction",
                )
            markdown, phase3_manifest = converter_core.build_conversion(
                conversation,
                strict=False,
                asset_mode="package",
                export_dir=context.extraction_root,
            )
            independently_sanitized = _sanitize_conversion_manifest(
                phase3_manifest, context.extraction_root
            )
            if independently_sanitized != manifest["conversion"]:
                raise StagerError(
                    "PACKAGE_SOURCE_DERIVATIVE_MISMATCH",
                    "Manifest conversion evidence differs from independent reconstruction",
                )
            transcript_bytes = (package / "transcript.md").read_bytes()
            if transcript_bytes != markdown.encode("utf-8"):
                raise StagerError(
                    "PACKAGE_SOURCE_DERIVATIVE_MISMATCH",
                    "Packaged transcript bytes differ from independent reconstruction",
                )

            technical_status, _ = _status_from_conversion(phase3_manifest)
            citation_items = phase3_manifest["citation_quarantine"]["items"]
            expected_citation_status = "QUARANTINE" if citation_items else "CLEAR"
            source_assets = [
                asset
                for message in phase3_manifest["message_inventory"]
                for asset in message["assets"]
            ]
            expected_asset_status = (
                "COMPLETE" if source_assets else "NOT_APPLICABLE"
            )
            if (
                technical_status == "REFUSED"
                or manifest["stager_status"] != technical_status
                or manifest["conversion_fidelity_status"]
                != phase3_manifest["validation"]["content_fidelity"]
                or manifest["citation_status"] != expected_citation_status
                or manifest["asset_status"] != expected_asset_status
            ):
                raise StagerError(
                    "PACKAGE_STATUS_INCONSISTENT",
                    "Package statuses differ from independent source reconstruction",
                )

            recorded_assets = assets_record.get("items")
            if not isinstance(recorded_assets, list) or len(recorded_assets) != len(
                source_assets
            ):
                raise StagerError(
                    "PACKAGE_ASSET_INCONSISTENT",
                    "Recorded assets differ in count from source reconstruction",
                )
            for source_asset, recorded in zip(
                source_assets, recorded_assets, strict=True
            ):
                source_path = Path(source_asset["source_path"])
                if (
                    source_path.is_symlink()
                    or not source_path.is_file()
                    or not _is_within(
                        source_path.resolve(), context.extraction_root.resolve()
                    )
                ):
                    raise StagerError(
                        "PACKAGE_ASSET_INCONSISTENT",
                        "Reconstructed source asset path is absent or unsafe",
                    )
                destination_relative = (
                    f"assets/{source_asset['destination_filename']}"
                )
                destination_path = package.joinpath(
                    *PurePosixPath(destination_relative).parts
                )
                if destination_path.is_symlink() or not destination_path.is_file():
                    raise StagerError(
                        "PACKAGE_ASSET_INCONSISTENT",
                        f"Packaged authoritative asset is absent: {destination_relative}",
                    )
                source_hash_before = sha256_file(source_path)
                source_signature = converter_core.detect_asset_media_signature(
                    source_path
                )
                destination_signature = (
                    converter_core.detect_asset_media_signature(destination_path)
                )
                expected_media_type = source_asset["detected_media_type"]
                if (
                    source_signature["detected_media_type"] != expected_media_type
                    or source_signature["signature_family"]
                    != source_asset["signature_family"]
                    or destination_signature != source_signature
                ):
                    raise StagerError(
                        "PACKAGE_ASSET_INCONSISTENT",
                        f"Source/destination signature mismatch: {destination_relative}",
                    )
                source_decode = decode_image_fully(
                    source_path,
                    expected_media_type=expected_media_type,
                    limits=decoder_limits,
                )
                destination_decode = decode_image_fully(
                    destination_path,
                    expected_media_type=expected_media_type,
                    limits=decoder_limits,
                )
                source_hash_after = sha256_file(source_path)
                destination_hash = sha256_file(destination_path)
                expected_record = {
                    "asset_index": source_asset["asset_index"],
                    "asset_pointer": source_asset["asset_pointer"],
                    "source_member": _safe_relative(
                        source_path, context.extraction_root
                    ),
                    "original_filename": source_asset["original_filename"],
                    "resolved_export_filename": source_asset[
                        "resolved_export_filename"
                    ],
                    "declared_media_type": source_asset["declared_media_type"],
                    "detected_media_type": expected_media_type,
                    "signature_family": source_asset["signature_family"],
                    "source_size_bytes": source_path.stat().st_size,
                    "destination_size_bytes": destination_path.stat().st_size,
                    "source_sha256_before": source_hash_before,
                    "source_sha256_after": source_hash_after,
                    "destination_relative_path": destination_relative,
                    "destination_sha256": destination_hash,
                    "source_decoder": source_decode,
                    "destination_decoder": destination_decode,
                    "unchanged_copy": True,
                }
                if expected_record != recorded:
                    raise StagerError(
                        "PACKAGE_SOURCE_DERIVATIVE_MISMATCH",
                        f"Asset evidence differs from independent reconstruction: "
                        f"{destination_relative}",
                    )
                comparable_fields = (
                    "detected_format",
                    "decoded_media_type",
                    "frame_count",
                    "frames",
                    "estimated_decoded_bytes",
                )
                if any(
                    source_decode[field] != destination_decode[field]
                    for field in comparable_fields
                ):
                    raise StagerError(
                        "PACKAGE_ASSET_INCONSISTENT",
                        f"Source/destination decoded metadata differs: "
                        f"{destination_relative}",
                    )
    except StagerError:
        raise
    except (KeyError, TypeError, ValueError, OSError) as exc:
        raise StagerError(
            "PACKAGE_SOURCE_DERIVATIVE_MISMATCH",
            f"Independent source reconstruction failed: {exc}",
        ) from exc


def _verify_manifest_consistency(
    manifest: dict[str, Any], package: Path, manifest_path: Path
) -> None:
    schema_path = APPLICATION_ROOT / "schemas/evidence_package_manifest.schema.json"
    schema = load_json(schema_path)
    _validate_json_schema_subset(manifest, schema)
    if (
        manifest.get("optional_advisory_evidence") != []
        or manifest.get("operational_adoption_status") != "NOT_AUTHORIZED"
        or manifest.get("verifier_invoked") is not False
    ):
        raise StagerError(
            "PACKAGE_MANIFEST_INCONSISTENT",
            "Immutable technical manifest contains impermissible later-state evidence",
        )
    transcript = package / "transcript.md"
    transcript_hash = sha256_file(transcript)
    package_record = manifest["package"]
    if (
        package_record.get("transcript_relative_path") != "transcript.md"
        or package_record.get("transcript_sha256") != transcript_hash
        or package_record.get("transcript_size_bytes") != transcript.stat().st_size
        or package_record.get("checksum_inventory") != "PACKAGE_CHECKSUMS.sha256"
        or package_record.get("package_inventory") != "package_inventory.json"
        or package_record.get("lifecycle_audit") != "lifecycle.ndjson"
        or package_record.get("atomic_no_overwrite_commit") is not True
        or package_record.get("manifest_immutable_after_commit") is not True
    ):
        raise StagerError(
            "PACKAGE_MANIFEST_INCONSISTENT",
            "Manifest package metadata does not match packaged evidence",
        )

    phase3 = manifest.get("phase3_engine")
    if not isinstance(phase3, dict):
        raise StagerError(
            "PACKAGE_PROVENANCE_INCONSISTENT",
            "Manifest Phase 3 source identity is absent or malformed",
        )
    expected_phase3_hashes = {
        "copied_working_source_sha256": sha256_file(
            APPLICATION_ROOT / "src/gc_openai_export_stager/converter_core.py"
        ),
        "immutable_phase3_snapshot_sha256": sha256_file(
            APPLICATION_ROOT / "phase3_source_snapshot/converter_core.py"
        ),
        "phase3_cli_snapshot_sha256": sha256_file(
            APPLICATION_ROOT
            / "phase3_source_snapshot/gc_openai_json_to_markdown.py"
        ),
    }
    if any(phase3.get(key) != value for key, value in expected_phase3_hashes.items()):
        raise StagerError(
            "PACKAGE_PROVENANCE_INCONSISTENT",
            "Manifest Phase 3 source identity does not match retained source",
        )

    source = manifest["source"]
    source_before = _require_sha256(
        source.get("source_zip_sha256_before"), label="source ZIP pre-hash"
    )
    if (
        source.get("source_zip_sha256_after") != source_before
        or source.get("source_zip_unchanged") is not True
        or source.get("zip_integrity_status") != "PASS"
        or source.get("member_count") != len(source.get("member_inventory", []))
        or source.get("superpower_used_as_source") is not False
    ):
        raise StagerError(
            "PACKAGE_PROVENANCE_INCONSISTENT",
            "Manifest ZIP source-integrity metadata is inconsistent",
        )
    for row in source["member_inventory"]:
        if not isinstance(row, dict) or (
            not row.get("is_directory")
            and re.fullmatch(r"[0-9a-f]{64}", str(row.get("extracted_sha256")))
            is None
        ):
            raise StagerError(
                "PACKAGE_PROVENANCE_INCONSISTENT",
                "Manifest contains an invalid ZIP member inventory row",
            )
    selection = source["selection"]
    selected = manifest["selected_source_identity"]
    expected_selected = {
        "source_shard_member": selection.get("source_shard_member"),
        "source_shard_sha256": selection.get("source_shard_sha256"),
        "canonical_conversation_json_sha256": selection.get(
            "canonical_conversation_json_sha256"
        ),
        "current_node": selection.get("current_node"),
    }
    if (
        selected != expected_selected
        or selection.get("conversation_id") != manifest["conversation_id"]
        or selection.get("match_method")
        != "EXACT_ID_EQUALITY_ACROSS_ALL_SHARDS"
        or selection.get("match_count") != 1
        or selection.get("schema_comparison", {}).get(
            "schema_compatibility_status"
        )
        != "VALIDATED"
        or selection.get("unsupported_visible_parts") != []
    ):
        raise StagerError(
            "PACKAGE_PROVENANCE_INCONSISTENT",
            "Manifest selected-conversation identity is inconsistent",
        )
    _require_sha256(
        selected["source_shard_sha256"], label="selected source shard hash"
    )
    _require_sha256(
        selected["canonical_conversation_json_sha256"],
        label="canonical conversation JSON hash",
    )
    retained_member_hashes = _verify_retained_source_zip(source, manifest)

    conversion = manifest["conversion"]
    computed_status, _ = _status_from_conversion(conversion)
    if (
        computed_status == "REFUSED"
        or manifest["stager_status"] != computed_status
        or manifest["conversion_fidelity_status"] != "EXACT"
        or conversion.get("validation", {}).get("content_fidelity") != "EXACT"
    ):
        raise StagerError(
            "PACKAGE_STATUS_INCONSISTENT",
            "Manifest technical status does not match conversion evidence",
        )
    citation_items = conversion.get("citation_quarantine", {}).get("items", [])
    expected_citation_status = "QUARANTINE" if citation_items else "CLEAR"
    if manifest["citation_status"] != expected_citation_status:
        raise StagerError(
            "PACKAGE_STATUS_INCONSISTENT",
            "Manifest citation status does not match quarantine evidence",
        )
    if any(item.get("category") not in CITATION_CATEGORIES for item in citation_items):
        raise StagerError(
            "PACKAGE_STATUS_INCONSISTENT",
            "Manifest contains an unknown citation-quarantine category",
        )

    assets = manifest["assets"]
    asset_items = assets.get("items")
    if not isinstance(asset_items, list):
        raise StagerError(
            "PACKAGE_ASSET_INCONSISTENT",
            "Manifest asset items are malformed",
        )
    visible_count = conversion.get("diagnostics", {}).get("visible_asset_count")
    if (
        assets.get("same_export_only") is not True
        or assets.get("visible_asset_count") != visible_count
        or assets.get("copied_asset_count") != len(asset_items)
        or visible_count != len(asset_items)
        or any(
            assets.get(field) is not False
            for field in (
                "silent_omission",
                "external_retrieval",
                "substitution",
                "repair",
                "transcoding",
                "recompression",
            )
        )
    ):
        raise StagerError(
            "PACKAGE_ASSET_INCONSISTENT",
            "Manifest asset authority or count metadata is inconsistent",
        )
    expected_asset_status = "COMPLETE" if asset_items else "NOT_APPLICABLE"
    if manifest["asset_status"] != expected_asset_status:
        raise StagerError(
            "PACKAGE_STATUS_INCONSISTENT",
            "Manifest asset status does not match asset evidence",
        )
    expected_asset_paths: set[str] = set()
    for item in asset_items:
        relative = item.get("destination_relative_path")
        if (
            not isinstance(relative, str)
            or not relative.startswith("assets/")
            or relative in expected_asset_paths
        ):
            raise StagerError(
                "PACKAGE_ASSET_INCONSISTENT",
                "Manifest asset path is invalid or duplicated",
            )
        expected_asset_paths.add(relative)
        asset_path = package.joinpath(*PurePosixPath(relative).parts)
        if not asset_path.is_file() or asset_path.is_symlink():
            raise StagerError(
                "PACKAGE_ASSET_INCONSISTENT",
                f"Manifest asset is missing or unsafe: {relative}",
            )
        destination_hash = sha256_file(asset_path)
        source_hash = _require_sha256(
            item.get("source_sha256_before"), label=f"{relative} source hash"
        )
        if (
            item.get("source_sha256_after") != source_hash
            or item.get("destination_sha256") != source_hash
            or destination_hash != source_hash
            or item.get("source_size_bytes") != asset_path.stat().st_size
            or item.get("destination_size_bytes") != asset_path.stat().st_size
            or item.get("unchanged_copy") is not True
            or retained_member_hashes.get(item.get("source_member"))
            != source_hash
            or item.get("declared_media_type") != item.get("detected_media_type")
            or item.get("source_decoder", {}).get("status") != "PASS"
            or item.get("destination_decoder", {}).get("status") != "PASS"
        ):
            raise StagerError(
                "PACKAGE_ASSET_INCONSISTENT",
                f"Manifest asset hashes or decoder results are inconsistent: {relative}",
            )
        signature = converter_core.detect_asset_media_signature(asset_path)
        if (
            signature["detected_media_type"] != item["detected_media_type"]
            or signature["signature_family"] != item["signature_family"]
        ):
            raise StagerError(
                "PACKAGE_ASSET_INCONSISTENT",
                f"Packaged asset signature differs from the manifest: {relative}",
            )
    actual_asset_paths = {
        path.relative_to(package).as_posix()
        for path in package.rglob("assets/*")
        if path.is_file()
    }
    if actual_asset_paths != expected_asset_paths:
        raise StagerError(
            "PACKAGE_ASSET_INCONSISTENT",
            "Packaged asset set differs from manifest asset evidence",
        )

    _verify_source_bound_derivative(manifest, package)

    lifecycle_path = package / "lifecycle.ndjson"
    lifecycle_lines = lifecycle_path.read_text(encoding="utf-8").splitlines()
    if len(lifecycle_lines) != 1:
        raise StagerError(
            "PACKAGE_LIFECYCLE_INCONSISTENT",
            "Immutable package lifecycle must contain one creation event",
        )
    try:
        lifecycle = json.loads(lifecycle_lines[0])
    except json.JSONDecodeError as exc:
        raise StagerError(
            "PACKAGE_LIFECYCLE_INCONSISTENT",
            "Package lifecycle record is invalid JSON",
        ) from exc
    if (
        lifecycle.get("event") != "PACKAGE_CREATED"
        or lifecycle.get("responsible_role") != "Phase 5 Stager"
        or lifecycle.get("stager_version") != manifest["stager_version"]
        or lifecycle.get("conversation_id") != manifest["conversation_id"]
        or lifecycle.get("official_zip_sha256") != source_before
        or lifecycle.get("manifest_sha256") != sha256_file(manifest_path)
        or lifecycle.get("transcript_sha256") != transcript_hash
        or lifecycle.get("outcome") != manifest["stager_status"]
        or lifecycle.get("authorization_identifier")
        != "PHASE5_APPROVED_AS_WRITTEN"
        or lifecycle.get("verifier_invoked") is not False
    ):
        raise StagerError(
            "PACKAGE_LIFECYCLE_INCONSISTENT",
            "Package lifecycle record does not match manifest and transcript evidence",
        )


def verify_package_data(package_dir: Path) -> dict[str, Any]:
    package = package_dir.resolve(strict=True)
    if package_dir.is_symlink() or not package.is_dir():
        raise StagerError(
            "PACKAGE_PATH_INVALID",
            f"Package must be a non-symlink directory: {package_dir}",
        )
    if not _is_within(package, EVIDENCE_ROOT.resolve()):
        raise StagerError(
            "OUTPUT_BOUNDARY_ERROR",
            f"Package is outside the authorized staging root: {package}",
        )
    symlinks = [
        path.relative_to(package).as_posix()
        for path in package.rglob("*")
        if path.is_symlink()
    ]
    if symlinks:
        raise StagerError(
            "PACKAGE_SYMLINK_PROHIBITED",
            "Completed package contains one or more symlinks",
            details=symlinks,
        )
    checksum_path = package / "PACKAGE_CHECKSUMS.sha256"
    manifest_path = package / "manifest.json"
    inventory_path = package / "package_inventory.json"
    for required in (
        checksum_path,
        manifest_path,
        inventory_path,
        package / "transcript.md",
        package / "lifecycle.ndjson",
    ):
        if not required.is_file() or required.is_symlink():
            raise StagerError(
                "PACKAGE_INVENTORY_INCOMPLETE",
                f"Required package file is absent or unsafe: {required.name}",
            )
    checksums = _parse_checksum_file(checksum_path)
    actual_files = {
        path.relative_to(package).as_posix()
        for path in package.rglob("*")
        if path.is_file() and path != checksum_path
    }
    if set(checksums) != actual_files:
        raise StagerError(
            "PACKAGE_INVENTORY_MISMATCH",
            "Checksum inventory does not exactly match package files",
            details={
                "missing_from_checksums": sorted(actual_files - set(checksums)),
                "missing_from_package": sorted(set(checksums) - actual_files),
            },
        )
    mismatches: list[str] = []
    for relative, expected in sorted(checksums.items()):
        path = package.joinpath(*PurePosixPath(relative).parts)
        if sha256_file(path) != expected:
            mismatches.append(relative)
    if mismatches:
        raise StagerError(
            "PACKAGE_CHECKSUM_MISMATCH",
            "One or more package checksums do not match",
            details=mismatches,
        )
    manifest = load_json(manifest_path)
    inventory = load_json(inventory_path)
    expected_pre_inventory = actual_files - {"package_inventory.json"}
    _verify_package_inventory_rows(inventory, package, expected_pre_inventory)
    try:
        _verify_manifest_consistency(manifest, package, manifest_path)
    except StagerError:
        raise
    except (KeyError, TypeError, ValueError, AttributeError) as exc:
        raise StagerError(
            "PACKAGE_MANIFEST_INCONSISTENT",
            f"Manifest consistency validation failed: {exc}",
        ) from exc
    if manifest.get("authorized_for_gc_text_files") is not False:
        raise StagerError(
            "ARCHIVE_AUTHORIZATION_BOUNDARY_FAILURE",
            "Package incorrectly claims archive authorization",
        )
    expected_directories = {"assets"} if manifest["assets"]["items"] else set()
    actual_directories = {
        path.relative_to(package).as_posix()
        for path in package.rglob("*")
        if path.is_dir()
    }
    if actual_directories != expected_directories:
        raise StagerError(
            "PACKAGE_INVENTORY_MISMATCH",
            "Package contains an unexpected or missing directory",
            details={
                "expected_directories": sorted(expected_directories),
                "actual_directories": sorted(actual_directories),
            },
        )
    writable_files = [
        path.relative_to(package).as_posix()
        for path in package.rglob("*")
        if path.is_file() and path.stat().st_mode & stat.S_IWUSR
    ]
    if writable_files:
        raise StagerError(
            "PACKAGE_IMMUTABILITY_FAILURE",
            "Completed package contains owner-writable files",
            details=writable_files,
        )
    if os.sys.platform != "darwin":
        raise StagerError(
            "PACKAGE_IMMUTABILITY_UNAVAILABLE",
            "The approved deny-ACL package control is available only on macOS",
        )
    for path in [package, *package.rglob("*")]:
        if not path.is_symlink():
            _verify_deny_acl(path)
    return {
        "package": str(package),
        "stager_status": manifest["stager_status"],
        "conversion_fidelity_status": manifest["conversion_fidelity_status"],
        "citation_status": manifest["citation_status"],
        "asset_status": manifest["asset_status"],
        "package_integrity_status": "VERIFIED",
        "protocol_review_status": manifest["protocol_review_status"],
        "timestamp_convention_status": manifest["timestamp_convention_status"],
        "session_classification": manifest["session_classification"],
        "factual_review_status": manifest["factual_review_status"],
        "archive_authorization_status": manifest["archive_authorization_status"],
        "optional_advisory_evidence": manifest["optional_advisory_evidence"],
        "manifest_sha256": sha256_file(manifest_path),
        "transcript_sha256": sha256_file(package / "transcript.md"),
        "checksum_file_sha256": sha256_file(checksum_path),
        "verified_file_count": len(checksums),
        "source_bound_reconstruction_verified": True,
        "manifest_immutable": True,
        "package_immutable": True,
        "immutable_deny_acl_verified": True,
        "authorized_for_gc_text_files": False,
        "verifier_invoked": False,
    }


def verify_package(package_dir: Path, record_path: Path) -> dict[str, Any]:
    destination = require_output_path(record_path, must_not_exist=True)
    try:
        result = verify_package_data(package_dir)
        record = {
            "record_type": "gc_openai_export_stager_package_verification",
            "schema_version": "1.0",
            "verified_at_utc": utc_now(),
            "stager_version": STAGER_VERSION,
            "status": "PASS",
            **result,
        }
    except StagerError as exc:
        record = {
            "record_type": "gc_openai_export_stager_package_verification",
            "schema_version": "1.0",
            "verified_at_utc": utc_now(),
            "stager_version": STAGER_VERSION,
            "status": "FAIL",
            "package_integrity_status": "FAILED",
            "failure_categories": [exc.category],
            "failure_message": str(exc),
            "failure_details": exc.details,
            "verifier_invoked": False,
        }
    write_new_json(destination, record)
    return record


def validate_optional_advisory_evidence(
    items: list[dict[str, Any]], reviewed_markdown_sha256: str
) -> list[dict[str, Any]]:
    validated: list[dict[str, Any]] = []
    for index, item in enumerate(items):
        record = copy.deepcopy(item)
        required = {
            "evidence_type",
            "label",
            "record_path",
            "record_sha256",
            "analyzed_source_sha256",
        }
        missing = sorted(required - set(record))
        if missing:
            record["association_valid"] = False
            record["association_status"] = "INVALID_MISSING_GENERIC_FIELDS"
            record["missing_fields"] = missing
        elif re.fullmatch(r"[0-9a-f]{64}", str(record["record_sha256"])) is None:
            record["association_valid"] = False
            record["association_status"] = "INVALID_RECORD_SHA256_FORMAT"
        elif re.fullmatch(
            r"[0-9a-f]{64}", str(record["analyzed_source_sha256"])
        ) is None:
            record["association_valid"] = False
            record["association_status"] = "INVALID_SOURCE_SHA256_FORMAT"
        elif record["analyzed_source_sha256"] != reviewed_markdown_sha256:
            record["association_valid"] = False
            record["association_status"] = "INVALID_SOURCE_HASH_MISMATCH"
        else:
            advisory_path = Path(str(record["record_path"]))
            try:
                resolved = advisory_path.resolve(strict=True)
            except (OSError, RuntimeError):
                resolved = None
            if (
                not advisory_path.is_absolute()
                or advisory_path.is_symlink()
                or resolved is None
                or not resolved.is_file()
                or not _is_within(resolved, EVIDENCE_ROOT.resolve())
            ):
                record["association_valid"] = False
                record["association_status"] = "INVALID_RECORD_PATH"
            elif sha256_file(resolved) != record["record_sha256"]:
                record["association_valid"] = False
                record["association_status"] = "INVALID_RECORD_HASH_MISMATCH"
                record["record_path_resolved"] = str(resolved)
            else:
                record["association_valid"] = True
                record["association_status"] = "VALID_OPTIONAL_ASSOCIATION"
                record["record_path_resolved"] = str(resolved)
        record["index"] = index
        validated.append(record)
    return validated


REQUIRED_HUMAN_REVIEW_FIELDS = (
    "reviewer",
    "reviewed_at",
    "identity_reconciled",
    "markdown_reviewed",
    "manifest_reviewed",
    "citations_reviewed",
    "assets_reviewed",
    "prompt_35_reviewed",
    "protocol_review_status",
    "timestamp_convention_status",
    "filename_reviewed",
    "proposed_filename",
    "topic_classification_reviewed",
    "session_classification",
    "proposed_archive_path",
    "spreadsheet_values_reviewed",
    "proposed_spreadsheet_values",
    "factual_review_status",
    "retention_inventory_reviewed",
    "review_decision",
)

REQUIRED_TRUE_REVIEW_CONFIRMATIONS = {
    "identity_reconciled",
    "markdown_reviewed",
    "manifest_reviewed",
    "citations_reviewed",
    "assets_reviewed",
    "prompt_35_reviewed",
    "filename_reviewed",
    "topic_classification_reviewed",
    "spreadsheet_values_reviewed",
    "retention_inventory_reviewed",
}


def review_completeness(manual_review: dict[str, Any]) -> dict[str, Any]:
    missing = [
        field
        for field in REQUIRED_HUMAN_REVIEW_FIELDS
        if field not in manual_review
        or manual_review[field] is None
        or manual_review[field] == ""
        or (
            field in REQUIRED_TRUE_REVIEW_CONFIRMATIONS
            and manual_review[field] is not True
        )
    ]
    return {
        "status": "COMPLETE" if not missing else "REVIEW_INCOMPLETE",
        "missing_required_fields": missing,
        "optional_advisory_evidence_required": False,
        "optional_advisory_evidence_absence_is_valid": True,
    }


def prepare_review(package_dir: Path, record_path: Path) -> dict[str, Any]:
    destination = require_output_path(record_path, must_not_exist=True)
    verification = verify_package_data(package_dir)
    optional_evidence: list[dict[str, Any]] = []
    manual_review = {
        "reviewer": None,
        "reviewed_at": None,
        "identity_reconciled": None,
        "markdown_reviewed": None,
        "manifest_reviewed": None,
        "citations_reviewed": None,
        "assets_reviewed": None,
        "prompt_35_reviewed": None,
        "protocol_review_status": "NOT_REVIEWED",
        "timestamp_convention_status": "NOT_REVIEWED",
        "filename_reviewed": None,
        "proposed_filename": None,
        "topic_classification_reviewed": None,
        "session_classification": "UNDECIDED",
        "proposed_archive_path": None,
        "spreadsheet_values_reviewed": None,
        "proposed_spreadsheet_values": None,
        "factual_review_status": "NOT_REVIEWED",
        "retention_inventory_reviewed": None,
        "review_decision": None,
        "review_notes": None,
    }
    bundle = {
        "record_type": "gc_openai_export_stager_review_bundle",
        "schema_version": REVIEW_SCHEMA_VERSION,
        "prepared_at_utc": utc_now(),
        "stager_version": STAGER_VERSION,
        "technical_evidence": verification,
        "stager_status": verification["stager_status"],
        "conversion_fidelity_status": verification["conversion_fidelity_status"],
        "citation_status": verification["citation_status"],
        "asset_status": verification["asset_status"],
        "package_integrity_status": verification["package_integrity_status"],
        "protocol_review_status": "NOT_REVIEWED",
        "timestamp_convention_status": "NOT_REVIEWED",
        "session_classification": "UNDECIDED",
        "factual_review_status": "NOT_REVIEWED",
        "archive_authorization_status": "NOT_AUTHORIZED",
        "optional_advisory_evidence": optional_evidence,
        "manual_review": manual_review,
        "manual_review_completeness": review_completeness(manual_review),
        "acceptance_request": {
            "record_type": "grand_chronology_archive_acceptance_request",
            "schema_version": "1.0-phase5",
            "status": "UNCOMPLETED_TEMPLATE_NOT_AUTHORIZATION",
            "requested": False,
            "package_manifest_sha256": verification["manifest_sha256"],
            "staged_markdown_sha256": verification["transcript_sha256"],
            "absolute_final_path": None,
            "exact_spreadsheet_row": None,
            "owner_decision": "PENDING",
            "authorization_identifier": None,
        },
        "authorized_for_gc_text_files": False,
        "verifier_invoked": False,
    }
    write_new_json(destination, bundle)
    return bundle


def build_additive_reconciliation_record(
    *,
    immutable_test_record_path: str,
    immutable_test_record_sha256: str,
    failed_step: str,
    failure_reason: str,
) -> dict[str, Any]:
    """Prepare a safe additive reconciliation record without changing its source."""
    return {
        "record_type": "grand_chronology_additive_reconciliation",
        "schema_version": "1.0-phase5-test-contract",
        "relationship_type": "DOWNSTREAM_STEP_INCOMPLETE",
        "original_path": immutable_test_record_path,
        "original_sha256": immutable_test_record_sha256,
        "failed_step": failed_step,
        "failure_reason": failure_reason,
        "original_record_modified": False,
        "archive_action_authorized": False,
        "spreadsheet_action_authorized": False,
    }


def build_additive_correction_relationship(
    *,
    original_path: str,
    original_sha256: str,
    reason: str,
    author: str,
    relationship_date: str,
    superseding_sha256: str | None = None,
) -> dict[str, Any]:
    """Prepare an additive correction relationship; never edit the original."""
    return {
        "record_type": "grand_chronology_additive_correction_relationship",
        "schema_version": "1.0-phase5-test-contract",
        "relationship_type": "ERRATUM_OR_SUPERSEDING_RECORD",
        "original_path": original_path,
        "original_sha256": original_sha256,
        "reason": reason,
        "author": author,
        "relationship_date": relationship_date,
        "superseding_sha256": superseding_sha256,
        "original_record_modified": False,
        "in_place_correction_authorized": False,
    }


def status_exit_code(record: dict[str, Any]) -> int:
    if record.get("status") == "FAIL":
        return 2
    if record.get("stager_status") == "REFUSED":
        return 2
    return 0
