#!/usr/bin/env python3
# gc_autorunner_core.py
# Grand Chronology Autorunner protocol helpers.

from __future__ import annotations

import re
import json
from dataclasses import asdict, dataclass, field, fields
from datetime import datetime, timezone
from pathlib import Path
from typing import Sequence

APP_PHASE = "Phase 8 production hardening and migration review"
DEFAULT_ASSISTANT_MODEL = "GPT-5.4 Thinking - Extended Thinking"
DEFAULT_TOGGLE = "OFF"
DEFAULT_STATE_PATH = Path.home() / ".grand_chronology_autorunner_state.json"
TOTAL_TOPICAL_PROMPTS = 34
TOTAL_PROMPTS = 35
SUMMARY_REQUEST_PHRASE = "Could you please provide a summary of this conversation?"
TIMESTAMP_ARCHIVAL_NOTE = "[TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE]"

ADVANCED_FIELDS: tuple[tuple[str, str], ...] = (
    ("adv_web_search", "WEB SEARCH"),
    ("adv_canvas", "CANVAS"),
    ("adv_chatgpt_voice", "CHATGPT VOICE"),
    ("adv_advanced_voice", "ADVANCED VOICE"),
    ("adv_connector_search", "CONNECTOR SEARCH"),
)

COMPLETION_CHECKLIST_ITEMS: tuple[tuple[str, str, str], ...] = (
    (
        "prompt_35_completed",
        "Prompt #35 completed in ChatGPT",
        "Copy Prompt #35, paste it into the normal Chrome ChatGPT session, and send it manually.",
    ),
    (
        "assistant_summary_received",
        "Assistant summary received",
        "Confirm that ChatGPT returned the requested conversation summary after Prompt #35.",
    ),
    (
        "markdown_exported",
        "Chat exported as Markdown",
        "Export the conversation as Markdown through the normal ChatGPT/Superpower ChatGPT export workflow.",
    ),
    (
        "filename_timestamped",
        "Markdown file renamed with timestamp-leading filename",
        "Use the Grand Chronology filename convention: YYYY-M-D H-M-S-Topic_With_Underscores.md.",
    ),
    (
        "transcript_moved",
        "Transcript moved to the correct GC TEXT FILES topic directory",
        "Place the exported Markdown transcript in the appropriate topic directory under GC TEXT FILES.",
    ),
    (
        "spreadsheet_updated",
        "Spreadsheet metadata updated",
        "Record title, date/time, ISO 8601 timestamp, AI-generated title, and filename in the corresponding spreadsheet.",
    ),
    (
        "verifier_run",
        "Verifier run against the exported transcript",
        'Run python3 "GC APPS/GC VERIFIER/gc_verify_v2.py" against the exported session as appropriate.',
    ),
    (
        "verifier_result_reviewed",
        "Verifier result reviewed and failures documented",
        "Confirm verifier results and document any structural failures before considering the session complete.",
    ),
)
COMPLETION_CHECKLIST_DEFAULTS: tuple[str, ...] = tuple(
    key for key, _label, _hint in COMPLETION_CHECKLIST_ITEMS
)
CHECKLIST_ITEM_LABELS: dict[str, str] = {
    key: label for key, label, _hint in COMPLETION_CHECKLIST_ITEMS
}
CHECKLIST_ITEM_HINTS: dict[str, str] = {
    key: hint for key, _label, hint in COMPLETION_CHECKLIST_ITEMS
}

# Fixed Grand Chronology template. Prompts 1-34 must match the canonical
# sequence exactly before substituting the topic for standalone lowercase x.
GC_QUESTIONS_BASE: tuple[str, ...] = (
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
)

WEEKDAYS_FULL = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
)
WEEKDAYS_RFC = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
MONTHS_FULL = (
    "",
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
)
MONTHS_RFC = (
    "",
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "May",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Oct",
    "Nov",
    "Dec",
)


