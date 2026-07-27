#!/usr/bin/env python3
"""Core, preservation-safe comparison logic for the 2026-07-22 fidelity audit.

This module only reads source material.  All callers must route generated output
through ``write_*`` below, which enforces the dedicated audit-workspace boundary.
"""

from __future__ import annotations

import csv
import hashlib
import html
import json
import re
import unicodedata
from collections import Counter, defaultdict
from datetime import datetime
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any, Iterable, Iterator
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit
from zoneinfo import ZoneInfo


AUDIT_ROOT = Path(__file__).resolve().parents[1]
GC_ROOT = Path("/Users/john-blattner/Documents/GRAND CHRONOLOGY")
TRANSCRIPT_ROOT = GC_ROOT / "GC TEXT FILES"
STAGING_ROOT = (
    GC_ROOT / "GC ARCHIVE/GC 2026/SUPERPOWER CHATGPT TEMPORARY STAGING"
)
OPENAI_ROOT = Path("/Users/john-blattner/Documents/AI/OPENAI/CHATGPT")
CURRENT_EXPORT = OPENAI_ROOT / (
    "47b972e93ddd3f83555f69b70393662283bc3bbe42bc3f06fc3a84f6ad0c110a-"
    "2026-07-21-19-34-12-fd8235ccc41d44dd98932118f80c0d52"
)
CURRENT_ZIP = Path(str(CURRENT_EXPORT) + ".zip")
PRIOR_EXPORT = OPENAI_ROOT / (
    "47b972e93ddd3f83555f69b70393662283bc3bbe42bc3f06fc3a84f6ad0c110a-"
    "2026-07-06-14-53-30-0520ecb14eec4c2f8d92bd088c67c15b"
)
PRIOR_ZIP = Path(str(PRIOR_EXPORT) + ".zip")
EXPECTED_CURRENT_ZIP_SHA256 = (
    "4c52705189316b757f6ece833070f2858458eb2826d709aed7b3794830886d92"
)

CONTROL_PATHS = {
    "6a5d0dd7-9a68-83ea-bf7b-c03aeffb1908": {
        "title": "Battles of Lexington and Concord",
        "json": STAGING_ROOT
        / "2026-07-22-conversations/2026-7-19 13-48-28-Battles_of_Lexington_and_Concord.json",
        "markdown": STAGING_ROOT
        / "2026-07-22-conversations/2026-7-19 13-48-28-Battles_of_Lexington_and_Concord.md",
    },
    "6a5fb132-a034-83ea-ba7e-5dd245f14940": {
        "title": "Battle of Bunker Hill",
        "json": STAGING_ROOT
        / "2026-07-22-conversations (1)/2026-7-21 13-49-43-Battle_of_Bunker_Hill.json",
        "markdown": STAGING_ROOT
        / "2026-07-22-conversations (1)/2026-7-21 13-49-43-Battle_of_Bunker_Hill.md",
    },
}

ROLE_MARKER_RE = re.compile(r"^## (USER|ASSISTANT)\s*$", re.MULTILINE)
CONVERSATION_ID_RE = re.compile(
    r"(?:https?://(?:chat\.openai\.com|chatgpt\.com)/(?:c|share)/|"
    r"\b(?:conversation[_ -]?id)\s*[:=]\s*)"
    r"([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})",
    re.IGNORECASE,
)
INTERNAL_REF_RE = re.compile(
    r"turn\d+[a-z_]+\d+(?:cite)*(?=turn|\b)",
    re.IGNORECASE,
)
CITATION_WRAPPER_RE = re.compile(r"(?:cite|i)[^]*")
LEGACY_CITATION_RE = re.compile(r"【[^】]*†[^】]+】")
URL_RE = re.compile(r"https?://[^\s<>)\]}]+", re.IGNORECASE)
FILENAME_TIME_RE = re.compile(
    r"^(?P<year>\d{4})-(?P<month>\d{1,2})-(?P<day>\d{1,2}) "
    r"(?P<hour>\d{1,2})-(?P<minute>\d{1,2})-(?P<second>\d{1,2})-"
)
FILENAME_CLOCK_RE = re.compile(
    r"^(?P<hour>\d{1,2})-(?P<minute>\d{1,2})-(?P<second>\d{1,2})-"
)
TERMINAL_ISO_RE = re.compile(
    r"ISO 8601:\s*(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z)",
    re.IGNORECASE,
)
HUMAN_DATE_RE = re.compile(
    r"TIMESTAMP:\s*\w+,\s*"
    r"(?P<month>January|February|March|April|May|June|July|August|September|October|November|December)\s+"
    r"(?P<day>\d{1,2})(?:st|nd|rd|th),\s*(?P<year>\d{4})\s+at\s+",
    re.IGNORECASE,
)


CANONICAL_PROMPTS = [
    "What is {x}?",
    "Could you please explain {x} in depth?",
    "Are there any other terms for {x}?",
    "Why is it known as {x}?",
    "What is the history of {x}?",
    "Could you please provide a timeline of the history of {x}?",
    "Where did {x} occur?",
    "Why did {x} occur?",
    "How did {x} occur?",
    "When did {x} occur?",
    "When did {x} begin?",
    "When did {x} end?",
    "What was the duration of {x}?",
    "Could you please provide a timeline of {x}?",
    "What occurred before {x}?",
    "What occurred during {x}?",
    "What occurred after {x}?",
    "What were the causes of {x}?",
    "What were the main events of {x}?",
    "What were the effects of {x}?",
    "What forms our understanding of {x}?",
    "What are the main concepts of {x}?",
    "What are the main theories of {x}?",
    "When was {x} proposed?",
    "Who proposed {x}?",
    "When was {x} named?",
    "What developments contributed to the naming of {x}?",
    "What is the history of the concept of {x}?",
    "Could you please provide a timeline of the history of the concept of {x}?",
    "What is the historiography of {x}?",
    "Could you please provide a timeline of the historiography of {x}?",
    "What is the significance of {x}?",
    "What is the importance of {x}?",
    "Could you please provide a detailed alphanumeric outline of the topics of this conversation?",
]


