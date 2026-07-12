#!/usr/bin/env python3
"""Tests for the Grand Chronology Ollama Autorunner Phase 1/2/3/4/5/6/7/8 implementation."""

from __future__ import annotations

import io
import json
import tempfile
import unittest
import urllib.error
from contextlib import redirect_stdout
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import gc_ollama_autorunner as cli
from gc_ollama_autorunner_core import (
    CANONICAL_PROMPT_TEMPLATES,
    ChatExchange,
    DEFAULT_MODEL,
    DEFAULT_OLLAMA_API_ENDPOINT,
    DEFAULT_PHASE3_NUM_CTX,
    DEFAULT_PHASE3_NUM_PREDICT,
    DEFAULT_PHASE3_RESOURCE_PROFILE,
    DEFAULT_PILOT_PROMPT_COUNT,
    DEFAULT_REASONING_EFFORT,
    HOST_SAFETY_SAMPLES_FILENAME,
    HostResourceSnapshot,
    HostSafetyError,
    OllamaChatError,
    OllamaChatResponse,
    PHASE3_PROMPT_COUNT,
    PROMPT35_INDEX,
    RESOURCE_PROFILES,
    SUPPORTED_REASONING_EFFORTS,
    RUNS_SUBDIR,
    archive_filename_from_timestamp,
    build_prompt35_candidate,
    build_markdown_transcript,
    call_ollama_chat,
    call_ollama_chat_response,
    draft_archive_filename_from_timestamp,
    export_completed_transcript,
    export_finalized_incomplete_draft,
    finalize_incomplete_draft,
    evaluate_host_safety,
    generation_setting_warnings,
    get_resource_profile,
    normalize_reasoning_effort,
    PromptGenerationError,
    generate_prompt_sequence,
    normalize_ollama_api_endpoint,
    ollama_chat_url,
    phase3_output_paths,
    probe_ollama_runtime,
    resume_phase3_draft,
    resolve_ollama_generation_settings,
    run_ollama_prompt_sequence,
    run_phase3_draft,
    submit_prompt35,
    substitute_topic,
    thought_block_count,
    unload_ollama_model,
    validate_generated_prompt_sequence,
    write_staged_transcript_draft,
)


class FakeResponse:
    def __init__(self, payload: object, status: int = 200) -> None:
        self.payload = payload
        self.status = status

    def __enter__(self) -> "FakeResponse":
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        return None

    def read(self) -> bytes:
        return json.dumps(self.payload).encode("utf-8")


def safe_host_sampler():
    sample_count = 0

    def sampler() -> HostResourceSnapshot:
        nonlocal sample_count
        sample_count += 1
        return HostResourceSnapshot(
            total_memory_bytes=16 * 1024 * 1024 * 1024,
            page_size_bytes=16384,
            free_memory_percent=80.0,
            pages_throttled=0,
            pages_occupied_by_compressor=1024,
            swapouts=0,
            llama_server_rss_bytes=sample_count * 1024 * 1024,
        )

    return sampler


def successful_unload_command(command, **kwargs):
    return SimpleNamespace(returncode=0, stdout="stopped\n", stderr="")


class PromptGenerationTests(unittest.TestCase):
    def test_generates_exactly_thirty_four_prompts(self) -> None:
        prompts = generate_prompt_sequence("the Big Bang")

        self.assertEqual(34, len(prompts))
        self.assertEqual("What is the Big Bang?", prompts[0])
        self.assertEqual(
            "Could you please provide a detailed alphanumeric outline of the topics of this conversation?",
            prompts[-1],
        )

    def test_canonical_prompt_templates_match_required_structure(self) -> None:
        self.assertEqual(34, len(CANONICAL_PROMPT_TEMPLATES))
        self.assertEqual("What is x?", CANONICAL_PROMPT_TEMPLATES[0])
        self.assertEqual("When was x named?", CANONICAL_PROMPT_TEMPLATES[25])
        self.assertEqual(
            "Could you please provide a timeline of the historiography of x?",
            CANONICAL_PROMPT_TEMPLATES[30],
        )

    def test_substitutes_only_standalone_lowercase_x(self) -> None:
        substituted = substitute_topic("x X x-ray prex x.", "topic")

        self.assertEqual("topic X x-ray prex topic.", substituted)

    def test_rejects_empty_or_multiline_topic(self) -> None:
        with self.assertRaises(PromptGenerationError):
            generate_prompt_sequence("   ")
        with self.assertRaises(PromptGenerationError):
            generate_prompt_sequence("Big Bang\nPlanck Epoch")

    def test_generated_sequence_validates_against_topic(self) -> None:
        prompts = generate_prompt_sequence("the Big Bang")
        validation = validate_generated_prompt_sequence(prompts, "the Big Bang")

        self.assertTrue(validation.valid)
        self.assertEqual(34, validation.prompt_count)
        self.assertEqual(64, len(validation.fingerprint))
        self.assertEqual((), validation.errors)

    def test_validation_reports_prompt_mismatch(self) -> None:
        prompts = list(generate_prompt_sequence("the Big Bang"))
        prompts[4] = "What is the altered history of the Big Bang?"
        validation = validate_generated_prompt_sequence(prompts, "the Big Bang")

        self.assertFalse(validation.valid)
        self.assertIn("Prompt 5", validation.errors[0])


class RuntimeProbeTests(unittest.TestCase):
    def test_normalizes_host_root_to_native_api_endpoint(self) -> None:
        endpoint = normalize_ollama_api_endpoint("http://localhost:11434")

        self.assertEqual(DEFAULT_OLLAMA_API_ENDPOINT, endpoint)

    def test_probe_reports_available_service_and_model(self) -> None:
        calls: list[str] = []

        def fake_urlopen(request, timeout):
            calls.append(request.full_url)
            return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})

        result = probe_ollama_runtime(
            urlopen=fake_urlopen,
            which=lambda name: "/usr/local/bin/ollama",
        )

        self.assertTrue(result.ollama_installed)
        self.assertTrue(result.service_reachable)
        self.assertTrue(result.model_available)
        self.assertTrue(result.ready)
        self.assertEqual((DEFAULT_MODEL,), result.models)
        self.assertEqual([f"{DEFAULT_OLLAMA_API_ENDPOINT}/tags"], calls)

    def test_probe_detects_installation_when_service_is_reachable_without_path_executable(self) -> None:
        def fake_urlopen(request, timeout):
            return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})

        result = probe_ollama_runtime(
            urlopen=fake_urlopen,
            which=lambda name: None,
        )

        self.assertTrue(result.ollama_installed)
        self.assertIsNone(result.ollama_executable)
        self.assertTrue(result.service_reachable)
        self.assertTrue(result.ready)

    def test_probe_reports_missing_model_without_model_call(self) -> None:
        def fake_urlopen(request, timeout):
            return FakeResponse({"models": [{"name": "llama3.1:8b"}]})

        result = probe_ollama_runtime(
            urlopen=fake_urlopen,
            which=lambda name: "/usr/local/bin/ollama",
        )

        self.assertTrue(result.service_reachable)
        self.assertFalse(result.model_available)
        self.assertFalse(result.ready)
        self.assertIn("Required local model is not available", result.errors[0])

    def test_probe_reports_unreachable_ollama(self) -> None:
        def fake_urlopen(request, timeout):
            raise urllib.error.URLError("connection refused")

        result = probe_ollama_runtime(
            urlopen=fake_urlopen,
            which=lambda name: None,
        )

        self.assertFalse(result.ollama_installed)
        self.assertFalse(result.service_reachable)
        self.assertFalse(result.model_available)
        self.assertFalse(result.ready)
        self.assertIn("not reachable", result.errors[0])

    def test_probe_rejects_nonlocal_endpoint(self) -> None:
        result = probe_ollama_runtime(
            endpoint="http://example.com:11434/api",
            urlopen=lambda request, timeout: FakeResponse({"models": [{"name": DEFAULT_MODEL}]}),
            which=lambda name: "/usr/local/bin/ollama",
        )

        self.assertFalse(result.local_endpoint)
        self.assertFalse(result.service_reachable)
        self.assertIn("must be local", result.errors[0])


class ModelUnloadTests(unittest.TestCase):
    def test_unload_uses_path_executable_first(self) -> None:
        commands: list[list[str]] = []

        def fake_run(command, **kwargs):
            commands.append(command)
            return SimpleNamespace(returncode=0, stdout="stopped\n", stderr="")

        result = unload_ollama_model(
            which=lambda name: "/usr/local/bin/ollama",
            run_command=fake_run,
            fallback_paths=(),
        )

        self.assertTrue(result.requested)
        self.assertTrue(result.succeeded)
        self.assertEqual([["/usr/local/bin/ollama", "stop", DEFAULT_MODEL]], commands)
        self.assertEqual("ollama stop (PATH)", result.method)

    def test_unload_uses_fallback_executable_when_path_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            fallback = Path(tmpdir) / "ollama"
            fallback.write_text("#!/bin/sh\n", encoding="utf-8")
            fallback.chmod(0o755)
            commands: list[list[str]] = []

            def fake_run(command, **kwargs):
                commands.append(command)
                return SimpleNamespace(returncode=0, stdout="", stderr="")

            result = unload_ollama_model(
                which=lambda name: None,
                run_command=fake_run,
                fallback_paths=(fallback,),
            )

            self.assertTrue(result.requested)
            self.assertTrue(result.succeeded)
            self.assertEqual([[str(fallback), "stop", DEFAULT_MODEL]], commands)
            self.assertEqual(f"ollama stop ({fallback})", result.method)

    def test_unload_reports_not_requested_when_no_executable_found(self) -> None:
        def unexpected_run(command, **kwargs):
            raise AssertionError("unload must not execute without an ollama binary")

        result = unload_ollama_model(
            which=lambda name: None,
            run_command=unexpected_run,
            fallback_paths=(),
        )

        self.assertFalse(result.requested)
        self.assertFalse(result.succeeded)
        self.assertIn("known fallback paths", result.detail)


