#!/usr/bin/env python3
"""Personal, nonofficial Runner for selected Grand Chronology draft prompts.

Aligned with Grand Chronology Runner v3.0.0 on 2026-09-24.
Official source:
  /Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/gc_runner.py
Official source SHA-256 at derivation:
  2cc93cbc35a7d816d5067fc7b5fe74fac4d8da84bdc539a4dc15d8025e54c912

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
from dataclasses import asdict, dataclass, field
from pathlib import Path
from datetime import datetime, timezone
from email.utils import format_datetime
from zoneinfo import ZoneInfo
import tkinter as tk
from tkinter import messagebox, ttk


APP_TITLE = "Grand Chronology Draft Runner — Personal"
APP_VERSION = "0.8.0-personal"
APP_WINDOW_TITLE = f"{APP_TITLE} v{APP_VERSION}"
STATE_SCHEMA_VERSION = 6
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
    ("English (US)", "English (US)"),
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
ADVANCED_FIELDS: tuple[tuple[str, str], ...] = (
    ("adv_web_search", "WEB SEARCH"),
    ("adv_canvas", "CANVAS"),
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
    if name not in {"custom_instructions_text", "more_about_text"}
)


@dataclass
class RunnerState:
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
    language: str = "English (US)"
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
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                return None

            state = cls()
            for name in STATE_STRING_FIELDS:
                value = data.get(name)
                if isinstance(value, str):
                    setattr(state, name, value)

            if not isinstance(data.get("enable_memory"), str):
                legacy_memory_enabled = any(
                    isinstance(data.get(name), str)
                    and normalize_choice(data[name], TOGGLE_OPTIONS, DEFAULT_TOGGLE) == "ON"
                    for name in LEGACY_MEMORY_FIELDS
                )
                state.enable_memory = "ON" if legacy_memory_enabled else DEFAULT_TOGGLE

            profile_matches = data.get("profile_id") == PROFILE_ID
            asked = data.get("asked") if profile_matches else None
            if not isinstance(asked, list):
                asked = [False] * PROMPT_COUNT
            state.asked = [bool(value) for value in (asked + [False] * PROMPT_COUNT)[:PROMPT_COUNT]]

            state.current_index = int(data.get("current_index", 0)) if profile_matches else 0
            state.include_numbering = bool(data.get("include_numbering", False))
            state.complete_banner_dismissed = bool(data.get("complete_banner_dismissed", False))
            return normalize_state(state)
        except (OSError, TypeError, ValueError, json.JSONDecodeError):
            return None

    def save(self, path: Path, *, durable: bool = True) -> None:
        if path == OFFICIAL_STATE_PATH:
            raise ValueError("Refusing to overwrite the official Runner state.")

        temp_path: Path | None = None
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            payload = json.dumps(asdict(normalize_state(self)), ensure_ascii=False, indent=2)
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


def normalize_option(value: str, default: str) -> str:
    cleaned = (value or "").strip()
    return cleaned.upper() if cleaned else default


def normalize_choice(value: str, choices: ChoiceOptions, default: str) -> str:
    cleaned = normalize_option(value, default)
    valid_values = {option_value for option_value, _label in choices}
    return cleaned if cleaned in valid_values else default


def normalize_language(value: str) -> str:
    cleaned = (value or "").strip().upper()
    if cleaned == "AUTO-DETECT":
        return "Auto-detect"
    return "English (US)"


def normalize_model(value: str) -> str:
    cleaned = (value or "").strip()
    aliases = {
        "5.5": "GPT-5.5",
        "GPT-5.5": "GPT-5.5",
        "5.6": "GPT-5.6 Sol",
        "5.6 SOL": "GPT-5.6 Sol",
        "GPT-5.6": "GPT-5.6 Sol",
        "GPT-5.6 SOL": "GPT-5.6 Sol",
    }
    valid_models = {option_value for option_value, _label in ASSISTANT_MODEL_OPTIONS}
    return aliases.get(cleaned.upper(), cleaned if cleaned in valid_models else DEFAULT_ASSISTANT_MODEL)


def is_canonical_conversation_id(value: str) -> bool:
    """Return True only for the exact lowercase, hyphenated UUID representation."""
    return bool(CANONICAL_UUID_RE.fullmatch(value or ""))


def normalize_state(state: RunnerState) -> RunnerState:
    state.schema_version = STATE_SCHEMA_VERSION
    state.profile_id = PROFILE_ID
    state.assistant_model = normalize_model(state.assistant_model)
    state.intelligence_level = normalize_choice(
        state.intelligence_level,
        INTELLIGENCE_LEVEL_OPTIONS,
        DEFAULT_INTELLIGENCE_LEVEL,
    )
    state.appearance = normalize_choice(state.appearance, APPEARANCE_OPTIONS, DEFAULT_APPEARANCE)
    state.contrast = normalize_choice(state.contrast, CONTRAST_OPTIONS, DEFAULT_CONTRAST)
    state.accent_color = normalize_choice(
        state.accent_color,
        ACCENT_COLOR_OPTIONS,
        DEFAULT_ACCENT_COLOR,
    )
    state.language = normalize_language(state.language)
    state.higher_intelligence = normalize_choice(
        state.higher_intelligence,
        TOGGLE_OPTIONS,
        DEFAULT_HIGHER_INTELLIGENCE,
    )
    state.enable_dictation = normalize_choice(
        state.enable_dictation,
        TOGGLE_OPTIONS,
        DEFAULT_ENABLE_DICTATION,
    )
    state.base_style_tone = normalize_choice(state.base_style_tone, BASE_STYLE_OPTIONS, "DEFAULT")
    for name in ("warm", "enthusiastic", "headers_lists", "emoji"):
        setattr(state, name, normalize_choice(getattr(state, name), LEVEL_OPTIONS, "DEFAULT"))
    state.fast_answers = normalize_choice(state.fast_answers, TOGGLE_OPTIONS, DEFAULT_TOGGLE)
    state.suggested_prompts = normalize_choice(
        state.suggested_prompts,
        TOGGLE_OPTIONS,
        DEFAULT_TOGGLE,
    )
    state.custom_instructions_mode = normalize_choice(
        state.custom_instructions_mode,
        CUSTOM_OPTIONS,
        "NONE",
    )
    state.pet = normalize_choice(state.pet, PET_OPTIONS, DEFAULT_PET)
    state.nickname_mode = normalize_choice(state.nickname_mode, CUSTOM_OPTIONS, "NONE")
    state.occupation_mode = normalize_choice(state.occupation_mode, CUSTOM_OPTIONS, "NONE")
    state.more_about_mode = normalize_choice(state.more_about_mode, CUSTOM_OPTIONS, "NONE")
    for name in (
        "enable_memory",
        "reference_my_writing_style",
        "record_history",
        "adv_web_search",
        "adv_canvas",
        "adv_chatgpt_voice",
        "adv_library_search",
        "adv_connector_search",
    ):
        setattr(state, name, normalize_choice(getattr(state, name), TOGGLE_OPTIONS, DEFAULT_TOGGLE))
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
        if state.assistant_name
        else f"AI Name ({state.assistant_model})"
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
        "SETTINGS",
        "",
        "GENERAL",
        f"APPEARANCE: {state.appearance}",
        f"CONTRAST: {state.contrast}",
        f"ACCENT COLOR: {state.accent_color}",
        f"LANGUAGE: {normalize_option(state.language, 'ENGLISH (US)')}",
        f"HIGHER INTELLIGENCE: {state.higher_intelligence}",
        f"ENABLE DICTATION: {state.enable_dictation}",
        "",
        "INTELLIGENCE",
        f"MODEL: {state.assistant_model}",
        f"LEVEL: {state.intelligence_level}",
        "",
        "PERSONALIZATION",
        f"BASE STYLE AND TONE: {state.base_style_tone}",
        "",
        "CHARACTERISTICS",
        f"WARM: {state.warm}",
        f"ENTHUSIASTIC: {state.enthusiastic}",
        f"HEADERS & LISTS: {state.headers_lists}",
        f"EMOJI: {state.emoji}",
        f"FAST ANSWERS: {state.fast_answers}",
        f"SUGGESTED PROMPTS: {state.suggested_prompts}",
        "",
    ]
    lines.extend(format_multiline_field("CUSTOM INSTRUCTIONS", custom_instructions))
    lines.extend(
        [
            "",
            f"PET: {state.pet}",
            "",
            "ABOUT YOU",
            f"NICKNAME: {nickname}",
            f"OCCUPATION: {occupation}",
        ]
    )
    lines.extend(format_multiline_field("MORE ABOUT YOU", more_about))
    lines.extend(
        [
            "",
            "MEMORY",
            f"ENABLE MEMORY: {state.enable_memory}",
            "",
            "WRITING",
            f"REFERENCE MY WRITING STYLE: {state.reference_my_writing_style}",
            "",
            "RECORD MODE",
            f"REFERENCE RECORD HISTORY: {state.record_history}",
            "",
            "ADVANCED",
            *[f"{label}: {getattr(state, name)}" for name, label in ADVANCED_FIELDS],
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
    synthetic_conversation_id = "aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee"
    expected_templates = (
        "What is x?",
        "Could you please explain x in depth?",
        "Could you please provide a timeline of x?",
        "What is the historiography of x?",
        "Could you please provide a timeline of the historiography of x?",
    )
    assert PROMPT_COUNT == 6
    assert CANONICAL_PROMPT_IDS == (1, 2, 14, 30, 31, 35)
    assert tuple(spec.template for spec in DRAFT_PROMPTS[:-1]) == expected_templates
    assert DRAFT_PROMPTS[-1].is_metadata
    assert DRAFT_PROMPTS[-1].template is None
    assert STATE_PATH != OFFICIAL_STATE_PATH
    assert STATE_PATH.name == ".grand_chronology_draft_runner_state.json"
    assert STATE_SCHEMA_VERSION == 6
    assert RunnerState().conversation_id == ""
    assert "icon_color" not in STATE_STRING_FIELDS
    assert "icon_color" not in asdict(RunnerState())
    assert RunnerState().suggested_prompts == DEFAULT_TOGGLE
    assert RunnerState().reference_my_writing_style == DEFAULT_TOGGLE
    for value in ("OFF", "ON"):
        writing_state = RunnerState(reference_my_writing_style=value)
        writing_lines = build_q35_block(writing_state).splitlines()
        start = writing_lines.index("MEMORY")
        assert writing_lines[start:start + 9] == [
            "MEMORY", "ENABLE MEMORY: OFF", "",
            "WRITING", f"REFERENCE MY WRITING STYLE: {value}", "",
            "RECORD MODE", "REFERENCE RECORD HISTORY: OFF", "",
        ]
    assert RunnerState().enable_memory == DEFAULT_TOGGLE
    assert RunnerState().adv_library_search == DEFAULT_TOGGLE

    state = RunnerState(
        topic="the Big Bang",
        conversation_title="BIG BANG",
        ai_generated_title="Big Bang Explained",
        conversation_id=synthetic_conversation_id,
        adv_library_search="ON",
    )
    prompts = build_prompts(state)
    assert len(prompts) == PROMPT_COUNT
    assert prompts[0].text == "What is the Big Bang?"
    assert prompts[2].text == "Could you please provide a timeline of the Big Bang?"
    assert prompts[3].text == "What is the historiography of the Big Bang?"
    assert "x" not in prompts[4].text
    assert replace_x_with_topic("index", "TOPIC") == "index"
    assert replace_x_with_topic("What is x?", r"C:\\X") == r"What is C:\\X?"

    q35 = prompts[-1].text
    q35_lines = q35.splitlines()
    assert q35.startswith("[BIG BANG]\n\nAI-GENERATED TITLE: \"Big Bang Explained\"")
    q35_nonempty = [line for line in q35_lines if line]
    title_index = q35_nonempty.index('AI-GENERATED TITLE: "Big Bang Explained"')
    assert q35_nonempty[title_index + 1] == f"CONVERSATION ID: {synthetic_conversation_id}"
    assert q35_nonempty[title_index + 2] == f"ASSISTANT: ChatGPT ({DEFAULT_ASSISTANT_MODEL})"
    assert q35.count(f"NOTES: {DRAFT_NOTES}") == 1
    assert q35_lines[-1] == TIMESTAMP_PLACEHOLDER
    assert "DRAFT STATUS" not in q35
    assert "NONCANONICAL FINAL DRAFT PROMPT" not in q35
    assert "UNSUBMITTED CANONICAL PROMPTS" not in q35
    general_index = q35_lines.index("GENERAL")
    assert q35_lines[general_index + 1 : general_index + 7] == [
        "APPEARANCE: SYSTEM",
        "CONTRAST: SYSTEM",
        "ACCENT COLOR: DEFAULT",
        "LANGUAGE: ENGLISH (US)",
        "HIGHER INTELLIGENCE: ON",
        "ENABLE DICTATION: OFF",
    ]
    assert "ICON COLOR" not in q35
    assert q35_lines[q35_lines.index("FAST ANSWERS: OFF") + 1] == "SUGGESTED PROMPTS: OFF"
    assert "ENABLE MEMORY: OFF" in q35_lines
    assert "REFERENCE SAVED MEMORIES: OFF" not in q35_lines
    assert "REFERENCE BROWSER MEMORIES: OFF" not in q35_lines
    assert "REFERENCE CHAT HISTORY: OFF" not in q35_lines
    assert q35_lines[q35_lines.index("ADVANCED") + 1 : q35_lines.index("ADVANCED") + 6] == [
        "WEB SEARCH: OFF",
        "CANVAS: OFF",
        "CHATGPT VOICE: OFF",
        "LIBRARY SEARCH: ON",
        "CONNECTOR SEARCH: OFF",
    ]
    assert q35.index("ADVANCED") < q35.index("NOTES:") < q35.index(TIMESTAMP_PLACEHOLDER)

    placeholder_q35 = build_q35_block(RunnerState())
    assert f"CONVERSATION ID: {CONVERSATION_ID_PLACEHOLDER}" in placeholder_q35
    assert is_canonical_conversation_id(synthetic_conversation_id)
    assert not is_canonical_conversation_id(synthetic_conversation_id.upper())
    assert not is_canonical_conversation_id(f" {synthetic_conversation_id}")
    invalid_conversation_id = "NOT-A-UUID"
    invalid_q35 = build_q35_block(RunnerState(conversation_id=invalid_conversation_id))
    assert f"CONVERSATION ID: {invalid_conversation_id}" in invalid_q35
    assert not is_canonical_conversation_id(invalid_conversation_id)

    invalid_state = RunnerState(
        conversation_id=invalid_conversation_id,
        current_index=LAST_INDEX,
    )
    fake_app = type("FakeDraftApp", (), {})()
    fake_app.state_data = invalid_state
    fake_app.prompts_cache = build_prompts(invalid_state)
    warnings: list[tuple[str, str]] = []
    original_showwarning = messagebox.showwarning
    messagebox.showwarning = lambda title, text: warnings.append((title, text))
    try:
        App.copy_current(fake_app)
        App.mark_asked_next(fake_app)
    finally:
        messagebox.showwarning = original_showwarning
    assert len(warnings) == 2
    assert invalid_state.asked[LAST_INDEX] is False

    assert format_for_copy(prompts[2], True).startswith("14. ")
    assert format_for_copy(prompts[-1], True) == q35

    with tempfile.TemporaryDirectory(prefix="gc-draft-runner-test-") as temporary_dir:
        state_path = Path(temporary_dir) / "state.json"
        state.asked = [True, False, True, False, False, False]
        state.current_index = 2
        state.save(state_path)
        loaded = RunnerState.load(state_path)
        assert loaded is not None
        assert loaded.profile_id == PROFILE_ID
        assert loaded.schema_version == STATE_SCHEMA_VERSION
        assert loaded.asked == state.asked
        assert loaded.current_index == 2
        assert loaded.conversation_id == synthetic_conversation_id
        assert loaded.adv_library_search == "ON"
        assert len(loaded.asked) == PROMPT_COUNT

        legacy_writing = asdict(state)
        legacy_writing["schema_version"] = 5
        legacy_writing.pop("reference_my_writing_style")
        state_path.write_text(json.dumps(legacy_writing), encoding="utf-8")
        writing_loaded = RunnerState.load(state_path)
        assert writing_loaded is not None
        assert writing_loaded.reference_my_writing_style == "OFF"
        assert writing_loaded.schema_version == STATE_SCHEMA_VERSION
        assert json.loads(state_path.read_text()) == legacy_writing
        expected_state = asdict(writing_loaded)
        for value in ("ON", "OFF"):
            writing_loaded.reference_my_writing_style = value
            writing_loaded.save(state_path)
            writing_loaded = RunnerState.load(state_path)
            assert writing_loaded is not None
            expected_state["reference_my_writing_style"] = value
            assert asdict(writing_loaded) == expected_state

        legacy_base = {
            "schema_version": 1,
            "profile_id": PROFILE_ID,
            "topic": "preserved topic",
            "custom_instructions_mode": "NONE",
            "custom_instructions_text": "Preserve this text.",
            "occupation_mode": "NONE",
            "occupation_text": "Preserve this disabled occupation.",
            "more_about_mode": "NONE",
            "more_about_text": "Preserve this disabled profile text.",
            "asked": [True, False, True, False, False, False],
            "current_index": 2,
        }

        for legacy_field in LEGACY_MEMORY_FIELDS:
            state_path.write_text(
                json.dumps({**legacy_base, legacy_field: "ON"}),
                encoding="utf-8",
            )
            migrated = RunnerState.load(state_path)
            assert migrated is not None
            assert migrated.enable_memory == "ON"
            assert migrated.topic == "preserved topic"
            assert migrated.custom_instructions_mode == "NONE"
            assert migrated.custom_instructions_text == "Preserve this text."
            assert migrated.occupation_text == "Preserve this disabled occupation."
            assert migrated.more_about_text == "Preserve this disabled profile text."
            assert migrated.conversation_id == ""
            assert migrated.adv_library_search == "OFF"
            assert migrated.asked == legacy_base["asked"]
            assert migrated.current_index == 2

        state_path.write_text(json.dumps(legacy_base), encoding="utf-8")
        migrated_off = RunnerState.load(state_path)
        assert migrated_off is not None
        assert migrated_off.enable_memory == "OFF"

        state_path.write_text(
            json.dumps(
                {
                    **legacy_base,
                    "schema_version": 4,
                    "icon_color": "PURPLE",
                    "conversation_id": synthetic_conversation_id,
                    "adv_library_search": "ON",
                }
            ),
            encoding="utf-8",
        )
        migrated_schema_4 = RunnerState.load(state_path)
        assert migrated_schema_4 is not None
        assert migrated_schema_4.schema_version == STATE_SCHEMA_VERSION
        assert migrated_schema_4.topic == "preserved topic"
        assert migrated_schema_4.custom_instructions_text == "Preserve this text."
        assert migrated_schema_4.occupation_text == "Preserve this disabled occupation."
        assert migrated_schema_4.more_about_text == "Preserve this disabled profile text."
        assert migrated_schema_4.conversation_id == synthetic_conversation_id
        assert migrated_schema_4.adv_library_search == "ON"
        assert migrated_schema_4.asked == legacy_base["asked"]
        assert migrated_schema_4.current_index == 2
        assert "icon_color" not in asdict(migrated_schema_4)
        migrated_schema_4.save(state_path)
        migrated_schema_4_payload = json.loads(state_path.read_text(encoding="utf-8"))
        assert migrated_schema_4_payload["schema_version"] == STATE_SCHEMA_VERSION
        assert migrated_schema_4_payload["topic"] == "preserved topic"
        assert migrated_schema_4_payload["conversation_id"] == synthetic_conversation_id
        assert migrated_schema_4_payload["adv_library_search"] == "ON"
        assert "icon_color" not in migrated_schema_4_payload

        state_path.write_text(
            json.dumps(
                {
                    **legacy_base,
                    "enable_memory": "OFF",
                    "memory_saved": "ON",
                    "suggested_prompts": "ON",
                }
            ),
            encoding="utf-8",
        )
        explicit_current = RunnerState.load(state_path)
        assert explicit_current is not None
        assert explicit_current.enable_memory == "OFF"
        assert explicit_current.suggested_prompts == "ON"
        explicit_current.save(state_path)
        saved_payload = json.loads(state_path.read_text(encoding="utf-8"))
        assert saved_payload["schema_version"] == STATE_SCHEMA_VERSION
        assert saved_payload["enable_memory"] == "OFF"
        assert saved_payload["suggested_prompts"] == "ON"
        assert saved_payload["conversation_id"] == ""
        assert saved_payload["adv_library_search"] == "OFF"
        assert "icon_color" not in saved_payload
        assert all(field not in saved_payload for field in LEGACY_MEMORY_FIELDS)

        state_path.write_text(
            json.dumps({"profile_id": "different-profile", "asked": [True] * 35}),
            encoding="utf-8",
        )
        mismatched = RunnerState.load(state_path)
        assert mismatched is not None
        assert mismatched.asked == [False] * PROMPT_COUNT
        assert mismatched.current_index == 0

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

        self._section_header(self.left, row, "SETTINGS")
        row += 1
        self._section_header(self.left, row, "GENERAL")
        row += 1
        self._radio_group(self.left, row, "APPEARANCE", self.vars["appearance"], APPEARANCE_OPTIONS, per_row=3)
        row += 1
        self._radio_group(self.left, row, "CONTRAST", self.vars["contrast"], CONTRAST_OPTIONS, per_row=3)
        row += 1
        self._radio_group(
            self.left,
            row,
            "ACCENT COLOR",
            self.vars["accent_color"],
            ACCENT_COLOR_OPTIONS,
            per_row=3,
        )
        row += 1
        self._radio_group(self.left, row, "LANGUAGE", self.vars["language"], LANGUAGE_OPTIONS, per_row=2)
        row += 1
        self._radio_group(
            self.left,
            row,
            "HIGHER INTELLIGENCE",
            self.vars["higher_intelligence"],
            TOGGLE_OPTIONS,
            per_row=2,
        )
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

        self._section_header(self.left, row, "INTELLIGENCE")
        row += 1
        self._radio_group(
            self.left,
            row,
            "MODEL",
            self.vars["assistant_model"],
            ASSISTANT_MODEL_OPTIONS,
            per_row=2,
        )
        row += 1
        self._radio_group(
            self.left,
            row,
            "LEVEL",
            self.vars["intelligence_level"],
            INTELLIGENCE_LEVEL_OPTIONS,
            per_row=3,
        )
        row += 1

        self._section_header(self.left, row, "PERSONALIZATION")
        row += 1
        self._radio_group(
            self.left,
            row,
            "BASE STYLE AND TONE",
            self.vars["base_style_tone"],
            BASE_STYLE_OPTIONS,
            per_row=4,
        )
        row += 1

        self._section_header(self.left, row, "CHARACTERISTICS")
        row += 1
        for field_name, label in (
            ("warm", "WARM"),
            ("enthusiastic", "ENTHUSIASTIC"),
            ("headers_lists", "HEADERS & LISTS"),
            ("emoji", "EMOJI"),
        ):
            self._radio_group(self.left, row, label, self.vars[field_name], LEVEL_OPTIONS, per_row=3)
            row += 1
        self._radio_group(
            self.left,
            row,
            "FAST ANSWERS",
            self.vars["fast_answers"],
            TOGGLE_OPTIONS,
            per_row=2,
        )
        row += 1
        self._radio_group(
            self.left,
            row,
            "SUGGESTED PROMPTS",
            self.vars["suggested_prompts"],
            TOGGLE_OPTIONS,
            per_row=2,
        )
        row += 1

        self.custom_instructions_text = self._radio_with_text(
            self.left,
            row,
            "CUSTOM INSTRUCTIONS",
            self.vars["custom_instructions_mode"],
            self.state_data.custom_instructions_text,
        )
        row += 1

        self._radio_group(self.left, row, "PET", self.vars["pet"], PET_OPTIONS, per_row=3)
        row += 1

        self._section_header(self.left, row, "ABOUT YOU")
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

        self._section_header(self.left, row, "MEMORY")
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

        self._section_header(self.left, row, "WRITING")
        row += 1
        self._radio_group(
            self.left, row, "REFERENCE MY WRITING STYLE",
            self.vars["reference_my_writing_style"], TOGGLE_OPTIONS, per_row=2,
        )
        row += 1

        self._section_header(self.left, row, "RECORD MODE")
        row += 1
        self._radio_group(
            self.left,
            row,
            "REFERENCE RECORD HISTORY",
            self.vars["record_history"],
            TOGGLE_OPTIONS,
            per_row=2,
        )
        row += 1

        self._section_header(self.left, row, "ADVANCED")
        row += 1
        for field_name, label in ADVANCED_FIELDS:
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
    label_texts = {
        str(widget.cget("text"))
        for widget in widgets
        if isinstance(widget, ttk.Label)
    }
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
    assert "SUGGESTED PROMPTS" in label_texts
    assert "ENABLE MEMORY" in label_texts
    assert "WRITING" in label_texts
    assert "REFERENCE MY WRITING STYLE" in label_texts
    assert app.vars["reference_my_writing_style"].get() == "OFF"
    assert "ICON COLOR" not in label_texts
    assert "LIBRARY SEARCH" in label_texts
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
    except (tk.TclError, ValueError) as error:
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
