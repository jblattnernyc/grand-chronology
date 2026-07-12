#!/usr/bin/env python3
# gc_autorunner_archive.py
# Archival and verifier helpers for the Grand Chronology Autorunner.

from __future__ import annotations

import importlib.util
import re
import shlex
import sys
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any

from gc_autorunner_core import CHECKLIST_ITEM_LABELS, SessionState


PROJECT_ROOT = Path(__file__).resolve().parents[5]
GC_TEXT_FILES_ROOT = PROJECT_ROOT / "GC TEXT FILES"
VERIFIER_PATH = PROJECT_ROOT / "GC APPS" / "GC VERIFIER" / "gc_verify_v2.py"
MARKDOWN_SUFFIXES = {".md", ".markdown"}

FILENAME_PATTERN = re.compile(
    r"^(?P<year>\d{4})-"
    r"(?P<month>\d{1,2})-"
    r"(?P<day>\d{1,2}) "
    r"(?P<hour>\d{1,2})-"
    r"(?P<minute>\d{1,2})-"
    r"(?P<second>\d{1,2})-"
    r"(?P<slug>[A-Za-z0-9][A-Za-z0-9_]*?)"
    r"(?P<suffix>\.md|\.markdown)$",
    re.IGNORECASE,
)

AI_TITLE_RE = re.compile(
    r'(?im)^AI-GENERATED TITLE:\s*["\u201c\u201d](.+?)["\u201c\u201d]\s*$'
)
AI_TITLE_FALLBACK_RE = re.compile(r"(?im)^AI-GENERATED TITLE:\s*(.+?)\s*$")
BRACKET_TITLE_RE = re.compile(r"^\s*\[([^\[\]\n]+)\]\s*$")
TIMESTAMP_RE = re.compile(
    r"(?im)^TIMESTAMP:\s*(?P<text>.+?)\s+-\s+RFC\s*2822:\s*"
    r"(?P<rfc>.+?)\s+-\s+ISO\s*8601:\s*(?P<iso>[0-9T:\.\+\-Z]+)"
)


@dataclass
class FilenameValidation:
    filename: str
    is_valid: bool
    timestamp_prefix: str = ""
    topic_slug: str = ""
    suffix: str = ""
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


@dataclass
class ArchiveReport:
    transcript_path: str = ""
    transcript_exists: bool = False
    transcript_is_file: bool = False
    transcript_is_markdown: bool = False
    filename_validation: FilenameValidation | None = None
    topic_directory: str = ""
    topic_directory_exists: bool = False
    topic_directory_under_gc_text_files: bool = False
    transcript_under_gc_text_files: bool = False
    transcript_under_topic_directory: bool = False
    guidance: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    checklist_updates: dict[str, bool] = field(default_factory=dict)


@dataclass
class TranscriptMetadata:
    conversation_title: str = ""
    ai_generated_title: str = ""
    timestamp_text: str = ""
    timestamp_rfc_2822: str = ""
    timestamp_iso_8601: str = ""
    source: str = ""


@dataclass
class SpreadsheetMetadata:
    conversation_title: str
    date_time: str
    iso_8601: str
    ai_generated_title: str
    filename: str
    source: str = ""

    def header(self) -> list[str]:
        return [
            "Conversation Title",
            "Date/Time",
            "ISO 8601 Timestamp",
            "AI-Generated Title",
            "Filename",
        ]

    def row(self) -> list[str]:
        return [
            self.conversation_title,
            self.date_time,
            self.iso_8601,
            self.ai_generated_title,
            self.filename,
        ]

    def to_tsv(self, include_header: bool = True) -> str:
        rows = []
        if include_header:
            rows.append("\t".join(self.header()))
        rows.append("\t".join(self.row()))
        return "\n".join(rows)

    def to_lines(self) -> list[str]:
        return [
            "Spreadsheet Metadata",
            f"Conversation Title: {self.conversation_title or '-'}",
            f"Date/Time: {self.date_time or '-'}",
            f"ISO 8601 Timestamp: {self.iso_8601 or '-'}",
            f"AI-Generated Title: {self.ai_generated_title or '-'}",
            f"Filename: {self.filename or '-'}",
            f"Source: {self.source or '-'}",
            "",
            "Tab-Separated Row",
            self.to_tsv(include_header=True),
        ]


@dataclass
class VerifierRunResult:
    transcript_path: str
    pass_status: bool
    user_count: int = 0
    assistant_count: int = 0
    is_35x35: bool = False
    alternation_ok: bool = False
    prompt_35_present: bool = False
    fail_reasons: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    error: str = ""

    def status_label(self) -> str:
        if self.error:
            return "ERROR"
        return "PASS" if self.pass_status else "FAIL"


