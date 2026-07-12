#!/usr/bin/env python3
# gc_autorunner.py
# Grand Chronology Autorunner (reliable assisted-runner entry point).

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

from gc_autorunner_archive import (
    apply_archive_checklist_updates,
    build_archive_report,
    build_spreadsheet_metadata,
    format_archive_report,
    format_spreadsheet_metadata,
    format_verifier_result,
    run_verifier_analysis,
)
from gc_autorunner_core import (
    APP_PHASE,
    DEFAULT_STATE_PATH,
    GC_QUESTIONS_BASE,
    SUMMARY_REQUEST_PHRASE,
    TOTAL_PROMPTS,
    TOTAL_TOPICAL_PROMPTS,
    CHECKLIST_ITEM_LABELS,
    SessionState,
    TimestampFormats,
    all_prompts_completed,
    build_prompt_sequence,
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
    reset_session_progress,
    save_session_state,
    set_checklist_item,
    validate_base_prompt_count,
    validate_prompt35_metadata,
)

APP_NAME = "Grand Chronology Autorunner"
APP_STATUS = "Archived assisted-workflow Autorunner preserved for auxiliary use"
PROJECT_ROOT = Path(__file__).resolve().parents[5]
CORE_MODULE_PATH = Path(__file__).resolve().parent / "gc_autorunner_core.py"
GC_RUNNER_PATH = PROJECT_ROOT / "GC APPS" / "GC RUNNER" / "gc_runner.py"
LEGACY_GC_RUNNER_STATE_PATH = Path.home() / ".grand_chronology_state.json"
PLAYWRIGHT_ARCHIVE_PATH = (
    Path(__file__).resolve().parent.parent
    / "GC PLAYWRIGHT AUTORUNNER"
    / "gc_playwright_autorunner.py"
)
API_ARCHIVE_PATH = (
    Path(__file__).resolve().parent.parent
    / "GC AUTORUNNER API"
    / "gc_autorunner_api.py"
)


class ClipboardError(RuntimeError):
    pass