def require_output_path(path: Path) -> Path:
    """Reject any attempted generated write outside the authorized workspace."""
    resolved = path.resolve()
    root = AUDIT_ROOT.resolve()
    if resolved != root and root not in resolved.parents:
        raise ValueError(f"Refusing write outside audit workspace: {resolved}")
    return resolved


def write_text(path: Path, text: str) -> None:
    destination = require_output_path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8", newline="\n")


def write_json(path: Path, value: Any) -> None:
    write_text(path, json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n")


def write_jsonl(path: Path, rows: Iterable[dict[str, Any]]) -> None:
    text = "".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows)
    write_text(path, text)


def write_csv(path: Path, rows: Iterable[dict[str, Any]], fieldnames: list[str] | None = None) -> None:
    destination = require_output_path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    materialized = list(rows)
    if fieldnames is None:
        fieldnames = []
        seen: set[str] = set()
        for row in materialized:
            for key in row:
                if key not in seen:
                    seen.add(key)
                    fieldnames.append(key)
    with destination.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(materialized)


def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def iter_conversation_shards(root: Path) -> Iterator[tuple[Path, dict[str, Any]]]:
    for shard in sorted(root.glob("conversations-*.json")):
        rows = load_json(shard)
        if not isinstance(rows, list):
            raise ValueError(f"Conversation shard is not a list: {shard}")
        for conversation in rows:
            if isinstance(conversation, dict):
                yield shard, conversation


def conversation_id(conversation: dict[str, Any]) -> str:
    return str(conversation.get("id") or conversation.get("conversation_id") or "")


def active_branch(conversation: dict[str, Any]) -> list[tuple[str, dict[str, Any]]]:
    mapping = conversation.get("mapping") or {}
    current = conversation.get("current_node")
    if not isinstance(mapping, dict) or not current or current not in mapping:
        return []
    reverse: list[tuple[str, dict[str, Any]]] = []
    seen: set[str] = set()
    node_id = str(current)
    while node_id and node_id in mapping:
        if node_id in seen:
            raise ValueError(f"Cycle in active branch for {conversation_id(conversation)}")
        seen.add(node_id)
        node = mapping[node_id]
        reverse.append((node_id, node))
        parent = node.get("parent")
        node_id = str(parent) if parent else ""
    reverse.reverse()
    return reverse


def _part_text(part: Any) -> str:
    if isinstance(part, str):
        return part
    if not isinstance(part, dict):
        return ""
    for key in ("text", "content", "caption"):
        value = part.get(key)
        if isinstance(value, str):
            return value
    return ""


def extract_message_text(content: Any) -> str:
    if not isinstance(content, dict):
        return ""
    parts = content.get("parts")
    if isinstance(parts, list):
        visible = [_part_text(part) for part in parts]
        return "\n".join(value for value in visible if value)
    for key in ("text", "result"):
        value = content.get(key)
        if isinstance(value, str):
            return value
    return ""


def _iter_source_urls(value: Any, key: str = "") -> Iterator[str]:
    if isinstance(value, dict):
        for child_key, child in value.items():
            if child_key in {"url", "link", "source_url", "original_content_url"} and isinstance(child, str):
                yield child
            else:
                yield from _iter_source_urls(child, child_key)
    elif isinstance(value, list):
        for child in value:
            yield from _iter_source_urls(child, key)


def normalize_url(url: str) -> str:
    try:
        split = urlsplit(html.unescape(url.rstrip(".,;:")))
    except ValueError:
        return url
    filtered_query = [
        (key, value)
        for key, value in parse_qsl(split.query, keep_blank_values=True)
        if not key.lower().startswith("utm_")
    ]
    netloc = split.netloc.lower()
    path = split.path.rstrip("/") or "/"
    return urlunsplit((split.scheme.lower(), netloc, path, urlencode(filtered_query), ""))


def is_usable_source_url(url: str) -> bool:
    try:
        split = urlsplit(url)
    except ValueError:
        return False
    host = split.netloc.lower()
    if split.scheme not in {"http", "https"} or not host:
        return False
    if host in {"chat.openai.com", "chatgpt.com"} and re.match(r"^/(?:c|share)/", split.path):
        return False
    if host == "images.openai.com":
        return False
    return True


def source_urls_from_metadata(metadata: Any) -> list[str]:
    urls = {
        normalize_url(url)
        for url in _iter_source_urls(metadata)
        if isinstance(url, str) and is_usable_source_url(url)
    }
    return sorted(urls)


def visible_messages(conversation: dict[str, Any]) -> list[dict[str, Any]]:
    messages: list[dict[str, Any]] = []
    for node_id, node in active_branch(conversation):
        message = node.get("message") or {}
        if not isinstance(message, dict):
            continue
        role = str((message.get("author") or {}).get("role") or "")
        if role not in {"user", "assistant"}:
            continue
        content = message.get("content") or {}
        content_type = str(content.get("content_type") or "") if isinstance(content, dict) else ""
        if content_type in {
            "thoughts",
            "reasoning_recap",
            "user_editable_context",
            "computer_initialize_state",
        }:
            continue
        recipient = message.get("recipient")
        if role == "assistant" and recipient not in {None, "", "all"}:
            continue
        text = extract_message_text(content)
        if not text.strip():
            continue
        metadata = message.get("metadata") or {}
        messages.append(
            {
                "node_id": node_id,
                "role": role,
                "text": text.strip("\n"),
                "content_type": content_type,
                "create_time": message.get("create_time"),
                "model_slug": metadata.get("model_slug") if isinstance(metadata, dict) else None,
                "citation_marker_count": len(CITATION_WRAPPER_RE.findall(text)),
                # Search-result groups may contain many uncited candidates.  Only
                # content references attached to the visible message are citation
                # evidence for Markdown URL-survival analysis.
                "source_urls": source_urls_from_metadata(
                    metadata.get("content_references") if isinstance(metadata, dict) else None
                ),
            }
        )
    return messages