def resolve_path(path_text: str | Path | None, base: Path | None = None) -> Path | None:
    if path_text is None:
        return None
    cleaned = str(path_text).strip().strip("\"'")
    if not cleaned:
        return None
    path = Path(cleaned).expanduser()
    if not path.is_absolute():
        path = (base or Path.cwd()) / path
    try:
        return path.resolve()
    except OSError:
        return path


def is_relative_to(path: Path, parent: Path) -> bool:
    try:
        path.resolve().relative_to(parent.resolve())
        return True
    except ValueError:
        return False
    except OSError:
        return False


def validate_timestamp_filename(filename: str) -> FilenameValidation:
    name = Path(filename).name
    errors: list[str] = []
    warnings: list[str] = []
    match = FILENAME_PATTERN.match(name)
    if not match:
        return FilenameValidation(
            filename=name,
            is_valid=False,
            errors=[
                "Filename must match YYYY-M-D H-M-S-Topic_With_Underscores.md.",
            ],
        )

    parts = match.groupdict()
    year = int(parts["year"])
    month = int(parts["month"])
    day = int(parts["day"])
    hour = int(parts["hour"])
    minute = int(parts["minute"])
    second = int(parts["second"])
    try:
        datetime(year, month, day, hour, minute, second)
    except ValueError as exc:
        errors.append(f"Timestamp prefix is not a valid date/time: {exc}.")

    suffix = parts["suffix"].lower()
    if suffix != ".md":
        warnings.append("Official archived transcripts should normally use .md.")

    slug = parts["slug"]
    if slug.endswith("_"):
        errors.append("Topic slug must not end with an underscore.")
    if "__" in slug:
        warnings.append("Topic slug contains consecutive underscores.")

    timestamp_prefix = (
        f"{parts['year']}-{parts['month']}-{parts['day']} "
        f"{parts['hour']}-{parts['minute']}-{parts['second']}"
    )
    return FilenameValidation(
        filename=name,
        is_valid=not errors,
        timestamp_prefix=timestamp_prefix,
        topic_slug=slug,
        suffix=suffix,
        errors=errors,
        warnings=warnings,
    )


def extract_transcript_metadata(transcript_path: str | Path | None) -> TranscriptMetadata:
    path = resolve_path(transcript_path)
    if path is None or not path.exists() or not path.is_file():
        return TranscriptMetadata(source="")
    text = path.read_text(encoding="utf-8", errors="replace")
    ai_match = AI_TITLE_RE.search(text) or AI_TITLE_FALLBACK_RE.search(text)
    ai_generated_title = ""
    if ai_match:
        ai_generated_title = ai_match.group(1).strip().strip('"').strip("\u201c\u201d")

    conversation_title = ""
    if ai_match:
        prefix_lines = text[: ai_match.start()].splitlines()
        for line in reversed(prefix_lines[-12:]):
            bracket_match = BRACKET_TITLE_RE.match(line)
            if bracket_match:
                candidate = bracket_match.group(1).strip()
                if candidate.upper() != "TIMESTAMP":
                    conversation_title = candidate
                    break

    timestamp_text = ""
    timestamp_rfc = ""
    timestamp_iso = ""
    timestamp_match = TIMESTAMP_RE.search(text)
    if timestamp_match:
        timestamp_text = " ".join(timestamp_match.group("text").split())
        timestamp_rfc = " ".join(timestamp_match.group("rfc").split())
        timestamp_iso = " ".join(timestamp_match.group("iso").split())

    return TranscriptMetadata(
        conversation_title=conversation_title,
        ai_generated_title=ai_generated_title,
        timestamp_text=timestamp_text,
        timestamp_rfc_2822=timestamp_rfc,
        timestamp_iso_8601=timestamp_iso,
        source=str(path),
    )


def build_spreadsheet_metadata(
    state: SessionState,
    transcript_path: str | Path | None = None,
) -> SpreadsheetMetadata:
    path = resolve_path(transcript_path)
    transcript_metadata = extract_transcript_metadata(path)
    filename = path.name if path else ""
    conversation_title = (
        transcript_metadata.conversation_title
        or state.conversation_title.strip()
        or state.topic.strip().upper()
    )
    ai_generated_title = (
        transcript_metadata.ai_generated_title
        or state.ai_generated_title.strip()
    )
    iso_8601 = transcript_metadata.timestamp_iso_8601 or state.session_started_iso
    return SpreadsheetMetadata(
        conversation_title=conversation_title,
        date_time=transcript_metadata.timestamp_text,
        iso_8601=iso_8601,
        ai_generated_title=ai_generated_title,
        filename=filename,
        source=transcript_metadata.source or "session state",
    )