def copy_to_clipboard(text: str) -> None:
    if sys.platform == "darwin":
        try:
            subprocess.run(["pbcopy"], input=text, text=True, check=True)
            return
        except (OSError, subprocess.CalledProcessError) as exc:
            raise ClipboardError(f"pbcopy failed: {exc}") from exc

    try:
        import tkinter as tk

        root = tk.Tk()
        root.withdraw()
        root.clipboard_clear()
        root.clipboard_append(text)
        root.update()
        root.destroy()
    except Exception as exc:  # pragma: no cover - platform/display dependent
        raise ClipboardError(f"clipboard copy failed: {exc}") from exc


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Grand Chronology Autorunner reliable assisted-runner CLI. "
            "It prepares and tracks prompts for a human-operated ChatGPT session."
        )
    )
    parser.add_argument(
        "--status",
        action="store_true",
        help="Print implementation status and related paths.",
    )
    parser.add_argument(
        "--state-path",
        type=Path,
        default=DEFAULT_STATE_PATH,
        help="Readable JSON state path. Defaults to ~/.grand_chronology_autorunner_state.json.",
    )

    metadata = parser.add_argument_group("session metadata")
    metadata.add_argument("--topic", help="Topic substituted for standalone lowercase x.")
    metadata.add_argument("--conversation-title", help="Prompt #35 bracketed topic/title.")
    metadata.add_argument("--ai-generated-title", help="Prompt #35 AI-generated title.")
    metadata.add_argument("--assistant-name", help="Assistant name for Prompt #35.")
    metadata.add_argument("--assistant-model", help="Assistant model for Prompt #35.")
    metadata.add_argument("--developer-name", help="Developer name for Prompt #35.")
    metadata.add_argument("--user-name", help="User name for Prompt #35.")
    metadata.add_argument("--language", help="Language setting for Prompt #35.")
    metadata.add_argument("--base-style-tone", help="Base style and tone setting.")
    metadata.add_argument("--warm", help="Warm characteristic setting.")
    metadata.add_argument("--enthusiastic", help="Enthusiastic characteristic setting.")
    metadata.add_argument("--headers-lists", help="Headers and lists characteristic setting.")
    metadata.add_argument("--emoji", help="Emoji characteristic setting.")
    metadata.add_argument("--custom-instructions", help="Custom instructions text.")
    metadata.add_argument("--nickname", help="Nickname personalization text.")
    metadata.add_argument("--occupation", help="Occupation personalization text.")
    metadata.add_argument("--more-about", help="More-about-you personalization text.")
    metadata.add_argument("--memory-saved", help="Reference saved memories setting.")
    metadata.add_argument("--memory-browser", help="Reference browser memories setting.")
    metadata.add_argument("--memory-chat", help="Reference chat history setting.")
    metadata.add_argument("--record-history", help="Reference record history setting.")
    metadata.add_argument("--adv-web-search", help="Advanced web search setting.")
    metadata.add_argument("--adv-canvas", help="Advanced canvas setting.")
    metadata.add_argument("--adv-chatgpt-voice", help="Advanced ChatGPT voice setting.")
    metadata.add_argument("--adv-advanced-voice", help="Advanced voice setting.")
    metadata.add_argument("--adv-connector-search", help="Advanced connector search setting.")
    metadata.add_argument(
        "--include-numbering",
        dest="include_numbering",
        action="store_true",
        default=None,
        help="Include prompt numbers when displaying or copying prompts 1-34.",
    )
    metadata.add_argument(
        "--no-include-numbering",
        dest="include_numbering",
        action="store_false",
        help="Do not include prompt numbers when displaying or copying prompts 1-34.",
    )

    actions = parser.add_argument_group("assisted-runner actions")
    actions.add_argument(
        "--gui",
        action="store_true",
        help="Launch the persistent Tkinter assisted-runner interface.",
    )
    actions.add_argument(
        "--gui-smoke-test",
        action="store_true",
        help="Check GUI import readiness without opening a persistent window.",
    )
    actions.add_argument("--show-current", action="store_true", help="Display the current prompt.")
    actions.add_argument("--list-prompts", action="store_true", help="Display all 35 generated prompts.")
    actions.add_argument("--copy-current", action="store_true", help="Copy the current prompt to the clipboard.")
    actions.add_argument(
        "--validate-prompt35",
        action="store_true",
        help="Validate Prompt #35 metadata and print warnings for missing or placeholder fields.",
    )
    actions.add_argument(
        "--mark-complete",
        action="store_true",
        help="Mark the current prompt complete and advance to the next prompt.",
    )
    actions.add_argument("--next", action="store_true", help="Move to the next prompt without marking complete.")
    actions.add_argument("--previous", action="store_true", help="Move to the previous prompt.")
    actions.add_argument(
        "--set-index",
        type=int,
        choices=range(1, TOTAL_PROMPTS + 1),
        metavar="1-35",
        help="Move to a specific user-facing prompt number.",
    )
    actions.add_argument("--reset-progress", action="store_true", help="Reset prompt completion progress.")
    actions.add_argument(
        "--show-checklist",
        action="store_true",
        help="Display the post-session archival checklist.",
    )
    actions.add_argument(
        "--list-checklist-items",
        action="store_true",
        help="List checklist item keys accepted by --check and --uncheck.",
    )
    actions.add_argument(
        "--check",
        action="append",
        default=[],
        metavar="ITEM",
        help="Mark a checklist item complete. Accepts a key or item number.",
    )
    actions.add_argument(
        "--uncheck",
        action="append",
        default=[],
        metavar="ITEM",
        help="Mark a checklist item incomplete. Accepts a key or item number.",
    )
    actions.add_argument(
        "--reset-checklist",
        action="store_true",
        help="Clear all checklist completion marks.",
    )
    actions.add_argument(
        "--new-session",
        action="store_true",
        help="Start a fresh state before applying metadata options.",
    )
    actions.add_argument(
        "--no-save",
        action="store_true",
        help="Do not write state changes to disk.",
    )

    archive = parser.add_argument_group("archival and verifier workflow")
    archive.add_argument(
        "--transcript-path",
        type=Path,
        help="Exported Markdown transcript path for archival validation or verifier analysis.",
    )
    archive.add_argument(
        "--topic-directory",
        type=Path,
        help="Expected topic directory under GC TEXT FILES.",
    )
    archive.add_argument(
        "--show-archive-guidance",
        action="store_true",
        help="Display archival placement, filename, and verifier guidance.",
    )
    archive.add_argument(
        "--validate-archive",
        action="store_true",
        help="Validate transcript path, filename convention, and placement guidance.",
    )
    archive.add_argument(
        "--show-spreadsheet-metadata",
        action="store_true",
        help="Display spreadsheet-ready metadata for manual Numbers entry.",
    )
    archive.add_argument(
        "--copy-spreadsheet-metadata",
        action="store_true",
        help="Copy spreadsheet-ready metadata as a tab-separated row.",
    )
    archive.add_argument(
        "--run-verifier",
        action="store_true",
        help="Run local verifier analysis on the selected transcript path.",
    )
    return parser


