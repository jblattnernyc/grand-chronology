#!/usr/bin/env python3
# gc_runner.py
# Grand Chronology Runner (current release).

from __future__ import annotations

import json
import os
import re
import sys
import tempfile
from dataclasses import dataclass, asdict, field, fields
from datetime import datetime, timezone
from email.utils import format_datetime
from zoneinfo import ZoneInfo
from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox

APP_TITLE = "Grand Chronology Runner"
APP_VERSION = "4.0.0"
APP_WINDOW_TITLE = f"{APP_TITLE} v{APP_VERSION}"
STATE_PATH = Path.home() / ".grand_chronology_state.json"
DEFAULT_ASSISTANT_MODEL = "GPT-5.6 Sol"
DEFAULT_INTELLIGENCE_LEVEL = "High"
TIMESTAMP_PLACEHOLDER = "(TIMESTAMP GENERATED WHEN PROMPT #35 IS COPIED)"
CONVERSATION_ID_PLACEHOLDER = "(ENTER FULL CHATGPT CONVERSATION UUID HERE)"
CANONICAL_UUID_RE = re.compile(
    r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
)
ASSISTANT_MODEL_OPTIONS = [
    ("GPT-5.5", "GPT-5.5"),
    ("GPT-5.6 Sol", "GPT-5.6 Sol"),
]
INTELLIGENCE_LEVEL_OPTIONS = [
    ("INSTANT", "Instant"),
    ("MEDIUM", "Medium"),
    ("HIGH", "High"),
]
DEFAULT_TOGGLE = "OFF"
DEFAULT_HIGHER_INTELLIGENCE = "ON"
DEFAULT_ENABLE_DICTATION = "OFF"
DEFAULT_APPEARANCE = "SYSTEM"
DEFAULT_CONTRAST = "SYSTEM"
DEFAULT_ACCENT_COLOR = "DEFAULT"
DEFAULT_PET = "DEFAULT"
LEGACY_MEMORY_FIELDS = ("memory_saved", "memory_browser", "memory_chat")
SEARCH_VOICE_FIELDS: list[tuple[str, str]] = [
    ("adv_web_search", "WEB SEARCH"),
    ("adv_chatgpt_voice", "CHATGPT VOICE"),
    ("adv_library_search", "LIBRARY SEARCH"),
    ("adv_connector_search", "CONNECTOR SEARCH"),
]

# ---- Fixed GC template (exact wording; x -> topic for Q1–Q34) ----------------
GC_QUESTIONS_BASE: list[str] = [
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

BASE_STYLE_OPTIONS = [
    ("DEFAULT", "Default"),
    ("PROFESSIONAL", "Professional"),
    ("FRIENDLY", "Friendly"),
    ("CANDID", "Candid"),
    ("QUIRKY", "Quirky"),
    ("EFFICIENT", "Efficient"),
    ("NERDY", "Nerdy"),
    ("CYNICAL", "Cynical"),
]
LEVEL_OPTIONS = [
    ("DEFAULT", "Default"),
    ("LESS", "Less"),
    ("MORE", "More"),
]
TOGGLE_OPTIONS = [
    ("OFF", "Off"),
    ("ON", "On"),
]
CUSTOM_OPTIONS = [
    ("NONE", "None"),
    ("CUSTOM", "Custom"),
]
LANGUAGE_OPTIONS = [
    ("Auto-detect", "Auto-detect"),
    ("English", "English"),
]
APPEARANCE_OPTIONS = [
    ("SYSTEM", "System"),
    ("DARK", "Dark"),
    ("LIGHT", "Light"),
]
CONTRAST_OPTIONS = [
    ("SYSTEM", "System"),
    ("MEDIUM", "Medium"),
    ("INCREASED", "Increased"),
]
ACCENT_COLOR_OPTIONS = [
    ("DEFAULT", "Default"),
    ("BLUE", "Blue"),
    ("GREEN", "Green"),
    ("YELLOW", "Yellow"),
    ("PINK", "Pink"),
    ("ORANGE", "Orange"),
    ("PURPLE", "Purple"),
]
PET_OPTIONS = [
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
]
VALID_APPEARANCES = {value for value, _label in APPEARANCE_OPTIONS}
VALID_CONTRASTS = {value for value, _label in CONTRAST_OPTIONS}
VALID_ACCENT_COLORS = {value for value, _label in ACCENT_COLOR_OPTIONS}
VALID_PETS = {value for value, _label in PET_OPTIONS}

# ------------------------------------------------------------------------------
# State & helpers
# ------------------------------------------------------------------------------
@dataclass
class RunnerState:
    session_profile: str = "CHATGPT"
    ollama_runtime: str = "Ollama"
    ollama_model: str = ""
    ollama_api_endpoint: str = ""
    extra_state: dict = field(default_factory=dict)
    conversation_title: str = ""
    ai_generated_title: str = ""
    conversation_id: str = ""
    topic: str = ""
    assistant_name: str = "ChatGPT"
    assistant_model: str = DEFAULT_ASSISTANT_MODEL
    # Keep the legacy key for saved-state compatibility; UI/output use Thinking effort.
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
    asked: list[bool] = field(default_factory=lambda: [False] * 35)
    current_index: int = 0
    complete_banner_dismissed: bool = False

    @staticmethod
    def load(path: Path) -> "RunnerState | None":
        if not path.exists():
            return None
        # Never recover a malformed file by silently starting and autosaving defaults.
        # Unknown keys and retired settings remain available for lossless resaving.
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("Runner state must be a JSON object; the file was not changed.")
        defaults = RunnerState()
        known = {item.name for item in fields(RunnerState)} - {"extra_state"}
        values = {key: value for key, value in data.items() if key in known}
        for key, value in values.items():
            expected = getattr(defaults, key)
            if type(value) is not type(expected):
                raise ValueError(f"Invalid state field type: {key}; the file was not changed.")
        for key in ("custom_instructions_mode", "nickname_mode", "occupation_mode", "more_about_mode"):
            if values.get(key, "NONE") not in {"NONE", "CUSTOM"}:
                raise ValueError(f"Unrecognized inclusion mode: {key}; the file was not changed.")
        if "asked" in values and (len(values["asked"]) != 35 or
                                  any(type(v) is not bool for v in values["asked"])):
            raise ValueError("Invalid saved progress; the file was not changed.")
        if not 0 <= values.get("current_index", 0) <= 34:
            raise ValueError("Invalid saved prompt index; the file was not changed.")
        if values.get("session_profile", "CHATGPT") not in {"CHATGPT", "LOCAL_OLLAMA"}:
            raise ValueError("Unrecognized session profile; the file was not changed.")
        if "enable_memory" not in data:
            legacy = [data[key] for key in LEGACY_MEMORY_FIELDS if key in data]
            if any(not isinstance(v, str) or v.upper() not in {"ON", "OFF"} for v in legacy):
                raise ValueError("Unrecognized legacy memory value; the file was not changed.")
            values["enable_memory"] = "ON" if any(v.upper() == "ON" for v in legacy) else DEFAULT_TOGGLE
        # Even an unknown persisted key named extra_state is retained as data;
        # the in-memory container is not a reserved key in the saved format.
        extras = {key: value for key, value in data.items() if key not in known}
        return RunnerState(**values, extra_state=extras)

    def save(self, path: Path, *, durable: bool = True) -> None:
        temp_path: Path | None = None
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            data = asdict(self)
            extras = data.pop("extra_state")
            payload = json.dumps({**extras, **data}, ensure_ascii=False, indent=2)
            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=path.parent,
                prefix=f".{path.name}.",
                suffix=".tmp",
                delete=False,
            ) as tmp:
                temp_path = Path(tmp.name)
                tmp.write(payload)
                tmp.flush()
                if durable:
                    os.fsync(tmp.fileno())
            os.replace(temp_path, path)
            temp_path = None
        except Exception as e:
            print("[WARN] Failed to save state:", e, file=sys.stderr)
        finally:
            if temp_path is not None:
                try:
                    temp_path.unlink(missing_ok=True)
                except OSError:
                    pass