def build_verifier_command(
    project_root: Path | str = PROJECT_ROOT,
    python_executable: str = "python3",
) -> list[str]:
    root = Path(project_root)
    return [
        python_executable,
        str(root / "GC APPS" / "GC VERIFIER" / "gc_verify_v2.py"),
    ]


def format_command(command: list[str]) -> str:
    return " ".join(shlex.quote(part) for part in command)


def build_archive_report(
    state: SessionState,
    transcript_path: str | Path | None = None,
    topic_directory: str | Path | None = None,
    project_root: Path | str = PROJECT_ROOT,
) -> ArchiveReport:
    root = Path(project_root)
    gc_text_files = root / "GC TEXT FILES"
    transcript = resolve_path(transcript_path)
    topic_dir = resolve_path(topic_directory, base=gc_text_files)

    report = ArchiveReport(
        transcript_path=str(transcript) if transcript else "",
        topic_directory=str(topic_dir) if topic_dir else "",
    )

    if transcript is None:
        report.guidance.append("Select or enter an exported Markdown transcript path.")
    else:
        report.transcript_exists = transcript.exists()
        report.transcript_is_file = transcript.is_file()
        report.transcript_is_markdown = transcript.suffix.lower() in MARKDOWN_SUFFIXES
        report.filename_validation = validate_timestamp_filename(transcript.name)
        report.transcript_under_gc_text_files = is_relative_to(transcript, gc_text_files)

        if not report.transcript_exists:
            report.errors.append("Transcript path does not exist.")
        elif not report.transcript_is_file:
            report.errors.append("Transcript path is not a file.")
        elif not report.transcript_is_markdown:
            report.errors.append("Transcript must be a .md or .markdown file.")
        else:
            report.checklist_updates["markdown_exported"] = True

        if report.filename_validation.is_valid:
            report.checklist_updates["filename_timestamped"] = True
        else:
            report.errors.extend(report.filename_validation.errors)
        report.warnings.extend(report.filename_validation.warnings)

        if report.transcript_under_gc_text_files:
            report.guidance.append("Transcript is under GC TEXT FILES.")
        else:
            report.guidance.append("Move the exported transcript under the correct GC TEXT FILES topic directory.")

    if topic_dir is None:
        report.guidance.append(f"Topic directory root: {gc_text_files}")
    else:
        report.topic_directory_exists = topic_dir.exists()
        report.topic_directory_under_gc_text_files = is_relative_to(topic_dir, gc_text_files)
        if not report.topic_directory_under_gc_text_files:
            report.errors.append("Topic directory must be under GC TEXT FILES.")
        elif not report.topic_directory_exists:
            report.warnings.append("Topic directory does not currently exist.")
        if transcript is not None:
            report.transcript_under_topic_directory = is_relative_to(transcript, topic_dir)
            if report.transcript_under_topic_directory:
                report.checklist_updates["transcript_moved"] = True
                report.guidance.append("Transcript is in the selected topic directory.")
            else:
                report.guidance.append("Transcript is not inside the selected topic directory.")

    command = build_verifier_command(project_root=root)
    report.guidance.append(f"Verifier GUI command: {format_command(command)}")
    report.guidance.append("For direct local analysis, use the Autorunner Run Verifier control or --run-verifier.")

    return report


def apply_archive_checklist_updates(
    state: SessionState,
    report: ArchiveReport,
) -> list[str]:
    messages: list[str] = []
    for key, value in report.checklist_updates.items():
        if value and not state.checklist.get(key, False):
            state.checklist[key] = True
            messages.append(f"Checked: {CHECKLIST_ITEM_LABELS.get(key, key)}")
    state.normalize()
    return messages