def update_if_provided(state: SessionState, attr_name: str, value: object) -> None:
    if value is not None:
        setattr(state, attr_name, value)


def apply_metadata_args(state: SessionState, args: argparse.Namespace) -> None:
    direct_fields = {
        "topic": args.topic,
        "conversation_title": args.conversation_title,
        "ai_generated_title": args.ai_generated_title,
        "assistant_name": args.assistant_name,
        "assistant_model": args.assistant_model,
        "developer_name": args.developer_name,
        "user_name": args.user_name,
        "language": args.language,
        "base_style_tone": args.base_style_tone,
        "warm": args.warm,
        "enthusiastic": args.enthusiastic,
        "headers_lists": args.headers_lists,
        "emoji": args.emoji,
        "memory_saved": args.memory_saved,
        "memory_browser": args.memory_browser,
        "memory_chat": args.memory_chat,
        "record_history": args.record_history,
        "adv_web_search": args.adv_web_search,
        "adv_canvas": args.adv_canvas,
        "adv_chatgpt_voice": args.adv_chatgpt_voice,
        "adv_advanced_voice": args.adv_advanced_voice,
        "adv_connector_search": args.adv_connector_search,
    }
    for attr_name, value in direct_fields.items():
        update_if_provided(state, attr_name, value)

    if args.custom_instructions is not None:
        state.custom_instructions_mode = "CUSTOM" if args.custom_instructions.strip() else "NONE"
        state.custom_instructions_text = args.custom_instructions
    if args.nickname is not None:
        state.nickname_mode = "CUSTOM" if args.nickname.strip() else "NONE"
        state.nickname_text = args.nickname
    if args.occupation is not None:
        state.occupation_mode = "CUSTOM" if args.occupation.strip() else "NONE"
        state.occupation_text = args.occupation
    if args.more_about is not None:
        state.more_about_mode = "CUSTOM" if args.more_about.strip() else "NONE"
        state.more_about_text = args.more_about
    if args.include_numbering is not None:
        state.include_numbering = bool(args.include_numbering)
    if state.topic and not state.session_started_iso:
        state.session_started_iso = format_utc_timestamp().iso_8601
    state.normalize()


def apply_navigation_args(state: SessionState, args: argparse.Namespace) -> None:
    if args.reset_progress:
        reset_session_progress(state)
    if args.set_index is not None:
        move_to_prompt(state, args.set_index - 1)
    if args.previous:
        move_previous(state)
    if args.next:
        move_next(state)