def to_upper_topic(topic: str) -> str:
    return (topic or "").strip().upper()


def replace_x_with_topic(s: str, topic: str) -> str:
    # Replace standalone lowercase 'x' with the topic (do not touch 'index', etc.)
    if not topic:
        return s
    return re.sub(r"\bx\b", lambda _m: topic, s)


def normalize_option(value: str, default: str) -> str:
    cleaned = (value or "").strip()
    return cleaned.upper() if cleaned else default


def normalize_choice(value: str, valid_values: set[str], default: str) -> str:
    normalized = normalize_option(value, default)
    return normalized if normalized in valid_values else default


def normalize_assistant_model(value: str) -> str:
    """Compatibility entry point: never replace a recorded model selection."""
    return value


def format_assistant_model_metadata(value: str) -> str:
    return value


def normalize_intelligence_level(value: str) -> str:
    """The legacy state key now records Thinking effort, without coercion."""
    return value


def normalize_language(value: str, default: str = "English") -> str:
    return value


def is_canonical_conversation_id(value: str) -> bool:
    """Return True only for the exact lowercase, hyphenated UUID representation."""
    return bool(CANONICAL_UUID_RE.fullmatch(value or ""))


def pick_single_line_value(mode: str, text: str) -> str:
    cleaned = (text or "").strip()
    if mode != "CUSTOM" or not cleaned:
        return "NONE"
    return cleaned


def pick_multi_line_value(mode: str, text: str) -> str:
    cleaned = (text or "").rstrip()
    if mode != "CUSTOM" or not cleaned:
        return "NONE"
    return cleaned


def format_multiline_field(label: str, value: str) -> list[str]:
    if not value:
        return [f"{label}: NONE"]
    lines = value.splitlines()
    out = [f"{label}: {lines[0]}"]
    out.extend(lines[1:])
    return out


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
    header_text = (state.conversation_title or "").strip() or to_upper_topic(state.topic) or "TOPIC OF CONVERSATION"
    assistant_model = normalize_assistant_model(state.assistant_model)
    assistant_model_metadata = format_assistant_model_metadata(assistant_model)
    intelligence_level = normalize_intelligence_level(state.intelligence_level)
    assistant_text = (
        f"{state.assistant_name} ({assistant_model_metadata})"
        if (state.assistant_name and assistant_model_metadata)
        else (state.assistant_name or "AI Name (Model Name)")
    )
    developer_text = state.developer_name or "Name of organization behind AI model"
    user_text = state.user_name or "User Name"

    conversation_id = getattr(state, "conversation_id", "")
    if not isinstance(conversation_id, str) or not conversation_id:
        conversation_id = CONVERSATION_ID_PLACEHOLDER

    lines = [
        f"[{header_text}]",
        "",
        f'AI-GENERATED TITLE: "{(state.ai_generated_title or "").strip() or "(ENTER AI-GENERATED CONVERSATION TITLE HERE)"}"',
        "",
        f"CONVERSATION ID: {conversation_id}",
        "",
        f"ASSISTANT: {assistant_text}",
        "",
        f"DEVELOPER: {developer_text}",
        "",
        f"USER: {user_text}",
        "",
    ]

    if state.session_profile == "LOCAL_OLLAMA":
        # Preserve the approved exception without imposing Plus settings.
        lines = [f"[{header_text}]", "", "SESSION PROFILE: LOCAL_OLLAMA", "",
                 f"ASSISTANT: {state.assistant_name}", "", f"DEVELOPER: {developer_text}", "",
                 f"USER: {user_text}", "", "LOCAL RUNTIME",
                 f"RUNTIME: {state.ollama_runtime}", f"MODEL: {state.ollama_model}",
                 f"LOCAL API ENDPOINT: {state.ollama_api_endpoint}", "", timestamp_line]
        return "\n".join(lines)

    lines.extend([
        f"MODEL: {assistant_model_metadata}",
        f"THINKING EFFORT: {intelligence_level}", "",
        "SETTINGS", "", "GENERAL",
        f"LANGUAGE: {state.language}", f"ENABLE DICTATION: {state.enable_dictation}", "",
        "PERSONALIZATION", "", "CHATGPT MEMORY", f"ENABLE MEMORY: {state.enable_memory}", "",
        "CUSTOM INSTRUCTIONS",
    ])
    lines += format_multiline_field("CHATGPT CUSTOM INSTRUCTIONS", pick_multi_line_value(
        state.custom_instructions_mode, state.custom_instructions_text))
    lines += [f"NICKNAME: {pick_single_line_value(state.nickname_mode, state.nickname_text)}",
              f"OCCUPATION: {pick_single_line_value(state.occupation_mode, state.occupation_text)}"]
    lines += format_multiline_field("MORE ABOUT YOU", pick_multi_line_value(state.more_about_mode, state.more_about_text))
    lines += ["", "WRITING", f"REFERENCE MY WRITING STYLE: {state.reference_my_writing_style}", "",
              "CHATGPT CHARACTERISTICS", f"BASE STYLE AND TONE: {state.base_style_tone}",
              f"WARMTH: {state.warm}", f"ENTHUSIASM: {state.enthusiastic}",
              f"HEADERS AND LISTS: {state.headers_lists}", f"EMOJI: {state.emoji}", "",
              "ADDITIONAL CHATGPT SETTINGS", f"FAST ANSWERS: {state.fast_answers}",
              f"SUGGESTED PROMPTS: {state.suggested_prompts}",
              f"REFERENCE RECORD HISTORY: {state.record_history}",
              *[f"{label}: {getattr(state, key)}" for key, label in SEARCH_VOICE_FIELDS],
              "", timestamp_line]

    return "\n".join(lines)


def build_questions(state: RunnerState) -> list[str]:
    first34 = [replace_x_with_topic(q, state.topic or "x") for q in GC_QUESTIONS_BASE]
    q35 = build_q35_block(state)
    return first34 + [q35]