def normalize_surface(text: str) -> str:
    value = unicodedata.normalize("NFC", text.replace("\r\n", "\n").replace("\r", "\n"))
    lines = [line.rstrip() for line in value.split("\n")]
    while lines and not lines[0]:
        lines.pop(0)
    while lines and not lines[-1]:
        lines.pop()
    return "\n".join(lines)


def strip_citation_wrappers(text: str) -> str:
    value = CITATION_WRAPPER_RE.sub("", text)
    value = INTERNAL_REF_RE.sub("", value)
    value = LEGACY_CITATION_RE.sub("", value)
    return value


def semantic_text(text: str) -> str:
    """Normalize demonstrably presentational Markdown without rewriting prose."""
    value = strip_citation_wrappers(normalize_surface(text))
    value = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", value)
    value = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", value)
    value = re.sub(r"<https?://[^>]+>", "", value)
    value = re.sub(r"<[^>]+>", "", value)
    normalized_lines: list[str] = []
    for line in value.splitlines():
        line = re.sub(r"^\s{0,3}#{1,6}\s+", "", line)
        line = re.sub(r"^\s*(?:[-+*]|\d+[.)])\s+", "", line)
        if "|" in line:
            line = line.replace("|", " ")
        line = re.sub(r"^\s*:?-{3,}:?(?:\s+:?-{3,}:?)+\s*$", "", line)
        line = line.replace("**", "").replace("__", "").replace("~~", "")
        line = re.sub(r"(?<!\w)[*_](?=\S)|(?<=\S)[*_](?!\w)", "", line)
        normalized_lines.append(line)
    value = "\n".join(normalized_lines)
    return re.sub(r"\s+", " ", value).strip()


def normalized_prompt(text: str) -> str:
    return re.sub(r"\s+", " ", semantic_text(text)).strip()


def message_signature(message: dict[str, Any]) -> str:
    return f"{message['role']}|{semantic_text(message['text'])}"


def user_sequence_signature(messages: list[dict[str, Any]]) -> str:
    joined = "\x1e".join(
        normalized_prompt(message["text"])
        for message in messages
        if message["role"] == "user"
    )
    return hashlib.sha256(joined.encode("utf-8")).hexdigest()


def parse_filename_time(path: Path) -> float | None:
    match = FILENAME_TIME_RE.match(path.name)
    if not match:
        return None
    values = {key: int(value) for key, value in match.groupdict().items()}
    try:
        local = datetime(**values, tzinfo=ZoneInfo("America/New_York"))
    except ValueError:
        return None
    return local.timestamp()


def parse_terminal_time(raw: str) -> float | None:
    matches = TERMINAL_ISO_RE.findall(raw)
    if not matches:
        return None
    try:
        return datetime.fromisoformat(matches[-1].replace("Z", "+00:00")).timestamp()
    except ValueError:
        return None


def parse_derived_filename_time(path: Path, raw: str) -> float | None:
    """Combine a legacy filename clock with the preserved human timestamp date.

    This does not repair or reinterpret the archived Prompt #35 ISO field.  It is
    only a conservative matching signal for legacy filenames that omit the date.
    """
    clock = FILENAME_CLOCK_RE.match(path.name)
    human_date = HUMAN_DATE_RE.search(raw)
    if not clock or not human_date:
        return None
    try:
        month = datetime.strptime(human_date.group("month").title(), "%B").month
        local = datetime(
            int(human_date.group("year")),
            month,
            int(human_date.group("day")),
            int(clock.group("hour")),
            int(clock.group("minute")),
            int(clock.group("second")),
            tzinfo=ZoneInfo("America/New_York"),
        )
    except ValueError:
        return None
    return local.timestamp()


def path_model_generation(path: Path) -> str:
    for part in path.parts:
        if part.startswith("GC GPT-"):
            return part
    if STAGING_ROOT in path.parents:
        return "GC GPT-5.6 (Superpower 8.3.0 control)"
    return "UNKNOWN"


def path_classification(path: Path) -> str:
    upper = "/".join(path.parts).upper()
    if STAGING_ROOT in path.parents:
        return "control_staging"
    if "EARLY TEST DIRECTORY" in upper:
        return "test_chat"
    if "GC EXPERIMENTAL" in upper:
        return "experimental"
    if "GC PROTOCOL ERRORS" in upper:
        return "protocol_error"
    if "GC DRAFTS" in upper:
        return "draft"
    if "GC EXTRA CHATS" in upper or "EXTRA CHATS" in upper:
        return "extra_chat"
    if "SUPPLEMENTARY" in upper:
        return "supplementary_other"
    return "official_topic"


def parse_markdown(path: Path) -> dict[str, Any]:
    raw = path.read_text(encoding="utf-8")
    markers = list(ROLE_MARKER_RE.finditer(raw))
    messages: list[dict[str, Any]] = []
    for index, marker in enumerate(markers):
        end = markers[index + 1].start() if index + 1 < len(markers) else len(raw)
        messages.append(
            {
                "role": marker.group(1).lower(),
                "text": raw[marker.end() : end].strip("\n"),
                "marker_index": index,
            }
        )
    header = raw[: markers[0].start()] if markers else raw
    title_match = re.search(r"^# (.+?)\s*$", header, re.MULTILINE)
    id_match = CONVERSATION_ID_RE.search(raw)
    ai_title_match = re.search(r'^AI-GENERATED TITLE:\s*["“](.*?)["”]\s*$', raw, re.MULTILINE)
    urls = {
        normalize_url(url)
        for url in URL_RE.findall(raw)
        if is_usable_source_url(url)
    }
    return {
        "path": str(path),
        "raw": raw,
        "title": title_match.group(1).strip() if title_match else "",
        "ai_generated_title": ai_title_match.group(1).strip() if ai_title_match else "",
        "conversation_id": id_match.group(1).lower() if id_match else "",
        "messages": messages,
        "filename_time": parse_filename_time(path),
        "derived_filename_time": parse_derived_filename_time(path, raw),
        "terminal_time": parse_terminal_time(raw),
        "model_generation": path_model_generation(path),
        "classification": path_classification(path),
        "unresolved_internal_references": INTERNAL_REF_RE.findall(raw),
        "official_citation_wrappers": CITATION_WRAPPER_RE.findall(raw),
        "usable_source_urls": sorted(urls),
        "size_bytes": path.stat().st_size,
        "sha256": sha256_file(path),
    }


