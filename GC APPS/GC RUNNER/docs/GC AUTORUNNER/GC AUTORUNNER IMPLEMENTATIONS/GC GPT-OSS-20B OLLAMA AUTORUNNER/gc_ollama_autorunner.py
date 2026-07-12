#!/usr/bin/env python3
"""Command-line entry point for the Grand Chronology Ollama Autorunner.

Implemented scope:
- Phase 1: non-destructive local Ollama runtime probe.
- Phase 2: deterministic canonical prompt generation for prompts 1-34.
- Phase 3: staged draft transcript generation for prompts 1-34.
- Phase 4: automatic Prompt #35 submission for staged 35x35 drafts.
- Phase 5: standalone transcript-contract and archive-boundary checks.
- Phase 6: guarded Markdown archive-candidate export outside GC TEXT FILES.
- Phase 7: local runtime stability hardening.
- Phase 8: reasoning-effort control and default thought preservation.

This entry point does not update spreadsheets or the SQLite index.
"""

from __future__ import annotations

import argparse
import sys

from gc_ollama_autorunner_core import (
    DEFAULT_CHAT_TIMEOUT_SECONDS,
    DEFAULT_EMPTY_RESPONSE_RETRIES,
    DEFAULT_INCOMPLETE_DRAFT_INTERRUPTION_NOTE,
    DEFAULT_MODEL,
    DEFAULT_OLLAMA_API_ENDPOINT,
    DEFAULT_OUTPUT_DIR,
    DEFAULT_PHASE3_RESOURCE_PROFILE,
    DEFAULT_PILOT_PROMPT_COUNT,
    DEFAULT_PROMPT35_USER_NAME,
    DEFAULT_REASONING_EFFORT,
    RESOURCE_PROFILES,
    SUPPORTED_REASONING_EFFORTS,
    OllamaChatError,
    PromptGenerationError,
    export_completed_transcript,
    export_finalized_incomplete_draft,
    finalize_incomplete_draft,
    format_ollama_options,
    format_prompt_sequence,
    format_runtime_probe_report,
    generate_prompt_sequence,
    probe_ollama_runtime,
    resume_phase3_draft,
    run_phase3_draft,
    submit_prompt35,
    validate_generated_prompt_sequence,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Grand Chronology Ollama Autorunner Phase 1/2/3/4/5/6/7/8 utility."
    )
    subparsers = parser.add_subparsers(dest="command")

    probe_parser = subparsers.add_parser(
        "probe",
        help="probe local Ollama and gpt-oss:20b without sending prompts",
    )
    probe_parser.add_argument(
        "--endpoint",
        default=DEFAULT_OLLAMA_API_ENDPOINT,
        help=f"Ollama native API endpoint or host root; default: {DEFAULT_OLLAMA_API_ENDPOINT}",
    )
    probe_parser.add_argument(
        "--timeout",
        type=float,
        default=3.0,
        help="runtime probe timeout in seconds; default: 3.0",
    )

    prompts_parser = subparsers.add_parser(
        "prompts",
        help="generate and validate canonical prompts 1-34 for a topic",
    )
    prompts_parser.add_argument("--topic", required=True, help="Grand Chronology topic")
    prompts_parser.add_argument(
        "--no-print-prompts",
        action="store_true",
        help="print only validation status and fingerprint",
    )

    draft_parser = subparsers.add_parser(
        "draft-34",
        help="run prompts 1-34 through local Ollama and write a staged draft",
    )
    draft_parser.add_argument("--topic", required=True, help="Grand Chronology topic")
    draft_parser.add_argument(
        "--endpoint",
        default=DEFAULT_OLLAMA_API_ENDPOINT,
        help=f"Ollama native API endpoint or host root; default: {DEFAULT_OLLAMA_API_ENDPOINT}",
    )
    draft_parser.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_CHAT_TIMEOUT_SECONDS,
        help=f"per-request chat timeout in seconds; default: {DEFAULT_CHAT_TIMEOUT_SECONDS:.0f}",
    )
    draft_parser.add_argument(
        "--output-dir",
        default=str(DEFAULT_OUTPUT_DIR),
        help=f"staged draft output directory; default: {DEFAULT_OUTPUT_DIR}",
    )
    draft_parser.add_argument(
        "--empty-response-retries",
        type=int,
        default=DEFAULT_EMPTY_RESPONSE_RETRIES,
        help=f"retry count for empty assistant responses; default: {DEFAULT_EMPTY_RESPONSE_RETRIES}",
    )
    draft_parser.add_argument(
        "--profile",
        choices=sorted(RESOURCE_PROFILES),
        default=DEFAULT_PHASE3_RESOURCE_PROFILE,
        help=f"local resource profile; default: {DEFAULT_PHASE3_RESOURCE_PROFILE}",
    )
    draft_parser.add_argument(
        "--num-ctx",
        type=int,
        default=None,
        help="override the selected profile's Ollama context-window option",
    )
    draft_parser.add_argument(
        "--num-predict",
        type=int,
        default=None,
        help="override the selected profile's Ollama output-token option",
    )
    draft_parser.add_argument(
        "--reasoning-effort",
        choices=SUPPORTED_REASONING_EFFORTS,
        default=DEFAULT_REASONING_EFFORT,
        help=f"gpt-oss reasoning effort sent as Ollama think level; default: {DEFAULT_REASONING_EFFORT}",
    )
    draft_parser.add_argument(
        "--stop-after-prompt",
        type=int,
        default=None,
        help=(
            "pause Phase 3 after this prompt number; use "
            f"{DEFAULT_PILOT_PROMPT_COUNT} for the standard controlled pilot"
        ),
    )
    draft_parser.add_argument(
        "--cooldown-seconds",
        type=float,
        default=0.0,
        help="seconds to wait between successful prompt captures; default: 0",
    )
    draft_parser.add_argument(
        "--user-name",
        default=DEFAULT_PROMPT35_USER_NAME,
        help=f"USER metadata value for automatic final metadata prompts; default: {DEFAULT_PROMPT35_USER_NAME}",
    )
    draft_parser.add_argument(
        "--profile-history-note",
        default=None,
        help="single-line resource-profile note for automatic pilot finalization",
    )
    draft_parser.add_argument(
        "--interruption-note",
        default=None,
        help="single-line interruption note for automatic pilot finalization",
    )
    draft_parser.add_argument(
        "--final-metadata-note",
        default=None,
        help="optional single-line note for automatic pilot finalization metadata",
    )
    draft_parser.add_argument(
        "--allow-host-risk",
        action="store_true",
        help="allow higher-risk resource profiles on 16 GB-class hosts",
    )
    draft_parser.add_argument(
        "--disable-host-safety-monitor",
        action="store_true",
        help="disable preflight and between-prompt host memory checks",
    )
    draft_parser.add_argument(
        "--no-model-unload",
        action="store_true",
        help="do not request model unload after the run",
    )

    resume_parser = subparsers.add_parser(
        "resume-34",
        help="resume a structured Phase 3 run from state.json",
    )
    resume_parser.add_argument("--state", required=True, help="path to a Phase 3 state.json file")
    resume_parser.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_CHAT_TIMEOUT_SECONDS,
        help=f"per-request chat timeout in seconds; default: {DEFAULT_CHAT_TIMEOUT_SECONDS:.0f}",
    )
    resume_parser.add_argument(
        "--empty-response-retries",
        type=int,
        default=DEFAULT_EMPTY_RESPONSE_RETRIES,
        help=f"retry count for empty assistant responses; default: {DEFAULT_EMPTY_RESPONSE_RETRIES}",
    )
    resume_parser.add_argument(
        "--profile",
        choices=sorted(RESOURCE_PROFILES),
        default=None,
        help="local resource profile override; default: use settings recorded in state.json",
    )
    resume_parser.add_argument(
        "--num-ctx",
        type=int,
        default=None,
        help="override the selected or recorded Ollama context-window option",
    )
    resume_parser.add_argument(
        "--num-predict",
        type=int,
        default=None,
        help="override the selected or recorded Ollama output-token option",
    )
    resume_parser.add_argument(
        "--reasoning-effort",
        choices=SUPPORTED_REASONING_EFFORTS,
        default=None,
        help="gpt-oss reasoning effort override; default: use setting recorded in state.json",
    )
    resume_parser.add_argument(
        "--stop-after-prompt",
        type=int,
        default=None,
        help="pause the resumed run after this prompt number",
    )
    resume_parser.add_argument(
        "--cooldown-seconds",
        type=float,
        default=0.0,
        help="seconds to wait between successful prompt captures; default: 0",
    )
    resume_parser.add_argument(
        "--user-name",
        default=DEFAULT_PROMPT35_USER_NAME,
        help=f"USER metadata value for automatic final metadata prompts; default: {DEFAULT_PROMPT35_USER_NAME}",
    )
    resume_parser.add_argument(
        "--profile-history-note",
        default=None,
        help="single-line resource-profile note for automatic pilot finalization",
    )
    resume_parser.add_argument(
        "--interruption-note",
        default=None,
        help="single-line interruption note for automatic pilot finalization",
    )
    resume_parser.add_argument(
        "--final-metadata-note",
        default=None,
        help="optional single-line note for automatic pilot finalization metadata",
    )
    resume_parser.add_argument(
        "--allow-host-risk",
        action="store_true",
        help="allow higher-risk resource profiles on 16 GB-class hosts",
    )
    resume_parser.add_argument(
        "--disable-host-safety-monitor",
        action="store_true",
        help="disable preflight and between-prompt host memory checks",
    )
    resume_parser.add_argument(
        "--no-model-unload",
        action="store_true",
        help="do not request model unload after the run",
    )

    prompt35_parser = subparsers.add_parser(
        "prompt-35",
        help="submit Prompt #35 for a completed structured run",
    )
    prompt35_parser.add_argument("--state", required=True, help="path to a completed Phase 3 state.json file")
    prompt35_parser.add_argument(
        "--user-name",
        default="John Blattner",
        help="USER metadata value for Prompt #35; default: John Blattner",
    )
    prompt35_parser.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_CHAT_TIMEOUT_SECONDS,
        help=f"per-request chat timeout in seconds; default: {DEFAULT_CHAT_TIMEOUT_SECONDS:.0f}",
    )
    prompt35_parser.add_argument(
        "--empty-response-retries",
        type=int,
        default=DEFAULT_EMPTY_RESPONSE_RETRIES,
        help=f"retry count for empty assistant responses; default: {DEFAULT_EMPTY_RESPONSE_RETRIES}",
    )
    prompt35_parser.add_argument(
        "--profile",
        choices=sorted(RESOURCE_PROFILES),
        default=None,
        help="local resource profile override; default: use settings recorded in state.json",
    )
    prompt35_parser.add_argument(
        "--num-ctx",
        type=int,
        default=None,
        help="override the selected or recorded Ollama context-window option for Prompt #35",
    )
    prompt35_parser.add_argument(
        "--num-predict",
        type=int,
        default=None,
        help="override the selected or recorded Ollama output-token option for Prompt #35",
    )
    prompt35_parser.add_argument(
        "--reasoning-effort",
        choices=SUPPORTED_REASONING_EFFORTS,
        default=None,
        help="gpt-oss reasoning effort override for Prompt #35; default: use setting recorded in state.json",
    )
    prompt35_parser.add_argument(
        "--allow-host-risk",
        action="store_true",
        help="allow higher-risk resource profiles on 16 GB-class hosts",
    )
    prompt35_parser.add_argument(
        "--disable-host-safety-monitor",
        action="store_true",
        help="disable preflight host memory checks",
    )
    prompt35_parser.add_argument(
        "--no-model-unload",
        action="store_true",
        help="do not request model unload after Prompt #35 submission",
    )
    export_parser = subparsers.add_parser(
        "export",
        help="write a move-ready Markdown archive candidate outside GC TEXT FILES",
    )
    export_parser.add_argument("--state", required=True, help="path to a completed Phase 4 state.json file")
    export_parser.add_argument(
        "--confirm-export",
        action="store_true",
        help="write the Markdown archive candidate after review",
    )

    export_draft_parser = subparsers.add_parser(
        "export-draft",
        help="write a move-ready incomplete-draft Markdown candidate outside GC TEXT FILES",
    )
    export_draft_parser.add_argument(
        "--state",
        required=True,
        help="path to an incomplete Phase 3 state.json with a finalized draft artifact",
    )
    export_draft_parser.add_argument(
        "--confirm-export",
        action="store_true",
        help="write the incomplete-draft Markdown archive candidate after review",
    )

    finalize_parser = subparsers.add_parser(
        "finalize-draft",
        help="write a run-local finalized Markdown artifact for an incomplete staged draft",
    )
    finalize_parser.add_argument("--state", required=True, help="path to an incomplete Phase 3 state.json file")
    finalize_parser.add_argument(
        "--user-name",
        default="John Blattner",
        help="USER metadata value for the final draft metadata prompt; default: John Blattner",
    )
    finalize_parser.add_argument(
        "--profile-history-note",
        default=None,
        help="single-line note describing known resource-profile history for the incomplete run",
    )
    finalize_parser.add_argument(
        "--interruption-note",
        default=None,
        help="single-line note explaining why the incomplete run was stopped",
    )
    finalize_parser.add_argument(
        "--final-metadata-note",
        default=None,
        help="optional single-line note to include in the final draft metadata prompt",
    )
    finalize_parser.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_CHAT_TIMEOUT_SECONDS,
        help=f"per-request chat timeout in seconds; default: {DEFAULT_CHAT_TIMEOUT_SECONDS:.0f}",
    )
    finalize_parser.add_argument(
        "--empty-response-retries",
        type=int,
        default=DEFAULT_EMPTY_RESPONSE_RETRIES,
        help=f"retry count for an empty final summary response; default: {DEFAULT_EMPTY_RESPONSE_RETRIES}",
    )
    finalize_parser.add_argument(
        "--profile",
        choices=sorted(RESOURCE_PROFILES),
        default=None,
        help="local resource profile override for the final summary call; default: use settings recorded in state.json",
    )
    finalize_parser.add_argument(
        "--num-ctx",
        type=int,
        default=None,
        help="override the selected or recorded Ollama context-window option for the final summary call",
    )
    finalize_parser.add_argument(
        "--num-predict",
        type=int,
        default=None,
        help="override the selected or recorded Ollama output-token option for the final summary call",
    )
    finalize_parser.add_argument(
        "--reasoning-effort",
        choices=SUPPORTED_REASONING_EFFORTS,
        default=None,
        help="gpt-oss reasoning effort override for the final summary call; default: use setting recorded in state.json",
    )
    finalize_parser.add_argument(
        "--force",
        action="store_true",
        help="overwrite an existing run-local finalized draft and report",
    )
    finalize_parser.add_argument(
        "--no-print-prompt",
        action="store_true",
        help="do not print the final draft metadata prompt",
    )
    finalize_parser.add_argument(
        "--allow-host-risk",
        action="store_true",
        help="allow higher-risk resource profiles on 16 GB-class hosts",
    )
    finalize_parser.add_argument(
        "--disable-host-safety-monitor",
        action="store_true",
        help="disable preflight host memory checks for the final summary call",
    )
    finalize_parser.add_argument(
        "--no-model-unload",
        action="store_true",
        help="do not request model unload after finalization",
    )

    parser.set_defaults(command="probe")
    return parser