def apply_checklist_args(state: SessionState, args: argparse.Namespace) -> list[str]:
    messages: list[str] = []
    if args.reset_checklist:
        reset_completion_checklist(state)
        messages.append("Completion checklist reset.")
    for item in args.check:
        key = set_checklist_item(state, item, True)
        messages.append(f"Checked: {CHECKLIST_ITEM_LABELS[key]}")
    for item in args.uncheck:
        key = set_checklist_item(state, item, False)
        messages.append(f"Unchecked: {CHECKLIST_ITEM_LABELS[key]}")
    return messages


def apply_archive_args(state: SessionState, args: argparse.Namespace) -> None:
    if args.transcript_path is not None:
        state.transcript_path = str(args.transcript_path.expanduser())
    if args.topic_directory is not None:
        state.topic_directory = str(args.topic_directory.expanduser())
    state.normalize()


def render_status(state_path: Path) -> None:
    base_validation = validate_base_prompt_count()
    sample_prompt_count = len(build_prompt_sequence("x"))

    print(APP_NAME)
    print(f"Status: {APP_STATUS}")
    print(f"Phase: {APP_PHASE}")
    print()
    print("Assisted-runner protocol helpers:")
    print(f"  Core module: {CORE_MODULE_PATH}")
    print(f"  State path: {state_path.expanduser()}")
    print(f"  Canonical topical prompts: {len(GC_QUESTIONS_BASE)}")
    print(f"  Full prompt sequence: {sample_prompt_count}")
    print(f"  Base prompt validation: {'PASS' if base_validation else 'FAIL'}")
    print(f"  Prompt #35 summary phrase: {SUMMARY_REQUEST_PHRASE}")
    print()
    print("Archive status:")
    print("  This assisted-workflow Autorunner is preserved under docs for auxiliary use.")
    print("  The active GC AUTORUNNER root is now reserved for supervised automation through Chrome ChatGPT web sessions or ChatGPT.app.")
    print("  No automatic legacy-state import is performed.")
    print()
    print("Legacy runner baseline:")
    print(f"  {GC_RUNNER_PATH}")
    print(f"  Legacy state path: {LEGACY_GC_RUNNER_STATE_PATH}")
    print()
    print("Archived implementations:")
    print(f"  Playwright: {PLAYWRIGHT_ARCHIVE_PATH}")
    print(f"  API: {API_ARCHIVE_PATH}")
    print()
    print("This preserved workflow prepares and copies prompts for normal Chrome ChatGPT use.")
    print("It does not automate login, human verification, the ChatGPT DOM, or API submission.")
    print()
    print("Phase 6 interface:")
    print('  python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --gui')
    print("  The GUI is a persistent local assisted-runner interface.")
    print()
    print("Phase 7 archival and verifier workflow:")
    print("  --transcript-path PATH --validate-archive")
    print("  --transcript-path PATH --run-verifier")
    print("  --transcript-path PATH --show-spreadsheet-metadata")
    print()
    print("Phase 8 migration policy:")
    print("  Autorunner state remains separate at ~/.grand_chronology_autorunner_state.json.")
    print("  Legacy gc_runner.py state remains separate at ~/.grand_chronology_state.json.")
    print("  Manual review is preferred over automatic migration.")


def render_gui_smoke_test() -> int:
    try:
        from gc_autorunner_gui import gui_smoke_lines
    except Exception as exc:
        print("GUI module import: UNAVAILABLE")
        print(f"Reason: {exc.__class__.__name__}: {exc}")
        print("The CLI remains available. Use a Python build with Tkinter to launch --gui.")
        return 0

    for line in gui_smoke_lines():
        print(line)
    return 0


def launch_gui_interface(state_path: Path, state: SessionState) -> int:
    try:
        from gc_autorunner_gui import launch_gui
    except Exception as exc:
        print(f"GUI unavailable: {exc.__class__.__name__}: {exc}", file=sys.stderr)
        print("Use a Python build with Tkinter, or continue with the CLI workflow.", file=sys.stderr)
        return 2

    try:
        return launch_gui(state_path, initial_state=state)
    except Exception as exc:  # pragma: no cover - display availability dependent
        print(f"GUI launch failed: {exc.__class__.__name__}: {exc}", file=sys.stderr)
        return 2


