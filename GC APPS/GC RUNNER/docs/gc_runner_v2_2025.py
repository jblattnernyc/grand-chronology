#!/usr/bin/env python3
# gc_runner_v2.py
# Grand Chronology Runner v2.0 (original UI with minimal logic updates).

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass, asdict, field
from pathlib import Path
import tkinter as tk
from tkinter import ttk, messagebox

APP_TITLE = "Grand Chronology Runner"
STATE_PATH = Path.home() / ".grand_chronology_state.json"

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

# ------------------------------------------------------------------------------
# State & helpers
# ------------------------------------------------------------------------------
@dataclass
class RunnerState:
    conversation_title: str = ""
    ai_generated_title: str = ""
    topic: str = ""
    assistant_name: str = "ChatGPT"
    assistant_model: str = "GPT-5.2 Thinking - Extended Thinking"
    developer_name: str = "OpenAI"
    user_name: str = "John Blattner"
    include_numbering: bool = True
    asked: list[bool] = field(default_factory=lambda: [False] * 35)
    current_index: int = 0
    complete_banner_dismissed: bool = False

    @staticmethod
    def load(path: Path) -> "RunnerState | None":
        if not path.exists():
            return None
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            asked = data.get("asked")
            if not isinstance(asked, list):
                asked = [False] * 35
            asked = (asked + [False] * 35)[:35]  # normalize length
            st = RunnerState(
                conversation_title=data.get("conversation_title", ""),
                topic=data.get("topic", ""),
                ai_generated_title=data.get("ai_generated_title", ""),
                assistant_name=data.get("assistant_name", "ChatGPT"),
                assistant_model=data.get("assistant_model", "GPT-5.2 Thinking - Extended Thinking"),
                developer_name=data.get("developer_name", "OpenAI"),
                user_name=data.get("user_name", "John Blattner"),
                include_numbering=bool(data.get("include_numbering", True)),
                asked=asked,
                current_index=int(data.get("current_index", 0)),
                complete_banner_dismissed=bool(data.get("complete_banner_dismissed", False)),
            )
            st.current_index = max(0, min(34, st.current_index))
            return st
        except Exception:
            # Corrupt state? Start fresh.
            return None

    def save(self, path: Path) -> None:
        try:
            path.write_text(json.dumps(asdict(self), ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception as e:
            print("[WARN] Failed to save state:", e, file=sys.stderr)


def to_upper_topic(topic: str) -> str:
    return (topic or "").strip().upper()


def replace_x_with_topic(s: str, topic: str) -> str:
    # Replace standalone lowercase 'x' with the topic (do not touch 'index', etc.)
    if not topic:
        return s
    return re.sub(r"\bx\b", lambda _m: topic, s)


def build_q35_block(conversation_title: str, topic: str,
                    assistant_name: str, assistant_model: str,
                    developer_name: str, user_name: str, ai_generated_title: str = "") -> str:
    header_text = (conversation_title or "").strip() or to_upper_topic(topic) or "TOPIC OF CONVERSATION"
    assistant_text = f"{assistant_name} ({assistant_model})" if (assistant_name and assistant_model) else (assistant_name or "AI Name (Model Name)")
    developer_text = developer_name or "Name of organization behind AI model"
    user_text = user_name or "User Name"

    # Exact format per GC guidelines / legacy Python output
    return "\n".join([
        f"[{header_text}]",
        "",
        f'AI-GENERATED TITLE: "{(ai_generated_title or "").strip() or "(ENTER AI-GENERATED CONVERSATION TITLE HERE)"}"',
        "",
        f"ASSISTANT: {assistant_text}",
        "",
        f"DEVELOPER: {developer_text}",
        "",
        f"USER: {user_text}",
        "",
        "(ENTER TIMESTAMP HERE)",
    ])


def build_questions(state: RunnerState) -> list[str]:
    first34 = [replace_x_with_topic(q, state.topic or "x") for q in GC_QUESTIONS_BASE]
    q35 = build_q35_block(state.conversation_title, state.topic, state.assistant_name, state.assistant_model, state.developer_name, state.user_name, state.ai_generated_title)
    return first34 + [q35]


# --------------------------- Self-tests (console) ------------------------------
def run_self_tests() -> None:
    # Keep existing tests; add a few more.
    assert len(GC_QUESTIONS_BASE) == 34, "Expected 34 base questions"
    assert replace_x_with_topic("What is x?", "Big Bang") == "What is Big Bang?", "Substitution failed"
    assert replace_x_with_topic("index", "TOPIC") == "index", "Boundary replacement failed"
    assert replace_x_with_topic("What is x?", r"C:\\X") == "What is C:\\X?", "Replacement should be literal"
    # Q35 structure: explicit title
    blk = build_q35_block("BIG BANG", "the Big Bang", "ChatGPT", "GPT-5 Thinking", "OpenAI", "John Blattner", "A Dazzling Origin Story").split("\n")
    assert blk[0] == "[BIG BANG]"
    assert blk[2] == 'AI-GENERATED TITLE: "A Dazzling Origin Story"'
    assert blk[4] == "ASSISTANT: ChatGPT (GPT-5 Thinking)"
    assert blk[6] == "DEVELOPER: OpenAI"
    assert blk[8] == "USER: John Blattner"
    assert blk[10] == "(ENTER TIMESTAMP HERE)"
    # Q35 fallback: topic uppercased
    blk2 = build_q35_block("", "Big Bang", "ChatGPT", "GPT-5 Thinking", "OpenAI", "John Blattner", "").split("\n")
    assert blk2[0] == "[BIG BANG]"
    # Size & invariant
    qs = build_questions(RunnerState())
    assert len(qs) == 35
    assert "(ENTER TIMESTAMP HERE)" in qs[34]
    # Extra invariants
    assert "x" not in replace_x_with_topic("What is x?", "A"), "All x should be replaced"
    print("[GC] Self-tests passed")

# GUI
# ------------------------------------------------------------------------------
class App(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("1100x720")
        self.minsize(950, 620)

        # Styles (subtle, native-friendly)
        style = ttk.Style(self)
        # On macOS "aqua" is default; keep native look with a few tweaks.

        # Load state
        self.state_data = RunnerState.load(STATE_PATH) or RunnerState()
        self.questions_cache = build_questions(self.state_data)

        # Layout: 2 columns
        self.columnconfigure(0, weight=1, uniform="col")
        self.columnconfigure(1, weight=2, uniform="col")
        self.rowconfigure(0, weight=1)

        self.left = ttk.Frame(self, padding=12)
        self.left.grid(row=0, column=0, sticky="nsew")
        self.right = ttk.Frame(self, padding=12)
        self.right.grid(row=0, column=1, sticky="nsew")

        self._build_left()
        self._build_right()
        self._build_menu()
        self._bind_keys()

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
        return isinstance(widget, (tk.Entry, ttk.Entry, tk.Text))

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

    # ---- Left pane (Session details) -----------------------------------------
    def _build_left(self) -> None:
        ttk.Label(self.left, text="Session Details", font=("TkDefaultFont", 14, "bold")).grid(row=0, column=0, sticky="w")

        r = 1
        self.topic_var = tk.StringVar(value=self.state_data.topic)
        self._field(self.left, r, "Topic (x)", self.topic_var)
        r += 1

        self.title_var = tk.StringVar(value=self.state_data.conversation_title)
        self._field(self.left, r, "Conversation Title [appears in brackets]", self.title_var)
        ttk.Label(self.left, text="If left blank, the TOPIC uppercased will be used inside [ ].",
                  foreground="#64748b", wraplength=360, justify="left").grid(row=r+1, column=0, sticky="w", pady=(2, 8))
        r += 2

        # AI-generated Title (used in #35 metadata directly under the [TOPIC OF CONVERSATION] header)
        self.ai_title_var = tk.StringVar(value=getattr(self.state_data, "ai_generated_title", ""))
        self._field(self.left, r, "AI-Generated Title (for #35)", self.ai_title_var)
        ttk.Label(self.left, text="This will go inside the quotes on the AI-GENERATED TITLE line in #35.",
                  foreground="#64748b", wraplength=360, justify="left").grid(row=r+1, column=0, sticky="w", pady=(2, 8))
        r += 2

        self.assistant_var = tk.StringVar(value=self.state_data.assistant_name)
        self.model_var = tk.StringVar(value=self.state_data.assistant_model)
        row = ttk.Frame(self.left)
        row.grid(row=r, column=0, sticky="ew")
        row.columnconfigure(0, weight=1)
        row.columnconfigure(1, weight=1)
        self._field(row, 0, "Assistant", self.assistant_var, col=0)
        self._field(row, 0, "Model", self.model_var, col=1)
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
                  text="Reminder: complete #35 (AI-generated title + triple-format TIMESTAMP + summary request) inside ChatGPT.",
                  foreground="#64748b", wraplength=360, justify="left").grid(row=r, column=0, sticky="w", pady=(8, 0))

        # Bind changes
        self.topic_var.trace_add("write", lambda *_: self.on_details_changed())
        self.title_var.trace_add("write", lambda *_: self.on_details_changed())
        getattr(self, "ai_title_var", tk.StringVar()).trace_add("write", lambda *_: self.on_details_changed())
        self.assistant_var.trace_add("write", lambda *_: self.on_details_changed())
        self.model_var.trace_add("write", lambda *_: self.on_details_changed())
        self.dev_var.trace_add("write", lambda *_: self.on_details_changed())
        self.user_var.trace_add("write", lambda *_: self.on_details_changed())

    def _field(self, parent, row, label, var, col=0) -> None:
        """Builds a labeled Entry bound to a StringVar.
        (No placeholder insertion: avoids the 'duplicate defaults' bug.)"""
        frame = ttk.Frame(parent)
        frame.grid(row=row, column=col, sticky="ew",
                   padx=(0, 6) if col == 0 else (6, 0), pady=4)
        frame.columnconfigure(0, weight=1)
        ttk.Label(frame, text=label, font=("TkDefaultFont", 9, "bold")).grid(row=0, column=0, sticky="w")
        entry = ttk.Entry(frame, textvariable=var)
        entry.grid(row=1, column=0, sticky="ew")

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
        self.content_text = tk.Text(current_card, height=10, wrap="word", font=("TkDefaultFont", 15))
        self.content_text.grid(row=1, column=0, sticky="nsew", pady=(8, 8))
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
    def on_details_changed(self) -> None:
        s = self.state_data
        s.topic = self.topic_var.get()
        s.conversation_title = self.title_var.get()
        s.ai_generated_title = getattr(self, 'ai_title_var', tk.StringVar()).get()
        s.assistant_name = self.assistant_var.get()
        s.assistant_model = self.model_var.get()
        s.developer_name = self.dev_var.get()
        s.user_name = self.user_var.get()
        self.questions_cache = build_questions(s)
        s.save(STATE_PATH)
        self.render_all()

    def on_include_toggle(self) -> None:
        self.state_data.include_numbering = bool(self.include_num_var.get())
        self.state_data.save(STATE_PATH)
        self.render_current()

    def copy_current(self) -> None:
        idx = self.state_data.current_index
        q = self.questions_cache[idx]
        text = f"{idx + 1}. {q}" if (idx < 34 and self.state_data.include_numbering) else q
        try:
            self.clipboard_clear()
            self.clipboard_append(text)
            self.update()
            self.toast("Copied to clipboard")
        except Exception as e:
            messagebox.showwarning("Copy failed", str(e))

    def mark_asked_next(self) -> None:
        s = self.state_data
        s.asked[s.current_index] = True
        s.current_index = min(s.current_index + 1, 34)
        s.save(STATE_PATH)
        self.render_all()

    def reset_progress(self) -> None:
        s = self.state_data
        s.asked = [False] * 35
        s.current_index = 0
        s.complete_banner_dismissed = False
        s.save(STATE_PATH)
        self.toast("Progress reset")
        self.render_all()

    def hard_reset(self) -> None:
        self.state_data = RunnerState()
        self.questions_cache = build_questions(self.state_data)
        self.state_data.save(STATE_PATH)
        self.toast("Hard reset complete")
        self.render_all()

    def dismiss_complete(self) -> None:
        self.state_data.complete_banner_dismissed = True
        self.state_data.save(STATE_PATH)
        self.render_all()

    def start_new_run_keep_details(self) -> None:
        s = self.state_data
        s.asked = [False] * 35
        s.current_index = 0
        s.complete_banner_dismissed = False
        s.save(STATE_PATH)
        self.render_all()

    def jump_to(self, i: int) -> None:
        i = max(0, min(34, int(i)))
        self.state_data.current_index = i
        self.state_data.save(STATE_PATH)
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
        self.title(f"{APP_TITLE} — {msg}")
        self.after(1500, lambda: self.title(APP_TITLE))

    def on_close(self) -> None:
        try:
            self.state_data.save(STATE_PATH)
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