def run_probe(args: argparse.Namespace) -> int:
    result = probe_ollama_runtime(
        model=DEFAULT_MODEL,
        endpoint=args.endpoint,
        timeout=args.timeout,
    )
    print(format_runtime_probe_report(result))
    return 0 if result.ready else 1


def run_prompts(args: argparse.Namespace) -> int:
    try:
        prompts = generate_prompt_sequence(args.topic)
    except PromptGenerationError as exc:
        print(f"Prompt generation failed: {exc}", file=sys.stderr)
        return 2

    validation = validate_generated_prompt_sequence(prompts, args.topic)
    print("Grand Chronology canonical prompt generation")
    print(f"topic: {args.topic.strip()}")
    print(f"prompts generated: {validation.prompt_count}")
    print(f"sequence valid: {'yes' if validation.valid else 'no'}")
    print(f"prompt fingerprint: {validation.fingerprint}")
    print("Grand Chronology prompts sent: no")
    print("transcripts generated: no")

    if validation.errors:
        print("errors:")
        for error in validation.errors:
            print(f"- {error}")

    if not args.no_print_prompts:
        print()
        print(format_prompt_sequence(prompts))

    return 0 if validation.valid else 1


def _print_phase4_submission_result(result) -> None:
    print("Grand Chronology Ollama Autorunner automatic Prompt #35 submission complete")
    print(f"topic: {result.topic}")
    print(f"model: {result.model}")
    print(f"runtime endpoint: {result.api_endpoint}")
    print(f"context policy: {result.context_policy}")
    print(f"resource profile: {result.resource_profile}")
    print(f"Ollama options: {format_ollama_options(result.ollama_options)}")
    print(f"reasoning effort: {result.reasoning_effort}")
    print(f"prompts submitted/captured total: {result.prompt_count}")
    print(f"assistant responses captured total: {result.assistant_response_count}")
    print(f"Prompt #35 fingerprint: {result.prompt_35_fingerprint}")
    print(f"Prompt #35 candidate: {result.prompt_35_path}")
    print(f"transcript draft: {result.transcript_path}")
    print(f"state file: {result.state_path}")
    print("Prompt #35 submitted: yes")
    print("GC TEXT FILES writes: no")