def title_key(value: str) -> str:
    value = semantic_text(value).casefold()
    return re.sub(r"[^\w]+", " ", value).strip()


def build_official_records(root: Path = CURRENT_EXPORT) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for shard, conversation in iter_conversation_shards(root):
        messages = visible_messages(conversation)
        users = [message for message in messages if message["role"] == "user"]
        model_slugs = [message["model_slug"] for message in messages if message.get("model_slug")]
        user_message_times = [
            float(message["create_time"])
            for message in messages
            if message["role"] == "user" and isinstance(message.get("create_time"), (int, float))
        ]
        visible_message_times = [
            float(message["create_time"])
            for message in messages
            if isinstance(message.get("create_time"), (int, float))
        ]
        records.append(
            {
                "conversation_id": conversation_id(conversation),
                "title": str(conversation.get("title") or ""),
                "title_key": title_key(str(conversation.get("title") or "")),
                "create_time": conversation.get("create_time"),
                "update_time": conversation.get("update_time"),
                "last_user_time": user_message_times[-1] if user_message_times else None,
                "last_visible_time": visible_message_times[-1] if visible_message_times else None,
                "current_node": conversation.get("current_node"),
                "shard": shard.name,
                "default_model_slug": conversation.get("default_model_slug"),
                "model_slugs": sorted(set(model_slugs)),
                "messages": messages,
                "first_user": normalized_prompt(users[0]["text"]) if users else "",
                "user_signature": user_sequence_signature(messages),
            }
        )
    return records


def build_official_indexes(records: list[dict[str, Any]]) -> dict[str, Any]:
    indexes: dict[str, Any] = {
        "by_id": {},
        "by_title": defaultdict(list),
        "by_first_user": defaultdict(list),
        "by_user_signature": defaultdict(list),
    }
    for record in records:
        indexes["by_id"][record["conversation_id"]] = record
        indexes["by_title"][record["title_key"]].append(record)
        indexes["by_first_user"][record["first_user"]].append(record)
        indexes["by_user_signature"][record["user_signature"]].append(record)
    return indexes


def _matching_signals(parsed: dict[str, Any], record: dict[str, Any]) -> tuple[int, list[str]]:
    messages = parsed["messages"]
    users = [message for message in messages if message["role"] == "user"]
    score = 0
    signals: list[str] = []
    signature = user_sequence_signature(messages)
    first_user = normalized_prompt(users[0]["text"]) if users else ""
    if users and signature == record["user_signature"]:
        score += 100
        signals.append("user_sequence_fingerprint")
    if parsed["title"] and title_key(parsed["title"]) == record["title_key"]:
        score += 40
        signals.append("title")
    if parsed["ai_generated_title"] and title_key(parsed["ai_generated_title"]) == record["title_key"]:
        score += 40
        signals.append("ai_generated_title")
    if first_user and first_user == record["first_user"]:
        score += 30
        signals.append("first_prompt")
    if parsed["filename_time"] is not None and isinstance(record.get("create_time"), (int, float)):
        difference = abs(parsed["filename_time"] - float(record["create_time"]))
        if difference <= 2:
            score += 50
            signals.append("filename_time_2s")
        elif difference <= 120:
            score += 25
            signals.append("filename_time_120s")
        elif difference <= 86400:
            score += 5
            signals.append("filename_time_same_day")
    if parsed.get("derived_filename_time") is not None and isinstance(record.get("create_time"), (int, float)):
        difference = abs(parsed["derived_filename_time"] - float(record["create_time"]))
        if difference <= 2:
            score += 50
            signals.append("derived_filename_time_2s")
        elif difference <= 120:
            score += 25
            signals.append("derived_filename_time_120s")
    if parsed.get("terminal_time") is not None and isinstance(record.get("last_user_time"), (int, float)):
        difference = abs(parsed["terminal_time"] - float(record["last_user_time"]))
        if difference <= 2:
            score += 50
            signals.append("terminal_time_2s")
        elif difference <= 120:
            score += 25
            signals.append("terminal_time_120s")
    return score, signals


