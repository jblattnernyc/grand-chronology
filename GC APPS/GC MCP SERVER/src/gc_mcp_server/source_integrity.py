"""Source-file integrity operations for indexed Grand Chronology transcripts."""

from __future__ import annotations

import hashlib
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict

from .errors import SessionNotFoundError, UnsupportedTranscriptError


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _modified_at_utc(path: Path) -> str:
    modified = datetime.fromtimestamp(path.stat().st_mtime, timezone.utc)
    return modified.replace(microsecond=0).isoformat().replace("+00:00", "Z")


class SourceIntegrityChecker:
    """Validate indexed transcript paths and compare source state with index metadata."""

    def __init__(self, text_root: Path):
        self.text_root = text_root

    def check(self, metadata: Dict[str, Any]) -> Dict[str, Any]:
        """Return the established index-versus-source integrity payload."""
        indexed_sha256 = metadata.get("sha256")
        indexed_size = metadata.get("file_size_bytes")
        indexed_modified_at = metadata.get("file_modified_at")
        result: Dict[str, Any] = {
            "status": "not_checked",
            "relative_path": metadata.get("relative_path"),
            "indexed_at": metadata.get("indexed_at"),
            "index_record_current": False,
            "content_current": False,
            "checksum_status": "not_checked",
            "size_status": "not_checked",
            "modified_time_status": "not_checked",
            "indexed_sha256": indexed_sha256,
            "disk_sha256": None,
            "indexed_file_size_bytes": indexed_size,
            "disk_file_size_bytes": None,
            "indexed_file_modified_at": indexed_modified_at,
            "disk_file_modified_at": None,
        }

        try:
            path = Path(str(metadata["absolute_path"])).resolve()
            path.relative_to(self.text_root.resolve())
        except (KeyError, OSError, RuntimeError, ValueError):
            result["status"] = "outside_text_root"
            return result

        if not path.is_file():
            result["status"] = "missing"
            return result

        try:
            disk_size = path.stat().st_size
            disk_modified_at = _modified_at_utc(path)
            disk_sha256 = _sha256_file(path)
        except OSError:
            result["status"] = "unreadable"
            return result

        checksum_status = "match" if indexed_sha256 and disk_sha256 == indexed_sha256 else "mismatch"
        if not indexed_sha256:
            checksum_status = "indexed_checksum_missing"
        size_status = "match" if disk_size == indexed_size else "mismatch"
        modified_time_status = "match" if disk_modified_at == indexed_modified_at else "mismatch"
        content_current = checksum_status == "match"
        index_record_current = content_current and size_status == "match" and modified_time_status == "match"

        if index_record_current:
            status = "current"
        elif content_current:
            status = "metadata_changed"
        elif checksum_status == "mismatch":
            status = "content_changed"
        else:
            status = "checksum_unavailable"

        result.update(
            {
                "status": status,
                "index_record_current": index_record_current,
                "content_current": content_current,
                "checksum_status": checksum_status,
                "size_status": size_status,
                "modified_time_status": modified_time_status,
                "disk_sha256": disk_sha256,
                "disk_file_size_bytes": disk_size,
                "disk_file_modified_at": disk_modified_at,
            }
        )
        return result

    def resolve_session_path(self, metadata: Dict[str, Any]) -> Path:
        """Return a safe on-disk transcript path for Verifier access."""
        path = Path(metadata["absolute_path"]).resolve()
        text_root = self.text_root.resolve()
        try:
            path.relative_to(text_root)
        except ValueError as exc:
            raise UnsupportedTranscriptError(f"Indexed path is outside GC TEXT FILES: {path}") from exc
        if not path.is_file():
            raise SessionNotFoundError(f"Indexed transcript file not found on disk: {path}")
        return path
