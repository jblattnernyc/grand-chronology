#!/usr/bin/env python3
"""Build a SQLite catalog for Grand Chronology session text files."""

from __future__ import annotations

import argparse
import hashlib
import os
import re
import sqlite3
import sys
import tempfile
from dataclasses import dataclass
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
from typing import Iterable


SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_TEXT_ROOT = SCRIPT_DIR.parent
DEFAULT_DB_PATH = SCRIPT_DIR / "gc_text_files.sqlite"
DEFAULT_SCHEMA_PATH = SCRIPT_DIR / "gc_schema.sql"
SCHEMA_VERSION = "5"
EXTRACTION_RULES_VERSION = "2026-12-20.1"

MARKDOWN_ROLE_HEADING_RE = re.compile(r"(?im)^\s*#{2,6}\s+(USER|YOU|ASSISTANT|CHATGPT|THOUGHTS)\s*$")
MARK_ZHAO_ROLE_HEADING_RE = re.compile(r"(?im)^[ \t]*#{2,6}[ \t]*(PROMPT|RESPONSE|THOUGHTS?)[ \t]*:[ \t]*\r?$")
DETAILS_BLOCK_RE = re.compile(
    r"(?is)<details\b(?P<attrs>[^>]*)>\s*<summary\b[^>]*>(?P<summary>.*?)</summary>.*?</details>"
)
MARK_MESSAGE_TIMESTAMP_RE = re.compile(
    r"^\s*\d{1,2}/\d{1,2}/\d{4},\s+\d{1,2}:\d{2}(?::\d{2})?\s+[AP]M"
    r"(?: (?-i:· (?:gpt-6-thinking|gpt-6-2-thinking|gpt-6-2-thinking-wm|gpt-6-2)))?\s*$",
    re.IGNORECASE,
)
CHATGPT_HEADER_LINK_RE = re.compile(
    r"(?im)^\s*\*\*Link:\*\*\s*\[(https://(?:chatgpt\.com|chat\.openai\.com)/(?:c|share)/"
    r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\]\(\1\)\s*$"
)
CHATGPT_STANDALONE_URL_RE = re.compile(
    r"(?im)^\s*(https://(?:chatgpt\.com|chat\.openai\.com)/(?:c|share)/"
    r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\s*$"
)
CHATGPT_UUID_RE = re.compile(
    r"/(?:c|share)/([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$",
    re.IGNORECASE,
)
CANONICAL_UUID_RE = re.compile(
    r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
)


@dataclass(frozen=True)
class TimestampParts:
    text: str | None
    rfc2822: str | None
    iso8601: str | None
    unix_timestamp: int | None
    timezone_abbrev: str | None
    utc_offset: str | None
    iso_precision: str | None
    closing_request_present: int
    convention: str
    convention_status: str
    consistency_status: str
    current_convention_status: str


@dataclass(frozen=True)
class SessionRecord:
    generation_folder: str
    topic_folder: str
    collection_folder: str | None
    archive_status: str
    topic: str | None
    conversation_title: str | None
    ai_generated_title: str | None
    assistant: str | None
    developer: str | None
    user_name: str | None
    chat_url: str | None
    conversation_id: str | None
    file_extension: str
    source_format: str
    filename: str
    relative_path: str
    absolute_path: str
    timestamp_text: str | None
    timestamp_rfc2822: str | None
    timestamp_iso8601: str | None
    unix_timestamp: int | None
    timestamp_timezone_abbrev: str | None
    timestamp_utc_offset: str | None
    timestamp_iso_precision: str | None
    timestamp_closing_request_present: int
    timestamp_convention: str
    timestamp_convention_status: str
    timestamp_consistency_status: str
    current_convention_status: str
    session_date: str | None
    filename_timestamp: str | None
    file_size_bytes: int
    file_modified_at: str
    sha256: str
    line_count: int
    word_count: int
    char_count: int
    user_turns: int
    assistant_turns: int
    body_text: str
    metadata_quality: str
    notes: str | None
    indexed_at: str


@dataclass(frozen=True)
class ChatGPTIdentity:
    url: str | None
    conversation_uuid: str | None


@dataclass(frozen=True)
class ConversationIdEvidence:
    field_present: bool
    conversation_id: str | None


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def normalize_ws(value: str | None) -> str | None:
    if value is None:
        return None
    cleaned = " ".join(value.strip().split())
    return cleaned or None


def strip_wrapping_quotes(value: str | None) -> str | None:
    value = normalize_ws(value)
    if not value:
        return None
    pairs = {
        '"': '"',
        "'": "'",
        "“": "”",
        "‘": "’",
    }
    if len(value) >= 2 and value[0] in pairs and value[-1] == pairs[value[0]]:
        return normalize_ws(value[1:-1])
    return value


def clean_metadata_value(value: str | None) -> str | None:
    value = normalize_ws(value)
    if not value:
        return None
    while len(value) >= 2 and (
        (value.startswith("**") and value.endswith("**"))
        or (value.startswith("__") and value.endswith("__"))
    ):
        value = normalize_ws(value[2:-2])
        if not value:
            return None
    if len(value) >= 2 and value[0] in {"*", "_"} and value[-1] == value[0]:
        value = normalize_ws(value[1:-1])
    return strip_wrapping_quotes(value)


def last_match(pattern: str, text: str, flags: int = re.IGNORECASE | re.MULTILINE) -> str | None:
    matches = list(re.finditer(pattern, text, flags))
    if not matches:
        return None
    return normalize_ws(matches[-1].group(1))


def first_match(pattern: str, text: str, flags: int = re.IGNORECASE | re.MULTILINE) -> str | None:
    match = re.search(pattern, text, flags)
    if not match:
        return None
    return normalize_ws(match.group(1))


def legacy_timestamp_payload(text: str) -> str | None:
    return last_match(r"^(?:>>\s*USER:\s*)?TIMESTAMP:\s*(.+?)\s*$", text)


def legacy_metadata_line(text: str) -> str | None:
    return last_match(
        r"^>>\s*USER:\s*(.+?(?:TIMESTAMP:|TITLE OF CONVERSATION:|AUTO-GENERATED CONVERSATION TITLE:).+?)\s*$",
        text,
    )


