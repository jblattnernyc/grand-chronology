#!/usr/bin/env python3
# gc_autorunner_gui.py
# Tkinter interface for the reliable Grand Chronology Autorunner.

from __future__ import annotations

from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from gc_autorunner_archive import (
    GC_TEXT_FILES_ROOT,
    apply_archive_checklist_updates,
    build_archive_report,
    build_spreadsheet_metadata,
    format_archive_report,
    format_spreadsheet_metadata,
    format_verifier_result,
    run_verifier_analysis,
)
from gc_autorunner_core import (
    ADVANCED_FIELDS,
    CHECKLIST_ITEM_LABELS,
    COMPLETION_CHECKLIST_DEFAULTS,
    DEFAULT_TOGGLE,
    TOTAL_PROMPTS,
    TOTAL_TOPICAL_PROMPTS,
    SessionState,
    all_prompts_completed,
    checklist_rows,
    completed_checklist_count,
    completed_prompt_count,
    current_prompt_label,
    current_prompt_text,
    format_utc_timestamp,
    load_session_state,
    mark_current_prompt_complete,
    move_next,
    move_previous,
    move_to_prompt,
    reset_completion_checklist,
    reset_prompt_progress,
    save_session_state,
    set_checklist_item,
    validate_prompt35_metadata,
)


APP_TITLE = "Grand Chronology Autorunner"

BASE_STYLE_OPTIONS = (
    "DEFAULT",
    "PROFESSIONAL",
    "FRIENDLY",
    "CANDID",
    "QUIRKY",
    "EFFICIENT",
    "NERDY",
    "CYNICAL",
)
LEVEL_OPTIONS = ("DEFAULT", "LESS", "MORE")
TOGGLE_OPTIONS = ("OFF", "ON")
CUSTOM_OPTIONS = ("NONE", "CUSTOM")
LANGUAGE_OPTIONS = ("English (US)", "Auto-detect")


def launch_gui(
    state_path: Path | str,
    initial_state: SessionState | None = None,
) -> int:
    app = AutorunnerGui(Path(state_path).expanduser(), initial_state=initial_state)
    app.mainloop()
    return 0


def gui_smoke_lines() -> list[str]:
    return [
        "GUI module import: PASS",
        f"Tkinter import: PASS (Tk {tk.TkVersion})",
        "Persistent window launch: not attempted by smoke test",
    ]