def format_archive_report(report: ArchiveReport) -> list[str]:
    lines = ["Archival and Verifier Guidance"]
    if report.transcript_path:
        lines.append(f"Transcript: {report.transcript_path}")
        lines.append(f"Exists: {'YES' if report.transcript_exists else 'NO'}")
        lines.append(f"Markdown: {'YES' if report.transcript_is_markdown else 'NO'}")
        if report.filename_validation:
            fv = report.filename_validation
            lines.append(f"Filename valid: {'YES' if fv.is_valid else 'NO'}")
            if fv.timestamp_prefix:
                lines.append(f"Timestamp prefix: {fv.timestamp_prefix}")
            if fv.topic_slug:
                lines.append(f"Topic slug: {fv.topic_slug}")
    else:
        lines.append("Transcript: -")
    if report.topic_directory:
        lines.append(f"Topic directory: {report.topic_directory}")
        lines.append(
            "Topic directory under GC TEXT FILES: "
            + ("YES" if report.topic_directory_under_gc_text_files else "NO")
        )
    if report.guidance:
        lines.append("")
        lines.append("Guidance:")
        lines.extend(f"- {item}" for item in report.guidance)
    if report.warnings:
        lines.append("")
        lines.append("Warnings:")
        lines.extend(f"- {item}" for item in report.warnings)
    if report.errors:
        lines.append("")
        lines.append("Errors:")
        lines.extend(f"- {item}" for item in report.errors)
    if report.checklist_updates:
        lines.append("")
        lines.append("Checklist updates available:")
        lines.extend(f"- {key}" for key, value in report.checklist_updates.items() if value)
    return lines


def format_spreadsheet_metadata(metadata: SpreadsheetMetadata) -> list[str]:
    return metadata.to_lines()


def run_verifier_analysis(
    transcript_path: str | Path,
    project_root: Path | str = PROJECT_ROOT,
) -> VerifierRunResult:
    transcript = resolve_path(transcript_path)
    if transcript is None:
        return VerifierRunResult(transcript_path="", pass_status=False, error="No transcript path provided.")
    if not transcript.exists() or not transcript.is_file():
        return VerifierRunResult(
            transcript_path=str(transcript),
            pass_status=False,
            error="Transcript path does not exist or is not a file.",
        )

    verifier = Path(project_root) / "GC APPS" / "GC VERIFIER" / "gc_verify_v2.py"
    if not verifier.exists():
        return VerifierRunResult(
            transcript_path=str(transcript),
            pass_status=False,
            error=f"Verifier not found: {verifier}",
        )

    try:
        spec = importlib.util.spec_from_file_location("gc_verify_v2_phase7", verifier)
        if spec is None or spec.loader is None:
            raise RuntimeError("Unable to load verifier module specification.")
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        report = module.analyze_file(str(transcript))
    except Exception as exc:
        return VerifierRunResult(
            transcript_path=str(transcript),
            pass_status=False,
            error=f"Verifier execution failed: {exc}",
        )

    return VerifierRunResult(
        transcript_path=str(transcript),
        pass_status=bool(getattr(report, "pass_status", False)),
        user_count=int(getattr(report, "user_count", 0)),
        assistant_count=int(getattr(report, "assistant_count", 0)),
        is_35x35=bool(getattr(report, "is_35x35", False)),
        alternation_ok=bool(getattr(report, "alternation_ok", False)),
        prompt_35_present=bool(getattr(report, "prompt_35_present", False)),
        fail_reasons=list(getattr(report, "fail_reasons", []) or []),
        warnings=list(getattr(report, "warnings", []) or []),
    )


def format_verifier_result(result: VerifierRunResult) -> list[str]:
    lines = [
        "Verifier Result",
        f"Transcript: {result.transcript_path or '-'}",
        f"Status: {result.status_label()}",
    ]
    if result.error:
        lines.append(f"Error: {result.error}")
        return lines
    lines.extend(
        [
            f"USER prompts: {result.user_count}",
            f"ASSISTANT responses: {result.assistant_count}",
            f"35x35: {'YES' if result.is_35x35 else 'NO'}",
            f"Alternation: {'YES' if result.alternation_ok else 'NO'}",
            f"Prompt #35 present: {'YES' if result.prompt_35_present else 'NO'}",
        ]
    )
    if result.warnings:
        lines.append("")
        lines.append("Warnings:")
        lines.extend(f"- {item}" for item in result.warnings)
    if result.fail_reasons:
        lines.append("")
        lines.append("Failure Reasons:")
        lines.extend(f"- {item}" for item in result.fail_reasons)
    return lines


__all__ = [
    "ArchiveReport",
    "FilenameValidation",
    "GC_TEXT_FILES_ROOT",
    "MARKDOWN_SUFFIXES",
    "PROJECT_ROOT",
    "SpreadsheetMetadata",
    "TranscriptMetadata",
    "VERIFIER_PATH",
    "VerifierRunResult",
    "apply_archive_checklist_updates",
    "build_archive_report",
    "build_spreadsheet_metadata",
    "build_verifier_command",
    "extract_transcript_metadata",
    "format_archive_report",
    "format_command",
    "format_spreadsheet_metadata",
    "format_verifier_result",
    "is_relative_to",
    "resolve_path",
    "run_verifier_analysis",
    "validate_timestamp_filename",
]