@dataclass
class TimestampFormats:
    human_readable: str
    rfc_2822: str
    iso_8601: str
    timestamp_line: str


@dataclass
class ValidationResult:
    is_complete: bool
    missing_fields: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)

    def __bool__(self) -> bool:
        return self.is_complete


@dataclass
class SessionState:
    conversation_title: str = ""
    ai_generated_title: str = ""
    topic: str = ""
    assistant_name: str = "ChatGPT"
    assistant_model: str = DEFAULT_ASSISTANT_MODEL
    developer_name: str = "OpenAI"
    user_name: str = "John Blattner"
    language: str = "English (US)"
    base_style_tone: str = "DEFAULT"
    warm: str = "DEFAULT"
    enthusiastic: str = "DEFAULT"
    headers_lists: str = "DEFAULT"
    emoji: str = "DEFAULT"
    custom_instructions_mode: str = "NONE"
    custom_instructions_text: str = ""
    nickname_mode: str = "NONE"
    nickname_text: str = ""
    occupation_mode: str = "NONE"
    occupation_text: str = ""
    more_about_mode: str = "NONE"
    more_about_text: str = ""
    memory_saved: str = DEFAULT_TOGGLE
    memory_browser: str = DEFAULT_TOGGLE
    memory_chat: str = DEFAULT_TOGGLE
    record_history: str = DEFAULT_TOGGLE
    adv_web_search: str = DEFAULT_TOGGLE
    adv_canvas: str = DEFAULT_TOGGLE
    adv_chatgpt_voice: str = DEFAULT_TOGGLE
    adv_advanced_voice: str = DEFAULT_TOGGLE
    adv_connector_search: str = DEFAULT_TOGGLE
    include_numbering: bool = True
    asked: list[bool] = field(default_factory=lambda: [False] * TOTAL_PROMPTS)
    current_index: int = 0
    session_started_iso: str = ""
    complete_banner_dismissed: bool = False
    transcript_path: str = ""
    topic_directory: str = ""
    checklist: dict[str, bool] = field(
        default_factory=lambda: {key: False for key in COMPLETION_CHECKLIST_DEFAULTS}
    )

    def normalize(self) -> "SessionState":
        self.asked = normalize_bool_list(self.asked, TOTAL_PROMPTS)
        self.current_index = clamp_prompt_index(self.current_index)
        self.checklist = normalize_checklist(self.checklist)
        return self

    @classmethod
    def from_dict(cls, data: dict[str, object] | None) -> "SessionState":
        if not isinstance(data, dict):
            return cls()
        allowed_fields = {item.name for item in fields(cls)}
        kwargs = {key: value for key, value in data.items() if key in allowed_fields}
        return cls(**kwargs).normalize()

    def to_dict(self) -> dict[str, object]:
        self.normalize()
        return asdict(self)

    @classmethod
    def load(cls, path: Path | str = DEFAULT_STATE_PATH) -> "SessionState":
        return load_session_state(path)

    def save(self, path: Path | str = DEFAULT_STATE_PATH) -> None:
        save_session_state(self, path)


# Compatibility alias for logic adapted from GC RUNNER/gc_runner.py.
RunnerState = SessionState


def clamp_prompt_index(value: object) -> int:
    try:
        index = int(value)
    except (TypeError, ValueError):
        index = 0
    return max(0, min(TOTAL_PROMPTS - 1, index))


def normalize_bool_list(values: Sequence[object] | None, length: int) -> list[bool]:
    if not isinstance(values, Sequence) or isinstance(values, (str, bytes)):
        values = []
    normalized = [bool(value) for value in values]
    return (normalized + [False] * length)[:length]


def normalize_checklist(values: dict[str, bool] | None) -> dict[str, bool]:
    source = values if isinstance(values, dict) else {}
    return {key: bool(source.get(key, False)) for key in COMPLETION_CHECKLIST_DEFAULTS}


