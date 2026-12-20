#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from __future__ import annotations

import csv
import hashlib
import json
import os
import re
import statistics
from dataclasses import dataclass, asdict, field
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Optional, Tuple
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

try:
    import tkinter as tk
    from tkinter import filedialog, messagebox, scrolledtext, ttk
except Exception:
    tk = None
    filedialog = None
    messagebox = None
    scrolledtext = None
    ttk = None

try:
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import LETTER
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table as RLTable, TableStyle, PageBreak, XPreformatted
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    HAVE_RL = True
except Exception:
    HAVE_RL = False

ALLOWED_SUFFIXES = {".md", ".markdown"}
APP_NAME = "Grand Chronology Verifier"
APP_VERSION = "3.0.2"
TRANSCRIPT_PARSER_VERSION = "2026-12-19.1"

CANON_STEMS = [
    "What is x?",
    "Could you please explain x in depth?",
    "Are there any other terms for x?",
    "Why is it known as x?",
    "What is the history of x?",
    "Could you please provide a timeline of the history of x?",
    "Where did x occur?",
    "Why did x occur?",
    "How did x occur?",
    "When did x occur?",
    "When did x begin?",
    "When did x end?",
    "What was the duration of x?",
    "Could you please provide a timeline of x?",
    "What occurred before x?",
    "What occurred during x?",
    "What occurred after x?",
    "What were the causes of x?",
    "What were the main events of x?",
    "What were the effects of x?",
    "What forms our understanding of x?",
    "What are the main concepts of x?",
    "What are the main theories of x?",
    "When was x proposed?",
    "Who proposed x?",
    "When was x named?",
    "What developments contributed to the naming of x?",
    "What is the history of the concept of x?",
    "Could you please provide a timeline of the history of the concept of x?",
    "What is the historiography of x?",
    "Could you please provide a timeline of the historiography of x?",
    "What is the significance of x?",
    "What is the importance of x?",
    "Could you please provide a detailed alphanumeric outline of the topics of this conversation?",
]

META_KEYS = {
    "CONVERSATION ID": "conversation_id",
    "ASSISTANT": "assistant",
    "DEVELOPER": "developer",
    "USER": "user",
}

IDENTITY_META_FIELDS = ("custom_title", "ai_generated_title", "assistant", "developer", "user")
LOCAL_OLLAMA_IDENTITY_META_FIELDS = ("custom_title", "assistant", "developer", "user")
LOCAL_OLLAMA_REQUIRED_EXTRA_FIELDS = ("RUNTIME", "MODEL", "LOCAL API ENDPOINT")
TIMESTAMP_META_FIELDS = ("ts_text", "ts_rfc", "ts_iso", "ts_unix")
REQUIRED_META_FIELDS = IDENTITY_META_FIELDS + TIMESTAMP_META_FIELDS
SUMMARY_REQUEST = "Could you please provide a summary of this conversation?"
ARCHIVAL_MARKER = "[TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE]"
CANONICAL_UUID_RE = re.compile(
    r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
)
PROMPT_35_REPORT_META_KEYS = (
    "metadata_profile",
    "metadata_profile_source",
    "custom_title",
    "ai_generated_title",
    "ai_generated_title_quoted",
    "conversation_id",
    "conversation_id_present",
    "conversation_id_status",
    "conversation_id_position_ok",
    "conversation_id_header_comparison",
    "assistant",
    "developer",
    "user",
    "timestamp_line_terminal",
    "summary_request_on_timestamp_line",
    "archival_marker_on_timestamp_line",
    "ts_text",
    "ts_rfc",
    "ts_iso",
    "ts_unix",
)
CONVERSATION_ID_REPORT_META_KEYS = {
    "conversation_id",
    "conversation_id_present",
    "conversation_id_status",
    "conversation_id_position_ok",
    "conversation_id_header_comparison",
}


def _prompt_35_report_meta_keys(meta: Dict[str, Any]) -> Tuple[str, ...]:
    """Avoid foregrounding an absent newer field in historical human-readable reports."""
    if meta.get("conversation_id_present"):
        return PROMPT_35_REPORT_META_KEYS
    return tuple(
        key for key in PROMPT_35_REPORT_META_KEYS
        if key not in CONVERSATION_ID_REPORT_META_KEYS
    )
SOURCE_ARCHIVE_ROOT = Path(__file__).resolve().parents[2] / "GC TEXT FILES"
DEFAULT_ARCHIVE_ROOT = Path.home() / "Documents" / "GRAND CHRONOLOGY" / "GC TEXT FILES"

ABBREVIATIONS = {
    "mr.", "mrs.", "ms.", "dr.", "prof.", "sr.", "jr.", "st.", "mt.", "ft.",
    "vs.", "etc.", "e.g.", "i.e.", "cf.", "fig.", "al.", "no.", "vol.",
    "jan.", "feb.", "mar.", "apr.", "jun.", "jul.", "aug.", "sep.", "sept.",
    "oct.", "nov.", "dec.", "u.s.", "u.k.", "p.m.", "a.m.",
}