def render_checklist_item_keys() -> None:
    print("Completion checklist items:")
    for index, (key, label) in enumerate(CHECKLIST_ITEM_LABELS.items(), start=1):
        print(f"{index}. {key} - {label}")


def render_completion_checklist(state: SessionState) -> None:
    completed = completed_checklist_count(state)
    total = len(CHECKLIST_ITEM_LABELS)
    print("Post-Session Archival Checklist")
    print(f"Progress: {completed}/{total} complete")
    print()
    for index, (key, label, done, hint) in enumerate(checklist_rows(state), start=1):
        mark = "x" if done else " "
        print(f"[{mark}] {index}. {label}")
        print(f"    Key: {key}")
        print(f"    Note: {hint}")
    print()
    print("Checklist commands:")
    print('  python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --check ITEM')
    print('  python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --uncheck ITEM')
    print('  python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py" --reset-checklist')
    print()
    print("This checklist is advisory. It does not move files, edit spreadsheets, run the verifier, or modify transcripts.")


def validate_prompt35_state(
    state: SessionState,
    timestamp: TimestampFormats | None = None,
):
    prompts = build_prompt_sequence(state, timestamp=timestamp)
    return validate_prompt35_metadata(prompts[TOTAL_TOPICAL_PROMPTS])


def prompt35_validation_lines(
    state: SessionState,
    timestamp: TimestampFormats | None = None,
) -> list[str]:
    result = validate_prompt35_state(state, timestamp=timestamp)
    if result.is_complete:
        return ["Prompt #35 metadata validation: PASS"]

    lines = ["Prompt #35 metadata validation: WARNING"]
    if result.missing_fields:
        lines.append("Missing or placeholder fields:")
        lines.extend(f"- {field}" for field in result.missing_fields)
    if result.errors:
        lines.append("Format errors:")
        lines.extend(f"- {error}" for error in result.errors)
    lines.append("Review Prompt #35 metadata before copying or marking it complete.")
    return lines


def render_prompt35_validation(
    state: SessionState,
    timestamp: TimestampFormats | None = None,
) -> None:
    for line in prompt35_validation_lines(state, timestamp=timestamp):
        print(line)


def render_progress_line(state: SessionState, state_path: Path) -> None:
    completed = completed_prompt_count(state)
    print(f"State: {state_path.expanduser()}")
    print(f"Topic: {state.topic or '(x)'}")
    print(f"Progress: {completed}/35 complete")
    print(f"Current: {current_prompt_label(state)}")
    if state.session_started_iso:
        print(f"Session started: {state.session_started_iso}")


def render_current(
    state: SessionState,
    state_path: Path,
    timestamp: TimestampFormats | None = None,
    show_prompt35_validation: bool = True,
) -> None:
    render_progress_line(state, state_path)
    print()
    if show_prompt35_validation and state.current_index == TOTAL_TOPICAL_PROMPTS:
        render_prompt35_validation(state, timestamp=timestamp)
        print()
    print(current_prompt_text(state, timestamp=timestamp))


def render_prompt_list(state: SessionState, timestamp: TimestampFormats | None = None) -> None:
    prompts = build_prompt_sequence(state, timestamp=timestamp)
    for index, prompt in enumerate(prompts):
        if index < TOTAL_TOPICAL_PROMPTS and state.include_numbering:
            print(f"{index + 1}. {prompt}")
        else:
            if index == TOTAL_TOPICAL_PROMPTS:
                print("35. [TIMESTAMP BLOCK]")
            print(prompt)
        print()