def normalize_checklist_key(value: str) -> str:
    cleaned = (value or "").strip().lower().replace("-", "_").replace(" ", "_")
    if cleaned.isdigit():
        index = int(cleaned)
        if 1 <= index <= len(COMPLETION_CHECKLIST_DEFAULTS):
            return COMPLETION_CHECKLIST_DEFAULTS[index - 1]
    if cleaned in CHECKLIST_ITEM_LABELS:
        return cleaned
    raise ValueError(
        "Unknown checklist item. Use one of: "
        + ", ".join(COMPLETION_CHECKLIST_DEFAULTS)
    )


def set_checklist_item(
    state: SessionState,
    item: str,
    value: bool = True,
) -> str:
    key = normalize_checklist_key(item)
    state.checklist = normalize_checklist(state.checklist)
    state.checklist[key] = bool(value)
    return key


def reset_completion_checklist(state: SessionState) -> SessionState:
    state.checklist = normalize_checklist({})
    return state.normalize()


def completed_checklist_count(state: SessionState) -> int:
    state.normalize()
    return sum(1 for key in COMPLETION_CHECKLIST_DEFAULTS if state.checklist.get(key, False))


def checklist_rows(state: SessionState) -> list[tuple[str, str, bool, str]]:
    state.normalize()
    return [
        (
            key,
            CHECKLIST_ITEM_LABELS[key],
            bool(state.checklist.get(key, False)),
            CHECKLIST_ITEM_HINTS[key],
        )
        for key in COMPLETION_CHECKLIST_DEFAULTS
    ]


def all_prompts_completed(state: SessionState) -> bool:
    state.normalize()
    return all(state.asked)