ROLE_SPLIT_RE = re.compile(r"(?im)^\s*#{2,6}\s*(you|user|assistant|chatgpt|thoughts)\s*$")
MARK_ROLE_SPLIT_RE = re.compile(r"(?im)^\s*#{2,6}\s*(prompt|response|thoughts?)\s*:\s*$")
MARK_MESSAGE_TIMESTAMP_RE = re.compile(
    r"^\s*\d{1,2}/\d{1,2}/\d{4},\s+\d{1,2}:\d{2}(?::\d{2})?\s+[AP]M(?: (?-i:· gpt-6(?:-2)?-thinking))?\s*$",
    re.IGNORECASE,
)
# These additional identifiers have been observed only on Response headers.
MARK_RESPONSE_IDENTIFIERS = frozenset({"gpt-6-2-thinking-wm", "gpt-6-2", "gpt-6.3-astra-wm"})
MARK_FOOTER_RE = re.compile(
    r"(?s)\n*---\s*\nPowered by \[ChatGPT Exporter\]\(https://(?:www\.)?chatgptexporter\.com/?\)\s*$"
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
DETAILS_BLOCK_RE = re.compile(
    r"(?is)<details\b(?P<attrs>[^>]*)>\s*<summary\b[^>]*>(?P<summary>.*?)</summary>.*?</details>"
)
BULLET_LINE_RE = re.compile(r"(?m)^\s*[-*+]\s+")
NUMBERED_LINE_RE = re.compile(r"(?m)^\s*\d{1,3}\.\s+")
QUOTE_LINE_RE = re.compile(r"(?m)^\s*>\s+")
LINK_RE = re.compile(r"(https?://\S+)|\[[^\]]+\]\([^)]+\)")
YEAR_RE = re.compile(r"\b(1[0-9]{3}|20[0-9]{2}|21[0-9]{2})\b")
CODE_BLOCK_RE = re.compile(r"(?s)```.+?```")
CITATION_TOKEN_RE = re.compile(r"[\uE200-\uE2FF]\S*")
TEMPORAL_HINT_RE = re.compile(
    r"\b(BC|BCE|AD|CE|ka|Ma|Ga|years?|months?|days?|century|centuries|millennium|epoch|era|period|circa|ca\.|c\.)\b",
    re.IGNORECASE,
)
MONTH_RE = re.compile(
    r"\b(january|february|march|april|may|june|july|august|september|october|november|december)\b",
    re.IGNORECASE,
)
DURATION_HINT_RE = re.compile(r"\b(duration|lasted|spanned|persisted|for\s+\d+)\b", re.IGNORECASE)
LOCATION_HINT_RE = re.compile(
    r"\b(everywhere|throughout|across|global|worldwide|region|continent|planet|earth|universe|space|cosmos)\b",
    re.IGNORECASE,
)
CAUSE_HINT_RE = re.compile(
    r"\b(because|due to|driven by|resulted from|triggered by|as a result of|stemmed from|arose from|arising from|leading to)\b",
    re.IGNORECASE,
)
CAUSED_BY_RE = re.compile(r"\bcaused\W+by\b", re.IGNORECASE)
CAUSE_HEADING_RE = re.compile(r"(?im)^\s*(?:#{1,6}\s*)?(?:\d+[.)]\s*)?.*\bcauses?\b")
EFFECT_HINT_RE = re.compile(r"\b(led to|resulted in|impact|effects?|consequences?|outcomes?)\b", re.IGNORECASE)
EVIDENCE_HINT_RE = re.compile(r"\b(evidence|data|observations?|records?|sources?|measurements?|experiments?)\b", re.IGNORECASE)
THEORY_HINT_RE = re.compile(r"\b(theory|model|hypothesis|framework|paradigm)\b", re.IGNORECASE)
PROPOSED_HINT_RE = re.compile(r"\b(proposed|introduced|formulated)\b", re.IGNORECASE)
NAMED_HINT_RE = re.compile(r"\b(named|coined|termed)\b", re.IGNORECASE)


def _strip_citation_tokens(text: str) -> str:
    if not text:
        return text
    return CITATION_TOKEN_RE.sub("", text)


def _normalize_ws(s: str) -> str:
    return " ".join(s.strip().split())


def _line_number(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def _looks_like_initialism(tok: str) -> bool:
    parts = [p for p in tok.split(".") if p]
    return 1 < len(parts) <= 5 and all(len(p) == 1 for p in parts)


def _prepare_for_sentence_proofs(text: str) -> str:
    if not text:
        return ""
    s = text.replace("\r\n", "\n").replace("\r", "\n")
    s = re.sub(r"(?s)```.*?```", " ", s)
    s = re.sub(r"(?m)^\s{0,3}(?:-{3,}|\*{3,}|_{3,})\s*$", " ", s)
    s = re.sub(r"(?m)^\s{0,3}#{1,6}\s*", "", s)
    s = re.sub(r"(?m)^\s*\*\*\s*", "", s)
    s = re.sub(r"(?m)\s*\*\*\s*$", "", s)
    s = re.sub(r"(?m)^\s*[-*]\s+", "- ", s)
    s = re.sub(r"(?m)^\s*(\d+\.|[A-Za-z]\.)\s+", "- ", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"__(.+?)__", r"\1", s)
    s = re.sub(r"\*(.+?)\*", r"\1", s)
    s = re.sub(r"_(.+?)_", r"\1", s)
    s = re.sub(r"\*\*+", "", s)
    s = re.sub(r"__+", "", s)
    return s


def _split_sentences_basic(text: str) -> List[str]:
    s = _normalize_ws(text)
    if not s:
        return []
    out: List[str] = []
    start = 0
    i = 0
    L = len(s)

    def push(end_idx: int) -> None:
        seg = s[start:end_idx].strip()
        if seg:
            out.append(seg)

    while i < L:
        ch = s[i]
        if ch in ".!?":
            j = i + 1
            while j < L and s[j] in "\"')]}":
                j += 1
            if j == L or s[j].isspace():
                k = i - 1
                while k >= 0 and s[k].isspace():
                    k -= 1
                t_end = k + 1
                while k >= 0 and (s[k].isalnum() or s[k] in "._"):
                    k -= 1
                token = s[k + 1:t_end].lower() if t_end > k + 1 else ""
                is_abbrev = token in ABBREVIATIONS or _looks_like_initialism(token)
                is_decimal = (i > 0 and i + 1 < L and s[i - 1].isdigit() and s[i + 1].isdigit())
                is_ellipsis = (ch == "." and i + 2 < L and s[i + 1] == "." and s[i + 2] == ".")
                if not (is_abbrev or is_decimal or is_ellipsis):
                    push(j)
                    while j < L and s[j].isspace():
                        j += 1
                    start = j
                    i = j
                    continue
        i += 1
    if start < L:
        push(L)
    return out


def _split_sentences(text: str) -> List[str]:
    if not text:
        return []
    cleaned = _prepare_for_sentence_proofs(text)
    out: List[str] = []
    for para in re.split(r"\n\s*\n", cleaned):
        if para.strip():
            out.extend(_split_sentences_basic(para))
    return out


def _first_last_three(text: str) -> Tuple[List[str], List[str]]:
    parts = _split_sentences(text)
    if not parts:
        return [], []
    first3 = parts[:3]
    last3 = parts[-3:] if len(parts) >= 3 else parts
    return first3, last3


def _count_sentences(text: str) -> int:
    return len(_split_sentences(text))


def _count_paragraphs(text: str) -> int:
    return len([p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()])


def _count_bullets(text: str) -> int:
    return len(BULLET_LINE_RE.findall(text)) + len(re.findall(r"(?m)^\s*\u2022\s+", text))


def _count_numbered(text: str) -> int:
    return len(NUMBERED_LINE_RE.findall(text))


def _count_quotes(text: str) -> int:
    return len(QUOTE_LINE_RE.findall(text))


def _count_links(text: str) -> int:
    return len(LINK_RE.findall(text))


def _count_years(text: str) -> int:
    return len(YEAR_RE.findall(text))


def _count_code_blocks(text: str) -> int:
    return len(CODE_BLOCK_RE.findall(text))


def _has_temporal_markers(text: str) -> bool:
    if YEAR_RE.search(text):
        return True
    if TEMPORAL_HINT_RE.search(text):
        return True
    return bool(MONTH_RE.search(text))


def _has_duration_markers(text: str) -> bool:
    return bool(DURATION_HINT_RE.search(text) or re.search(r"\b\d+\s+(?:years?|months?|days?)\b", text, re.IGNORECASE))


def _has_location_markers(text: str) -> bool:
    return bool(LOCATION_HINT_RE.search(text))


def _has_cause_markers(text: str) -> bool:
    if CAUSE_HINT_RE.search(text) or CAUSED_BY_RE.search(text):
        return True
    if CAUSE_HEADING_RE.search(text) and _has_list_like(text):
        return True
    return False


def _has_effect_markers(text: str) -> bool:
    return bool(EFFECT_HINT_RE.search(text))


def _has_evidence_markers(text: str) -> bool:
    return bool(EVIDENCE_HINT_RE.search(text))


def _has_list_like(text: str) -> bool:
    if _count_bullets(text) + _count_numbered(text) >= 2:
        return True
    if text.count(",") >= 2:
        return True
    return bool(re.search(r"\b(first|second|third|fourth|fifth)\b", text, re.IGNORECASE))


def _has_theory_markers(text: str) -> bool:
    return bool(THEORY_HINT_RE.search(text))


def _has_proposed_marker(text: str) -> bool:
    return bool(PROPOSED_HINT_RE.search(text))


def _has_named_marker(text: str) -> bool:
    return bool(NAMED_HINT_RE.search(text))


def _clean_heading(h: str) -> str:
    h = _normalize_ws(h)
    h = re.sub(r"^\s*#{1,6}\s*", "", h)
    h = re.sub(r"^\s*[*-]\s*", "", h)
    h = h.strip()
    h = re.sub(r"^[*_]+(.+?)[*_]+$", r"\1", h)
    if h.endswith(":"):
        h = h[:-1].strip()
    return h


def _headings_sample(text: str, limit: int = 3) -> List[str]:
    heads = re.findall(r"(?m)^\s{0,3}#{1,6}\s*(.+?)\s*$", text)
    heads += re.findall(r"(?m)^\s{0,3}\*\*(.+?)\*\*\s*$", text)
    heads = [_clean_heading(h) for h in heads if _clean_heading(h)]
    return heads[:limit]


def _words(text: str) -> int:
    return len(re.findall(r"\b\w+\b", text, flags=re.UNICODE))


def _chars(text: str) -> int:
    return len(text)


def _unique_words(text: str) -> int:
    return len(set(re.findall(r"\b\w+\b", text.lower(), flags=re.UNICODE)))


def _extract_first_line(s: str) -> str:
    for line in s.strip().splitlines():
        if line.strip():
            return line.strip()
    return ""


def _infer_topic_from_q1(user_block1: str) -> Optional[str]:
    first_line = _normalize_ws(_extract_first_line(user_block1))
    m = re.fullmatch(r"What is (.+)\?", first_line)
    if not m:
        return None
    raw = _normalize_ws(m.group(1))
    return raw or None


def _topic_from_canonical_prompt(stem_in_file: str, idx: int) -> Optional[str]:
    if not 2 <= idx <= 33:
        return None
    expected = CANON_STEMS[idx - 1]
    parts = re.split(r"\bx\b", expected, maxsplit=1)
    if len(parts) != 2:
        return None
    before, after = parts
    normalized = _normalize_ws(stem_in_file)
    pattern = re.compile(rf"^{re.escape(before)}(.+?){re.escape(after)}$")
    match = pattern.fullmatch(normalized)
    if not match:
        return None
    topic = _normalize_ws(match.group(1))
    return topic or None


def _infer_topic_from_prompts_2_34(users: List[str]) -> Optional[str]:
    candidates: Dict[str, Tuple[str, int]] = {}
    for idx in range(2, min(len(users), 33) + 1):
        topic = _topic_from_canonical_prompt(_extract_first_line(users[idx - 1]), idx)
        if not topic:
            continue
        key = topic.casefold()
        display, count = candidates.get(key, (topic, 0))
        candidates[key] = (display, count + 1)
    if not candidates:
        return None
    return max(candidates.values(), key=lambda item: item[1])[0]


def _base_topic(topic: Optional[str]) -> Optional[str]:
    if not topic:
        return None
    base = re.sub(
        r"\s+(in|within|during|throughout|across|regarding|concerning|for|as|from|on|at)\s+.+$",
        "",
        topic,
        flags=re.IGNORECASE,
    )
    return _normalize_ws(base)


def _stem_ok(stem_in_file: str, idx: int, topic: Optional[str]) -> bool:
    a = _normalize_ws(stem_in_file).strip()
    if idx == 1:
        return _infer_topic_from_q1(a) is not None
    if idx <= 34:
        expected = CANON_STEMS[idx - 1]
        if topic:
            expected = expected.replace(" x", f" {topic}")
        b = _normalize_ws(expected).strip()
        return a.casefold() == b.casefold()
    return True


def parse_prompt_35_meta(block_text: str) -> Tuple[Dict[str, Any], Dict[str, str], bool]:
    meta: Dict[str, Any] = {
        "metadata_profile": None,
        "metadata_profile_source": None,
        "custom_title": None,
        "ai_generated_title": None,
        "ai_generated_title_quoted": False,
        "conversation_id": None,
        "conversation_id_present": False,
        "conversation_id_field_count": 0,
        "conversation_id_status": "absent",
        "conversation_id_position_ok": None,
        "conversation_id_header_comparison": "not_available",
        "assistant": None,
        "developer": None,
        "user": None,
        "ts_text": None,
        "ts_rfc": None,
        "ts_iso": None,
        "ts_unix": None,
        "timestamp_line_terminal": False,
        "summary_request_on_timestamp_line": False,
        "archival_marker_on_timestamp_line": False,
    }
    extras: Dict[str, str] = {}
    text = block_text.strip()
    lines = text.splitlines()

    for line in lines:
        m = re.match(r"^\s*\[(.+?)\]\s*$", line)
        if m:
            title = _normalize_ws(m.group(1))
            if title.upper() == "TIMESTAMP":
                continue
            meta["custom_title"] = title
            break

    for line in lines:
        m = re.match(r'(?i)^AI-GENERATED TITLE:\s*"(.+?)"\s*$', line)
        if not m:
            m = re.match(r"(?i)^AI-GENERATED TITLE:\s*\u201C(.+?)\u201D\s*$", line)
        if m:
            meta["ai_generated_title"] = _normalize_ws(m.group(1))
            meta["ai_generated_title_quoted"] = True
            break
        m = re.match(r"(?i)^AI-GENERATED TITLE:\s*(.+?)\s*$", line)
        if m:
            meta["ai_generated_title"] = _normalize_ws(m.group(1))
            break

    conversation_id_matches: List[Tuple[int, re.Match[str]]] = []
    for line_index, line in enumerate(lines):
        match = re.match(r"(?i)^CONVERSATION ID:\s*(.*?)\s*$", line)
        if match:
            conversation_id_matches.append((line_index, match))
    if conversation_id_matches:
        conversation_line_index, conversation_match = conversation_id_matches[0]
        supplied_value = conversation_match.group(1).strip()
        meta["conversation_id_present"] = True
        meta["conversation_id_field_count"] = len(conversation_id_matches)
        meta["conversation_id"] = supplied_value or None
        if len(conversation_id_matches) != 1:
            meta["conversation_id_status"] = "invalid"
        elif not supplied_value or _looks_like_metadata_placeholder(supplied_value):
            meta["conversation_id_status"] = "incomplete"
        elif CANONICAL_UUID_RE.fullmatch(supplied_value):
            meta["conversation_id_status"] = "valid"
        else:
            meta["conversation_id_status"] = "invalid"

        previous_nonempty = next(
            (lines[index].strip() for index in range(conversation_line_index - 1, -1, -1) if lines[index].strip()),
            "",
        )
        meta["conversation_id_position_ok"] = bool(
            re.match(r"(?i)^AI-GENERATED TITLE:\s*", previous_nonempty)
        )

    for k, dk in META_KEYS.items():
        if k == "CONVERSATION ID":
            continue
        for line in lines:
            m = re.match(rf"(?i)^{k}:\s*(.+?)\s*$", line)
            if m:
                meta[dk] = _normalize_ws(m.group(1))
                break

    m_ts_text = re.search(r"(?i)\bTIMESTAMP:\s*(.+?)(?:\s*-\s*RFC\s*2822:|\s*$)", text)
    if m_ts_text:
        meta["ts_text"] = _normalize_ws(m_ts_text.group(1))
    m_ts_rfc = re.search(r"(?i)\bRFC\s*2822:\s*(.+?)(?:\s*-\s*ISO\s*8601:|\s*$)", text)
    if m_ts_rfc:
        meta["ts_rfc"] = _normalize_ws(m_ts_rfc.group(1))
    m_ts_iso = re.search(r"(?i)\bISO\s*8601:\s*\[?([0-9T:\.\+\-Z]+)\]?", text)
    if m_ts_iso:
        meta["ts_iso"] = _normalize_ws(m_ts_iso.group(1))
    m_ts_unix = re.search(r"(?i)\bUNIX(?:\s+TIMESTAMP)?\s*:\s*\[?([0-9]+)\]?", text)
    if m_ts_unix:
        meta["ts_unix"] = _normalize_ws(m_ts_unix.group(1))

    for line in lines:
        m = re.match(r"(?i)^\s*([A-Z0-9 _/\-&]+):\s*(.+?)\s*$", line)
        if m:
            key = m.group(1).strip().upper()
            val = _normalize_ws(m.group(2))
            if key not in META_KEYS and key not in ("AI-GENERATED TITLE", "RFC 2822", "ISO 8601", "TIMESTAMP", "UNIX", "UNIX TIMESTAMP"):
                extras[key] = val
                continue
        m = re.match(r"^\s*([A-Z][A-Z0-9 _/\-&]+)\s*$", line)
        if m:
            key = m.group(1).strip().upper()
            if key not in META_KEYS and key not in ("AI-GENERATED TITLE", "RFC 2822", "ISO 8601", "TIMESTAMP", "UNIX", "UNIX TIMESTAMP"):
                extras.setdefault(key, "")

    nonempty_lines = [line.strip() for line in lines if line.strip()]
    terminal_line = nonempty_lines[-1] if nonempty_lines else ""
    meta["timestamp_line_terminal"] = bool(
        re.match(r"(?i)^TIMESTAMP:\s*", terminal_line)
    )
    meta["summary_request_on_timestamp_line"] = bool(
        meta["timestamp_line_terminal"] and terminal_line.endswith(SUMMARY_REQUEST)
    )
    meta["archival_marker_on_timestamp_line"] = bool(
        meta["timestamp_line_terminal"] and ARCHIVAL_MARKER in terminal_line
    )
    summary_request_present = bool(meta["summary_request_on_timestamp_line"])

    return meta, extras, summary_request_present


def classify_prompt_35_metadata_profile(meta: Dict[str, Any], extras: Dict[str, str]) -> str:
    declared = (extras.get("SESSION PROFILE") or "").strip().upper().replace("-", "_").replace(" ", "_")
    if declared == "LOCAL_OLLAMA":
        meta["metadata_profile_source"] = "explicit"
        return "local_ollama"
    if declared == "CHATGPT":
        meta["metadata_profile_source"] = "explicit"
        return "chatgpt"

    assistant = (meta.get("assistant") or "").lower()
    runtime = (extras.get("RUNTIME") or "").lower()
    model = (extras.get("MODEL") or "").lower()
    endpoint = (extras.get("LOCAL API ENDPOINT") or "").lower()

    if (
        runtime == "ollama"
        or "ollama" in assistant
        or model.startswith("gpt-oss")
        or endpoint.startswith("http://localhost:11434")
        or endpoint.startswith("http://127.0.0.1:11434")
    ):
        meta["metadata_profile_source"] = "legacy_inference"
        return "local_ollama"
    meta["metadata_profile_source"] = "default"
    return "chatgpt"


def _looks_like_metadata_placeholder(value: Optional[str]) -> bool:
    cleaned = _normalize_ws(value or "")
    if not cleaned:
        return False
    exact = {
        "topic of conversation",
        "auto-generated chat title",
        "ai name (model name)",
        "name of organization behind ai model",
        "user name",
        "full textual representation of the day of the week, full textual representation of a month day of the month with an english ordinal suffix, a four-digit representation of a year at time in 24-hour format with leading zeros, local time zone abbreviation, and utc offset",
    }
    lower = cleaned.strip("[]").casefold()
    if lower in exact:
        return True
    return bool(
        re.fullmatch(
            r"\(?\s*(?:enter|insert|replace|add)\b.+?(?:here)?\s*\)?",
            cleaned,
            flags=re.IGNORECASE,
        )
    )


def _ordinal_suffix(day: int) -> str:
    if 10 <= day % 100 <= 20:
        return "th"
    return {1: "st", 2: "nd", 3: "rd"}.get(day % 10, "th")


def _parse_human_timestamp(
    value: Optional[str],
) -> Tuple[Optional[datetime], Optional[str], Dict[str, Any]]:
    details: Dict[str, Any] = {}
    if not value:
        return None, "missing", details
    pattern = re.compile(
        r"^(?P<weekday>Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday),\s+"
        r"(?P<month>January|February|March|April|May|June|July|August|September|October|November|December)\s+"
        r"(?P<day>\d{1,2})(?P<ordinal>st|nd|rd|th),\s+"
        r"(?P<year>\d{4})\s+at\s+(?P<clock>\d{2}:\d{2}:\d{2})"
        r"(?:\s+(?P<zone>EST|EDT|UTC|GMT)\s+\((?P<offset>[+-]\d{2}:\d{2})\))?$"
    )
    match = pattern.fullmatch(value.strip())
    if not match:
        return None, "human-readable timestamp does not match the recognized full format", details
    day = int(match.group("day"))
    if match.group("ordinal") != _ordinal_suffix(day):
        return None, "human-readable timestamp has an incorrect ordinal suffix", details
    try:
        naive = datetime.strptime(
            f"{match.group('month')} {day} {match.group('year')} {match.group('clock')}",
            "%B %d %Y %H:%M:%S",
        )
    except ValueError:
        return None, "human-readable timestamp contains an invalid calendar date or time", details
    if naive.strftime("%A") != match.group("weekday"):
        return None, "human-readable timestamp weekday does not match its date", details

    zone = match.group("zone")
    offset_text = match.group("offset")
    if zone is None or offset_text is None:
        details.update(
            {
                "human_zone": "UNSPECIFIED",
                "human_offset_seconds": 0,
                "human_is_eastern": False,
                "legacy_human_timezone_omitted": True,
            }
        )
        return naive.replace(tzinfo=timezone.utc), None, details

    sign = 1 if offset_text[0] == "+" else -1
    hours, minutes = (int(part) for part in offset_text[1:].split(":"))
    if hours > 23 or minutes > 59:
        return None, "human-readable timestamp contains an invalid UTC offset", details
    offset_seconds = sign * (hours * 3600 + minutes * 60)
    expected_offsets = {"UTC": 0, "GMT": 0, "EST": -5 * 3600, "EDT": -4 * 3600}
    if offset_seconds != expected_offsets[zone]:
        return None, f"human-readable timestamp zone {zone} conflicts with its UTC offset", details

    if zone in {"EST", "EDT"}:
        try:
            eastern = ZoneInfo("America/New_York")
            eastern_dt = naive.replace(tzinfo=eastern)
            actual_offset = eastern_dt.utcoffset()
            if actual_offset is None or int(actual_offset.total_seconds()) != offset_seconds:
                return None, "human-readable Eastern abbreviation/offset conflicts with America/New_York", details
        except ZoneInfoNotFoundError:
            details["eastern_zone_database_check"] = "unavailable"

    details.update(
        {
            "human_zone": zone,
            "human_offset_seconds": offset_seconds,
            "human_is_eastern": zone in {"EST", "EDT"},
        }
    )
    return naive.replace(tzinfo=timezone(timedelta(seconds=offset_seconds))), None, details


def _parse_iso_timestamp(value: Optional[str]) -> Optional[datetime]:
    if not value:
        return None
    raw = value.strip()
    if raw.endswith("Z"):
        raw = raw[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(raw)
    except ValueError:
        return None
    if dt.tzinfo is None:
        return None
    return dt


def _parse_rfc_timestamp(value: Optional[str]) -> Optional[datetime]:
    if not value:
        return None
    try:
        dt = parsedate_to_datetime(value.strip())
    except (TypeError, ValueError, IndexError):
        return None
    if dt.tzinfo is None:
        return None
    return dt


def _parse_unix_timestamp(value: Optional[str]) -> Optional[datetime]:
    if not value:
        return None
    try:
        epoch_seconds = int(value.strip())
    except (TypeError, ValueError):
        return None
    try:
        return datetime.fromtimestamp(epoch_seconds, tz=timezone.utc)
    except (OverflowError, OSError, ValueError):
        return None


def _iso_precision(value: Optional[str]) -> str:
    if not value:
        return "missing"
    raw = value.strip()
    if re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d+(?:Z|[+-]\d{2}:\d{2})?$", raw):
        return "fractional_seconds"
    if re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:Z|[+-]\d{2}:\d{2})?$", raw):
        return "seconds"
    return "unknown"


def _iso_is_utc_z_seconds(value: Optional[str]) -> bool:
    if not value:
        return False
    return bool(re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$", value.strip()))


def classify_prompt_35_timestamp(meta: Dict[str, Any]) -> Dict[str, Any]:
    ts_text = meta.get("ts_text") if meta else None
    ts_rfc = meta.get("ts_rfc") if meta else None
    ts_iso = meta.get("ts_iso") if meta else None
    ts_unix = meta.get("ts_unix") if meta else None
    present_fields = [key for key in TIMESTAMP_META_FIELDS if meta and meta.get(key)]
    missing_fields = [key for key in TIMESTAMP_META_FIELDS if key not in present_fields]
    iso_precision = _iso_precision(ts_iso)
    diag: Dict[str, Any] = {
        "status": "missing",
        "timestamp_convention_status": "missing_timestamp",
        "timestamp_consistency_status": "missing",
        "current_convention_status": "not_current",
        "ts_text": ts_text,
        "ts_rfc": ts_rfc,
        "ts_iso": ts_iso,
        "ts_unix": ts_unix,
        "timestamp_present_fields": present_fields,
        "timestamp_missing_fields": missing_fields,
        "timestamp_iso_precision": iso_precision,
        "timestamp_iso_utc_z_seconds": _iso_is_utc_z_seconds(ts_iso),
        "notes": [],
    }

    if not present_fields:
        diag["notes"].append("No recognizable Prompt #35 timestamp fields were found.")
        return diag

    if ts_text and ts_rfc and ts_iso and not ts_unix:
        diag["timestamp_convention_status"] = "transitional_pre_unix_timestamp"
        diag["notes"].append("Timestamp uses the transitional convention without UNIX TIMESTAMP.")
    elif not all((ts_text, ts_rfc, ts_iso, ts_unix)):
        diag["timestamp_convention_status"] = "legacy_partial_timestamp"
        diag["notes"].append("Timestamp metadata is present but does not include every current field.")

    parsed: Dict[str, datetime] = {}
    parse_errors: List[str] = []
    if ts_text:
        human_dt, human_error, human_details = _parse_human_timestamp(ts_text)
        diag.update(human_details)
        if human_dt is None:
            parse_errors.append("ts_text")
            if human_error and human_error != "missing":
                diag["notes"].append(human_error.capitalize() + ".")
        else:
            parsed["ts_text"] = human_dt
    if ts_rfc:
        rfc_dt = _parse_rfc_timestamp(ts_rfc)
        if rfc_dt is None:
            parse_errors.append("ts_rfc")
        else:
            parsed["ts_rfc"] = rfc_dt
    if ts_iso:
        iso_dt = _parse_iso_timestamp(ts_iso)
        if iso_dt is None:
            parse_errors.append("ts_iso")
        else:
            parsed["ts_iso"] = iso_dt
    if ts_unix:
        unix_dt = _parse_unix_timestamp(ts_unix)
        if unix_dt is None:
            parse_errors.append("ts_unix")
        else:
            parsed["ts_unix"] = unix_dt

    if parse_errors:
        diag["status"] = "unparseable"
        diag["timestamp_consistency_status"] = "unparseable"
        if diag["timestamp_convention_status"] == "missing_timestamp":
            diag["timestamp_convention_status"] = "unrecognized_timestamp"
        diag["notes"].append("Timestamp fields could not be parsed: " + ", ".join(parse_errors) + ".")
        return diag

    parsed_utc = {
        key: dt.astimezone(timezone.utc).replace(microsecond=0)
        for key, dt in parsed.items()
    }
    if "ts_rfc" in parsed_utc:
        diag["rfc_utc"] = parsed_utc["ts_rfc"].isoformat().replace("+00:00", "Z")
    if "ts_text" in parsed_utc:
        diag["human_utc"] = parsed_utc["ts_text"].isoformat().replace("+00:00", "Z")
    if "ts_iso" in parsed_utc:
        diag["iso_utc"] = parsed_utc["ts_iso"].isoformat().replace("+00:00", "Z")
    if "ts_unix" in parsed_utc:
        diag["unix_utc"] = parsed_utc["ts_unix"].isoformat().replace("+00:00", "Z")
    if "ts_rfc" in parsed:
        rfc_offset = parsed["ts_rfc"].utcoffset()
        diag["rfc_offset_seconds"] = int(rfc_offset.total_seconds()) if rfc_offset is not None else None
    else:
        rfc_offset = None
    if "ts_iso" in parsed:
        iso_offset = parsed["ts_iso"].utcoffset()
        diag["iso_offset_seconds"] = int(iso_offset.total_seconds()) if iso_offset is not None else None
    else:
        iso_offset = None

    if ts_text and not (ts_rfc or ts_iso or ts_unix):
        diag["timestamp_convention_status"] = "legacy_text_only_timestamp"
        diag["timestamp_consistency_status"] = "insufficient_structured_fields"
        diag["status"] = "parsed_human_only"
        diag["notes"].append("Only a human-readable timestamp field was found.")
        return diag

    if len(parsed_utc) < 2:
        diag["timestamp_consistency_status"] = "insufficient_structured_fields"
        diag["status"] = "missing"
        return diag

    same_instant = len(set(parsed_utc.values())) == 1
    rfc_is_utc = rfc_offset is not None and rfc_offset.total_seconds() == 0
    iso_is_utc = iso_offset is not None and iso_offset.total_seconds() == 0

    if same_instant:
        if rfc_is_utc and iso_is_utc:
            diag["status"] = "utc_consistent"
            diag["timestamp_consistency_status"] = "utc_consistent"
        else:
            diag["status"] = "offset_consistent"
            diag["timestamp_consistency_status"] = "offset_consistent"
        if all((ts_text, ts_rfc, ts_iso, ts_unix)):
            rfc_numeric_offset = bool(re.search(r"[+-]\d{4}$", ts_rfc or ""))
            human_is_eastern = bool(diag.get("human_is_eastern"))
            offsets_agree = (
                diag.get("human_offset_seconds") is not None
                and diag.get("human_offset_seconds") == diag.get("rfc_offset_seconds")
            )
            if _iso_is_utc_z_seconds(ts_iso) and rfc_numeric_offset and human_is_eastern and offsets_agree:
                diag["timestamp_convention_status"] = "current"
                diag["current_convention_status"] = "current"
            elif iso_precision == "fractional_seconds":
                diag["timestamp_convention_status"] = "transitional_fractional_iso8601"
                diag["notes"].append("ISO 8601 timestamp uses fractional seconds rather than second-level precision.")
            elif diag["timestamp_convention_status"] == "missing_timestamp":
                diag["timestamp_convention_status"] = "legacy_partial_timestamp"
        return diag

    rfc_dt = parsed.get("ts_rfc")
    iso_dt = parsed.get("ts_iso")
    if (
        rfc_dt is not None
        and iso_dt is not None
        and iso_is_utc
        and not rfc_is_utc
        and rfc_dt.replace(tzinfo=None) == iso_dt.replace(tzinfo=None, microsecond=rfc_dt.microsecond)
        and (
            "ts_text" not in parsed_utc
            or parsed_utc.get("ts_text") == parsed_utc.get("ts_rfc")
        )
    ):
        diag["status"] = "mixed_offset_iso"
        diag["timestamp_consistency_status"] = "mixed_offset_iso8601"
        diag["timestamp_convention_status"] = "legacy_mixed_offset_iso8601"
        diag["notes"].append(
            "RFC 2822 uses a local offset while ISO 8601 uses Z with the same wall-clock time."
        )
        if "ts_unix" in parsed_utc and len(set(parsed_utc.values())) != 1:
            diag["notes"].append("UNIX timestamp does not align with all parsed timestamp fields.")
    else:
        diag["status"] = "unparseable"
        diag["timestamp_consistency_status"] = "inconsistent"
        if diag["timestamp_convention_status"] == "missing_timestamp":
            diag["timestamp_convention_status"] = "unrecognized_timestamp"
        base_values = [
            parsed_utc.get(key)
            for key in ("ts_text", "ts_rfc", "ts_iso")
            if parsed_utc.get(key) is not None
        ]
        unix_value = parsed_utc.get("ts_unix")
        legacy_unlabeled_offset = bool(
            diag.get("legacy_human_timezone_omitted")
            and len(base_values) >= 2
            and len(set(base_values)) == 1
            and unix_value is not None
            and abs(int((unix_value - base_values[0]).total_seconds())) in {4 * 3600, 5 * 3600}
        )
        if legacy_unlabeled_offset:
            diag["recognized_historical_offset_pattern"] = True
            diag["notes"].append(
                "Recognized historical pattern: the unlabeled human/RFC/ISO wall time agrees, while UNIX differs by an Eastern offset."
            )
        else:
            diag["notes"].append("Timestamp fields parse but do not describe the same instant.")
    return diag


def _count_syllables(word: str) -> int:
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    vowels = "aeiouy"
    count = 0
    prev_vowel = False
    for ch in w:
        is_vowel = ch in vowels
        if is_vowel and not prev_vowel:
            count += 1
        prev_vowel = is_vowel
    if w.endswith("e") and count > 1:
        count -= 1
    return max(count, 1)


def _flesch_reading_ease(words: int, sentences: int, syllables: int) -> Optional[float]:
    if words <= 0 or sentences <= 0:
        return None
    return 206.835 - 1.015 * (words / sentences) - 84.6 * (syllables / words)


def _sentence_lengths(text: str) -> List[int]:
    lengths: List[int] = []
    for s in _split_sentences(text):
        lengths.append(len(re.findall(r"\b\w+\b", s)))
    return lengths


def _mask_fenced_code(text: str) -> str:
    """Mask fenced code for structural scans, preserving offsets and newlines.

    Recognize backtick and tilde fences indented by up to three spaces.
    A closing fence must use the same character and at least the opening
    length. Unclosed fences protect the remainder, rather than inventing turns.
    The mask is never used as message content or written to a source file.
    """
    fence_char = ""
    fence_length = 0
    masked: List[str] = []
    for line in text.splitlines(keepends=True):
        body = line.rstrip("\r\n")
        if fence_char:
            closing = re.fullmatch(r" {0,3}(" + re.escape(fence_char) + r"{3,})[ \t]*", body)
            masked.append(re.sub(r"[^\r\n]", "\x00", line))
            if closing and len(closing.group(1)) >= fence_length:
                fence_char = ""
                fence_length = 0
            continue
        opening = re.fullmatch(r" {0,3}(`{3,}|~{3,})(.*)", body)
        if opening and not (opening.group(1)[0] == "`" and "`" in opening.group(2)):
            fence_char = opening.group(1)[0]
            fence_length = len(opening.group(1))
            masked.append(re.sub(r"[^\r\n]", "\x00", line))
        else:
            masked.append(line)
    return "".join(masked)


def _markdown_role_counts(text: str) -> Dict[str, int]:
    counts = {"user": 0, "assistant": 0, "thoughts": 0}
    for match in re.finditer(ROLE_SPLIT_RE, _mask_fenced_code(text)):
        role = match.group(1).strip().lower()
        if role in ("user", "you"):
            counts["user"] += 1
        elif role in ("assistant", "chatgpt"):
            counts["assistant"] += 1
        elif role == "thoughts":
            counts["thoughts"] += 1
    return counts


def extract_chatgpt_identity(text: str) -> Tuple[Optional[str], Optional[str], Optional[str]]:
    """Extract one conservative source URL and UUID without following the link."""
    text = _mask_fenced_code(text)
    header_urls = [match.group(1) for match in CHATGPT_HEADER_LINK_RE.finditer(text)]
    urls = header_urls or [match.group(1) for match in CHATGPT_STANDALONE_URL_RE.finditer(text)]
    unique_urls = list(dict.fromkeys(urls))
    identities = {
        match.group(1).lower()
        for url in unique_urls
        if (match := CHATGPT_UUID_RE.search(url)) is not None
    }
    if len(unique_urls) > 1 or len(identities) > 1:
        return None, None, "multiple distinct ChatGPT source identities were found"
    if not unique_urls:
        return None, None, None
    identity_match = CHATGPT_UUID_RE.search(unique_urls[0])
    if identity_match is None:
        return None, None, "the ChatGPT source URL did not contain a complete UUID"
    return unique_urls[0], identity_match.group(1).lower(), None


def _mark_role_counts(text: str) -> Dict[str, int]:
    counts = {"user": 0, "assistant": 0, "thoughts": 0}
    for match in MARK_ROLE_SPLIT_RE.finditer(_mask_fenced_code(text)):
        role = match.group(1).strip().lower()
        if role == "prompt":
            counts["user"] += 1
        elif role == "response":
            counts["assistant"] += 1
        else:
            counts["thoughts"] += 1
    return counts


def _strip_inactive_alternative_branch_details(
    text: str,
    role_counter: Callable[[str], Dict[str, int]] = _markdown_role_counts,
) -> Tuple[str, Dict[str, int]]:
    stats = {
        "ignored_alternative_branch_count": 0,
        "ignored_alternative_branch_user_count": 0,
        "ignored_alternative_branch_assistant_count": 0,
        "ignored_alternative_branch_thoughts_count": 0,
        "open_alternative_branch_count": 0,
    }

    def _replace(match: re.Match[str]) -> str:
        block = text[match.start() : match.end()]
        attrs = match.group("attrs") or ""
        summary = re.sub(r"<[^>]+>", "", match.group("summary") or "").strip()
        is_alternative = summary.casefold().startswith("alternative branch:")
        is_open = bool(
            re.search(r"(?:^|\s)open(?:\s*=\s*(?:\"[^\"]*\"|'[^']*'|[^\s]+))?(?=\s|$)", attrs, re.IGNORECASE)
        )
        if not is_alternative:
            return block
        if is_open:
            stats["open_alternative_branch_count"] += 1
            return block
        counts = role_counter(block)
        stats["ignored_alternative_branch_count"] += 1
        stats["ignored_alternative_branch_user_count"] += counts["user"]
        stats["ignored_alternative_branch_assistant_count"] += counts["assistant"]
        stats["ignored_alternative_branch_thoughts_count"] += counts["thoughts"]
        return "\n"

    pieces: List[str] = []
    end = 0
    for match in DETAILS_BLOCK_RE.finditer(_mask_fenced_code(text)):
        pieces.extend((text[end : match.start()], _replace(match)))
        end = match.end()
    pieces.append(text[end:])
    return "".join(pieces), stats


def _strip_mark_message_timestamp(block: str, *, response: bool = False) -> Tuple[str, Optional[str]]:
    lines = block.splitlines()
    first_content_index = next((index for index, line in enumerate(lines) if line.strip()), None)
    if first_content_index is None:
        return "", "message block is empty"
    header = lines[first_content_index].rstrip()
    if response:
        timestamp, separator, identifier = header.partition(" · ")
        if separator and identifier in MARK_RESPONSE_IDENTIFIERS and timestamp == timestamp.rstrip():
            header = timestamp
    if not MARK_MESSAGE_TIMESTAMP_RE.fullmatch(header):
        return block.strip(), "message heading is not followed by a recognized Mark Zhao timestamp"
    return "\n".join(lines[first_content_index + 1 :]).strip(), None


def _parse_mark_zhao_markdown(text: str) -> Tuple[List[Dict[str, str]], Dict[str, Any]]:
    source_counts = _mark_role_counts(text)
    active_text, branch_stats = _strip_inactive_alternative_branch_details(text, _mark_role_counts)
    matches = list(MARK_ROLE_SPLIT_RE.finditer(_mask_fenced_code(active_text)))
    messages: List[Dict[str, str]] = []
    parse_errors: List[str] = []
    assistant_merge_count = 0
    thoughts_ignored = branch_stats["ignored_alternative_branch_thoughts_count"]
    active_counts = {"user": 0, "assistant": 0, "thoughts": 0}

    source_url, source_uuid, identity_error = extract_chatgpt_identity(text)
    if identity_error:
        parse_errors.append(identity_error)
    if source_url is None:
        parse_errors.append("Mark Zhao provenance header is missing one unambiguous ChatGPT Link field")

    for index, match in enumerate(matches):
        role_tag = match.group(1).strip().lower()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(active_text)
        block, timestamp_error = _strip_mark_message_timestamp(
            active_text[match.end() : end], response=role_tag == "response"
        )
        if timestamp_error:
            parse_errors.append(f"line {_line_number(active_text, match.start())}: {timestamp_error}")
        if role_tag.startswith("thought"):
            active_counts["thoughts"] += 1
            thoughts_ignored += 1
            continue
        role = "user" if role_tag == "prompt" else "assistant"
        active_counts[role] += 1
        if index == len(matches) - 1 and role == "assistant":
            block = MARK_FOOTER_RE.sub("", block).strip()
        if not block:
            parse_errors.append(f"line {_line_number(active_text, match.start())}: {role_tag} content is empty")
            continue
        if role == "user":
            if not messages or messages[-1].get("role") == "assistant":
                messages.append({"role": role, "content": block})
            else:
                parse_errors.append(
                    f"line {_line_number(active_text, match.start())}: Prompt appeared before the prior prompt received a response"
                )
                messages.append({"role": role, "content": block})
            continue
        if not messages or messages[-1].get("role") == "assistant":
            if messages and messages[-1].get("role") == "assistant":
                messages[-1]["content"] = messages[-1]["content"].rstrip() + "\n\n" + block
                assistant_merge_count += 1
            else:
                parse_errors.append(
                    f"line {_line_number(active_text, match.start())}: Response has no preceding Prompt"
                )
                messages.append({"role": role, "content": block})
        else:
            messages.append({"role": role, "content": block})

    if messages and messages[-1].get("role") == "user":
        parse_errors.append("final Prompt has no Response")

    stats: Dict[str, Any] = {
        "source_format": "mark_zhao_6.8.1",
        "parser_version": TRANSCRIPT_PARSER_VERSION,
        "source_conversation_url": source_url,
        "source_conversation_uuid": source_uuid,
        "parse_errors": list(dict.fromkeys(parse_errors)),
        "raw_user_count": source_counts["user"],
        "raw_assistant_count": source_counts["assistant"],
        "raw_thoughts_count": source_counts["thoughts"],
        "active_raw_user_count": active_counts["user"],
        "active_raw_assistant_count": active_counts["assistant"],
        "active_raw_thoughts_count": active_counts["thoughts"],
        "normalized_user_count": sum(1 for message in messages if message.get("role") == "user"),
        "normalized_assistant_count": sum(1 for message in messages if message.get("role") == "assistant"),
        "assistant_merge_count": assistant_merge_count,
        "thoughts_ignored": thoughts_ignored,
        "normalization_applied": bool(
            source_counts["thoughts"]
            or assistant_merge_count
            or branch_stats["ignored_alternative_branch_count"]
        ),
        "superpower_export_normalized": False,
        **branch_stats,
    }
    return messages, stats


def parse_transcript_markdown_with_stats(text: str) -> Tuple[List[Dict[str, str]], Dict[str, Any]]:
    structure = _mask_fenced_code(text)
    has_mark_roles = bool(MARK_ROLE_SPLIT_RE.search(structure))
    has_legacy_markdown_roles = bool(ROLE_SPLIT_RE.search(structure))
    if has_mark_roles and has_legacy_markdown_roles:
        return [], {
            "source_format": "ambiguous_markdown",
            "parser_version": TRANSCRIPT_PARSER_VERSION,
            "parse_errors": ["mixed Mark Zhao and USER/ASSISTANT role-heading profiles"],
            "raw_user_count": 0,
            "raw_assistant_count": 0,
            "raw_thoughts_count": 0,
            "active_raw_user_count": 0,
            "active_raw_assistant_count": 0,
            "active_raw_thoughts_count": 0,
            "normalized_user_count": 0,
            "normalized_assistant_count": 0,
            "assistant_merge_count": 0,
            "thoughts_ignored": 0,
            "normalization_applied": False,
            "superpower_export_normalized": False,
            "ignored_alternative_branch_count": 0,
            "ignored_alternative_branch_user_count": 0,
            "ignored_alternative_branch_assistant_count": 0,
            "ignored_alternative_branch_thoughts_count": 0,
            "open_alternative_branch_count": 0,
        }
    if has_mark_roles:
        return _parse_mark_zhao_markdown(text)

    source_counts = _markdown_role_counts(text)
    active_text, branch_stats = _strip_inactive_alternative_branch_details(text)
    matches = list(ROLE_SPLIT_RE.finditer(_mask_fenced_code(active_text)))
    messages: List[Dict[str, str]] = []
    stats: Dict[str, Any] = {
        "source_format": "superpower_markdown" if has_legacy_markdown_roles else "unrecognized_markdown",
        "parser_version": TRANSCRIPT_PARSER_VERSION,
        "parse_errors": [],
        "raw_user_count": source_counts["user"],
        "raw_assistant_count": source_counts["assistant"],
        "raw_thoughts_count": source_counts["thoughts"],
        "active_raw_user_count": 0,
        "active_raw_assistant_count": 0,
        "active_raw_thoughts_count": 0,
        "normalized_user_count": 0,
        "normalized_assistant_count": 0,
        "assistant_merge_count": 0,
        "thoughts_ignored": 0,
        "normalization_applied": False,
        "superpower_export_normalized": False,
        **branch_stats,
    }
    for index, match in enumerate(matches):
        role_tag = match.group(1).strip().lower()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(active_text)
        block = active_text[match.end() : end]
        if role_tag == "thoughts":
            stats["active_raw_thoughts_count"] += 1
            stats["thoughts_ignored"] += 1
            continue
        if role_tag in ("user", "you"):
            role = "user"
            stats["active_raw_user_count"] += 1
        elif role_tag in ("assistant", "chatgpt"):
            role = "assistant"
            stats["active_raw_assistant_count"] += 1
        else:
            continue
        content = _strip_citation_tokens(block.strip())
        if content:
            if role == "assistant" and messages and messages[-1].get("role") == "assistant":
                messages[-1]["content"] = messages[-1]["content"].rstrip() + "\n\n" + content
                stats["assistant_merge_count"] += 1
            else:
                messages.append({"role": role, "content": content})
    stats["thoughts_ignored"] += stats["ignored_alternative_branch_thoughts_count"]
    stats["normalized_user_count"] = sum(1 for m in messages if m.get("role") == "user")
    stats["normalized_assistant_count"] = sum(1 for m in messages if m.get("role") == "assistant")
    stats["normalization_applied"] = bool(
        stats["raw_thoughts_count"]
        or stats["assistant_merge_count"]
        or stats["raw_user_count"] != stats["normalized_user_count"]
        or stats["raw_assistant_count"] != stats["normalized_assistant_count"]
        or stats["ignored_alternative_branch_count"]
    )
    stats["superpower_export_normalized"] = bool(
        has_legacy_markdown_roles and stats["normalization_applied"]
    )
    return messages, stats


def parse_transcript_markdown(text: str) -> List[Dict[str, str]]:
    messages, _stats = parse_transcript_markdown_with_stats(text)
    return messages


def load_messages_from_file(path: str) -> List[Dict[str, str]]:
    messages, _stats = load_messages_from_file_with_stats(path)
    return messages


def load_messages_from_file_with_stats(path: str) -> Tuple[List[Dict[str, str]], Dict[str, Any]]:
    p = Path(path)
    raw = p.read_text(encoding="utf-8", errors="replace")
    if p.suffix.lower() in ALLOWED_SUFFIXES:
        return parse_transcript_markdown_with_stats(raw)
    raise ValueError(f"Unsupported file type: {p.suffix}")


@dataclass
class ResponseProof:
    index: int
    rtype: str
    words: int
    chars: int
    sentences: int
    paragraphs: int
    bullets: int
    numbered: int
    quotes: int
    links: int
    years: int
    code_blocks: int
    headings: List[str]
    first_3: List[str]
    last_3: List[str]
    unique_words: int
    ttr: float
    avg_sentence_length: float
    readability: Optional[float]
    protocol_missing: List[str] = field(default_factory=list)
    protocol_checks: int = 0
    protocol_score: Optional[float] = None
    proof_text: Optional[str] = None
    input_text: Optional[str] = None


@dataclass
class FileReport:
    filename: str
    path: str
    source_sha256: Optional[str]
    user_count: int
    assistant_count: int
    is_35x35: bool
    alternation_ok: bool
    topic_q1: Optional[str]
    topic_q1_base: Optional[str]
    prompt_stem_results: List[Tuple[int, str]]
    prompt_35_present: bool
    prompt_35_mismatch_text: Optional[str]
    meta_35: Dict[str, Any]
    meta_35_extras: Dict[str, str]
    response_proofs: List[ResponseProof]
    pass_status: bool
    fail_reasons: List[str]
    warnings: List[str] = field(default_factory=list)
    topic_prompts_2_34: Optional[str] = None
    prompt_1_contextualized: bool = False
    prompt_35_raw_block: Optional[str] = None
    summary_request_present: bool = False
    insights: Dict[str, Any] = field(default_factory=dict)
    export_normalization: Dict[str, Any] = field(default_factory=dict)
    timestamp_diagnostic: Dict[str, Any] = field(default_factory=dict)


def _response_proof(i: int, rtype: str, txt: str, input_text: Optional[str]) -> ResponseProof:
    cleaned = _prepare_for_sentence_proofs(txt)
    f3, l3 = _first_last_three(cleaned)
    words = _words(txt)
    sentences = _count_sentences(txt)
    syllables = sum(_count_syllables(w) for w in re.findall(r"\b\w+\b", txt))
    ttr = (_unique_words(txt) / words) if words else 0.0
    sent_lengths = _sentence_lengths(txt)
    avg_sent_len = (sum(sent_lengths) / len(sent_lengths)) if sent_lengths else 0.0
    readability = _flesch_reading_ease(words, sentences, syllables)
    protocol_missing, protocol_checks = _protocol_missing_for_prompt(i, txt)
    protocol_score = round((protocol_checks - len(protocol_missing)) / protocol_checks, 3) if protocol_checks else None

    return ResponseProof(
        index=i,
        rtype=rtype,
        input_text=input_text,
        words=words,
        chars=_chars(txt),
        sentences=sentences,
        paragraphs=_count_paragraphs(txt),
        bullets=_count_bullets(txt),
        numbered=_count_numbered(txt),
        quotes=_count_quotes(txt),
        links=_count_links(txt),
        years=_count_years(txt),
        code_blocks=_count_code_blocks(txt),
        headings=_headings_sample(txt, 3),
        first_3=f3,
        last_3=l3,
        unique_words=_unique_words(txt),
        ttr=round(ttr, 4),
        avg_sentence_length=round(avg_sent_len, 2),
        readability=round(readability, 2) if readability is not None else None,
        protocol_missing=protocol_missing,
        protocol_checks=protocol_checks,
        protocol_score=protocol_score,
        proof_text=txt if rtype in ("outline", "summary") else None,
    )


def _outline_structure_score(text: str) -> Dict[str, Any]:
    lines = [ln.rstrip() for ln in text.splitlines() if ln.strip()]
    outline_lines = [ln for ln in lines if re.match(r"^\s*(?:[A-Z]{1,2}|\d{1,3}|[IVX]{1,5})[.)]\s+", ln)]
    count = len(lines)
    outline_count = len(outline_lines)
    ratio = round((outline_count / count), 4) if count else 0.0
    return {
        "lines_total": count,
        "outline_lines": outline_count,
        "outline_ratio": ratio,
        "sample": outline_lines[:8],
    }


def _has_outline_structure(text: str) -> bool:
    score = _outline_structure_score(text)
    return score.get("outline_lines", 0) >= 3


PROTOCOL_RULES: Dict[int, Dict[str, Callable[[str], bool]]] = {
    6: {"timeline_markers": _has_temporal_markers},
    7: {"location_markers": _has_location_markers},
    10: {"temporal_markers": _has_temporal_markers},
    11: {"temporal_markers": _has_temporal_markers},
    12: {"temporal_markers": _has_temporal_markers},
    13: {"duration_markers": _has_duration_markers},
    14: {"timeline_markers": _has_temporal_markers},
    18: {"cause_markers": _has_cause_markers},
    20: {"effect_markers": _has_effect_markers},
    21: {"evidence_markers": _has_evidence_markers},
    22: {"concepts_list": _has_list_like},
    23: {"theories_list": lambda t: _has_list_like(t) or _has_theory_markers(t)},
    24: {"temporal_markers": _has_temporal_markers, "proposed_marker": _has_proposed_marker},
    26: {"temporal_markers": _has_temporal_markers, "named_marker": _has_named_marker},
    29: {"timeline_markers": _has_temporal_markers},
    31: {"timeline_markers": _has_temporal_markers},
    34: {"outline_structure": _has_outline_structure},
}


def _protocol_missing_for_prompt(index: int, text: str) -> Tuple[List[str], int]:
    rules = PROTOCOL_RULES.get(index)
    if not rules:
        return [], 0
    missing: List[str] = []
    for name, fn in rules.items():
        if not fn(text):
            missing.append(name)
    return missing, len(rules)


def analyze_messages(messages: List[Dict[str, str]], export_normalization: Optional[Dict[str, Any]] = None) -> FileReport:
    export_normalization = dict(export_normalization or {})
    users = [m["content"] for m in messages if m.get("role") == "user"]
    assts = [m["content"] for m in messages if m.get("role") == "assistant"]
    ucnt, acnt = len(users), len(assts)
    export_normalization.setdefault("normalized_user_count", ucnt)
    export_normalization.setdefault("normalized_assistant_count", acnt)

    is_35x35 = (ucnt == 35 and acnt == 35)

    roles = [m.get("role") for m in messages]
    alternation_ok = all(roles[i] != roles[i + 1] for i in range(len(roles) - 1)) and (roles[0] == "user" if roles else True)

    prompt_35_present = ucnt >= 35
    prompt_35_raw_block = users[34] if prompt_35_present else None
    meta_35: Dict[str, Any] = {}
    meta_35_extras: Dict[str, str] = {}
    summary_request_present = False

    if prompt_35_present:
        meta_35, meta_35_extras, summary_request_present = parse_prompt_35_meta(prompt_35_raw_block or "")
        meta_35["metadata_profile"] = classify_prompt_35_metadata_profile(meta_35, meta_35_extras)
    timestamp_diagnostic = classify_prompt_35_timestamp(meta_35) if prompt_35_present else {"status": "missing", "notes": ["Prompt #35 metadata block missing."]}

    topic_q1 = _infer_topic_from_q1(users[0]) if users else None
    topic_q1_base = _base_topic(topic_q1)
    topic_for_stems = _infer_topic_from_prompts_2_34(users)
    prompt_1_contextualized = bool(
        topic_q1
        and topic_for_stems
        and topic_q1.casefold() != topic_for_stems.casefold()
    )

    stem_results: List[Tuple[int, str]] = []
    prompt_35_mismatch_text: Optional[str] = None

    for i in range(1, min(ucnt, 35) + 1):
        ublock = users[i - 1]
        first_line = _extract_first_line(ublock)
        if i <= 34:
            ok = _stem_ok(first_line, i, topic_for_stems)
            stem_results.append((i, "OK" if ok else "MISMATCH"))
            if not ok and prompt_35_mismatch_text is None:
                prompt_35_mismatch_text = first_line
        else:
            stem_results.append((i, "OK"))

    proofs: List[ResponseProof] = []
    for i in range(1, min(acnt, 35) + 1):
        txt_resp = assts[i - 1]
        uin = users[i - 1] if i - 1 < len(users) else ""
        if i <= 33:
            proofs.append(_response_proof(i, "standard", txt_resp, uin))
        elif i == 34:
            proofs.append(_response_proof(i, "outline", txt_resp, uin))
        else:
            proofs.append(_response_proof(i, "summary", txt_resp, uin))

    warnings: List[str] = []
    fail_reasons: List[str] = []
    prompt_conversation_id = meta_35.get("conversation_id") if meta_35 else None
    header_conversation_id = export_normalization.get("source_conversation_uuid")
    if meta_35.get("conversation_id_present") and prompt_conversation_id and header_conversation_id:
        if prompt_conversation_id == header_conversation_id:
            meta_35["conversation_id_header_comparison"] = "match"
        else:
            meta_35["conversation_id_header_comparison"] = "mismatch"
            warnings.append(
                "Prompt #35 CONVERSATION ID differs from the directly parsed Mark Zhao conversation-header UUID"
            )
    parse_errors = [str(error) for error in export_normalization.get("parse_errors", []) if str(error)]
    if parse_errors:
        fail_reasons.append("Malformed or ambiguous transcript structure: " + "; ".join(parse_errors))
    if not is_35x35:
        fail_reasons.append("Not exactly 35 USER and 35 ASSISTANT messages")
    if not alternation_ok:
        fail_reasons.append("Alternation failed or format not recognized")
    if not prompt_35_present:
        fail_reasons.append("Prompt #35 metadata block missing")
    mismatched = [idx for idx, res in stem_results if idx <= 34 and res != "OK"]
    if mismatched:
        fail_reasons.append("One or more prompts did not match expected stem")

    missing_identity_fields: List[str] = []
    missing_local_ollama_fields: List[str] = []
    if prompt_35_present:
        metadata_profile = meta_35.get("metadata_profile") or "chatgpt"
        declared_profile = (meta_35_extras.get("SESSION PROFILE") or "").strip().upper().replace("-", "_").replace(" ", "_")
        if declared_profile and declared_profile not in {"CHATGPT", "LOCAL_OLLAMA"}:
            fail_reasons.append("Prompt #35 has an unrecognized SESSION PROFILE")
        required_identity_fields = LOCAL_OLLAMA_IDENTITY_META_FIELDS if metadata_profile == "local_ollama" else IDENTITY_META_FIELDS
        for key in required_identity_fields:
            if not meta_35.get(key):
                missing_identity_fields.append(key)
        if metadata_profile == "local_ollama":
            for key in LOCAL_OLLAMA_REQUIRED_EXTRA_FIELDS:
                if not meta_35_extras.get(key):
                    missing_local_ollama_fields.append(key)
        if missing_identity_fields:
            fail_reasons.append("Prompt #35 missing required identity fields: " + ", ".join(missing_identity_fields))
        if missing_local_ollama_fields:
            fail_reasons.append("Prompt #35 missing required local Ollama metadata fields: " + ", ".join(missing_local_ollama_fields))
        if meta_35.get("conversation_id_present"):
            conversation_id_status = meta_35.get("conversation_id_status")
            if meta_35.get("conversation_id_field_count") != 1:
                fail_reasons.append("Prompt #35 must contain exactly one CONVERSATION ID field")
            elif conversation_id_status == "incomplete":
                fail_reasons.append("Prompt #35 CONVERSATION ID is incomplete")
            elif conversation_id_status != "valid":
                fail_reasons.append("Prompt #35 CONVERSATION ID must be a canonical lowercase UUID")
            if meta_35.get("conversation_id_position_ok") is not True:
                fail_reasons.append("Prompt #35 CONVERSATION ID must appear immediately after AI-GENERATED TITLE")
        placeholder_fields = [
            key
            for key in required_identity_fields
            if _looks_like_metadata_placeholder(meta_35.get(key))
        ]
        if metadata_profile == "local_ollama":
            placeholder_fields.extend(
                f"extra:{key}"
                for key in LOCAL_OLLAMA_REQUIRED_EXTRA_FIELDS
                if _looks_like_metadata_placeholder(meta_35_extras.get(key))
            )
        placeholder_fields.extend(
            key
            for key in TIMESTAMP_META_FIELDS
            if _looks_like_metadata_placeholder(meta_35.get(key))
        )
        if placeholder_fields:
            fail_reasons.append(
                "Prompt #35 contains unresolved placeholder values: "
                + ", ".join(placeholder_fields)
            )
        if meta_35.get("ai_generated_title") and not meta_35.get("ai_generated_title_quoted"):
            fail_reasons.append("Prompt #35 AI-GENERATED TITLE must be quoted")
        if timestamp_diagnostic.get("timestamp_convention_status") == "missing_timestamp":
            fail_reasons.append("Prompt #35 timestamp metadata missing")
        timestamp_consistency = timestamp_diagnostic.get("timestamp_consistency_status")
        timestamp_convention = timestamp_diagnostic.get("timestamp_convention_status")
        if (
            timestamp_consistency in {"unparseable", "inconsistent"}
            and not timestamp_diagnostic.get("recognized_historical_offset_pattern")
        ):
            fail_reasons.append("Prompt #35 timestamp metadata is malformed or inconsistent")
        if not meta_35.get("timestamp_line_terminal"):
            fail_reasons.append("Prompt #35 TIMESTAMP line must be the final nonempty line")
        if not meta_35.get("archival_marker_on_timestamp_line"):
            fail_reasons.append("Prompt #35 terminal TIMESTAMP line missing archival marker")
        if not summary_request_present:
            fail_reasons.append("Prompt #35 closing summary request must end the terminal TIMESTAMP line")

    if acnt >= 35:
        if not assts[34].strip():
            fail_reasons.append("Assistant summary for #35 is empty")

    pass_status = (len(fail_reasons) == 0)

    insights = build_insights(proofs)
    if len(proofs) >= 34:
        insights["outline_structure"] = _outline_structure_score(proofs[33].proof_text or "")

    fr = FileReport(
        filename="",
        path="",
        source_sha256=None,
        user_count=ucnt,
        assistant_count=acnt,
        is_35x35=is_35x35,
        alternation_ok=alternation_ok,
        topic_q1=topic_q1,
        topic_q1_base=topic_q1_base,
        prompt_stem_results=stem_results,
        prompt_35_present=prompt_35_present,
        prompt_35_mismatch_text=prompt_35_mismatch_text,
        meta_35=meta_35,
        meta_35_extras=meta_35_extras,
        response_proofs=proofs,
        pass_status=pass_status,
        fail_reasons=fail_reasons,
        topic_prompts_2_34=topic_for_stems,
        prompt_1_contextualized=prompt_1_contextualized,
        prompt_35_raw_block=prompt_35_raw_block,
        summary_request_present=summary_request_present,
        insights=insights,
        warnings=warnings,
        export_normalization=export_normalization,
        timestamp_diagnostic=timestamp_diagnostic,
    )
    return fr


def build_insights(proofs: List[ResponseProof]) -> Dict[str, Any]:
    insights: Dict[str, Any] = {}
    if not proofs:
        return insights

    word_counts = [p.words for p in proofs]
    sentence_counts = [p.sentences for p in proofs]
    avg_sentence_lengths = [p.avg_sentence_length for p in proofs if p.avg_sentence_length is not None]
    ttrs = [p.ttr for p in proofs if p.ttr is not None]
    readabilities = [p.readability for p in proofs if p.readability is not None]
    protocol_scores = [p.protocol_score for p in proofs if p.protocol_score is not None]
    protocol_checks_total = sum(p.protocol_checks for p in proofs)
    protocol_missing_total = sum(len(p.protocol_missing) for p in proofs)
    protocol_missing_by_prompt = {str(p.index): p.protocol_missing for p in proofs if p.protocol_missing}
    protocol_pass_rate = ((protocol_checks_total - protocol_missing_total) / protocol_checks_total) if protocol_checks_total else None

    def _stats(vals: List[float]) -> Dict[str, Any]:
        if not vals:
            return {"mean": 0, "stdev": 0, "min": 0, "max": 0}
        mean = statistics.mean(vals)
        stdev = statistics.pstdev(vals) if len(vals) > 1 else 0.0
        return {"mean": round(mean, 4), "stdev": round(stdev, 4), "min": min(vals), "max": max(vals)}

    insights["word_counts"] = _stats(word_counts)
    insights["sentence_counts"] = _stats(sentence_counts)
    insights["sentence_length"] = _stats(avg_sentence_lengths)
    insights["lexical_diversity"] = _stats(ttrs)
    insights["readability"] = _stats(readabilities)
    insights["structure_totals"] = {
        "bullets": sum(p.bullets for p in proofs),
        "numbered": sum(p.numbered for p in proofs),
        "quotes": sum(p.quotes for p in proofs),
        "links": sum(p.links for p in proofs),
        "code_blocks": sum(p.code_blocks for p in proofs),
    }
    insights["protocol_summary"] = {
        "checks_total": protocol_checks_total,
        "missing_total": protocol_missing_total,
        "pass_rate": round(protocol_pass_rate, 4) if protocol_pass_rate is not None else None,
        "avg_score": round(statistics.mean(protocol_scores), 4) if protocol_scores else None,
    }
    if protocol_missing_by_prompt:
        insights["protocol_missing_by_prompt"] = protocol_missing_by_prompt

    timeline_indices = {6, 14, 29, 31}
    timeline_density: Dict[str, Any] = {}
    for p in proofs:
        if p.index in timeline_indices:
            density = (p.years / p.words * 100) if p.words else 0.0
            timeline_density[str(p.index)] = round(density, 4)
    insights["timeline_year_density_per_100w"] = timeline_density

    return insights


def analyze_file(path: str) -> FileReport:
    try:
        source_path = Path(path)
        msgs, export_normalization = load_messages_from_file_with_stats(path)
        fr = analyze_messages(msgs, export_normalization)
        fr.filename = source_path.name
        fr.path = str(source_path.resolve())
        fr.source_sha256 = hashlib.sha256(source_path.read_bytes()).hexdigest()
        return fr
    except Exception as e:
        source_path = Path(path)
        source_sha256 = None
        try:
            if source_path.exists() and source_path.is_file():
                source_sha256 = hashlib.sha256(source_path.read_bytes()).hexdigest()
        except OSError:
            source_sha256 = None
        fr = FileReport(
            filename=source_path.name,
            path=str(source_path.resolve()),
            source_sha256=source_sha256,
            user_count=0,
            assistant_count=0,
            is_35x35=False,
            alternation_ok=False,
            topic_q1=None,
            topic_q1_base=None,
            prompt_stem_results=[],
            prompt_35_present=False,
            prompt_35_mismatch_text=None,
            meta_35={},
            meta_35_extras={},
            response_proofs=[],
            pass_status=False,
            fail_reasons=[f"Error processing file: {e}"],
        )
        return fr


def format_file_report(fr: FileReport) -> List[str]:
    lines: List[str] = []
    divider = "=" * 70
    sub = "-" * 70
    status = "PASS" if fr.pass_status else "FAIL"
    norm = fr.export_normalization or {}
    ts_diag = fr.timestamp_diagnostic or {}
    lines.append("")
    lines.append(divider)
    lines.append(f"📄 FILE: {fr.filename}")
    lines.append(divider)
    status_emoji = "✅" if fr.pass_status else "❌"
    lines.append(
        f"{status_emoji} {status}  {fr.filename} "
        f"(normalized 35x35 {'Y' if fr.is_35x35 else 'N'}; "
        f"normalized alternation {'Y' if fr.alternation_ok else 'N'}; #35 {'Y' if fr.prompt_35_present else 'N'})"
    )
    lines.append("")
    lines.append(divider)
    lines.append("EXPORT NORMALIZATION")
    lines.append(divider)
    lines.append(f"  - Export normalization applied: {'Y' if norm.get('normalization_applied') else 'N'}")
    lines.append(f"  - Raw USER blocks: {norm.get('raw_user_count', fr.user_count)}")
    lines.append(f"  - Raw ASSISTANT blocks: {norm.get('raw_assistant_count', fr.assistant_count)}")
    lines.append(f"  - Raw THOUGHTS blocks ignored: {norm.get('raw_thoughts_count', 0)}")
    if norm.get("ignored_alternative_branch_count"):
        lines.append(f"  - Inactive alternative branch blocks ignored: {norm.get('ignored_alternative_branch_count', 0)}")
        lines.append(
            "  - Inactive alternative branch role blocks ignored: "
            f"USER {norm.get('ignored_alternative_branch_user_count', 0)} | "
            f"ASSISTANT {norm.get('ignored_alternative_branch_assistant_count', 0)} | "
            f"THOUGHTS {norm.get('ignored_alternative_branch_thoughts_count', 0)}"
        )
    lines.append(f"  - Assistant block merges: {norm.get('assistant_merge_count', 0)}")
    lines.append(f"  - Normalized USER messages: {fr.user_count}")
    lines.append(f"  - Normalized ASSISTANT messages: {fr.assistant_count}")
    lines.append("")
    lines.append(divider)
    lines.append("🧾 #35 METADATA")
    lines.append(divider)
    for k in _prompt_35_report_meta_keys(fr.meta_35 or {}):
        v = fr.meta_35.get(k) if fr.meta_35 else None
        lines.append(f"  - {k}: {v if v else '-'}")
    lines.append(f"  - topic_q1: {fr.topic_q1 if fr.topic_q1 else '-'}")
    lines.append(f"  - topic_q1_base: {fr.topic_q1_base if fr.topic_q1_base else '-'}")
    lines.append(f"  - topic_prompts_2_34: {fr.topic_prompts_2_34 if fr.topic_prompts_2_34 else '-'}")
    lines.append(f"  - prompt_1_contextualized: {'Y' if fr.prompt_1_contextualized else 'N'}")
    lines.append(f"  - timestamp_status: {ts_diag.get('status', '-')}")
    lines.append(f"  - timestamp_convention_status: {ts_diag.get('timestamp_convention_status', '-')}")
    lines.append(f"  - timestamp_consistency_status: {ts_diag.get('timestamp_consistency_status', '-')}")
    lines.append(f"  - current_convention_status: {ts_diag.get('current_convention_status', '-')}")
    lines.append(f"  - timestamp_iso_precision: {ts_diag.get('timestamp_iso_precision', '-')}")
    lines.append(f"  - timestamp_iso_utc_z_seconds: {ts_diag.get('timestamp_iso_utc_z_seconds', '-')}")
    present_fields = ", ".join(ts_diag.get("timestamp_present_fields", []) or []) or "-"
    missing_fields = ", ".join(ts_diag.get("timestamp_missing_fields", []) or []) or "-"
    lines.append(f"  - timestamp_present_fields: {present_fields}")
    lines.append(f"  - timestamp_missing_fields: {missing_fields}")
    if ts_diag.get("human_utc") or ts_diag.get("rfc_utc") or ts_diag.get("iso_utc") or ts_diag.get("unix_utc"):
        lines.append(f"  - timestamp_human_as_utc: {ts_diag.get('human_utc', '-')}")
        lines.append(f"  - timestamp_rfc_as_utc: {ts_diag.get('rfc_utc', '-')}")
        lines.append(f"  - timestamp_iso_as_utc: {ts_diag.get('iso_utc', '-')}")
        lines.append(f"  - timestamp_unix_as_utc: {ts_diag.get('unix_utc', '-')}")
    for note in ts_diag.get("notes", []) or []:
        lines.append(f"  - timestamp_note: {note}")
    if fr.meta_35_extras:
        lines.append("  - extras:")
        for k, v in fr.meta_35_extras.items():
            lines.append(f"    * {k}: {v}")
    lines.append("")
    lines.append(divider)
    lines.append("🧠 INSIGHTS")
    lines.append(divider)
    for key, val in fr.insights.items():
        lines.append(f"  - {key}: {val}")
    lines.append("")
    lines.append(divider)
    lines.append("🌱 PROMPT STEMS #1-#35")
    lines.append(divider)
    for idx, res in fr.prompt_stem_results:
        if res == "OK":
            tag = "✅"
        elif res == "MISMATCH":
            tag = "❌"
        else:
            tag = "⚠️"
        lines.append(f"  #{idx:02d}: {res} {tag}")
    if fr.prompt_35_mismatch_text and any(res == "MISMATCH" for _, res in fr.prompt_stem_results):
        lines.append("")
        lines.append("⚠️ Mismatched prompt text:")
        lines.append(f"  {fr.prompt_35_mismatch_text}")
    lines.append("")
    lines.append(divider)
    lines.append("🧪 RESPONSE PROOFS (ALL 35 OR AVAILABLE)")
    lines.append(divider)
    for rp in fr.response_proofs:
        lines.append(sub)
        lines.append(
            f"#{rp.index:02d} [{rp.rtype}]: {rp.words} words, {rp.chars} chars, {rp.sentences} sentences, {rp.paragraphs} paragraphs"
        )
        lines.append(
            f"    bullets: {rp.bullets} | numbered: {rp.numbered} | quotes: {rp.quotes} | links: {rp.links} | years: {rp.years} | code blocks: {rp.code_blocks}"
        )
        heads = ", ".join(rp.headings) if rp.headings else "-"
        lines.append(f"    headings: {heads}")
        if rp.protocol_checks:
            if rp.protocol_missing:
                lines.append(
                    f"    protocol: {len(rp.protocol_missing)}/{rp.protocol_checks} missing ({', '.join(rp.protocol_missing)})"
                )
            else:
                lines.append(f"    protocol: 0/{rp.protocol_checks} missing")
        if rp.index <= 33:
            if rp.input_text:
                lines.append("")
                lines.append("    👤 INPUT (user prompt):")
                lines.append("")
                input_lines = (rp.input_text or "").splitlines() or [""]
                for line in input_lines:
                    lines.append("      " + line)
                lines.append("")
            lines.append("    First 3 sentences:")
            lines.append("")
            if rp.first_3:
                for i_, s in enumerate(rp.first_3, 1):
                    lines.append(f"      ({i_}) {s}")
            else:
                lines.append("      -")
            lines.append("")
            lines.append("    Last 3 sentences:")
            lines.append("")
            if rp.last_3:
                for i_, s in enumerate(rp.last_3, 1):
                    lines.append(f"      ({i_}) {s}")
            else:
                lines.append("      -")
        elif rp.rtype == "outline":
            if rp.input_text:
                lines.append("")
                lines.append("    🧾 INPUT (#34 user prompt):")
                lines.append("")
                input_lines = (rp.input_text or "").splitlines() or [""]
                for line in input_lines:
                    lines.append("      " + line)
            lines.append("")
            lines.append("    🧩 Full outline (#34):")
            lines.append("")
            for line in (rp.proof_text or "").splitlines() or [""]:
                lines.append("      " + line)
        elif rp.rtype == "summary":
            lines.append("")
            lines.append("    🧾 Full #35 INPUT (user block):")
            lines.append("")
            u35 = fr.prompt_35_raw_block or ""
            for line in u35.splitlines() or [""]:
                lines.append("      " + line)
            lines.append("")
            lines.append("    🧾 Full #35 OUTPUT (assistant summary):")
            lines.append("")
            for line in (rp.proof_text or "").splitlines() or [""]:
                lines.append("      " + line)
        lines.append("")
    if fr.warnings:
        lines.append(divider)
        lines.append("⚠️ WARNINGS")
        lines.append(divider)
        for w in fr.warnings:
            lines.append(f"  - {w}")
        lines.append("")
    if fr.fail_reasons:
        lines.append(divider)
        lines.append("❌ FAIL REASONS")
        lines.append(divider)
        for r in fr.fail_reasons:
            lines.append(f"  - {r}")
        lines.append("")
    return lines


def format_protocol_report(fr: FileReport) -> str:
    divider = "=" * 70
    norm = fr.export_normalization or {}
    ts_diag = fr.timestamp_diagnostic or {}
    lines: List[str] = [
        divider,
        f"FILE: {fr.filename}",
        divider,
    ]
    lines.append(
        "Export normalization: "
        + ("applied" if norm.get("normalization_applied") else "not required")
    )
    lines.append(
        f"Raw blocks: USER {norm.get('raw_user_count', fr.user_count)} | "
        f"ASSISTANT {norm.get('raw_assistant_count', fr.assistant_count)} | "
        f"THOUGHTS {norm.get('raw_thoughts_count', 0)}"
    )
    if norm.get("ignored_alternative_branch_count"):
        lines.append(
            f"Inactive alternative branch blocks ignored: {norm.get('ignored_alternative_branch_count', 0)} "
            f"(USER {norm.get('ignored_alternative_branch_user_count', 0)} | "
            f"ASSISTANT {norm.get('ignored_alternative_branch_assistant_count', 0)} | "
            f"THOUGHTS {norm.get('ignored_alternative_branch_thoughts_count', 0)})"
        )
    lines.append(
        f"Normalized messages: USER {fr.user_count} | ASSISTANT {fr.assistant_count} | "
        f"assistant merges {norm.get('assistant_merge_count', 0)}"
    )
    lines.append(f"Prompt #35 timestamp status: {ts_diag.get('status', '-')}")
    lines.append(f"Prompt #35 timestamp convention: {ts_diag.get('timestamp_convention_status', '-')}")
    lines.append(f"Prompt #35 timestamp consistency: {ts_diag.get('timestamp_consistency_status', '-')}")
    lines.append(f"Prompt #35 current convention: {ts_diag.get('current_convention_status', '-')}")
    if ts_diag.get("notes"):
        for note in ts_diag.get("notes", []):
            lines.append(f"  - {note}")
    lines.append("")
    summary = fr.insights.get("protocol_summary", {})
    pass_rate = summary.get("pass_rate")
    pass_rate_txt = f"{pass_rate * 100:.1f}%" if isinstance(pass_rate, float) else "-"
    checks_total = summary.get("checks_total")
    missing_total = summary.get("missing_total")
    avg_score = summary.get("avg_score")
    lines.append(f"Protocol pass rate: {pass_rate_txt}")
    lines.append(
        f"Protocol missing checks: {missing_total if missing_total is not None else '-'} / "
        f"{checks_total if checks_total is not None else '-'}"
    )
    lines.append(f"Protocol avg score: {avg_score if avg_score is not None else '-'}")

    missing_by_prompt = fr.insights.get("protocol_missing_by_prompt", {})
    if missing_by_prompt:
        lines.append("")
        lines.append("Missing checks by prompt:")
        for key, missing in sorted(
            missing_by_prompt.items(),
            key=lambda item: int(item[0]) if str(item[0]).isdigit() else str(item[0]),
        ):
            if missing:
                label = f"{int(key):02d}" if str(key).isdigit() else str(key)
                lines.append(f"  #{label}: {', '.join(missing)}")

    lines.append("")
    lines.append("Per-response protocol checks:")
    any_checks = False
    for rp in fr.response_proofs:
        if rp.protocol_checks:
            any_checks = True
            if rp.protocol_missing:
                lines.append(
                    f"  #{rp.index:02d}: missing {len(rp.protocol_missing)}/{rp.protocol_checks} "
                    f"({', '.join(rp.protocol_missing)})"
                )
            else:
                lines.append(f"  #{rp.index:02d}: 0/{rp.protocol_checks} missing")
    if not any_checks:
        lines.append("  - No protocol checks applied.")

    lines.append("")
    return "\n".join(lines)


def _candidate_archive_roots(source_paths: Iterable[str | Path] = ()) -> Tuple[Path, ...]:
    roots: List[Path] = []

    def _add(candidate: Path, *, require_exists: bool = False) -> None:
        resolved = candidate.expanduser().resolve(strict=False)
        if require_exists and not resolved.exists():
            return
        if resolved not in roots:
            roots.append(resolved)

    # This stable user-level location remains valid in a frozen macOS app,
    # where __file__ points inside the application bundle.
    _add(DEFAULT_ARCHIVE_ROOT)

    # Preserve source-tree behavior without treating a nonexistent path inside
    # a PyInstaller bundle as the real archive.
    _add(SOURCE_ARCHIVE_ROOT, require_exists=True)

    # A selected transcript supplies the authoritative root when the project
    # has been relocated. Resolution also follows existing symlinks.
    for source_path in source_paths:
        if not source_path:
            continue
        resolved_source = Path(source_path).expanduser().resolve(strict=False)
        for candidate in (resolved_source, *resolved_source.parents):
            if candidate.name.casefold() == "gc text files":
                _add(candidate)
                break

    return tuple(roots)


def _report_source_paths(reports: Iterable[FileReport]) -> Tuple[str, ...]:
    return tuple(report.path for report in reports if report.path)


def ensure_dir(path: str, source_paths: Iterable[str | Path] = ()) -> None:
    validate_export_directory(path, source_paths)
    os.makedirs(path, exist_ok=True)


def validate_export_directory(
    path: str | Path,
    source_paths: Iterable[str | Path] = (),
) -> Path:
    destination = Path(path).expanduser().resolve(strict=False)
    for archive in _candidate_archive_roots(source_paths):
        if destination == archive or archive in destination.parents:
            raise ValueError(
                "Verifier reports must be exported outside GC TEXT FILES so archived transcripts remain read-only."
            )
    return destination


def _safe_path(path: Path, no_overwrite: bool = True) -> Path:
    if not no_overwrite or not path.exists():
        return path
    stem, suf = path.stem, path.suffix
    parent = path.parent
    n = 1
    while True:
        candidate = parent / f"{stem} ({n}){suf}"
        if not candidate.exists():
            return candidate
        n += 1


def write_per_file_json(reports: List[FileReport], out_dir: str, no_overwrite: bool = True) -> Dict[str, str]:
    ensure_dir(out_dir, _report_source_paths(reports))
    created: Dict[str, str] = {}
    for fr in reports:
        base = os.path.splitext(fr.filename)[0]
        jpath = _safe_path(Path(out_dir) / f"{base}__gc_verification.json", no_overwrite)
        with open(jpath, "w", encoding="utf-8") as jf:
            json.dump(asdict(fr), jf, ensure_ascii=False, indent=2)
        created[f"{fr.filename}::json"] = str(jpath)
    return created


def write_per_file_csv(reports: List[FileReport], out_dir: str, no_overwrite: bool = True) -> Dict[str, str]:
    ensure_dir(out_dir, _report_source_paths(reports))
    created: Dict[str, str] = {}
    for fr in reports:
        base = os.path.splitext(fr.filename)[0]
        cpath = _safe_path(Path(out_dir) / f"{base}__responses_parsed.csv", no_overwrite)
        with open(cpath, "w", newline="", encoding="utf-8") as cf:
            w = csv.writer(cf)
            w.writerow([
                "file", "response_index", "type", "words", "chars", "sentences", "paragraphs",
                "bullets", "numbered", "quotes", "links", "years", "code_blocks", "headings",
                "unique_words", "ttr", "avg_sentence_length", "readability", "protocol_score", "protocol_checks", "protocol_missing",
                "user_input", "proof_text",
                "first_3_1", "first_3_2", "first_3_3",
                "last_3_1", "last_3_2", "last_3_3",
                "ts_text_raw", "ts_rfc_raw", "ts_iso_raw",
                "timestamp_status", "timestamp_convention_status", "timestamp_consistency_status",
                "current_convention_status", "timestamp_iso_precision",
                "normalization_applied", "raw_user_count", "raw_assistant_count",
                "raw_thoughts_count", "assistant_merge_count", "normalized_user_count", "normalized_assistant_count",
                "metadata_profile", "custom_title", "ai_generated_title", "conversation_id",
                "conversation_id_status", "conversation_id_header_comparison", "topic_q1", "topic_q1_base",
                "topic_prompts_2_34", "prompt_1_contextualized",
            ])
            for rp in fr.response_proofs:
                f3 = (rp.first_3 + ["", "", ""])[:3]
                l3 = (rp.last_3 + ["", "", ""])[:3]
                heads = " | ".join(rp.headings)
                norm = fr.export_normalization or {}
                ts_diag = fr.timestamp_diagnostic or {}
                row = [
                    fr.filename,
                    rp.index,
                    rp.rtype,
                    rp.words,
                    rp.chars,
                    rp.sentences,
                    rp.paragraphs,
                    rp.bullets,
                    rp.numbered,
                    rp.quotes,
                    rp.links,
                    rp.years,
                    rp.code_blocks,
                    heads,
                    rp.unique_words,
                    rp.ttr,
                    rp.avg_sentence_length,
                    rp.readability if rp.readability is not None else "",
                    rp.protocol_score if rp.protocol_score is not None else "",
                    rp.protocol_checks,
                    " | ".join(rp.protocol_missing),
                    rp.input_text or "",
                    rp.proof_text or "",
                    f3[0], f3[1], f3[2],
                    l3[0], l3[1], l3[2],
                    fr.meta_35.get("ts_text") if rp.index == 35 else "",
                    fr.meta_35.get("ts_rfc") if rp.index == 35 else "",
                    fr.meta_35.get("ts_iso") if rp.index == 35 else "",
                    ts_diag.get("status", "") if rp.index == 35 else "",
                    ts_diag.get("timestamp_convention_status", "") if rp.index == 35 else "",
                    ts_diag.get("timestamp_consistency_status", "") if rp.index == 35 else "",
                    ts_diag.get("current_convention_status", "") if rp.index == 35 else "",
                    ts_diag.get("timestamp_iso_precision", "") if rp.index == 35 else "",
                    norm.get("normalization_applied", ""),
                    norm.get("raw_user_count", ""),
                    norm.get("raw_assistant_count", ""),
                    norm.get("raw_thoughts_count", ""),
                    norm.get("assistant_merge_count", ""),
                    fr.user_count,
                    fr.assistant_count,
                    fr.meta_35.get("metadata_profile") or "",
                    fr.meta_35.get("custom_title") or "",
                    fr.meta_35.get("ai_generated_title") or "",
                    fr.meta_35.get("conversation_id") or "",
                    fr.meta_35.get("conversation_id_status") or "",
                    fr.meta_35.get("conversation_id_header_comparison") or "",
                    fr.topic_q1 or "",
                    fr.topic_q1_base or "",
                    fr.topic_prompts_2_34 or "",
                    fr.prompt_1_contextualized,
                ]
                w.writerow(row)
        created[f"{fr.filename}::csv"] = str(cpath)
    return created


def write_summary_json(reports: List[FileReport], out_dir: str, no_overwrite: bool = True) -> str:
    ensure_dir(out_dir, _report_source_paths(reports))
    path = _safe_path(Path(out_dir) / "audit_summary.json", no_overwrite)
    with open(path, "w", encoding="utf-8") as jf:
        json.dump([asdict(r) for r in reports], jf, ensure_ascii=False, indent=2)
    return str(path)


def write_summary_csv(reports: List[FileReport], out_dir: str, no_overwrite: bool = True) -> str:
    ensure_dir(out_dir, _report_source_paths(reports))
    path = _safe_path(Path(out_dir) / "audit_summary.csv", no_overwrite)
    with open(path, "w", newline="", encoding="utf-8") as cf:
        w = csv.writer(cf)
        w.writerow([
            "file", "source_sha256", "pass", "user_count", "assistant_count", "is_35x35", "alternation_ok",
            "raw_user_count", "raw_assistant_count", "raw_thoughts_count", "assistant_merge_count",
            "normalization_applied", "timestamp_status", "timestamp_convention_status",
            "timestamp_consistency_status", "current_convention_status", "timestamp_iso_precision",
            "metadata_profile", "custom_title", "ai_generated_title", "conversation_id",
            "conversation_id_status", "conversation_id_header_comparison", "topic_q1", "topic_q1_base",
            "topic_prompts_2_34", "prompt_1_contextualized",
            "#35_present", "warnings_count", "fail_reasons_count",
        ])
        for r in reports:
            norm = r.export_normalization or {}
            ts_diag = r.timestamp_diagnostic or {}
            w.writerow([
                r.filename,
                r.source_sha256 or "",
                r.pass_status,
                r.user_count,
                r.assistant_count,
                r.is_35x35,
                r.alternation_ok,
                norm.get("raw_user_count", r.user_count),
                norm.get("raw_assistant_count", r.assistant_count),
                norm.get("raw_thoughts_count", 0),
                norm.get("assistant_merge_count", 0),
                norm.get("normalization_applied", False),
                ts_diag.get("status", ""),
                ts_diag.get("timestamp_convention_status", ""),
                ts_diag.get("timestamp_consistency_status", ""),
                ts_diag.get("current_convention_status", ""),
                ts_diag.get("timestamp_iso_precision", ""),
                r.meta_35.get("metadata_profile") if r.meta_35 else "",
                r.meta_35.get("custom_title") if r.meta_35 else "",
                r.meta_35.get("ai_generated_title") if r.meta_35 else "",
                r.meta_35.get("conversation_id") if r.meta_35 else "",
                r.meta_35.get("conversation_id_status") if r.meta_35 else "",
                r.meta_35.get("conversation_id_header_comparison") if r.meta_35 else "",
                r.topic_q1,
                r.topic_q1_base,
                r.topic_prompts_2_34,
                r.prompt_1_contextualized,
                r.prompt_35_present,
                len(r.warnings),
                len(r.fail_reasons),
            ])
    return str(path)


def _esc_html(s: Optional[Any]) -> str:
    s = "" if s is None else str(s)
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br/>")


def _export_html(reports: List[FileReport], path: str) -> None:
    scanned = len(reports)
    passed = sum(1 for r in reports if r.pass_status)
    failed = scanned - passed
    css = (
        "<style>body{font-family:sans-serif;line-height:1.45}"
        ".blk{border:1px solid #ddd;padding:8px 10px;border-radius:6px;background:#fafafa;white-space:pre-wrap}"
        ".met{font-size:.95em}table{border-collapse:collapse}th,td{border:1px solid #ddd;padding:4px 6px;vertical-align:top}"
        ".gray{color:#666}.num{white-space:pre-wrap}</style>"
    )
    parts = [
        css,
        "<h1>Grand Chronology Verifier - Audit Summary</h1>",
        f"<p>Scanned: {scanned} | PASS: {passed} | FAIL: {failed}</p>",
    ]
    for fr in reports:
        badge = "PASS" if fr.pass_status else "FAIL"
        norm = fr.export_normalization or {}
        ts_diag = fr.timestamp_diagnostic or {}
        parts.append(f"<hr><h2>{_esc_html(badge)} - {_esc_html(fr.filename)}</h2>")
        parts.append("<h3>Export Normalization</h3><ul>")
        parts.append(f"<li><b>Export normalization</b>: {'applied' if norm.get('normalization_applied') else 'not required'}</li>")
        parts.append(f"<li><b>Raw USER blocks</b>: {norm.get('raw_user_count', fr.user_count)}</li>")
        parts.append(f"<li><b>Raw ASSISTANT blocks</b>: {norm.get('raw_assistant_count', fr.assistant_count)}</li>")
        parts.append(f"<li><b>Raw THOUGHTS blocks ignored</b>: {norm.get('raw_thoughts_count', 0)}</li>")
        if norm.get("ignored_alternative_branch_count"):
            parts.append(f"<li><b>Inactive alternative branch blocks ignored</b>: {norm.get('ignored_alternative_branch_count', 0)}</li>")
            parts.append(
                "<li><b>Inactive alternative branch role blocks ignored</b>: "
                f"USER {norm.get('ignored_alternative_branch_user_count', 0)} | "
                f"ASSISTANT {norm.get('ignored_alternative_branch_assistant_count', 0)} | "
                f"THOUGHTS {norm.get('ignored_alternative_branch_thoughts_count', 0)}</li>"
            )
        parts.append(f"<li><b>Assistant block merges</b>: {norm.get('assistant_merge_count', 0)}</li>")
        parts.append(f"<li><b>Normalized USER messages</b>: {fr.user_count}</li>")
        parts.append(f"<li><b>Normalized ASSISTANT messages</b>: {fr.assistant_count}</li>")
        parts.append("</ul>")
        parts.append("<h3>#35 Metadata</h3><ul>")
        for k in _prompt_35_report_meta_keys(fr.meta_35 or {}):
            v = fr.meta_35.get(k) if fr.meta_35 else None
            parts.append(f"<li><b>{k}</b>: {_esc_html(v) if v else '-'} </li>")
        parts.append(f"<li><b>topic_q1</b>: {_esc_html(fr.topic_q1) if fr.topic_q1 else '-'} </li>")
        parts.append(f"<li><b>topic_q1_base</b>: {_esc_html(fr.topic_q1_base) if fr.topic_q1_base else '-'} </li>")
        parts.append(f"<li><b>topic_prompts_2_34</b>: {_esc_html(fr.topic_prompts_2_34) if fr.topic_prompts_2_34 else '-'} </li>")
        parts.append(f"<li><b>prompt_1_contextualized</b>: {'yes' if fr.prompt_1_contextualized else 'no'}</li>")
        parts.append(f"<li><b>timestamp_status</b>: {_esc_html(ts_diag.get('status', '-'))}</li>")
        parts.append(f"<li><b>timestamp_convention_status</b>: {_esc_html(ts_diag.get('timestamp_convention_status', '-'))}</li>")
        parts.append(f"<li><b>timestamp_consistency_status</b>: {_esc_html(ts_diag.get('timestamp_consistency_status', '-'))}</li>")
        parts.append(f"<li><b>current_convention_status</b>: {_esc_html(ts_diag.get('current_convention_status', '-'))}</li>")
        parts.append(f"<li><b>timestamp_iso_precision</b>: {_esc_html(ts_diag.get('timestamp_iso_precision', '-'))}</li>")
        for note in ts_diag.get("notes", []) or []:
            parts.append(f"<li><b>timestamp_note</b>: {_esc_html(note)}</li>")
        if fr.meta_35_extras:
            parts.append("<li><b>extras</b>:<ul>")
            for k, v in fr.meta_35_extras.items():
                parts.append(f"<li>{_esc_html(k)}: {_esc_html(v)}</li>")
            parts.append("</ul></li>")
        parts.append("</ul>")

        parts.append("<h3>Insights</h3><ul>")
        for k, v in fr.insights.items():
            parts.append(f"<li><b>{_esc_html(k)}</b>: {_esc_html(str(v))}</li>")
        parts.append("</ul>")

        parts.append("<h3>Prompt stems #1-#35</h3><table><tr><th>#</th><th>Status</th></tr>")
        for idx, res in fr.prompt_stem_results:
            parts.append(f"<tr><td>{idx}</td><td>{_esc_html(res)}</td></tr>")
        parts.append("</table>")

        parts.append("<h3>Responses</h3>")
        for rp in fr.response_proofs:
            parts.append(f"<h4>#{rp.index:02d} [{_esc_html(rp.rtype)}]</h4>")
            parts.append("<table><tr><th>Words</th><th>Sentences</th><th>Paragraphs</th><th>Bullets</th><th>Numbered</th><th>Quotes</th><th>Links</th><th>Years</th></tr>")
            parts.append(f"<tr><td>{rp.words}</td><td>{rp.sentences}</td><td>{rp.paragraphs}</td><td>{rp.bullets}</td><td>{rp.numbered}</td><td>{rp.quotes}</td><td>{rp.links}</td><td>{rp.years}</td></tr></table>")
            if rp.index <= 33:
                if rp.input_text:
                    parts.append("<b>Input (user prompt):</b>")
                    parts.append("<div class='blk'>" + _esc_html(rp.input_text or "") + "</div>")
                if rp.first_3:
                    parts.append("<b>First 3 sentences:</b>")
                    parts.append("<div class='blk num'>" + _esc_html("\n\n".join([f"{i+1}) {s}" for i, s in enumerate(rp.first_3)])) + "</div>")
                if rp.last_3:
                    parts.append("<b>Last 3 sentences:</b>")
                    parts.append("<div class='blk num'>" + _esc_html("\n\n".join([f"{i+1}) {s}" for i, s in enumerate(rp.last_3)])) + "</div>")
            elif rp.rtype == "outline":
                if rp.input_text:
                    parts.append("<b>Input (#34 user prompt):</b>")
                    parts.append("<div class='blk'>" + _esc_html(rp.input_text or "") + "</div>")
                parts.append("<b>Full outline (#34):</b>")
                parts.append("<div class='blk'>" + _esc_html(rp.proof_text or "") + "</div>")
            elif rp.rtype == "summary":
                parts.append("<b>Full #35 INPUT (user block):</b>")
                parts.append("<div class='blk'>" + _esc_html(fr.prompt_35_raw_block or "") + "</div>")
                parts.append("<b>Full #35 OUTPUT (assistant summary):</b>")
                parts.append("<div class='blk'>" + _esc_html(rp.proof_text or "") + "</div>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("<html><head><meta charset='utf-8'><title>GC Verifier</title></head><body>")
        f.write("\n".join(parts))
        f.write("</body></html>")


def _rl_sanitize(text: str) -> str:
    if not text:
        return ""
    s = str(text).replace("\r\n", "\n").replace("\r", "\n")
    s = re.sub(r"(?i)<br\s*/?>", "\n", s)
    s = re.sub(r"&(?!#?\w+;)", "&amp;", s)
    s = s.replace("<", "&lt;").replace(">", "&gt;")
    return s


def _choose_readable_font() -> str:
    candidates = [
        ("NotoSans", [
            "NotoSans-Regular.ttf",
            os.path.join(os.path.dirname(__file__), "fonts", "NotoSans-Regular.ttf"),
            "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
            "/System/Library/Fonts/Supplemental/NotoSans-Regular.ttf",
            "/Library/Fonts/NotoSans-Regular.ttf",
        ]),
        ("DejaVuSans", [
            "DejaVuSans.ttf",
            os.path.join(os.path.dirname(__file__), "fonts", "DejaVuSans.ttf"),
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/Library/Fonts/DejaVuSans.ttf",
        ]),
    ]
    for name, paths in candidates:
        for p in paths:
            if os.path.exists(p):
                try:
                    pdfmetrics.registerFont(TTFont(name, p))
                    return name
                except Exception:
                    pass
    return "Helvetica"


def _export_pdf(reports: List[FileReport], path: str) -> None:
    base_font = _choose_readable_font()
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="Body", fontName=base_font, fontSize=10.5, leading=13, splitLongWords=1))
    styles.add(ParagraphStyle(name="Small", fontName=base_font, fontSize=9.5, leading=12, splitLongWords=1))
    styles.add(ParagraphStyle(name="Block", fontName=base_font, fontSize=10.5, leading=13, splitLongWords=1))
    styles.add(ParagraphStyle(name="H4", parent=styles["Heading4"], fontName=base_font, spaceBefore=6, spaceAfter=4))

    doc = SimpleDocTemplate(path, pagesize=LETTER, leftMargin=36, rightMargin=36, topMargin=40, bottomMargin=44)
    flow: List[Any] = []
    scanned = len(reports)
    passed = sum(1 for r in reports if r.pass_status)
    failed = scanned - passed
    flow.append(Paragraph("<b>Grand Chronology Verifier - Audit Summary</b>", styles["Title"]))
    flow.append(Paragraph(f"Scanned: {scanned}  PASS: {passed}  FAIL: {failed}", styles["Body"]))
    flow.append(Spacer(1, 10))
    for idx, fr in enumerate(reports, 1):
        badge = "PASS" if fr.pass_status else "FAIL"
        norm = fr.export_normalization or {}
        ts_diag = fr.timestamp_diagnostic or {}
        flow.append(Paragraph(f"<b>{badge} - {fr.filename}</b>", styles["Heading2"]))
        parts = []
        if fr.is_35x35:
            parts.append("35x35")
        if fr.alternation_ok:
            parts.append("alternation")
        if fr.prompt_35_present:
            parts.append("#35")
        if parts:
            flow.append(Paragraph("; ".join(parts), styles["Small"]))
        flow.append(Spacer(1, 6))
        norm_rows = [
            ["Field", "Value"],
            ["Export normalization", "applied" if norm.get("normalization_applied") else "not required"],
            ["Raw USER blocks", str(norm.get("raw_user_count", fr.user_count))],
            ["Raw ASSISTANT blocks", str(norm.get("raw_assistant_count", fr.assistant_count))],
            ["Raw THOUGHTS blocks ignored", str(norm.get("raw_thoughts_count", 0))],
            ["Inactive alternative branch blocks ignored", str(norm.get("ignored_alternative_branch_count", 0))],
            [
                "Inactive alternative branch role blocks ignored",
                (
                    f"USER {norm.get('ignored_alternative_branch_user_count', 0)} | "
                    f"ASSISTANT {norm.get('ignored_alternative_branch_assistant_count', 0)} | "
                    f"THOUGHTS {norm.get('ignored_alternative_branch_thoughts_count', 0)}"
                ),
            ],
            ["Assistant block merges", str(norm.get("assistant_merge_count", 0))],
            ["Normalized USER messages", str(fr.user_count)],
            ["Normalized ASSISTANT messages", str(fr.assistant_count)],
        ]
        norm_table = RLTable(norm_rows, hAlign="LEFT", colWidths=[170, 350])
        norm_table.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.25, colors.grey),
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("FONTSIZE", (0, 0), (-1, -1), 9.5),
        ]))
        flow.append(Paragraph("<b>Export Normalization</b>", styles["Heading3"]))
        flow.append(norm_table)
        flow.append(Spacer(1, 8))
        meta_rows = [["Field", "Value"]]
        for k in _prompt_35_report_meta_keys(fr.meta_35 or {}):
            v = fr.meta_35.get(k) if fr.meta_35 else None
            meta_rows.append([k, v or "-"])
        meta_rows.append(["topic_q1", fr.topic_q1 or "-"])
        meta_rows.append(["topic_q1_base", fr.topic_q1_base or "-"])
        meta_rows.append(["topic_prompts_2_34", fr.topic_prompts_2_34 or "-"])
        meta_rows.append(["prompt_1_contextualized", "yes" if fr.prompt_1_contextualized else "no"])
        meta_rows.append(["timestamp_status", ts_diag.get("status", "-")])
        meta_rows.append(["timestamp_convention_status", ts_diag.get("timestamp_convention_status", "-")])
        meta_rows.append(["timestamp_consistency_status", ts_diag.get("timestamp_consistency_status", "-")])
        meta_rows.append(["current_convention_status", ts_diag.get("current_convention_status", "-")])
        meta_rows.append(["timestamp_iso_precision", ts_diag.get("timestamp_iso_precision", "-")])
        for note in ts_diag.get("notes", []) or []:
            meta_rows.append(["timestamp_note", note])
        if fr.meta_35_extras:
            for k, v in fr.meta_35_extras.items():
                meta_rows.append([f"extra:{k}", v])
        t = RLTable(meta_rows, hAlign="LEFT", colWidths=[120, 400])
        t.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.25, colors.grey),
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("FONTSIZE", (0, 0), (-1, -1), 9.5),
        ]))
        flow.append(Paragraph("<b>#35 Metadata</b>", styles["Heading3"]))
        flow.append(t)
        flow.append(Spacer(1, 8))
        flow.append(Paragraph("<b>Insights</b>", styles["Heading3"]))
        for k, v in fr.insights.items():
            flow.append(Paragraph(f"{k}: {v}", styles["Small"]))
        flow.append(Spacer(1, 6))
        flow.append(Paragraph("<b>Responses</b>", styles["Heading3"]))
        for rp in fr.response_proofs:
            if rp.index in (34, 35):
                flow.append(PageBreak())
            flow.append(Paragraph(f"#{rp.index:02d} [{rp.rtype}]", styles["H4"]))
            header = ["Words", "Sentences", "Paragraphs", "Bullets", "Numbered", "Quotes", "Links", "Years"]
            vals = [rp.words, rp.sentences, rp.paragraphs, rp.bullets, rp.numbered, rp.quotes, rp.links, rp.years]
            tmeta = RLTable([header, vals], hAlign="LEFT", colWidths=[60, 60, 70, 60, 70, 60, 60, 60])
            tmeta.setStyle(TableStyle([
                ("GRID", (0, 0), (-1, -1), 0.25, colors.lightgrey),
                ("BACKGROUND", (0, 0), (-1, 0), colors.whitesmoke),
                ("FONTSIZE", (0, 0), (-1, -1), 9.5),
            ]))
            flow.append(tmeta)
            flow.append(Spacer(1, 4))
            if rp.index <= 33:
                if rp.input_text:
                    flow.append(Paragraph("Input (user prompt):", styles["Small"]))
                    flow.append(XPreformatted(_rl_sanitize(rp.input_text or ""), styles["Block"]))
                    flow.append(Spacer(1, 2))
                flow.append(Paragraph("First 3 sentences:", styles["Small"]))
                if rp.first_3:
                    for i, s in enumerate(rp.first_3, 1):
                        flow.append(XPreformatted(f"{i}) {_rl_sanitize(s)}", styles["Block"]))
                else:
                    flow.append(Paragraph("-", styles["Small"]))
                flow.append(Spacer(1, 2))
                flow.append(Paragraph("Last 3 sentences:", styles["Small"]))
                if rp.last_3:
                    for i, s in enumerate(rp.last_3, 1):
                        flow.append(XPreformatted(f"{i}) {_rl_sanitize(s)}", styles["Block"]))
                else:
                    flow.append(Paragraph("-", styles["Small"]))
            elif rp.rtype == "outline":
                if rp.input_text:
                    flow.append(Paragraph("Input (#34 user prompt):", styles["Small"]))
                    flow.append(XPreformatted(_rl_sanitize(rp.input_text or ""), styles["Block"]))
                    flow.append(Spacer(1, 2))
                flow.append(Paragraph("Full outline (#34):", styles["Small"]))
                flow.append(XPreformatted(_rl_sanitize(rp.proof_text or ""), styles["Block"]))
            elif rp.rtype == "summary":
                flow.append(Paragraph("Full #35 INPUT (user block):", styles["Small"]))
                flow.append(XPreformatted(_rl_sanitize(fr.prompt_35_raw_block or ""), styles["Block"]))
                flow.append(Spacer(1, 2))
                flow.append(Paragraph("Full #35 OUTPUT (assistant summary):", styles["Small"]))
                flow.append(XPreformatted(_rl_sanitize(rp.proof_text or ""), styles["Block"]))
            flow.append(Spacer(1, 8))
        if idx < len(reports):
            flow.append(PageBreak())
    doc.build(flow)