class ResourceProfileTests(unittest.TestCase):
    def test_default_resource_profile_is_compact(self) -> None:
        profile = get_resource_profile(DEFAULT_PHASE3_RESOURCE_PROFILE)

        self.assertEqual("compact", profile.name)
        self.assertEqual(4096, DEFAULT_PHASE3_NUM_CTX)
        self.assertEqual(512, DEFAULT_PHASE3_NUM_PREDICT)
        self.assertEqual(DEFAULT_PHASE3_NUM_CTX, profile.num_ctx)
        self.assertEqual(DEFAULT_PHASE3_NUM_PREDICT, profile.num_predict)

    def test_new_resource_profile_standard_replaces_old_names(self) -> None:
        self.assertEqual({"compact", "light", "standard", "expanded", "stress"}, set(RESOURCE_PROFILES))
        self.assertNotIn("safe", RESOURCE_PROFILES)
        self.assertNotIn("balanced", RESOURCE_PROFILES)
        self.assertNotIn("high", RESOURCE_PROFILES)
        self.assertEqual(8192, RESOURCE_PROFILES["light"].num_ctx)
        self.assertEqual(1024, RESOURCE_PROFILES["light"].num_predict)
        self.assertEqual(16384, RESOURCE_PROFILES["standard"].num_ctx)
        self.assertEqual(2048, RESOURCE_PROFILES["standard"].num_predict)
        self.assertEqual(32768, RESOURCE_PROFILES["expanded"].num_ctx)
        self.assertEqual(3072, RESOURCE_PROFILES["expanded"].num_predict)
        self.assertEqual(65536, RESOURCE_PROFILES["stress"].num_ctx)
        self.assertEqual(4096, RESOURCE_PROFILES["stress"].num_predict)

    def test_old_resource_profile_names_are_rejected_for_new_runs(self) -> None:
        with self.assertRaises(ValueError):
            get_resource_profile("safe")

    def test_all_post_incident_profile_reasoning_combinations_are_accounted_for(self) -> None:
        host_snapshot = HostResourceSnapshot(
            total_memory_bytes=16 * 1024 * 1024 * 1024,
            page_size_bytes=16384,
            free_memory_percent=80.0,
        )

        combination_count = 0
        for profile_name in ("compact", "light", "standard", "expanded", "stress"):
            for reasoning_effort in SUPPORTED_REASONING_EFFORTS:
                with self.subTest(profile=profile_name, reasoning_effort=reasoning_effort):
                    resolved_profile, options = resolve_ollama_generation_settings(
                        resource_profile=profile_name
                    )
                    profile = RESOURCE_PROFILES[profile_name]

                    self.assertEqual(profile_name, resolved_profile)
                    self.assertEqual(profile.num_ctx, options["num_ctx"])
                    self.assertEqual(profile.num_predict, options["num_predict"])
                    self.assertEqual(reasoning_effort, normalize_reasoning_effort(reasoning_effort))

                    assessment = evaluate_host_safety(
                        snapshot=host_snapshot,
                        stage="profile matrix",
                        resource_profile=profile_name,
                        allow_host_risk=False,
                    )
                    if profile_name in {"compact", "light"}:
                        self.assertFalse(assessment.should_abort)
                    else:
                        self.assertTrue(assessment.should_abort)
                        override_assessment = evaluate_host_safety(
                            snapshot=host_snapshot,
                            stage="profile matrix",
                            resource_profile=profile_name,
                            allow_host_risk=True,
                        )
                        self.assertFalse(override_assessment.should_abort)

                combination_count += 1

        self.assertEqual(15, combination_count)

    def test_generation_setting_warnings_identify_standard_context_on_low_memory_system(self) -> None:
        warnings = generation_setting_warnings(
            resource_profile="standard",
            ollama_options={"num_ctx": 16384, "num_predict": 2048},
            total_memory_bytes=16 * 1024 * 1024 * 1024,
        )

        self.assertEqual(2, len(warnings))
        self.assertIn("num_ctx=16384", warnings[0])
        self.assertIn("compact", warnings[1])

    def test_host_safety_blocks_standard_profile_without_risk_override_on_16gb_host(self) -> None:
        assessment = evaluate_host_safety(
            snapshot=HostResourceSnapshot(
                total_memory_bytes=16 * 1024 * 1024 * 1024,
                page_size_bytes=16384,
                free_memory_percent=80.0,
            ),
            stage="preflight",
            resource_profile="standard",
            allow_host_risk=False,
        )

        self.assertTrue(assessment.should_abort)
        self.assertIn("requires an explicit host-risk override", assessment.abort_reasons[0])

    def test_host_safety_aborts_on_low_free_memory(self) -> None:
        assessment = evaluate_host_safety(
            snapshot=HostResourceSnapshot(
                total_memory_bytes=16 * 1024 * 1024 * 1024,
                page_size_bytes=16384,
                free_memory_percent=10.0,
            ),
            stage="before prompt 2",
            resource_profile="compact",
        )

        self.assertTrue(assessment.should_abort)
        self.assertIn("free memory", assessment.abort_reasons[0])


class ReasoningEffortTests(unittest.TestCase):
    def test_default_reasoning_effort_is_high_for_gpt_oss(self) -> None:
        self.assertEqual("high", DEFAULT_REASONING_EFFORT)
        self.assertEqual(("low", "medium", "high"), SUPPORTED_REASONING_EFFORTS)
        self.assertEqual("high", normalize_reasoning_effort(None))
        self.assertEqual("high", normalize_reasoning_effort("HIGH"))

    def test_rejects_unsupported_reasoning_effort(self) -> None:
        with self.assertRaises(ValueError) as ctx:
            normalize_reasoning_effort("max")

        self.assertIn("Unsupported reasoning effort", str(ctx.exception))