def _print_auto_finalization_result(result) -> None:
    print("Grand Chronology Ollama Autorunner automatic pilot finalization complete")
    print(f"topic: {result.topic}")
    print(f"completed canonical prompts: 1-{result.completed_prompt_count}")
    print(f"source draft: {result.source_transcript_path}")
    print(f"finalized Markdown draft: {result.finalized_transcript_path}")
    print(f"finalization report: {result.finalization_report_path}")
    print(f"finalization model call: {'yes' if result.finalization_model_call else 'no'}")
    print(f"final summary source: {result.finalization_summary_source}")
    print(f"final summary thoughts captured: {len(result.final_summary_thoughts)}")
    print("Prompt #35 submitted: no")
    print("GC TEXT FILES writes: no")


def _run_phase3_automatic_followups(args: argparse.Namespace, result, progress) -> int:
    if result.status == "completed":
        try:
            phase4_result = submit_prompt35(
                state_path=result.state_path,
                user_name=args.user_name,
                timeout=args.timeout,
                empty_response_retries=args.empty_response_retries,
                resource_profile=args.profile,
                num_ctx=args.num_ctx,
                num_predict=args.num_predict,
                reasoning_effort=args.reasoning_effort,
                allow_host_risk=args.allow_host_risk,
                host_safety_monitor_enabled=not args.disable_host_safety_monitor,
                unload_model_after_run=not args.no_model_unload,
                progress_callback=progress,
            )
        except (PromptGenerationError, OllamaChatError, ValueError) as exc:
            print(f"Automatic Prompt #35 submission failed: {exc}", file=sys.stderr)
            return 1
        _print_phase4_submission_result(phase4_result)
        return 0

    if result.status == "paused":
        profile_history_note = (
            args.profile_history_note
            if args.profile_history_note is not None
            else f"{result.resource_profile} for prompts 1-{result.prompt_count}"
        )
        interruption_note = (
            args.interruption_note
            if args.interruption_note is not None
            else f"The run was stopped after a controlled {result.prompt_count}-prompt pilot."
        )
        try:
            finalization_result = finalize_incomplete_draft(
                state_path=result.state_path,
                user_name=args.user_name,
                profile_history_note=profile_history_note,
                interruption_note=interruption_note,
                final_metadata_note=args.final_metadata_note,
                timeout=args.timeout,
                empty_response_retries=args.empty_response_retries,
                resource_profile=args.profile,
                num_ctx=args.num_ctx,
                num_predict=args.num_predict,
                reasoning_effort=args.reasoning_effort,
                allow_host_risk=args.allow_host_risk,
                host_safety_monitor_enabled=not args.disable_host_safety_monitor,
                unload_model_after_run=not args.no_model_unload,
                progress_callback=progress,
            )
        except (OllamaChatError, ValueError) as exc:
            print(f"Automatic pilot finalization failed: {exc}", file=sys.stderr)
            return 1
        _print_auto_finalization_result(finalization_result)
        return 0

    return 0