def export_selected_artifacts(reports: List[FileReport], out_dir: str, kinds: set[str], no_overwrite: bool = True) -> Dict[str, Any]:
    ensure_dir(out_dir, _report_source_paths(reports))
    created: Dict[str, Any] = {}
    if "summary_json" in kinds:
        created["summary_json"] = write_summary_json(reports, out_dir, no_overwrite)
    if "summary_csv" in kinds:
        created["summary_csv"] = write_summary_csv(reports, out_dir, no_overwrite)

    html_written = False
    if "summary_pdf" in kinds:
        if HAVE_RL:
            try:
                pdf_path = _safe_path(Path(out_dir) / "audit_summary.pdf", no_overwrite)
                _export_pdf(reports, str(pdf_path))
                created["summary_pdf"] = str(pdf_path)
            except Exception as e:
                html_path = _safe_path(Path(out_dir) / "audit_summary.html", no_overwrite)
                _export_html(reports, str(html_path))
                created["summary_html"] = str(html_path)
                created["summary_pdf_error"] = f"PDF export failed: {e}"
                html_written = True
        else:
            html_path = _safe_path(Path(out_dir) / "audit_summary.html", no_overwrite)
            _export_html(reports, str(html_path))
            created["summary_html"] = str(html_path)
            created["summary_pdf_error"] = "PDF export failed: reportlab not available"
            html_written = True

    if "summary_html" in kinds and not html_written:
        html_path = _safe_path(Path(out_dir) / "audit_summary.html", no_overwrite)
        _export_html(reports, str(html_path))
        created["summary_html"] = str(html_path)

    if "file_json" in kinds:
        created.update(write_per_file_json(reports, out_dir, no_overwrite))
    if "file_csv" in kinds:
        created.update(write_per_file_csv(reports, out_dir, no_overwrite))

    return created