def legacy_inline_quoted_label(text: str, label: str) -> str | None:
    line = legacy_metadata_line(text)
    if not line:
        return None
    value = first_match(rf"{re.escape(label)}:\s*([\"“][^\"”]+[\"”])", line)
    return clean_metadata_value(value)


def quoted_segments(value: str | None) -> list[str]:
    if not value:
        return []
    return [
        cleaned
        for cleaned in (clean_metadata_value(match.group(1)) for match in re.finditer(r"[\"“]([^\"”]+)[\"”]", value))
        if cleaned
    ]


def compact_timestamp_assistant(text: str) -> str | None:
    payload = legacy_metadata_line(text) or legacy_timestamp_payload(text)
    if not payload:
        return None
    return clean_metadata_value(first_match(r"\b(ChatGPT\s*\([^)]+\))", payload, flags=re.IGNORECASE))


def compact_timestamp_topic(text: str) -> str | None:
    inline_title = legacy_inline_quoted_label(text, "TITLE OF CONVERSATION")
    if inline_title:
        return inline_title
    payload = legacy_timestamp_payload(text)
    if not payload or "ChatGPT" not in payload:
        return None
    segments = quoted_segments(payload)
    return segments[0] if segments else None


def compact_timestamp_generated_title(text: str) -> str | None:
    inline_title = (
        legacy_inline_quoted_label(text, "AI-GENERATED TITLE")
        or legacy_inline_quoted_label(text, "AUTO-GENERATED CONVERSATION TITLE")
    )
    if inline_title:
        return inline_title
    payload = legacy_timestamp_payload(text)
    if not payload or "ChatGPT" not in payload:
        return None
    segments = quoted_segments(payload)
    if len(segments) >= 2:
        return segments[-1]
    return None


def compact_timestamp_conversation_title(text: str) -> str | None:
    inline_title = legacy_inline_quoted_label(text, "TITLE OF CONVERSATION")
    if inline_title:
        return inline_title
    payload = legacy_timestamp_payload(text)
    if not payload or "ChatGPT" not in payload:
        return None
    segments = quoted_segments(payload)
    return segments[0] if segments else None


def bracketed_topic_candidate(value: str) -> bool:
    upper = value.upper()
    non_topic_markers = (
        "TIMESTAMP",
        "ARCHIVAL",
        "REFERENCE",
        "CHAT DETAILS",
        "RECORDED",
    )
    return not any(marker in upper for marker in non_topic_markers)


def extract_topic_from_first_user_prompt(text: str) -> str | None:
    for prompt in re.findall(r"^>>\s*USER:\s*(.+?)\s*$", text, re.IGNORECASE | re.MULTILINE):
        prompt = normalize_ws(prompt)
        if not prompt or prompt.upper().startswith("TIMESTAMP"):
            continue
        patterns = (
            r"^(?:What is|What was|Who is|Who was)\s+(.+?)\?$",
            r"^(?:Could you please explain|Please explain)\s+(.+?)\s+in depth\.?\??$",
            r"^Are there any other terms for\s+(.+?)\?$",
            r"^Why is it known as\s+(.+?)\?$",
        )
        for pattern in patterns:
            candidate = first_match(pattern, prompt, flags=re.IGNORECASE)
            if candidate:
                candidate = re.sub(r"^(?:the|a|an)\s+", "", candidate, flags=re.IGNORECASE)
                return clean_metadata_value(candidate)
    return None


def extract_conversation_title(text: str) -> str | None:
    h1 = first_match(r"^#\s+(.+?)\s*$", text, flags=re.MULTILINE)
    if h1:
        return h1
    title = last_match(r"^TITLE OF CONVERSATION:\s*(.+?)\s*$", text)
    if title:
        return clean_metadata_value(title)
    return compact_timestamp_conversation_title(text)


def extract_topic(text: str) -> str | None:
    bracketed = list(re.finditer(r"^\[([^\]\n]+)\]\s*$", text, re.MULTILINE))
    for match in reversed(bracketed):
        candidate = normalize_ws(match.group(1))
        if candidate and bracketed_topic_candidate(candidate):
            return candidate
    legacy_title = last_match(r"^TITLE OF CONVERSATION:\s*(.+?)\s*$", text)
    if legacy_title:
        return clean_metadata_value(legacy_title)
    compact_topic = compact_timestamp_topic(text)
    if compact_topic:
        return compact_topic
    return extract_topic_from_first_user_prompt(text)


def extract_ai_generated_title(text: str) -> str | None:
    quoted = last_match(r"^AI-GENERATED TITLE:\s*([\"“].+?[\"”])\s*$", text)
    if quoted:
        return clean_metadata_value(quoted)
    unquoted = last_match(r"^AI-GENERATED TITLE:\s*(.+?)\s*$", text)
    if unquoted:
        return clean_metadata_value(unquoted)
    legacy = last_match(r"^AUTO-GENERATED CONVERSATION TITLE:\s*(.+?)\s*$", text)
    if legacy:
        return clean_metadata_value(legacy)
    bullet = last_match(r"^\s*-\s*\*\*Auto-Generated Conversation Title\*\*:\s*(.+?)\s*$", text)
    if bullet:
        return clean_metadata_value(bullet)
    return compact_timestamp_generated_title(text)


def classify_iso_precision(value: str | None) -> str | None:
    if not value:
        return None
    if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z", value):
        return "seconds"
    if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}\.[0-9]+Z", value):
        return "fractional_seconds"
    return "other"