def run_draft_34(args: argparse.Namespace) -> int:
    def progress(message: str) -> None:
        print(message, flush=True)

    try:
        result = run_phase3_draft(
            topic=args.topic,
            output_dir=args.output_dir,
            endpoint=args.endpoint,
            timeout=args.timeout,
            empty_response_retries=args.empty_response_retries,
            resource_profile=args.profile,
            num_ctx=args.num_ctx,
            num_predict=args.num_predict,
            reasoning_effort=args.reasoning_effort,
            stop_after_prompt=args.stop_after_prompt,
            cooldown_seconds=args.cooldown_seconds,
            allow_host_risk=args.allow_host_risk,
            host_safety_monitor_enabled=not args.disable_host_safety_monitor,
            unload_model_after_run=not args.no_model_unload,
            progress_callback=progress,
        )
    except (PromptGenerationError, OllamaChatError, ValueError) as exc:
        print(f"Phase 3 draft generation failed: {exc}", file=sys.stderr)
        return 1

    status_word = "complete" if result.status == "completed" else result.status
    print(f"Grand Chronology Ollama Autorunner Phase 3 draft {status_word}")
    print(f"topic: {result.topic}")
    print(f"model: {result.model}")
    print(f"runtime endpoint: {result.api_endpoint}")
    print(f"context policy: {result.context_policy}")
    print(f"status: {result.status}")
    print(f"resource profile: {result.resource_profile}")
    print(f"Ollama options: {format_ollama_options(result.ollama_options)}")
    print(f"reasoning effort: {result.reasoning_effort}")
    print(f"host safety monitor: {'disabled' if args.disable_host_safety_monitor else 'enabled'}")
    print(f"host risk override: {'yes' if args.allow_host_risk else 'no'}")
    print(f"model unload requested after run: {'no' if args.no_model_unload else 'yes'}")
    print(f"prompts submitted: {result.prompt_count}")
    print(f"assistant responses captured: {len(result.exchanges)}")
    print(f"prompt fingerprint: {result.prompt_fingerprint}")
    print(f"run directory: {result.run_dir}")
    print(f"transcript draft: {result.transcript_path}")
    print(f"metadata sidecar: {result.metadata_path}")
    print(f"state file: {result.state_path}")
    print("Prompt #35 submitted: no")
    print("GC TEXT FILES writes: no")
    return _run_phase3_automatic_followups(args, result, progress)