def _human_label(key: str) -> str:
    return {
        "summary_pdf": "Summary PDF",
        "summary_html": "Summary HTML",
        "summary_json": "Summary JSON",
        "summary_csv": "Summary CSV",
        "file_csv": "Per-file CSV",
        "file_json": "Per-file JSON",
        "summary_pdf_error": "PDF Error",
    }.get(key, key)


def _flatten_created(created: Dict[str, Any]) -> List[Tuple[str, str]]:
    rows: List[Tuple[str, str]] = []
    for k, v in created.items():
        if isinstance(v, dict):
            for _, path in v.items():
                rows.append((_human_label(k), str(path)))
        elif v:
            rows.append((_human_label(k), str(v)))
    return rows


def pick_files_native(parent: Optional[Any] = None) -> List[str]:
    if tk is None or filedialog is None:
        return []
    files = filedialog.askopenfilenames(
        parent=parent,
        title="Select Grand Chronology markdown files",
        filetypes=[("Markdown", "*.md *.markdown"), ("All files", "*.*")],
    )
    return list(files)


def pick_folder_native(parent: Optional[Any] = None, initialdir: Optional[str] = None) -> Optional[str]:
    if tk is None or filedialog is None:
        return None
    kwargs: Dict[str, Any] = {"parent": parent, "title": "Select export folder", "mustexist": False}
    if initialdir:
        kwargs["initialdir"] = initialdir
    folder = filedialog.askdirectory(**kwargs)
    return folder or None