# --------------------------- Self-tests (console) ------------------------------
def run_self_tests() -> None:
    assert len(GC_QUESTIONS_BASE) == 34
    assert replace_x_with_topic("What is x?", "Big Bang") == "What is Big Bang?"
    assert replace_x_with_topic("index", "TOPIC") == "index"
    assert len(build_questions(RunnerState())) == 35
    block = build_q35_block(RunnerState(assistant_model="Unlisted model", intelligence_level="Custom effort"))
    assert "MODEL: Unlisted model" in block and "THINKING EFFORT: Custom effort" in block
    assert "HIGHER INTELLIGENCE:" not in block and "CANVAS:" not in block
    assert block.endswith(TIMESTAMP_PLACEHOLDER)
    print("[GC] Self-tests passed")

# GUI
# ------------------------------------------------------------------------------
class App(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self._ui_ready = False
        self._save_after_id: str | None = None
        self.title(APP_WINDOW_TITLE)
        self.geometry("1100x900")
        self.minsize(950, 620)

        # Styles (subtle, native-friendly)
        style = ttk.Style(self)
        # On macOS "aqua" is default; keep native look with a few tweaks.
        self._entry_bg = style.lookup("TEntry", "fieldbackground") or self.cget("background")
        entry_fg = style.lookup("TEntry", "foreground") or style.lookup("TLabel", "foreground") or "#000000"
        entry_fg_disabled = (
            style.lookup("TEntry", "foreground", ("disabled",))
            or style.lookup("TLabel", "foreground", ("disabled",))
            or entry_fg
        )
        entry_bg_disabled = style.lookup("TEntry", "fieldbackground", ("disabled",)) or self._entry_bg
        self._entry_fg = entry_fg
        self._entry_fg_disabled = entry_fg_disabled
        self._entry_bg_disabled = entry_bg_disabled
        style.configure("LeftPane.Vertical.TScrollbar", width=8)

        # Load state
        try:
            self.state_data = RunnerState.load(STATE_PATH) or RunnerState()
        except (OSError, ValueError, TypeError) as exc:
            messagebox.showerror("State could not be loaded", str(exc), parent=self)
            self.destroy()
            raise SystemExit(1) from exc
        self.questions_cache = build_questions(self.state_data)

        # Layout: 2 columns
        self.columnconfigure(0, weight=1, uniform="col")
        self.columnconfigure(1, weight=2, uniform="col")
        self.rowconfigure(0, weight=1)

        self.left_container = ttk.Frame(self)
        self.left_container.grid(row=0, column=0, sticky="nsew")
        self.left_container.rowconfigure(0, weight=1)
        self.left_container.columnconfigure(0, weight=1)

        self.left_canvas = tk.Canvas(self.left_container, borderwidth=0, highlightthickness=0)
        self.left_canvas.configure(background=self.cget("background"))
        self.left_scroll = ttk.Scrollbar(
            self.left_container,
            orient="vertical",
            command=self.left_canvas.yview,
            style="LeftPane.Vertical.TScrollbar",
        )
        self.left_canvas.configure(yscrollcommand=self.left_scroll.set)
        self.left_canvas.grid(row=0, column=0, sticky="nsew")
        self.left_scroll.grid(row=0, column=1, sticky="ns")

        self.left = ttk.Frame(self.left_canvas, padding=10)
        self.left.columnconfigure(0, weight=1)
        self.left_window = self.left_canvas.create_window((0, 0), window=self.left, anchor="nw")
        self.left.bind("<Configure>", self._on_left_configure)
        self.left_canvas.bind("<Configure>", self._on_left_canvas_configure)
        self._bind_left_scroll()

        self.right = ttk.Frame(self, padding=12)
        self.right.grid(row=0, column=1, sticky="nsew")

        self._build_left()
        self._build_right()
        self._build_menu()
        self._bind_keys()

        self._ui_ready = True
        self.render_all()
        self.protocol("WM_DELETE_WINDOW", self.on_close)

    # ---- Menubar & keys ------------------------------------------------------
    def _build_menu(self) -> None:
        m = tk.Menu(self)
        filem = tk.Menu(m, tearoff=0)
        filem.add_command(label="Reset progress", command=self.reset_progress)
        filem.add_command(label="Hard reset", command=self.hard_reset)
        filem.add_separator()
        filem.add_command(label="Quit", command=self.on_close)
        m.add_cascade(label="File", menu=filem)

        helpm = tk.Menu(m, tearoff=0)
        helpm.add_command(label="About", command=lambda: messagebox.showinfo("About", "Grand Chronology Runner\nPython/Tkinter single-file app"))
        m.add_cascade(label="Help", menu=helpm)
        self.config(menu=m)

    def _bind_keys(self) -> None:
        # Enter -> Mark asked & Next (when not typing in a field)
        self.bind("<Return>", self._on_return)
        # Left/Right -> Prev/Next
        self.bind("<Left>", lambda e: self.jump_to(self.state_data.current_index - 1))
        self.bind("<Right>", lambda e: self.jump_to(self.state_data.current_index + 1))
        # Copy: Cmd/Ctrl + C (when not selecting text)
        self.bind_all("<Command-c>", self._on_copy)
        self.bind_all("<Control-c>", self._on_copy)

    def _focus_is_text_entry(self) -> bool:
        widget = self.focus_get()
        return isinstance(widget, (tk.Entry, ttk.Entry, ttk.Combobox, tk.Text))

    def _on_return(self, _event) -> str | None:
        if self._focus_is_text_entry():
            return None
        self.mark_asked_next()
        return "break"

    def _on_copy(self, _event) -> str | None:
        if self._focus_is_text_entry():
            return None
        self.copy_current()
        return "break"

    def _bind_left_scroll(self) -> None:
        self._left_scroll_active = False
        self.left_canvas.bind("<Enter>", lambda _e: self._set_left_scroll(True))
        self.left_canvas.bind("<Leave>", lambda _e: self._set_left_scroll(False))
        self.left.bind("<Enter>", lambda _e: self._set_left_scroll(True))
        self.left.bind("<Leave>", lambda _e: self._set_left_scroll(False))
        self.bind_all("<MouseWheel>", self._on_left_mousewheel)

    def _set_left_scroll(self, active: bool) -> None:
        self._left_scroll_active = active

    def _on_left_mousewheel(self, event) -> None:
        if not getattr(self, "_left_scroll_active", False):
            return
        if event.delta == 0:
            return
        step = int(-1 * (event.delta / 120))
        if step == 0:
            step = -1 if event.delta > 0 else 1
        self.left_canvas.yview_scroll(step, "units")

    def _on_left_configure(self, _event) -> None:
        self.left_canvas.configure(scrollregion=self.left_canvas.bbox("all"))

    def _on_left_canvas_configure(self, event) -> None:
        self.left_canvas.itemconfigure(self.left_window, width=event.width)

    # ---- Left pane (Session details) -----------------------------------------
    def _build_left(self) -> None:
        ttk.Label(self.left, text="Session Details", font=("TkDefaultFont", 13, "bold")).grid(row=0, column=0, sticky="w")

        r = 1
        self.topic_var = tk.StringVar(value=self.state_data.topic)
        self._field(self.left, r, "Topic (x)", self.topic_var)
        r += 1

        self.title_var = tk.StringVar(value=self.state_data.conversation_title)
        self._field(self.left, r, "Conversation Title [appears in brackets]", self.title_var)
        ttk.Label(self.left, text="If left blank, the TOPIC uppercased will be used inside [ ].",
                  foreground="#64748b", wraplength=360, justify="left").grid(row=r+1, column=0, sticky="w", pady=(2, 6))
        r += 2

        # AI-generated Title (used in #35 metadata directly under the [TOPIC OF CONVERSATION] header)
        self.ai_title_var = tk.StringVar(value=getattr(self.state_data, "ai_generated_title", ""))
        self._field(self.left, r, "AI-Generated Title (for #35)", self.ai_title_var)
        ttk.Label(self.left, text="This will go inside the quotes on the AI-GENERATED TITLE line in #35.",
                  foreground="#64748b", wraplength=360, justify="left").grid(row=r+1, column=0, sticky="w", pady=(2, 6))
        r += 2

        self.conversation_id_var = tk.StringVar(value=getattr(self.state_data, "conversation_id", ""))
        self._field(self.left, r, "Conversation ID (full ChatGPT UUID)", self.conversation_id_var)
        self.conversation_id_status_lbl = ttk.Label(
            self.left,
            foreground="#64748b",
            wraplength=360,
            justify="left",
        )
        self.conversation_id_status_lbl.grid(row=r+1, column=0, sticky="w", pady=(2, 6))
        self._update_conversation_id_status()
        r += 2

        self.assistant_var = tk.StringVar(value=self.state_data.assistant_name)
        self._field(self.left, r, "Assistant", self.assistant_var)
        r += 1

        self.dev_var = tk.StringVar(value=self.state_data.developer_name)
        self.user_var = tk.StringVar(value=self.state_data.user_name)
        row2 = ttk.Frame(self.left)
        row2.grid(row=r, column=0, sticky="ew")
        row2.columnconfigure(0, weight=1)
        row2.columnconfigure(1, weight=1)
        self._field(row2, 0, "Developer", self.dev_var, col=0)
        self._field(row2, 0, "User", self.user_var, col=1)
        r += 1

        self.profile_var = tk.StringVar(value=self.state_data.session_profile)
        self._radio_group(self.left, r, "Session profile", self.profile_var,
                          [("CHATGPT", "ChatGPT Plus"), ("LOCAL_OLLAMA", "Local Ollama")], per_row=2)
        r += 1
        self.session_frame = ttk.Frame(self.left)
        self.session_frame.columnconfigure(0, weight=1)
        self.session_frame.grid(row=r, column=0, sticky="ew")
        r += 1
        outer_row = r
        r = 0
        self.model_var = tk.StringVar(value=normalize_assistant_model(self.state_data.assistant_model))
        self._choice_field(self.session_frame, r, "Model", self.model_var, ASSISTANT_MODEL_OPTIONS)
        r += 1
        self.intelligence_level_var = tk.StringVar(
            value=normalize_intelligence_level(self.state_data.intelligence_level)
        )
        self._choice_field(self.session_frame, r, "Thinking effort", self.intelligence_level_var, INTELLIGENCE_LEVEL_OPTIONS)
        r += 1
        self.local_frame = ttk.Frame(self.left)
        self.local_frame.columnconfigure(0, weight=1)
        self.local_frame.grid(row=outer_row, column=0, sticky="ew")
        self.local_vars = {}
        for row, (key, label) in enumerate((("ollama_runtime", "Runtime"), ("ollama_model", "Local model"),
                                            ("ollama_api_endpoint", "Local API endpoint (metadata only)"))):
            var = tk.StringVar(value=getattr(self.state_data, key))
            self.local_vars[key] = var
            self._field(self.local_frame, row, label, var)
        outer_row += 1
        self.plus_frame = ttk.Frame(self.left)
        self.plus_frame.columnconfigure(0, weight=1)
        self.plus_frame.grid(row=outer_row, column=0, sticky="ew")
        r = 0
        self._section_header(self.plus_frame, r, "Settings")
        r += 1
        self._section_header(self.plus_frame, r, "General")
        r += 1
        self.language_var = tk.StringVar(value=self.state_data.language)
        self._choice_field(self.plus_frame, r, "Language", self.language_var, LANGUAGE_OPTIONS)
        r += 1
        self.enable_dictation_var = tk.StringVar(value=self.state_data.enable_dictation)
        self._radio_group(self.plus_frame, r, "Enable Dictation", self.enable_dictation_var, TOGGLE_OPTIONS, per_row=2)
        r += 1

        self._section_header(self.plus_frame, r, "Personalization")
        r += 1
        self._section_header(self.plus_frame, r, "ChatGPT memory")
        r += 1
        self.enable_memory_var = tk.StringVar(value=self.state_data.enable_memory)
        self._radio_group(self.plus_frame, r, "Enable memory", self.enable_memory_var, TOGGLE_OPTIONS, per_row=2)
        r += 1

        self._section_header(self.plus_frame, r, "Custom instructions")
        r += 1
        self.custom_instr_mode_var = tk.StringVar(value=self.state_data.custom_instructions_mode)
        self.custom_instr_text = self._radio_with_text(
            self.plus_frame,
            r,
            "ChatGPT custom instructions",
            self.custom_instr_mode_var,
            self.state_data.custom_instructions_text,
        )
        r += 1

        self.nickname_mode_var = tk.StringVar(value=self.state_data.nickname_mode)
        self.nickname_text_var = tk.StringVar(value=self.state_data.nickname_text)
        self.nickname_entry = self._radio_with_entry(self.plus_frame, r, "Nickname", self.nickname_mode_var, self.nickname_text_var)
        r += 1
        self.occupation_mode_var = tk.StringVar(value=self.state_data.occupation_mode)
        self.occupation_text_var = tk.StringVar(value=self.state_data.occupation_text)
        self.occupation_entry = self._radio_with_entry(self.plus_frame, r, "Occupation", self.occupation_mode_var, self.occupation_text_var)
        r += 1
        self.more_about_mode_var = tk.StringVar(value=self.state_data.more_about_mode)
        self.more_about_text = self._radio_with_text(
            self.plus_frame,
            r,
            "More about you",
            self.more_about_mode_var,
            self.state_data.more_about_text,
        )
        r += 1

        self._section_header(self.plus_frame, r, "Writing")
        r += 1
        self.reference_my_writing_style_var = tk.StringVar(value=self.state_data.reference_my_writing_style)
        self._radio_group(
            self.plus_frame, r, "Reference my writing style",
            self.reference_my_writing_style_var, TOGGLE_OPTIONS, per_row=2,
        )
        r += 1

        self._section_header(self.plus_frame, r, "ChatGPT characteristics")
        r += 1
        self.base_style_var = tk.StringVar(value=self.state_data.base_style_tone)
        self._choice_field(self.plus_frame, r, "Base style and tone", self.base_style_var, BASE_STYLE_OPTIONS)
        r += 1

        self.warm_var = tk.StringVar(value=self.state_data.warm)
        self._radio_group(self.plus_frame, r, "Warmth", self.warm_var, LEVEL_OPTIONS, per_row=3)
        r += 1
        self.enthusiastic_var = tk.StringVar(value=self.state_data.enthusiastic)
        self._radio_group(self.plus_frame, r, "Enthusiasm", self.enthusiastic_var, LEVEL_OPTIONS, per_row=3)
        r += 1
        self.headers_lists_var = tk.StringVar(value=self.state_data.headers_lists)
        self._radio_group(self.plus_frame, r, "Headers and Lists", self.headers_lists_var, LEVEL_OPTIONS, per_row=3)
        r += 1
        self.emoji_var = tk.StringVar(value=self.state_data.emoji)
        self._radio_group(self.plus_frame, r, "Emoji", self.emoji_var, LEVEL_OPTIONS, per_row=3)
        r += 1
        self._section_header(self.plus_frame, r, "Additional ChatGPT settings")
        r += 1
        self.fast_answers_var = tk.StringVar(value=self.state_data.fast_answers)
        self._radio_group(self.plus_frame, r, "Fast answers", self.fast_answers_var, TOGGLE_OPTIONS, per_row=2)
        r += 1
        self.suggested_prompts_var = tk.StringVar(value=self.state_data.suggested_prompts)
        self._radio_group(
            self.plus_frame,
            r,
            "Suggested prompts",
            self.suggested_prompts_var,
            TOGGLE_OPTIONS,
            per_row=2,
        )
        r += 1

        self.record_history_var = tk.StringVar(value=self.state_data.record_history)
        self._radio_group(self.plus_frame, r, "Reference record history", self.record_history_var, TOGGLE_OPTIONS, per_row=2)
        r += 1

        self.advanced_vars: dict[str, tk.StringVar] = {}
        for field, label in SEARCH_VOICE_FIELDS:
            var = tk.StringVar(value=getattr(self.state_data, field, DEFAULT_TOGGLE))
            self.advanced_vars[field] = var
            self._radio_group(self.plus_frame, r, label.capitalize().replace("Chatgpt", "ChatGPT").replace("voice", "Voice"), var, TOGGLE_OPTIONS, per_row=2)
            r += 1

        r = outer_row + 1
        ttk.Label(self.left, text="Record actual session selections. Choices are editable; defaults are Runner presets. "
                  "Legacy values are retained. Appearance, Pets, and Account are outside this form.",
                  wraplength=360, justify="left").grid(row=r, column=0, sticky="w", pady=6)
        r += 1
        self._update_profile_visibility()

        self.include_num_var = tk.BooleanVar(value=self.state_data.include_numbering)
        cb = ttk.Checkbutton(self.left, text="Include numbering when copying (1–34)",
                             variable=self.include_num_var, command=self.on_include_toggle)
        cb.grid(row=r, column=0, sticky="w", pady=(8, 0))
        r += 1

        # Reset buttons
        row3 = ttk.Frame(self.left)
        row3.grid(row=r, column=0, sticky="w", pady=8)
        ttk.Button(row3, text="⟲ Reset progress", command=self.reset_progress).grid(row=0, column=0, padx=(0, 6))
        ttk.Button(row3, text="Hard reset", command=self.hard_reset).grid(row=0, column=1)
        r += 1

        ttk.Label(self.left,
                  text="Complete #35 title and Conversation ID; Copy generates its timestamp and summary request.",
                  foreground="#64748b", wraplength=360, justify="left").grid(row=r, column=0, sticky="w", pady=(8, 0))

        # Bind changes
        self.profile_var.trace_add("write", lambda *_: self._on_profile_changed())
        for var in self.local_vars.values():
            var.trace_add("write", lambda *_: self.on_details_changed())
        self.topic_var.trace_add("write", lambda *_: self.on_details_changed())
        self.title_var.trace_add("write", lambda *_: self.on_details_changed())
        getattr(self, "ai_title_var", tk.StringVar()).trace_add("write", lambda *_: self.on_details_changed())
        self.conversation_id_var.trace_add("write", lambda *_: self._on_conversation_id_changed())
        self.assistant_var.trace_add("write", lambda *_: self.on_details_changed())
        self.model_var.trace_add("write", lambda *_: self.on_details_changed())
        self.intelligence_level_var.trace_add("write", lambda *_: self.on_details_changed())
        self.dev_var.trace_add("write", lambda *_: self.on_details_changed())
        self.user_var.trace_add("write", lambda *_: self.on_details_changed())
        self.language_var.trace_add("write", lambda *_: self.on_details_changed())
        self.enable_dictation_var.trace_add("write", lambda *_: self.on_details_changed())
        self.base_style_var.trace_add("write", lambda *_: self.on_details_changed())
        self.warm_var.trace_add("write", lambda *_: self.on_details_changed())
        self.enthusiastic_var.trace_add("write", lambda *_: self.on_details_changed())
        self.headers_lists_var.trace_add("write", lambda *_: self.on_details_changed())
        self.emoji_var.trace_add("write", lambda *_: self.on_details_changed())
        self.fast_answers_var.trace_add("write", lambda *_: self.on_details_changed())
        self.suggested_prompts_var.trace_add("write", lambda *_: self.on_details_changed())
        self.custom_instr_mode_var.trace_add("write", lambda *_: self._on_custom_instr_mode())
        self.nickname_mode_var.trace_add("write", lambda *_: self._on_nickname_mode())
        self.occupation_mode_var.trace_add("write", lambda *_: self._on_occupation_mode())
        self.more_about_mode_var.trace_add("write", lambda *_: self._on_more_about_mode())
        self.nickname_text_var.trace_add("write", lambda *_: self.on_details_changed())
        self.occupation_text_var.trace_add("write", lambda *_: self.on_details_changed())
        self.enable_memory_var.trace_add("write", lambda *_: self.on_details_changed())
        self.reference_my_writing_style_var.trace_add("write", lambda *_: self.on_details_changed())
        self.record_history_var.trace_add("write", lambda *_: self.on_details_changed())
        for var in self.advanced_vars.values():
            var.trace_add("write", lambda *_: self.on_details_changed())

        self._on_custom_instr_mode()
        self._on_nickname_mode()
        self._on_occupation_mode()
        self._on_more_about_mode()

    def _on_profile_changed(self) -> None:
        self._update_profile_visibility()
        self.on_details_changed()
        self._update_conversation_id_status()

    def _update_profile_visibility(self) -> None:
        local = self.profile_var.get() == "LOCAL_OLLAMA"
        for frame in (self.session_frame, self.plus_frame):
            frame.grid_remove() if local else frame.grid()
        self.local_frame.grid() if local else self.local_frame.grid_remove()

    def _choice_field(self, parent, row, label, var, options) -> None:
        frame = ttk.Frame(parent)
        frame.grid(row=row, column=0, sticky="ew", pady=2)
        frame.columnconfigure(0, weight=1)
        ttk.Label(frame, text=label).grid(row=0, column=0, sticky="w")
        # Editable so a new or legacy selection remains visible and recordable.
        ttk.Combobox(frame, textvariable=var, values=[label for _, label in options],
                     state="normal").grid(row=1, column=0, sticky="ew")

    def _field(self, parent, row, label, var, col=0) -> ttk.Entry:
        """Builds a labeled Entry bound to a StringVar.
        (No placeholder insertion: avoids the 'duplicate defaults' bug.)"""
        frame = ttk.Frame(parent)
        frame.grid(row=row, column=col, sticky="ew",
                   padx=(0, 6) if col == 0 else (6, 0), pady=2)
        frame.columnconfigure(0, weight=1)
        ttk.Label(frame, text=label, font=("TkDefaultFont", 8, "bold")).grid(row=0, column=0, sticky="w")
        entry = ttk.Entry(frame, textvariable=var)
        entry.grid(row=1, column=0, sticky="ew")
        return entry

    def _update_conversation_id_status(self) -> None:
        if not hasattr(self, "conversation_id_status_lbl"):
            return
        value = self.conversation_id_var.get()
        if self.state_data.session_profile == "LOCAL_OLLAMA":
            text = "ChatGPT title and Conversation ID do not apply to Local Ollama."
            color = "#64748b"
        elif not value:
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

    def _section_header(self, parent, row, text) -> None:
        ttk.Label(parent, text=text, font=("TkDefaultFont", 9, "bold")).grid(row=row, column=0, sticky="w", pady=(8, 3))

    def _radio_group(self, parent, row, label, var, options, per_row=3) -> None:
        frame = ttk.Frame(parent)
        frame.grid(row=row, column=0, sticky="ew", pady=1)
        ttk.Label(frame, text=label, font=("TkDefaultFont", 8, "bold")).grid(row=0, column=0, sticky="w")
        options = list(options)
        if var.get() not in {v for v, _ in options}:
            options.append((var.get(), f"Retained: {var.get()}"))
        for idx, (value, text) in enumerate(options):
            r = idx // per_row
            c = idx % per_row
            ttk.Radiobutton(frame, text=text, variable=var, value=value).grid(row=r, column=c + 1, sticky="w", padx=(4, 0))

    def _radio_with_entry(self, parent, row, label, mode_var, text_var) -> ttk.Entry:
        frame = ttk.Frame(parent)
        frame.grid(row=row, column=0, sticky="ew", pady=1)
        ttk.Label(frame, text=label, font=("TkDefaultFont", 8, "bold")).grid(row=0, column=0, sticky="w")
        for idx, (value, text) in enumerate(CUSTOM_OPTIONS):
            ttk.Radiobutton(frame, text=text, variable=mode_var, value=value).grid(row=1, column=idx, sticky="w", padx=(4, 0))
        entry = ttk.Entry(frame, textvariable=text_var)
        entry.grid(row=2, column=0, columnspan=4, sticky="ew", padx=(4, 0))
        frame.columnconfigure(3, weight=1)
        return entry

    def _radio_with_text(self, parent, row, label, mode_var, text_value) -> tk.Text:
        frame = ttk.Frame(parent)
        frame.grid(row=row, column=0, sticky="ew", pady=1)
        ttk.Label(frame, text=label, font=("TkDefaultFont", 8, "bold")).grid(row=0, column=0, sticky="w")
        for idx, (value, text) in enumerate(CUSTOM_OPTIONS):
            ttk.Radiobutton(frame, text=text, variable=mode_var, value=value).grid(row=1, column=idx, sticky="w", padx=(4, 0))
        text = tk.Text(frame, height=2, wrap="word")
        self._style_text_widget(text)
        text.grid(row=2, column=0, columnspan=4, sticky="ew", padx=(14, 0), pady=(3, 5))
        if text_value:
            text.insert("1.0", text_value)
        text.bind("<KeyRelease>", lambda _e: self.on_details_changed())
        text.bind("<FocusOut>", lambda _e: self.on_details_changed())
        frame.columnconfigure(3, weight=1)
        return text

    def _set_entry_state(self, entry: ttk.Entry, enabled: bool) -> None:
        entry.configure(state="normal" if enabled else "disabled")

    def _set_text_state(self, text: tk.Text, enabled: bool) -> None:
        if enabled:
            text.configure(
                state="normal",
                background=self._entry_bg,
                foreground=self._entry_fg,
                insertbackground=self._entry_fg,
            )
        else:
            text.configure(
                state="disabled",
                background=self._entry_bg_disabled,
                foreground=self._entry_fg_disabled,
                insertbackground=self._entry_fg_disabled,
            )

    def _style_text_widget(self, text: tk.Text) -> None:
        text.configure(
            background=self._entry_bg,
            foreground=self._entry_fg,
            insertbackground=self._entry_fg,
            borderwidth=1,
            relief="solid",
            padx=4,
            pady=2,
        )

    def _on_custom_instr_mode(self) -> None:
        enabled = self.custom_instr_mode_var.get() == "CUSTOM"
        self._set_text_state(self.custom_instr_text, enabled)
        if self._ui_ready:
            self.on_details_changed()

    def _on_nickname_mode(self) -> None:
        enabled = self.nickname_mode_var.get() == "CUSTOM"
        self._set_entry_state(self.nickname_entry, enabled)
        if self._ui_ready:
            self.on_details_changed()

    def _on_occupation_mode(self) -> None:
        enabled = self.occupation_mode_var.get() == "CUSTOM"
        self._set_entry_state(self.occupation_entry, enabled)
        if self._ui_ready:
            self.on_details_changed()

    def _on_more_about_mode(self) -> None:
        enabled = self.more_about_mode_var.get() == "CUSTOM"
        self._set_text_state(self.more_about_text, enabled)
        if self._ui_ready:
            self.on_details_changed()

    # ---- Right pane (Runner) -------------------------------------------------
    def _build_right(self) -> None:
        # Progress header
        prog_card = ttk.Frame(self.right, borderwidth=1, relief="groove", padding=8)
        prog_card.grid(row=0, column=0, sticky="ew")
        prog_card.columnconfigure(0, weight=1)
        header = ttk.Frame(prog_card)
        header.grid(row=0, column=0, sticky="ew")
        ttk.Label(header, text="Grand Chronology Runner",
                  font=("TkDefaultFont", 12, "bold")).grid(row=0, column=0, sticky="w")
        self.progress_text = ttk.Label(header, text="0/35 asked", foreground="#64748b")
        self.progress_text.grid(row=0, column=1, sticky="e")
        self.progress = ttk.Progressbar(prog_card, maximum=35, value=0)
        self.progress.grid(row=1, column=0, sticky="ew", pady=(6, 2))

        # Completion banner
        self.complete_banner = ttk.Frame(self.right, padding=8)
        self.complete_banner.grid(row=1, column=0, sticky="ew", pady=(8, 0))
        self.complete_banner.columnconfigure(0, weight=1)
        self.complete_banner.configure(style="CompleteBanner.TFrame")
        ttk.Style().configure("CompleteBanner.TFrame", background="#ecfdf5")
        ttk.Label(self.complete_banner, text="Grand Chronology session complete 🎉",
                  font=("TkDefaultFont", 10, "bold"), background="#ecfdf5",
                  foreground="#064e3b").grid(row=0, column=0, sticky="w")
        ttk.Label(self.complete_banner, text="All 35 prompts have been marked asked.",
                  background="#ecfdf5", foreground="#064e3b").grid(row=1, column=0, sticky="w")
        banner_buttons = ttk.Frame(self.complete_banner, style="CompleteBanner.TFrame")
        banner_buttons.grid(row=0, column=1, rowspan=2, sticky="e")
        ttk.Button(banner_buttons, text="Dismiss", command=self.dismiss_complete).grid(row=0, column=0, padx=(0, 6))
        ttk.Button(banner_buttons, text="Start new run", command=self.start_new_run_keep_details).grid(row=0, column=1)
        self.complete_banner.grid_remove()  # hidden by default

        # Current item card
        current_card = ttk.Frame(self.right, borderwidth=1, relief="groove", padding=8)
        current_card.grid(row=2, column=0, sticky="nsew", pady=(8, 0))
        self.right.rowconfigure(2, weight=1)
        current_card.columnconfigure(0, weight=1)

        top = ttk.Frame(current_card)
        top.grid(row=0, column=0, sticky="ew")
        self.current_title_lbl = ttk.Label(top, text="Question 1", font=("TkDefaultFont", 11, "bold"))
        self.current_title_lbl.grid(row=0, column=0, sticky="w")
        self.topic_badge_lbl = ttk.Label(top, text="Topic: (x)", foreground="#64748b")
        self.topic_badge_lbl.grid(row=0, column=1, sticky="e")

        # Content viewer (read-only Text)
        content_frame = ttk.Frame(current_card)
        content_frame.grid(row=1, column=0, sticky="nsew", pady=(8, 8))
        content_frame.rowconfigure(0, weight=1)
        content_frame.columnconfigure(0, weight=1)
        self.content_text = tk.Text(content_frame, height=10, wrap="word", font=("TkDefaultFont", 15))
        self.content_scroll = ttk.Scrollbar(content_frame, orient="vertical", command=self.content_text.yview)
        self.content_text.configure(yscrollcommand=self.content_scroll.set)
        self.content_text.grid(row=0, column=0, sticky="nsew")
        self.content_scroll.grid(row=0, column=1, sticky="ns")
        current_card.rowconfigure(1, weight=1)
        self.content_text.configure(state="disabled")

        # Controls
        controls = ttk.Frame(current_card)
        controls.grid(row=2, column=0, sticky="ew")
        ttk.Button(controls, text="Copy", command=self.copy_current).grid(row=0, column=0, padx=(0, 6))
        ttk.Button(controls, text="Mark asked & Next", command=self.mark_asked_next).grid(row=0, column=1, padx=(0, 6))
        ttk.Button(controls, text="◀︎ Prev", command=lambda: self.jump_to(self.state_data.current_index - 1)).grid(row=0, column=3, padx=(6, 6))
        ttk.Button(controls, text="Next ▶︎", command=lambda: self.jump_to(self.state_data.current_index + 1)).grid(row=0, column=4)

        # Checklist grid
        checklist_card = ttk.Frame(self.right, borderwidth=1, relief="groove", padding=8)
        checklist_card.grid(row=3, column=0, sticky="nsew", pady=(8, 0))
        self.grid_container = ttk.Frame(checklist_card)
        self.grid_container.grid(row=0, column=0, sticky="ew")

        self.grid_buttons: list[ttk.Button] = []
        self._build_grid_buttons()

    def _build_grid_buttons(self) -> None:
        for b in self.grid_buttons:
            b.destroy()
        self.grid_buttons.clear()
        cols = 6
        for i in range(35):
            r = i // cols
            c = i % cols
            btn = ttk.Button(self.grid_container, text=str(i + 1), width=4,
                             command=lambda j=i: self.jump_to(j))
            btn.grid(row=r, column=c, padx=4, pady=4)
            self.grid_buttons.append(btn)

    # ---- Actions -------------------------------------------------------------
    def _cancel_scheduled_save(self) -> None:
        if self._save_after_id is None:
            return
        try:
            self.after_cancel(self._save_after_id)
        except tk.TclError:
            pass
        self._save_after_id = None

    def _flush_scheduled_save(self) -> None:
        self._save_after_id = None
        self.state_data.save(STATE_PATH, durable=False)

    def _schedule_save(self) -> None:
        self._cancel_scheduled_save()
        self._save_after_id = self.after(400, self._flush_scheduled_save)

    def _save_now(self) -> None:
        self._cancel_scheduled_save()
        self.state_data.save(STATE_PATH, durable=True)

    def on_details_changed(self) -> None:
        if not self._ui_ready:
            return
        s = self.state_data
        s.session_profile = self.profile_var.get()
        for key, var in self.local_vars.items():
            setattr(s, key, var.get())
        s.topic = self.topic_var.get()
        s.conversation_title = self.title_var.get()
        s.ai_generated_title = getattr(self, 'ai_title_var', tk.StringVar()).get()
        s.conversation_id = self.conversation_id_var.get()
        s.assistant_name = self.assistant_var.get()
        s.assistant_model = self.model_var.get()
        s.intelligence_level = self.intelligence_level_var.get()
        s.developer_name = self.dev_var.get()
        s.user_name = self.user_var.get()
        s.language = self.language_var.get()
        s.enable_dictation = self.enable_dictation_var.get()
        s.base_style_tone = self.base_style_var.get()
        s.warm = self.warm_var.get()
        s.enthusiastic = self.enthusiastic_var.get()
        s.headers_lists = self.headers_lists_var.get()
        s.emoji = self.emoji_var.get()
        s.fast_answers = self.fast_answers_var.get()
        s.suggested_prompts = self.suggested_prompts_var.get()
        s.custom_instructions_mode = self.custom_instr_mode_var.get()
        s.custom_instructions_text = self.custom_instr_text.get("1.0", "end-1c")
        s.nickname_mode = self.nickname_mode_var.get()
        s.nickname_text = self.nickname_text_var.get()
        s.occupation_mode = self.occupation_mode_var.get()
        s.occupation_text = self.occupation_text_var.get()
        s.more_about_mode = self.more_about_mode_var.get()
        s.more_about_text = self.more_about_text.get("1.0", "end-1c")
        s.enable_memory = self.enable_memory_var.get()
        s.reference_my_writing_style = self.reference_my_writing_style_var.get()
        s.record_history = self.record_history_var.get()
        for field, var in self.advanced_vars.items():
            setattr(s, field, var.get())
        self.questions_cache = build_questions(s)
        self._schedule_save()
        self.render_all()

    def on_include_toggle(self) -> None:
        self.state_data.include_numbering = bool(self.include_num_var.get())
        self._schedule_save()
        self.render_current()

    def copy_current(self) -> None:
        idx = self.state_data.current_index
        conversation_id = getattr(self.state_data, "conversation_id", "")
        if idx == 34 and self.state_data.session_profile != "LOCAL_OLLAMA" and conversation_id and not is_canonical_conversation_id(conversation_id):
            messagebox.showwarning(
                "Invalid Conversation ID",
                "Prompt #35 was not copied. Enter the exact lowercase, hyphenated ChatGPT conversation UUID or clear the field to retain the nonfinal placeholder.",
            )
            return
        try:
            q = (build_q35_block(self.state_data, timestamp_line=build_timestamp_line())
                 if idx == 34 else self.questions_cache[idx])
            text = f"{idx + 1}. {q}" if (idx < 34 and self.state_data.include_numbering) else q
            self.clipboard_clear()
            self.clipboard_append(text)
            self.update()
            self.toast("Copied to clipboard")
        except Exception as e:
            messagebox.showwarning("Copy failed", str(e))

    def mark_asked_next(self) -> None:
        s = self.state_data
        if s.current_index == 34 and s.session_profile != "LOCAL_OLLAMA" and s.conversation_id and not is_canonical_conversation_id(s.conversation_id):
            messagebox.showwarning(
                "Invalid Conversation ID",
                "Prompt #35 cannot be marked complete while the supplied Conversation ID is invalid.",
            )
            return
        s.asked[s.current_index] = True
        s.current_index = min(s.current_index + 1, 34)
        self._save_now()
        self.render_all()

    def reset_progress(self) -> None:
        s = self.state_data
        s.asked = [False] * 35
        s.current_index = 0
        s.complete_banner_dismissed = False
        self._save_now()
        self.toast("Progress reset")
        self.render_all()

    def hard_reset(self) -> None:
        self.state_data = RunnerState()
        self._sync_ui_from_state()
        self.questions_cache = build_questions(self.state_data)
        self._save_now()
        self.toast("Hard reset complete")
        self.render_all()

    def _sync_ui_from_state(self) -> None:
        """Synchronize every visible input after replacing the state object."""
        s = self.state_data
        prior_ready = self._ui_ready
        self._ui_ready = False
        try:
            self.profile_var.set(s.session_profile)
            for key, var in self.local_vars.items():
                var.set(getattr(s, key))
            self._update_profile_visibility()
            self.topic_var.set(s.topic)
            self.title_var.set(s.conversation_title)
            self.ai_title_var.set(s.ai_generated_title)
            self.conversation_id_var.set(s.conversation_id)
            self.assistant_var.set(s.assistant_name)
            self.model_var.set(normalize_assistant_model(s.assistant_model))
            self.intelligence_level_var.set(normalize_intelligence_level(s.intelligence_level))
            self.dev_var.set(s.developer_name)
            self.user_var.set(s.user_name)
            self.language_var.set(s.language)
            self.enable_dictation_var.set(s.enable_dictation)
            self.base_style_var.set(s.base_style_tone)
            self.warm_var.set(s.warm)
            self.enthusiastic_var.set(s.enthusiastic)
            self.headers_lists_var.set(s.headers_lists)
            self.emoji_var.set(s.emoji)
            self.fast_answers_var.set(s.fast_answers)
            self.suggested_prompts_var.set(s.suggested_prompts)
            self.custom_instr_mode_var.set(s.custom_instructions_mode)
            self.nickname_mode_var.set(s.nickname_mode)
            self.nickname_text_var.set(s.nickname_text)
            self.occupation_mode_var.set(s.occupation_mode)
            self.occupation_text_var.set(s.occupation_text)
            self.more_about_mode_var.set(s.more_about_mode)
            self.enable_memory_var.set(s.enable_memory)
            self.reference_my_writing_style_var.set(s.reference_my_writing_style)
            self.record_history_var.set(s.record_history)
            for field, var in self.advanced_vars.items():
                var.set(getattr(s, field, DEFAULT_TOGGLE))
            self.include_num_var.set(s.include_numbering)

            for widget, value in (
                (self.custom_instr_text, s.custom_instructions_text),
                (self.more_about_text, s.more_about_text),
            ):
                widget.configure(state="normal")
                widget.delete("1.0", "end")
                if value:
                    widget.insert("1.0", value)
            self._on_custom_instr_mode()
            self._on_nickname_mode()
            self._on_occupation_mode()
            self._on_more_about_mode()
            self._update_conversation_id_status()
        finally:
            self._ui_ready = prior_ready

    def dismiss_complete(self) -> None:
        self.state_data.complete_banner_dismissed = True
        self._save_now()
        self.render_all()

    def start_new_run_keep_details(self) -> None:
        s = self.state_data
        s.asked = [False] * 35
        s.current_index = 0
        s.complete_banner_dismissed = False
        self._save_now()
        self.render_all()

    def jump_to(self, i: int) -> None:
        i = max(0, min(34, int(i)))
        self.state_data.current_index = i
        self._save_now()
        self.render_all()

    # ---- Rendering -----------------------------------------------------------
    def render_all(self) -> None:
        self.render_progress()
        self.render_complete_banner()
        self.render_current()
        self.render_grid()

    def render_progress(self) -> None:
        completed = sum(1 for x in self.state_data.asked if x)
        self.progress_text.config(text=f"{completed}/35 asked")
        self.progress["value"] = completed

    def render_complete_banner(self) -> None:
        all_asked = all(self.state_data.asked)
        show = all_asked and not self.state_data.complete_banner_dismissed
        (self.complete_banner.grid if show else self.complete_banner.grid_remove)()

    def render_current(self) -> None:
        idx = self.state_data.current_index
        is_q35 = (idx == 34)
        self.current_title_lbl.config(text="#35 Metadata Block" if is_q35 else f"Question {idx + 1}")
        self.topic_badge_lbl.config(text=f"Topic: {self.state_data.topic or '(x)'}")

        self.questions_cache = build_questions(self.state_data)
        text = self.questions_cache[34] if is_q35 else self.questions_cache[idx]
        if not is_q35 and self.state_data.include_numbering:
            text = f"{idx + 1}. {text}"

        self.content_text.configure(state="normal")
        self.content_text.delete("1.0", "end")
        self.content_text.insert("1.0", text)
        self.content_text.configure(state="disabled")

    def render_grid(self) -> None:
        for i, btn in enumerate(self.grid_buttons):
            asked = self.state_data.asked[i]
            btn.config(text=f"{i+1} {'✓' if asked else ''}")

    # ---- Misc ----------------------------------------------------------------
    def toast(self, msg: str) -> None:
        self.title(f"{APP_WINDOW_TITLE} — {msg}")
        self.after(1500, lambda: self.title(APP_WINDOW_TITLE))

    def on_close(self) -> None:
        try:
            self._save_now()
        finally:
            self.destroy()


# ------------------------------------------------------------------------------
# Main
# ------------------------------------------------------------------------------
if __name__ == "__main__":
    try:
        run_self_tests()
    except AssertionError as e:
        print("[Self-test failed]", e, file=sys.stderr)  # app still launches
    app = App()
    app.mainloop()