def archive_action_requested(args: argparse.Namespace) -> bool:
    return any(
        (
            args.transcript_path is not None,
            args.topic_directory is not None,
            args.show_archive_guidance,
            args.validate_archive,
            args.show_spreadsheet_metadata,
            args.copy_spreadsheet_metadata,
            args.run_verifier,
        )
    )


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    state_path = args.state_path.expanduser()

    if args.status:
        render_status(state_path)
        return 0
    if args.gui_smoke_test:
        return render_gui_smoke_test()
    if args.list_checklist_items:
        render_checklist_item_keys()
        return 0

    state = SessionState() if args.new_session else load_session_state(state_path)
    apply_metadata_args(state, args)
    apply_archive_args(state, args)
    apply_navigation_args(state, args)
    try:
        checklist_messages = apply_checklist_args(state, args)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2

    if args.gui:
        if not args.no_save:
            save_session_state(state, state_path)
        return launch_gui_interface(state_path, state)

    render_timestamp = format_utc_timestamp()
    archive_report = None
    spreadsheet_metadata = None
    verifier_result = None

    if archive_action_requested(args):
        archive_report = build_archive_report(
            state,
            transcript_path=state.transcript_path,
            topic_directory=state.topic_directory,
            project_root=PROJECT_ROOT,
        )
        if args.validate_archive:
            checklist_messages.extend(apply_archive_checklist_updates(state, archive_report))

    if args.show_spreadsheet_metadata or args.copy_spreadsheet_metadata:
        spreadsheet_metadata = build_spreadsheet_metadata(
            state,
            transcript_path=state.transcript_path,
        )

    if args.run_verifier:
        if not state.transcript_path:
            print("Verifier execution requires --transcript-path.", file=sys.stderr)
            return 2
        verifier_result = run_verifier_analysis(
            state.transcript_path,
            project_root=PROJECT_ROOT,
        )
        if not verifier_result.error:
            state.checklist["verifier_run"] = True

    copied = False
    copied_spreadsheet = False
    if args.copy_current:
        text_to_copy = current_prompt_text(state, timestamp=render_timestamp)
        try:
            copy_to_clipboard(text_to_copy)
            copied = True
        except ClipboardError as exc:
            print(f"Copy failed: {exc}", file=sys.stderr)
            return 2
    if args.copy_spreadsheet_metadata:
        if spreadsheet_metadata is None:
            spreadsheet_metadata = build_spreadsheet_metadata(
                state,
                transcript_path=state.transcript_path,
            )
        try:
            copy_to_clipboard(spreadsheet_metadata.to_tsv(include_header=True))
            copied_spreadsheet = True
        except ClipboardError as exc:
            print(f"Copy failed: {exc}", file=sys.stderr)
            return 2

    marked_index: int | None = None
    if args.mark_complete:
        marked_index = mark_current_prompt_complete(state)

    if not args.no_save:
        save_session_state(state, state_path)

    if copied:
        print("Copied current prompt to clipboard.")
    if copied_spreadsheet:
        print("Copied spreadsheet metadata to clipboard.")
    if marked_index is not None:
        print(f"Marked prompt {marked_index + 1} complete.")
    if args.reset_progress:
        print("Progress reset.")
    for message in checklist_messages:
        print(message)
    if args.validate_prompt35:
        render_prompt35_validation(state, timestamp=render_timestamp)
        print()

    if args.list_prompts:
        render_prompt_list(state, timestamp=render_timestamp)
    else:
        render_current(
            state,
            state_path,
            timestamp=render_timestamp,
            show_prompt35_validation=not args.validate_prompt35,
        )
        if args.show_checklist or all_prompts_completed(state):
            print()
            render_completion_checklist(state)
    if archive_report is not None and (
        args.show_archive_guidance
        or args.validate_archive
        or args.transcript_path is not None
        or args.topic_directory is not None
    ):
        print()
        for line in format_archive_report(archive_report):
            print(line)
    if spreadsheet_metadata is not None and args.show_spreadsheet_metadata:
        print()
        for line in format_spreadsheet_metadata(spreadsheet_metadata):
            print(line)
    if verifier_result is not None:
        print()
        for line in format_verifier_result(verifier_result):
            print(line)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