def run_resume_34(args: argparse.Namespace) -> int:
    def progress(message: str) -> None:
        print(message, flush=True)

    try:
        result = resume_phase3_draft(
            state_path=args.state,
            timeout=args.timeout,
            empty_response_retries=args.empty_response_retries,
            resource_profile=args.profile,
            num_ctx=args.num_ctx,
            num_predict=args.num_predict,
            reasoning_effort=args.reasoning_effort,
            stop_after_prompt=args.stop_after_prompt,
            cooldown_seconds=args.cooldown_seconds,
            allow_host_risk=args.allow_host_risk,
            host_safety_monitor_enabled=not args.disable_host_safety_monitor,
            unload_model_after_run=not args.no_model_unload,
            progress_callback=progress,
        )
    except (PromptGenerationError, OllamaChatError, ValueError) as exc:
        print(f"Phase 3 resume failed: {exc}", file=sys.stderr)
        return 1

    status_word = "complete" if result.status == "completed" else result.status
    print(f"Grand Chronology Ollama Autorunner Phase 3 resume {status_word}")
    print(f"topic: {result.topic}")
    print(f"model: {result.model}")
    print(f"runtime endpoint: {result.api_endpoint}")
    print(f"context policy: {result.context_policy}")
    print(f"status: {result.status}")
    print(f"resource profile: {result.resource_profile}")
    print(f"Ollama options: {format_ollama_options(result.ollama_options)}")
    print(f"reasoning effort: {result.reasoning_effort}")
    print(f"host safety monitor: {'disabled' if args.disable_host_safety_monitor else 'enabled'}")
    print(f"host risk override: {'yes' if args.allow_host_risk else 'no'}")
    print(f"model unload requested after run: {'no' if args.no_model_unload else 'yes'}")
    print(f"prompts submitted/captured total: {result.prompt_count}")
    print(f"assistant responses captured total: {len(result.exchanges)}")
    print(f"prompt fingerprint: {result.prompt_fingerprint}")
    print(f"run directory: {result.run_dir}")
    print(f"transcript draft: {result.transcript_path}")
    print(f"metadata sidecar: {result.metadata_path}")
    print(f"state file: {result.state_path}")
    print("Prompt #35 submitted: no")
    print("GC TEXT FILES writes: no")
    return _run_phase3_automatic_followups(args, result, progress)