def match_markdown(
    parsed: dict[str, Any],
    records: list[dict[str, Any]],
    indexes: dict[str, Any],
    coverage_end: float,
) -> dict[str, Any]:
    direct_id = parsed["conversation_id"]
    if direct_id:
        record = indexes["by_id"].get(direct_id)
        if record:
            return {
                "status": "MATCHED",
                "conversation_id": direct_id,
                "method": "conversation_id",
                "confidence": "HIGH",
                "score": 1000,
                "signals": ["conversation_id"],
                "candidate_count": 1,
                "record": record,
            }
        return {
            "status": "OUTSIDE_OFFICIAL_EXPORT_COVERAGE"
            if parsed["filename_time"] and parsed["filename_time"] > coverage_end
            else "UNMATCHED",
            "conversation_id": direct_id,
            "method": "conversation_id_not_present",
            "confidence": "NONE",
            "score": 0,
            "signals": [],
            "candidate_count": 0,
            "record": None,
        }
    if "GPT-OSS" in parsed["model_generation"]:
        return {
            "status": "OUTSIDE_OFFICIAL_EXPORT_COVERAGE",
            "conversation_id": "",
            "method": "non_chatgpt_provider_without_direct_match",
            "confidence": "NONE",
            "score": 0,
            "signals": [],
            "candidate_count": 0,
            "record": None,
        }
    if parsed["filename_time"] and parsed["filename_time"] > coverage_end:
        return {
            "status": "OUTSIDE_OFFICIAL_EXPORT_COVERAGE",
            "conversation_id": "",
            "method": "filename_after_export_coverage",
            "confidence": "NONE",
            "score": 0,
            "signals": [],
            "candidate_count": 0,
            "record": None,
        }

    messages = parsed["messages"]
    users = [message for message in messages if message["role"] == "user"]
    signature = user_sequence_signature(messages)
    first_user = normalized_prompt(users[0]["text"]) if users else ""
    candidate_map: dict[str, dict[str, Any]] = {}
    for record in indexes["by_user_signature"].get(signature, []):
        candidate_map[record["conversation_id"]] = record
    if parsed["title"]:
        for record in indexes["by_title"].get(title_key(parsed["title"]), []):
            candidate_map[record["conversation_id"]] = record
    if parsed["ai_generated_title"]:
        for record in indexes["by_title"].get(title_key(parsed["ai_generated_title"]), []):
            candidate_map[record["conversation_id"]] = record
    if first_user:
        for record in indexes["by_first_user"].get(first_user, []):
            candidate_map[record["conversation_id"]] = record
    if parsed["filename_time"] is not None:
        for record in records:
            if isinstance(record.get("create_time"), (int, float)) and abs(
                parsed["filename_time"] - float(record["create_time"])
            ) <= 120:
                candidate_map[record["conversation_id"]] = record
    if parsed.get("derived_filename_time") is not None:
        for record in records:
            if isinstance(record.get("create_time"), (int, float)) and abs(
                parsed["derived_filename_time"] - float(record["create_time"])
            ) <= 120:
                candidate_map[record["conversation_id"]] = record
    if parsed.get("terminal_time") is not None:
        for record in records:
            if isinstance(record.get("last_user_time"), (int, float)) and abs(
                parsed["terminal_time"] - float(record["last_user_time"])
            ) <= 120:
                candidate_map[record["conversation_id"]] = record

    ranked: list[tuple[int, str, list[str], dict[str, Any]]] = []
    for record in candidate_map.values():
        score, signals = _matching_signals(parsed, record)
        if score:
            ranked.append((score, record["conversation_id"], signals, record))
    ranked.sort(key=lambda item: (-item[0], item[1]))
    if not ranked or ranked[0][0] < 80:
        return {
            "status": "UNMATCHED",
            "conversation_id": "",
            "method": "no_conservative_candidate",
            "confidence": "NONE",
            "score": ranked[0][0] if ranked else 0,
            "signals": ranked[0][2] if ranked else [],
            "candidate_count": len(ranked),
            "record": None,
            "top_candidates": [item[1] for item in ranked[:5]],
        }
    top_score, top_id, signals, record = ranked[0]
    runner_up = ranked[1][0] if len(ranked) > 1 else -1
    tied = len(ranked) > 1 and runner_up == top_score
    if tied or (runner_up >= 0 and top_score - runner_up < 20 and top_score < 150):
        return {
            "status": "AMBIGUOUS",
            "conversation_id": "",
            "method": "conflicting_conservative_candidates",
            "confidence": "NONE",
            "score": top_score,
            "signals": signals,
            "candidate_count": len(ranked),
            "record": None,
            "top_candidates": [item[1] for item in ranked[:5]],
        }
    if "user_sequence_fingerprint" in signals and len(indexes["by_user_signature"][signature]) == 1:
        confidence = "HIGH"
    elif top_score >= 120 and top_score - runner_up >= 20:
        confidence = "HIGH"
    else:
        confidence = "MEDIUM"
    return {
        "status": "MATCHED",
        "conversation_id": top_id,
        "method": "+".join(signals),
        "confidence": confidence,
        "score": top_score,
        "signals": signals,
        "candidate_count": len(ranked),
        "record": record,
        "top_candidates": [item[1] for item in ranked[:5]],
    }


def markdown_features(text: str) -> dict[str, int]:
    lines = normalize_surface(text).splitlines()
    return {
        "headings": sum(bool(re.match(r"^\s{0,3}#{1,6}\s+", line)) for line in lines),
        "list_items": sum(bool(re.match(r"^\s*(?:[-+*]|\d+[.)])\s+", line)) for line in lines),
        "table_rows": sum(line.count("|") >= 2 for line in lines),
        "paragraphs": len([part for part in re.split(r"\n\s*\n", normalize_surface(text)) if part.strip()]),
    }


def _tokenize(text: str) -> list[str]:
    return re.findall(r"\w+(?:['’\-]\w+)*|[^\w\s]", text, re.UNICODE)


def _excerpt(tokens: list[str], limit: int = 80) -> str:
    text = " ".join(tokens[:limit])
    if len(tokens) > limit:
        text += " …"
    return text


def text_difference(official_text: str, markdown_text: str) -> dict[str, Any]:
    official_tokens = _tokenize(semantic_text(official_text))
    markdown_tokens = _tokenize(semantic_text(markdown_text))
    matcher = SequenceMatcher(None, official_tokens, markdown_tokens, autojunk=True)
    deleted = 0
    inserted = 0
    replacements = 0
    chunks: list[dict[str, Any]] = []
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        if tag in {"delete", "replace"}:
            deleted += i2 - i1
        if tag in {"insert", "replace"}:
            inserted += j2 - j1
        if tag == "replace":
            replacements += 1
        if len(chunks) < 12:
            chunks.append(
                {
                    "operation": tag,
                    "official_excerpt": _excerpt(official_tokens[i1:i2]),
                    "markdown_excerpt": _excerpt(markdown_tokens[j1:j2]),
                    "official_token_count": i2 - i1,
                    "markdown_token_count": j2 - j1,
                }
            )
    return {
        "official_tokens": len(official_tokens),
        "markdown_tokens": len(markdown_tokens),
        "deleted_tokens": deleted,
        "inserted_tokens": inserted,
        "replacement_chunks": replacements,
        "ratio": round(matcher.ratio(), 6),
        "chunks": chunks,
    }