def parse_iso_timestamp(value: str | None) -> datetime | None:
    if not value:
        return None
    raw = value.strip()
    if raw.endswith("Z"):
        raw = raw[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(raw)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        return parsed.replace(tzinfo=timezone.utc)
    return parsed


def parse_rfc_timestamp(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        parsed = parsedate_to_datetime(value.strip())
    except (TypeError, ValueError, IndexError):
        return None
    if parsed.tzinfo is None:
        return parsed.replace(tzinfo=timezone.utc)
    return parsed


def parse_unix_timestamp(value: int | None) -> datetime | None:
    if value is None:
        return None
    try:
        return datetime.fromtimestamp(value, tz=timezone.utc)
    except (OverflowError, OSError, ValueError):
        return None


def extract_timestamp_timezone(timestamp_text: str | None) -> tuple[str | None, str | None]:
    if not timestamp_text:
        return None, None
    match = re.search(
        r"\bat\s+[0-9]{1,2}:[0-9]{2}:[0-9]{2}\s+([A-Z]{2,6})\s+\(([+-][0-9]{2}:[0-9]{2})\)",
        timestamp_text,
    )
    if not match:
        match = re.search(r"\b([A-Z]{2,6})\s+\(([+-][0-9]{2}:[0-9]{2})\)", timestamp_text)
    if not match:
        return None, None
    return match.group(1), match.group(2)


def classify_timestamp_consistency(
    rfc2822: str | None,
    iso8601: str | None,
    unix_timestamp: int | None,
) -> str:
    parsed: dict[str, datetime] = {}
    parse_errors: list[str] = []

    if rfc2822:
        parsed_rfc = parse_rfc_timestamp(rfc2822)
        if parsed_rfc is None:
            parse_errors.append("timestamp_rfc2822")
        else:
            parsed["rfc"] = parsed_rfc
    if iso8601:
        parsed_iso = parse_iso_timestamp(iso8601)
        if parsed_iso is None:
            parse_errors.append("timestamp_iso8601")
        else:
            parsed["iso"] = parsed_iso
    if unix_timestamp is not None:
        parsed_unix = parse_unix_timestamp(unix_timestamp)
        if parsed_unix is None:
            parse_errors.append("unix_timestamp")
        else:
            parsed["unix"] = parsed_unix

    if parse_errors:
        return "unparseable"
    if not parsed:
        return "missing"
    if len(parsed) < 2:
        return "insufficient_structured_fields"

    parsed_utc = {
        key: value.astimezone(timezone.utc).replace(microsecond=0)
        for key, value in parsed.items()
    }
    if len(set(parsed_utc.values())) == 1:
        rfc_offset = parsed["rfc"].utcoffset() if "rfc" in parsed else None
        iso_offset = parsed["iso"].utcoffset() if "iso" in parsed else None
        rfc_is_utc = rfc_offset is not None and rfc_offset.total_seconds() == 0
        iso_is_utc = iso_offset is not None and iso_offset.total_seconds() == 0
        return "utc_consistent" if rfc_is_utc and iso_is_utc else "offset_consistent"

    rfc_dt = parsed.get("rfc")
    iso_dt = parsed.get("iso")
    if rfc_dt is not None and iso_dt is not None:
        rfc_offset = rfc_dt.utcoffset()
        iso_offset = iso_dt.utcoffset()
        rfc_is_utc = rfc_offset is not None and rfc_offset.total_seconds() == 0
        iso_is_utc = iso_offset is not None and iso_offset.total_seconds() == 0
        if (
            iso_is_utc
            and not rfc_is_utc
            and rfc_dt.replace(tzinfo=None) == iso_dt.replace(tzinfo=None, microsecond=rfc_dt.microsecond)
        ):
            return "mixed_offset_iso8601"

    return "inconsistent"


def classify_timestamp_convention(
    line: str | None,
    timestamp_text: str | None,
    rfc2822: str | None,
    iso8601: str | None,
    iso_precision: str | None,
    unix_timestamp: int | None,
    timezone_abbrev: str | None,
    utc_offset: str | None,
    closing_request_present: int,
) -> tuple[str, str, str, str]:
    present_fields = [
        bool(timestamp_text),
        bool(rfc2822),
        bool(iso8601),
        unix_timestamp is not None,
    ]
    consistency_status = classify_timestamp_consistency(rfc2822, iso8601, unix_timestamp)
    if not any(present_fields):
        return "missing", "missing_timestamp", consistency_status, "not_current"
    if timestamp_text and not (rfc2822 or iso8601 or unix_timestamp is not None):
        return "legacy_or_partial", "legacy_text_only_timestamp", consistency_status, "not_current"

    has_eastern_local_time = timezone_abbrev in {"EST", "EDT"} and utc_offset in {"-05:00", "-04:00"}
    has_rfc_offset = bool(rfc2822 and re.search(r"[+-][0-9]{4}$", rfc2822))
    has_current_fields = bool(timestamp_text and rfc2822 and iso8601 and unix_timestamp is not None)
    if (
        has_current_fields
        and has_eastern_local_time
        and has_rfc_offset
        and iso_precision == "seconds"
        and closing_request_present
        and consistency_status in {"utc_consistent", "offset_consistent"}
    ):
        return "current", "current", consistency_status, "current"

    if timestamp_text and rfc2822 and iso8601 and unix_timestamp is None:
        return "legacy_or_partial", "transitional_pre_unix_timestamp", consistency_status, "not_current"
    if has_current_fields and iso_precision == "fractional_seconds" and consistency_status in {"utc_consistent", "offset_consistent"}:
        return "legacy_or_partial", "transitional_fractional_iso8601", consistency_status, "not_current"
    if consistency_status == "mixed_offset_iso8601":
        return "legacy_or_partial", "legacy_mixed_offset_iso8601", consistency_status, "not_current"
    if consistency_status == "unparseable":
        return "legacy_or_partial", "unrecognized_timestamp", consistency_status, "not_current"
    if (
        timestamp_text
        or rfc2822
        or iso8601
        or unix_timestamp is not None
    ):
        return "legacy_or_partial", "legacy_partial_timestamp", consistency_status, "not_current"
    return "missing", "missing_timestamp", consistency_status, "not_current"


def extract_loose_timestamp_values(text: str) -> tuple[str | None, str | None, int | None]:
    compact_iso = last_match(
        r"\b([0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9:.]+Z)\b",
        text,
        flags=re.IGNORECASE | re.MULTILINE,
    )
    compact_rfc = last_match(
        r"\b((?:Mon|Tue|Wed|Thu|Fri|Sat|Sun),\s+[0-9]{1,2}\s+"
        r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+"
        r"[0-9]{4}\s+[0-9]{2}:[0-9]{2}:[0-9]{2}\s+[+-][0-9]{4})\b",
        text,
        flags=re.IGNORECASE | re.MULTILINE,
    )
    compact_unix = last_match(
        r"(?:Unix(?: Timestamp)?|Epoch Time)?[:\s]+([0-9]{10})\b",
        text,
        flags=re.IGNORECASE | re.MULTILINE,
    )
    unix_value = int(compact_unix) if compact_unix and compact_unix.isdigit() else None
    return normalize_ws(compact_rfc), normalize_ws(compact_iso), unix_value


def loose_timestamp_parts(text: str, *, convention_line: str | None) -> TimestampParts:
    compact_rfc, compact_iso, unix_value = extract_loose_timestamp_values(text)
    if not compact_iso and not compact_rfc and unix_value is None:
        return TimestampParts(
            None,
            None,
            None,
            None,
            None,
            None,
            None,
            0,
            "missing",
            "missing_timestamp",
            "missing",
            "not_current",
        )
    iso_precision = classify_iso_precision(compact_iso)
    convention, convention_status, consistency_status, current_convention_status = classify_timestamp_convention(
        line=convention_line,
        timestamp_text=None,
        rfc2822=compact_rfc,
        iso8601=compact_iso,
        iso_precision=iso_precision,
        unix_timestamp=unix_value,
        timezone_abbrev=None,
        utc_offset=None,
        closing_request_present=0,
    )
    return TimestampParts(
        None,
        compact_rfc,
        compact_iso,
        unix_value,
        None,
        None,
        iso_precision,
        0,
        convention,
        convention_status,
        consistency_status,
        current_convention_status,
    )


def extract_timestamp_parts(text: str) -> TimestampParts:
    timestamp_lines = [
        normalize_ws(match.group(1))
        for match in re.finditer(r"^(?:>>\s*USER:\s*)?(TIMESTAMP: .+?)\s*$", text, re.IGNORECASE | re.MULTILINE)
    ]
    timestamp_lines = [line for line in timestamp_lines if line]
    complete_lines = [
        line
        for line in timestamp_lines
        if re.search(r"RFC 2822|ISO 8601|[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9:.]+Z", line, re.IGNORECASE)
    ]
    line = complete_lines[-1] if complete_lines else (timestamp_lines[-1] if timestamp_lines else None)
    if not line:
        return loose_timestamp_parts(text, convention_line=None)

    timestamp_text = first_match(r"^TIMESTAMP:\s*(.*?)\s+-\s+RFC 2822:", line, flags=re.IGNORECASE)
    rfc = first_match(r"RFC 2822:\s*(.*?)\s+-\s+ISO 8601:", line, flags=re.IGNORECASE)
    iso = first_match(r"ISO 8601:\s*([0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9:.]+Z)", line, flags=re.IGNORECASE)
    unix_raw = first_match(r"(?:UNIX TIMESTAMP|Unix Timestamp|Unix):\s*([0-9]+)", line, flags=re.IGNORECASE)
    unix_value = int(unix_raw) if unix_raw and unix_raw.isdigit() else None
    timestamp_text = normalize_ws(timestamp_text)
    rfc = normalize_ws(rfc)
    iso = normalize_ws(iso)
    if not timestamp_text and not rfc and not iso and unix_value is None:
        return loose_timestamp_parts(text, convention_line=line)
    timezone_abbrev, utc_offset = extract_timestamp_timezone(timestamp_text)
    iso_precision = classify_iso_precision(iso)
    closing_request_present = int("Could you please provide a summary of this conversation?" in line)
    convention, convention_status, consistency_status, current_convention_status = classify_timestamp_convention(
        line=line,
        timestamp_text=timestamp_text,
        rfc2822=rfc,
        iso8601=iso,
        iso_precision=iso_precision,
        unix_timestamp=unix_value,
        timezone_abbrev=timezone_abbrev,
        utc_offset=utc_offset,
        closing_request_present=closing_request_present,
    )
    return TimestampParts(
        timestamp_text,
        rfc,
        iso,
        unix_value,
        timezone_abbrev,
        utc_offset,
        iso_precision,
        closing_request_present,
        convention,
        convention_status,
        consistency_status,
        current_convention_status,
    )


def extract_filename_timestamp(filename: str) -> tuple[str | None, str | None]:
    full = re.match(
        r"^(?P<year>\d{4})-(?P<month>\d{1,2})-(?P<day>\d{1,2})[ _]"
        r"(?P<hour>\d{1,2})-(?P<minute>\d{1,2})-(?P<second>\d{1,2})-",
        filename,
    )
    if full:
        year = int(full.group("year"))
        month = int(full.group("month"))
        day = int(full.group("day"))
        hour = int(full.group("hour"))
        minute = int(full.group("minute"))
        second = int(full.group("second"))
        return (
            f"{year:04d}-{month:02d}-{day:02d} {hour:02d}:{minute:02d}:{second:02d}",
            f"{year:04d}-{month:02d}-{day:02d}",
        )

    legacy = re.match(r"^(?P<hour>\d{1,2})-(?P<minute>\d{1,2})-(?P<second>\d{1,2})-", filename)
    if legacy:
        hour = int(legacy.group("hour"))
        minute = int(legacy.group("minute"))
        second = int(legacy.group("second"))
        return f"{hour:02d}:{minute:02d}:{second:02d}", None

    return None, None


def derive_path_fields(path: Path, text_root: Path) -> tuple[str, str, str | None, str]:
    rel = path.relative_to(text_root)
    parts = rel.parts
    generation_folder = parts[0] if len(parts) >= 1 else "UNKNOWN"
    topic_folder = parts[1] if len(parts) >= 2 else "UNKNOWN"
    collection_folder: str | None = None

    if len(parts) >= 3 and parts[1] == "GC SUPPLEMENTARY MATERIALS":
        collection_folder = parts[1]
        topic_folder = parts[2]

    joined = "/".join(parts).upper()
    if "PROTOCOL ERRORS" in joined:
        archive_status = "protocol_error"
    elif "DRAFT" in joined:
        archive_status = "draft"
    elif "EXTRA CHAT" in joined:
        archive_status = "extra_chat"
    elif "TEST" in joined:
        archive_status = "test"
    elif "ADDENDUM" in joined:
        archive_status = "addendum"
    elif "SUPPLEMENTARY MATERIALS" in joined:
        archive_status = "supplementary"
    else:
        archive_status = "topic_folder"

    return generation_folder, topic_folder, collection_folder, archive_status


def extract_chatgpt_identity(text: str) -> ChatGPTIdentity:
    """Return one complete source identity, rejecting ambiguous UUID evidence."""
    header_urls = [match.group(1) for match in CHATGPT_HEADER_LINK_RE.finditer(text)]
    urls = header_urls or [match.group(1) for match in CHATGPT_STANDALONE_URL_RE.finditer(text)]
    unique_urls = list(dict.fromkeys(urls))
    identities = {
        match.group(1).lower()
        for url in unique_urls
        if (match := CHATGPT_UUID_RE.search(url)) is not None
    }
    if len(unique_urls) > 1 or len(identities) > 1:
        raise ValueError("multiple distinct ChatGPT source identities were found")
    if not unique_urls:
        return ChatGPTIdentity(None, None)
    identity_match = CHATGPT_UUID_RE.search(unique_urls[0])
    if identity_match is None:
        raise ValueError("ChatGPT source URL did not contain a complete UUID")
    return ChatGPTIdentity(unique_urls[0], identity_match.group(1).lower())


def extract_chat_url(text: str) -> str | None:
    if MARK_ZHAO_ROLE_HEADING_RE.search(text):
        return extract_chatgpt_identity(text).url
    return first_match(
        r"^(https?://(?:chat\.openai\.com|chatgpt\.com)/[^\s]+)\s*$",
        text,
        flags=re.MULTILINE,
    )


def source_format_for(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".md":
        return "markdown"
    if suffix == ".txt":
        return "text"
    return suffix.removeprefix(".") or "unknown"


def extract_local_metadata_value(text: str, label: str) -> str | None:
    return clean_metadata_value(last_match(rf"^{re.escape(label)}:\s*(.+?)\s*$", text))


def extract_local_ollama_metadata(text: str) -> dict[str, str | None]:
    return {
        "local_runtime": extract_local_metadata_value(text, "RUNTIME"),
        "local_model": extract_local_metadata_value(text, "MODEL"),
        "local_api_endpoint": extract_local_metadata_value(text, "LOCAL API ENDPOINT"),
    }


def classify_metadata_profile(record_fields: dict[str, object]) -> str:
    assistant = str(record_fields.get("assistant") or "").lower()
    runtime = str(record_fields.get("local_runtime") or "").lower()
    model = str(record_fields.get("local_model") or "").lower()
    endpoint = str(record_fields.get("local_api_endpoint") or "").lower()
    if (
        runtime == "ollama"
        or "ollama" in assistant
        or model.startswith("gpt-oss")
        or endpoint.startswith("http://localhost:11434")
        or endpoint.startswith("http://127.0.0.1:11434")
    ):
        return "local_ollama"
    return "chatgpt"


def extract_assistant(text: str) -> str | None:
    assistant = last_match(r"^ASSISTANT:\s*(.+?)\s*$", text)
    if assistant:
        return clean_metadata_value(assistant)
    legacy = last_match(r"^AI:\s*(.+?)\s*$", text)
    if legacy:
        return clean_metadata_value(legacy)
    bullet = last_match(r"^\s*-\s*\*\*(?:AI|AI Used)\*\*:\s*(.+?)\s*$", text)
    if bullet:
        return clean_metadata_value(bullet)
    return compact_timestamp_assistant(text)


def extract_developer(text: str) -> str | None:
    developer = last_match(r"^DEVELOPER:\s*(.+?)\s*$", text)
    if developer:
        return clean_metadata_value(developer)
    bullet = last_match(r"^\s*-\s*\*\*Developer\*\*:\s*(.+?)\s*$", text)
    return clean_metadata_value(bullet)


def extract_user_name(text: str) -> str | None:
    user_name = last_match(r"^USER:\s*(.+?)\s*$", text)
    if user_name:
        return clean_metadata_value(user_name)
    bullet = last_match(r"^\s*-\s*\*\*User\*\*:\s*(.+?)\s*$", text)
    if bullet:
        return clean_metadata_value(bullet)
    line = legacy_metadata_line(text)
    if line and re.search(r"\bJOHN\s+BLATTNER\b", line, re.IGNORECASE):
        return "John Blattner"
    return None


def count_user_turns(text: str) -> int:
    markdown_user_turns, _ = count_markdown_role_turns(text)
    if markdown_user_turns:
        return markdown_user_turns
    return len(re.findall(r"^>>\s*USER:", text, re.IGNORECASE | re.MULTILINE))


def count_assistant_turns(text: str) -> int:
    _, markdown_assistant_turns = count_markdown_role_turns(text)
    if markdown_assistant_turns:
        return markdown_assistant_turns
    return len(re.findall(r"^>>\s*ASSISTANT:", text, re.IGNORECASE | re.MULTILINE))


def strip_inactive_alternative_branch_details(text: str) -> str:
    def replace(match: re.Match[str]) -> str:
        attrs = match.group("attrs") or ""
        summary = re.sub(r"<[^>]+>", "", match.group("summary") or "").strip()
        if not summary.casefold().startswith("alternative branch:"):
            return match.group(0)
        if re.search(
            r"(?:^|\s)open(?:\s*=\s*(?:\"[^\"]*\"|'[^']*'|[^\s]+))?(?=\s|$)",
            attrs,
            re.IGNORECASE,
        ):
            return match.group(0)
        return "\n" * match.group(0).count("\n")

    return DETAILS_BLOCK_RE.sub(replace, text)


def _strip_mark_timestamp(block: str, line_number: int) -> str:
    lines = block.splitlines()
    first_content_index = next((index for index, line in enumerate(lines) if line.strip()), None)
    if first_content_index is None:
        raise ValueError(f"line {line_number}: Mark Zhao message block is empty")
    if not MARK_MESSAGE_TIMESTAMP_RE.fullmatch(lines[first_content_index]):
        raise ValueError(
            f"heading line {line_number}, timestamp line {line_number + first_content_index}: "
            "Mark Zhao message heading is not followed by a recognized timestamp"
        )
    content = "\n".join(lines[first_content_index + 1 :]).strip()
    if not content:
        raise ValueError(f"line {line_number}: Mark Zhao message content is empty")
    return content


def _user_message_blocks(text: str) -> list[str]:
    """Return recognized active user-message blocks without interpreting their content."""
    active_text = strip_inactive_alternative_branch_details(text)
    if MARK_ZHAO_ROLE_HEADING_RE.search(active_text):
        blocks: list[str] = []
        matches = list(MARK_ZHAO_ROLE_HEADING_RE.finditer(active_text))
        for index, match in enumerate(matches):
            if match.group(1).lower() != "prompt":
                continue
            end = matches[index + 1].start() if index + 1 < len(matches) else len(active_text)
            blocks.append(
                _strip_mark_timestamp(
                    active_text[match.end() : end],
                    active_text.count("\n", 0, match.start()) + 1,
                )
            )
        return blocks

    matches = list(MARKDOWN_ROLE_HEADING_RE.finditer(active_text))
    blocks = []
    for index, match in enumerate(matches):
        if match.group(1).lower() not in {"user", "you"}:
            continue
        end = matches[index + 1].start() if index + 1 < len(matches) else len(active_text)
        blocks.append(active_text[match.end() : end].strip())
    return blocks


def extract_prompt_35_conversation_id(text: str) -> ConversationIdEvidence:
    """Extract one canonical UUID only from a recognized user Prompt #35 field."""
    user_blocks = _user_message_blocks(text)
    if len(user_blocks) >= 35:
        candidate_blocks = [user_blocks[34]]
    else:
        candidate_blocks = [
            block
            for block in user_blocks
            if re.search(r"(?im)^AI-GENERATED TITLE:\s*", block)
            and re.search(r"(?im)^TIMESTAMP:\s*", block)
        ]
    matches: list[str] = []
    for block in candidate_blocks:
        for line in block.splitlines():
            match = re.fullmatch(r"(?i)CONVERSATION ID:\s*(.*?)\s*", line)
            if match:
                matches.append(match.group(1).strip())
    if not matches:
        return ConversationIdEvidence(False, None)
    if len(matches) != 1 or not CANONICAL_UUID_RE.fullmatch(matches[0]):
        return ConversationIdEvidence(True, None)
    return ConversationIdEvidence(True, matches[0])


def count_mark_zhao_turns(text: str) -> tuple[int, int]:
    active_text = strip_inactive_alternative_branch_details(text)
    matches = list(MARK_ZHAO_ROLE_HEADING_RE.finditer(active_text))
    if not matches:
        return 0, 0
    if MARKDOWN_ROLE_HEADING_RE.search(active_text):
        raise ValueError("mixed Mark Zhao and USER/ASSISTANT role-heading profiles")
    identity = extract_chatgpt_identity(text)
    if identity.url is None or identity.conversation_uuid is None:
        raise ValueError("Mark Zhao provenance header is missing one unambiguous ChatGPT Link field")

    user_turns = 0
    assistant_turns = 0
    previous_role: str | None = None
    last_role_line = 0
    for index, match in enumerate(matches):
        label = match.group(1).lower()
        line_number = active_text.count("\n", 0, match.start()) + 1
        location = f"heading line {line_number}"
        end = matches[index + 1].start() if index + 1 < len(matches) else len(active_text)
        _strip_mark_timestamp(active_text[match.end() : end], line_number)
        if label.startswith("thought"):
            continue
        role = "user" if label == "prompt" else "assistant"
        if role == "user":
            if previous_role == "user":
                raise ValueError(f"{location}: Mark Zhao Prompt appeared before the prior prompt received a Response")
            user_turns += 1
        elif previous_role is None:
            raise ValueError(f"{location}: Mark Zhao Response has no preceding Prompt")
        elif previous_role != "assistant":
            assistant_turns += 1
        previous_role = role
        last_role_line = line_number
    if previous_role == "user":
        raise ValueError(f"heading line {last_role_line}: Mark Zhao transcript ends with a Prompt that has no Response")
    return user_turns, assistant_turns


def count_markdown_role_turns(text: str) -> tuple[int, int]:
    if MARK_ZHAO_ROLE_HEADING_RE.search(text):
        return count_mark_zhao_turns(text)
    active_text = strip_inactive_alternative_branch_details(text)
    user_turns = 0
    assistant_turns = 0
    previous_role: str | None = None
    for match in re.finditer(MARKDOWN_ROLE_HEADING_RE, active_text):
        role = match.group(1).lower()
        if role == "thoughts":
            continue
        if role in {"user", "you"}:
            user_turns += 1
            previous_role = "user"
            continue
        if previous_role != "assistant":
            assistant_turns += 1
        previous_role = "assistant"
    return user_turns, assistant_turns


def file_modified_at(path: Path) -> str:
    modified = datetime.fromtimestamp(path.stat().st_mtime, timezone.utc)
    return modified.replace(microsecond=0).isoformat().replace("+00:00", "Z")


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def metadata_quality_and_notes(record_fields: dict[str, object], source_format: str) -> tuple[str, str | None]:
    metadata_profile = str(record_fields.get("metadata_profile") or "chatgpt")
    required = [
        "topic",
        "assistant",
        "user_name",
        "timestamp_iso8601",
    ]
    if metadata_profile == "local_ollama":
        required.extend(["local_runtime", "local_model", "local_api_endpoint"])
    else:
        required.insert(1, "ai_generated_title")
    if source_format == "markdown":
        required.append("developer")
    missing = [name for name in required if not record_fields.get(name)]
    if not missing:
        return "complete", None
    if len(missing) <= 2:
        return "partial", "missing: " + ", ".join(missing)
    return "minimal", "missing: " + ", ".join(missing)


def build_record(path: Path, text_root: Path, indexed_at: str) -> SessionRecord:
    try:
        return _build_record(path, text_root, indexed_at)
    except ValueError as exc:
        raise ValueError(f"{path}: {exc}") from exc


def _build_record(path: Path, text_root: Path, indexed_at: str) -> SessionRecord:
    data = path.read_bytes()
    text = data.decode("utf-8", errors="replace")
    rel = path.relative_to(text_root).as_posix()
    generation_folder, topic_folder, collection_folder, archive_status = derive_path_fields(path, text_root)
    source_format = source_format_for(path)
    timestamp_parts = extract_timestamp_parts(text)
    filename_timestamp, filename_date = extract_filename_timestamp(path.name)
    session_date = timestamp_parts.iso8601[:10] if timestamp_parts.iso8601 else filename_date
    prompt_conversation_id = extract_prompt_35_conversation_id(text)
    mark_identity = (
        extract_chatgpt_identity(text)
        if MARK_ZHAO_ROLE_HEADING_RE.search(text)
        else ChatGPTIdentity(None, None)
    )
    conversation_id = prompt_conversation_id.conversation_id
    if not prompt_conversation_id.field_present:
        conversation_id = mark_identity.conversation_uuid

    fields: dict[str, object] = {
        "topic": extract_topic(text),
        "conversation_title": extract_conversation_title(text),
        "ai_generated_title": extract_ai_generated_title(text),
        "assistant": extract_assistant(text),
        "developer": extract_developer(text),
        "user_name": extract_user_name(text),
        "chat_url": mark_identity.url or extract_chat_url(text),
        "conversation_id": conversation_id,
        "timestamp_iso8601": timestamp_parts.iso8601,
        **extract_local_ollama_metadata(text),
    }
    fields["metadata_profile"] = classify_metadata_profile(fields)
    metadata_quality, notes = metadata_quality_and_notes(fields, source_format)

    return SessionRecord(
        generation_folder=generation_folder,
        topic_folder=topic_folder,
        collection_folder=collection_folder,
        archive_status=archive_status,
        topic=fields["topic"] if isinstance(fields["topic"], str) else None,
        conversation_title=fields["conversation_title"] if isinstance(fields["conversation_title"], str) else None,
        ai_generated_title=fields["ai_generated_title"] if isinstance(fields["ai_generated_title"], str) else None,
        assistant=fields["assistant"] if isinstance(fields["assistant"], str) else None,
        developer=fields["developer"] if isinstance(fields["developer"], str) else None,
        user_name=fields["user_name"] if isinstance(fields["user_name"], str) else None,
        chat_url=fields["chat_url"] if isinstance(fields["chat_url"], str) else None,
        conversation_id=fields["conversation_id"] if isinstance(fields["conversation_id"], str) else None,
        file_extension=path.suffix.lower().removeprefix("."),
        source_format=source_format,
        filename=path.name,
        relative_path=rel,
        absolute_path=str(path.resolve()),
        timestamp_text=timestamp_parts.text,
        timestamp_rfc2822=timestamp_parts.rfc2822,
        timestamp_iso8601=timestamp_parts.iso8601,
        unix_timestamp=timestamp_parts.unix_timestamp,
        timestamp_timezone_abbrev=timestamp_parts.timezone_abbrev,
        timestamp_utc_offset=timestamp_parts.utc_offset,
        timestamp_iso_precision=timestamp_parts.iso_precision,
        timestamp_closing_request_present=timestamp_parts.closing_request_present,
        timestamp_convention=timestamp_parts.convention,
        timestamp_convention_status=timestamp_parts.convention_status,
        timestamp_consistency_status=timestamp_parts.consistency_status,
        current_convention_status=timestamp_parts.current_convention_status,
        session_date=session_date,
        filename_timestamp=filename_timestamp,
        file_size_bytes=len(data),
        file_modified_at=file_modified_at(path),
        sha256=sha256_hex(data),
        line_count=text.count("\n") + (0 if text.endswith("\n") or not text else 1),
        word_count=len(re.findall(r"\S+", text)),
        char_count=len(text),
        user_turns=count_user_turns(text),
        assistant_turns=count_assistant_turns(text),
        body_text=text,
        metadata_quality=metadata_quality,
        notes=notes,
        indexed_at=indexed_at,
    )


def iter_session_files(text_root: Path) -> Iterable[Path]:
    index_dir = (text_root / "GC INDEX").resolve()
    paths = [*text_root.rglob("*.md"), *text_root.rglob("*.txt")]
    for path in sorted(paths):
        try:
            path.resolve().relative_to(index_dir)
            continue
        except ValueError:
            pass
        if any(part.startswith(".") for part in path.relative_to(text_root).parts):
            continue
        yield path


def insert_records(conn: sqlite3.Connection, records: list[SessionRecord]) -> None:
    values = [
        (
            r.generation_folder,
            r.topic_folder,
            r.collection_folder,
            r.archive_status,
            r.topic,
            r.conversation_title,
            r.ai_generated_title,
            r.assistant,
            r.developer,
            r.user_name,
            r.chat_url,
            r.conversation_id,
            r.file_extension,
            r.source_format,
            r.filename,
            r.relative_path,
            r.absolute_path,
            r.timestamp_text,
            r.timestamp_rfc2822,
            r.timestamp_iso8601,
            r.unix_timestamp,
            r.timestamp_timezone_abbrev,
            r.timestamp_utc_offset,
            r.timestamp_iso_precision,
            r.timestamp_closing_request_present,
            r.timestamp_convention,
            r.timestamp_convention_status,
            r.timestamp_consistency_status,
            r.current_convention_status,
            r.session_date,
            r.filename_timestamp,
            r.file_size_bytes,
            r.file_modified_at,
            r.sha256,
            r.line_count,
            r.word_count,
            r.char_count,
            r.user_turns,
            r.assistant_turns,
            r.body_text,
            r.metadata_quality,
            r.notes,
            r.indexed_at,
        )
        for r in records
    ]
    conn.executemany(
        """
        INSERT INTO sessions (
            generation_folder, topic_folder, collection_folder, archive_status,
            topic, conversation_title, ai_generated_title, assistant, developer,
            user_name, chat_url, conversation_id, file_extension, source_format, filename, relative_path, absolute_path,
            timestamp_text, timestamp_rfc2822, timestamp_iso8601, unix_timestamp,
            timestamp_timezone_abbrev, timestamp_utc_offset, timestamp_iso_precision,
            timestamp_closing_request_present, timestamp_convention, timestamp_convention_status,
            timestamp_consistency_status, current_convention_status,
            session_date, filename_timestamp, file_size_bytes, file_modified_at,
            sha256, line_count, word_count, char_count, user_turns,
            assistant_turns, body_text, metadata_quality, notes, indexed_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        values,
    )
    conn.execute(
        """
        INSERT INTO sessions_fts(rowid, topic, conversation_title, ai_generated_title, filename, body_text)
        SELECT id, topic, conversation_title, ai_generated_title, filename, body_text
        FROM sessions
        """
    )


def write_metadata(conn: sqlite3.Connection, text_root: Path, db_path: Path, schema_path: Path, indexed_at: str, count: int) -> None:
    items = {
        "database_name": db_path.name,
        "extraction_rules_version": EXTRACTION_RULES_VERSION,
        "schema_file": str(schema_path),
        "text_root": str(text_root),
        "indexed_at": indexed_at,
        "session_file_count": str(count),
        "schema_version": SCHEMA_VERSION,
    }
    conn.executemany(
        "INSERT INTO index_metadata(key, value) VALUES (?, ?)",
        sorted(items.items()),
    )


def reject_symlink_path(path: Path) -> None:
    for component in (path, *path.parents):
        if component.is_symlink():
            raise ValueError(f"Symbolic link is not permitted for rebuilding: {component}")


def catalog_state(db_path: Path) -> tuple[int, int, int, str] | None:
    """Refuse sidecars and detect a changed destination without opening SQLite."""
    reject_symlink_path(db_path)
    for suffix in ("-wal", "-shm", "-journal"):
        sidecar = Path(str(db_path) + suffix)
        if sidecar.exists() or sidecar.is_symlink():
            raise ValueError(f"Catalog sidecar exists; close catalog users and investigate: {sidecar}")
    for sibling in db_path.parent.iterdir():
        if sibling.name.casefold() == db_path.name.casefold() and sibling.name != db_path.name:
            raise ValueError(f"Case-only catalog collision: {sibling}")
    if not db_path.exists():
        return None
    stat = db_path.stat()
    with db_path.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    return stat.st_ino, stat.st_size, stat.st_mtime_ns, digest


def validate_replacement(conn: sqlite3.Connection, records: list[SessionRecord]) -> None:
    if conn.execute("PRAGMA integrity_check").fetchall() != [("ok",)]:
        raise ValueError("Replacement catalog failed SQLite integrity check")
    if conn.execute("PRAGMA foreign_key_check").fetchall():
        raise ValueError("Replacement catalog failed foreign-key check")
    expected = sorted((record.relative_path, record.sha256) for record in records)
    actual = conn.execute("SELECT relative_path, sha256 FROM sessions ORDER BY relative_path").fetchall()
    if actual != expected:
        raise ValueError("Replacement catalog paths/checksums do not match parsed sources")
    # rank=1 checks the external-content FTS index against the sessions table.
    conn.execute("INSERT INTO sessions_fts(sessions_fts, rank) VALUES ('integrity-check', 1)")


def build_database(text_root: Path, db_path: Path, schema_path: Path) -> int:
    for path in (text_root, db_path, schema_path):
        reject_symlink_path(path.absolute())
    text_root = text_root.resolve()
    db_path = db_path.resolve()
    schema_path = schema_path.resolve()
    if not text_root.exists() or not text_root.is_dir():
        raise FileNotFoundError(f"Text root does not exist: {text_root}")
    if not schema_path.exists():
        raise FileNotFoundError(f"Schema file does not exist: {schema_path}")

    db_path.parent.mkdir(parents=True, exist_ok=True)
    lock_path = db_path.with_name(f".{db_path.name}.rebuild-lock")
    # Exclusive directory creation coordinates builders without touching the catalog.
    try:
        lock_path.mkdir()
    except FileExistsError as exc:
        raise ValueError(f"Rebuild lock exists; another build or interrupted build requires review: {lock_path}") from exc
    temporary: Path | None = None
    try:
        original_state = catalog_state(db_path)
        # rglob can skip directory symlinks; inspect them explicitly before enumeration.
        for current, directories, files in os.walk(text_root, followlinks=False):
            if Path(current) == text_root / "GC INDEX":
                directories[:] = []
                continue
            for name in directories + files:
                reject_symlink_path(Path(current) / name)
        indexed_at = utc_now()
        paths = list(iter_session_files(text_root))
        if len({str(path).casefold() for path in paths}) != len(paths):
            raise ValueError("Case-only source-path collision")
        if db_path in paths or db_path == schema_path:
            raise ValueError("Catalog destination overlaps a source transcript or schema")
        records = [build_record(path, text_root, indexed_at) for path in paths]
        descriptor, name = tempfile.mkstemp(prefix=f".{db_path.name}.", suffix=".tmp", dir=db_path.parent)
        os.close(descriptor)
        temporary = Path(name)
        conn = sqlite3.connect(temporary)
        try:
            conn.executescript(schema_path.read_text(encoding="utf-8"))
            write_metadata(conn, text_root, db_path, schema_path, indexed_at, len(records))
            insert_records(conn, records)
            conn.execute("PRAGMA optimize")
            conn.commit()
            validate_replacement(conn, records)
            conn.commit()
        finally:
            conn.close()
        with temporary.open("rb") as stream:
            os.fsync(stream.fileno())
        if catalog_state(db_path) != original_state:
            raise ValueError("Catalog changed during rebuild; replacement refused")
        os.replace(temporary, db_path)
    finally:
        if temporary is not None:
            for suffix in ("", "-wal", "-shm", "-journal"):
                Path(str(temporary) + suffix).unlink(missing_ok=True)
        lock_path.rmdir()
    return len(records)


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build the Grand Chronology text-file SQLite index.")
    parser.add_argument("--text-root", type=Path, default=DEFAULT_TEXT_ROOT, help="Path to GC TEXT FILES.")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB_PATH, help="Output SQLite database path.")
    parser.add_argument("--schema", type=Path, default=DEFAULT_SCHEMA_PATH, help="Schema SQL path.")
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    try:
        count = build_database(args.text_root, args.db, args.schema)
    except Exception as exc:
        print(f"Build failed: {exc}", file=sys.stderr)
        return 1
    print(f"Indexed {count} session files into {args.db}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