class AutorunnerGui(tk.Tk):
    def __init__(
        self,
        state_path: Path,
        initial_state: SessionState | None = None,
    ) -> None:
        super().__init__()
        self.state_path = state_path
        self.state = (initial_state or load_session_state(state_path)).normalize()
        self._rendering = False
        self._ready = False

        self.title(APP_TITLE)
        self.geometry("1240x880")
        self.minsize(1040, 720)

        self._configure_styles()
        self._build_variables()
        self._build_layout()
        self._bind_shortcuts()
        self._ready = True
        self._render_all()
        self.protocol("WM_DELETE_WINDOW", self._on_close)

    def _configure_styles(self) -> None:
        style = ttk.Style(self)
        style.configure("Header.TLabel", font=("TkDefaultFont", 13, "bold"))
        style.configure("Section.TLabel", font=("TkDefaultFont", 10, "bold"))
        style.configure("Small.TLabel", font=("TkDefaultFont", 9))
        style.configure("CurrentPrompt.TLabel", font=("TkDefaultFont", 11, "bold"))
        style.configure("Done.TButton")
        style.configure("Current.TButton")

    def _build_variables(self) -> None:
        state = self.state
        self.topic_var = tk.StringVar(value=state.topic)
        self.conversation_title_var = tk.StringVar(value=state.conversation_title)
        self.ai_generated_title_var = tk.StringVar(value=state.ai_generated_title)
        self.assistant_name_var = tk.StringVar(value=state.assistant_name)
        self.assistant_model_var = tk.StringVar(value=state.assistant_model)
        self.developer_name_var = tk.StringVar(value=state.developer_name)
        self.user_name_var = tk.StringVar(value=state.user_name)
        self.language_var = tk.StringVar(value=state.language)
        self.base_style_tone_var = tk.StringVar(value=state.base_style_tone)
        self.warm_var = tk.StringVar(value=state.warm)
        self.enthusiastic_var = tk.StringVar(value=state.enthusiastic)
        self.headers_lists_var = tk.StringVar(value=state.headers_lists)
        self.emoji_var = tk.StringVar(value=state.emoji)
        self.custom_instructions_mode_var = tk.StringVar(value=state.custom_instructions_mode)
        self.nickname_mode_var = tk.StringVar(value=state.nickname_mode)
        self.nickname_text_var = tk.StringVar(value=state.nickname_text)
        self.occupation_mode_var = tk.StringVar(value=state.occupation_mode)
        self.occupation_text_var = tk.StringVar(value=state.occupation_text)
        self.more_about_mode_var = tk.StringVar(value=state.more_about_mode)
        self.memory_saved_var = tk.StringVar(value=state.memory_saved)
        self.memory_browser_var = tk.StringVar(value=state.memory_browser)
        self.memory_chat_var = tk.StringVar(value=state.memory_chat)
        self.record_history_var = tk.StringVar(value=state.record_history)
        self.include_numbering_var = tk.BooleanVar(value=state.include_numbering)
        self.transcript_path_var = tk.StringVar(value=state.transcript_path)
        self.topic_directory_var = tk.StringVar(value=state.topic_directory)
        self.advanced_vars = {
            field_name: tk.StringVar(value=getattr(state, field_name, DEFAULT_TOGGLE))
            for field_name, _label in ADVANCED_FIELDS
        }
        self.checklist_vars = {
            key: tk.BooleanVar(value=bool(state.checklist.get(key, False)))
            for key in COMPLETION_CHECKLIST_DEFAULTS
        }

    def _build_layout(self) -> None:
        self.columnconfigure(0, weight=0)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        left_outer = ttk.Frame(self, padding=(10, 10, 4, 10))
        left_outer.grid(row=0, column=0, sticky="nsew")
        left_outer.rowconfigure(0, weight=1)

        self.left_canvas = tk.Canvas(left_outer, width=420, highlightthickness=0)
        self.left_scrollbar = ttk.Scrollbar(
            left_outer,
            orient="vertical",
            command=self.left_canvas.yview,
        )
        self.left_canvas.configure(yscrollcommand=self.left_scrollbar.set)
        self.left_canvas.grid(row=0, column=0, sticky="nsew")
        self.left_scrollbar.grid(row=0, column=1, sticky="ns")

        self.left_panel = ttk.Frame(self.left_canvas, padding=8)
        self.left_window = self.left_canvas.create_window(
            (0, 0),
            window=self.left_panel,
            anchor="nw",
        )
        self.left_panel.bind(
            "<Configure>",
            lambda _event: self.left_canvas.configure(
                scrollregion=self.left_canvas.bbox("all")
            ),
        )
        self.left_canvas.bind(
            "<Configure>",
            lambda event: self.left_canvas.itemconfigure(
                self.left_window,
                width=event.width,
            ),
        )
        self.left_canvas.bind("<Enter>", lambda _event: self._bind_mousewheel(True))
        self.left_canvas.bind("<Leave>", lambda _event: self._bind_mousewheel(False))

        self.right_panel = ttk.Frame(self, padding=(8, 10, 10, 10))
        self.right_panel.grid(row=0, column=1, sticky="nsew")
        self.right_panel.columnconfigure(0, weight=1)
        self.right_panel.rowconfigure(2, weight=1)
        self.right_panel.rowconfigure(5, weight=1)
        self.right_panel.rowconfigure(6, weight=1)

        self._build_metadata_panel()
        self._build_progress_panel()
        self._build_prompt_panel()
        self._build_grid_panel()
        self._build_validation_panel()
        self._build_checklist_panel()
        self._build_archive_panel()

    def _bind_mousewheel(self, active: bool) -> None:
        if active:
            self.bind_all("<MouseWheel>", self._on_mousewheel)
        else:
            self.unbind_all("<MouseWheel>")

    def _on_mousewheel(self, event: tk.Event) -> None:
        if event.delta:
            self.left_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _build_metadata_panel(self) -> None:
        row = 0
        ttk.Label(
            self.left_panel,
            text="Session Metadata",
            style="Header.TLabel",
        ).grid(row=row, column=0, sticky="w", pady=(0, 8))
        row += 1

        self._entry(row, "Topic", self.topic_var)
        row += 1
        self._entry(row, "Conversation title", self.conversation_title_var)
        row += 1
        self._entry(row, "AI-generated title", self.ai_generated_title_var)
        row += 1

        two_col = ttk.Frame(self.left_panel)
        two_col.grid(row=row, column=0, sticky="ew", pady=(2, 2))
        two_col.columnconfigure(0, weight=1)
        two_col.columnconfigure(1, weight=1)
        self._entry(0, "Assistant", self.assistant_name_var, parent=two_col, column=0)
        self._entry(0, "Model", self.assistant_model_var, parent=two_col, column=1)
        row += 1

        two_col = ttk.Frame(self.left_panel)
        two_col.grid(row=row, column=0, sticky="ew", pady=(2, 2))
        two_col.columnconfigure(0, weight=1)
        two_col.columnconfigure(1, weight=1)
        self._entry(0, "Developer", self.developer_name_var, parent=two_col, column=0)
        self._entry(0, "User", self.user_name_var, parent=two_col, column=1)
        row += 1

        row = self._section(row, "Settings")
        self._option_group(row, "Language", self.language_var, LANGUAGE_OPTIONS, columns=2)
        row += 1

        row = self._section(row, "Personalization")
        self._option_group(
            row,
            "Base style and tone",
            self.base_style_tone_var,
            BASE_STYLE_OPTIONS,
            columns=2,
        )
        row += 1

        row = self._section(row, "Characteristics")
        for label, var in (
            ("Warm", self.warm_var),
            ("Enthusiastic", self.enthusiastic_var),
            ("Headers and lists", self.headers_lists_var),
            ("Emoji", self.emoji_var),
        ):
            self._option_group(row, label, var, LEVEL_OPTIONS, columns=3)
            row += 1

        self.custom_instructions_text = self._mode_text(
            row,
            "Custom instructions",
            self.custom_instructions_mode_var,
            self.state.custom_instructions_text,
        )
        row += 1

        row = self._section(row, "About You")
        self.nickname_entry = self._mode_entry(
            row,
            "Nickname",
            self.nickname_mode_var,
            self.nickname_text_var,
        )
        row += 1
        self.occupation_entry = self._mode_entry(
            row,
            "Occupation",
            self.occupation_mode_var,
            self.occupation_text_var,
        )
        row += 1
        self.more_about_text = self._mode_text(
            row,
            "More about you",
            self.more_about_mode_var,
            self.state.more_about_text,
        )
        row += 1

        row = self._section(row, "Memory")
        for label, var in (
            ("Reference saved memories", self.memory_saved_var),
            ("Reference browser memories", self.memory_browser_var),
            ("Reference chat history", self.memory_chat_var),
        ):
            self._option_group(row, label, var, TOGGLE_OPTIONS, columns=2)
            row += 1

        row = self._section(row, "Record Mode")
        self._option_group(
            row,
            "Reference record history",
            self.record_history_var,
            TOGGLE_OPTIONS,
            columns=2,
        )
        row += 1

        row = self._section(row, "Advanced")
        for field_name, label in ADVANCED_FIELDS:
            self._option_group(
                row,
                label.title(),
                self.advanced_vars[field_name],
                TOGGLE_OPTIONS,
                columns=2,
            )
            row += 1

        ttk.Checkbutton(
            self.left_panel,
            text="Include numbering for prompts 1-34",
            variable=self.include_numbering_var,
            command=self._on_detail_changed,
        ).grid(row=row, column=0, sticky="w", pady=(8, 8))
        row += 1

        reset_frame = ttk.Frame(self.left_panel)
        reset_frame.grid(row=row, column=0, sticky="ew", pady=(4, 0))
        ttk.Button(
            reset_frame,
            text="Reset Progress",
            command=self._reset_progress,
        ).grid(row=0, column=0, sticky="w", padx=(0, 6))
        ttk.Button(
            reset_frame,
            text="Reset Checklist",
            command=self._reset_checklist,
        ).grid(row=0, column=1, sticky="w")
        row += 1

        self._bind_detail_variables()
        self._apply_mode_states()

    def _build_progress_panel(self) -> None:
        frame = ttk.Frame(self.right_panel, padding=8, relief="groove", borderwidth=1)
        frame.grid(row=0, column=0, sticky="ew")
        frame.columnconfigure(0, weight=1)

        header = ttk.Frame(frame)
        header.grid(row=0, column=0, sticky="ew")
        header.columnconfigure(0, weight=1)
        ttk.Label(header, text="Grand Chronology Autorunner", style="Header.TLabel").grid(
            row=0,
            column=0,
            sticky="w",
        )
        self.progress_label = ttk.Label(header, text="")
        self.progress_label.grid(row=0, column=1, sticky="e")

        self.progressbar = ttk.Progressbar(frame, maximum=TOTAL_PROMPTS)
        self.progressbar.grid(row=1, column=0, sticky="ew", pady=(8, 0))
        self.state_label = ttk.Label(frame, text="", style="Small.TLabel")
        self.state_label.grid(row=2, column=0, sticky="w", pady=(6, 0))

    def _build_prompt_panel(self) -> None:
        frame = ttk.Frame(self.right_panel, padding=8, relief="groove", borderwidth=1)
        frame.grid(row=2, column=0, sticky="nsew", pady=(8, 0))
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(1, weight=1)

        top = ttk.Frame(frame)
        top.grid(row=0, column=0, sticky="ew")
        top.columnconfigure(0, weight=1)
        self.current_label = ttk.Label(top, text="", style="CurrentPrompt.TLabel")
        self.current_label.grid(row=0, column=0, sticky="w")
        self.topic_label = ttk.Label(top, text="")
        self.topic_label.grid(row=0, column=1, sticky="e")

        self.prompt_text = tk.Text(
            frame,
            height=12,
            wrap="word",
            font=("TkDefaultFont", 14),
            padx=8,
            pady=8,
        )
        self.prompt_text.grid(row=1, column=0, sticky="nsew", pady=(8, 8))
        self.prompt_text.configure(state="disabled")

        controls = ttk.Frame(frame)
        controls.grid(row=2, column=0, sticky="ew")
        ttk.Button(
            controls,
            text="Copy Current",
            command=self._copy_current,
        ).grid(row=0, column=0, sticky="w", padx=(0, 6))
        ttk.Button(
            controls,
            text="Mark Complete and Advance",
            command=self._mark_complete_and_advance,
        ).grid(row=0, column=1, sticky="w", padx=(0, 6))
        ttk.Button(
            controls,
            text="Previous",
            command=self._previous_prompt,
        ).grid(row=0, column=2, sticky="w", padx=(12, 6))
        ttk.Button(
            controls,
            text="Next",
            command=self._next_prompt,
        ).grid(row=0, column=3, sticky="w")

        self.copy_status_label = ttk.Label(controls, text="")
        self.copy_status_label.grid(row=0, column=4, sticky="w", padx=(12, 0))

    def _build_grid_panel(self) -> None:
        frame = ttk.Frame(self.right_panel, padding=8, relief="groove", borderwidth=1)
        frame.grid(row=3, column=0, sticky="ew", pady=(8, 0))
        ttk.Label(frame, text="Prompt Index", style="Section.TLabel").grid(
            row=0,
            column=0,
            sticky="w",
        )
        grid = ttk.Frame(frame)
        grid.grid(row=1, column=0, sticky="ew", pady=(6, 0))
        self.prompt_buttons: list[ttk.Button] = []
        for index in range(TOTAL_PROMPTS):
            button = ttk.Button(
                grid,
                width=8,
                command=lambda target=index: self._jump_to_prompt(target),
            )
            button.grid(row=index // 7, column=index % 7, padx=2, pady=2)
            self.prompt_buttons.append(button)

    def _build_validation_panel(self) -> None:
        frame = ttk.Frame(self.right_panel, padding=8, relief="groove", borderwidth=1)
        frame.grid(row=4, column=0, sticky="ew", pady=(8, 0))
        frame.columnconfigure(0, weight=1)
        ttk.Label(frame, text="Prompt #35 Validation", style="Section.TLabel").grid(
            row=0,
            column=0,
            sticky="w",
        )
        self.validation_text = tk.Text(frame, height=5, wrap="word", padx=6, pady=6)
        self.validation_text.grid(row=1, column=0, sticky="ew", pady=(6, 0))
        self.validation_text.configure(state="disabled")

    def _build_checklist_panel(self) -> None:
        frame = ttk.Frame(self.right_panel, padding=8, relief="groove", borderwidth=1)
        frame.grid(row=5, column=0, sticky="nsew", pady=(8, 0))
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(1, weight=1)
        header = ttk.Frame(frame)
        header.grid(row=0, column=0, sticky="ew")
        header.columnconfigure(0, weight=1)
        ttk.Label(header, text="Post-Session Checklist", style="Section.TLabel").grid(
            row=0,
            column=0,
            sticky="w",
        )
        self.checklist_progress_label = ttk.Label(header, text="")
        self.checklist_progress_label.grid(row=0, column=1, sticky="e")

        checklist_body = ttk.Frame(frame)
        checklist_body.grid(row=1, column=0, sticky="nsew", pady=(6, 0))
        checklist_body.columnconfigure(0, weight=1)

        self.checklist_labels: dict[str, ttk.Label] = {}
        for row_index, (key, label, _done, hint) in enumerate(checklist_rows(self.state)):
            check = ttk.Checkbutton(
                checklist_body,
                text=label,
                variable=self.checklist_vars[key],
                command=lambda item=key: self._set_checklist_from_var(item),
            )
            check.grid(row=row_index * 2, column=0, sticky="w", pady=(2, 0))
            hint_label = ttk.Label(
                checklist_body,
                text=hint,
                wraplength=680,
                foreground="#555555",
                style="Small.TLabel",
            )
            hint_label.grid(row=row_index * 2 + 1, column=0, sticky="w", padx=(22, 0))
            self.checklist_labels[key] = hint_label

    def _build_archive_panel(self) -> None:
        frame = ttk.Frame(self.right_panel, padding=8, relief="groove", borderwidth=1)
        frame.grid(row=6, column=0, sticky="nsew", pady=(8, 0))
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(4, weight=1)

        ttk.Label(frame, text="Archival and Verifier Workflow", style="Section.TLabel").grid(
            row=0,
            column=0,
            sticky="w",
        )

        transcript_row = ttk.Frame(frame)
        transcript_row.grid(row=1, column=0, sticky="ew", pady=(6, 2))
        transcript_row.columnconfigure(1, weight=1)
        ttk.Label(transcript_row, text="Transcript").grid(row=0, column=0, sticky="w", padx=(0, 6))
        ttk.Entry(transcript_row, textvariable=self.transcript_path_var).grid(row=0, column=1, sticky="ew")
        ttk.Button(transcript_row, text="Browse", command=self._browse_transcript).grid(row=0, column=2, padx=(6, 0))

        topic_row = ttk.Frame(frame)
        topic_row.grid(row=2, column=0, sticky="ew", pady=(2, 6))
        topic_row.columnconfigure(1, weight=1)
        ttk.Label(topic_row, text="Topic directory").grid(row=0, column=0, sticky="w", padx=(0, 6))
        ttk.Entry(topic_row, textvariable=self.topic_directory_var).grid(row=0, column=1, sticky="ew")
        ttk.Button(topic_row, text="Browse", command=self._browse_topic_directory).grid(row=0, column=2, padx=(6, 0))

        buttons = ttk.Frame(frame)
        buttons.grid(row=3, column=0, sticky="ew")
        ttk.Button(buttons, text="Validate Archive", command=self._validate_archive).grid(row=0, column=0, padx=(0, 6))
        ttk.Button(buttons, text="Run Verifier", command=self._run_verifier).grid(row=0, column=1, padx=(0, 6))
        ttk.Button(buttons, text="Copy Spreadsheet Metadata", command=self._copy_spreadsheet_metadata).grid(row=0, column=2)

        self.archive_text = tk.Text(frame, height=8, wrap="word", padx=6, pady=6)
        self.archive_text.grid(row=4, column=0, sticky="nsew", pady=(6, 0))
        self.archive_text.configure(state="disabled")

    def _entry(
        self,
        row: int,
        label: str,
        variable: tk.StringVar,
        parent: ttk.Frame | None = None,
        column: int = 0,
    ) -> None:
        container = parent or self.left_panel
        frame = ttk.Frame(container)
        frame.grid(row=row, column=column, sticky="ew", padx=(0, 6), pady=(2, 4))
        frame.columnconfigure(0, weight=1)
        ttk.Label(frame, text=label, style="Small.TLabel").grid(row=0, column=0, sticky="w")
        entry = ttk.Entry(frame, textvariable=variable)
        entry.grid(row=1, column=0, sticky="ew")

    def _section(self, row: int, text: str) -> int:
        ttk.Label(self.left_panel, text=text, style="Section.TLabel").grid(
            row=row,
            column=0,
            sticky="w",
            pady=(12, 4),
        )
        return row + 1

    def _option_group(
        self,
        row: int,
        label: str,
        variable: tk.StringVar,
        options: tuple[str, ...],
        columns: int,
    ) -> None:
        frame = ttk.Frame(self.left_panel)
        frame.grid(row=row, column=0, sticky="ew", pady=(2, 2))
        ttk.Label(frame, text=label, style="Small.TLabel").grid(
            row=0,
            column=0,
            sticky="w",
        )
        options_frame = ttk.Frame(frame)
        options_frame.grid(row=1, column=0, sticky="w")
        for index, option in enumerate(options):
            ttk.Radiobutton(
                options_frame,
                text=option.title() if option.isupper() else option,
                variable=variable,
                value=option,
            ).grid(row=index // columns, column=index % columns, sticky="w", padx=(0, 8))

    def _mode_entry(
        self,
        row: int,
        label: str,
        mode_variable: tk.StringVar,
        text_variable: tk.StringVar,
    ) -> ttk.Entry:
        frame = ttk.Frame(self.left_panel)
        frame.grid(row=row, column=0, sticky="ew", pady=(2, 4))
        frame.columnconfigure(3, weight=1)
        ttk.Label(frame, text=label, style="Small.TLabel").grid(row=0, column=0, sticky="w")
        for index, option in enumerate(CUSTOM_OPTIONS):
            ttk.Radiobutton(
                frame,
                text=option.title(),
                variable=mode_variable,
                value=option,
            ).grid(row=0, column=index + 1, sticky="w", padx=(8, 0))
        entry = ttk.Entry(frame, textvariable=text_variable)
        entry.grid(row=0, column=3, sticky="ew", padx=(8, 0))
        return entry

    def _mode_text(
        self,
        row: int,
        label: str,
        mode_variable: tk.StringVar,
        text_value: str,
    ) -> tk.Text:
        frame = ttk.Frame(self.left_panel)
        frame.grid(row=row, column=0, sticky="ew", pady=(2, 4))
        frame.columnconfigure(0, weight=1)
        top = ttk.Frame(frame)
        top.grid(row=0, column=0, sticky="ew")
        ttk.Label(top, text=label, style="Small.TLabel").grid(row=0, column=0, sticky="w")
        for index, option in enumerate(CUSTOM_OPTIONS):
            ttk.Radiobutton(
                top,
                text=option.title(),
                variable=mode_variable,
                value=option,
            ).grid(row=0, column=index + 1, sticky="w", padx=(8, 0))
        text = tk.Text(frame, height=3, wrap="word", padx=4, pady=4)
        text.grid(row=1, column=0, sticky="ew", pady=(4, 0))
        text.insert("1.0", text_value)
        text.bind("<KeyRelease>", lambda _event: self._on_detail_changed())
        text.bind("<FocusOut>", lambda _event: self._on_detail_changed())
        return text

    def _bind_detail_variables(self) -> None:
        variables = [
            self.topic_var,
            self.conversation_title_var,
            self.ai_generated_title_var,
            self.assistant_name_var,
            self.assistant_model_var,
            self.developer_name_var,
            self.user_name_var,
            self.language_var,
            self.base_style_tone_var,
            self.warm_var,
            self.enthusiastic_var,
            self.headers_lists_var,
            self.emoji_var,
            self.custom_instructions_mode_var,
            self.nickname_mode_var,
            self.nickname_text_var,
            self.occupation_mode_var,
            self.occupation_text_var,
            self.more_about_mode_var,
            self.memory_saved_var,
            self.memory_browser_var,
            self.memory_chat_var,
            self.record_history_var,
            self.transcript_path_var,
            self.topic_directory_var,
            *self.advanced_vars.values(),
        ]
        for variable in variables:
            variable.trace_add("write", lambda *_args: self._on_detail_changed())

    def _apply_mode_states(self) -> None:
        self._set_text_enabled(
            self.custom_instructions_text,
            self.custom_instructions_mode_var.get() == "CUSTOM",
        )
        self._set_entry_enabled(
            self.nickname_entry,
            self.nickname_mode_var.get() == "CUSTOM",
        )
        self._set_entry_enabled(
            self.occupation_entry,
            self.occupation_mode_var.get() == "CUSTOM",
        )
        self._set_text_enabled(
            self.more_about_text,
            self.more_about_mode_var.get() == "CUSTOM",
        )

    def _set_entry_enabled(self, entry: ttk.Entry, enabled: bool) -> None:
        entry.configure(state="normal" if enabled else "disabled")

    def _set_text_enabled(self, text: tk.Text, enabled: bool) -> None:
        text.configure(state="normal" if enabled else "disabled")

    def _bind_shortcuts(self) -> None:
        self.bind_all("<Command-c>", self._copy_shortcut)
        self.bind_all("<Control-c>", self._copy_shortcut)
        self.bind("<Return>", self._return_shortcut)
        self.bind("<Left>", lambda _event: self._previous_prompt())
        self.bind("<Right>", lambda _event: self._next_prompt())

    def _copy_shortcut(self, _event: tk.Event) -> str | None:
        if self._focus_is_text_widget():
            return None
        self._copy_current()
        return "break"

    def _return_shortcut(self, _event: tk.Event) -> str | None:
        if self._focus_is_text_widget():
            return None
        self._mark_complete_and_advance()
        return "break"

    def _focus_is_text_widget(self) -> bool:
        focused = self.focus_get()
        return isinstance(focused, (tk.Entry, ttk.Entry, tk.Text))

    def _on_detail_changed(self) -> None:
        if not self._ready or self._rendering:
            return
        self._sync_state_from_controls()
        self._save_state()
        self._apply_mode_states()
        self._render_all()

    def _sync_state_from_controls(self) -> None:
        state = self.state
        state.topic = self.topic_var.get()
        state.conversation_title = self.conversation_title_var.get()
        state.ai_generated_title = self.ai_generated_title_var.get()
        state.assistant_name = self.assistant_name_var.get()
        state.assistant_model = self.assistant_model_var.get()
        state.developer_name = self.developer_name_var.get()
        state.user_name = self.user_name_var.get()
        state.language = self.language_var.get()
        state.base_style_tone = self.base_style_tone_var.get()
        state.warm = self.warm_var.get()
        state.enthusiastic = self.enthusiastic_var.get()
        state.headers_lists = self.headers_lists_var.get()
        state.emoji = self.emoji_var.get()
        state.custom_instructions_mode = self.custom_instructions_mode_var.get()
        state.custom_instructions_text = self.custom_instructions_text.get("1.0", "end-1c")
        state.nickname_mode = self.nickname_mode_var.get()
        state.nickname_text = self.nickname_text_var.get()
        state.occupation_mode = self.occupation_mode_var.get()
        state.occupation_text = self.occupation_text_var.get()
        state.more_about_mode = self.more_about_mode_var.get()
        state.more_about_text = self.more_about_text.get("1.0", "end-1c")
        state.memory_saved = self.memory_saved_var.get()
        state.memory_browser = self.memory_browser_var.get()
        state.memory_chat = self.memory_chat_var.get()
        state.record_history = self.record_history_var.get()
        state.include_numbering = bool(self.include_numbering_var.get())
        state.transcript_path = self.transcript_path_var.get()
        state.topic_directory = self.topic_directory_var.get()
        for field_name, variable in self.advanced_vars.items():
            setattr(state, field_name, variable.get())
        if state.topic and not state.session_started_iso:
            state.session_started_iso = format_utc_timestamp().iso_8601
        state.normalize()

    def _save_state(self) -> None:
        save_session_state(self.state, self.state_path)

    def _copy_current(self) -> None:
        self._sync_state_from_controls()
        timestamp = format_utc_timestamp()
        prompt = current_prompt_text(self.state, timestamp=timestamp)
        try:
            self.clipboard_clear()
            self.clipboard_append(prompt)
            self.update()
        except tk.TclError as exc:
            messagebox.showerror("Copy Current", f"Could not copy the current prompt: {exc}")
            return
        self.copy_status_label.configure(text="Copied.")
        self.after(1800, lambda: self.copy_status_label.configure(text=""))
        self._save_state()
        self._render_all()

    def _mark_complete_and_advance(self) -> None:
        self._sync_state_from_controls()
        mark_current_prompt_complete(self.state)
        self._save_state()
        self._render_all()

    def _previous_prompt(self) -> None:
        self._sync_state_from_controls()
        move_previous(self.state)
        self._save_state()
        self._render_all()

    def _next_prompt(self) -> None:
        self._sync_state_from_controls()
        move_next(self.state)
        self._save_state()
        self._render_all()

    def _jump_to_prompt(self, index: int) -> None:
        self._sync_state_from_controls()
        move_to_prompt(self.state, index)
        self._save_state()
        self._render_all()

    def _reset_progress(self) -> None:
        if not messagebox.askyesno(
            "Reset Progress",
            "Reset prompt completion progress for this local Autorunner session?",
        ):
            return
        self._sync_state_from_controls()
        reset_prompt_progress(self.state)
        self._save_state()
        self._render_all()

    def _reset_checklist(self) -> None:
        if not messagebox.askyesno(
            "Reset Checklist",
            "Reset the post-session checklist for this local Autorunner session?",
        ):
            return
        reset_completion_checklist(self.state)
        for key, variable in self.checklist_vars.items():
            variable.set(bool(self.state.checklist.get(key, False)))
        self._save_state()
        self._render_all()

    def _set_checklist_from_var(self, key: str) -> None:
        set_checklist_item(self.state, key, self.checklist_vars[key].get())
        self._save_state()
        self._render_all()

    def _browse_transcript(self) -> None:
        path = filedialog.askopenfilename(
            parent=self,
            title="Select exported Grand Chronology Markdown transcript",
            filetypes=(("Markdown", "*.md *.markdown"), ("All files", "*.*")),
        )
        if path:
            self.transcript_path_var.set(path)

    def _browse_topic_directory(self) -> None:
        path = filedialog.askdirectory(
            parent=self,
            title="Select GC TEXT FILES topic directory",
            initialdir=str(GC_TEXT_FILES_ROOT),
            mustexist=False,
        )
        if path:
            self.topic_directory_var.set(path)

    def _validate_archive(self) -> None:
        self._sync_state_from_controls()
        report = build_archive_report(
            self.state,
            transcript_path=self.state.transcript_path,
            topic_directory=self.state.topic_directory,
        )
        apply_archive_checklist_updates(self.state, report)
        self._save_state()
        self._render_all()
        self._set_text_content(self.archive_text, "\n".join(format_archive_report(report)))

    def _run_verifier(self) -> None:
        self._sync_state_from_controls()
        if not self.state.transcript_path:
            messagebox.showwarning("Run Verifier", "Select an exported Markdown transcript first.")
            return
        result = run_verifier_analysis(self.state.transcript_path)
        if not result.error:
            self.state.checklist["verifier_run"] = True
        self._save_state()
        self._render_all()
        self._set_text_content(self.archive_text, "\n".join(format_verifier_result(result)))

    def _copy_spreadsheet_metadata(self) -> None:
        self._sync_state_from_controls()
        metadata = build_spreadsheet_metadata(
            self.state,
            transcript_path=self.state.transcript_path,
        )
        try:
            self.clipboard_clear()
            self.clipboard_append(metadata.to_tsv(include_header=True))
            self.update()
        except tk.TclError as exc:
            messagebox.showerror("Spreadsheet Metadata", f"Could not copy spreadsheet metadata: {exc}")
            return
        self._save_state()
        self._render_all()
        self._set_text_content(self.archive_text, "\n".join(format_spreadsheet_metadata(metadata)))
        self.after(1800, lambda: self.title(APP_TITLE))
        self.title(f"{APP_TITLE} - Spreadsheet metadata copied")

    def _render_all(self) -> None:
        self._rendering = True
        try:
            self.state.normalize()
            self._render_progress()
            self._render_current_prompt()
            self._render_prompt_grid()
            self._render_prompt35_validation()
            self._render_checklist()
            self._render_archive_guidance()
        finally:
            self._rendering = False

    def _render_progress(self) -> None:
        completed = completed_prompt_count(self.state)
        self.progressbar.configure(value=completed)
        self.progress_label.configure(text=f"{completed}/{TOTAL_PROMPTS} complete")
        state_text = f"State: {self.state_path}"
        if self.state.session_started_iso:
            state_text += f" | Started: {self.state.session_started_iso}"
        if all_prompts_completed(self.state):
            state_text += " | All prompts marked complete"
        self.state_label.configure(text=state_text)

    def _render_current_prompt(self) -> None:
        timestamp = format_utc_timestamp()
        self.current_label.configure(text=current_prompt_label(self.state))
        self.topic_label.configure(text=f"Topic: {self.state.topic or '(x)'}")
        self._set_text_content(self.prompt_text, current_prompt_text(self.state, timestamp=timestamp))

    def _render_prompt_grid(self) -> None:
        for index, button in enumerate(self.prompt_buttons):
            markers: list[str] = [f"{index + 1:02d}"]
            if self.state.asked[index]:
                markers.append("done")
            if index == self.state.current_index:
                markers.append("current")
            button.configure(text=" ".join(markers))

    def _render_prompt35_validation(self) -> None:
        if self.state.current_index != TOTAL_TOPICAL_PROMPTS:
            self._set_text_content(
                self.validation_text,
                "Prompt #35 validation appears here when Prompt #35 is current.",
            )
            return
        timestamp = format_utc_timestamp()
        prompt35 = current_prompt_text(
            self.state,
            timestamp=timestamp,
            include_numbering=False,
        )
        result = validate_prompt35_metadata(prompt35)
        if result.is_complete:
            lines = ["Prompt #35 metadata validation: PASS"]
        else:
            lines = ["Prompt #35 metadata validation: WARNING"]
            if result.missing_fields:
                lines.append("Missing or placeholder fields:")
                lines.extend(f"- {field}" for field in result.missing_fields)
            if result.errors:
                lines.append("Format errors:")
                lines.extend(f"- {error}" for error in result.errors)
            lines.append("Review Prompt #35 metadata before copying or marking it complete.")
        self._set_text_content(self.validation_text, "\n".join(lines))

    def _render_checklist(self) -> None:
        completed = completed_checklist_count(self.state)
        total = len(CHECKLIST_ITEM_LABELS)
        self.checklist_progress_label.configure(text=f"{completed}/{total} complete")
        for key, variable in self.checklist_vars.items():
            desired = bool(self.state.checklist.get(key, False))
            if variable.get() != desired:
                variable.set(desired)

    def _render_archive_guidance(self) -> None:
        if self.state.transcript_path or self.state.topic_directory:
            report = build_archive_report(
                self.state,
                transcript_path=self.state.transcript_path,
                topic_directory=self.state.topic_directory,
            )
            self._set_text_content(self.archive_text, "\n".join(format_archive_report(report)))
        else:
            self._set_text_content(
                self.archive_text,
                "Select an exported Markdown transcript to validate filename, placement, verifier readiness, and spreadsheet metadata.",
            )

    def _set_text_content(self, widget: tk.Text, content: str) -> None:
        widget.configure(state="normal")
        widget.delete("1.0", "end")
        widget.insert("1.0", content)
        widget.configure(state="disabled")

    def _on_close(self) -> None:
        self._sync_state_from_controls()
        self._save_state()
        self.destroy()


__all__ = [
    "APP_TITLE",
    "AutorunnerGui",
    "gui_smoke_lines",
    "launch_gui",
]