def citation_assessment(official_messages: list[dict[str, Any]], parsed: dict[str, Any]) -> dict[str, Any]:
    official_markers = sum(message.get("citation_marker_count", 0) for message in official_messages)
    official_urls = {
        url for message in official_messages for url in message.get("source_urls", [])
    }
    markdown_urls = set(parsed["usable_source_urls"])
    overlap = official_urls & markdown_urls
    internal_count = len(parsed["unresolved_internal_references"])
    wrapper_count = len(parsed["official_citation_wrappers"])
    if official_markers == 0 and not official_urls and internal_count == 0 and wrapper_count == 0:
        status = "NOT_APPLICABLE"
        findings: list[str] = []
    else:
        findings = []
        if internal_count:
            findings.append("unresolved_internal_references")
        if wrapper_count:
            findings.append("unresolved_official_citation_wrappers")
        if official_urls and not markdown_urls:
            findings.append("source_urls_omitted")
        elif official_urls and len(overlap) < len(official_urls):
            findings.append("source_url_set_incomplete")
        status = "DEGRADED" if findings else "PRESERVED"
    return {
        "citation_fidelity": status,
        "citation_findings": findings,
        "official_citation_marker_count": official_markers,
        "official_source_url_count": len(official_urls),
        "markdown_internal_reference_count": internal_count,
        "markdown_official_wrapper_count": wrapper_count,
        "markdown_usable_source_url_count": len(markdown_urls),
        "surviving_official_source_url_count": len(overlap),
        "official_source_urls": sorted(official_urls),
        "markdown_source_urls": sorted(markdown_urls),
    }


def group_consecutive_roles(messages: list[dict[str, Any]]) -> list[dict[str, Any]]:
    groups: list[dict[str, Any]] = []
    for message in messages:
        if groups and groups[-1]["role"] == message["role"]:
            groups[-1]["texts"].append(message["text"])
        else:
            groups.append({"role": message["role"], "texts": [message["text"]]})
    return groups


def protocol_assessment(parsed: dict[str, Any]) -> dict[str, Any]:
    groups = group_consecutive_roles(parsed["messages"])
    user_groups = [group for group in groups if group["role"] == "user"]
    assistant_groups = [group for group in groups if group["role"] == "assistant"]
    issues: list[str] = []
    alternating = all(groups[index]["role"] != groups[index - 1]["role"] for index in range(1, len(groups)))
    if not groups or groups[0]["role"] != "user" or groups[-1]["role"] != "assistant" or not alternating:
        issues.append("role_alternation")
    if len(user_groups) != 35:
        issues.append("user_prompt_count")
    if len(assistant_groups) != 35:
        issues.append("assistant_response_count")
    canonical_ok = False
    if len(user_groups) >= 34:
        prompts = [normalized_prompt("\n\n".join(group["texts"])) for group in user_groups]
        prompt_one_ok = bool(re.fullmatch(r"What is .+\?", prompts[0]))
        topic_match = re.fullmatch(r"Could you please explain (.+) in depth\?", prompts[1])
        if topic_match:
            topic = topic_match.group(1)
            expected = [template.format(x=topic) for template in CANONICAL_PROMPTS]
            canonical_ok = prompt_one_ok and prompts[1:34] == expected[1:34]
        if not canonical_ok:
            issues.append("canonical_prompt_sequence")
    else:
        issues.append("canonical_prompt_sequence")

    terminal = "\n\n".join(user_groups[34]["texts"]) if len(user_groups) >= 35 else ""
    fields = {
        "topic": bool(re.search(r"^\[[^\]\n]+\]$", terminal, re.MULTILINE)),
        "ai_generated_title_or_local_profile": bool(
            re.search(r'^AI-GENERATED TITLE:\s*["“].+["”]\s*$', terminal, re.MULTILINE)
            or re.search(r"^SESSION PROFILE:\s*LOCAL_OLLAMA\s*$", terminal, re.MULTILINE)
        ),
        "assistant": bool(re.search(r"^ASSISTANT:\s*\S", terminal, re.MULTILINE)),
        "developer": bool(re.search(r"^DEVELOPER:\s*\S", terminal, re.MULTILINE)),
        "user": bool(re.search(r"^USER:\s*\S", terminal, re.MULTILINE)),
        "timestamp": "TIMESTAMP:" in terminal,
        "rfc_2822": "RFC 2822:" in terminal,
        "iso_8601_utc": bool(TERMINAL_ISO_RE.search(terminal)),
        "unix_timestamp": bool(re.search(r"UNIX TIMESTAMP:\s*\d+", terminal, re.IGNORECASE)),
        "summary_request": "Could you please provide a summary of this conversation?" in terminal,
    }
    missing_fields = [key for key, present in fields.items() if not present]
    if missing_fields:
        issues.append("prompt_35_metadata")
    if not terminal:
        quality = "ABSENT"
    elif all(fields.values()):
        quality = "COMPLETE"
    else:
        quality = "PARTIAL"
    current_timestamp = bool(
        re.search(r"TIMESTAMP:.*\b(?:EST|EDT)\s*\([+-]\d{2}:\d{2}\)", terminal)
        and re.search(r"RFC 2822:.*[+-]\d{4}", terminal)
        and re.search(r"ISO 8601:\s*\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", terminal)
        and re.search(r"UNIX TIMESTAMP:\s*\d+", terminal)
    )
    if current_timestamp:
        timestamp_convention = "CURRENT"
    elif fields["timestamp"] and fields["rfc_2822"] and fields["iso_8601_utc"] and fields["unix_timestamp"]:
        timestamp_convention = "HISTORICAL"
    else:
        timestamp_convention = "INCOMPLETE_OR_ABSENT"
    return {
        "protocol_conformance": "PASS" if not issues else "FAIL",
        "protocol_issues": sorted(set(issues)),
        "normalized_user_prompt_count": len(user_groups),
        "normalized_assistant_response_count": len(assistant_groups),
        "raw_user_marker_count": sum(message["role"] == "user" for message in parsed["messages"]),
        "raw_assistant_marker_count": sum(message["role"] == "assistant" for message in parsed["messages"]),
        "canonical_prompts_1_to_34": canonical_ok,
        "metadata_quality": quality,
        "timestamp_convention_status": timestamp_convention,
        "metadata_fields": fields,
        "metadata_missing_fields": missing_fields,
    }