def run_prompt_35(args: argparse.Namespace) -> int:
    def progress(message: str) -> None:
        print(message, flush=True)

    try:
        result = submit_prompt35(
            state_path=args.state,
            user_name=args.user_name,
            timeout=args.timeout,
            empty_response_retries=args.empty_response_retries,
            resource_profile=args.profile,
            num_ctx=args.num_ctx,
            num_predict=args.num_predict,
            reasoning_effort=args.reasoning_effort,
            allow_host_risk=args.allow_host_risk,
            host_safety_monitor_enabled=not args.disable_host_safety_monitor,
            unload_model_after_run=not args.no_model_unload,
            progress_callback=progress,
        )
    except (PromptGenerationError, OllamaChatError, ValueError) as exc:
        print(f"Prompt #35 submission failed: {exc}", file=sys.stderr)
        return 1

    print("Grand Chronology Ollama Autorunner Phase 4 complete")
    print(f"topic: {result.topic}")
    print(f"model: {result.model}")
    print(f"runtime endpoint: {result.api_endpoint}")
    print(f"context policy: {result.context_policy}")
    print(f"resource profile: {result.resource_profile}")
    print(f"Ollama options: {format_ollama_options(result.ollama_options)}")
    print(f"reasoning effort: {result.reasoning_effort}")
    print(f"host safety monitor: {'disabled' if args.disable_host_safety_monitor else 'enabled'}")
    print(f"host risk override: {'yes' if args.allow_host_risk else 'no'}")
    print(f"model unload requested after run: {'no' if args.no_model_unload else 'yes'}")
    print(f"prompts submitted/captured total: {result.prompt_count}")
    print(f"assistant responses captured total: {result.assistant_response_count}")
    print(f"Prompt #35 fingerprint: {result.prompt_35_fingerprint}")
    print(f"Prompt #35 candidate: {result.prompt_35_path}")
    print(f"run directory: {result.run_dir}")
    print(f"transcript draft: {result.transcript_path}")
    print(f"metadata sidecar: {result.metadata_path}")
    print(f"state file: {result.state_path}")
    print("Prompt #35 submitted: yes")
    print("GC TEXT FILES writes: no")
    return 0