def normalize_paths(raw_paths: List[str]) -> Tuple[List[str], List[str]]:
    good: List[str] = []
    bad: List[str] = []
    seen: set[str] = set()
    for raw in raw_paths:
        p = raw.strip().strip("\"'")
        if not p:
            continue
        path = Path(p).expanduser()
        if not path.is_absolute():
            path = Path.cwd() / path
        try:
            path = path.resolve()
        except Exception:
            path = path
        if path.suffix.lower() not in ALLOWED_SUFFIXES or not path.exists() or not path.is_file():
            bad.append(str(path))
            continue
        if str(path) in seen:
            continue
        seen.add(str(path))
        good.append(str(path))
    return good, bad


def display_name_for_path(path: str) -> str:
    p = Path(path)
    parent = p.parent.name
    if parent:
        return f"{p.name} ({parent})"
    return p.name


class VerifierApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title(f"{APP_NAME} v{APP_VERSION}")
        self.geometry("1200x760")
        self.minsize(980, 640)

        self.selected_paths: List[str] = []
        self.reports: List[FileReport] = []
        self.log_lines: List[str] = []
        self.report_by_file: Dict[str, str] = {}
        self.report_all_text = ""
        self.protocol_by_file: Dict[str, str] = {}
        self.protocol_all_text = ""
        self.report_search_index: Optional[str] = None
        self.last_export_dir: Optional[str] = None

        self.include_run_log_var = tk.BooleanVar(value=True)
        self.export_vars: Dict[str, tk.BooleanVar] = {
            "summary_json": tk.BooleanVar(value=True),
            "summary_csv": tk.BooleanVar(value=True),
            "summary_html": tk.BooleanVar(value=True),
            "summary_pdf": tk.BooleanVar(value=True),
            "file_json": tk.BooleanVar(value=True),
            "file_csv": tk.BooleanVar(value=True),
        }

        self._build_ui()

    def _build_ui(self) -> None:
        style = ttk.Style(self)
        style.configure("Primary.TButton", font=("TkDefaultFont", 10, "bold"))

        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)

        top = ttk.Frame(self, padding=10)
        top.grid(row=0, column=0, sticky="nsew")
        top.columnconfigure(1, weight=1)

        self.file_list_label_var = tk.StringVar(value="Selected files (0)")
        ttk.Label(top, textvariable=self.file_list_label_var, font=("TkDefaultFont", 10, "bold")).grid(row=0, column=0, sticky="w")

        list_frame = ttk.Frame(top)
        list_frame.grid(row=1, column=0, columnspan=2, sticky="nsew", pady=(4, 4))
        list_frame.columnconfigure(0, weight=1)

        self.file_list = tk.Listbox(list_frame, height=3, selectmode=tk.EXTENDED)
        self.file_list.grid(row=0, column=0, sticky="nsew")
        list_scroll = ttk.Scrollbar(list_frame, orient="vertical", command=self.file_list.yview)
        list_scroll.grid(row=0, column=1, sticky="ns")
        self.file_list.configure(yscrollcommand=list_scroll.set)
        self.file_list.bind("<<ListboxSelect>>", self._on_file_list_select)

        path_frame = ttk.Frame(top)
        path_frame.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(0, 4))
        path_frame.columnconfigure(1, weight=1)
        ttk.Label(path_frame, text="Full path:").grid(row=0, column=0, sticky="w")
        self.selected_path_var = tk.StringVar(value="")
        self.selected_path_entry = ttk.Entry(path_frame, textvariable=self.selected_path_var, state="readonly")
        self.selected_path_entry.grid(row=0, column=1, sticky="ew", padx=(6, 0))

        btns = ttk.Frame(top)
        btns.grid(row=3, column=0, columnspan=2, sticky="w")
        ttk.Button(btns, text="Add files", command=self.add_files).grid(row=0, column=0, padx=(0, 6))
        ttk.Button(btns, text="Remove selected", command=self.remove_selected).grid(row=0, column=1, padx=(0, 6))
        ttk.Button(btns, text="Clear", command=self.clear_files).grid(row=0, column=2, padx=(0, 6))
        self.run_btn = ttk.Button(btns, text="Run", command=self.run_verification, style="Primary.TButton")
        self.run_btn.grid(row=0, column=3)

        self.status_var = tk.StringVar(value="No files selected.")
        ttk.Label(top, textvariable=self.status_var, foreground="#64748b").grid(row=4, column=0, columnspan=2, sticky="w")

        self.notebook = ttk.Notebook(self)
        self.notebook.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 10))

        self._build_overview_tab()
        self._build_report_tab()
        self._build_protocol_tab()
        self._build_insights_tab()
        self._build_exports_tab()

    def _build_overview_tab(self) -> None:
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Overview")

        tab.columnconfigure(0, weight=1)
        tab.rowconfigure(0, weight=1)

        columns = ("file", "status", "users", "assistants", "raw", "merges", "35x35", "alt", "p35", "timestamp", "fails")
        self.overview = ttk.Treeview(tab, columns=columns, show="headings", height=8)
        for col, label, width, anchor, stretch in [
            ("file", "File", 360, "w", True),
            ("status", "Status", 80, "center", False),
            ("users", "Norm Users", 80, "e", False),
            ("assistants", "Norm Assistants", 105, "e", False),
            ("raw", "Raw U/A/T", 95, "center", False),
            ("merges", "Merges", 70, "e", False),
            ("35x35", "35x35", 60, "center", False),
            ("alt", "Alt", 60, "center", False),
            ("p35", "#35", 60, "center", False),
            ("timestamp", "Timestamp", 190, "w", False),
            ("fails", "Fails", 260, "w", True),
        ]:
            self.overview.heading(col, text=label)
            self.overview.column(col, width=width, anchor=anchor, stretch=stretch)
        self.overview.grid(row=0, column=0, sticky="nsew")
        ov_scroll = ttk.Scrollbar(tab, orient="vertical", command=self.overview.yview)
        ov_scroll.grid(row=0, column=1, sticky="ns")
        self.overview.configure(yscrollcommand=ov_scroll.set)
        self.overview.tag_configure("pass", foreground="#0a7a0a")
        self.overview.tag_configure("fail", foreground="#a11212")

        bottom = ttk.Frame(tab, padding=(0, 8, 0, 0))
        bottom.grid(row=1, column=0, columnspan=2, sticky="ew")
        bottom.columnconfigure(1, weight=1)
        self.summary_var = tk.StringVar(value="Scanned: 0 | PASS: 0 | FAIL: 0")
        ttk.Label(bottom, textvariable=self.summary_var).grid(row=0, column=0, sticky="w")
        self.progress = ttk.Progressbar(bottom, mode="determinate", length=260)
        self.progress.grid(row=0, column=1, sticky="e")

    def _build_report_tab(self) -> None:
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Report")
        tab.columnconfigure(0, weight=1)
        tab.rowconfigure(1, weight=1)

        top = ttk.Frame(tab, padding=(0, 6, 0, 6))
        top.grid(row=0, column=0, sticky="ew")
        top.columnconfigure(1, weight=1)

        ttk.Label(top, text="Report for:").grid(row=0, column=0, sticky="w")
        self.report_file_var = tk.StringVar(value="All files")
        self.report_combo = ttk.Combobox(top, textvariable=self.report_file_var, state="readonly")
        self.report_combo.grid(row=0, column=1, sticky="ew", padx=(6, 12))
        self.report_combo.bind("<<ComboboxSelected>>", self._on_report_select)

        ttk.Label(top, text="Find:").grid(row=0, column=2, sticky="e")
        self.report_search_var = tk.StringVar(value="")
        self.report_search_entry = ttk.Entry(top, textvariable=self.report_search_var, width=24)
        self.report_search_entry.grid(row=0, column=3, sticky="e", padx=(6, 6))
        self.report_search_entry.bind("<Return>", self._find_next_report)
        ttk.Button(top, text="Find next", command=self._find_next_report).grid(row=0, column=4, padx=(0, 6))
        ttk.Button(top, text="Clear", command=self._clear_report_search).grid(row=0, column=5)

        self.report_text = scrolledtext.ScrolledText(tab, wrap="word", state="disabled", font=("TkFixedFont", 11))
        self.report_text.grid(row=1, column=0, sticky="nsew")

    def _build_protocol_tab(self) -> None:
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Protocol")
        tab.columnconfigure(0, weight=1)
        tab.rowconfigure(1, weight=1)

        top = ttk.Frame(tab, padding=(0, 6, 0, 6))
        top.grid(row=0, column=0, sticky="ew")
        top.columnconfigure(1, weight=1)

        ttk.Label(top, text="Protocol for:").grid(row=0, column=0, sticky="w")
        self.protocol_file_var = tk.StringVar(value="All files")
        self.protocol_combo = ttk.Combobox(top, textvariable=self.protocol_file_var, state="readonly")
        self.protocol_combo.grid(row=0, column=1, sticky="ew", padx=(6, 0))
        self.protocol_combo.bind("<<ComboboxSelected>>", self._on_protocol_select)

        self.protocol_text = scrolledtext.ScrolledText(tab, wrap="word", state="disabled", font=("TkFixedFont", 11))
        self.protocol_text.grid(row=1, column=0, sticky="nsew")

    def _build_insights_tab(self) -> None:
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Insights")
        tab.columnconfigure(0, weight=1)
        tab.rowconfigure(2, weight=1)

        top = ttk.Frame(tab, padding=(0, 6, 0, 6))
        top.grid(row=0, column=0, sticky="ew")
        top.columnconfigure(1, weight=1)
        ttk.Label(top, text="File:").grid(row=0, column=0, sticky="w")
        self.insight_file_var = tk.StringVar(value="")
        self.insight_combo = ttk.Combobox(top, textvariable=self.insight_file_var, state="normal")
        self.insight_combo.grid(row=0, column=1, sticky="ew")
        self.insight_combo.bind("<<ComboboxSelected>>", self._on_insight_select)
        self.insight_combo.bind("<KeyRelease>", self._on_insight_typed)
        self.insight_all_names: List[str] = []

        summary = ttk.LabelFrame(tab, text="Top metrics", padding=6)
        summary.grid(row=1, column=0, sticky="ew", padx=6, pady=(0, 6))
        summary.columnconfigure(0, weight=1)
        self.insight_summary_text = tk.Text(summary, height=6, wrap="word", state="disabled", font=("TkFixedFont", 10))
        self.insight_summary_text.grid(row=0, column=0, sticky="ew")

        self.insight_text = scrolledtext.ScrolledText(tab, wrap="word", state="disabled", font=("TkFixedFont", 11))
        self.insight_text.grid(row=2, column=0, sticky="nsew")

    def _build_exports_tab(self) -> None:
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Exports")
        tab.columnconfigure(0, weight=1)
        tab.rowconfigure(3, weight=1)

        opts_row = ttk.Frame(tab)
        opts_row.grid(row=0, column=0, sticky="ew", padx=6, pady=(6, 4))
        opts_row.columnconfigure(0, weight=1)
        opts_row.columnconfigure(1, weight=1)

        summary_opts = ttk.LabelFrame(opts_row, text="Summary exports", padding=10)
        summary_opts.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        for i, (key, label) in enumerate([
            ("summary_json", "Summary JSON"),
            ("summary_csv", "Summary CSV"),
            ("summary_html", "Summary HTML"),
            ("summary_pdf", "Summary PDF"),
        ]):
            ttk.Checkbutton(summary_opts, text=label, variable=self.export_vars[key]).grid(row=i, column=0, sticky="w", padx=6, pady=2)

        file_opts = ttk.LabelFrame(opts_row, text="Per-file exports", padding=10)
        file_opts.grid(row=0, column=1, sticky="nsew", padx=(6, 0))
        for i, (key, label) in enumerate([
            ("file_json", "Per-file JSON"),
            ("file_csv", "Per-file CSV"),
        ]):
            ttk.Checkbutton(file_opts, text=label, variable=self.export_vars[key]).grid(row=i, column=0, sticky="w", padx=6, pady=2)

        misc_opts = ttk.LabelFrame(tab, text="Other options", padding=10)
        misc_opts.grid(row=1, column=0, sticky="ew", padx=6, pady=(0, 4))
        ttk.Checkbutton(misc_opts, text="Include run log", variable=self.include_run_log_var).grid(row=0, column=0, sticky="w", padx=6, pady=2)

        self.export_btn = ttk.Button(tab, text="Export now", command=self.export_now, state="disabled")
        self.export_btn.grid(row=2, column=0, sticky="w", padx=6, pady=(2, 6))

        self.export_text = scrolledtext.ScrolledText(tab, wrap="word", height=12, state="disabled")
        self.export_text.grid(row=3, column=0, sticky="nsew", padx=6, pady=(4, 6))

    def add_files(self) -> None:
        paths = pick_files_native(self)
        if not paths:
            return
        good, bad = normalize_paths(paths)
        if bad and messagebox:
            messagebox.showwarning("Invalid files", f"Ignored invalid paths: {len(bad)}")
        dupes: List[str] = []
        existing_names = {Path(p).name for p in self.selected_paths}
        for path in good:
            name = Path(path).name
            if name in existing_names:
                dupes.append(path)
                continue
            existing_names.add(name)
            if path not in self.selected_paths:
                self.selected_paths.append(path)
                self.file_list.insert(tk.END, display_name_for_path(path))
        if dupes and messagebox:
            messagebox.showwarning("Duplicate filenames", f"Ignored duplicate filenames: {len(dupes)}")
        self._refresh_status()

    def remove_selected(self) -> None:
        sel = list(self.file_list.curselection())
        if not sel:
            return
        for idx in reversed(sel):
            if idx < len(self.selected_paths):
                self.selected_paths.pop(idx)
            self.file_list.delete(idx)
        self._refresh_status()

    def clear_files(self) -> None:
        self.selected_paths = []
        self.file_list.delete(0, tk.END)
        self._refresh_status()

    def _on_file_list_select(self, _event: Any) -> None:
        sel = list(self.file_list.curselection())
        if not sel:
            self.selected_path_var.set("")
            return
        idx = sel[0]
        if idx < len(self.selected_paths):
            self.selected_path_var.set(self.selected_paths[idx])

    def _refresh_status(self) -> None:
        count = len(self.selected_paths)
        self.file_list_label_var.set(f"Selected files ({count})")
        if count:
            self.status_var.set(f"{count} file(s) selected.")
            self.run_btn.config(state="normal")
        else:
            self.status_var.set("No files selected.")
            self.run_btn.config(state="disabled")
            self.selected_path_var.set("")

    def run_verification(self) -> None:
        if not self.selected_paths:
            return
        self.run_btn.config(state="disabled")
        self.export_btn.config(state="disabled")
        self.overview.delete(*self.overview.get_children())
        self._set_report_text("")
        self._set_protocol_text("")
        self._set_insight_text("")
        self._set_insight_summary_text("")
        self.export_text.config(state="normal")
        self.export_text.delete("1.0", tk.END)
        self.export_text.config(state="disabled")
        self.report_by_file = {}
        self.report_all_text = ""
        self.protocol_by_file = {}
        self.protocol_all_text = ""
        self.report_file_var.set("All files")
        self.protocol_file_var.set("All files")

        total = len(self.selected_paths)
        self.progress.configure(maximum=total, value=0)
        self.summary_var.set(f"Scanned: 0 | PASS: 0 | FAIL: 0")
        self.reports = []
        self.log_lines = []

        for idx, path in enumerate(self.selected_paths, 1):
            self.status_var.set(f"Running: {os.path.basename(path)}")
            self.update_idletasks()
            fr = analyze_file(path)
            self.reports.append(fr)

            self._insert_overview_row(fr)
            lines = format_file_report(fr)
            self.log_lines.extend(lines)
            file_text = "\n".join(lines) + "\n"
            self.report_by_file[fr.filename] = file_text
            self.report_all_text += file_text
            if self.report_file_var.get() == "All files":
                self._append_report_text(file_text)
            protocol_text = format_protocol_report(fr)
            self.protocol_by_file[fr.filename] = protocol_text
            self.protocol_all_text += protocol_text

            self.progress.configure(value=idx)
            self.update_idletasks()

        passed = sum(1 for r in self.reports if r.pass_status)
        failed = total - passed
        self.summary_var.set(f"Scanned: {total} | PASS: {passed} | FAIL: {failed}")
        self.status_var.set("Run complete.")

        self._populate_insights()
        self._populate_report_selector()
        self._populate_protocol_selector()
        self.export_btn.config(state="normal")
        if self.selected_paths:
            self.run_btn.config(state="normal")

    def _insert_overview_row(self, fr: FileReport) -> None:
        tag = "pass" if fr.pass_status else "fail"
        norm = fr.export_normalization or {}
        ts_diag = fr.timestamp_diagnostic or {}
        raw_counts = (
            f"{norm.get('raw_user_count', fr.user_count)}/"
            f"{norm.get('raw_assistant_count', fr.assistant_count)}/"
            f"{norm.get('raw_thoughts_count', 0)}"
        )
        self.overview.insert(
            "",
            tk.END,
            values=(
                fr.filename,
                "PASS" if fr.pass_status else "FAIL",
                fr.user_count,
                fr.assistant_count,
                raw_counts,
                norm.get("assistant_merge_count", 0),
                "Y" if fr.is_35x35 else "N",
                "Y" if fr.alternation_ok else "N",
                "Y" if fr.prompt_35_present else "N",
                ts_diag.get("timestamp_convention_status", "-"),
                "; ".join(fr.fail_reasons) if fr.fail_reasons else "-",
            ),
            tags=(tag,),
        )

    def _set_report_text(self, text: str) -> None:
        self.report_text.config(state="normal")
        self.report_text.delete("1.0", tk.END)
        if text:
            self.report_text.insert(tk.END, text)
        self.report_text.tag_remove("search_match", "1.0", tk.END)
        self.report_text.config(state="disabled")
        self.report_search_index = None

    def _append_report_text(self, text: str) -> None:
        self.report_text.config(state="normal")
        self.report_text.insert(tk.END, text)
        self.report_text.see(tk.END)
        self.report_text.config(state="disabled")

    def _set_protocol_text(self, text: str) -> None:
        self.protocol_text.config(state="normal")
        self.protocol_text.delete("1.0", tk.END)
        if text:
            self.protocol_text.insert(tk.END, text)
        self.protocol_text.config(state="disabled")

    def _populate_insights(self) -> None:
        names = [r.filename for r in self.reports]
        self.insight_all_names = names
        self.insight_combo["values"] = names
        if names:
            self.insight_file_var.set(names[0])
            self._update_insights_text(self.reports[0])

    def _populate_report_selector(self) -> None:
        names = ["All files"] + [r.filename for r in self.reports]
        self.report_combo["values"] = names
        current = self.report_file_var.get()
        if current not in names:
            self.report_file_var.set("All files")
            current = "All files"
        if current == "All files":
            self._set_report_text(self.report_all_text)
        else:
            self._set_report_text(self.report_by_file.get(current, ""))

    def _populate_protocol_selector(self) -> None:
        names = ["All files"] + [r.filename for r in self.reports]
        self.protocol_combo["values"] = names
        current = self.protocol_file_var.get()
        if current not in names:
            self.protocol_file_var.set("All files")
            current = "All files"
        if current == "All files":
            self._set_protocol_text(self.protocol_all_text)
        else:
            self._set_protocol_text(self.protocol_by_file.get(current, ""))

    def _on_report_select(self, _event: Any) -> None:
        name = self.report_file_var.get()
        if name == "All files":
            self._set_report_text(self.report_all_text)
        else:
            self._set_report_text(self.report_by_file.get(name, ""))

    def _on_protocol_select(self, _event: Any) -> None:
        name = self.protocol_file_var.get()
        if name == "All files":
            self._set_protocol_text(self.protocol_all_text)
        else:
            self._set_protocol_text(self.protocol_by_file.get(name, ""))

    def _find_next_report(self, _event: Any = None) -> None:
        needle = self.report_search_var.get().strip()
        if not needle:
            return
        start = self.report_search_index or "1.0"
        pos = self.report_text.search(needle, start, stopindex=tk.END, nocase=True)
        if not pos:
            pos = self.report_text.search(needle, "1.0", stopindex=tk.END, nocase=True)
        if not pos:
            return
        end = f"{pos}+{len(needle)}c"
        self.report_text.config(state="normal")
        self.report_text.tag_remove("search_match", "1.0", tk.END)
        self.report_text.tag_add("search_match", pos, end)
        self.report_text.tag_config("search_match", background="#ffe58a")
        self.report_text.see(pos)
        self.report_text.config(state="disabled")
        self.report_search_index = end

    def _clear_report_search(self) -> None:
        self.report_search_var.set("")
        self.report_search_index = None
        self.report_text.config(state="normal")
        self.report_text.tag_remove("search_match", "1.0", tk.END)
        self.report_text.config(state="disabled")

    def _on_insight_select(self, _event: Any) -> None:
        name = self.insight_file_var.get()
        for r in self.reports:
            if r.filename == name:
                self._update_insights_text(r)
                break

    def _on_insight_typed(self, _event: Any) -> None:
        text = self.insight_file_var.get().strip().lower()
        if not text:
            self.insight_combo["values"] = self.insight_all_names
            return
        matches = [n for n in self.insight_all_names if text in n.lower()]
        self.insight_combo["values"] = matches
        if len(matches) == 1 and matches[0].lower() == text:
            self.insight_file_var.set(matches[0])
            self._on_insight_select(None)

    def _update_insights_text(self, fr: FileReport) -> None:
        summary = self._format_insights_summary(fr.insights)
        self._set_insight_summary_text(summary)
        payload = json.dumps(fr.insights, indent=2, ensure_ascii=False)
        self._set_insight_text(payload)

    def _format_insights_summary(self, insights: Dict[str, Any]) -> str:
        def fmt_num(val: Any) -> str:
            if isinstance(val, int):
                return str(val)
            if isinstance(val, float):
                return f"{val:.2f}"
            return "-"

        wc = insights.get("word_counts", {})
        sc = insights.get("sentence_counts", {})
        sl = insights.get("sentence_length", {})
        ld = insights.get("lexical_diversity", {})
        rd = insights.get("readability", {})
        st = insights.get("structure_totals", {})
        outline = insights.get("outline_structure", {})
        protocol = insights.get("protocol_summary", {})
        pass_rate = protocol.get("pass_rate")
        pass_rate_txt = f"{pass_rate * 100:.1f}%" if isinstance(pass_rate, float) else "-"
        lines = [
            f"- Word count mean/stdev/min/max: {fmt_num(wc.get('mean'))} / {fmt_num(wc.get('stdev'))} / {fmt_num(wc.get('min'))} / {fmt_num(wc.get('max'))}",
            f"- Sentence count mean/stdev/min/max: {fmt_num(sc.get('mean'))} / {fmt_num(sc.get('stdev'))} / {fmt_num(sc.get('min'))} / {fmt_num(sc.get('max'))}",
            f"- Avg sentence length mean/stdev: {fmt_num(sl.get('mean'))} / {fmt_num(sl.get('stdev'))}",
            f"- Lexical diversity mean/stdev: {fmt_num(ld.get('mean'))} / {fmt_num(ld.get('stdev'))}",
            f"- Readability mean/stdev: {fmt_num(rd.get('mean'))} / {fmt_num(rd.get('stdev'))}",
            f"- Protocol pass rate: {pass_rate_txt}",
            f"- Protocol missing checks: {fmt_num(protocol.get('missing_total'))} / {fmt_num(protocol.get('checks_total'))}",
            f"- Structure totals (bullets/numbered/quotes/links): {fmt_num(st.get('bullets'))} / {fmt_num(st.get('numbered'))} / {fmt_num(st.get('quotes'))} / {fmt_num(st.get('links'))}",
            f"- Outline ratio: {fmt_num(outline.get('outline_ratio'))}",
        ]
        return "\n".join(lines)

    def _set_insight_summary_text(self, text: str) -> None:
        self.insight_summary_text.config(state="normal")
        self.insight_summary_text.delete("1.0", tk.END)
        if text:
            self.insight_summary_text.insert(tk.END, text)
        self.insight_summary_text.config(state="disabled")

    def _set_insight_text(self, text: str) -> None:
        self.insight_text.config(state="normal")
        self.insight_text.delete("1.0", tk.END)
        if text:
            self.insight_text.insert(tk.END, text)
        self.insight_text.config(state="disabled")

    def export_now(self) -> None:
        if not self.reports:
            return
        kinds = {k for k, v in self.export_vars.items() if v.get()}
        if not kinds:
            if messagebox:
                messagebox.showwarning("No exports selected", "Select at least one export option.")
            return
        initial = self.last_export_dir
        folder = pick_folder_native(self, initialdir=initial)
        if not folder:
            return
        export_dir = folder
        self.last_export_dir = export_dir

        try:
            created = export_selected_artifacts(self.reports, export_dir, kinds)
        except Exception as e:
            if messagebox:
                messagebox.showerror("Export failed", str(e))
            return

        if self.include_run_log_var.get():
            try:
                validate_export_directory(export_dir, _report_source_paths(self.reports))
                log_path = _safe_path(Path(export_dir) / "run_log.txt", True)
                with open(log_path, "w", encoding="utf-8") as f:
                    f.write("\n".join(self.log_lines))
                created["run_log"] = str(log_path)
            except Exception as e:
                created["run_log_error"] = f"Run log export failed: {e}"

        self.export_text.config(state="normal")
        self.export_text.delete("1.0", tk.END)
        self.export_text.insert(tk.END, "Export complete. Files written:\n")
        for label, path in _flatten_created(created):
            self.export_text.insert(tk.END, f"  • {label}: {path}\n")
        self.export_text.config(state="disabled")
        if messagebox:
            messagebox.showinfo("Export complete", "Export finished successfully.")


def main() -> int:
    if tk is None or ttk is None:
        raise SystemExit("Tkinter is required to run this program.")
    app = VerifierApp()
    app.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