def compare_transcript(parsed: dict[str, Any], official_record: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    markdown_messages = parsed["messages"]
    official_messages = official_record["messages"]
    findings: list[str] = []
    evidence: dict[str, Any] = {
        "path": parsed["path"],
        "conversation_id": official_record["conversation_id"],
        "message_differences": [],
    }

    official_roles = [message["role"] for message in official_messages]
    markdown_roles = [message["role"] for message in markdown_messages]
    official_surface = [
        (message["role"], normalize_surface(strip_citation_wrappers(message["text"])))
        for message in official_messages
    ]
    markdown_surface = [
        (message["role"], normalize_surface(strip_citation_wrappers(message["text"])))
        for message in markdown_messages
    ]
    official_semantic = [(message["role"], semantic_text(message["text"])) for message in official_messages]
    markdown_semantic = [(message["role"], semantic_text(message["text"])) for message in markdown_messages]

    if official_surface == markdown_surface:
        content_fidelity = "EXACT"
        findings.append("EXACT")
    elif official_semantic == markdown_semantic:
        content_fidelity = "FORMATTING_ONLY"
        findings.append("FORMATTING_ONLY")
    else:
        content_fidelity = "DEFECTIVE"
        if Counter(markdown_roles) != Counter(official_roles) or markdown_roles != official_roles:
            findings.append("REORDERED_OR_DUPLICATED")
        official_user_texts = [semantic_text(message["text"]) for message in official_messages if message["role"] == "user"]
        markdown_user_texts = [semantic_text(message["text"]) for message in markdown_messages if message["role"] == "user"]
        if Counter(official_user_texts) == Counter(markdown_user_texts) and official_user_texts != markdown_user_texts:
            findings.append("REORDERED_OR_DUPLICATED")
        official_user_counter = Counter(official_user_texts)
        if any(
            value in official_user_counter and count > official_user_counter[value]
            for value, count in Counter(markdown_user_texts).items()
        ):
            findings.append("REORDERED_OR_DUPLICATED")

        pair_count = min(len(official_messages), len(markdown_messages))
        total_deleted = 0
        total_inserted = 0
        for index in range(pair_count):
            official_message = official_messages[index]
            markdown_message = markdown_messages[index]
            if (
                official_message["role"] == markdown_message["role"]
                and semantic_text(official_message["text"]) == semantic_text(markdown_message["text"])
            ):
                continue
            difference = text_difference(official_message["text"], markdown_message["text"])
            total_deleted += difference["deleted_tokens"]
            total_inserted += difference["inserted_tokens"]
            evidence["message_differences"].append(
                {
                    "message_index": index,
                    "official_role": official_message["role"],
                    "markdown_role": markdown_message["role"],
                    **difference,
                }
            )
        for message in official_messages[pair_count:]:
            difference = text_difference(message["text"], "")
            total_deleted += difference["deleted_tokens"]
            evidence["message_differences"].append(
                {
                    "message_index": pair_count,
                    "official_role": message["role"],
                    "markdown_role": "MISSING",
                    **difference,
                }
            )
        for message in markdown_messages[pair_count:]:
            difference = text_difference("", message["text"])
            total_inserted += difference["inserted_tokens"]
            evidence["message_differences"].append(
                {
                    "message_index": pair_count,
                    "official_role": "MISSING",
                    "markdown_role": message["role"],
                    **difference,
                }
            )
        if total_deleted:
            findings.append("CONTENT_OMISSION")
        if total_inserted:
            findings.append("CONTENT_ADDITION")
        evidence["total_deleted_tokens"] = total_deleted
        evidence["total_inserted_tokens"] = total_inserted

    official_text = "\n\n".join(message["text"] for message in official_messages)
    markdown_text = "\n\n".join(message["text"] for message in markdown_messages)
    official_features = markdown_features(official_text)
    markdown_features_value = markdown_features(markdown_text)
    citation = citation_assessment(official_messages, parsed)
    if citation["citation_fidelity"] == "DEGRADED":
        findings.append("CITATION_DEGRADATION")
    protocol = protocol_assessment(parsed)
    assistant_chars = sum(len(message["text"]) for message in official_messages if message["role"] == "assistant")
    if assistant_chars < 10_000:
        response_length_bucket = "short"
    elif assistant_chars < 100_000:
        response_length_bucket = "medium"
    else:
        response_length_bucket = "long"
    result = {
        "content_fidelity": content_fidelity,
        "findings": sorted(set(findings)),
        "official_visible_message_count": len(official_messages),
        "markdown_message_count": len(markdown_messages),
        "official_user_message_count": sum(message["role"] == "user" for message in official_messages),
        "official_assistant_message_count": sum(message["role"] == "assistant" for message in official_messages),
        "markdown_user_message_count": sum(message["role"] == "user" for message in markdown_messages),
        "markdown_assistant_message_count": sum(message["role"] == "assistant" for message in markdown_messages),
        "official_assistant_characters": assistant_chars,
        "response_length_bucket": response_length_bucket,
        "official_markdown_features": official_features,
        "archive_markdown_features": markdown_features_value,
        **citation,
        **protocol,
    }
    evidence["findings"] = result["findings"]
    evidence["official_markdown_features"] = official_features
    evidence["archive_markdown_features"] = markdown_features_value
    evidence["citation"] = citation
    return result, evidence


def public_match_fields(match: dict[str, Any]) -> dict[str, Any]:
    return {
        "match_status": match["status"],
        "matched_conversation_id": match.get("conversation_id", ""),
        "match_method": match.get("method", ""),
        "match_confidence": match.get("confidence", "NONE"),
        "match_score": match.get("score", 0),
        "match_signals": match.get("signals", []),
        "candidate_count": match.get("candidate_count", 0),
        "top_candidates": match.get("top_candidates", []),
    }


def audit_one(
    path: Path,
    records: list[dict[str, Any]],
    indexes: dict[str, Any],
    coverage_end: float,
) -> tuple[dict[str, Any], dict[str, Any] | None]:
    parsed = parse_markdown(path)
    match = match_markdown(parsed, records, indexes, coverage_end)
    base = {
        "path": parsed["path"],
        "sha256": parsed["sha256"],
        "size_bytes": parsed["size_bytes"],
        "classification": parsed["classification"],
        "apparent_model_generation": parsed["model_generation"],
        "markdown_title": parsed["title"],
        "embedded_conversation_id": parsed["conversation_id"],
        **public_match_fields(match),
    }
    if match["status"] != "MATCHED" or not match.get("record"):
        classification = match["status"]
        protocol = protocol_assessment(parsed)
        return (
            {
                **base,
                "official_title": "",
                "official_create_time": None,
                "official_model_slugs": [],
                "content_fidelity": classification,
                "findings": [classification],
                "citation_fidelity": "UNASSESSED",
                **protocol,
            },
            None,
        )
    record = match["record"]
    comparison, evidence = compare_transcript(parsed, record)
    return (
        {
            **base,
            "official_title": record["title"],
            "official_create_time": record["create_time"],
            "official_model_slugs": record["model_slugs"],
            **comparison,
        },
        evidence,
    )


def flatten_result_for_csv(result: dict[str, Any]) -> dict[str, Any]:
    flat: dict[str, Any] = {}
    for key, value in result.items():
        if isinstance(value, (dict, list)):
            flat[key] = json.dumps(value, ensure_ascii=False, sort_keys=True)
        elif value is None:
            flat[key] = ""
        else:
            flat[key] = value
    return flat


def list_archive_transcripts() -> tuple[list[Path], list[Path]]:
    markdown: list[Path] = []
    legacy_text: list[Path] = []
    for path in TRANSCRIPT_ROOT.rglob("*"):
        if not path.is_file() or "GC INDEX" in path.parts:
            continue
        if path.suffix.lower() == ".md":
            markdown.append(path)
        elif path.suffix.lower() == ".txt":
            legacy_text.append(path)
    return sorted(markdown), sorted(legacy_text)


def inventory_row(path: Path, root: Path = TRANSCRIPT_ROOT) -> dict[str, Any]:
    raw = path.read_text(encoding="utf-8") if path.suffix.lower() == ".md" else ""
    id_match = CONVERSATION_ID_RE.search(raw) if raw else None
    return {
        "path": str(path),
        "relative_path": str(path.relative_to(root)) if root in path.parents else path.name,
        "extension": path.suffix.lower(),
        "sha256": sha256_file(path),
        "size_bytes": path.stat().st_size,
        "classification": path_classification(path),
        "apparent_model_generation": path_model_generation(path),
        "embedded_conversation_id": id_match.group(1).lower() if id_match else "",
        "contains_unresolved_internal_reference": bool(INTERNAL_REF_RE.search(raw)),
        "filename_time": parse_filename_time(path),
        "legacy_text_audit_status": "DEFERRED_NOT_AUTHORIZED" if path.suffix.lower() == ".txt" else "NOT_APPLICABLE",
    }


def summarize_results(results: list[dict[str, Any]]) -> dict[str, Any]:
    matched = [row for row in results if row["match_status"] == "MATCHED"]
    defective = [row for row in matched if row["content_fidelity"] == "DEFECTIVE"]
    return {
        "transcripts_examined": len(results),
        "matched": len(matched),
        "unmatched": sum(row["match_status"] == "UNMATCHED" for row in results),
        "ambiguous": sum(row["match_status"] == "AMBIGUOUS" for row in results),
        "outside_official_export_coverage": sum(
            row["match_status"] == "OUTSIDE_OFFICIAL_EXPORT_COVERAGE" for row in results
        ),
        "match_rate_among_examined": round(len(matched) / len(results), 6) if results else 0,
        "exact_content": sum(row.get("content_fidelity") == "EXACT" for row in matched),
        "formatting_only_content": sum(row.get("content_fidelity") == "FORMATTING_ONLY" for row in matched),
        "defective_content": len(defective),
        "content_omission": sum("CONTENT_OMISSION" in row.get("findings", []) for row in matched),
        "content_addition": sum("CONTENT_ADDITION" in row.get("findings", []) for row in matched),
        "reordered_or_duplicated": sum(
            "REORDERED_OR_DUPLICATED" in row.get("findings", []) for row in matched
        ),
        "citation_degradation": sum(
            "CITATION_DEGRADATION" in row.get("findings", []) for row in matched
        ),
        "protocol_pass": sum(row.get("protocol_conformance") == "PASS" for row in results),
        "protocol_fail": sum(row.get("protocol_conformance") == "FAIL" for row in results),
        "by_model_generation": _breakdown(results, "apparent_model_generation"),
        "by_classification": _breakdown(results, "classification"),
        "by_response_length": _breakdown(matched, "response_length_bucket"),
        "by_citation_fidelity": _breakdown(matched, "citation_fidelity"),
        "by_match_method": _breakdown(results, "match_method"),
        "by_match_confidence": _breakdown(results, "match_confidence"),
    }


def _breakdown(rows: list[dict[str, Any]], key: str) -> dict[str, dict[str, int]]:
    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        groups[str(row.get(key, "UNKNOWN"))].append(row)
    answer: dict[str, dict[str, int]] = {}
    for value, group in sorted(groups.items()):
        answer[value] = {
            "examined": len(group),
            "matched": sum(row.get("match_status") == "MATCHED" for row in group),
            "exact": sum(row.get("content_fidelity") == "EXACT" for row in group),
            "formatting_only": sum(row.get("content_fidelity") == "FORMATTING_ONLY" for row in group),
            "defective": sum(row.get("content_fidelity") == "DEFECTIVE" for row in group),
            "citation_degradation": sum(
                "CITATION_DEGRADATION" in row.get("findings", []) for row in group
            ),
            "unmatched_or_ambiguous": sum(
                row.get("match_status") in {"UNMATCHED", "AMBIGUOUS"} for row in group
            ),
        }
    return answer
