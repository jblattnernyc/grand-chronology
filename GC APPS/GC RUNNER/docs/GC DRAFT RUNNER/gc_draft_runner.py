#!/usr/bin/env python3
"""Personal, nonofficial Runner for selected Grand Chronology draft prompts.

Aligned with Grand Chronology Runner v3.1.0 on 2026-09-27.
Official source:
  /Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/gc_runner.py
Official source SHA-256 at derivation:
  06a99452eb8e50409a22db82fc6d6accfd3c0bcf7ac1e4c70e509cf096906482

This personal tool is stored outside the official application stack. It does
not import, modify, verify, export, or archive Grand Chronology transcripts.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
from dataclasses import asdict, dataclass, field, fields
from pathlib import Path
from datetime import datetime, timezone
from email.utils import format_datetime
from zoneinfo import ZoneInfo
import tkinter as tk
from tkinter import messagebox, ttk


APP_TITLE = "Grand Chronology Draft Runner — Personal"
APP_VERSION = "0.9.0-personal"
APP_WINDOW_TITLE = f"{APP_TITLE} v{APP_VERSION}"
STATE_SCHEMA_VERSION = 7
PROFILE_ID = "gc-draft-1-2-14-30-31-35"
STATE_PATH = Path.home() / ".grand_chronology_draft_runner_state.json"
OFFICIAL_STATE_PATH = Path.home() / ".grand_chronology_state.json"
TIMESTAMP_PLACEHOLDER = "(TIMESTAMP GENERATED WHEN PROMPT #35 IS COPIED)"
CONVERSATION_ID_PLACEHOLDER = "(ENTER FULL CHATGPT CONVERSATION UUID HERE)"
CANONICAL_UUID_RE = re.compile(
    r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
)
DRAFT_NOTES = (
    "This intentional Grand Chronology draft uses canonical Prompts #1, #2, "
    "#14, #30, #31, and #35; it is not an official 35-prompt session."
)

DEFAULT_ASSISTANT_MODEL = "GPT-5.6 Sol"
DEFAULT_INTELLIGENCE_LEVEL = "HIGH"
DEFAULT_TOGGLE = "OFF"
DEFAULT_HIGHER_INTELLIGENCE = "ON"
DEFAULT_ENABLE_DICTATION = "OFF"
DEFAULT_APPEARANCE = "SYSTEM"
DEFAULT_CONTRAST = "SYSTEM"
DEFAULT_ACCENT_COLOR = "DEFAULT"
DEFAULT_PET = "DEFAULT"
LEGACY_MEMORY_FIELDS = ("memory_saved", "memory_browser", "memory_chat")

ChoiceOptions = tuple[tuple[str, str], ...]

ASSISTANT_MODEL_OPTIONS: ChoiceOptions = (
    ("GPT-5.5", "GPT-5.5"),
    ("GPT-5.6 Sol", "GPT-5.6 Sol"),
)
INTELLIGENCE_LEVEL_OPTIONS: ChoiceOptions = (
    ("INSTANT", "Instant"),
    ("MEDIUM", "Medium"),
    ("HIGH", "High"),
)
APPEARANCE_OPTIONS: ChoiceOptions = (
    ("SYSTEM", "System"),
    ("DARK", "Dark"),
    ("LIGHT", "Light"),
)
CONTRAST_OPTIONS: ChoiceOptions = (
    ("SYSTEM", "System"),
    ("MEDIUM", "Medium"),
    ("INCREASED", "Increased"),
)
ACCENT_COLOR_OPTIONS: ChoiceOptions = (
    ("DEFAULT", "Default"),
    ("BLUE", "Blue"),
    ("GREEN", "Green"),
    ("YELLOW", "Yellow"),
    ("PINK", "Pink"),
    ("ORANGE", "Orange"),
    ("PURPLE", "Purple"),
)
LANGUAGE_OPTIONS: ChoiceOptions = (
    ("Auto-detect", "Auto-detect"),
    ("English", "English"),
)
BASE_STYLE_OPTIONS: ChoiceOptions = (
    ("DEFAULT", "Default"),
    ("PROFESSIONAL", "Professional"),
    ("FRIENDLY", "Friendly"),
    ("CANDID", "Candid"),
    ("QUIRKY", "Quirky"),
    ("EFFICIENT", "Efficient"),
    ("NERDY", "Nerdy"),
    ("CYNICAL", "Cynical"),
)
LEVEL_OPTIONS: ChoiceOptions = (
    ("DEFAULT", "Default"),
    ("LESS", "Less"),
    ("MORE", "More"),
)
TOGGLE_OPTIONS: ChoiceOptions = (
    ("OFF", "Off"),
    ("ON", "On"),
)
CUSTOM_OPTIONS: ChoiceOptions = (
    ("NONE", "None"),
    ("CUSTOM", "Custom"),
)
PET_OPTIONS: ChoiceOptions = (
    ("DEFAULT", "Default"),
    ("CODEX", "Codex"),
    ("DEWEY", "Dewey"),
    ("FIREBALL", "Fireball"),
    ("HOOTS", "Hoots"),
    ("ROCKY", "Rocky"),
    ("SEEDY", "Seedy"),
    ("STACKY", "Stacky"),
    ("BSOD", "BSOD"),
    ("NULL SIGNAL", "Null Signal"),
)
SEARCH_VOICE_FIELDS: tuple[tuple[str, str], ...] = (
    ("adv_web_search", "WEB SEARCH"),
    ("adv_chatgpt_voice", "CHATGPT VOICE"),
    ("adv_library_search", "LIBRARY SEARCH"),
    ("adv_connector_search", "CONNECTOR SEARCH"),
)


@dataclass(frozen=True)
class PromptSpec:
    canonical_id: int
    template: str | None
    is_metadata: bool = False


@dataclass(frozen=True)
class GeneratedPrompt:
    canonical_id: int
    text: str
    is_metadata: bool = False


DRAFT_PROMPTS: tuple[PromptSpec, ...] = (
    PromptSpec(1, "What is x?"),
    PromptSpec(2, "Could you please explain x in depth?"),
    PromptSpec(14, "Could you please provide a timeline of x?"),
    PromptSpec(30, "What is the historiography of x?"),
    PromptSpec(31, "Could you please provide a timeline of the historiography of x?"),
    PromptSpec(35, None, is_metadata=True),
)
PROMPT_COUNT = len(DRAFT_PROMPTS)
LAST_INDEX = PROMPT_COUNT - 1
CANONICAL_PROMPT_IDS = tuple(spec.canonical_id for spec in DRAFT_PROMPTS)

RETIRED_STATE_FIELDS = {
    "appearance", "contrast", "accent_color", "higher_intelligence", "pet", "adv_canvas",
}

STATE_STRING_FIELDS = (
    "conversation_title",
    "ai_generated_title",
    "conversation_id",
    "topic",
    "assistant_name",
    "assistant_model",
    "intelligence_level",
    "developer_name",
    "user_name",
    "appearance",
    "contrast",
    "accent_color",
    "language",
    "higher_intelligence",
    "enable_dictation",
    "base_style_tone",
    "warm",
    "enthusiastic",
    "headers_lists",
    "emoji",
    "fast_answers",
    "suggested_prompts",
    "custom_instructions_mode",
    "custom_instructions_text",
    "pet",
    "nickname_mode",
    "nickname_text",
    "occupation_mode",
    "occupation_text",
    "more_about_mode",
    "more_about_text",
    "enable_memory",
    "reference_my_writing_style",
    "record_history",
    "adv_web_search",
    "adv_canvas",
    "adv_chatgpt_voice",
    "adv_library_search",
    "adv_connector_search",
)

VAR_FIELDS = tuple(
    name
    for name in STATE_STRING_FIELDS
    if name not in {"custom_instructions_text", "more_about_text", *RETIRED_STATE_FIELDS}
)


@dataclass
class RunnerState:
    extra_state: dict = field(default_factory=dict)
    schema_version: int = STATE_SCHEMA_VERSION
    profile_id: str = PROFILE_ID
    conversation_title: str = ""
    ai_generated_title: str = ""
    conversation_id: str = ""
    topic: str = ""
    assistant_name: str = "ChatGPT"
    assistant_model: str = DEFAULT_ASSISTANT_MODEL
    intelligence_level: str = DEFAULT_INTELLIGENCE_LEVEL
    developer_name: str = "OpenAI"
    user_name: str = "John Blattner"
    appearance: str = DEFAULT_APPEARANCE
    contrast: str = DEFAULT_CONTRAST
    accent_color: str = DEFAULT_ACCENT_COLOR
    language: str = "English"
    higher_intelligence: str = DEFAULT_HIGHER_INTELLIGENCE
    enable_dictation: str = DEFAULT_ENABLE_DICTATION
    base_style_tone: str = "DEFAULT"
    warm: str = "DEFAULT"
    enthusiastic: str = "DEFAULT"
    headers_lists: str = "DEFAULT"
    emoji: str = "DEFAULT"
    fast_answers: str = DEFAULT_TOGGLE
    suggested_prompts: str = DEFAULT_TOGGLE
    custom_instructions_mode: str = "NONE"
    custom_instructions_text: str = ""
    pet: str = DEFAULT_PET
    nickname_mode: str = "NONE"
    nickname_text: str = ""
    occupation_mode: str = "NONE"
    occupation_text: str = ""
    more_about_mode: str = "NONE"
    more_about_text: str = ""
    enable_memory: str = DEFAULT_TOGGLE
    reference_my_writing_style: str = DEFAULT_TOGGLE
    record_history: str = "OFF"
    adv_web_search: str = DEFAULT_TOGGLE
    adv_canvas: str = DEFAULT_TOGGLE
    adv_chatgpt_voice: str = DEFAULT_TOGGLE
    adv_library_search: str = DEFAULT_TOGGLE
    adv_connector_search: str = DEFAULT_TOGGLE
    include_numbering: bool = False
    asked: list[bool] = field(default_factory=lambda: [False] * PROMPT_COUNT)
    current_index: int = 0
    complete_banner_dismissed: bool = False

    @classmethod
    def load(cls, path: Path) -> "RunnerState | None":
        if path == OFFICIAL_STATE_PATH:
            raise ValueError("The personal draft Runner cannot use the official state path.")
        if not path.exists():
            return None
        # Invalid state must stop startup rather than be replaced by autosaved defaults.
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("Draft Runner state must be a JSON object; the file was not changed.")
        defaults = cls()
        known = {item.name for item in fields(cls)} - {"extra_state"}
        values = {name: value for name, value in data.items() if name in known}
        for name, value in values.items():
            if type(value) is not type(getattr(defaults, name)):
                raise ValueError(f"Invalid Draft Runner state field type: {name}; the file was not changed.")
        for name in ("custom_instructions_mode", "nickname_mode", "occupation_mode", "more_about_mode"):
            if values.get(name, "NONE") not in {"NONE", "CUSTOM"}:
                raise ValueError(f"Unrecognized inclusion mode: {name}; the file was not changed.")
        profile_matches = data.get("profile_id") == PROFILE_ID
        if profile_matches and "asked" in values and (len(values["asked"]) != PROMPT_COUNT or
                                                      any(type(value) is not bool for value in values["asked"])):
            raise ValueError("Invalid saved draft progress; the file was not changed.")
        if profile_matches and "current_index" in values and not 0 <= values["current_index"] <= LAST_INDEX:
            raise ValueError("Invalid saved draft prompt index; the file was not changed.")
        if "enable_memory" not in data:
            legacy = [data[name] for name in LEGACY_MEMORY_FIELDS if name in data]
            if any(not isinstance(value, str) or value.upper() not in {"ON", "OFF"} for value in legacy):
                raise ValueError("Unrecognized legacy memory value; the file was not changed.")
            values["enable_memory"] = "ON" if any(value.upper() == "ON" for value in legacy) else DEFAULT_TOGGLE

        if not profile_matches:
            values["asked"] = [False] * PROMPT_COUNT
            values["current_index"] = 0
        values["profile_id"] = PROFILE_ID
        values["schema_version"] = STATE_SCHEMA_VERSION
        extras = {name: value for name, value in data.items() if name not in known}
        return normalize_state(cls(**values, extra_state=extras))

    def save(self, path: Path, *, durable: bool = True) -> None:
        if path == OFFICIAL_STATE_PATH:
            raise ValueError("Refusing to overwrite the official Runner state.")

        temp_path: Path | None = None
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            data = asdict(normalize_state(self))
            extras = data.pop("extra_state")
            payload = json.dumps({**extras, **data}, ensure_ascii=False, indent=2)
            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=path.parent,
                prefix=f".{path.name}.",
                suffix=".tmp",
                delete=False,
            ) as temporary:
                temp_path = Path(temporary.name)
                temporary.write(payload)
                temporary.flush()
                if durable:
                    os.fsync(temporary.fileno())
            os.replace(temp_path, path)
            temp_path = None
        finally:
            if temp_path is not None:
                temp_path.unlink(missing_ok=True)


def normalize_known_option(value: str, options: ChoiceOptions) -> str:
    for stored, label in options:
        if value.upper() in {stored.upper(), label.upper()}:
            return stored
    return value


def normalize_language(value: str) -> str:
    if value.upper() == "ENGLISH (US)":
        return "English"
    return normalize_known_option(value, LANGUAGE_OPTIONS)


def normalize_model(value: str) -> str:
    return value


def format_setting(value: str, options: ChoiceOptions) -> str:
    normalized = normalize_known_option(value, options)
    return normalized.upper() if normalized in {stored for stored, _label in options} else value


def session_selections_supported(state: RunnerState) -> bool:
    return (state.assistant_model in {stored for stored, _label in ASSISTANT_MODEL_OPTIONS}
            and normalize_known_option(state.intelligence_level, INTELLIGENCE_LEVEL_OPTIONS)
            in {stored for stored, _label in INTELLIGENCE_LEVEL_OPTIONS})


def is_canonical_conversation_id(value: str) -> bool:
    """Return True only for the exact lowercase, hyphenated UUID representation."""
    return bool(CANONICAL_UUID_RE.fullmatch(value or ""))


def normalize_state(state: RunnerState) -> RunnerState:
    state.schema_version = STATE_SCHEMA_VERSION
    state.profile_id = PROFILE_ID
    state.assistant_model = normalize_model(state.assistant_model)
    state.intelligence_level = normalize_known_option(state.intelligence_level, INTELLIGENCE_LEVEL_OPTIONS)
    state.language = normalize_language(state.language)
    state.enable_dictation = normalize_known_option(state.enable_dictation, TOGGLE_OPTIONS)
    state.base_style_tone = normalize_known_option(state.base_style_tone, BASE_STYLE_OPTIONS)
    for name in ("warm", "enthusiastic", "headers_lists", "emoji"):
        setattr(state, name, normalize_known_option(getattr(state, name), LEVEL_OPTIONS))
    for name in ("custom_instructions_mode", "nickname_mode", "occupation_mode", "more_about_mode"):
        setattr(state, name, normalize_known_option(getattr(state, name), CUSTOM_OPTIONS))
    for name in (
        "enable_memory",
        "reference_my_writing_style",
        "fast_answers",
        "suggested_prompts",
        "record_history",
        "adv_web_search",
        "adv_chatgpt_voice",
        "adv_library_search",
        "adv_connector_search",
    ):
        setattr(state, name, normalize_known_option(getattr(state, name), TOGGLE_OPTIONS))
    state.asked = [bool(value) for value in (state.asked + [False] * PROMPT_COUNT)[:PROMPT_COUNT]]
    state.current_index = max(0, min(LAST_INDEX, int(state.current_index)))
    return state


def to_upper_topic(topic: str) -> str:
    return (topic or "").strip().upper()


def replace_x_with_topic(template: str, topic: str) -> str:
    if not topic:
        return template
    return re.sub(r"\bx\b", lambda _match: topic, template)


def pick_single_line_value(mode: str, text: str) -> str:
    cleaned = (text or "").strip()
    return cleaned if mode == "CUSTOM" and cleaned else "NONE"


def pick_multi_line_value(mode: str, text: str) -> str:
    cleaned = (text or "").rstrip()
    return cleaned if mode == "CUSTOM" and cleaned else "NONE"


def format_multiline_field(label: str, value: str) -> list[str]:
    lines = value.splitlines() if value else []
    if not lines:
        return [f"{label}: NONE"]
    return [f"{label}: {lines[0]}", *lines[1:]]


def build_timestamp_line() -> str:
    """Capture one instant and render the canonical terminal line, without caching."""
    instant = datetime.now(timezone.utc).replace(microsecond=0)
    eastern = instant.astimezone(ZoneInfo("America/New_York"))
    # Explicit English names keep output independent of the process locale.
    weekdays = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
    months = ("January", "February", "March", "April", "May", "June",
              "July", "August", "September", "October", "November", "December")
    day = eastern.day
    suffix = "th" if 11 <= day % 100 <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(day % 10, "th")
    offset = eastern.strftime("%z")
    human = (
        f"{weekdays[eastern.weekday()]}, {months[eastern.month - 1]} {day}{suffix}, "
        f"{eastern.year:04d} at {eastern:%H:%M:%S} {eastern.tzname()} "
        f"({offset[:3]}:{offset[3:]})"
    )
    return (
        f"TIMESTAMP: {human} - RFC 2822: {format_datetime(eastern)} - "
        f"ISO 8601: {instant:%Y-%m-%dT%H:%M:%SZ} - UNIX TIMESTAMP: {int(instant.timestamp())} - "
        "[TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - "
        "Could you please provide a summary of this conversation?"
    )


def build_q35_block(state: RunnerState, *, timestamp_line: str = TIMESTAMP_PLACEHOLDER) -> str:
    state = normalize_state(state)
    header = (state.conversation_title or "").strip() or to_upper_topic(state.topic) or "TOPIC OF CONVERSATION"
    title = (state.ai_generated_title or "").strip() or "(ENTER AI-GENERATED CONVERSATION TITLE HERE)"
    conversation_id = state.conversation_id
    if not isinstance(conversation_id, str) or not conversation_id:
        conversation_id = CONVERSATION_ID_PLACEHOLDER
    assistant = (
        f"{state.assistant_name} ({state.assistant_model})"
        if state.assistant_name and state.assistant_model
        else (state.assistant_name or "AI Name (Model Name)")
    )

    custom_instructions = pick_multi_line_value(
        state.custom_instructions_mode,
        state.custom_instructions_text,
    )
    nickname = pick_single_line_value(state.nickname_mode, state.nickname_text)
    occupation = pick_single_line_value(state.occupation_mode, state.occupation_text)
    more_about = pick_multi_line_value(state.more_about_mode, state.more_about_text)

    lines = [
        f"[{header}]",
        "",
        f'AI-GENERATED TITLE: "{title}"',
        "",
        f"CONVERSATION ID: {conversation_id}",
        "",
        f"ASSISTANT: {assistant}",
        "",
        f"DEVELOPER: {state.developer_name or 'Name of organization behind AI model'}",
        "",
        f"USER: {state.user_name or 'User Name'}",
        "",
        f"MODEL: {state.assistant_model}",
        f"THINKING EFFORT: {state.intelligence_level}",
        "",
        "SETTINGS",
        "",
        "GENERAL",
        f"LANGUAGE: {format_setting(normalize_language(state.language), LANGUAGE_OPTIONS)}",
        f"ENABLE DICTATION: {format_setting(state.enable_dictation, TOGGLE_OPTIONS)}",
        "",
        "PERSONALIZATION",
        "",
        "CHATGPT MEMORY",
        f"ENABLE MEMORY: {format_setting(state.enable_memory, TOGGLE_OPTIONS)}",
        "",
        "CUSTOM INSTRUCTIONS",
    ]
    lines.extend(format_multiline_field("CHATGPT CUSTOM INSTRUCTIONS", custom_instructions))
    lines.extend([f"NICKNAME: {nickname}", f"OCCUPATION: {occupation}"])
    lines.extend(format_multiline_field("MORE ABOUT YOU", more_about))
    lines.extend(
        [
            "",
            "WRITING",
            f"REFERENCE MY WRITING STYLE: {format_setting(state.reference_my_writing_style, TOGGLE_OPTIONS)}",
            "",
            "CHATGPT CHARACTERISTICS",
            f"BASE STYLE AND TONE: {format_setting(state.base_style_tone, BASE_STYLE_OPTIONS)}",
            f"WARMTH: {format_setting(state.warm, LEVEL_OPTIONS)}",
            f"ENTHUSIASM: {format_setting(state.enthusiastic, LEVEL_OPTIONS)}",
            f"HEADERS AND LISTS: {format_setting(state.headers_lists, LEVEL_OPTIONS)}",
            f"EMOJI: {format_setting(state.emoji, LEVEL_OPTIONS)}",
            "",
            "ADDITIONAL CHATGPT SETTINGS",
            f"FAST ANSWERS: {format_setting(state.fast_answers, TOGGLE_OPTIONS)}",
            f"SUGGESTED PROMPTS: {format_setting(state.suggested_prompts, TOGGLE_OPTIONS)}",
            f"REFERENCE RECORD HISTORY: {format_setting(state.record_history, TOGGLE_OPTIONS)}",
            *[f"{label}: {format_setting(getattr(state, name), TOGGLE_OPTIONS)}" for name, label in SEARCH_VOICE_FIELDS],
            "",
            f"NOTES: {DRAFT_NOTES}",
            "",
            timestamp_line,
        ]
    )
    return "\n".join(lines)


def build_prompts(state: RunnerState) -> list[GeneratedPrompt]:
    prompts: list[GeneratedPrompt] = []
    topic = state.topic or "x"
    for spec in DRAFT_PROMPTS:
        text = build_q35_block(state) if spec.is_metadata else replace_x_with_topic(spec.template or "", topic)
        prompts.append(GeneratedPrompt(spec.canonical_id, text, spec.is_metadata))
    return prompts


def format_for_copy(prompt: GeneratedPrompt, include_numbering: bool) -> str:
    if include_numbering and not prompt.is_metadata:
        return f"{prompt.canonical_id}. {prompt.text}"
    return prompt.text


def run_self_tests() -> None:
    synthetic_id = "aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee"
    assert APP_VERSION == "0.9.0-personal"
    assert STATE_SCHEMA_VERSION == 7
    assert STATE_PATH != OFFICIAL_STATE_PATH
    assert STATE_PATH.name == ".grand_chronology_draft_runner_state.json"
    assert CANONICAL_PROMPT_IDS == (1, 2, 14, 30, 31, 35)
    assert tuple(spec.template for spec in DRAFT_PROMPTS[:-1]) == (
        "What is x?",
        "Could you please explain x in depth?",
        "Could you please provide a timeline of x?",
        "What is the historiography of x?",
        "Could you please provide a timeline of the historiography of x?",
    )
    assert DRAFT_PROMPTS[-1].is_metadata
    assert replace_x_with_topic("index", "TOPIC") == "index"
    assert replace_x_with_topic("What is x?", r"C:\X") == r"What is C:\X?"

    state = RunnerState(
        topic="the Big Bang",
        conversation_title="BIG BANG",
        ai_generated_title="Big Bang Explained",
        conversation_id=synthetic_id,
        adv_library_search="ON",
    )
    prompts = build_prompts(state)
    assert len(prompts) == PROMPT_COUNT
    assert prompts[0].text == "What is the Big Bang?"
    assert prompts[2].text == "Could you please provide a timeline of the Big Bang?"
    assert prompts[3].text == "What is the historiography of the Big Bang?"
    assert "x" not in prompts[4].text
    assert format_for_copy(prompts[2], True).startswith("14. ")
    assert format_for_copy(prompts[-1], True) == prompts[-1].text

    q35_lines = [line for line in prompts[-1].text.splitlines() if line]
    assert q35_lines == [
        "[BIG BANG]",
        'AI-GENERATED TITLE: "Big Bang Explained"',
        f"CONVERSATION ID: {synthetic_id}",
        f"ASSISTANT: ChatGPT ({DEFAULT_ASSISTANT_MODEL})",
        "DEVELOPER: OpenAI",
        "USER: John Blattner",
        f"MODEL: {DEFAULT_ASSISTANT_MODEL}",
        "THINKING EFFORT: HIGH",
        "SETTINGS",
        "GENERAL",
        "LANGUAGE: ENGLISH",
        "ENABLE DICTATION: OFF",
        "PERSONALIZATION",
        "CHATGPT MEMORY",
        "ENABLE MEMORY: OFF",
        "CUSTOM INSTRUCTIONS",
        "CHATGPT CUSTOM INSTRUCTIONS: NONE",
        "NICKNAME: NONE",
        "OCCUPATION: NONE",
        "MORE ABOUT YOU: NONE",
        "WRITING",
        "REFERENCE MY WRITING STYLE: OFF",
        "CHATGPT CHARACTERISTICS",
        "BASE STYLE AND TONE: DEFAULT",
        "WARMTH: DEFAULT",
        "ENTHUSIASM: DEFAULT",
        "HEADERS AND LISTS: DEFAULT",
        "EMOJI: DEFAULT",
        "ADDITIONAL CHATGPT SETTINGS",
        "FAST ANSWERS: OFF",
        "SUGGESTED PROMPTS: OFF",
        "REFERENCE RECORD HISTORY: OFF",
        "WEB SEARCH: OFF",
        "CHATGPT VOICE: OFF",
        "LIBRARY SEARCH: ON",
        "CONNECTOR SEARCH: OFF",
        f"NOTES: {DRAFT_NOTES}",
        TIMESTAMP_PLACEHOLDER,
    ]
    for obsolete in ("HIGHER INTELLIGENCE:", "CANVAS:", "INTELLIGENCE\n", "ADVANCED\n",
                     "APPEARANCE:", "PET:", "HEADERS & LISTS:", "ENGLISH (US)"):
        assert obsolete not in prompts[-1].text
    assert build_q35_block(RunnerState()).find(CONVERSATION_ID_PLACEHOLDER) >= 0
    assert is_canonical_conversation_id(synthetic_id)
    assert not is_canonical_conversation_id(synthetic_id.upper())

    with tempfile.TemporaryDirectory(prefix="gc-draft-runner-test-") as temporary_dir:
        state_path = Path(temporary_dir) / "state.json"
        legacy = {
            "schema_version": 6,
            "profile_id": PROFILE_ID,
            "topic": "synthetic topic",
            "language": "ENGLISH (US)",
            "assistant_model": "Unlisted model",
            "intelligence_level": "Custom effort",
            "appearance": "DARK",
            "higher_intelligence": "ON",
            "adv_canvas": "ON",
            "icon_color": "PURPLE",
            "memory_saved": "ON",
            "custom_instructions_mode": "NONE",
            "custom_instructions_text": "Retain disabled synthetic text.",
            "asked": [True, False, True, False, False, False],
            "current_index": 2,
        }
        state_path.write_text(json.dumps(legacy), encoding="utf-8")
        loaded = RunnerState.load(state_path)
        assert loaded is not None
        assert loaded.schema_version == STATE_SCHEMA_VERSION
        assert loaded.language == "English"
        assert loaded.assistant_model == "Unlisted model"
        assert loaded.intelligence_level == "Custom effort"
        assert not session_selections_supported(loaded)
        assert loaded.enable_memory == "ON"
        assert loaded.asked == legacy["asked"] and loaded.current_index == 2
        assert loaded.custom_instructions_text == legacy["custom_instructions_text"]
        assert loaded.appearance == "DARK" and loaded.adv_canvas == "ON"
        assert loaded.extra_state["icon_color"] == "PURPLE"
        assert loaded.extra_state["memory_saved"] == "ON"
        assert json.loads(state_path.read_text()) == legacy
        loaded.save(state_path)
        saved = json.loads(state_path.read_text())
        assert saved["schema_version"] == STATE_SCHEMA_VERSION
        assert saved["language"] == "English"
        assert saved["assistant_model"] == "Unlisted model"
        assert saved["intelligence_level"] == "Custom effort"
        assert saved["icon_color"] == "PURPLE" and saved["memory_saved"] == "ON"
        assert saved["appearance"] == "DARK" and saved["adv_canvas"] == "ON"
        assert saved["asked"] == legacy["asked"] and saved["current_index"] == 2
        assert RunnerState.load(state_path).assistant_model == "Unlisted model"

        invalid = '{"schema_version":'
        state_path.write_text(invalid, encoding="utf-8")
        try:
            RunnerState.load(state_path)
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid state was silently replaced.")
        assert state_path.read_text() == invalid

    fake_app = type("FakeDraftApp", (), {})()
    fake_app.state_data = RunnerState(
        assistant_model="Unlisted model", intelligence_level="Custom effort",
        current_index=LAST_INDEX,
    )
    fake_app.prompts_cache = build_prompts(fake_app.state_data)
    warnings = []
    original_warning = messagebox.showwarning
    messagebox.showwarning = lambda title, detail: warnings.append((title, detail))
    try:
        App.copy_current(fake_app)
        App.mark_asked_next(fake_app)
    finally:
        messagebox.showwarning = original_warning
    assert len(warnings) == 2
    assert not fake_app.state_data.asked[LAST_INDEX]
    assert fake_app.state_data.assistant_model == "Unlisted model"
    assert fake_app.state_data.intelligence_level == "Custom effort"

    try:
        RunnerState().save(OFFICIAL_STATE_PATH)
    except ValueError:
        pass
    else:
        raise AssertionError("Official state-path protection failed")

    print("[GC DRAFT RUNNER] Self-tests passed")


class App(tk.Tk):
    def __init__(self, *, state_path: Path = STATE_PATH, persist: bool = True) -> None:
        super().__init__()
        if state_path == OFFICIAL_STATE_PATH:
            raise ValueError("The personal draft Runner cannot use the official state path.")

        self.state_path = state_path
        self.persist = persist
        self._ui_ready = False
        self._save_after_id: str | None = None
        self._save_warning_shown = False
        self.title(APP_WINDOW_TITLE)
        self.geometry("1100x900")
        self.minsize(950, 620)

        style = ttk.Style(self)
        self._entry_background = style.lookup("TEntry", "fieldbackground") or self.cget("background")
        self._entry_foreground = (
            style.lookup("TEntry", "foreground")
            or style.lookup("TLabel", "foreground")
            or "#000000"
        )
        self._disabled_background = (
            style.lookup("TEntry", "fieldbackground", ("disabled",)) or self._entry_background
        )
        self._disabled_foreground = (
            style.lookup("TEntry", "foreground", ("disabled",))
            or style.lookup("TLabel", "foreground", ("disabled",))
            or self._entry_foreground
        )
        style.configure("LeftPane.Vertical.TScrollbar", width=8)

        self.state_data = RunnerState.load(state_path) if persist else None
        self.state_data = self.state_data or RunnerState()
        self.prompts_cache = build_prompts(self.state_data)

        self.columnconfigure(0, weight=1, uniform="col")
        self.columnconfigure(1, weight=2, uniform="col")
        self.rowconfigure(0, weight=1)

        self._build_left_container()
        self._build_right()
        self._build_menu()
        self._bind_keys()

        self._ui_ready = True
        self.render_all()
        self.protocol("WM_DELETE_WINDOW", self.on_close)

    def _build_left_container(self) -> None:
        self.left_container = ttk.Frame(self)
        self.left_container.grid(row=0, column=0, sticky="nsew")
        self.left_container.columnconfigure(0, weight=1)
        self.left_container.rowconfigure(0, weight=1)

        canvas = tk.Canvas(self.left_container, borderwidth=0, highlightthickness=0)
        canvas.configure(background=self.cget("background"))
        scrollbar = ttk.Scrollbar(
            self.left_container,
            orient="vertical",
            command=canvas.yview,
            style="LeftPane.Vertical.TScrollbar",
        )
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")

        self.left_canvas = canvas
        self.left = ttk.Frame(canvas, padding=10)
        self.left.columnconfigure(0, weight=1)
        self.left_window = canvas.create_window((0, 0), window=self.left, anchor="nw")
        self.left.bind("<Configure>", lambda _event: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>", lambda event: canvas.itemconfigure(self.left_window, width=event.width))
        canvas.bind("<Enter>", lambda _event: setattr(self, "_left_scroll_active", True))
        canvas.bind("<Leave>", lambda _event: setattr(self, "_left_scroll_active", False))
        self._left_scroll_active = False
        self.bind_all("<MouseWheel>", self._on_mousewheel)

        self._build_left()

    def _on_mousewheel(self, event) -> None:
        if not self._left_scroll_active or not event.delta:
            return
        step = int(-event.delta / 120) or (-1 if event.delta > 0 else 1)
        self.left_canvas.yview_scroll(step, "units")

    def _build_left(self) -> None:
        self.vars = {name: tk.StringVar(value=getattr(self.state_data, name)) for name in VAR_FIELDS}
        self.include_numbering_var = tk.BooleanVar(value=self.state_data.include_numbering)

        row = 0
        ttk.Label(self.left, text="Session Details", font=("TkDefaultFont", 13, "bold")).grid(
            row=row,
            column=0,
            sticky="w",
        )
        row += 1
        ttk.Label(
            self.left,
            text="Personal draft profile: canonical Prompts #1, #2, #14, #30, #31, and #35.",
            foreground="#64748b",
            wraplength=360,
            justify="left",
        ).grid(row=row, column=0, sticky="w", pady=(0, 8))
        row += 1

        self._field(self.left, row, "Topic (x)", self.vars["topic"])
        row += 1

        self._field(
            self.left,
            row,
            "Conversation Title [appears in brackets]",
            self.vars["conversation_title"],
        )
        ttk.Label(
            self.left,
            text="If left blank, the TOPIC uppercased will be used inside [ ].",
            foreground="#64748b",
            wraplength=360,
            justify="left",
        ).grid(row=row + 1, column=0, sticky="w", pady=(2, 6))
        row += 2

        self._field(
            self.left,
            row,
            "AI-Generated Title (for #35)",
            self.vars["ai_generated_title"],
        )
        ttk.Label(
            self.left,
            text="This will go inside the quotes on the AI-GENERATED TITLE line in #35.",
            foreground="#64748b",
            wraplength=360,
            justify="left",
        ).grid(row=row + 1, column=0, sticky="w", pady=(2, 6))
        row += 2

        self._field(
            self.left,
            row,
            "Conversation ID (full ChatGPT UUID)",
            self.vars["conversation_id"],
        )
        self.conversation_id_status_lbl = ttk.Label(
            self.left,
            foreground="#64748b",
            wraplength=360,
            justify="left",
        )
        self.conversation_id_status_lbl.grid(row=row + 1, column=0, sticky="w", pady=(2, 6))
        self._update_conversation_id_status()
        row += 2

        self._field(self.left, row, "Assistant", self.vars["assistant_name"])
        row += 1

        identity_row = ttk.Frame(self.left)
        identity_row.grid(row=row, column=0, sticky="ew")
        identity_row.columnconfigure(0, weight=1)
        identity_row.columnconfigure(1, weight=1)
        self._field(identity_row, 0, "Developer", self.vars["developer_name"], col=0)
        self._field(identity_row, 0, "User", self.vars["user_name"], col=1)
        row += 1

        self._radio_group(self.left, row, "MODEL", self.vars["assistant_model"], ASSISTANT_MODEL_OPTIONS, per_row=2)
        row += 1
        self._radio_group(self.left, row, "THINKING EFFORT", self.vars["intelligence_level"], INTELLIGENCE_LEVEL_OPTIONS, per_row=3)
        row += 1

        self._section_header(self.left, row, "SETTINGS")
        row += 1
        self._section_header(self.left, row, "GENERAL")
        row += 1
        self._radio_group(self.left, row, "LANGUAGE", self.vars["language"], LANGUAGE_OPTIONS, per_row=2)
        row += 1
        self._radio_group(
            self.left,
            row,
            "ENABLE DICTATION",
            self.vars["enable_dictation"],
            TOGGLE_OPTIONS,
            per_row=2,
        )
        row += 1

        self._section_header(self.left, row, "PERSONALIZATION")
        row += 1
        self._section_header(self.left, row, "CHATGPT MEMORY")
        row += 1
        self._radio_group(
            self.left,
            row,
            "ENABLE MEMORY",
            self.vars["enable_memory"],
            TOGGLE_OPTIONS,
            per_row=2,
        )
        row += 1

        self._section_header(self.left, row, "CUSTOM INSTRUCTIONS")
        row += 1
        self.custom_instructions_text = self._radio_with_text(
            self.left,
            row,
            "CHATGPT CUSTOM INSTRUCTIONS",
            self.vars["custom_instructions_mode"],
            self.state_data.custom_instructions_text,
        )
        row += 1
        self.nickname_entry = self._radio_with_entry(
            self.left,
            row,
            "NICKNAME",
            self.vars["nickname_mode"],
            self.vars["nickname_text"],
        )
        row += 1
        self.occupation_entry = self._radio_with_entry(
            self.left,
            row,
            "OCCUPATION",
            self.vars["occupation_mode"],
            self.vars["occupation_text"],
        )
        row += 1
        self.more_about_text = self._radio_with_text(
            self.left,
            row,
            "MORE ABOUT YOU",
            self.vars["more_about_mode"],
            self.state_data.more_about_text,
        )
        row += 1

        self._section_header(self.left, row, "WRITING")
        row += 1
        self._radio_group(
            self.left, row, "REFERENCE MY WRITING STYLE",
            self.vars["reference_my_writing_style"], TOGGLE_OPTIONS, per_row=2,
        )
        row += 1

        self._section_header(self.left, row, "CHATGPT CHARACTERISTICS")
        row += 1
        self._radio_group(self.left, row, "BASE STYLE AND TONE", self.vars["base_style_tone"], BASE_STYLE_OPTIONS, per_row=4)
        row += 1
        for field_name, label in (
            ("warm", "WARMTH"),
            ("enthusiastic", "ENTHUSIASM"),
            ("headers_lists", "HEADERS AND LISTS"),
            ("emoji", "EMOJI"),
        ):
            self._radio_group(self.left, row, label, self.vars[field_name], LEVEL_OPTIONS, per_row=3)
            row += 1

        self._section_header(self.left, row, "ADDITIONAL CHATGPT SETTINGS")
        row += 1
        for field_name, label in (
            ("fast_answers", "FAST ANSWERS"),
            ("suggested_prompts", "SUGGESTED PROMPTS"),
            ("record_history", "REFERENCE RECORD HISTORY"),
            *SEARCH_VOICE_FIELDS,
        ):
            self._radio_group(self.left, row, label, self.vars[field_name], TOGGLE_OPTIONS, per_row=2)
            row += 1

        ttk.Checkbutton(
            self.left,
            text="Include canonical prompt numbers when copying (1, 2, 14, 30, 31)",
            variable=self.include_numbering_var,
        ).grid(row=row, column=0, sticky="w", pady=(8, 4))
        row += 1

        reset_frame = ttk.Frame(self.left)
        reset_frame.grid(row=row, column=0, sticky="ew", pady=(4, 8))
        ttk.Button(reset_frame, text="⟲ Reset progress", command=self.reset_progress).grid(row=0, column=0)
        ttk.Button(reset_frame, text="Hard reset", command=self.hard_reset).grid(row=0, column=1, padx=(6, 0))
        row += 1

        ttk.Label(
            self.left,
            text=(
                "Complete #35 title and Conversation ID; Copy generates its timestamp "
                "and summary request. This remains an intentional draft."
            ),
            foreground="#64748b",
            wraplength=360,
            justify="left",
        ).grid(row=row, column=0, sticky="w", pady=(8, 0))

        for name, variable in self.vars.items():
            if name == "conversation_id":
                variable.trace_add("write", lambda *_args: self._on_conversation_id_changed())
            else:
                variable.trace_add("write", lambda *_args: self.on_details_changed())
        self.include_numbering_var.trace_add("write", lambda *_args: self.on_details_changed())
        self._sync_enabled_fields()

    def _field(self, parent, row: int, label: str, variable: tk.StringVar, col: int = 0) -> ttk.Entry:
        frame = ttk.Frame(parent)
        frame.grid(
            row=row,
            column=col,
            sticky="ew",
            padx=(0, 6) if col == 0 else (6, 0),
            pady=2,
        )
        frame.columnconfigure(0, weight=1)
        ttk.Label(frame, text=label, font=("TkDefaultFont", 8, "bold")).grid(row=0, column=0, sticky="w")
        entry = ttk.Entry(frame, textvariable=variable)
        entry.grid(row=1, column=0, sticky="ew")
        return entry

    def _update_conversation_id_status(self) -> None:
        if not hasattr(self, "conversation_id_status_lbl"):
            return
        value = self.vars["conversation_id"].get()
        if not value:
            text = "Required before final use; Prompt #35 will show a nonfinal placeholder."
            color = "#64748b"
        elif is_canonical_conversation_id(value):
            text = "Valid canonical ChatGPT conversation UUID."
            color = "#166534"
        else:
            text = "Invalid: enter the exact lowercase, hyphenated 8-4-4-4-12 UUID without surrounding spaces."
            color = "#b91c1c"
        self.conversation_id_status_lbl.configure(text=text, foreground=color)

    def _on_conversation_id_changed(self) -> None:
        self._update_conversation_id_status()
        self.on_details_changed()

    def _section_header(self, parent, row: int, text: str) -> None:
        ttk.Label(parent, text=text, font=("TkDefaultFont", 9, "bold")).grid(
            row=row,
            column=0,
            sticky="w",
            pady=(8, 3),
        )

    def _radio_group(
        self,
        parent,
        row: int,
        label: str,
        variable: tk.StringVar,
        options: ChoiceOptions,
        *,
        per_row: int = 3,
    ) -> None:
        frame = ttk.Frame(parent)
        frame.grid(row=row, column=0, sticky="ew", pady=1)
        ttk.Label(frame, text=label, font=("TkDefaultFont", 8, "bold")).grid(row=0, column=0, sticky="w")
        for index, (option_value, option_label) in enumerate(options):
            option_row = index // per_row
            option_column = index % per_row
            ttk.Radiobutton(
                frame,
                text=option_label,
                variable=variable,
                value=option_value,
            ).grid(row=option_row, column=option_column + 1, sticky="w", padx=(4, 0))

    def _radio_with_entry(
        self,
        parent,
        row: int,
        label: str,
        mode_variable: tk.StringVar,
        text_variable: tk.StringVar,
    ) -> ttk.Entry:
        frame = ttk.Frame(parent)
        frame.grid(row=row, column=0, sticky="ew", pady=1)
        ttk.Label(frame, text=label, font=("TkDefaultFont", 8, "bold")).grid(row=0, column=0, sticky="w")
        for index, (option_value, option_label) in enumerate(CUSTOM_OPTIONS):
            ttk.Radiobutton(
                frame,
                text=option_label,
                variable=mode_variable,
                value=option_value,
            ).grid(row=0, column=index + 1, sticky="w", padx=(4, 0))
        entry = ttk.Entry(frame, textvariable=text_variable)
        entry.grid(row=0, column=3, sticky="ew", padx=(4, 0))
        frame.columnconfigure(3, weight=1)
        return entry

    def _radio_with_text(
        self,
        parent,
        row: int,
        label: str,
        mode_variable: tk.StringVar,
        value: str,
    ) -> tk.Text:
        frame = ttk.Frame(parent)
        frame.grid(row=row, column=0, sticky="ew", pady=1)
        ttk.Label(frame, text=label, font=("TkDefaultFont", 8, "bold")).grid(row=0, column=0, sticky="w")
        for index, (option_value, option_label) in enumerate(CUSTOM_OPTIONS):
            ttk.Radiobutton(
                frame,
                text=option_label,
                variable=mode_variable,
                value=option_value,
            ).grid(row=0, column=index + 1, sticky="w", padx=(4, 0))
        text = tk.Text(frame, height=2, wrap="word")
        self._style_text_widget(text)
        text.grid(row=1, column=0, columnspan=4, sticky="ew", padx=(14, 0), pady=(3, 5))
        if value:
            text.insert("1.0", value)
        text.bind("<KeyRelease>", lambda _event: self.on_details_changed())
        text.bind("<FocusOut>", lambda _event: self.on_details_changed())
        frame.columnconfigure(3, weight=1)
        return text

    @staticmethod
    def _set_entry_enabled(widget: ttk.Entry, enabled: bool) -> None:
        widget.configure(state="normal" if enabled else "disabled")

    def _style_text_widget(self, widget: tk.Text) -> None:
        widget.configure(
            background=self._entry_background,
            foreground=self._entry_foreground,
            insertbackground=self._entry_foreground,
            borderwidth=1,
            relief="solid",
            padx=4,
            pady=2,
        )

    def _sync_enabled_fields(self) -> None:
        self._set_text_enabled(
            self.custom_instructions_text,
            self.vars["custom_instructions_mode"].get() == "CUSTOM",
        )
        self._set_entry_enabled(
            self.nickname_entry,
            self.vars["nickname_mode"].get() == "CUSTOM",
        )
        self._set_entry_enabled(
            self.occupation_entry,
            self.vars["occupation_mode"].get() == "CUSTOM",
        )
        self._set_text_enabled(
            self.more_about_text,
            self.vars["more_about_mode"].get() == "CUSTOM",
        )

    def _set_text_enabled(self, widget: tk.Text, enabled: bool) -> None:
        widget.configure(
            state="normal" if enabled else "disabled",
            background=self._entry_background if enabled else self._disabled_background,
            foreground=self._entry_foreground if enabled else self._disabled_foreground,
            insertbackground=self._entry_foreground if enabled else self._disabled_foreground,
        )

    def _build_right(self) -> None:
        self.right = ttk.Frame(self, padding=12)
        self.right.grid(row=0, column=1, sticky="nsew")
        self.right.columnconfigure(0, weight=1)
        self.right.rowconfigure(2, weight=1)

        progress_card = ttk.Frame(self.right, borderwidth=1, relief="groove", padding=8)
        progress_card.grid(row=0, column=0, sticky="ew")
        progress_card.columnconfigure(0, weight=1)
        header = ttk.Frame(progress_card)
        header.grid(row=0, column=0, sticky="ew")
        header.columnconfigure(0, weight=1)
        ttk.Label(header, text="Grand Chronology Draft Runner", font=("TkDefaultFont", 12, "bold")).grid(
            row=0,
            column=0,
            sticky="w",
        )
        self.progress_text = ttk.Label(header, text=f"0/{PROMPT_COUNT} asked", foreground="#64748b")
        self.progress_text.grid(row=0, column=1, sticky="e")
        ttk.Label(
            progress_card,
            text="Personal draft tool — not an official Grand Chronology application",
            foreground="#7f1d1d",
        ).grid(row=1, column=0, sticky="w", pady=(2, 5))
        self.progress = ttk.Progressbar(progress_card, maximum=PROMPT_COUNT, value=0)
        self.progress.grid(row=2, column=0, sticky="ew")

        complete_style = ttk.Style(self)
        complete_style.configure("DraftCompleteBanner.TFrame", background="#ecfdf5")
        self.complete_banner = ttk.Frame(self.right, padding=8, style="DraftCompleteBanner.TFrame")
        self.complete_banner.grid(row=1, column=0, sticky="ew", pady=(8, 0))
        self.complete_banner.columnconfigure(0, weight=1)
        self.complete_title = ttk.Label(
            self.complete_banner,
            text="Grand Chronology draft sequence complete 🎉",
            font=("TkDefaultFont", 10, "bold"),
            background="#ecfdf5",
            foreground="#064e3b",
        )
        self.complete_title.grid(
            row=0,
            column=0,
            sticky="w",
        )
        ttk.Label(
            self.complete_banner,
            text="All six selected canonical prompts have been marked asked.",
            background="#ecfdf5",
            foreground="#064e3b",
        ).grid(row=1, column=0, sticky="w")
        buttons = ttk.Frame(self.complete_banner, style="DraftCompleteBanner.TFrame")
        buttons.grid(row=0, column=1, rowspan=2, sticky="e")
        ttk.Button(buttons, text="Dismiss", command=self.dismiss_complete).grid(row=0, column=0)
        ttk.Button(buttons, text="Start new run", command=self.start_new_run_keep_details).grid(
            row=0,
            column=1,
            padx=(6, 0),
        )
        self.complete_banner.grid_remove()

        current_card = ttk.Frame(self.right, borderwidth=1, relief="groove", padding=8)
        current_card.grid(row=2, column=0, sticky="nsew", pady=(8, 0))
        current_card.columnconfigure(0, weight=1)
        current_card.rowconfigure(1, weight=1)
        top = ttk.Frame(current_card)
        top.grid(row=0, column=0, sticky="ew")
        top.columnconfigure(0, weight=1)
        self.current_title = ttk.Label(top, text="Question 1", font=("TkDefaultFont", 11, "bold"))
        self.current_title.grid(row=0, column=0, sticky="w")
        self.topic_badge = ttk.Label(top, text="Topic: (x)", foreground="#64748b")
        self.topic_badge.grid(row=0, column=1, sticky="e")

        content_frame = ttk.Frame(current_card)
        content_frame.grid(row=1, column=0, sticky="nsew", pady=(8, 8))
        content_frame.columnconfigure(0, weight=1)
        content_frame.rowconfigure(0, weight=1)
        self.content_text = tk.Text(content_frame, wrap="word", font=("TkDefaultFont", 15), state="disabled")
        content_scroll = ttk.Scrollbar(content_frame, orient="vertical", command=self.content_text.yview)
        self.content_text.configure(yscrollcommand=content_scroll.set)
        self.content_text.grid(row=0, column=0, sticky="nsew")
        content_scroll.grid(row=0, column=1, sticky="ns")

        controls = ttk.Frame(current_card)
        controls.grid(row=2, column=0, sticky="ew")
        ttk.Button(controls, text="Copy", command=self.copy_current).grid(row=0, column=0)
        ttk.Button(controls, text="Mark asked & Next", command=self.mark_asked_next).grid(
            row=0,
            column=1,
            padx=(6, 0),
        )
        ttk.Button(controls, text="◀︎ Prev", command=lambda: self.jump_to(self.state_data.current_index - 1)).grid(
            row=0,
            column=2,
            padx=(16, 0),
        )
        ttk.Button(controls, text="Next ▶︎", command=lambda: self.jump_to(self.state_data.current_index + 1)).grid(
            row=0,
            column=3,
            padx=(6, 0),
        )

        checklist = ttk.Frame(self.right, borderwidth=1, relief="groove", padding=8)
        checklist.grid(row=3, column=0, sticky="ew", pady=(8, 0))
        self.grid_buttons: list[ttk.Button] = []
        for index, spec in enumerate(DRAFT_PROMPTS):
            button = ttk.Button(checklist, text=str(spec.canonical_id), width=4, command=lambda i=index: self.jump_to(i))
            button.grid(row=0, column=index, padx=4, pady=2)
            self.grid_buttons.append(button)

    def _build_menu(self) -> None:
        menu = tk.Menu(self)
        file_menu = tk.Menu(menu, tearoff=0)
        file_menu.add_command(label="Reset progress", command=self.reset_progress)
        file_menu.add_command(label="Hard reset", command=self.hard_reset)
        file_menu.add_separator()
        file_menu.add_command(label="Quit", command=self.on_close)
        menu.add_cascade(label="File", menu=file_menu)

        help_menu = tk.Menu(menu, tearoff=0)
        help_menu.add_command(
            label="About",
            command=lambda: messagebox.showinfo(
                "About",
                f"{APP_TITLE}\nVersion {APP_VERSION}\n\nPersonal, nonofficial Python/Tkinter tool.",
            ),
        )
        menu.add_cascade(label="Help", menu=help_menu)
        self.config(menu=menu)

    def _bind_keys(self) -> None:
        self.bind("<Return>", self._on_return)
        self.bind("<Left>", lambda _event: self.jump_to(self.state_data.current_index - 1))
        self.bind("<Right>", lambda _event: self.jump_to(self.state_data.current_index + 1))
        self.bind_all("<Command-c>", self._on_copy)
        self.bind_all("<Control-c>", self._on_copy)

    def _focus_is_editable(self) -> bool:
        return isinstance(self.focus_get(), (tk.Entry, ttk.Entry, tk.Text))

    def _on_return(self, _event) -> str | None:
        if self._focus_is_editable():
            return None
        self.mark_asked_next()
        return "break"

    def _on_copy(self, _event) -> str | None:
        if self._focus_is_editable():
            return None
        self.copy_current()
        return "break"

    def _cancel_scheduled_save(self) -> None:
        if self._save_after_id is None:
            return
        try:
            self.after_cancel(self._save_after_id)
        except tk.TclError:
            pass
        self._save_after_id = None

    def _schedule_save(self) -> None:
        if not self.persist:
            return
        self._cancel_scheduled_save()
        self._save_after_id = self.after(400, self._flush_scheduled_save)

    def _flush_scheduled_save(self) -> None:
        self._save_after_id = None
        self._persist_state(durable=False)

    def _save_now(self) -> None:
        if not self.persist:
            return
        self._cancel_scheduled_save()
        self._persist_state(durable=True)

    def _persist_state(self, *, durable: bool) -> bool:
        try:
            self.state_data.save(self.state_path, durable=durable)
        except OSError as error:
            if not self._save_warning_shown:
                self._save_warning_shown = True
                warning = (
                    "The Draft Runner could not save its personal settings and progress. "
                    "The official Grand Chronology Runner state was not affected.\n\n"
                    f"State path: {self.state_path}\n\n{error}"
                )
                try:
                    messagebox.showwarning("Draft Runner state not saved", warning)
                except tk.TclError:
                    print(f"[GC DRAFT RUNNER] {warning}", file=sys.stderr)
            return False
        self._save_warning_shown = False
        return True

    def on_details_changed(self) -> None:
        if not self._ui_ready:
            return
        for name in VAR_FIELDS:
            setattr(self.state_data, name, self.vars[name].get())
        self.state_data.custom_instructions_text = self._read_text(self.custom_instructions_text)
        self.state_data.more_about_text = self._read_text(self.more_about_text)
        self.state_data.include_numbering = bool(self.include_numbering_var.get())
        self._sync_enabled_fields()
        self.prompts_cache = build_prompts(self.state_data)
        self._schedule_save()
        self.render_all()

    @staticmethod
    def _read_text(widget: tk.Text) -> str:
        if str(widget.cget("state")) == "disabled":
            widget.configure(state="normal")
            value = widget.get("1.0", "end-1c")
            widget.configure(state="disabled")
            return value
        return widget.get("1.0", "end-1c")

    def copy_current(self) -> None:
        prompt = self.prompts_cache[self.state_data.current_index]
        if prompt.is_metadata and not session_selections_supported(self.state_data):
            messagebox.showwarning(
                "Select Model and Thinking Effort",
                "Prompt #35 was not copied. Select a supported Model and Thinking Effort. The saved selections have been retained until you replace them.",
            )
            return
        conversation_id = self.state_data.conversation_id
        if prompt.is_metadata and conversation_id and not is_canonical_conversation_id(conversation_id):
            messagebox.showwarning(
                "Invalid Conversation ID",
                "Prompt #35 was not copied. Enter the exact lowercase, hyphenated ChatGPT conversation UUID or clear the field to retain the nonfinal placeholder.",
            )
            return
        try:
            text = (build_q35_block(self.state_data, timestamp_line=build_timestamp_line())
                    if prompt.is_metadata else format_for_copy(prompt, self.state_data.include_numbering))
            self.clipboard_clear()
            self.clipboard_append(text)
            self.update()
            self.toast("Copied to clipboard")
        except Exception as error:
            messagebox.showwarning("Copy failed", str(error))

    def mark_asked_next(self) -> None:
        current_prompt = self.prompts_cache[self.state_data.current_index]
        if current_prompt.is_metadata and not session_selections_supported(self.state_data):
            messagebox.showwarning(
                "Select Model and Thinking Effort",
                "Prompt #35 cannot be marked complete until you select a supported Model and Thinking Effort. The saved selections have been retained until you replace them.",
            )
            return
        conversation_id = self.state_data.conversation_id
        if current_prompt.is_metadata and conversation_id and not is_canonical_conversation_id(conversation_id):
            messagebox.showwarning(
                "Invalid Conversation ID",
                "Prompt #35 cannot be marked complete while the supplied Conversation ID is invalid.",
            )
            return
        self.state_data.asked[self.state_data.current_index] = True
        self.state_data.current_index = min(self.state_data.current_index + 1, LAST_INDEX)
        self._save_now()
        self.render_all()

    def jump_to(self, index: int) -> None:
        self.state_data.current_index = max(0, min(LAST_INDEX, int(index)))
        self._save_now()
        self.render_all()

    def reset_progress(self) -> None:
        self.state_data.asked = [False] * PROMPT_COUNT
        self.state_data.current_index = 0
        self.state_data.complete_banner_dismissed = False
        self._save_now()
        self.render_all()
        self.toast("Progress reset")

    def start_new_run_keep_details(self) -> None:
        self.reset_progress()

    def hard_reset(self) -> None:
        self.state_data = RunnerState()
        self._sync_ui_from_state()
        self.prompts_cache = build_prompts(self.state_data)
        self._save_now()
        self.render_all()
        self.toast("Hard reset complete")

    def _sync_ui_from_state(self) -> None:
        prior_ready = self._ui_ready
        self._ui_ready = False
        try:
            for name in VAR_FIELDS:
                self.vars[name].set(getattr(self.state_data, name))
            self.include_numbering_var.set(self.state_data.include_numbering)
            for widget, value in (
                (self.custom_instructions_text, self.state_data.custom_instructions_text),
                (self.more_about_text, self.state_data.more_about_text),
            ):
                widget.configure(state="normal")
                widget.delete("1.0", "end")
                if value:
                    widget.insert("1.0", value)
            self._sync_enabled_fields()
            self._update_conversation_id_status()
        finally:
            self._ui_ready = prior_ready

    def dismiss_complete(self) -> None:
        self.state_data.complete_banner_dismissed = True
        self._save_now()
        self.render_complete_banner()

    def render_all(self) -> None:
        self.render_progress()
        self.render_complete_banner()
        self.render_current()
        self.render_grid()

    def render_progress(self) -> None:
        completed = sum(self.state_data.asked)
        self.progress_text.configure(text=f"{completed}/{PROMPT_COUNT} asked")
        self.progress.configure(value=completed)

    def render_complete_banner(self) -> None:
        show = all(self.state_data.asked) and not self.state_data.complete_banner_dismissed
        (self.complete_banner.grid if show else self.complete_banner.grid_remove)()

    def render_current(self) -> None:
        index = self.state_data.current_index
        prompt = self.prompts_cache[index]
        heading = "#35 Metadata Block" if prompt.is_metadata else f"Question {prompt.canonical_id}"
        self.current_title.configure(text=heading)
        self.topic_badge.configure(text=f"Topic: {self.state_data.topic or '(x)'}")
        text = format_for_copy(prompt, self.state_data.include_numbering)

        self.content_text.configure(state="normal")
        self.content_text.delete("1.0", "end")
        self.content_text.insert("1.0", text)
        self.content_text.configure(state="disabled")

    def render_grid(self) -> None:
        for index, button in enumerate(self.grid_buttons):
            canonical_id = DRAFT_PROMPTS[index].canonical_id
            marker = " ✓" if self.state_data.asked[index] else ""
            button.configure(text=f"{canonical_id}{marker}")

    def toast(self, message: str) -> None:
        self.title(f"{APP_WINDOW_TITLE} — {message}")
        self.after(1500, lambda: self.title(APP_WINDOW_TITLE))

    def on_close(self) -> None:
        try:
            self._save_now()
        finally:
            self.destroy()


def walk_widgets(widget: tk.Misc):
    for child in widget.winfo_children():
        yield child
        yield from walk_widgets(child)


def run_ui_smoke_checks(app: App) -> None:
    widgets = tuple(walk_widgets(app))
    label_order = [
        str(widget.cget("text"))
        for widget in walk_widgets(app.left)
        if isinstance(widget, ttk.Label)
    ]
    label_texts = set(label_order)
    assert not any(isinstance(widget, ttk.Combobox) for widget in widgets), (
        "Official-parity interface must not contain dropdown choice fields"
    )
    assert any(isinstance(widget, ttk.Radiobutton) for widget in widgets), (
        "Official-parity interface must contain radio-button choice groups"
    )
    assert len(app.grid_buttons) == PROMPT_COUNT
    assert tuple(button.cget("text") for button in app.grid_buttons) == tuple(
        str(canonical_id) for canonical_id in CANONICAL_PROMPT_IDS
    )
    assert app.current_title.cget("text") == "Question 1"
    assert app.progress_text.cget("text") == f"0/{PROMPT_COUNT} asked"
    assert app.complete_title.cget("text") == "Grand Chronology draft sequence complete 🎉"
    assert app.title() == APP_WINDOW_TITLE
    assert str(app.nickname_entry.cget("state")) == "disabled"
    assert str(app.occupation_entry.cget("state")) == "disabled"
    assert "Conversation ID (full ChatGPT UUID)" in label_texts
    assert app.conversation_id_status_lbl.cget("text") == (
        "Required before final use; Prompt #35 will show a nonfinal placeholder."
    )
    expected_order = (
        "MODEL", "THINKING EFFORT", "SETTINGS", "GENERAL", "LANGUAGE",
        "ENABLE DICTATION", "PERSONALIZATION", "CHATGPT MEMORY", "ENABLE MEMORY",
        "CUSTOM INSTRUCTIONS", "CHATGPT CUSTOM INSTRUCTIONS", "NICKNAME", "OCCUPATION",
        "MORE ABOUT YOU", "WRITING", "REFERENCE MY WRITING STYLE",
        "CHATGPT CHARACTERISTICS", "BASE STYLE AND TONE", "WARMTH", "ENTHUSIASM",
        "HEADERS AND LISTS", "EMOJI", "ADDITIONAL CHATGPT SETTINGS", "FAST ANSWERS",
        "SUGGESTED PROMPTS", "REFERENCE RECORD HISTORY", "WEB SEARCH", "CHATGPT VOICE",
        "LIBRARY SEARCH", "CONNECTOR SEARCH",
    )
    assert all(label in label_texts for label in expected_order)
    assert [label_order.index(label) for label in expected_order] == sorted(
        label_order.index(label) for label in expected_order
    )
    assert app.vars["language"].get() == "English"
    assert app.vars["reference_my_writing_style"].get() == "OFF"
    assert not ({"ICON COLOR", "APPEARANCE", "PET", "HIGHER INTELLIGENCE", "INTELLIGENCE",
                 "LEVEL", "CHARACTERISTICS", "MEMORY", "RECORD MODE", "ADVANCED", "CANVAS"}
                & label_texts)
    assert "REFERENCE SAVED MEMORIES" not in label_texts
    assert "REFERENCE BROWSER MEMORIES" not in label_texts
    assert "REFERENCE CHAT HISTORY" not in label_texts


    from unittest.mock import patch
    app.state_data.current_index = LAST_INDEX
    app.prompts_cache = build_prompts(app.state_data)
    app.render_current()
    preview = app.content_text.get("1.0", "end-1c")
    assert preview.endswith(TIMESTAMP_PLACEHOLDER)
    copied = []
    copy_button = next(widget for widget in widgets
                       if isinstance(widget, ttk.Button) and widget.cget("text") == "Copy")
    with patch.object(app, "clipboard_clear"), patch.object(app, "clipboard_append", side_effect=copied.append):
        copy_button.invoke()
        copy_button.invoke()
    assert len(copied) == 2
    assert all("\nTIMESTAMP: " in text and f"NOTES: {DRAFT_NOTES}" in text for text in copied)
    assert app.content_text.get("1.0", "end-1c") == preview

    app.vars["assistant_model"].set("Unlisted model")
    app.vars["intelligence_level"].set("Custom effort")
    assert app.state_data.assistant_model == "Unlisted model"
    assert app.state_data.intelligence_level == "Custom effort"
    for variable in (app.vars["assistant_model"], app.vars["intelligence_level"]):
        related = [widget for widget in widgets if isinstance(widget, ttk.Radiobutton)
                   and str(widget.cget("variable")) == str(variable)]
        assert related and not any(widget.instate(("selected",)) for widget in related)
    with patch.object(app, "clipboard_clear") as clear, patch.object(messagebox, "showwarning") as warning:
        copy_button.invoke()
    clear.assert_not_called()
    warning.assert_called_once()


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="Run embedded tests and exit.")
    parser.add_argument(
        "--ui-smoke-test",
        action="store_true",
        help="Construct and destroy the Tkinter interface without saving state.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {APP_VERSION}")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    try:
        run_self_tests()
    except AssertionError as error:
        print(f"[GC DRAFT RUNNER] Self-test failed: {error}", file=sys.stderr)
        return 2

    if args.self_test:
        return 0

    try:
        app = App(persist=not args.ui_smoke_test)
    except (tk.TclError, ValueError, OSError) as error:
        print(f"[GC DRAFT RUNNER] Launch failed: {error}", file=sys.stderr)
        return 3

    if args.ui_smoke_test:
        try:
            app.update_idletasks()
            run_ui_smoke_checks(app)
        except AssertionError as error:
            print(f"[GC DRAFT RUNNER] UI smoke test failed: {error}", file=sys.stderr)
            return 4
        finally:
            app.destroy()
        print("[GC DRAFT RUNNER] UI smoke test passed")
        return 0

    app.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