def run_export(args: argparse.Namespace) -> int:
    try:
        result = export_completed_transcript(
            state_path=args.state,
            confirm_export=args.confirm_export,
        )
    except ValueError as exc:
        print(f"Phase 6 export failed: {exc}", file=sys.stderr)
        return 1

    print("Grand Chronology Ollama Autorunner Phase 6 export")
    print(f"source transcript: {result.source_transcript_path}")
    print(f"archive candidate: {result.archive_candidate_path}")
    print(f"source sha256: {result.source_sha256}")
    if result.archive_candidate_sha256:
        print(f"archive candidate sha256: {result.archive_candidate_sha256}")
    print(f"archive candidate prepared: {'yes' if result.candidate_prepared else 'no'}")
    print(f"GC TEXT FILES write: {'yes' if result.gc_text_files_write else 'no'}")
    print("manual archive placement required: yes")
    print("final archive category: manual decision")
    print("sidecars copied: no")
    print("spreadsheet updated: no")
    print("SQLite index updated: no")
    if result.export_report_path:
        print(f"export report: {result.export_report_path}")
    if not result.candidate_prepared:
        print("Preview only. Rerun with --confirm-export to write the archive candidate.")
    return 0


def run_export_draft(args: argparse.Namespace) -> int:
    try:
        result = export_finalized_incomplete_draft(
            state_path=args.state,
            confirm_export=args.confirm_export,
        )
    except ValueError as exc:
        print(f"Incomplete draft export failed: {exc}", file=sys.stderr)
        return 1

    print("Grand Chronology Ollama Autorunner incomplete draft export")
    print(f"source finalized draft: {result.source_transcript_path}")
    print(f"archive candidate: {result.archive_candidate_path}")
    print(f"source sha256: {result.source_sha256}")
    if result.archive_candidate_sha256:
        print(f"archive candidate sha256: {result.archive_candidate_sha256}")
    print(f"archive candidate prepared: {'yes' if result.candidate_prepared else 'no'}")
    print(f"GC TEXT FILES write: {'yes' if result.gc_text_files_write else 'no'}")
    print("manual archive placement required: yes")
    print("intended manual archive category: GC DRAFTS")
    print("sidecars copied: no")
    print("spreadsheet updated: no")
    print("SQLite index updated: no")
    if result.export_report_path:
        print(f"export report: {result.export_report_path}")
    if not result.candidate_prepared:
        print("Preview only. Rerun with --confirm-export to write the incomplete-draft archive candidate.")
    return 0