def load_session_state(path: Path | str = DEFAULT_STATE_PATH) -> SessionState:
    state_path = Path(path).expanduser()
    if not state_path.exists():
        return SessionState()
    try:
        data = json.loads(state_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return SessionState()
    return SessionState.from_dict(data)


def save_session_state(
    state: SessionState,
    path: Path | str = DEFAULT_STATE_PATH,
) -> None:
    state_path = Path(path).expanduser()
    state_path.parent.mkdir(parents=True, exist_ok=True)
    state_path.write_text(
        json.dumps(state.to_dict(), ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def reset_prompt_progress(state: SessionState) -> SessionState:
    state.asked = [False] * TOTAL_PROMPTS
    state.current_index = 0
    state.complete_banner_dismissed = False
    return state.normalize()


def reset_session_progress(state: SessionState) -> SessionState:
    reset_prompt_progress(state)
    state.checklist = normalize_checklist({})
    return state.normalize()


def move_to_prompt(state: SessionState, index: object) -> SessionState:
    state.current_index = clamp_prompt_index(index)
    return state.normalize()


def move_next(state: SessionState) -> SessionState:
    return move_to_prompt(state, state.current_index + 1)


def move_previous(state: SessionState) -> SessionState:
    return move_to_prompt(state, state.current_index - 1)


def mark_current_prompt_complete(state: SessionState) -> int:
    state.normalize()
    completed_index = state.current_index
    state.asked[completed_index] = True
    state.current_index = clamp_prompt_index(completed_index + 1)
    return completed_index


def completed_prompt_count(state: SessionState) -> int:
    state.normalize()
    return sum(1 for completed in state.asked if completed)


def to_upper_topic(topic: str) -> str:
    return (topic or "").strip().upper()


def replace_x_with_topic(text: str, topic: str) -> str:
    """Replace standalone lowercase x with topic without altering words such as index."""
    if not topic:
        return text
    return re.sub(r"\bx\b", lambda _match: topic, text)


def build_topical_prompts(topic: str) -> list[str]:
    return [replace_x_with_topic(prompt, topic or "x") for prompt in GC_QUESTIONS_BASE]


def ordinal_suffix(day: int) -> str:
    if 10 <= day % 100 <= 20:
        return "th"
    return {1: "st", 2: "nd", 3: "rd"}.get(day % 10, "th")


def ensure_utc(dt: datetime | None = None) -> datetime:
    if dt is None:
        return datetime.now(timezone.utc)
    if dt.tzinfo is None:
        return dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def format_utc_timestamp(dt: datetime | None = None) -> TimestampFormats:
    utc_dt = ensure_utc(dt)
    day = utc_dt.day
    human_readable = (
        f"{WEEKDAYS_FULL[utc_dt.weekday()]}, "
        f"{MONTHS_FULL[utc_dt.month]} {day}{ordinal_suffix(day)}, "
        f"{utc_dt.year:04d} at "
        f"{utc_dt.hour:02d}:{utc_dt.minute:02d}:{utc_dt.second:02d} UTC (+00:00)"
    )
    rfc_2822 = (
        f"{WEEKDAYS_RFC[utc_dt.weekday()]}, "
        f"{day:02d} {MONTHS_RFC[utc_dt.month]} {utc_dt.year:04d} "
        f"{utc_dt.hour:02d}:{utc_dt.minute:02d}:{utc_dt.second:02d} +0000"
    )
    iso_8601 = (
        f"{utc_dt.year:04d}-{utc_dt.month:02d}-{day:02d}T"
        f"{utc_dt.hour:02d}:{utc_dt.minute:02d}:{utc_dt.second:02d}."
        f"{utc_dt.microsecond:06d}Z"
    )
    timestamp_line = (
        f"TIMESTAMP: {human_readable} - RFC 2822: {rfc_2822} - "
        f"ISO 8601: {iso_8601} - {TIMESTAMP_ARCHIVAL_NOTE} - "
        f"{SUMMARY_REQUEST_PHRASE}"
    )
    return TimestampFormats(
        human_readable=human_readable,
        rfc_2822=rfc_2822,
        iso_8601=iso_8601,
        timestamp_line=timestamp_line,
    )


def normalize_option(value: str, default: str) -> str:
    cleaned = (value or "").strip()
    return cleaned.upper() if cleaned else default


def normalize_language(value: str, default: str = "ENGLISH (US)") -> str:
    cleaned = (value or "").strip()
    if not cleaned:
        return default
    upper = cleaned.upper()
    if upper == "AUTO-DETECT":
        return "AUTO-DETECT"
    if upper == "ENGLISH (US)":
        return "ENGLISH (US)"
    return default


def pick_single_line_value(mode: str, text: str) -> str:
    cleaned = (text or "").strip()
    if normalize_option(mode, "NONE") != "CUSTOM" or not cleaned:
        return "NONE"
    return cleaned


def pick_multi_line_value(mode: str, text: str) -> str:
    cleaned = (text or "").rstrip()
    if normalize_option(mode, "NONE") != "CUSTOM" or not cleaned:
        return "NONE"
    return cleaned


def format_multiline_field(label: str, value: str) -> list[str]:
    if not value:
        return [f"{label}: NONE"]
    lines = value.splitlines()
    out = [f"{label}: {lines[0]}"]
    out.extend(lines[1:])
    return out


def build_prompt35_block(
    state: SessionState,
    timestamp: datetime | TimestampFormats | None = None,
) -> str:
    state.normalize()
    header_text = (
        (state.conversation_title or "").strip()
        or to_upper_topic(state.topic)
        or "TOPIC OF CONVERSATION"
    )
    assistant_text = (
        f"{state.assistant_name} ({state.assistant_model})"
        if (state.assistant_name and state.assistant_model)
        else (state.assistant_name or "AI Name (Model Name)")
    )
    developer_text = state.developer_name or "Name of organization behind AI model"
    user_text = state.user_name or "User Name"

    if isinstance(timestamp, TimestampFormats):
        timestamp_formats = timestamp
    else:
        timestamp_formats = format_utc_timestamp(timestamp)

    custom_instructions = pick_multi_line_value(
        state.custom_instructions_mode,
        state.custom_instructions_text,
    )
    nickname = pick_single_line_value(state.nickname_mode, state.nickname_text)
    occupation = pick_single_line_value(state.occupation_mode, state.occupation_text)
    more_about = pick_multi_line_value(state.more_about_mode, state.more_about_text)

    lines = [
        f"[{header_text}]",
        "",
        f'AI-GENERATED TITLE: "{(state.ai_generated_title or "").strip() or "(ENTER AI-GENERATED CONVERSATION TITLE HERE)"}"',
        "",
        f"ASSISTANT: {assistant_text}",
        "",
        f"DEVELOPER: {developer_text}",
        "",
        f"USER: {user_text}",
        "",
        "SETTINGS",
        f"LANGUAGE: {normalize_language(state.language)}",
        "",
        "PERSONALIZATION",
        f"BASE STYLE AND TONE: {normalize_option(state.base_style_tone, 'DEFAULT')}",
        "",
        "CHARACTERISTICS",
        f"WARM: {normalize_option(state.warm, 'DEFAULT')}",
        f"ENTHUSIASTIC: {normalize_option(state.enthusiastic, 'DEFAULT')}",
        f"HEADERS & LISTS: {normalize_option(state.headers_lists, 'DEFAULT')}",
        f"EMOJI: {normalize_option(state.emoji, 'DEFAULT')}",
        "",
    ]

    lines += format_multiline_field("CUSTOM INSTRUCTIONS", custom_instructions)
    lines += [
        "",
        "ABOUT YOU",
        f"NICKNAME: {nickname}",
        f"OCCUPATION: {occupation}",
    ]
    lines += format_multiline_field("MORE ABOUT YOU", more_about)
    lines += [
        "",
        "MEMORY",
        f"REFERENCE SAVED MEMORIES: {normalize_option(state.memory_saved, DEFAULT_TOGGLE)}",
        f"REFERENCE BROWSER MEMORIES: {normalize_option(state.memory_browser, DEFAULT_TOGGLE)}",
        f"REFERENCE CHAT HISTORY: {normalize_option(state.memory_chat, DEFAULT_TOGGLE)}",
        "",
        "RECORD MODE",
        f"REFERENCE RECORD HISTORY: {normalize_option(state.record_history, DEFAULT_TOGGLE)}",
        "",
        "ADVANCED",
        *[
            f"{label}: {normalize_option(getattr(state, field_name), DEFAULT_TOGGLE)}"
            for field_name, label in ADVANCED_FIELDS
        ],
        "",
        timestamp_formats.timestamp_line,
    ]

    return "\n".join(lines)


def build_q35_block(
    state: SessionState,
    timestamp: datetime | TimestampFormats | None = None,
) -> str:
    return build_prompt35_block(state, timestamp=timestamp)


def build_prompt_sequence(
    state_or_topic: SessionState | str,
    timestamp: datetime | TimestampFormats | None = None,
    include_numbering: bool = False,
) -> list[str]:
    if isinstance(state_or_topic, SessionState):
        state = state_or_topic
    else:
        state = SessionState(topic=state_or_topic)

    prompts = build_topical_prompts(state.topic)
    prompts.append(build_prompt35_block(state, timestamp=timestamp))
    if include_numbering:
        return [
            f"{index + 1}. {prompt}" if index < TOTAL_TOPICAL_PROMPTS else prompt
            for index, prompt in enumerate(prompts)
        ]
    return prompts


def build_questions(
    state: SessionState,
    timestamp: datetime | TimestampFormats | None = None,
) -> list[str]:
    return build_prompt_sequence(state, timestamp=timestamp)


def current_prompt_text(
    state: SessionState,
    timestamp: datetime | TimestampFormats | None = None,
    include_numbering: bool | None = None,
) -> str:
    state.normalize()
    prompts = build_prompt_sequence(state, timestamp=timestamp)
    prompt = prompts[state.current_index]
    should_number = state.include_numbering if include_numbering is None else include_numbering
    if should_number and state.current_index < TOTAL_TOPICAL_PROMPTS:
        return f"{state.current_index + 1}. {prompt}"
    return prompt


def current_prompt_label(state: SessionState) -> str:
    state.normalize()
    if state.current_index == TOTAL_TOPICAL_PROMPTS:
        return "Prompt 35/35: Metadata Block"
    return f"Prompt {state.current_index + 1}/35"


def validate_base_prompt_count() -> ValidationResult:
    errors: list[str] = []
    if len(GC_QUESTIONS_BASE) != TOTAL_TOPICAL_PROMPTS:
        errors.append(
            f"Expected {TOTAL_TOPICAL_PROMPTS} base prompts; found {len(GC_QUESTIONS_BASE)}."
        )
    return ValidationResult(is_complete=not errors, errors=errors)


def validate_prompt_sequence(
    prompts: Sequence[str],
    topic: str | None = None,
) -> ValidationResult:
    missing_fields: list[str] = []
    errors: list[str] = []
    if len(prompts) != TOTAL_PROMPTS:
        errors.append(f"Expected {TOTAL_PROMPTS} prompts; found {len(prompts)}.")

    if topic is not None and len(prompts) >= TOTAL_TOPICAL_PROMPTS:
        expected = build_topical_prompts(topic)
        for index, expected_prompt in enumerate(expected):
            if prompts[index] != expected_prompt:
                errors.append(f"Prompt {index + 1} does not match the canonical sequence.")
                break

    if len(prompts) >= TOTAL_PROMPTS:
        q35_result = validate_prompt35_metadata(prompts[TOTAL_TOPICAL_PROMPTS])
        missing_fields.extend(q35_result.missing_fields)
        errors.extend(q35_result.errors)

    return ValidationResult(
        is_complete=not missing_fields and not errors,
        missing_fields=missing_fields,
        errors=errors,
    )


TIMESTAMP_PATTERN = re.compile(
    r"^TIMESTAMP: "
    r"(?P<human>[A-Z][a-z]+, [A-Z][a-z]+ \d{1,2}(?:st|nd|rd|th), "
    r"\d{4} at \d{2}:\d{2}:\d{2} UTC \(\+00:00\)) - "
    r"RFC 2822: "
    r"(?P<rfc>[A-Z][a-z]{2}, \d{2} [A-Z][a-z]{2} \d{4} "
    r"\d{2}:\d{2}:\d{2} \+0000) - "
    r"ISO 8601: "
    r"(?P<iso>\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{6}Z) - "
    + re.escape(TIMESTAMP_ARCHIVAL_NOTE)
    + r" - "
    + re.escape(SUMMARY_REQUEST_PHRASE)
    + r"$",
    re.MULTILINE,
)


def validate_timestamp_line(text: str) -> ValidationResult:
    missing_fields: list[str] = []
    errors: list[str] = []
    match = TIMESTAMP_PATTERN.search(text or "")
    if not match:
        errors.append("Timestamp line does not match the required Grand Chronology format.")
        if "TIMESTAMP:" not in (text or ""):
            missing_fields.append("TIMESTAMP")
        if "RFC 2822:" not in (text or ""):
            missing_fields.append("RFC 2822")
        if "ISO 8601:" not in (text or ""):
            missing_fields.append("ISO 8601")
        if SUMMARY_REQUEST_PHRASE not in (text or ""):
            missing_fields.append("SUMMARY REQUEST")

    return ValidationResult(
        is_complete=not missing_fields and not errors,
        missing_fields=missing_fields,
        errors=errors,
    )


def _extract_label_value(text: str, label: str) -> str | None:
    match = re.search(rf"^{re.escape(label)}:\s*(.+)$", text, re.MULTILINE)
    return match.group(1).strip() if match else None


def _has_section(text: str, section: str) -> bool:
    return re.search(rf"^{re.escape(section)}$", text, re.MULTILINE) is not None


def _is_placeholder(value: str | None) -> bool:
    if value is None:
        return True
    cleaned = value.strip().strip('"')
    if not cleaned:
        return True
    upper = cleaned.upper()
    return (
        "ENTER " in upper
        or upper in {
            "TOPIC OF CONVERSATION",
            "AI NAME (MODEL NAME)",
            "NAME OF ORGANIZATION BEHIND AI MODEL",
            "USER NAME",
        }
    )


def validate_prompt35_metadata(block: str) -> ValidationResult:
    text = (block or "").strip()
    missing_fields: list[str] = []
    errors: list[str] = []

    header_match = re.search(r"^\[([^\[\]\n]+)\]$", text, re.MULTILINE)
    if not header_match or _is_placeholder(header_match.group(1)):
        missing_fields.append("TOPIC OF CONVERSATION")

    ai_title = _extract_label_value(text, "AI-GENERATED TITLE")
    if ai_title is None or not re.fullmatch(r'"[^"]+"', ai_title) or _is_placeholder(ai_title):
        missing_fields.append("AI-GENERATED TITLE")

    for label in ("ASSISTANT", "DEVELOPER", "USER"):
        value = _extract_label_value(text, label)
        if _is_placeholder(value):
            missing_fields.append(label)

    for section in ("SETTINGS", "PERSONALIZATION", "ADVANCED"):
        if not _has_section(text, section):
            missing_fields.append(section)

    timestamp_result = validate_timestamp_line(text)
    missing_fields.extend(
        field for field in timestamp_result.missing_fields if field not in missing_fields
    )
    errors.extend(timestamp_result.errors)

    deduplicated_missing = list(dict.fromkeys(missing_fields))
    return ValidationResult(
        is_complete=not deduplicated_missing and not errors,
        missing_fields=deduplicated_missing,
        errors=errors,
    )


__all__ = [
    "ADVANCED_FIELDS",
    "APP_PHASE",
    "CHECKLIST_ITEM_HINTS",
    "CHECKLIST_ITEM_LABELS",
    "COMPLETION_CHECKLIST_DEFAULTS",
    "COMPLETION_CHECKLIST_ITEMS",
    "DEFAULT_STATE_PATH",
    "DEFAULT_ASSISTANT_MODEL",
    "DEFAULT_TOGGLE",
    "GC_QUESTIONS_BASE",
    "RunnerState",
    "SUMMARY_REQUEST_PHRASE",
    "SessionState",
    "TIMESTAMP_ARCHIVAL_NOTE",
    "TOTAL_PROMPTS",
    "TOTAL_TOPICAL_PROMPTS",
    "TimestampFormats",
    "ValidationResult",
    "all_prompts_completed",
    "build_prompt35_block",
    "build_prompt_sequence",
    "build_q35_block",
    "build_questions",
    "build_topical_prompts",
    "checklist_rows",
    "clamp_prompt_index",
    "completed_checklist_count",
    "completed_prompt_count",
    "current_prompt_label",
    "current_prompt_text",
    "ensure_utc",
    "format_utc_timestamp",
    "load_session_state",
    "mark_current_prompt_complete",
    "move_next",
    "move_previous",
    "move_to_prompt",
    "normalize_checklist_key",
    "ordinal_suffix",
    "replace_x_with_topic",
    "reset_completion_checklist",
    "reset_prompt_progress",
    "reset_session_progress",
    "save_session_state",
    "set_checklist_item",
    "to_upper_topic",
    "validate_base_prompt_count",
    "validate_prompt35_metadata",
    "validate_prompt_sequence",
    "validate_timestamp_line",
]
