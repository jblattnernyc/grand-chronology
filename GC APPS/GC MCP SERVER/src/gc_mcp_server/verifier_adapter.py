"""Adapter for invoking the existing Grand Chronology Verifier read-only."""

from __future__ import annotations

import importlib.util
import sys
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict

from .errors import UnsupportedTranscriptError


@lru_cache(maxsize=1)
def _load_verifier_module(verifier_path: str):
    path = Path(verifier_path)
    if not path.is_file():
        raise UnsupportedTranscriptError(f"Verifier source not found: {path}")
    spec = importlib.util.spec_from_file_location("gc_verifier_mcp_adapter", path)
    if spec is None or spec.loader is None:
        raise UnsupportedTranscriptError(f"Could not load verifier source: {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def verify_transcript(path: Path, verifier_path: Path) -> Dict[str, Any]:
    """Run the existing Verifier analyzer and return a compact structured result."""
    if path.suffix.lower() not in {".md", ".markdown"}:
        raise UnsupportedTranscriptError("Verifier integration currently supports Markdown transcripts only.")

    module = _load_verifier_module(str(verifier_path))
    report = module.analyze_file(str(path))
    timestamp = getattr(report, "timestamp_diagnostic", {}) or {}
    insights = getattr(report, "insights", {}) or {}

    stem_mismatches = [
        {"prompt_number": idx, "status": status}
        for idx, status in getattr(report, "prompt_stem_results", [])
        if status != "OK"
    ]

    return {
        "filename": getattr(report, "filename", path.name),
        "path": getattr(report, "path", str(path)),
        "source_sha256": getattr(report, "source_sha256", None),
        "pass_status": bool(getattr(report, "pass_status", False)),
        "user_count": getattr(report, "user_count", 0),
        "assistant_count": getattr(report, "assistant_count", 0),
        "is_35x35": bool(getattr(report, "is_35x35", False)),
        "alternation_ok": bool(getattr(report, "alternation_ok", False)),
        "prompt_35_present": bool(getattr(report, "prompt_35_present", False)),
        "summary_request_present": bool(getattr(report, "summary_request_present", False)),
        "fail_reasons": list(getattr(report, "fail_reasons", []) or []),
        "warnings": list(getattr(report, "warnings", []) or []),
        "prompt_stem_mismatches": stem_mismatches,
        "timestamp": {
            "status": timestamp.get("status"),
            "timestamp_convention_status": timestamp.get("timestamp_convention_status"),
            "timestamp_consistency_status": timestamp.get("timestamp_consistency_status"),
            "current_convention_status": timestamp.get("current_convention_status"),
            "timestamp_iso_precision": timestamp.get("timestamp_iso_precision"),
            "timestamp_present_fields": timestamp.get("timestamp_present_fields"),
            "timestamp_missing_fields": timestamp.get("timestamp_missing_fields"),
            "notes": timestamp.get("notes"),
        },
        "protocol_summary": insights.get("protocol_summary", {}),
    }