def run_finalize_draft(args: argparse.Namespace) -> int:
    def progress(message: str) -> None:
        print(message, flush=True)

    try:
        result = finalize_incomplete_draft(
            state_path=args.state,
            user_name=args.user_name,
            profile_history_note=(
                args.profile_history_note
                if args.profile_history_note is not None
                else "Not fully reconstructed from state; the final active resource profile and options are recorded below."
            ),
            interruption_note=(
                args.interruption_note
                if args.interruption_note is not None
                else DEFAULT_INCOMPLETE_DRAFT_INTERRUPTION_NOTE
            ),
            final_metadata_note=args.final_metadata_note,
            timeout=args.timeout,
            empty_response_retries=args.empty_response_retries,
            resource_profile=args.profile,
            num_ctx=args.num_ctx,
            num_predict=args.num_predict,
            reasoning_effort=args.reasoning_effort,
            allow_host_risk=args.allow_host_risk,
            host_safety_monitor_enabled=not args.disable_host_safety_monitor,
            unload_model_after_run=not args.no_model_unload,
            progress_callback=progress,
            force=args.force,
        )
    except (OllamaChatError, ValueError) as exc:
        print(f"Incomplete draft finalization failed: {exc}", file=sys.stderr)
        return 1

    print("Grand Chronology Ollama Autorunner incomplete draft finalization")
    print(f"topic: {result.topic}")
    print(f"completed canonical prompts: 1-{result.completed_prompt_count}")
    print(f"next canonical prompt: {result.next_prompt}")
    print(f"source draft: {result.source_transcript_path}")
    print(f"finalized Markdown draft: {result.finalized_transcript_path}")
    print(f"finalization report: {result.finalization_report_path}")
    print(f"finalized timestamp UTC: {result.timestamp_utc}")
    print(f"final prompt fingerprint: {result.final_prompt_fingerprint}")
    print(f"final summary fingerprint: {result.final_summary_fingerprint}")
    print(f"source sha256: {result.source_sha256}")
    print(f"finalized sha256: {result.finalized_sha256}")
    print("Prompt #35 submitted: no")
    print(f"finalization model call: {'yes' if result.finalization_model_call else 'no'}")
    print(f"final summary source: {result.finalization_summary_source}")
    print(f"final summary thoughts captured: {len(result.final_summary_thoughts)}")
    print(f"host safety monitor: {'disabled' if args.disable_host_safety_monitor else 'enabled'}")
    print(f"host risk override: {'yes' if args.allow_host_risk else 'no'}")
    print(f"model unload requested after run: {'no' if args.no_model_unload else 'yes'}")
    print("GC TEXT FILES writes: no")
    if not args.no_print_prompt:
        print()
        print(result.final_prompt.rstrip())
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "probe":
        return run_probe(args)
    if args.command == "prompts":
        return run_prompts(args)
    if args.command == "draft-34":
        return run_draft_34(args)
    if args.command == "resume-34":
        return run_resume_34(args)
    if args.command == "prompt-35":
        return run_prompt_35(args)
    if args.command == "export":
        return run_export(args)
    if args.command == "export-draft":
        return run_export_draft(args)
    if args.command == "finalize-draft":
        return run_finalize_draft(args)
    parser.error(f"unknown command: {args.command}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