class Phase3ChatTests(unittest.TestCase):
    def test_call_ollama_chat_posts_native_nonstreaming_chat_payload(self) -> None:
        captured: dict[str, object] = {}

        def fake_urlopen(request, timeout):
            captured["url"] = request.full_url
            captured["payload"] = json.loads(request.data.decode("utf-8"))
            captured["timeout"] = timeout
            return FakeResponse({"message": {"role": "assistant", "content": "Answer text."}})

        response = call_ollama_chat(
            [{"role": "user", "content": "What is the Big Bang?"}],
            timeout=12.5,
            ollama_options={"num_ctx": 8192, "num_predict": 4096},
            urlopen=fake_urlopen,
        )

        self.assertEqual("Answer text.", response)
        self.assertEqual(ollama_chat_url(DEFAULT_OLLAMA_API_ENDPOINT), captured["url"])
        self.assertEqual(DEFAULT_MODEL, captured["payload"]["model"])
        self.assertFalse(captured["payload"]["stream"])
        self.assertEqual(DEFAULT_REASONING_EFFORT, captured["payload"]["think"])
        self.assertEqual({"num_ctx": 8192, "num_predict": 4096}, captured["payload"]["options"])
        self.assertEqual(12.5, captured["timeout"])

    def test_call_ollama_chat_response_captures_message_thinking(self) -> None:
        captured: dict[str, object] = {}

        def fake_urlopen(request, timeout):
            captured["payload"] = json.loads(request.data.decode("utf-8"))
            return FakeResponse(
                {
                    "message": {
                        "role": "assistant",
                        "thinking": "Assessing the chronology before answering.",
                        "content": "Answer text.",
                    }
                }
            )

        response = call_ollama_chat_response(
            [{"role": "user", "content": "What is the Big Bang?"}],
            reasoning_effort="high",
            urlopen=fake_urlopen,
        )

        self.assertEqual(OllamaChatResponse("Answer text.", ("Assessing the chronology before answering.",)), response)
        self.assertEqual("high", captured["payload"]["think"])

    def test_call_ollama_chat_rejects_unsupported_model_before_request(self) -> None:
        def fake_urlopen(request, timeout):
            raise AssertionError("unsupported model must be rejected before the request")

        with self.assertRaises(ValueError) as ctx:
            call_ollama_chat(
                [{"role": "user", "content": "What is the Big Bang?"}],
                model="llama3.1:8b",
                urlopen=fake_urlopen,
            )

        self.assertIn("supports only gpt-oss:20b", str(ctx.exception))

    def test_run_ollama_prompt_sequence_preserves_full_conversation_context(self) -> None:
        message_counts: list[int] = []
        request_messages: list[list[dict[str, str]]] = []

        def fake_urlopen(request, timeout):
            payload = json.loads(request.data.decode("utf-8"))
            messages = payload["messages"]
            message_counts.append(len(messages))
            request_messages.append(messages)
            return FakeResponse(
                {"message": {"role": "assistant", "content": f"Response {len(message_counts)}"}}
            )

        exchanges = run_ollama_prompt_sequence(
            ["Prompt one?", "Prompt two?", "Prompt three?"],
            urlopen=fake_urlopen,
        )

        self.assertEqual((1, 3, 5), tuple(message_counts))
        self.assertEqual(3, len(exchanges))
        self.assertEqual("Response 2", exchanges[1].assistant_response)
        self.assertEqual("assistant", request_messages[1][1]["role"])
        self.assertEqual("Response 1", request_messages[1][1]["content"])
        self.assertEqual(DEFAULT_REASONING_EFFORT, exchanges[0].reasoning_effort)

    def test_run_ollama_prompt_sequence_preserves_thoughts(self) -> None:
        call_count = 0

        def fake_urlopen(request, timeout):
            nonlocal call_count
            call_count += 1
            return FakeResponse(
                {
                    "message": {
                        "role": "assistant",
                        "thinking": f"Thought block {call_count}.",
                        "content": f"Response {call_count}.",
                    }
                }
            )

        exchanges = run_ollama_prompt_sequence(
            ["Prompt one?", "Prompt two?"],
            reasoning_effort="low",
            urlopen=fake_urlopen,
        )

        self.assertEqual(("Thought block 1.",), exchanges[0].thoughts)
        self.assertEqual("low", exchanges[0].reasoning_effort)
        self.assertEqual(2, thought_block_count(exchanges))

    def test_build_markdown_transcript_preserves_thought_blocks_without_changing_role_counts(self) -> None:
        markdown = build_markdown_transcript(
            "the Big Bang",
            [
                ChatExchange(
                    1,
                    "What is the Big Bang?",
                    "It is a cosmological model.",
                    thoughts=("Assessing the term.",),
                ),
                ChatExchange(2, "Could you please explain the Big Bang in depth?", "Detailed answer."),
            ],
        )

        self.assertTrue(markdown.startswith("# the Big Bang\n\n## USER\n\n"))
        self.assertEqual(2, markdown.count("## USER"))
        self.assertEqual(1, markdown.count("## Thoughts"))
        self.assertEqual(2, markdown.count("## ASSISTANT"))
        self.assertLess(markdown.index("## Thoughts"), markdown.index("## ASSISTANT"))
        self.assertNotIn("Prompt #35", markdown)

    def test_write_staged_transcript_draft_writes_metadata_sidecar(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            transcript_path, metadata_path = write_staged_transcript_draft(
                topic="the Big Bang",
                exchanges=[ChatExchange(1, "What is the Big Bang?", "Answer.")],
                output_dir=tmpdir,
                fingerprint="a" * 64,
                started_at_utc="2026-06-29T10:00:00Z",
                completed_at_utc="2026-06-29T10:01:00Z",
            )

            self.assertEqual(RUNS_SUBDIR, transcript_path.parent.parent.name)
            self.assertTrue(transcript_path.exists())
            self.assertTrue(metadata_path.exists())
            self.assertEqual("draft.md", transcript_path.name)
            self.assertEqual("metadata.json", metadata_path.name)
            self.assertIn("## USER", transcript_path.read_text(encoding="utf-8"))
            metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
            self.assertEqual("Phase 3", metadata["phase"])
            self.assertEqual(str(transcript_path), metadata["transcript_path"])
            self.assertFalse(metadata["prompt_35_included"])
            self.assertFalse(metadata["gc_text_files_write"])

    def test_phase3_output_paths_refuses_gc_text_files_output_root(self) -> None:
        project_root = Path(__file__).resolve().parents[2]
        forbidden_output = project_root / "GC TEXT FILES" / "GC GPT-OSS-20B"

        with self.assertRaises(ValueError) as ctx:
            phase3_output_paths(
                topic="the Big Bang",
                output_dir=forbidden_output,
                started_at_utc="2026-06-29T10:00:00Z",
            )

        self.assertIn("GC TEXT FILES", str(ctx.exception))

    def test_run_phase3_draft_writes_thirty_four_exchange_draft_with_mocked_ollama(self) -> None:
        chat_call_count = 0

        def fake_urlopen(request, timeout):
            nonlocal chat_call_count
            if request.full_url.endswith("/tags"):
                return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
            if request.full_url.endswith("/chat"):
                chat_call_count += 1
                payload = json.loads(request.data.decode("utf-8"))
                expected_message_count = (chat_call_count * 2) - 1
                self.assertEqual(expected_message_count, len(payload["messages"]))
                self.assertEqual(
                    {"num_ctx": DEFAULT_PHASE3_NUM_CTX, "num_predict": DEFAULT_PHASE3_NUM_PREDICT},
                    payload["options"],
                )
                self.assertEqual(DEFAULT_REASONING_EFFORT, payload["think"])
                return FakeResponse(
                    {
                        "message": {
                            "role": "assistant",
                            "thinking": f"Thoughts for response {chat_call_count}.",
                            "content": f"Assistant response {chat_call_count}.",
                        }
                    }
                )
            raise AssertionError(f"Unexpected URL: {request.full_url}")

        with tempfile.TemporaryDirectory() as tmpdir:
            result = run_phase3_draft(
                topic="the Big Bang",
                output_dir=tmpdir,
                host_safety_monitor_enabled=False,
                urlopen=fake_urlopen,
                which=lambda name: None,
            )

            self.assertEqual(PHASE3_PROMPT_COUNT, result.prompt_count)
            self.assertEqual(PHASE3_PROMPT_COUNT, len(result.exchanges))
            self.assertEqual(PHASE3_PROMPT_COUNT, chat_call_count)
            self.assertEqual(RUNS_SUBDIR, result.run_dir.parent.name)
            self.assertEqual(result.run_dir / "draft.md", result.transcript_path)
            self.assertEqual(result.run_dir / "metadata.json", result.metadata_path)
            self.assertEqual(result.run_dir / "state.json", result.state_path)
            markdown = result.transcript_path.read_text(encoding="utf-8")
            self.assertEqual(PHASE3_PROMPT_COUNT, markdown.count("## USER"))
            self.assertEqual(PHASE3_PROMPT_COUNT, markdown.count("## Thoughts"))
            self.assertEqual(PHASE3_PROMPT_COUNT, markdown.count("## ASSISTANT"))
            metadata = json.loads(result.metadata_path.read_text(encoding="utf-8"))
            self.assertEqual(PHASE3_PROMPT_COUNT, metadata["prompt_count"])
            self.assertEqual("completed", metadata["status"])
            self.assertEqual(
                {"num_ctx": DEFAULT_PHASE3_NUM_CTX, "num_predict": DEFAULT_PHASE3_NUM_PREDICT},
                metadata["ollama_options"],
            )
            self.assertEqual(DEFAULT_REASONING_EFFORT, metadata["reasoning_effort"])
            self.assertEqual("enabled", metadata["thought_capture"])
            self.assertEqual("ollama_message_thinking", metadata["thought_source"])
            self.assertEqual(PHASE3_PROMPT_COUNT, metadata["thought_block_count"])
            self.assertFalse(metadata["prompt_35_included"])
            state = json.loads(result.state_path.read_text(encoding="utf-8"))
            self.assertEqual("completed", state["status"])
            self.assertEqual(
                {"num_ctx": DEFAULT_PHASE3_NUM_CTX, "num_predict": DEFAULT_PHASE3_NUM_PREDICT},
                state["ollama_options"],
            )
            self.assertEqual(DEFAULT_REASONING_EFFORT, state["reasoning_effort"])
            self.assertEqual(PHASE3_PROMPT_COUNT, state["thought_block_count"])
            self.assertEqual(PHASE3_PROMPT_COUNT, state["last_completed_prompt"])
            self.assertIsNone(state["next_prompt"])
            self.assertEqual(PHASE3_PROMPT_COUNT, len(state["prompts"]))
            self.assertEqual(PHASE3_PROMPT_COUNT, len(state["exchanges"]))
            self.assertEqual(["Thoughts for response 1."], state["exchanges"][0]["thoughts"])
            self.assertEqual(DEFAULT_REASONING_EFFORT, state["exchanges"][0]["reasoning_effort"])

    def test_run_phase3_draft_can_pause_after_prompt_subset(self) -> None:
        chat_call_count = 0
        slept: list[float] = []
        progress_messages: list[str] = []

        def fake_urlopen(request, timeout):
            nonlocal chat_call_count
            if request.full_url.endswith("/tags"):
                return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
            if request.full_url.endswith("/chat"):
                chat_call_count += 1
                return FakeResponse(
                    {
                        "message": {
                            "role": "assistant",
                            "content": f"Assistant response {chat_call_count}.",
                        }
                    }
                )
            raise AssertionError(f"Unexpected URL: {request.full_url}")

        with tempfile.TemporaryDirectory() as tmpdir:
            result = run_phase3_draft(
                topic="the Big Bang",
                output_dir=tmpdir,
                stop_after_prompt=5,
                cooldown_seconds=1.25,
                host_safety_monitor_enabled=False,
                progress_callback=progress_messages.append,
                sleep=slept.append,
                urlopen=fake_urlopen,
                which=lambda name: None,
            )

            self.assertEqual("paused", result.status)
            self.assertEqual(5, result.prompt_count)
            self.assertEqual(5, chat_call_count)
            self.assertEqual([1.25, 1.25, 1.25, 1.25], slept)
            self.assertIn("Phase 3 run paused after prompt 5/34", progress_messages)
            state = json.loads(result.state_path.read_text(encoding="utf-8"))
            self.assertEqual("paused", state["status"])
            self.assertEqual("compact", state["resource_profile"])
            self.assertEqual(DEFAULT_REASONING_EFFORT, state["reasoning_effort"])
            self.assertEqual("enabled", state["thought_capture"])
            self.assertEqual(0, state["thought_block_count"])
            self.assertEqual(5, state["last_completed_prompt"])
            self.assertEqual(6, state["next_prompt"])
            self.assertIsNone(state["completed_at_utc"])
            self.assertEqual(PHASE3_PROMPT_COUNT, len(state["prompts"]))
            self.assertEqual(5, len(state["exchanges"]))
            self.assertIn("submitted_at_utc", state["exchanges"][0])
            self.assertIn("captured_at_utc", state["exchanges"][0])

    def test_run_phase3_draft_records_host_telemetry_and_model_unload(self) -> None:
        chat_call_count = 0

        def fake_urlopen(request, timeout):
            nonlocal chat_call_count
            if request.full_url.endswith("/tags"):
                return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
            if request.full_url.endswith("/chat"):
                chat_call_count += 1
                return FakeResponse(
                    {
                        "message": {
                            "role": "assistant",
                            "content": f"Assistant response {chat_call_count}.",
                        }
                    }
                )
            raise AssertionError(f"Unexpected URL: {request.full_url}")

        with tempfile.TemporaryDirectory() as tmpdir:
            result = run_phase3_draft(
                topic="the Big Bang",
                output_dir=tmpdir,
                stop_after_prompt=2,
                host_resource_sampler=safe_host_sampler(),
                urlopen=fake_urlopen,
                which=lambda name: "/usr/local/bin/ollama",
                run_command=successful_unload_command,
            )

            self.assertEqual("paused", result.status)
            self.assertEqual(2, chat_call_count)
            state = json.loads(result.state_path.read_text(encoding="utf-8"))
            telemetry_path = Path(state["host_safety_samples_path"])
            self.assertEqual(result.run_dir / HOST_SAFETY_SAMPLES_FILENAME, telemetry_path)
            self.assertTrue(telemetry_path.exists())
            self.assertEqual(str(telemetry_path), state["host_safety_samples_path"])
            self.assertTrue(state["model_unload"]["requested"])
            self.assertTrue(state["model_unload"]["succeeded"])

            telemetry = json.loads(telemetry_path.read_text(encoding="utf-8"))
            self.assertIn("Phase 3", telemetry["observed_phases"])
            self.assertEqual(
                [
                    "preflight",
                    "before prompt 1",
                    "after prompt 1",
                    "before prompt 2",
                    "after prompt 2",
                    "before unload",
                    "after unload",
                ],
                [sample["stage"] for sample in telemetry["samples"]],
            )
            self.assertTrue(all(sample["phase"] == "Phase 3" for sample in telemetry["samples"]))
            unload_event = telemetry["unload_events"][-1]
            self.assertEqual("Phase 3", unload_event["phase"])
            self.assertEqual("model unload", unload_event["stage"])
            self.assertEqual(2, unload_event["completed_prompt_count"])
            self.assertTrue(unload_event["requested"])
            self.assertTrue(unload_event["succeeded"])

    def test_run_phase3_draft_retries_empty_response_and_continues(self) -> None:
        chat_call_count = 0
        progress_messages: list[str] = []

        def fake_urlopen(request, timeout):
            nonlocal chat_call_count
            if request.full_url.endswith("/tags"):
                return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
            if request.full_url.endswith("/chat"):
                chat_call_count += 1
                if chat_call_count == 1:
                    return FakeResponse({"message": {"role": "assistant", "content": "   "}})
                return FakeResponse(
                    {"message": {"role": "assistant", "content": f"Assistant response {chat_call_count}."}}
                )
            raise AssertionError(f"Unexpected URL: {request.full_url}")

        with tempfile.TemporaryDirectory() as tmpdir:
            result = run_phase3_draft(
                topic="the Big Bang",
                output_dir=tmpdir,
                empty_response_retries=1,
                host_safety_monitor_enabled=False,
                progress_callback=progress_messages.append,
                urlopen=fake_urlopen,
                which=lambda name: None,
            )

            self.assertEqual(PHASE3_PROMPT_COUNT, result.prompt_count)
            self.assertEqual(PHASE3_PROMPT_COUNT + 1, chat_call_count)
            self.assertIn("prompt 1/34: empty response; retry 1/1", progress_messages)
            self.assertIn("prompt 34/34: captured", progress_messages)

    def test_run_phase3_draft_preserves_partial_draft_and_failure_metadata(self) -> None:
        chat_call_count = 0
        progress_messages: list[str] = []

        def fake_urlopen(request, timeout):
            nonlocal chat_call_count
            if request.full_url.endswith("/tags"):
                return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
            if request.full_url.endswith("/chat"):
                chat_call_count += 1
                if chat_call_count <= 2:
                    return FakeResponse(
                        {
                            "message": {
                                "role": "assistant",
                                "content": f"Assistant response {chat_call_count}.",
                            }
                        }
                    )
                return FakeResponse({"message": {"role": "assistant", "content": ""}})
            raise AssertionError(f"Unexpected URL: {request.full_url}")

        with tempfile.TemporaryDirectory() as tmpdir:
            with self.assertRaises(OllamaChatError) as ctx:
                run_phase3_draft(
                    topic="the Big Bang",
                    output_dir=tmpdir,
                    empty_response_retries=1,
                    host_safety_monitor_enabled=False,
                    progress_callback=progress_messages.append,
                    urlopen=fake_urlopen,
                    which=lambda name: None,
                )

            self.assertIn("Partial draft:", str(ctx.exception))
            self.assertIn("failure metadata:", str(ctx.exception))
            transcript_paths = list(Path(tmpdir).glob("runs/*/draft.md"))
            metadata_paths = list(Path(tmpdir).glob("runs/*/metadata.json"))
            state_paths = list(Path(tmpdir).glob("runs/*/state.json"))
            failure_paths = list(Path(tmpdir).glob("runs/*/failure.json"))
            self.assertEqual(1, len(transcript_paths))
            self.assertEqual(1, len(metadata_paths))
            self.assertEqual(1, len(state_paths))
            self.assertEqual(1, len(failure_paths))

            markdown = transcript_paths[0].read_text(encoding="utf-8")
            self.assertEqual(2, markdown.count("## USER"))
            self.assertEqual(2, markdown.count("## ASSISTANT"))
            metadata = json.loads(metadata_paths[0].read_text(encoding="utf-8"))
            self.assertEqual("failed", metadata["status"])
            self.assertEqual(2, metadata["prompt_count"])
            self.assertEqual(3, metadata["failure"]["failed_prompt_index"])
            state = json.loads(state_paths[0].read_text(encoding="utf-8"))
            self.assertEqual("failed", state["status"])
            self.assertEqual(2, state["last_completed_prompt"])
            self.assertEqual(3, state["next_prompt"])
            self.assertEqual(2, len(state["exchanges"]))
            self.assertEqual(34, len(state["prompts"]))
            failure = json.loads(failure_paths[0].read_text(encoding="utf-8"))
            self.assertEqual("failed", failure["status"])
            self.assertEqual(3, failure["failure"]["failed_prompt_index"])
            self.assertIn("prompt 3/34: failed", progress_messages)

    def test_resume_phase3_draft_continues_from_state_json(self) -> None:
        draft_chat_call_count = 0

        def draft_urlopen(request, timeout):
            nonlocal draft_chat_call_count
            if request.full_url.endswith("/tags"):
                return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
            if request.full_url.endswith("/chat"):
                draft_chat_call_count += 1
                if draft_chat_call_count <= 2:
                    return FakeResponse(
                        {
                            "message": {
                                "role": "assistant",
                                "content": f"Draft response {draft_chat_call_count}.",
                            }
                        }
                    )
                return FakeResponse({"message": {"role": "assistant", "content": ""}})
            raise AssertionError(f"Unexpected URL: {request.full_url}")

        with tempfile.TemporaryDirectory() as tmpdir:
            with self.assertRaises(OllamaChatError):
                run_phase3_draft(
                    topic="the Big Bang",
                    output_dir=tmpdir,
                    empty_response_retries=0,
                    host_safety_monitor_enabled=False,
                    urlopen=draft_urlopen,
                    which=lambda name: None,
                )

            state_path = next(Path(tmpdir).glob("runs/*/state.json"))
            run_dir = state_path.parent
            self.assertTrue((run_dir / "failure.json").exists())

            resume_chat_call_count = 0
            resume_message_counts: list[int] = []
            resume_options: list[dict[str, int]] = []
            resume_progress: list[str] = []

            def resume_urlopen(request, timeout):
                nonlocal resume_chat_call_count
                if request.full_url.endswith("/tags"):
                    return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
                if request.full_url.endswith("/chat"):
                    resume_chat_call_count += 1
                    payload = json.loads(request.data.decode("utf-8"))
                    resume_message_counts.append(len(payload["messages"]))
                    resume_options.append(payload["options"])
                    return FakeResponse(
                        {
                            "message": {
                                "role": "assistant",
                                "content": f"Resume response {resume_chat_call_count}.",
                            }
                        }
                    )
                raise AssertionError(f"Unexpected URL: {request.full_url}")

            result = resume_phase3_draft(
                state_path=state_path,
                host_safety_monitor_enabled=False,
                progress_callback=resume_progress.append,
                urlopen=resume_urlopen,
                which=lambda name: None,
            )

            self.assertEqual(PHASE3_PROMPT_COUNT, result.prompt_count)
            self.assertEqual(PHASE3_PROMPT_COUNT - 2, resume_chat_call_count)
            self.assertEqual(5, resume_message_counts[0])
            self.assertEqual(
                {"num_ctx": DEFAULT_PHASE3_NUM_CTX, "num_predict": DEFAULT_PHASE3_NUM_PREDICT},
                resume_options[0],
            )
            self.assertEqual("Draft response 1.", result.exchanges[0].assistant_response)
            self.assertEqual("Draft response 2.", result.exchanges[1].assistant_response)
            self.assertEqual("Resume response 1.", result.exchanges[2].assistant_response)
            self.assertIn("resuming Phase 3 run", resume_progress[0])
            self.assertIn("prompt 3/34: submitting", resume_progress)
            self.assertFalse((run_dir / "failure.json").exists())
            history_paths = list((run_dir / "failure_history").glob("*.json"))
            self.assertEqual(1, len(history_paths))
            archived_failure = json.loads(history_paths[0].read_text(encoding="utf-8"))
            self.assertEqual(3, archived_failure["failure"]["failed_prompt_index"])
            state = json.loads(state_path.read_text(encoding="utf-8"))
            self.assertEqual("completed", state["status"])
            self.assertEqual(PHASE3_PROMPT_COUNT, state["last_completed_prompt"])
            self.assertIsNone(state["next_prompt"])

    def test_resume_phase3_draft_uses_recorded_options_by_default(self) -> None:
        draft_chat_call_count = 0

        def draft_urlopen(request, timeout):
            nonlocal draft_chat_call_count
            if request.full_url.endswith("/tags"):
                return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
            if request.full_url.endswith("/chat"):
                draft_chat_call_count += 1
                return FakeResponse(
                    {
                        "message": {
                            "role": "assistant",
                            "content": f"Draft response {draft_chat_call_count}.",
                        }
                    }
                )
            raise AssertionError(f"Unexpected URL: {request.full_url}")

        with tempfile.TemporaryDirectory() as tmpdir:
            draft = run_phase3_draft(
                topic="the Big Bang",
                output_dir=tmpdir,
                resource_profile="stress",
                stop_after_prompt=2,
                allow_host_risk=True,
                host_safety_monitor_enabled=False,
                urlopen=draft_urlopen,
                which=lambda name: None,
            )

            self.assertEqual("paused", draft.status)
            state = json.loads(draft.state_path.read_text(encoding="utf-8"))
            self.assertEqual("stress", state["resource_profile"])
            self.assertEqual({"num_ctx": 65536, "num_predict": 4096}, state["ollama_options"])

            resume_chat_call_count = 0
            resume_options: list[dict[str, int]] = []

            def resume_urlopen(request, timeout):
                nonlocal resume_chat_call_count
                if request.full_url.endswith("/tags"):
                    return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
                if request.full_url.endswith("/chat"):
                    resume_chat_call_count += 1
                    payload = json.loads(request.data.decode("utf-8"))
                    resume_options.append(payload["options"])
                    return FakeResponse(
                        {
                            "message": {
                                "role": "assistant",
                                "content": f"Resume response {resume_chat_call_count}.",
                            }
                        }
                    )
                raise AssertionError(f"Unexpected URL: {request.full_url}")

            resumed = resume_phase3_draft(
                state_path=draft.state_path,
                stop_after_prompt=4,
                allow_host_risk=True,
                host_safety_monitor_enabled=False,
                urlopen=resume_urlopen,
                which=lambda name: None,
            )

            self.assertEqual("paused", resumed.status)
            self.assertEqual(4, resumed.prompt_count)
            self.assertEqual(2, resume_chat_call_count)
            self.assertEqual(
                [{"num_ctx": 65536, "num_predict": 4096}] * 2,
                resume_options,
            )
            state = json.loads(draft.state_path.read_text(encoding="utf-8"))
            self.assertEqual("stress", state["resource_profile"])
            self.assertEqual({"num_ctx": 65536, "num_predict": 4096}, state["ollama_options"])
            self.assertEqual(5, state["next_prompt"])

    def test_resume_phase3_draft_refuses_gc_text_files_state_path(self) -> None:
        project_root = Path(__file__).resolve().parents[2]
        forbidden_state = project_root / "GC TEXT FILES" / "GC GPT-OSS-20B" / "state.json"

        with self.assertRaises(ValueError) as ctx:
            resume_phase3_draft(
                state_path=forbidden_state,
                urlopen=lambda request, timeout: FakeResponse({"models": [{"name": DEFAULT_MODEL}]}),
                which=lambda name: None,
            )

        self.assertIn("GC TEXT FILES", str(ctx.exception))

    def test_run_phase3_draft_safety_abort_blocks_model_call_and_writes_report(self) -> None:
        chat_call_count = 0

        def fake_urlopen(request, timeout):
            nonlocal chat_call_count
            if request.full_url.endswith("/tags"):
                return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
            if request.full_url.endswith("/chat"):
                chat_call_count += 1
                raise AssertionError("safety abort must prevent chat submission")
            raise AssertionError(f"Unexpected URL: {request.full_url}")

        def unsafe_snapshot() -> HostResourceSnapshot:
            return HostResourceSnapshot(
                total_memory_bytes=16 * 1024 * 1024 * 1024,
                page_size_bytes=16384,
                free_memory_percent=10.0,
            )

        with tempfile.TemporaryDirectory() as tmpdir:
            with self.assertRaises(HostSafetyError):
                run_phase3_draft(
                    topic="the Big Bang",
                    output_dir=tmpdir,
                    host_resource_sampler=unsafe_snapshot,
                    urlopen=fake_urlopen,
                    which=lambda name: None,
                )

            self.assertEqual(0, chat_call_count)
            state_path = next(Path(tmpdir).glob("runs/*/state.json"))
            state = json.loads(state_path.read_text(encoding="utf-8"))
            self.assertEqual("safety-aborted", state["status"])
            self.assertEqual(0, state["last_completed_prompt"])
            report_path = state_path.parent / "safety_abort.json"
            self.assertTrue(report_path.exists())
            report = json.loads(report_path.read_text(encoding="utf-8"))
            self.assertEqual("safety-aborted", report["status"])
            self.assertFalse(report["gc_text_files_write"])
            telemetry_path = Path(state["host_safety_samples_path"])
            self.assertTrue(telemetry_path.exists())
            telemetry = json.loads(telemetry_path.read_text(encoding="utf-8"))
            self.assertEqual(
                ["preflight", "before unload", "after unload"],
                [sample["stage"] for sample in telemetry["samples"]],
            )
            self.assertEqual("Phase 3", telemetry["samples"][0]["phase"])
            self.assertTrue(telemetry["samples"][0]["abort_reasons"])

    def test_resume_phase3_draft_requires_new_profile_for_legacy_state(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            chat_call_count = 0

            def fake_urlopen(request, timeout):
                nonlocal chat_call_count
                if request.full_url.endswith("/tags"):
                    return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
                if request.full_url.endswith("/chat"):
                    chat_call_count += 1
                    return FakeResponse(
                        {
                            "message": {
                                "role": "assistant",
                                "content": f"Assistant response {chat_call_count}.",
                            }
                        }
                    )
                raise AssertionError(f"Unexpected URL: {request.full_url}")

            paused = run_phase3_draft(
                topic="the Big Bang",
                output_dir=tmpdir,
                stop_after_prompt=2,
                host_safety_monitor_enabled=False,
                urlopen=fake_urlopen,
                which=lambda name: None,
            )
            state_path = paused.state_path
            state = json.loads(state_path.read_text(encoding="utf-8"))
            state["resource_profile"] = "safe"
            state["ollama_options"] = {"num_ctx": 16384, "num_predict": 2048}
            state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

            with self.assertRaises(ValueError) as ctx:
                resume_phase3_draft(
                    state_path=state_path,
                    stop_after_prompt=3,
                    host_safety_monitor_enabled=False,
                    urlopen=lambda request, timeout: FakeResponse({"models": [{"name": DEFAULT_MODEL}]}),
                    which=lambda name: None,
                )

            self.assertIn("legacy resource profile 'safe'", str(ctx.exception))


class IncompleteDraftFinalizationTests(unittest.TestCase):
    COMMEMORATIVE_NOTE = "Commemorating the 250th anniversary of the United States of America."

    def _paused_phase3_state(
        self,
        tmpdir: str,
        *,
        stop_after_prompt: int = DEFAULT_PILOT_PROMPT_COUNT,
    ) -> Path:
        chat_call_count = 0

        def fake_urlopen(request, timeout):
            nonlocal chat_call_count
            if request.full_url.endswith("/tags"):
                return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
            if request.full_url.endswith("/chat"):
                chat_call_count += 1
                return FakeResponse(
                    {
                        "message": {
                            "role": "assistant",
                            "content": f"Phase 3 response {chat_call_count}.",
                        }
                    }
                )
            raise AssertionError(f"Unexpected URL: {request.full_url}")

        result = run_phase3_draft(
            topic="the Big Bang",
            output_dir=tmpdir,
            stop_after_prompt=stop_after_prompt,
            host_safety_monitor_enabled=False,
            urlopen=fake_urlopen,
            which=lambda name: None,
        )
        self.assertEqual("paused", result.status)
        self.assertEqual(stop_after_prompt, chat_call_count)
        return result.state_path

    def test_finalize_incomplete_draft_writes_non_model_preservation_fallback(self) -> None:
        fixed_now = datetime(2026, 1, 1, 9, 12, 29, tzinfo=timezone.utc)
        with tempfile.TemporaryDirectory() as tmpdir:
            state_path = self._paused_phase3_state(tmpdir)

            def unexpected_urlopen(request, timeout):
                raise AssertionError("non-model fallback finalization must not contact Ollama")

            result = finalize_incomplete_draft(
                state_path=state_path,
                profile_history_note="compact for prompts 1-10",
                interruption_note="Stopped during a controlled test.",
                final_metadata_note=self.COMMEMORATIVE_NOTE,
                submit_final_summary_to_ollama=False,
                urlopen=unexpected_urlopen,
                now=fixed_now,
            )

            self.assertTrue(result.finalized_transcript_path.exists())
            self.assertTrue(result.finalization_report_path.exists())
            self.assertFalse(result.gc_text_files_write)
            self.assertEqual(DEFAULT_PILOT_PROMPT_COUNT, result.completed_prompt_count)
            self.assertFalse(result.finalization_model_call)
            self.assertEqual(
                "autorunner-generated non-model preservation summary block",
                result.finalization_summary_source,
            )
            markdown = result.finalized_transcript_path.read_text(encoding="utf-8")
            self.assertEqual(DEFAULT_PILOT_PROMPT_COUNT + 1, markdown.count("## USER"))
            self.assertEqual(DEFAULT_PILOT_PROMPT_COUNT + 1, markdown.count("## ASSISTANT"))
            self.assertIn("[THE BIG BANG - INCOMPLETE GPT-OSS-20B OLLAMA AUTORUNNER DRAFT]", markdown)
            self.assertNotIn("AI-GENERATED TITLE", markdown)
            self.assertNotIn("ChatGPT-style", markdown)
            final_prompt = result.final_prompt
            self.assertIn("DRAFT STATUS", markdown)
            self.assertIn("NONCANONICAL FINAL DRAFT PROMPT: Yes", markdown)
            self.assertIn(
                "FINAL PROMPT TEMPLATE: Grand Chronology gpt-oss:20b Ollama Autorunner incomplete-draft finalization",
                markdown,
            )
            self.assertIn("COMPLETED CANONICAL PROMPTS: 1-10", markdown)
            self.assertIn("UNSUBMITTED CANONICAL PROMPTS: 11-34", markdown)
            self.assertIn("CANONICAL PROMPT #35 REACHED: No", markdown)
            self.assertIn("CANONICAL PROMPT #35 SUBMITTED: No", markdown)
            self.assertNotIn("VERIFIER RUN", final_prompt)
            self.assertNotIn("GC TEXT FILES", final_prompt)
            self.assertNotIn("FINAL DRAFT METADATA PROMPT SUBMITTED TO OLLAMA", final_prompt)
            self.assertNotIn("FINALIZATION MODEL CALL", final_prompt)
            self.assertNotIn("FINALIZATION SUMMARY SOURCE", final_prompt)
            self.assertIn("NOTES:", markdown)
            self.assertIn("PILOT NOTE:", markdown)
            self.assertIn("INTERRUPTION NOTE:", markdown)
            self.assertIn("RESOURCE PROFILE HISTORY NOTE: compact for prompts 1-10", markdown)
            self.assertIn("Stopped during a controlled test.", markdown)
            self.assertIn(f"ADDITIONAL NOTE: {self.COMMEMORATIVE_NOTE}", markdown)
            self.assertIn("## Conversation Summary", markdown)
            self.assertIn("no Ollama call was made for this final summary", markdown)
            self.assertNotIn("## DRAFT FINALIZATION NOTE", markdown)
            self.assertTrue(
                markdown.rstrip().endswith(
                    f"Additional final metadata note: {self.COMMEMORATIVE_NOTE}"
                )
            )

            report = json.loads(result.finalization_report_path.read_text(encoding="utf-8"))
            self.assertEqual("Incomplete Draft Finalization", report["phase"])
            self.assertEqual("completed", report["status"])
            self.assertEqual("paused", report["source_state_status"])
            self.assertEqual("state-gated", report["automatic_finalization_policy"])
            self.assertEqual("controlled stop-after-prompt", report["finalization_trigger"])
            self.assertFalse(report["safety_fallback_used"])
            self.assertNotIn("safety_abort_report_path", report)
            self.assertFalse(report["canonical_prompt_35_reached"])
            self.assertFalse(report["canonical_prompt_35_submitted"])
            self.assertFalse(report["final_draft_metadata_prompt_submitted_to_ollama"])
            self.assertFalse(report["finalization_model_call"])
            self.assertFalse(report["finalization_model_assistant_response_generated"])
            self.assertTrue(report["finalization_autorunner_summary_generated"])
            self.assertEqual(
                "autorunner-generated non-model preservation summary block",
                report["finalization_summary_source"],
            )
            self.assertEqual(0, report["final_summary_thought_block_count"])
            self.assertEqual(self.COMMEMORATIVE_NOTE, report["final_metadata_note"])
            self.assertFalse(report["gc_text_files_write"])
            self.assertEqual(str(result.finalized_transcript_path), report["finalized_transcript_path"])
            self.assertIn("## Conversation Summary", report["final_summary"])
            self.assertEqual(result.final_summary, report["final_summary"])
            self.assertEqual(result.final_summary_fingerprint, report["final_summary_fingerprint"])

            state = json.loads(state_path.read_text(encoding="utf-8"))
            self.assertEqual("paused", state["status"])
            self.assertEqual(DEFAULT_PILOT_PROMPT_COUNT, state["last_completed_prompt"])
            self.assertEqual(DEFAULT_PILOT_PROMPT_COUNT + 1, state["next_prompt"])

    def test_finalize_incomplete_draft_submits_final_summary_by_default(self) -> None:
        fixed_now = datetime(2026, 1, 1, 9, 12, 29, tzinfo=timezone.utc)
        with tempfile.TemporaryDirectory() as tmpdir:
            state_path = self._paused_phase3_state(tmpdir)
            chat_payloads: list[dict[str, object]] = []
            progress_messages: list[str] = []

            def fake_urlopen(request, timeout):
                if request.full_url.endswith("/tags"):
                    return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
                if request.full_url.endswith("/chat"):
                    payload = json.loads(request.data.decode("utf-8"))
                    chat_payloads.append(payload)
                    return FakeResponse(
                        {
                            "message": {
                                "role": "assistant",
                                "thinking": "Final summary reasoning.",
                                "content": "Model-generated final summary.",
                            }
                        }
                    )
                raise AssertionError(f"Unexpected URL: {request.full_url}")

            result = finalize_incomplete_draft(
                state_path=state_path,
                profile_history_note="compact for prompts 1-10",
                interruption_note="Stopped during a controlled test.",
                final_metadata_note=self.COMMEMORATIVE_NOTE,
                host_safety_monitor_enabled=False,
                progress_callback=progress_messages.append,
                urlopen=fake_urlopen,
                which=lambda name: None,
                now=fixed_now,
            )

            self.assertEqual(1, len(chat_payloads))
            payload = chat_payloads[0]
            self.assertEqual(DEFAULT_MODEL, payload["model"])
            self.assertEqual(DEFAULT_REASONING_EFFORT, payload["think"])
            self.assertEqual(
                {"num_ctx": DEFAULT_PHASE3_NUM_CTX, "num_predict": DEFAULT_PHASE3_NUM_PREDICT},
                payload["options"],
            )
            messages = payload["messages"]
            self.assertEqual((DEFAULT_PILOT_PROMPT_COUNT * 2) + 1, len(messages))
            self.assertEqual("user", messages[-1]["role"])
            final_prompt = messages[-1]["content"]
            self.assertIn("Could you please provide a summary of this conversation?", final_prompt)
            self.assertIn(
                "FINAL PROMPT TEMPLATE: Grand Chronology gpt-oss:20b Ollama Autorunner incomplete-draft finalization",
                final_prompt,
            )
            self.assertIn("NONCANONICAL FINAL DRAFT PROMPT: Yes", final_prompt)
            self.assertIn("CANONICAL PROMPT #35 SUBMITTED: No", final_prompt)
            self.assertIn("LOCAL API ENDPOINT: http://localhost:11434/api", final_prompt)
            self.assertIn("NOTES:", final_prompt)
            self.assertIn("PILOT NOTE:", final_prompt)
            self.assertIn("INTERRUPTION NOTE:", final_prompt)
            self.assertIn(f"ADDITIONAL NOTE: {self.COMMEMORATIVE_NOTE}", final_prompt)
            self.assertNotIn("AI-GENERATED TITLE", final_prompt)
            self.assertNotIn("ChatGPT-style", final_prompt)
            self.assertNotIn("VERIFIER RUN", final_prompt)
            self.assertNotIn("GC TEXT FILES", final_prompt)
            self.assertNotIn("FINAL DRAFT METADATA PROMPT SUBMITTED TO OLLAMA", final_prompt)
            self.assertNotIn("FINALIZATION MODEL CALL", final_prompt)
            self.assertNotIn("FINALIZATION SUMMARY SOURCE", final_prompt)

            markdown = result.finalized_transcript_path.read_text(encoding="utf-8")
            self.assertEqual(DEFAULT_PILOT_PROMPT_COUNT + 1, markdown.count("## USER"))
            self.assertEqual(DEFAULT_PILOT_PROMPT_COUNT + 1, markdown.count("## ASSISTANT"))
            self.assertEqual(1, markdown.count("## Thoughts"))
            self.assertIn("## Thoughts\n\nFinal summary reasoning.", markdown)
            self.assertTrue(markdown.rstrip().endswith("Model-generated final summary."))
            self.assertIn("final draft summary: captured", progress_messages)

            report = json.loads(result.finalization_report_path.read_text(encoding="utf-8"))
            self.assertEqual("paused", report["source_state_status"])
            self.assertEqual("state-gated", report["automatic_finalization_policy"])
            self.assertEqual("controlled stop-after-prompt", report["finalization_trigger"])
            self.assertFalse(report["safety_fallback_used"])
            self.assertTrue(report["final_draft_metadata_prompt_submitted_to_ollama"])
            self.assertTrue(report["finalization_model_call"])
            self.assertTrue(report["finalization_model_assistant_response_generated"])
            self.assertFalse(report["finalization_autorunner_summary_generated"])
            self.assertEqual("gpt-oss:20b via Ollama", report["finalization_summary_source"])
            self.assertEqual(self.COMMEMORATIVE_NOTE, report["final_metadata_note"])
            self.assertEqual(1, report["final_summary_thought_block_count"])
            self.assertEqual(["Final summary reasoning."], report["final_summary_thoughts"])
            self.assertEqual("Model-generated final summary.\n", report["final_summary"])
            self.assertEqual(result.final_summary, report["final_summary"])
            self.assertEqual(("Final summary reasoning.",), result.final_summary_thoughts)
            self.assertTrue(result.finalization_model_call)
            self.assertFalse(report["gc_text_files_write"])

    def test_finalize_incomplete_draft_records_host_telemetry_and_model_unload(self) -> None:
        fixed_now = datetime(2026, 1, 1, 9, 12, 29, tzinfo=timezone.utc)
        with tempfile.TemporaryDirectory() as tmpdir:
            state_path = self._paused_phase3_state(tmpdir, stop_after_prompt=2)

            def fake_urlopen(request, timeout):
                if request.full_url.endswith("/tags"):
                    return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
                if request.full_url.endswith("/chat"):
                    return FakeResponse(
                        {
                            "message": {
                                "role": "assistant",
                                "content": "Model-generated final summary.",
                            }
                        }
                    )
                raise AssertionError(f"Unexpected URL: {request.full_url}")

            result = finalize_incomplete_draft(
                state_path=state_path,
                profile_history_note="compact for prompts 1-2",
                interruption_note="Stopped during a controlled test.",
                host_resource_sampler=safe_host_sampler(),
                urlopen=fake_urlopen,
                which=lambda name: "/usr/local/bin/ollama",
                run_command=successful_unload_command,
                now=fixed_now,
            )

            self.assertTrue(result.finalization_model_call)
            report = json.loads(result.finalization_report_path.read_text(encoding="utf-8"))
            self.assertEqual("paused", report["source_state_status"])
            self.assertEqual("state-gated", report["automatic_finalization_policy"])
            self.assertEqual("controlled stop-after-prompt", report["finalization_trigger"])
            self.assertFalse(report["safety_fallback_used"])
            telemetry_path = Path(report["host_safety_samples_path"])
            self.assertTrue(telemetry_path.exists())
            self.assertTrue(report["model_unload"]["requested"])
            self.assertTrue(report["model_unload"]["succeeded"])

            state = json.loads(state_path.read_text(encoding="utf-8"))
            self.assertEqual(str(telemetry_path), state["host_safety_samples_path"])
            self.assertTrue(state["model_unload"]["requested"])
            self.assertTrue(state["model_unload"]["succeeded"])

            telemetry = json.loads(telemetry_path.read_text(encoding="utf-8"))
            self.assertIn("Incomplete Draft Finalization", telemetry["observed_phases"])
            finalization_samples = [
                sample
                for sample in telemetry["samples"]
                if sample["phase"] == "Incomplete Draft Finalization"
            ]
            self.assertEqual(
                [
                    "before incomplete-draft final summary",
                    "before unload",
                    "after unload",
                ],
                [sample["stage"] for sample in finalization_samples],
            )
            unload_events = [
                event
                for event in telemetry["unload_events"]
                if event.get("phase") == "Incomplete Draft Finalization"
            ]
            self.assertEqual(1, len(unload_events))
            self.assertEqual(2, unload_events[0]["completed_prompt_count"])
            self.assertTrue(unload_events[0]["requested"])
            self.assertTrue(unload_events[0]["succeeded"])

    def test_finalize_incomplete_draft_records_safety_fallback_when_precheck_aborts(self) -> None:
        fixed_now = datetime(2026, 1, 1, 9, 12, 29, tzinfo=timezone.utc)
        with tempfile.TemporaryDirectory() as tmpdir:
            state_path = self._paused_phase3_state(tmpdir, stop_after_prompt=2)
            chat_call_count = 0

            def fake_urlopen(request, timeout):
                nonlocal chat_call_count
                if request.full_url.endswith("/tags"):
                    return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
                if request.full_url.endswith("/chat"):
                    chat_call_count += 1
                    raise AssertionError("safety fallback must prevent final summary chat submission")
                raise AssertionError(f"Unexpected URL: {request.full_url}")

            def unsafe_snapshot() -> HostResourceSnapshot:
                return HostResourceSnapshot(
                    total_memory_bytes=16 * 1024 * 1024 * 1024,
                    page_size_bytes=16384,
                    free_memory_percent=10.0,
                )

            result = finalize_incomplete_draft(
                state_path=state_path,
                profile_history_note="compact for prompts 1-2",
                interruption_note="Stopped during a controlled test.",
                host_resource_sampler=unsafe_snapshot,
                urlopen=fake_urlopen,
                which=lambda name: None,
                now=fixed_now,
            )

            self.assertEqual(0, chat_call_count)
            self.assertFalse(result.finalization_model_call)
            report = json.loads(result.finalization_report_path.read_text(encoding="utf-8"))
            self.assertEqual("paused", report["source_state_status"])
            self.assertEqual("state-gated", report["automatic_finalization_policy"])
            self.assertEqual("controlled stop-after-prompt", report["finalization_trigger"])
            self.assertTrue(report["safety_fallback_used"])
            self.assertEqual(str(state_path.parent / "safety_abort.json"), report["safety_abort_report_path"])
            self.assertTrue(report["safety_abort_report_exists"])
            self.assertFalse(report["finalization_model_call"])
            self.assertTrue(report["finalization_autorunner_summary_generated"])

    def test_finalize_safety_aborted_draft_uses_non_generative_summary_by_default(self) -> None:
        fixed_now = datetime(2026, 1, 1, 9, 12, 29, tzinfo=timezone.utc)
        with tempfile.TemporaryDirectory() as tmpdir:
            state_path = self._paused_phase3_state(tmpdir, stop_after_prompt=2)
            state = json.loads(state_path.read_text(encoding="utf-8"))
            state["status"] = "safety-aborted"
            state["failure"] = {"error": "host-safety abort during test"}
            state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            progress_messages: list[str] = []

            def unexpected_urlopen(request, timeout):
                raise AssertionError("safety-aborted finalization must not contact Ollama")

            result = finalize_incomplete_draft(
                state_path=state_path,
                profile_history_note="compact for prompts 1-2",
                interruption_note="Stopped by host-safety controls.",
                final_metadata_note=self.COMMEMORATIVE_NOTE,
                progress_callback=progress_messages.append,
                urlopen=unexpected_urlopen,
                which=lambda name: None,
                now=fixed_now,
            )

            self.assertFalse(result.finalization_model_call)
            self.assertEqual(
                "autorunner-generated non-model preservation summary block",
                result.finalization_summary_source,
            )
            self.assertIn("using non-generative summary", progress_messages[0])
            report = json.loads(result.finalization_report_path.read_text(encoding="utf-8"))
            self.assertEqual("safety-aborted", report["source_state_status"])
            self.assertEqual("state-gated", report["automatic_finalization_policy"])
            self.assertEqual("manual safety-aborted preservation", report["finalization_trigger"])
            self.assertTrue(report["safety_fallback_used"])
            self.assertEqual(str(state_path.parent / "safety_abort.json"), report["safety_abort_report_path"])
            self.assertFalse(report["safety_abort_report_exists"])
            self.assertFalse(report["final_draft_metadata_prompt_submitted_to_ollama"])
            self.assertFalse(report["finalization_model_call"])
            self.assertTrue(report["finalization_autorunner_summary_generated"])
            self.assertFalse(report["gc_text_files_write"])

    def test_finalize_incomplete_draft_refuses_to_overwrite_without_force(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            state_path = self._paused_phase3_state(tmpdir, stop_after_prompt=2)
            finalize_incomplete_draft(state_path=state_path, submit_final_summary_to_ollama=False)

            with self.assertRaises(ValueError) as ctx:
                finalize_incomplete_draft(state_path=state_path)

            self.assertIn("already exists", str(ctx.exception))

    def test_finalize_incomplete_draft_refuses_completed_phase3_state(self) -> None:
        chat_call_count = 0

        def fake_urlopen(request, timeout):
            nonlocal chat_call_count
            if request.full_url.endswith("/tags"):
                return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
            if request.full_url.endswith("/chat"):
                chat_call_count += 1
                return FakeResponse(
                    {
                        "message": {
                            "role": "assistant",
                            "content": f"Phase 3 response {chat_call_count}.",
                        }
                    }
                )
            raise AssertionError(f"Unexpected URL: {request.full_url}")

        with tempfile.TemporaryDirectory() as tmpdir:
            result = run_phase3_draft(
                topic="the Big Bang",
                output_dir=tmpdir,
                host_safety_monitor_enabled=False,
                urlopen=fake_urlopen,
                which=lambda name: None,
            )

            with self.assertRaises(ValueError) as ctx:
                finalize_incomplete_draft(state_path=result.state_path)

            self.assertIn("incomplete", str(ctx.exception))


class CliAutomaticFinalPromptTests(unittest.TestCase):
    def test_draft_parser_accepts_final_metadata_options_without_submission_gate_flags(self) -> None:
        parser = cli.build_parser()
        args = parser.parse_args(
            [
                "draft-34",
                "--topic",
                "the Battle of Trenton",
                "--profile",
                "expanded",
                "--reasoning-effort",
                "medium",
                "--stop-after-prompt",
                "10",
                "--final-metadata-note",
                "Commemorating the 250th anniversary of the United States of America.",
            ]
        )

        self.assertEqual(
            {
                "command",
                "topic",
                "endpoint",
                "timeout",
                "output_dir",
                "empty_response_retries",
                "profile",
                "num_ctx",
                "num_predict",
                "reasoning_effort",
                "stop_after_prompt",
                "cooldown_seconds",
                "user_name",
                "profile_history_note",
                "interruption_note",
                "final_metadata_note",
                "allow_host_risk",
                "disable_host_safety_monitor",
                "no_model_unload",
            },
            set(vars(args)),
        )
        self.assertEqual("expanded", args.profile)
        self.assertEqual("medium", args.reasoning_effort)
        self.assertEqual(10, args.stop_after_prompt)
        self.assertIn("250th anniversary", args.final_metadata_note)

    def test_completed_phase3_auto_submits_prompt35_by_default(self) -> None:
        args = SimpleNamespace(
            user_name="John Blattner",
            timeout=600,
            empty_response_retries=2,
            profile="compact",
            num_ctx=None,
            num_predict=None,
            reasoning_effort="high",
            allow_host_risk=False,
            disable_host_safety_monitor=False,
            no_model_unload=False,
        )
        phase3_result = SimpleNamespace(
            status="completed",
            state_path=Path("/tmp/state.json"),
        )
        phase4_result = SimpleNamespace(
            topic="the Battle of Trenton",
            model=DEFAULT_MODEL,
            api_endpoint=DEFAULT_OLLAMA_API_ENDPOINT,
            context_policy="full-conversation",
            resource_profile="compact",
            ollama_options={"num_ctx": 4096, "num_predict": 512},
            reasoning_effort="high",
            prompt_count=35,
            assistant_response_count=35,
            prompt_35_fingerprint="a" * 64,
            prompt_35_path=Path("/tmp/prompt_35_candidate.md"),
            transcript_path=Path("/tmp/draft.md"),
            state_path=Path("/tmp/state.json"),
        )

        with mock.patch.object(cli, "submit_prompt35", return_value=phase4_result) as mocked_submit:
            with redirect_stdout(io.StringIO()):
                exit_code = cli._run_phase3_automatic_followups(args, phase3_result, lambda message: None)

        self.assertEqual(0, exit_code)
        mocked_submit.assert_called_once()
        call_kwargs = mocked_submit.call_args.kwargs
        self.assertEqual(
            {
                "state_path",
                "user_name",
                "timeout",
                "empty_response_retries",
                "resource_profile",
                "num_ctx",
                "num_predict",
                "reasoning_effort",
                "allow_host_risk",
                "host_safety_monitor_enabled",
                "unload_model_after_run",
                "progress_callback",
            },
            set(call_kwargs),
        )
        self.assertEqual(Path("/tmp/state.json"), call_kwargs["state_path"])
        self.assertEqual("high", call_kwargs["reasoning_effort"])
        self.assertFalse(call_kwargs["allow_host_risk"])
        self.assertTrue(call_kwargs["host_safety_monitor_enabled"])
        self.assertTrue(call_kwargs["unload_model_after_run"])

    def test_paused_phase3_auto_finalizes_pilot_by_default(self) -> None:
        args = SimpleNamespace(
            user_name="John Blattner",
            timeout=600,
            empty_response_retries=2,
            profile="compact",
            num_ctx=None,
            num_predict=None,
            reasoning_effort="low",
            profile_history_note=None,
            interruption_note=None,
            final_metadata_note="Commemorating the 250th anniversary of the United States of America.",
            allow_host_risk=False,
            disable_host_safety_monitor=False,
            no_model_unload=False,
        )
        phase3_result = SimpleNamespace(
            status="paused",
            state_path=Path("/tmp/state.json"),
            resource_profile="compact",
            prompt_count=10,
        )
        finalization_result = SimpleNamespace(
            topic="the Battles of Lexington and Concord",
            completed_prompt_count=10,
            source_transcript_path=Path("/tmp/draft.md"),
            finalized_transcript_path=Path("/tmp/draft_finalized_for_gc_drafts.md"),
            finalization_report_path=Path("/tmp/draft_finalization.json"),
            finalization_model_call=True,
            finalization_summary_source=f"{DEFAULT_MODEL} via Ollama",
            final_summary_thoughts=(),
        )

        with mock.patch.object(cli, "finalize_incomplete_draft", return_value=finalization_result) as mocked_finalize:
            with redirect_stdout(io.StringIO()):
                exit_code = cli._run_phase3_automatic_followups(args, phase3_result, lambda message: None)

        self.assertEqual(0, exit_code)
        mocked_finalize.assert_called_once()
        call_kwargs = mocked_finalize.call_args.kwargs
        self.assertEqual("compact for prompts 1-10", call_kwargs["profile_history_note"])
        self.assertEqual("The run was stopped after a controlled 10-prompt pilot.", call_kwargs["interruption_note"])
        self.assertIn("250th anniversary", call_kwargs["final_metadata_note"])
        self.assertFalse(call_kwargs["allow_host_risk"])
        self.assertTrue(call_kwargs["host_safety_monitor_enabled"])
        self.assertTrue(call_kwargs["unload_model_after_run"])

    def test_nonfinal_phase3_statuses_do_not_run_automatic_followups(self) -> None:
        args = SimpleNamespace()

        for status in ("safety-aborted", "failed", "running"):
            with self.subTest(status=status):
                phase3_result = SimpleNamespace(
                    status=status,
                    state_path=Path("/tmp/state.json"),
                    resource_profile="compact",
                    prompt_count=2,
                )
                with mock.patch.object(cli, "submit_prompt35") as mocked_submit:
                    with mock.patch.object(cli, "finalize_incomplete_draft") as mocked_finalize:
                        with redirect_stdout(io.StringIO()):
                            exit_code = cli._run_phase3_automatic_followups(
                                args,
                                phase3_result,
                                lambda message: None,
                            )

                self.assertEqual(0, exit_code)
                mocked_submit.assert_not_called()
                mocked_finalize.assert_not_called()


class Phase4Prompt35Tests(unittest.TestCase):
    def _completed_phase3_state(self, tmpdir: str) -> Path:
        chat_call_count = 0

        def fake_urlopen(request, timeout):
            nonlocal chat_call_count
            if request.full_url.endswith("/tags"):
                return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
            if request.full_url.endswith("/chat"):
                chat_call_count += 1
                return FakeResponse(
                    {
                        "message": {
                            "role": "assistant",
                            "content": f"Phase 3 response {chat_call_count}.",
                        }
                    }
                )
            raise AssertionError(f"Unexpected URL: {request.full_url}")

        result = run_phase3_draft(
            topic="the Big Bang",
            output_dir=tmpdir,
            host_safety_monitor_enabled=False,
            urlopen=fake_urlopen,
            which=lambda name: None,
        )
        self.assertEqual(PHASE3_PROMPT_COUNT, chat_call_count)
        return result.state_path

    def test_build_prompt35_candidate_contains_required_local_metadata_and_timestamp(self) -> None:
        prompt, timestamp_utc = build_prompt35_candidate(
            topic="the Big Bang",
            user_name="John Blattner",
            ollama_options={"num_ctx": 65536, "num_predict": 4096},
            now=datetime(2026, 1, 1, 9, 12, 29, tzinfo=timezone.utc),
        )

        self.assertEqual("2026-01-01T09:12:29Z", timestamp_utc)
        self.assertIn("[THE BIG BANG]", prompt)
        self.assertNotIn("AI-GENERATED TITLE", prompt)
        self.assertIn("ASSISTANT: gpt-oss:20b via Ollama", prompt)
        self.assertIn("DEVELOPER: OpenAI", prompt)
        self.assertIn("USER: John Blattner", prompt)
        self.assertIn("LOCAL RUNTIME", prompt)
        self.assertIn("LOCAL API ENDPOINT: http://localhost:11434/api", prompt)
        self.assertIn("MODEL: gpt-oss:20b", prompt)
        self.assertIn("RUNTIME: Ollama", prompt)
        self.assertNotIn("INTENDED ARCHIVE CATEGORY AFTER REVIEW", prompt)
        self.assertIn("RUN CONFIGURATION", prompt)
        self.assertIn("REASONING EFFORT: high", prompt)
        self.assertIn("WEB ACCESS: None", prompt)
        self.assertNotIn("THOUGHT CAPTURE", prompt)
        self.assertNotIn("RAW CHAIN-OF-THOUGHT", prompt)
        self.assertNotIn("BROWSER AUTOMATION", prompt)
        self.assertNotIn("HOSTED OPENAI API FALLBACK", prompt)
        self.assertIn("PROMPTING AND PROJECT METHOD", prompt)
        self.assertIn(
            "PROMPTING METHOD: Canonical Grand Chronology prompts with full-conversation context",
            prompt,
        )
        self.assertIn(
            "AUTORUNNER GOVERNANCE: Grand Chronology project rules used for prompt generation, staging, and metadata handling",
            prompt,
        )
        self.assertIn("PROJECT INSTRUCTIONS SUPPLIED TO MODEL BY AUTORUNNER: None", prompt)
        self.assertIn("CUSTOM STYLE SETTINGS SUPPLIED TO MODEL BY AUTORUNNER: None", prompt)
        self.assertNotIn("\nSETTINGS\n", prompt)
        self.assertNotIn("GENERAL\nLANGUAGE:", prompt)
        self.assertNotIn("PERSONALIZATION", prompt)
        self.assertNotIn("CUSTOM INSTRUCTIONS:", prompt)
        self.assertIn(
            "TIMESTAMP: Thursday, January 1st, 2026 at 04:12:29 EST (-05:00) - "
            "RFC 2822: Thu, 01 Jan 2026 04:12:29 -0500 - "
            "ISO 8601: 2026-01-01T09:12:29Z - UNIX TIMESTAMP: 1767258749",
            prompt,
        )
        self.assertTrue(prompt.rstrip().endswith("Could you please provide a summary of this conversation?"))

    def test_prompt35_candidate_omits_archive_generation_and_topical_placement(self) -> None:
        prompt, _timestamp_utc = build_prompt35_candidate(
            topic="the Big Bang",
            user_name="John Blattner",
            now=datetime(2026, 1, 1, 9, 12, 29, tzinfo=timezone.utc),
        )

        forbidden_fragments = (
            "ARCHIVE FOLDER",
            "ARCHIVE CATEGORY",
            "INTENDED ARCHIVE",
            "GENERATION FOLDER",
            "FINAL TOPICAL PLACEMENT",
            "TOPICAL PLACEMENT",
            "GC TEXT FILES",
            "GC GPT-OSS-20B",
            "GC GPT-5.5",
            "/Users/john-blattner/Documents/GRAND CHRONOLOGY",
        )
        prompt_upper = prompt.upper()
        for fragment in forbidden_fragments:
            self.assertNotIn(fragment.upper(), prompt_upper)

    def test_submit_prompt35_appends_summary_exchange_and_updates_state(self) -> None:
        fixed_now = datetime(2026, 1, 1, 9, 12, 29, tzinfo=timezone.utc)
        with tempfile.TemporaryDirectory() as tmpdir:
            state_path = self._completed_phase3_state(tmpdir)
            submitted_payloads: list[dict[str, object]] = []

            def fake_urlopen(request, timeout):
                if request.full_url.endswith("/tags"):
                    return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
                if request.full_url.endswith("/chat"):
                    payload = json.loads(request.data.decode("utf-8"))
                    submitted_payloads.append(payload)
                    return FakeResponse(
                        {
                            "message": {
                                "role": "assistant",
                                "content": "This conversation summarized the Big Bang.",
                            }
                        }
                    )
                raise AssertionError(f"Unexpected URL: {request.full_url}")

            result = submit_prompt35(
                state_path=state_path,
                host_safety_monitor_enabled=False,
                progress_callback=lambda message: None,
                urlopen=fake_urlopen,
                which=lambda name: None,
                now=fixed_now,
            )

            self.assertEqual(35, result.prompt_count)
            self.assertEqual(35, result.assistant_response_count)
            self.assertEqual(1, len(submitted_payloads))
            messages = submitted_payloads[0]["messages"]
            self.assertEqual(69, len(messages))
            self.assertEqual("user", messages[-1]["role"])
            self.assertIn("TIMESTAMP:", messages[-1]["content"])
            self.assertEqual(
                {"num_ctx": DEFAULT_PHASE3_NUM_CTX, "num_predict": DEFAULT_PHASE3_NUM_PREDICT},
                submitted_payloads[0]["options"],
            )
            self.assertEqual(DEFAULT_REASONING_EFFORT, submitted_payloads[0]["think"])
            state = json.loads(state_path.read_text(encoding="utf-8"))
            self.assertEqual("Phase 4", state["phase"])
            self.assertEqual("completed", state["status"])
            self.assertEqual(DEFAULT_REASONING_EFFORT, state["reasoning_effort"])
            self.assertEqual("enabled", state["thought_capture"])
            self.assertEqual(0, state["thought_block_count"])
            self.assertTrue(state["prompt_35_included"])
            self.assertFalse(state["gc_text_files_write"])
            self.assertEqual(35, state["last_completed_prompt"])
            self.assertIsNone(state["next_prompt"])
            self.assertEqual(35, len(state["prompts"]))
            self.assertEqual(35, len(state["exchanges"]))
            markdown = Path(state["transcript_path"]).read_text(encoding="utf-8")
            self.assertEqual(35, markdown.count("## USER"))
            self.assertEqual(35, markdown.count("## ASSISTANT"))
            self.assertIn("REASONING EFFORT: high", markdown)
            self.assertNotIn("THOUGHT CAPTURE", state["prompt_35_candidate"])
            self.assertFalse((state_path.parent / "failure.json").exists())

    def test_submit_prompt35_records_host_telemetry_and_model_unload(self) -> None:
        fixed_now = datetime(2026, 1, 1, 9, 12, 29, tzinfo=timezone.utc)
        with tempfile.TemporaryDirectory() as tmpdir:
            state_path = self._completed_phase3_state(tmpdir)

            def fake_urlopen(request, timeout):
                if request.full_url.endswith("/tags"):
                    return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
                if request.full_url.endswith("/chat"):
                    return FakeResponse(
                        {
                            "message": {
                                "role": "assistant",
                                "content": "This conversation summarized the Big Bang.",
                            }
                        }
                    )
                raise AssertionError(f"Unexpected URL: {request.full_url}")

            submit_prompt35(
                state_path=state_path,
                host_resource_sampler=safe_host_sampler(),
                urlopen=fake_urlopen,
                which=lambda name: "/usr/local/bin/ollama",
                run_command=successful_unload_command,
                now=fixed_now,
            )

            state = json.loads(state_path.read_text(encoding="utf-8"))
            telemetry_path = Path(state["host_safety_samples_path"])
            self.assertTrue(telemetry_path.exists())
            self.assertTrue(state["model_unload"]["requested"])
            self.assertTrue(state["model_unload"]["succeeded"])
            self.assertEqual(35, state["model_unload"]["completed_prompt_count"])

            metadata = json.loads(Path(state["metadata_path"]).read_text(encoding="utf-8"))
            self.assertEqual(str(telemetry_path), metadata["host_safety_samples_path"])
            self.assertTrue(metadata["model_unload"]["succeeded"])

            telemetry = json.loads(telemetry_path.read_text(encoding="utf-8"))
            self.assertIn("Phase 4", telemetry["observed_phases"])
            phase4_samples = [
                sample for sample in telemetry["samples"] if sample["phase"] == "Phase 4"
            ]
            self.assertEqual(
                ["before Prompt #35", "before unload", "after unload"],
                [sample["stage"] for sample in phase4_samples],
            )
            phase4_unloads = [
                event for event in telemetry["unload_events"] if event.get("phase") == "Phase 4"
            ]
            self.assertEqual(1, len(phase4_unloads))
            self.assertEqual(35, phase4_unloads[0]["completed_prompt_count"])
            self.assertTrue(phase4_unloads[0]["requested"])
            self.assertTrue(phase4_unloads[0]["succeeded"])


class Phase6ExportTests(unittest.TestCase):
    def _completed_phase4_state(self, tmpdir: str) -> Path:
        phase3_chat_count = 0

        def phase3_urlopen(request, timeout):
            nonlocal phase3_chat_count
            if request.full_url.endswith("/tags"):
                return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
            if request.full_url.endswith("/chat"):
                phase3_chat_count += 1
                return FakeResponse(
                    {
                        "message": {
                            "role": "assistant",
                            "content": f"Phase 3 response {phase3_chat_count}.",
                        }
                    }
                )
            raise AssertionError(f"Unexpected URL: {request.full_url}")

        phase3 = run_phase3_draft(
            topic="the Big Bang",
            output_dir=tmpdir,
            host_safety_monitor_enabled=False,
            urlopen=phase3_urlopen,
            which=lambda name: None,
        )

        def phase4_urlopen(request, timeout):
            if request.full_url.endswith("/tags"):
                return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
            if request.full_url.endswith("/chat"):
                return FakeResponse(
                    {
                        "message": {
                            "role": "assistant",
                            "content": "This conversation summarized the Big Bang.",
                        }
                    }
                )
            raise AssertionError(f"Unexpected URL: {request.full_url}")

        submit_prompt35(
            state_path=phase3.state_path,
            host_safety_monitor_enabled=False,
            urlopen=phase4_urlopen,
            which=lambda name: None,
            now=datetime(2026, 1, 1, 9, 12, 29, tzinfo=timezone.utc),
        )
        return phase3.state_path

    def _incomplete_phase3_state(self, tmpdir: str, *, stop_after_prompt: int = 2) -> Path:
        chat_call_count = 0

        def fake_urlopen(request, timeout):
            nonlocal chat_call_count
            if request.full_url.endswith("/tags"):
                return FakeResponse({"models": [{"name": DEFAULT_MODEL}]})
            if request.full_url.endswith("/chat"):
                chat_call_count += 1
                return FakeResponse(
                    {
                        "message": {
                            "role": "assistant",
                            "content": f"Phase 3 response {chat_call_count}.",
                        }
                    }
                )
            raise AssertionError(f"Unexpected URL: {request.full_url}")

        result = run_phase3_draft(
            topic="the Big Bang",
            output_dir=tmpdir,
            stop_after_prompt=stop_after_prompt,
            host_safety_monitor_enabled=False,
            urlopen=fake_urlopen,
            which=lambda name: None,
        )
        self.assertEqual("paused", result.status)
        return result.state_path

    def _finalized_incomplete_draft_state(self, tmpdir: str) -> Path:
        state_path = self._incomplete_phase3_state(tmpdir, stop_after_prompt=2)
        finalize_incomplete_draft(
            state_path=state_path,
            profile_history_note="compact for prompts 1-2",
            interruption_note="Stopped during a controlled draft-export test.",
            submit_final_summary_to_ollama=False,
            now=datetime(2026, 1, 1, 9, 12, 29, tzinfo=timezone.utc),
        )
        return state_path

    def test_archive_filename_uses_prompt35_local_timestamp_and_title_slug(self) -> None:
        filename = archive_filename_from_timestamp(
            topic="the Big Bang",
            utc_iso="2026-01-01T09:12:29Z",
        )

        self.assertEqual("2026-1-1 4-12-29-The_Big_Bang.md", filename)

    def test_draft_archive_filename_uses_finalization_timestamp_and_draft_suffix(self) -> None:
        filename = draft_archive_filename_from_timestamp(
            topic="the Big Bang",
            utc_iso="2026-01-01T09:12:29Z",
        )

        self.assertEqual(
            "2026-1-1 4-12-29-The_Big_Bang_Incomplete_Ollama_Autorunner_Draft.md",
            filename,
        )

    def test_export_preview_validates_without_writing_archive_candidate(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            state_path = self._completed_phase4_state(tmpdir)
            candidate_dir = Path(tmpdir) / "archive_candidates"

            result = export_completed_transcript(
                state_path=state_path,
                archive_candidates_dir=candidate_dir,
                confirm_export=False,
            )

            self.assertFalse(result.candidate_prepared)
            self.assertFalse(result.gc_text_files_write)
            self.assertTrue(result.manual_archive_placement_required)
            self.assertTrue(result.manual_archive_category_required)
            self.assertIsNone(result.export_report_path)
            self.assertEqual("2026-1-1 4-12-29-The_Big_Bang.md", result.archive_candidate_path.name)
            self.assertFalse(result.archive_candidate_path.exists())
            self.assertFalse(candidate_dir.exists())

    def test_confirmed_export_writes_only_markdown_candidate_and_run_local_report(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            state_path = self._completed_phase4_state(tmpdir)
            candidate_dir = Path(tmpdir) / "archive_candidates"

            result = export_completed_transcript(
                state_path=state_path,
                archive_candidates_dir=candidate_dir,
                confirm_export=True,
                now=datetime(2026, 1, 1, 9, 13, 0, tzinfo=timezone.utc),
            )

            self.assertTrue(result.candidate_prepared)
            self.assertFalse(result.gc_text_files_write)
            self.assertTrue(result.manual_archive_placement_required)
            self.assertTrue(result.manual_archive_category_required)
            self.assertTrue(result.archive_candidate_path.exists())
            self.assertEqual(result.source_sha256, result.archive_candidate_sha256)
            self.assertEqual(
                (state_path.parent / "draft.md").read_text(encoding="utf-8"),
                result.archive_candidate_path.read_text(encoding="utf-8"),
            )
            self.assertEqual(
                [result.archive_candidate_path.resolve()],
                [path.resolve() for path in candidate_dir.glob("*.md")],
            )
            self.assertEqual([], list(candidate_dir.glob("*.json")))
            self.assertIsNotNone(result.export_report_path)
            self.assertTrue(result.export_report_path.exists())
            self.assertEqual("export_reports", result.export_report_path.parent.name)
            report = json.loads(result.export_report_path.read_text(encoding="utf-8"))
            self.assertEqual(
                "Markdown archive candidate prepared outside GC TEXT FILES",
                report["archive_status"],
            )
            self.assertEqual(str(result.archive_candidate_path), report["archive_candidate_path"])
            self.assertFalse(report["gc_text_files_write"])
            self.assertTrue(report["manual_archive_placement_required"])
            self.assertTrue(report["manual_archive_category_required"])
            self.assertFalse(report["sidecars_copied"])
            self.assertFalse(report["spreadsheet_updated"])
            self.assertFalse(report["sqlite_index_updated"])

    def test_export_refuses_to_overwrite_existing_archive_candidate(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            state_path = self._completed_phase4_state(tmpdir)
            candidate_dir = Path(tmpdir) / "archive_candidates"
            preview = export_completed_transcript(
                state_path=state_path,
                archive_candidates_dir=candidate_dir,
                confirm_export=False,
            )
            preview.archive_candidate_path.parent.mkdir(parents=True)
            preview.archive_candidate_path.write_text("existing archive candidate\n", encoding="utf-8")

            with self.assertRaises(ValueError) as ctx:
                export_completed_transcript(
                    state_path=state_path,
                    archive_candidates_dir=candidate_dir,
                    confirm_export=True,
                )

            self.assertIn("refusing to overwrite", str(ctx.exception))

    def test_draft_export_preview_validates_without_writing_archive_candidate(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            state_path = self._finalized_incomplete_draft_state(tmpdir)
            candidate_dir = Path(tmpdir) / "archive_candidates"

            result = export_finalized_incomplete_draft(
                state_path=state_path,
                archive_candidates_dir=candidate_dir,
                confirm_export=False,
            )

            self.assertFalse(result.candidate_prepared)
            self.assertFalse(result.gc_text_files_write)
            self.assertTrue(result.manual_archive_placement_required)
            self.assertFalse(result.manual_archive_category_required)
            self.assertIsNone(result.export_report_path)
            self.assertEqual(
                "2026-1-1 4-12-29-The_Big_Bang_Incomplete_Ollama_Autorunner_Draft.md",
                result.archive_candidate_path.name,
            )
            self.assertEqual(state_path.parent / "draft_finalized_for_gc_drafts.md", result.source_transcript_path)
            self.assertFalse(result.archive_candidate_path.exists())
            self.assertFalse(candidate_dir.exists())

    def test_confirmed_draft_export_writes_markdown_candidate_and_run_local_report(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            state_path = self._finalized_incomplete_draft_state(tmpdir)
            candidate_dir = Path(tmpdir) / "archive_candidates"

            result = export_finalized_incomplete_draft(
                state_path=state_path,
                archive_candidates_dir=candidate_dir,
                confirm_export=True,
                now=datetime(2026, 1, 1, 9, 13, 0, tzinfo=timezone.utc),
            )

            self.assertTrue(result.candidate_prepared)
            self.assertFalse(result.gc_text_files_write)
            self.assertTrue(result.manual_archive_placement_required)
            self.assertFalse(result.manual_archive_category_required)
            self.assertTrue(result.archive_candidate_path.exists())
            self.assertEqual(result.source_sha256, result.archive_candidate_sha256)
            self.assertEqual(
                (state_path.parent / "draft_finalized_for_gc_drafts.md").read_text(encoding="utf-8"),
                result.archive_candidate_path.read_text(encoding="utf-8"),
            )
            self.assertEqual(
                [result.archive_candidate_path.resolve()],
                [path.resolve() for path in candidate_dir.glob("*.md")],
            )
            self.assertEqual([], list(candidate_dir.glob("*.json")))
            self.assertIsNotNone(result.export_report_path)
            self.assertTrue(result.export_report_path.exists())
            self.assertEqual("export_reports", result.export_report_path.parent.name)
            self.assertTrue(result.export_report_path.name.endswith("_draft_export.json"))
            report = json.loads(result.export_report_path.read_text(encoding="utf-8"))
            self.assertEqual("Incomplete Draft Export", report["phase"])
            self.assertEqual(
                "Incomplete Markdown draft archive candidate prepared outside GC TEXT FILES",
                report["archive_status"],
            )
            self.assertEqual(str(result.archive_candidate_path), report["archive_candidate_path"])
            self.assertEqual("GC DRAFTS", report["intended_manual_archive_category"])
            self.assertFalse(report["canonical_prompt_35_submitted"])
            self.assertFalse(report["finalization_model_call"])
            self.assertFalse(report["gc_text_files_write"])
            self.assertTrue(report["manual_archive_placement_required"])
            self.assertFalse(report["manual_archive_category_required"])
            self.assertFalse(report["sidecars_copied"])
            self.assertFalse(report["spreadsheet_updated"])
            self.assertFalse(report["sqlite_index_updated"])

    def test_draft_export_refuses_to_overwrite_existing_archive_candidate(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            state_path = self._finalized_incomplete_draft_state(tmpdir)
            candidate_dir = Path(tmpdir) / "archive_candidates"
            preview = export_finalized_incomplete_draft(
                state_path=state_path,
                archive_candidates_dir=candidate_dir,
                confirm_export=False,
            )
            preview.archive_candidate_path.parent.mkdir(parents=True)
            preview.archive_candidate_path.write_text("existing draft candidate\n", encoding="utf-8")

            with self.assertRaises(ValueError) as ctx:
                export_finalized_incomplete_draft(
                    state_path=state_path,
                    archive_candidates_dir=candidate_dir,
                    confirm_export=True,
                )

            self.assertIn("refusing to overwrite", str(ctx.exception))

    def test_draft_export_refuses_missing_finalized_draft(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            state_path = self._incomplete_phase3_state(tmpdir, stop_after_prompt=2)

            with self.assertRaises(ValueError) as ctx:
                export_finalized_incomplete_draft(
                    state_path=state_path,
                    archive_candidates_dir=Path(tmpdir) / "archive_candidates",
                    confirm_export=False,
                )

            self.assertIn("run finalize-draft first", str(ctx.exception))

    def test_draft_export_refuses_gc_text_files_candidate_directory(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            state_path = self._finalized_incomplete_draft_state(tmpdir)

            with self.assertRaises(ValueError) as ctx:
                export_finalized_incomplete_draft(
                    state_path=state_path,
                    archive_candidates_dir=(
                        Path(__file__).resolve().parents[2]
                        / "GC TEXT FILES"
                        / "GC SUPPLEMENTARY MATERIALS"
                        / "GC DRAFTS"
                    ),
                    confirm_export=False,
                )

            self.assertIn("GC TEXT FILES", str(ctx.exception))

    def test_export_draft_parser_and_cli_dispatch(self) -> None:
        parser = cli.build_parser()
        args = parser.parse_args(["export-draft", "--state", "/tmp/state.json", "--confirm-export"])
        self.assertEqual("export-draft", args.command)
        self.assertEqual("/tmp/state.json", args.state)
        self.assertTrue(args.confirm_export)

        export_result = SimpleNamespace(
            source_transcript_path=Path("/tmp/draft_finalized_for_gc_drafts.md"),
            archive_candidate_path=Path("/tmp/2026-1-1 4-12-29-The_Big_Bang_Incomplete_Ollama_Autorunner_Draft.md"),
            export_report_path=Path("/tmp/export_reports/20260101T091300Z_draft_export.json"),
            source_sha256="a" * 64,
            archive_candidate_sha256="a" * 64,
            candidate_prepared=True,
            gc_text_files_write=False,
        )
        with mock.patch.object(
            cli,
            "export_finalized_incomplete_draft",
            return_value=export_result,
        ) as mocked_export:
            with redirect_stdout(io.StringIO()) as output:
                exit_code = cli.run_export_draft(args)

        self.assertEqual(0, exit_code)
        mocked_export.assert_called_once_with(state_path="/tmp/state.json", confirm_export=True)
        self.assertIn("incomplete draft export", output.getvalue())
        self.assertIn("intended manual archive category: GC DRAFTS", output.getvalue())


if __name__ == "__main__":
    unittest.main()
