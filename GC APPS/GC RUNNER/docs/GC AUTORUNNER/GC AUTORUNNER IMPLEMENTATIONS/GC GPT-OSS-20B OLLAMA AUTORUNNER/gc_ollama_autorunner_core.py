#!/usr/bin/env python3
"""Core helpers for the Grand Chronology Ollama Autorunner.

Implemented scope:
- Phase 1: local Ollama runtime probe.
- Phase 2: canonical prompt generation for prompts 1-34.
- Phase 3: staged draft transcript generation for prompts 1-34.
- Phase 4: automatic Prompt #35 submission.
- Phase 5: standalone transcript-contract and archive-boundary checks.
- Phase 6: guarded Markdown archive-candidate export outside GC TEXT FILES.
- Phase 7: local runtime stability hardening.
- Phase 8: reasoning-effort control and default thought preservation.

This module does not update spreadsheets or the SQLite index.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timezone
from email.utils import format_datetime
from pathlib import Path
from typing import Any, Callable, Iterable, Sequence
from zoneinfo import ZoneInfo

DEFAULT_MODEL = "gpt-oss:20b"
DEFAULT_OLLAMA_HOST = "http://localhost:11434"
DEFAULT_OLLAMA_API_ENDPOINT = f"{DEFAULT_OLLAMA_HOST}/api"
DEFAULT_TIMEOUT_SECONDS = 3.0
DEFAULT_CHAT_TIMEOUT_SECONDS = 600.0
DEFAULT_CONTEXT_POLICY = "full-conversation"
DEFAULT_EMPTY_RESPONSE_RETRIES = 2
DEFAULT_PHASE3_RESOURCE_PROFILE = "compact"
DEFAULT_PHASE3_NUM_CTX = 4096
DEFAULT_PHASE3_NUM_PREDICT = 512
DEFAULT_PILOT_PROMPT_COUNT = 10
DEFAULT_REASONING_EFFORT = "high"
SUPPORTED_REASONING_EFFORTS = ("low", "medium", "high")
DEFAULT_THOUGHT_CAPTURE_POLICY = "enabled"
DEFAULT_THOUGHT_SOURCE = "ollama_message_thinking"
HIGH_LOAD_NUM_CTX_THRESHOLD = 16384
LOW_MEMORY_WARNING_BYTES = 18 * 1024 * 1024 * 1024
LOW_MEMORY_HOST_BYTES = 18 * 1024 * 1024 * 1024
FREE_MEMORY_WARNING_PERCENT = 25.0
FREE_MEMORY_ABORT_PERCENT = 15.0
LLAMA_RSS_WARNING_BYTES = int(9 * 1024 * 1024 * 1024)
LLAMA_RSS_ABORT_BYTES = int(10.5 * 1024 * 1024 * 1024)
COMPRESSOR_WARNING_FRACTION = 0.08
COMPRESSOR_ABORT_FRACTION = 0.12
SWAPOUT_WARNING_DELTA_BYTES = 128 * 1024 * 1024
SWAPOUT_ABORT_DELTA_BYTES = 512 * 1024 * 1024
PHASE3_PROMPT_COUNT = 34
PROMPT35_INDEX = 35
PROMPT35_CANDIDATE_FILENAME = "prompt_35_candidate.md"
PROMPT35_SUMMARY_REQUEST = "Could you please provide a summary of this conversation?"
DRAFT_FINALIZED_FILENAME = "draft_finalized_for_gc_drafts.md"
DRAFT_FINALIZATION_REPORT_FILENAME = "draft_finalization.json"
SAFETY_ABORT_REPORT_FILENAME = "safety_abort.json"
HOST_SAFETY_SAMPLES_FILENAME = "host_safety_samples.json"
DEFAULT_INCOMPLETE_DRAFT_INTERRUPTION_NOTE = (
    "The run stopped before completion during local Ollama inference."
)
DEFAULT_PROFILE_HISTORY_NOTE = (
    "Not fully reconstructed from state; the final active resource profile and options are recorded below."
)
DEFAULT_PROMPT35_USER_NAME = "John Blattner"
DEFAULT_PROMPT35_TIME_ZONE = "America/New_York"
DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"
RUNS_SUBDIR = "runs"
ARCHIVE_CANDIDATES_SUBDIR = "archive_candidates"
DEFAULT_ARCHIVE_CANDIDATES_DIR = DEFAULT_OUTPUT_DIR / ARCHIVE_CANDIDATES_SUBDIR
PROJECT_ROOT = Path(__file__).resolve().parents[2]
GC_TEXT_FILES_DIR = PROJECT_ROOT / "GC TEXT FILES"
EXPORT_REPORTS_SUBDIR = "export_reports"
FAILURE_HISTORY_SUBDIR = "failure_history"
OLLAMA_EXECUTABLE_FALLBACK_PATHS: tuple[Path, ...] = (
    Path("/opt/homebrew/opt/ollama/bin/ollama"),
    Path("/opt/homebrew/bin/ollama"),
    Path("/usr/local/bin/ollama"),
)

LOCAL_OLLAMA_HOSTS = {"localhost", "127.0.0.1", "::1"}

CANONICAL_PROMPT_TEMPLATES: tuple[str, ...] = (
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

STANDALONE_LOWERCASE_X_RE = re.compile(r"(?<![\w-])x(?![\w-])")


class PromptGenerationError(ValueError):
    """Raised when a topic or prompt sequence is invalid."""


class OllamaChatError(RuntimeError):
    """Raised when a local Ollama chat call fails."""


class HostSafetyError(OllamaChatError):
    """Raised when host-resource safety controls abort local generation."""


@dataclass(frozen=True)
class PromptValidationResult:
    """Validation result for generated Grand Chronology prompts."""

    valid: bool
    prompt_count: int
    fingerprint: str
    errors: tuple[str, ...] = ()


@dataclass(frozen=True)
class RuntimeProbeResult:
    """Result of a non-destructive Ollama runtime probe."""

    model: str
    api_endpoint: str
    tags_url: str
    ollama_installed: bool
    ollama_executable: str | None
    service_reachable: bool
    model_available: bool
    local_endpoint: bool
    models: tuple[str, ...] = ()
    errors: tuple[str, ...] = ()

    @property
    def ready(self) -> bool:
        """Return True when the local service and requested model are available."""

        return self.service_reachable and self.model_available


@dataclass(frozen=True)
class ResourceProfile:
    """Named local Ollama generation settings for predictable memory use."""

    name: str
    num_ctx: int
    num_predict: int
    description: str


RESOURCE_PROFILES: dict[str, ResourceProfile] = {
    "compact": ResourceProfile(
        name="compact",
        num_ctx=DEFAULT_PHASE3_NUM_CTX,
        num_predict=DEFAULT_PHASE3_NUM_PREDICT,
        description="Lowest-memory default for 16 GB-class local systems.",
    ),
    "light": ResourceProfile(
        name="light",
        num_ctx=8192,
        num_predict=1024,
        description="Short controlled-pilot profile after compact passes.",
    ),
    "standard": ResourceProfile(
        name="standard",
        num_ctx=16384,
        num_predict=2048,
        description="Former safe profile; standard 16k context with elevated 16 GB host risk.",
    ),
    "expanded": ResourceProfile(
        name="expanded",
        num_ctx=32768,
        num_predict=3072,
        description="Former balanced profile; larger context window with higher memory pressure.",
    ),
    "stress": ResourceProfile(
        name="stress",
        num_ctx=65536,
        num_predict=4096,
        description="Former high profile; stress-test settings, not routine 16 GB use.",
    ),
}

LEGACY_RESOURCE_PROFILE_ALIASES: dict[str, str] = {
    "safe": "standard",
    "balanced": "expanded",
    "high": "stress",
}

HOST_RISK_RESOURCE_PROFILES = frozenset({"standard", "expanded", "stress"})


@dataclass(frozen=True)
class ChatExchange:
    """A user prompt and final assistant response from a Phase 3 run."""

    index: int
    user_prompt: str
    assistant_response: str
    submitted_at_utc: str | None = None
    captured_at_utc: str | None = None
    thoughts: tuple[str, ...] = ()
    reasoning_effort: str | None = None


@dataclass(frozen=True)
class OllamaChatResponse:
    """Final content and available thinking text from one Ollama chat call."""

    content: str
    thoughts: tuple[str, ...] = ()


@dataclass(frozen=True)
class DraftTranscriptResult:
    """Result of a staged Phase 3 transcript draft."""

    topic: str
    model: str
    api_endpoint: str
    context_policy: str
    prompt_count: int
    prompt_fingerprint: str
    run_id: str
    run_dir: Path
    transcript_path: Path
    metadata_path: Path
    state_path: Path
    started_at_utc: str
    completed_at_utc: str
    exchanges: tuple[ChatExchange, ...]
    failure_metadata_path: Path | None = None
    status: str = "completed"
    resource_profile: str = DEFAULT_PHASE3_RESOURCE_PROFILE
    ollama_options: dict[str, int] | None = None
    reasoning_effort: str = DEFAULT_REASONING_EFFORT


@dataclass(frozen=True)
class Phase4SubmissionResult:
    """Result of submitting Prompt #35 and capturing the summary response."""

    topic: str
    model: str
    api_endpoint: str
    context_policy: str
    prompt_count: int
    assistant_response_count: int
    prompt_35: str
    prompt_35_path: Path
    prompt_35_fingerprint: str
    run_id: str
    run_dir: Path
    transcript_path: Path
    metadata_path: Path
    state_path: Path
    submitted_at_utc: str
    completed_at_utc: str
    exchanges: tuple[ChatExchange, ...]
    failure_metadata_path: Path | None = None
    resource_profile: str = DEFAULT_PHASE3_RESOURCE_PROFILE
    ollama_options: dict[str, int] | None = None
    reasoning_effort: str = DEFAULT_REASONING_EFFORT


@dataclass(frozen=True)
class ArchiveExportResult:
    """Result of planning or preparing a Phase 6 Markdown archive candidate."""

    source_transcript_path: Path
    archive_candidate_path: Path
    export_report_path: Path | None
    source_sha256: str
    archive_candidate_sha256: str | None
    candidate_prepared: bool
    gc_text_files_write: bool
    manual_archive_placement_required: bool
    manual_archive_category_required: bool


@dataclass(frozen=True)
class DraftFinalizationResult:
    """Result of finalizing an incomplete staged draft for later GC DRAFTS review."""

    topic: str
    completed_prompt_count: int
    next_prompt: int | None
    finalized_transcript_path: Path
    finalization_report_path: Path
    state_path: Path
    source_transcript_path: Path
    final_prompt: str
    final_prompt_fingerprint: str
    final_summary: str
    final_summary_fingerprint: str
    final_summary_thoughts: tuple[str, ...]
    finalization_model_call: bool
    finalization_summary_source: str
    timestamp_utc: str
    source_sha256: str
    finalized_sha256: str
    gc_text_files_write: bool


@dataclass(frozen=True)
class Phase3RunPaths:
    """Stable output paths for one structured Phase 3 run."""

    run_id: str
    run_dir: Path
    transcript_path: Path
    metadata_path: Path
    state_path: Path
    failure_metadata_path: Path


@dataclass(frozen=True)
class HostTelemetryRecorder:
    """Run-local host telemetry recorder for generation and finalization paths."""

    path: Path
    phase: str
    run_id: str
    topic: str
    resource_profile: str
    ollama_options: dict[str, int]
    reasoning_effort: str


@dataclass(frozen=True)
class HostResourceSnapshot:
    """A read-only sample of host memory state used for safety decisions."""

    total_memory_bytes: int | None = None
    page_size_bytes: int | None = None
    free_memory_percent: float | None = None
    pages_throttled: int | None = None
    pages_occupied_by_compressor: int | None = None
    swapouts: int | None = None
    llama_server_rss_bytes: int | None = None


@dataclass(frozen=True)
class HostSafetyAssessment:
    """Safety evaluation for one host-resource sample."""

    stage: str
    warnings: tuple[str, ...] = ()
    abort_reasons: tuple[str, ...] = ()

    @property
    def should_abort(self) -> bool:
        """Return True when generation should stop before another model call."""

        return bool(self.abort_reasons)


@dataclass(frozen=True)
class ModelUnloadResult:
    """Result of a best-effort local Ollama model unload request."""

    requested: bool
    succeeded: bool
    method: str
    detail: str


def normalize_topic(topic: str) -> str:
    """Return a stripped topic suitable for deterministic prompt generation."""

    if topic is None:
        raise PromptGenerationError("Topic is required.")
    normalized = topic.strip()
    if not normalized:
        raise PromptGenerationError("Topic must not be empty.")
    if any(ch in normalized for ch in "\r\n"):
        raise PromptGenerationError("Topic must be a single line.")
    return normalized


def normalize_single_line_value(value: str, field_name: str) -> str:
    """Return a stripped single-line metadata value."""

    if value is None:
        raise ValueError(f"{field_name} is required.")
    normalized = str(value).strip()
    if not normalized:
        raise ValueError(f"{field_name} must not be empty.")
    if any(ch in normalized for ch in "\r\n"):
        raise ValueError(f"{field_name} must be a single line.")
    return normalized


def normalize_optional_single_line_value(value: str | None, field_name: str) -> str | None:
    """Return a stripped optional single-line metadata value."""

    if value is None:
        return None
    normalized = str(value).strip()
    if not normalized:
        return None
    if any(ch in normalized for ch in "\r\n"):
        raise ValueError(f"{field_name} must be a single line.")
    return normalized


def require_supported_model(model: str, phase: str) -> str:
    """Return the sole supported model or raise for unsupported model use."""

    normalized_model = normalize_single_line_value(model, "model")
    if normalized_model != DEFAULT_MODEL:
        raise ValueError(f"{phase} supports only {DEFAULT_MODEL}; received {normalized_model}.")
    return normalized_model


def normalize_reasoning_effort(value: str | None = DEFAULT_REASONING_EFFORT) -> str:
    """Return a supported gpt-oss reasoning effort level."""

    normalized = normalize_single_line_value(value or DEFAULT_REASONING_EFFORT, "reasoning effort").lower()
    if normalized not in SUPPORTED_REASONING_EFFORTS:
        choices = ", ".join(SUPPORTED_REASONING_EFFORTS)
        raise ValueError(f"Unsupported reasoning effort: {normalized}. Supported values: {choices}.")
    return normalized


def substitute_topic(prompt_template: str, topic: str) -> str:
    """Substitute standalone lowercase ``x`` in a canonical prompt template."""

    normalized_topic = normalize_topic(topic)
    return STANDALONE_LOWERCASE_X_RE.sub(normalized_topic, prompt_template)


def generate_prompt_sequence(topic: str) -> tuple[str, ...]:
    """Generate canonical Grand Chronology prompts 1 through 34."""

    normalized_topic = normalize_topic(topic)
    return tuple(substitute_topic(template, normalized_topic) for template in CANONICAL_PROMPT_TEMPLATES)


def prompt_fingerprint(prompts: Sequence[str]) -> str:
    """Return a deterministic SHA-256 fingerprint for a prompt sequence."""

    payload = json.dumps(list(prompts), ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def file_sha256(path: Path) -> str:
    """Return a SHA-256 digest for a local file."""

    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_generated_prompt_sequence(prompts: Sequence[str], topic: str) -> PromptValidationResult:
    """Validate generated prompts against the canonical 1-34 sequence."""

    try:
        expected = generate_prompt_sequence(topic)
    except PromptGenerationError as exc:
        return PromptValidationResult(
            valid=False,
            prompt_count=len(prompts),
            fingerprint=prompt_fingerprint(prompts),
            errors=(str(exc),),
        )

    errors: list[str] = []
    if len(prompts) != len(expected):
        errors.append(f"Expected {len(expected)} prompts; found {len(prompts)}.")

    for index, expected_prompt in enumerate(expected, start=1):
        if index > len(prompts):
            errors.append(f"Prompt {index} is missing.")
            continue
        actual_prompt = prompts[index - 1]
        if actual_prompt != expected_prompt:
            errors.append(
                f"Prompt {index} does not match the canonical wording after topic substitution."
            )

    if len(prompts) > len(expected):
        for index in range(len(expected) + 1, len(prompts) + 1):
            errors.append(f"Prompt {index} is not part of the canonical 1-34 sequence.")

    return PromptValidationResult(
        valid=not errors,
        prompt_count=len(prompts),
        fingerprint=prompt_fingerprint(prompts),
        errors=tuple(errors),
    )


def normalize_ollama_api_endpoint(endpoint: str) -> str:
    """Normalize an Ollama host or API base URL to ``.../api``."""

    raw_endpoint = endpoint.strip() if endpoint else ""
    if not raw_endpoint:
        raise ValueError("Ollama endpoint must not be empty.")
    if "://" not in raw_endpoint:
        raw_endpoint = f"http://{raw_endpoint}"

    parsed = urllib.parse.urlparse(raw_endpoint)
    if parsed.scheme != "http":
        raise ValueError("Ollama endpoint must use local HTTP.")
    if not parsed.netloc:
        raise ValueError("Ollama endpoint must include a host.")

    path = parsed.path.rstrip("/")
    if path in ("", "/"):
        path = "/api"
    elif path != "/api":
        raise ValueError("Ollama endpoint must be a host root or an /api base URL.")

    normalized = parsed._replace(path=path, params="", query="", fragment="")
    return urllib.parse.urlunparse(normalized)


def is_local_ollama_endpoint(api_endpoint: str) -> bool:
    """Return True when the endpoint host is a local Ollama host."""

    parsed = urllib.parse.urlparse(api_endpoint)
    hostname = parsed.hostname
    return hostname in LOCAL_OLLAMA_HOSTS


def ollama_tags_url(api_endpoint: str) -> str:
    """Return the Ollama native API tags URL for an API endpoint."""

    return f"{api_endpoint.rstrip('/')}/tags"


def ollama_chat_url(api_endpoint: str) -> str:
    """Return the Ollama native API chat URL for an API endpoint."""

    return f"{api_endpoint.rstrip('/')}/chat"


def _read_response_bytes(response: Any) -> bytes:
    data = response.read()
    if isinstance(data, bytes):
        return data
    return str(data).encode("utf-8")


def _extract_model_names(payload: object) -> tuple[str, ...]:
    if not isinstance(payload, dict):
        return ()
    models = payload.get("models")
    if not isinstance(models, list):
        return ()

    names: list[str] = []
    for entry in models:
        if not isinstance(entry, dict):
            continue
        for key in ("name", "model"):
            value = entry.get(key)
            if isinstance(value, str) and value:
                names.append(value)
                break
    return tuple(dict.fromkeys(names))


def probe_ollama_runtime(
    model: str = DEFAULT_MODEL,
    endpoint: str = DEFAULT_OLLAMA_API_ENDPOINT,
    timeout: float = DEFAULT_TIMEOUT_SECONDS,
    *,
    urlopen: Callable[..., Any] = urllib.request.urlopen,
    which: Callable[[str], str | None] = shutil.which,
) -> RuntimeProbeResult:
    """Probe local Ollama availability without submitting any prompts."""

    model = require_supported_model(model, "runtime probe")
    executable = which("ollama")
    errors: list[str] = []

    try:
        api_endpoint = normalize_ollama_api_endpoint(endpoint)
    except ValueError as exc:
        return RuntimeProbeResult(
            model=model,
            api_endpoint=endpoint,
            tags_url="",
            ollama_installed=bool(executable),
            ollama_executable=executable,
            service_reachable=False,
            model_available=False,
            local_endpoint=False,
            errors=(str(exc),),
        )

    local_endpoint = is_local_ollama_endpoint(api_endpoint)
    tags_url = ollama_tags_url(api_endpoint)
    if not local_endpoint:
        return RuntimeProbeResult(
            model=model,
            api_endpoint=api_endpoint,
            tags_url=tags_url,
            ollama_installed=bool(executable),
            ollama_executable=executable,
            service_reachable=False,
            model_available=False,
            local_endpoint=False,
            errors=("Ollama endpoint must be local; no remote fallback is permitted.",),
        )

    request = urllib.request.Request(tags_url, headers={"Accept": "application/json"}, method="GET")
    try:
        response = urlopen(request, timeout=timeout)
        with response:
            status = getattr(response, "status", 200)
            if isinstance(status, int) and status >= 400:
                raise urllib.error.HTTPError(tags_url, status, "Ollama tags request failed.", {}, None)
            data = _read_response_bytes(response)
    except (TimeoutError, urllib.error.URLError, OSError, ValueError) as exc:
        errors.append(f"Ollama service is not reachable at {tags_url}: {exc}")
        return RuntimeProbeResult(
            model=model,
            api_endpoint=api_endpoint,
            tags_url=tags_url,
            ollama_installed=bool(executable),
            ollama_executable=executable,
            service_reachable=False,
            model_available=False,
            local_endpoint=True,
            errors=tuple(errors),
        )

    try:
        payload = json.loads(data.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        errors.append(f"Ollama tags response was not valid JSON: {exc}")
        return RuntimeProbeResult(
            model=model,
            api_endpoint=api_endpoint,
            tags_url=tags_url,
            ollama_installed=True,
            ollama_executable=executable,
            service_reachable=True,
            model_available=False,
            local_endpoint=True,
            errors=tuple(errors),
        )

    models = _extract_model_names(payload)
    model_available = model in models
    if not model_available:
        errors.append(f"Required local model is not available: {model}")

    return RuntimeProbeResult(
        model=model,
        api_endpoint=api_endpoint,
        tags_url=tags_url,
        ollama_installed=True,
        ollama_executable=executable,
        service_reachable=True,
        model_available=model_available,
        local_endpoint=True,
        models=models,
        errors=tuple(errors),
    )


def _yes_no(value: bool) -> str:
    return "yes" if value else "no"


def format_runtime_probe_report(result: RuntimeProbeResult) -> str:
    """Format a concise, non-destructive runtime probe report."""

    executable = result.ollama_executable if result.ollama_executable else "not found on PATH"
    lines = [
        "Grand Chronology Ollama Autorunner runtime probe",
        f"ollama installation detected: {_yes_no(result.ollama_installed)}",
        f"ollama executable on PATH: {_yes_no(bool(result.ollama_executable))} ({executable})",
        f"ollama service reachable: {_yes_no(result.service_reachable)}",
        f"runtime endpoint: {result.api_endpoint}",
        f"native API tags endpoint: {result.tags_url or 'unavailable'}",
        f"supported model: {result.model}",
        f"model available: {_yes_no(result.model_available)}",
        f"local endpoint: {_yes_no(result.local_endpoint)}",
        f"ready for future model-call phases: {_yes_no(result.ready)}",
        "Grand Chronology prompts sent: no",
        "transcripts generated: no",
    ]
    if result.models:
        lines.append("local models detected: " + ", ".join(result.models))
    if result.errors:
        lines.append("errors:")
        lines.extend(f"- {error}" for error in result.errors)
    return "\n".join(lines)


def format_prompt_sequence(prompts: Iterable[str]) -> str:
    """Format prompts as a numbered plain-text list."""

    return "\n".join(f"{index}. {prompt}" for index, prompt in enumerate(prompts, start=1))


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _coerce_utc_datetime(value: datetime | None) -> datetime:
    if value is None:
        return datetime.now(timezone.utc).replace(microsecond=0)
    if value.tzinfo is None:
        value = value.replace(tzinfo=timezone.utc)
    return value.astimezone(timezone.utc).replace(microsecond=0)


def _ordinal_day(day: int) -> str:
    if 10 <= day % 100 <= 20:
        suffix = "th"
    else:
        suffix = {1: "st", 2: "nd", 3: "rd"}.get(day % 10, "th")
    return f"{day}{suffix}"


def _format_utc_offset(dt: datetime) -> str:
    raw = dt.strftime("%z")
    if len(raw) != 5:
        return raw
    return f"{raw[:3]}:{raw[3:]}"


def build_prompt35_timestamp_line(
    *,
    now: datetime | None = None,
    time_zone: str = DEFAULT_PROMPT35_TIME_ZONE,
) -> tuple[str, str]:
    """Build the canonical Prompt #35 timestamp line and UTC ISO timestamp."""

    utc_dt = _coerce_utc_datetime(now)
    local_dt = utc_dt.astimezone(ZoneInfo(time_zone))
    human = (
        f"{local_dt.strftime('%A')}, {local_dt.strftime('%B')} "
        f"{_ordinal_day(local_dt.day)}, {local_dt.year} at "
        f"{local_dt.strftime('%H:%M:%S')} {local_dt.tzname()} "
        f"({_format_utc_offset(local_dt)})"
    )
    iso_utc = utc_dt.isoformat().replace("+00:00", "Z")
    unix_timestamp = int(utc_dt.timestamp())
    line = (
        f"TIMESTAMP: {human} - RFC 2822: {format_datetime(local_dt)} - "
        f"ISO 8601: {iso_utc} - UNIX TIMESTAMP: {unix_timestamp} - "
        f"[TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - "
        f"{PROMPT35_SUMMARY_REQUEST}"
    )
    return line, iso_utc


def _timestamp_for_filename(utc_iso: str) -> str:
    return utc_iso.replace("-", "").replace(":", "").replace("Z", "Z")


def _path_is_relative_to(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
        return True
    except ValueError:
        return False


def _require_not_gc_text_files(path: Path) -> None:
    if _path_is_relative_to(path, GC_TEXT_FILES_DIR):
        raise ValueError("Operational files must not be read from or written under GC TEXT FILES.")


def build_ollama_chat_options(
    *,
    num_ctx: int | None = None,
    num_predict: int | None = None,
) -> dict[str, int]:
    """Build validated Ollama chat options for local Phase 3 calls."""

    options: dict[str, int] = {}
    if num_ctx is not None:
        if not isinstance(num_ctx, int) or num_ctx <= 0:
            raise ValueError("num_ctx must be a positive integer.")
        options["num_ctx"] = num_ctx
    if num_predict is not None:
        if not isinstance(num_predict, int) or num_predict <= 0:
            raise ValueError("num_predict must be a positive integer.")
        options["num_predict"] = num_predict
    return options


def get_resource_profile(name: str | None = None) -> ResourceProfile:
    """Return a named canonical resource profile."""

    profile_name = (name or DEFAULT_PHASE3_RESOURCE_PROFILE).strip()
    try:
        return RESOURCE_PROFILES[profile_name]
    except KeyError as exc:
        choices = ", ".join(sorted(RESOURCE_PROFILES))
        raise ValueError(f"Unsupported resource profile: {profile_name}. Supported profiles: {choices}") from exc


def is_legacy_resource_profile(name: str | None) -> bool:
    """Return True when a profile name belongs to a preserved historical standard."""

    return bool(name and name.strip() in LEGACY_RESOURCE_PROFILE_ALIASES)


def legacy_resource_profile_message(name: str) -> str:
    """Return a clear message for a legacy resource profile."""

    replacement = LEGACY_RESOURCE_PROFILE_ALIASES[name]
    return (
        f"State uses legacy resource profile '{name}'. "
        f"Select an explicit new profile, such as '{replacement}', before submitting another model call."
    )


def _state_ollama_options(state: dict[str, Any]) -> dict[str, int] | None:
    raw_options = state.get("ollama_options")
    if not isinstance(raw_options, dict):
        return None
    options: dict[str, int] = {}
    for key in ("num_ctx", "num_predict"):
        value = raw_options.get(key)
        if isinstance(value, int):
            options[key] = value
    return options or None


def _state_reasoning_effort(state: dict[str, Any]) -> str:
    value = state.get("reasoning_effort")
    if isinstance(value, str) and value.strip():
        return normalize_reasoning_effort(value)
    return DEFAULT_REASONING_EFFORT


def _state_resource_profile(state: dict[str, Any]) -> str | None:
    value = state.get("resource_profile")
    if isinstance(value, str) and value.strip():
        return value.strip()
    return None


def resolve_ollama_generation_settings(
    *,
    resource_profile: str | None = DEFAULT_PHASE3_RESOURCE_PROFILE,
    num_ctx: int | None = None,
    num_predict: int | None = None,
    fallback_options: dict[str, int] | None = None,
    fallback_resource_profile: str | None = None,
) -> tuple[str, dict[str, int]]:
    """Resolve profile defaults, state defaults, and explicit CLI overrides."""

    if fallback_options is not None and resource_profile is None:
        if is_legacy_resource_profile(fallback_resource_profile):
            raise ValueError(legacy_resource_profile_message(str(fallback_resource_profile)))
        base_options = build_ollama_chat_options(
            num_ctx=fallback_options.get("num_ctx"),
            num_predict=fallback_options.get("num_predict"),
        )
        profile_name = fallback_resource_profile or "state-options"
    else:
        profile = get_resource_profile(resource_profile)
        base_options = build_ollama_chat_options(
            num_ctx=profile.num_ctx,
            num_predict=profile.num_predict,
        )
        profile_name = profile.name

    resolved_num_ctx = num_ctx if num_ctx is not None else base_options.get("num_ctx")
    resolved_num_predict = (
        num_predict if num_predict is not None else base_options.get("num_predict")
    )
    resolved_options = build_ollama_chat_options(
        num_ctx=resolved_num_ctx,
        num_predict=resolved_num_predict,
    )
    if resolved_options != base_options:
        profile_name = f"{profile_name}+custom"
    return profile_name, resolved_options


def format_ollama_options(options: dict[str, int] | None) -> str:
    """Format Ollama options for concise CLI and metadata display."""

    return ", ".join(f"{key}={value}" for key, value in sorted((options or {}).items())) or "NONE"


def thought_block_count(exchanges: Sequence[ChatExchange]) -> int:
    """Return the number of captured transcript thought blocks."""

    return sum(len(exchange.thoughts) for exchange in exchanges)


def system_memory_bytes() -> int | None:
    """Return total system memory in bytes when available."""

    try:
        page_size = os.sysconf("SC_PAGE_SIZE")
        page_count = os.sysconf("SC_PHYS_PAGES")
    except (AttributeError, OSError, ValueError):
        return None
    if not isinstance(page_size, int) or not isinstance(page_count, int):
        return None
    if page_size <= 0 or page_count <= 0:
        return None
    return page_size * page_count


def format_bytes_gib(byte_count: int) -> str:
    """Format a byte count as GiB for resource warnings."""

    return f"{byte_count / (1024 ** 3):.1f} GiB"


def generation_setting_warnings(
    *,
    resource_profile: str,
    ollama_options: dict[str, int] | None,
    model: str = DEFAULT_MODEL,
    total_memory_bytes: int | None = None,
) -> tuple[str, ...]:
    """Return non-fatal warnings for high-pressure local generation settings."""

    options = dict(ollama_options or {})
    num_ctx = options.get("num_ctx")
    if not isinstance(num_ctx, int) or num_ctx < HIGH_LOAD_NUM_CTX_THRESHOLD:
        return ()

    memory_bytes = system_memory_bytes() if total_memory_bytes is None else total_memory_bytes
    warnings = [
        (
            f"resource profile '{resource_profile}' uses num_ctx={num_ctx} for {model}; "
            "this can create high memory pressure during long full-conversation runs."
        )
    ]
    if memory_bytes is not None and memory_bytes <= LOW_MEMORY_WARNING_BYTES:
        warnings.append(
            "detected system memory is about "
            f"{format_bytes_gib(memory_bytes)}; use --profile compact for controlled "
            "pilots on 16 GB-class systems."
        )
    return tuple(warnings)


def _run_text_command(args: Sequence[str], *, timeout: float = 2.0) -> str:
    """Run a lightweight read-only host command and return stdout text."""

    try:
        completed = subprocess.run(
            list(args),
            capture_output=True,
            check=False,
            text=True,
            timeout=timeout,
        )
    except (OSError, subprocess.SubprocessError):
        return ""
    return completed.stdout if isinstance(completed.stdout, str) else ""


def _parse_memory_pressure(text: str) -> tuple[int | None, float | None]:
    total_match = re.search(r"The system has\s+(\d+)", text)
    free_match = re.search(r"System-wide memory free percentage:\s+(\d+(?:\.\d+)?)%", text)
    total = int(total_match.group(1)) if total_match else None
    free = float(free_match.group(1)) if free_match else None
    return total, free


def _parse_vm_stat(text: str) -> dict[str, int]:
    parsed: dict[str, int] = {}
    page_size_match = re.search(r"page size of\s+(\d+)\s+bytes", text)
    if page_size_match:
        parsed["page_size_bytes"] = int(page_size_match.group(1))
    for line in text.splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        normalized_key = key.strip().strip('"').lower().replace(" ", "_").replace("-", "_")
        value_match = re.search(r"(\d+)", value.replace(".", ""))
        if value_match:
            parsed[normalized_key] = int(value_match.group(1))
    return parsed


def _parse_llama_server_rss_bytes(text: str) -> int | None:
    total_kib = 0
    for line in text.splitlines():
        if "llama-server" not in line:
            continue
        match = re.match(r"\s*(\d+)\s+", line)
        if match:
            total_kib += int(match.group(1))
    return total_kib * 1024 if total_kib else None


def sample_host_resources() -> HostResourceSnapshot:
    """Sample macOS host memory state with lightweight read-only commands."""

    pressure_text = _run_text_command(["memory_pressure"])
    vm_text = _run_text_command(["vm_stat"])
    ps_text = _run_text_command(["ps", "-axo", "rss=,args="])

    pressure_total, free_percent = _parse_memory_pressure(pressure_text)
    vm_values = _parse_vm_stat(vm_text)
    page_size = vm_values.get("page_size_bytes")
    total = pressure_total or system_memory_bytes()
    return HostResourceSnapshot(
        total_memory_bytes=total,
        page_size_bytes=page_size,
        free_memory_percent=free_percent,
        pages_throttled=vm_values.get("pages_throttled"),
        pages_occupied_by_compressor=vm_values.get("pages_occupied_by_compressor"),
        swapouts=vm_values.get("swapouts"),
        llama_server_rss_bytes=_parse_llama_server_rss_bytes(ps_text),
    )


def _bytes_from_pages(page_count: int | None, page_size: int | None) -> int | None:
    if page_count is None or page_size is None:
        return None
    return page_count * page_size


def _delta_bytes_from_pages(
    current: int | None,
    previous: int | None,
    page_size: int | None,
) -> int | None:
    if current is None or previous is None or page_size is None:
        return None
    return max(0, current - previous) * page_size


def host_resource_snapshot_payload(snapshot: HostResourceSnapshot | None) -> dict[str, Any] | None:
    """Return a JSON-safe representation of one host-resource sample."""

    if snapshot is None:
        return None
    compressor_bytes = _bytes_from_pages(
        snapshot.pages_occupied_by_compressor,
        snapshot.page_size_bytes,
    )
    return {
        "total_memory_bytes": snapshot.total_memory_bytes,
        "page_size_bytes": snapshot.page_size_bytes,
        "free_memory_percent": snapshot.free_memory_percent,
        "pages_throttled": snapshot.pages_throttled,
        "pages_occupied_by_compressor": snapshot.pages_occupied_by_compressor,
        "compressor_bytes": compressor_bytes,
        "swapouts": snapshot.swapouts,
        "llama_server_rss_bytes": snapshot.llama_server_rss_bytes,
    }


def evaluate_host_safety(
    *,
    snapshot: HostResourceSnapshot,
    stage: str,
    resource_profile: str,
    previous_snapshot: HostResourceSnapshot | None = None,
    allow_host_risk: bool = False,
) -> HostSafetyAssessment:
    """Evaluate whether another local model call should be allowed."""

    warnings: list[str] = []
    abort_reasons: list[str] = []
    total = snapshot.total_memory_bytes
    page_size = snapshot.page_size_bytes

    if (
        total is not None
        and total <= LOW_MEMORY_HOST_BYTES
        and resource_profile in HOST_RISK_RESOURCE_PROFILES
        and not allow_host_risk
    ):
        abort_reasons.append(
            f"resource profile '{resource_profile}' requires an explicit host-risk override "
            "on 16 GB-class systems"
        )

    if snapshot.free_memory_percent is not None:
        if snapshot.free_memory_percent < FREE_MEMORY_ABORT_PERCENT:
            abort_reasons.append(
                f"free memory is {snapshot.free_memory_percent:.1f}%, below the "
                f"{FREE_MEMORY_ABORT_PERCENT:.1f}% abort threshold"
            )
        elif snapshot.free_memory_percent < FREE_MEMORY_WARNING_PERCENT:
            warnings.append(
                f"free memory is {snapshot.free_memory_percent:.1f}%, below the "
                f"{FREE_MEMORY_WARNING_PERCENT:.1f}% warning threshold"
            )

    if snapshot.llama_server_rss_bytes is not None:
        if snapshot.llama_server_rss_bytes >= LLAMA_RSS_ABORT_BYTES:
            abort_reasons.append(
                "llama-server resident memory is "
                f"{format_bytes_gib(snapshot.llama_server_rss_bytes)}, above the "
                f"{format_bytes_gib(LLAMA_RSS_ABORT_BYTES)} abort threshold"
            )
        elif snapshot.llama_server_rss_bytes >= LLAMA_RSS_WARNING_BYTES:
            warnings.append(
                "llama-server resident memory is "
                f"{format_bytes_gib(snapshot.llama_server_rss_bytes)}, above the "
                f"{format_bytes_gib(LLAMA_RSS_WARNING_BYTES)} warning threshold"
            )

    compressor_bytes = _bytes_from_pages(snapshot.pages_occupied_by_compressor, page_size)
    if compressor_bytes is not None and total:
        compressor_fraction = compressor_bytes / total
        if compressor_fraction >= COMPRESSOR_ABORT_FRACTION:
            abort_reasons.append(
                f"memory compressor occupancy is {compressor_fraction:.1%}, above the "
                f"{COMPRESSOR_ABORT_FRACTION:.1%} abort threshold"
            )
        elif compressor_fraction >= COMPRESSOR_WARNING_FRACTION:
            warnings.append(
                f"memory compressor occupancy is {compressor_fraction:.1%}, above the "
                f"{COMPRESSOR_WARNING_FRACTION:.1%} warning threshold"
            )

    if previous_snapshot is not None:
        swapout_delta = _delta_bytes_from_pages(
            snapshot.swapouts,
            previous_snapshot.swapouts,
            page_size,
        )
        if swapout_delta is not None:
            if swapout_delta >= SWAPOUT_ABORT_DELTA_BYTES:
                abort_reasons.append(
                    "swapout growth since last sample is "
                    f"{format_bytes_gib(swapout_delta)}, above the "
                    f"{format_bytes_gib(SWAPOUT_ABORT_DELTA_BYTES)} abort threshold"
                )
            elif swapout_delta >= SWAPOUT_WARNING_DELTA_BYTES:
                warnings.append(
                    "swapout growth since last sample is "
                    f"{format_bytes_gib(swapout_delta)}, above the "
                    f"{format_bytes_gib(SWAPOUT_WARNING_DELTA_BYTES)} warning threshold"
                )
        if (
            snapshot.pages_throttled is not None
            and previous_snapshot.pages_throttled is not None
            and snapshot.pages_throttled > previous_snapshot.pages_throttled
        ):
            abort_reasons.append("pages throttled increased during local model execution")

    return HostSafetyAssessment(
        stage=stage,
        warnings=tuple(warnings),
        abort_reasons=tuple(abort_reasons),
    )


def safety_abort_report_path(paths: Phase3RunPaths) -> Path:
    """Return the run-local host-safety abort report path."""

    return paths.run_dir / SAFETY_ABORT_REPORT_FILENAME


def host_safety_samples_path(paths: Phase3RunPaths) -> Path:
    """Return the run-local host telemetry samples path."""

    return paths.run_dir / HOST_SAFETY_SAMPLES_FILENAME


def create_host_telemetry_recorder(
    *,
    paths: Phase3RunPaths,
    phase: str,
    topic: str,
    resource_profile: str,
    ollama_options: dict[str, int] | None,
    reasoning_effort: str,
) -> HostTelemetryRecorder:
    """Create a run-local host telemetry recorder descriptor."""

    return HostTelemetryRecorder(
        path=host_safety_samples_path(paths),
        phase=phase,
        run_id=paths.run_id,
        topic=normalize_topic(topic),
        resource_profile=resource_profile,
        ollama_options=dict(ollama_options or {}),
        reasoning_effort=normalize_reasoning_effort(reasoning_effort),
    )


def _empty_host_telemetry_payload(recorder: HostTelemetryRecorder) -> dict[str, Any]:
    return {
        "phase": recorder.phase,
        "observed_phases": [recorder.phase],
        "status": "active",
        "archive_status": "run-local host telemetry; not an official archived transcript",
        "run_id": recorder.run_id,
        "topic": recorder.topic,
        "resource_profile": recorder.resource_profile,
        "ollama_options": dict(recorder.ollama_options),
        "reasoning_effort": recorder.reasoning_effort,
        "samples": [],
        "unload_events": [],
        "gc_text_files_write": False,
        "created_at_utc": _utc_now_iso(),
        "updated_at_utc": None,
    }


def _read_host_telemetry_payload(recorder: HostTelemetryRecorder) -> dict[str, Any]:
    if not recorder.path.exists():
        return _empty_host_telemetry_payload(recorder)
    payload = _load_json_object(recorder.path)
    phases = payload.get("observed_phases")
    if not isinstance(phases, list):
        phases = []
    if recorder.phase not in phases:
        phases.append(recorder.phase)
    payload["observed_phases"] = phases
    if not isinstance(payload.get("samples"), list):
        payload["samples"] = []
    if not isinstance(payload.get("unload_events"), list):
        payload["unload_events"] = []
    payload["gc_text_files_write"] = False
    return payload


def _write_host_telemetry_payload(recorder: HostTelemetryRecorder, payload: dict[str, Any]) -> None:
    recorder.path.parent.mkdir(parents=True, exist_ok=True)
    payload["updated_at_utc"] = _utc_now_iso()
    recorder.path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def append_host_telemetry_sample(
    *,
    recorder: HostTelemetryRecorder | None,
    stage: str,
    snapshot: HostResourceSnapshot,
    assessment: HostSafetyAssessment | None,
    completed_prompt_count: int,
    previous_snapshot: HostResourceSnapshot | None = None,
) -> None:
    """Append a host-resource sample to the run-local telemetry report."""

    if recorder is None:
        return
    payload = _read_host_telemetry_payload(recorder)
    sample = {
        "sampled_at_utc": _utc_now_iso(),
        "phase": recorder.phase,
        "stage": stage,
        "completed_prompt_count": completed_prompt_count,
        "snapshot": host_resource_snapshot_payload(snapshot),
        "previous_snapshot": host_resource_snapshot_payload(previous_snapshot),
        "warnings": list(assessment.warnings) if assessment is not None else [],
        "abort_reasons": list(assessment.abort_reasons) if assessment is not None else [],
    }
    payload["samples"].append(sample)
    _write_host_telemetry_payload(recorder, payload)


def model_unload_result_payload(result: ModelUnloadResult) -> dict[str, Any]:
    """Return a JSON-safe representation of one model-unload attempt."""

    return {
        "requested": result.requested,
        "succeeded": result.succeeded,
        "method": result.method,
        "detail": result.detail,
        "recorded_at_utc": _utc_now_iso(),
    }


def append_model_unload_event(
    *,
    recorder: HostTelemetryRecorder | None,
    result: ModelUnloadResult,
    stage: str,
    completed_prompt_count: int,
    post_unload_snapshot: HostResourceSnapshot | None = None,
    post_unload_assessment: HostSafetyAssessment | None = None,
) -> dict[str, Any]:
    """Append one model-unload event to telemetry and return its JSON payload."""

    event = model_unload_result_payload(result)
    if recorder is not None:
        event["phase"] = recorder.phase
    event["stage"] = stage
    event["completed_prompt_count"] = completed_prompt_count
    if post_unload_snapshot is not None:
        event["post_unload_snapshot"] = host_resource_snapshot_payload(post_unload_snapshot)
    if post_unload_assessment is not None:
        event["post_unload_warnings"] = list(post_unload_assessment.warnings)
        event["post_unload_abort_reasons"] = list(post_unload_assessment.abort_reasons)
    if recorder is not None:
        payload = _read_host_telemetry_payload(recorder)
        payload["unload_events"].append(event)
        _write_host_telemetry_payload(recorder, payload)
    return event


def persist_model_unload_to_snapshots(
    *,
    paths: Phase3RunPaths,
    unload_event: dict[str, Any],
    telemetry_recorder: HostTelemetryRecorder | None = None,
) -> None:
    """Persist unload evidence into current metadata/state sidecars when present."""

    for path in (paths.metadata_path, paths.state_path):
        if not path.exists():
            continue
        payload = _load_json_object(path)
        payload["model_unload"] = dict(unload_event)
        if telemetry_recorder is not None:
            payload["host_safety_samples_path"] = str(telemetry_recorder.path)
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def unload_model_with_telemetry(
    *,
    paths: Phase3RunPaths,
    model: str,
    completed_prompt_count: int,
    resource_profile: str,
    allow_host_risk: bool,
    telemetry_recorder: HostTelemetryRecorder | None,
    host_safety_monitor_enabled: bool,
    host_resource_sampler: Callable[[], HostResourceSnapshot],
    previous_snapshot: HostResourceSnapshot | None,
    progress_callback: Callable[[str], None] | None,
    which: Callable[[str], str | None],
    run_command: Callable[..., Any],
) -> dict[str, Any]:
    """Unload the local model and persist run-local telemetry around that attempt."""

    before_unload_snapshot: HostResourceSnapshot | None = None
    before_unload_assessment: HostSafetyAssessment | None = None
    after_unload_snapshot: HostResourceSnapshot | None = None
    after_unload_assessment: HostSafetyAssessment | None = None
    if telemetry_recorder is not None and host_safety_monitor_enabled:
        before_unload_snapshot = host_resource_sampler()
        before_unload_assessment = evaluate_host_safety(
            snapshot=before_unload_snapshot,
            previous_snapshot=previous_snapshot,
            stage="before unload",
            resource_profile=resource_profile,
            allow_host_risk=allow_host_risk,
        )
        append_host_telemetry_sample(
            recorder=telemetry_recorder,
            stage="before unload",
            snapshot=before_unload_snapshot,
            previous_snapshot=previous_snapshot,
            assessment=before_unload_assessment,
            completed_prompt_count=completed_prompt_count,
        )

    unload_result = unload_ollama_model(
        model=model,
        which=which,
        run_command=run_command,
    )
    if unload_result.requested and progress_callback is not None:
        progress_callback(
            "model unload: "
            + ("succeeded" if unload_result.succeeded else "failed")
            + f" via {unload_result.method}"
        )

    if telemetry_recorder is not None and host_safety_monitor_enabled:
        after_unload_snapshot = host_resource_sampler()
        after_unload_assessment = evaluate_host_safety(
            snapshot=after_unload_snapshot,
            previous_snapshot=before_unload_snapshot,
            stage="after unload",
            resource_profile=resource_profile,
            allow_host_risk=allow_host_risk,
        )
        append_host_telemetry_sample(
            recorder=telemetry_recorder,
            stage="after unload",
            snapshot=after_unload_snapshot,
            previous_snapshot=before_unload_snapshot,
            assessment=after_unload_assessment,
            completed_prompt_count=completed_prompt_count,
        )

    unload_event = append_model_unload_event(
        recorder=telemetry_recorder,
        result=unload_result,
        stage="model unload",
        completed_prompt_count=completed_prompt_count,
        post_unload_snapshot=after_unload_snapshot,
        post_unload_assessment=after_unload_assessment,
    )
    persist_model_unload_to_snapshots(
        paths=paths,
        unload_event=unload_event,
        telemetry_recorder=telemetry_recorder,
    )
    return unload_event


def write_safety_abort_report(
    *,
    paths: Phase3RunPaths,
    stage: str,
    assessment: HostSafetyAssessment,
    snapshot: HostResourceSnapshot,
    previous_snapshot: HostResourceSnapshot | None,
    resource_profile: str,
    ollama_options: dict[str, int] | None,
    reasoning_effort: str,
    completed_prompt_count: int,
) -> Path:
    """Write a run-local report for a host-safety abort."""

    report_path = safety_abort_report_path(paths)
    payload = {
        "phase": "Host Safety Abort",
        "status": "safety-aborted",
        "archive_status": "run-local safety report; not an official archived transcript",
        "stage": stage,
        "completed_prompt_count": completed_prompt_count,
        "resource_profile": resource_profile,
        "ollama_options": dict(ollama_options or {}),
        "reasoning_effort": normalize_reasoning_effort(reasoning_effort),
        "warnings": list(assessment.warnings),
        "abort_reasons": list(assessment.abort_reasons),
        "snapshot": host_resource_snapshot_payload(snapshot),
        "previous_snapshot": host_resource_snapshot_payload(previous_snapshot),
        "gc_text_files_write": False,
        "written_at_utc": _utc_now_iso(),
    }
    report_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return report_path


def resolve_ollama_executable(
    *,
    which: Callable[[str], str | None] = shutil.which,
    fallback_paths: Sequence[Path | str] = OLLAMA_EXECUTABLE_FALLBACK_PATHS,
) -> tuple[str | None, str]:
    """Resolve the Ollama CLI from PATH first, then known local install paths."""

    executable = which("ollama")
    if executable:
        return executable, "PATH"
    for fallback in fallback_paths:
        candidate = Path(fallback).expanduser()
        if candidate.is_file() and os.access(candidate, os.X_OK):
            return str(candidate), str(candidate)
    return None, "not found"


def unload_ollama_model(
    *,
    model: str = DEFAULT_MODEL,
    timeout: float = 30.0,
    which: Callable[[str], str | None] = shutil.which,
    run_command: Callable[..., Any] = subprocess.run,
    fallback_paths: Sequence[Path | str] = OLLAMA_EXECUTABLE_FALLBACK_PATHS,
) -> ModelUnloadResult:
    """Best-effort unload for the local Ollama model without submitting a prompt."""

    model = require_supported_model(model, "model unload")
    executable, executable_source = resolve_ollama_executable(
        which=which,
        fallback_paths=fallback_paths,
    )
    if not executable:
        return ModelUnloadResult(
            requested=False,
            succeeded=False,
            method="ollama stop",
            detail="ollama executable not found on PATH or known fallback paths; unload not requested",
        )
    try:
        completed = run_command(
            [executable, "stop", model],
            capture_output=True,
            check=False,
            text=True,
            timeout=timeout,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        return ModelUnloadResult(
            requested=True,
            succeeded=False,
            method=f"ollama stop ({executable_source})",
            detail=f"unload command failed: {exc}",
        )
    returncode = getattr(completed, "returncode", 1)
    stdout = getattr(completed, "stdout", "") or ""
    stderr = getattr(completed, "stderr", "") or ""
    detail = (stdout + "\n" + stderr).strip()
    return ModelUnloadResult(
        requested=True,
        succeeded=returncode == 0,
        method=f"ollama stop ({executable_source})",
        detail=detail or f"ollama stop exited with status {returncode}",
    )


def _emit_host_safety_warnings(
    *,
    assessment: HostSafetyAssessment,
    progress_callback: Callable[[str], None] | None,
) -> None:
    if progress_callback is None:
        return
    for warning in assessment.warnings:
        progress_callback(f"warning: host safety {assessment.stage}: {warning}")


def _check_host_safety_or_abort(
    *,
    paths: Phase3RunPaths,
    stage: str,
    resource_profile: str,
    ollama_options: dict[str, int] | None,
    reasoning_effort: str,
    completed_prompt_count: int,
    previous_snapshot: HostResourceSnapshot | None,
    allow_host_risk: bool,
    host_resource_sampler: Callable[[], HostResourceSnapshot],
    progress_callback: Callable[[str], None] | None,
    telemetry_recorder: HostTelemetryRecorder | None = None,
) -> HostResourceSnapshot:
    snapshot = host_resource_sampler()
    assessment = evaluate_host_safety(
        snapshot=snapshot,
        previous_snapshot=previous_snapshot,
        stage=stage,
        resource_profile=resource_profile,
        allow_host_risk=allow_host_risk,
    )
    _emit_host_safety_warnings(
        assessment=assessment,
        progress_callback=progress_callback,
    )
    append_host_telemetry_sample(
        recorder=telemetry_recorder,
        stage=stage,
        snapshot=snapshot,
        previous_snapshot=previous_snapshot,
        assessment=assessment,
        completed_prompt_count=completed_prompt_count,
    )
    if assessment.should_abort:
        report_path = write_safety_abort_report(
            paths=paths,
            stage=stage,
            assessment=assessment,
            snapshot=snapshot,
            previous_snapshot=previous_snapshot,
            resource_profile=resource_profile,
            ollama_options=ollama_options,
            reasoning_effort=reasoning_effort,
            completed_prompt_count=completed_prompt_count,
        )
        reason_text = "; ".join(assessment.abort_reasons)
        raise HostSafetyError(
            f"Host-safety abort at {stage}: {reason_text}. Safety report: {report_path}"
        )
    return snapshot


def _validate_stop_after_prompt(value: int | None) -> int:
    if value is None:
        return PHASE3_PROMPT_COUNT
    if not isinstance(value, int) or value < 1 or value > PHASE3_PROMPT_COUNT:
        raise ValueError(f"stop_after_prompt must be between 1 and {PHASE3_PROMPT_COUNT}.")
    return value


def _validate_cooldown_seconds(value: float | int) -> float:
    try:
        cooldown = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError("cooldown_seconds must be a non-negative number.") from exc
    if cooldown < 0:
        raise ValueError("cooldown_seconds must be a non-negative number.")
    return cooldown


def _post_json(
    url: str,
    payload: dict[str, Any],
    timeout: float,
    *,
    urlopen: Callable[..., Any] = urllib.request.urlopen,
) -> object:
    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Accept": "application/json",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        response = urlopen(request, timeout=timeout)
        with response:
            status = getattr(response, "status", 200)
            if isinstance(status, int) and status >= 400:
                raise urllib.error.HTTPError(url, status, "Ollama chat request failed.", {}, None)
            data = _read_response_bytes(response)
    except (TimeoutError, urllib.error.URLError, OSError, ValueError) as exc:
        raise OllamaChatError(f"Ollama chat request failed at {url}: {exc}") from exc

    try:
        return json.loads(data.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise OllamaChatError(f"Ollama chat response was not valid JSON: {exc}") from exc


def _extract_ollama_thoughts(message: dict[str, Any]) -> tuple[str, ...]:
    """Return thinking text exposed by Ollama's native chat response, when present."""

    thinking = message.get("thinking")
    if thinking is None:
        return ()
    if isinstance(thinking, str):
        stripped = thinking.strip()
        return (stripped,) if stripped else ()
    if isinstance(thinking, list) and all(isinstance(item, str) for item in thinking):
        return tuple(item.strip() for item in thinking if item.strip())
    raise OllamaChatError("Ollama chat response message included a non-text thinking field.")


def call_ollama_chat_response(
    messages: Sequence[dict[str, str]],
    *,
    model: str = DEFAULT_MODEL,
    endpoint: str = DEFAULT_OLLAMA_API_ENDPOINT,
    timeout: float = DEFAULT_CHAT_TIMEOUT_SECONDS,
    ollama_options: dict[str, int] | None = None,
    reasoning_effort: str | None = DEFAULT_REASONING_EFFORT,
    urlopen: Callable[..., Any] = urllib.request.urlopen,
) -> OllamaChatResponse:
    """Call Ollama's native non-streaming ``/api/chat`` endpoint once."""

    model = require_supported_model(model, "Ollama chat")
    effort = normalize_reasoning_effort(reasoning_effort)
    api_endpoint = normalize_ollama_api_endpoint(endpoint)
    if not is_local_ollama_endpoint(api_endpoint):
        raise OllamaChatError("Ollama endpoint must be local; no remote fallback is permitted.")

    payload: dict[str, Any] = {
        "model": model,
        "messages": list(messages),
        "stream": False,
        "think": effort,
    }
    if ollama_options:
        payload["options"] = dict(ollama_options)
    response_payload = _post_json(
        ollama_chat_url(api_endpoint),
        payload,
        timeout,
        urlopen=urlopen,
    )
    if not isinstance(response_payload, dict):
        raise OllamaChatError("Ollama chat response was not a JSON object.")

    message = response_payload.get("message")
    if not isinstance(message, dict):
        raise OllamaChatError("Ollama chat response did not include a message object.")

    content = message.get("content")
    if not isinstance(content, str):
        raise OllamaChatError("Ollama chat response message did not include text content.")

    return OllamaChatResponse(content=content.strip(), thoughts=_extract_ollama_thoughts(message))


def call_ollama_chat(
    messages: Sequence[dict[str, str]],
    *,
    model: str = DEFAULT_MODEL,
    endpoint: str = DEFAULT_OLLAMA_API_ENDPOINT,
    timeout: float = DEFAULT_CHAT_TIMEOUT_SECONDS,
    ollama_options: dict[str, int] | None = None,
    reasoning_effort: str | None = DEFAULT_REASONING_EFFORT,
    urlopen: Callable[..., Any] = urllib.request.urlopen,
) -> str:
    """Return the final assistant content from one local Ollama chat call."""

    response = call_ollama_chat_response(
        messages,
        model=model,
        endpoint=endpoint,
        timeout=timeout,
        ollama_options=ollama_options,
        reasoning_effort=reasoning_effort,
        urlopen=urlopen,
    )
    return response.content


def run_ollama_prompt_sequence(
    prompts: Sequence[str],
    *,
    model: str = DEFAULT_MODEL,
    endpoint: str = DEFAULT_OLLAMA_API_ENDPOINT,
    timeout: float = DEFAULT_CHAT_TIMEOUT_SECONDS,
    ollama_options: dict[str, int] | None = None,
    reasoning_effort: str | None = DEFAULT_REASONING_EFFORT,
    urlopen: Callable[..., Any] = urllib.request.urlopen,
) -> tuple[ChatExchange, ...]:
    """Run prompts through local Ollama while preserving full conversation context."""

    model = require_supported_model(model, "Ollama prompt sequence")
    effort = normalize_reasoning_effort(reasoning_effort)
    messages: list[dict[str, str]] = []
    exchanges: list[ChatExchange] = []
    for index, prompt in enumerate(prompts, start=1):
        messages.append({"role": "user", "content": prompt})
        chat_response = call_ollama_chat_response(
            messages,
            model=model,
            endpoint=endpoint,
            timeout=timeout,
            ollama_options=ollama_options,
            reasoning_effort=effort,
            urlopen=urlopen,
        )
        assistant_response = chat_response.content
        if not assistant_response:
            raise OllamaChatError(f"Ollama returned an empty assistant response for prompt {index}.")
        messages.append({"role": "assistant", "content": assistant_response})
        exchanges.append(
            ChatExchange(
                index=index,
                user_prompt=prompt,
                assistant_response=assistant_response,
                thoughts=chat_response.thoughts,
                reasoning_effort=effort,
            )
        )
    return tuple(exchanges)


def build_markdown_transcript(topic: str, exchanges: Sequence[ChatExchange]) -> str:
    """Build a Grand Chronology Markdown draft body for completed exchanges."""

    normalized_topic = normalize_topic(topic)
    parts = [f"# {normalized_topic}"]
    for exchange in exchanges:
        parts.extend(["## USER", exchange.user_prompt.strip()])
        for thought in exchange.thoughts:
            stripped_thought = thought.strip()
            if stripped_thought:
                parts.extend(["## Thoughts", stripped_thought])
        parts.extend(["## ASSISTANT", exchange.assistant_response.strip()])
    return "\n\n".join(parts).rstrip() + "\n"


def topic_slug(topic: str) -> str:
    """Return a conservative filename slug for a topic."""

    normalized = normalize_topic(topic)
    slug = re.sub(r"[^A-Za-z0-9]+", "_", normalized).strip("_")
    return slug or "Grand_Chronology_Topic"


def archive_topic_slug(topic: str) -> str:
    """Return a title-style filename slug for an archived transcript topic."""

    normalized = normalize_topic(topic)
    parts = re.findall(r"[A-Za-z0-9]+", normalized)
    cleaned: list[str] = []
    for part in parts:
        if part.isupper():
            cleaned.append(part)
        elif len(part) == 1:
            cleaned.append(part.upper())
        else:
            cleaned.append(part[:1].upper() + part[1:])
    return "_".join(cleaned) or "Grand_Chronology_Topic"


def _parse_utc_iso8601(value: str) -> datetime:
    raw = normalize_single_line_value(value, "UTC timestamp")
    if raw.endswith("Z"):
        raw = raw[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(raw)
    except ValueError as exc:
        raise ValueError(f"UTC timestamp is not valid ISO 8601: {value}") from exc
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc).replace(microsecond=0)


def archive_filename_from_timestamp(*, topic: str, utc_iso: str) -> str:
    """Return a Grand Chronology timestamp-leading Markdown archive filename."""

    local_dt = _parse_utc_iso8601(utc_iso).astimezone(ZoneInfo(DEFAULT_PROMPT35_TIME_ZONE))
    timestamp = (
        f"{local_dt.year}-{local_dt.month}-{local_dt.day} "
        f"{local_dt.hour}-{local_dt.minute}-{local_dt.second}"
    )
    return f"{timestamp}-{archive_topic_slug(topic)}.md"


def draft_archive_filename_from_timestamp(*, topic: str, utc_iso: str) -> str:
    """Return a timestamp-leading archive-candidate filename for an incomplete draft."""

    return archive_filename_from_timestamp(
        topic=f"{normalize_topic(topic)} Incomplete Ollama Autorunner Draft",
        utc_iso=utc_iso,
    )


def _unique_path(path: Path) -> Path:
    if not path.exists():
        return path
    stem = path.stem
    suffix = path.suffix
    parent = path.parent
    counter = 2
    while True:
        candidate = parent / f"{stem}_{counter}{suffix}"
        if not candidate.exists():
            return candidate
        counter += 1


def phase3_output_paths(
    *,
    topic: str,
    output_dir: Path | str = DEFAULT_OUTPUT_DIR,
    started_at_utc: str,
) -> Phase3RunPaths:
    """Return stable structured output paths for one Phase 3 run."""

    output_path = Path(output_dir).expanduser().resolve()
    _require_not_gc_text_files(output_path)
    runs_root = output_path / RUNS_SUBDIR
    runs_root.mkdir(parents=True, exist_ok=True)
    run_id = f"{_timestamp_for_filename(started_at_utc)}_{topic_slug(topic)}_PHASE3_PROMPTS_1_34_DRAFT"
    run_dir = _unique_path(runs_root / run_id)
    run_dir.mkdir(parents=True, exist_ok=True)
    return Phase3RunPaths(
        run_id=run_dir.name,
        run_dir=run_dir,
        transcript_path=run_dir / "draft.md",
        metadata_path=run_dir / "metadata.json",
        state_path=run_dir / "state.json",
        failure_metadata_path=run_dir / "failure.json",
    )


def _phase3_metadata(
    *,
    topic: str,
    exchanges: Sequence[ChatExchange],
    model: str,
    endpoint: str,
    context_policy: str,
    resource_profile: str,
    ollama_options: dict[str, int] | None,
    reasoning_effort: str,
    fingerprint: str,
    started_at_utc: str,
    updated_at_utc: str,
    run_id: str,
    run_dir: Path,
    transcript_path: Path,
    metadata_path: Path,
    state_path: Path,
    failure_metadata_path: Path,
    status: str,
    target_prompt_count: int = PHASE3_PROMPT_COUNT,
    failure: dict[str, Any] | None = None,
    host_safety_samples_report_path: Path | None = None,
    model_unload: dict[str, Any] | None = None,
) -> dict[str, Any]:
    completed_at_utc = updated_at_utc if status == "completed" else None
    payload = {
        "archive_status": "staged draft; not an official archived transcript",
        "phase": "Phase 3",
        "status": status,
        "scope": "Prompts 1-34 only; Prompt #35 is not included.",
        "topic": normalize_topic(topic),
        "model": model,
        "runtime": "Ollama",
        "api_endpoint": normalize_ollama_api_endpoint(endpoint),
        "context_policy": context_policy,
        "resource_profile": resource_profile,
        "ollama_options": dict(ollama_options or {}),
        "reasoning_effort": normalize_reasoning_effort(reasoning_effort),
        "thought_capture": DEFAULT_THOUGHT_CAPTURE_POLICY,
        "thought_source": DEFAULT_THOUGHT_SOURCE,
        "thought_block_count": thought_block_count(exchanges),
        "run_id": run_id,
        "run_dir": str(run_dir),
        "prompt_count": len(exchanges),
        "target_prompt_count": target_prompt_count,
        "assistant_response_count": len(exchanges),
        "last_completed_prompt": exchanges[-1].index if exchanges else 0,
        "prompt_fingerprint": fingerprint,
        "started_at_utc": started_at_utc,
        "updated_at_utc": updated_at_utc,
        "completed_at_utc": completed_at_utc,
        "transcript_path": str(transcript_path),
        "metadata_path": str(metadata_path),
        "state_path": str(state_path),
        "failure_metadata_path": str(failure_metadata_path),
        "prompt_35_included": False,
        "gc_text_files_write": False,
        "failure": failure,
    }
    if host_safety_samples_report_path is not None:
        payload["host_safety_samples_path"] = str(host_safety_samples_report_path)
    if model_unload is not None:
        payload["model_unload"] = dict(model_unload)
    return payload


def _exchange_to_state(exchange: ChatExchange) -> dict[str, Any]:
    payload = {
        "index": exchange.index,
        "user_prompt": exchange.user_prompt,
        "assistant_response": exchange.assistant_response,
    }
    if exchange.thoughts:
        payload["thoughts"] = list(exchange.thoughts)
    if exchange.reasoning_effort:
        payload["reasoning_effort"] = normalize_reasoning_effort(exchange.reasoning_effort)
    if exchange.submitted_at_utc:
        payload["submitted_at_utc"] = exchange.submitted_at_utc
    if exchange.captured_at_utc:
        payload["captured_at_utc"] = exchange.captured_at_utc
    return payload


def _phase3_state(
    *,
    topic: str,
    prompts: Sequence[str],
    exchanges: Sequence[ChatExchange],
    model: str,
    endpoint: str,
    context_policy: str,
    resource_profile: str,
    ollama_options: dict[str, int] | None,
    reasoning_effort: str,
    fingerprint: str,
    started_at_utc: str,
    updated_at_utc: str,
    run_id: str,
    run_dir: Path,
    transcript_path: Path,
    metadata_path: Path,
    state_path: Path,
    failure_metadata_path: Path,
    status: str,
    failure: dict[str, Any] | None = None,
    host_safety_samples_report_path: Path | None = None,
    model_unload: dict[str, Any] | None = None,
) -> dict[str, Any]:
    last_completed_prompt = exchanges[-1].index if exchanges else 0
    next_prompt = last_completed_prompt + 1 if last_completed_prompt < len(prompts) else None
    completed_at_utc = updated_at_utc if status == "completed" else None
    payload = {
        "state_schema_version": 1,
        "archive_status": "active operational state; not an official archived transcript",
        "phase": "Phase 3",
        "status": status,
        "topic": normalize_topic(topic),
        "model": model,
        "runtime": "Ollama",
        "api_endpoint": normalize_ollama_api_endpoint(endpoint),
        "context_policy": context_policy,
        "resource_profile": resource_profile,
        "ollama_options": dict(ollama_options or {}),
        "reasoning_effort": normalize_reasoning_effort(reasoning_effort),
        "thought_capture": DEFAULT_THOUGHT_CAPTURE_POLICY,
        "thought_source": DEFAULT_THOUGHT_SOURCE,
        "thought_block_count": thought_block_count(exchanges),
        "run_id": run_id,
        "run_dir": str(run_dir),
        "prompt_fingerprint": fingerprint,
        "target_prompt_count": len(prompts),
        "last_completed_prompt": last_completed_prompt,
        "next_prompt": next_prompt,
        "started_at_utc": started_at_utc,
        "updated_at_utc": updated_at_utc,
        "completed_at_utc": completed_at_utc,
        "transcript_path": str(transcript_path),
        "metadata_path": str(metadata_path),
        "state_path": str(state_path),
        "failure_metadata_path": str(failure_metadata_path),
        "prompt_35_included": False,
        "gc_text_files_write": False,
        "prompts": list(prompts),
        "exchanges": [_exchange_to_state(exchange) for exchange in exchanges],
        "failure": failure,
    }
    if host_safety_samples_report_path is not None:
        payload["host_safety_samples_path"] = str(host_safety_samples_report_path)
    if model_unload is not None:
        payload["model_unload"] = dict(model_unload)
    return payload


def write_phase3_snapshot(
    *,
    topic: str,
    prompts: Sequence[str],
    exchanges: Sequence[ChatExchange],
    paths: Phase3RunPaths,
    model: str = DEFAULT_MODEL,
    endpoint: str = DEFAULT_OLLAMA_API_ENDPOINT,
    context_policy: str = DEFAULT_CONTEXT_POLICY,
    resource_profile: str = DEFAULT_PHASE3_RESOURCE_PROFILE,
    ollama_options: dict[str, int] | None = None,
    reasoning_effort: str = DEFAULT_REASONING_EFFORT,
    fingerprint: str,
    started_at_utc: str,
    updated_at_utc: str,
    status: str,
    failure: dict[str, Any] | None = None,
    host_safety_samples_report_path: Path | None = None,
    model_unload: dict[str, Any] | None = None,
) -> None:
    """Write or refresh Phase 3 transcript, metadata, and state snapshots."""

    paths.run_dir.mkdir(parents=True, exist_ok=True)
    paths.transcript_path.write_text(build_markdown_transcript(topic, exchanges), encoding="utf-8")
    metadata = _phase3_metadata(
        topic=topic,
        exchanges=exchanges,
        model=model,
        endpoint=endpoint,
        context_policy=context_policy,
        resource_profile=resource_profile,
        ollama_options=ollama_options,
        reasoning_effort=reasoning_effort,
        fingerprint=fingerprint,
        started_at_utc=started_at_utc,
        updated_at_utc=updated_at_utc,
        run_id=paths.run_id,
        run_dir=paths.run_dir,
        transcript_path=paths.transcript_path,
        metadata_path=paths.metadata_path,
        state_path=paths.state_path,
        failure_metadata_path=paths.failure_metadata_path,
        status=status,
        failure=failure,
        host_safety_samples_report_path=host_safety_samples_report_path,
        model_unload=model_unload,
    )
    state = _phase3_state(
        topic=topic,
        prompts=prompts,
        exchanges=exchanges,
        model=model,
        endpoint=endpoint,
        context_policy=context_policy,
        resource_profile=resource_profile,
        ollama_options=ollama_options,
        reasoning_effort=reasoning_effort,
        fingerprint=fingerprint,
        started_at_utc=started_at_utc,
        updated_at_utc=updated_at_utc,
        run_id=paths.run_id,
        run_dir=paths.run_dir,
        transcript_path=paths.transcript_path,
        metadata_path=paths.metadata_path,
        state_path=paths.state_path,
        failure_metadata_path=paths.failure_metadata_path,
        status=status,
        failure=failure,
        host_safety_samples_report_path=host_safety_samples_report_path,
        model_unload=model_unload,
    )
    paths.metadata_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    paths.state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_phase3_failure_metadata(
    *,
    paths: Phase3RunPaths,
    failure: dict[str, Any],
) -> None:
    """Write a dedicated failure metadata sidecar for an interrupted Phase 3 run."""

    payload = {
        "archive_status": "failed staged draft; not an official archived transcript",
        "phase": "Phase 3",
        "status": "failed",
        "run_id": paths.run_id,
        "run_dir": str(paths.run_dir),
        "transcript_path": str(paths.transcript_path),
        "metadata_path": str(paths.metadata_path),
        "state_path": str(paths.state_path),
        "failure_metadata_path": str(paths.failure_metadata_path),
        "prompt_35_included": False,
        "gc_text_files_write": False,
        "failure": failure,
    }
    paths.failure_metadata_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_phase4_snapshot(
    *,
    topic: str,
    prompts_1_34: Sequence[str],
    prompt_35: str,
    exchanges: Sequence[ChatExchange],
    paths: Phase3RunPaths,
    model: str,
    endpoint: str,
    context_policy: str,
    resource_profile: str,
    ollama_options: dict[str, int] | None,
    reasoning_effort: str,
    prompt_fingerprint_1_34: str,
    prompt_35_fingerprint: str,
    started_at_utc: str,
    prompt_35_submitted_at_utc: str,
    updated_at_utc: str,
    status: str,
    failure: dict[str, Any] | None = None,
    host_safety_samples_report_path: Path | None = None,
    model_unload: dict[str, Any] | None = None,
) -> None:
    """Write or refresh Phase 4 transcript, metadata, and state snapshots."""

    paths.run_dir.mkdir(parents=True, exist_ok=True)
    paths.transcript_path.write_text(build_markdown_transcript(topic, exchanges), encoding="utf-8")
    prompt_35_path = prompt35_candidate_path(paths)
    completed = status == "completed"
    prompt_35_included = completed and len(exchanges) == PROMPT35_INDEX
    prompts = list(prompts_1_34) + ([prompt_35] if prompt_35_included else [])
    completed_at_utc = updated_at_utc if completed else None
    common = {
        "archive_status": "staged draft; not an official archived transcript",
        "phase": "Phase 4",
        "status": status,
        "scope": "Prompts 1-35 staged draft.",
        "topic": normalize_topic(topic),
        "model": model,
        "runtime": "Ollama",
        "api_endpoint": normalize_ollama_api_endpoint(endpoint),
        "context_policy": context_policy,
        "resource_profile": resource_profile,
        "ollama_options": dict(ollama_options or {}),
        "reasoning_effort": normalize_reasoning_effort(reasoning_effort),
        "thought_capture": DEFAULT_THOUGHT_CAPTURE_POLICY,
        "thought_source": DEFAULT_THOUGHT_SOURCE,
        "thought_block_count": thought_block_count(exchanges),
        "run_id": paths.run_id,
        "run_dir": str(paths.run_dir),
        "target_prompt_count": PROMPT35_INDEX,
        "prompt_count": len(exchanges),
        "assistant_response_count": len(exchanges),
        "last_completed_prompt": exchanges[-1].index if exchanges else 0,
        "prompt_fingerprint": prompt_fingerprint_1_34,
        "prompt_35_fingerprint": prompt_35_fingerprint,
        "prompt_35_candidate_path": str(prompt_35_path),
        "prompt_35_submitted_at_utc": prompt_35_submitted_at_utc,
        "started_at_utc": started_at_utc,
        "updated_at_utc": updated_at_utc,
        "completed_at_utc": completed_at_utc,
        "transcript_path": str(paths.transcript_path),
        "metadata_path": str(paths.metadata_path),
        "state_path": str(paths.state_path),
        "failure_metadata_path": str(paths.failure_metadata_path),
        "prompt_35_included": prompt_35_included,
        "gc_text_files_write": False,
        "failure": failure,
    }
    if host_safety_samples_report_path is not None:
        common["host_safety_samples_path"] = str(host_safety_samples_report_path)
    if model_unload is not None:
        common["model_unload"] = dict(model_unload)
    metadata = dict(common)
    metadata["prompt_35_preview"] = prompt_35
    metadata["next_prompt"] = None if prompt_35_included else PROMPT35_INDEX
    state = dict(common)
    state.update(
        {
            "state_schema_version": 1,
            "archive_status": "active operational state; not an official archived transcript",
            "next_prompt": None if prompt_35_included else PROMPT35_INDEX,
            "prompts": prompts,
            "prompt_35_candidate": prompt_35,
            "exchanges": [_exchange_to_state(exchange) for exchange in exchanges],
        }
    )
    paths.metadata_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    paths.state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_phase4_failure_metadata(
    *,
    paths: Phase3RunPaths,
    failure: dict[str, Any],
) -> None:
    """Write a dedicated failure metadata sidecar for an interrupted Phase 4 run."""

    payload = {
        "archive_status": "failed staged draft; not an official archived transcript",
        "phase": "Phase 4",
        "status": "failed",
        "run_id": paths.run_id,
        "run_dir": str(paths.run_dir),
        "transcript_path": str(paths.transcript_path),
        "metadata_path": str(paths.metadata_path),
        "state_path": str(paths.state_path),
        "failure_metadata_path": str(paths.failure_metadata_path),
        "prompt_35_included": False,
        "gc_text_files_write": False,
        "failure": failure,
    }
    paths.failure_metadata_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def phase3_paths_from_state_path(state_path: Path | str) -> Phase3RunPaths:
    """Return structured Phase 3 paths derived from an existing state file path."""

    path = Path(state_path).expanduser().resolve()
    _require_not_gc_text_files(path)
    if path.name != "state.json":
        raise ValueError("Phase 3 resume requires a state.json file.")
    run_dir = path.parent
    return Phase3RunPaths(
        run_id=run_dir.name,
        run_dir=run_dir,
        transcript_path=run_dir / "draft.md",
        metadata_path=run_dir / "metadata.json",
        state_path=path,
        failure_metadata_path=run_dir / "failure.json",
    )


def prompt35_candidate_path(paths: Phase3RunPaths) -> Path:
    """Return the staged Prompt #35 candidate path for a structured run."""

    return paths.run_dir / PROMPT35_CANDIDATE_FILENAME


def failure_history_dir(paths: Phase3RunPaths) -> Path:
    """Return the run-local directory for superseded failure sidecars."""

    return paths.run_dir / FAILURE_HISTORY_SUBDIR


def preserve_existing_failure_metadata(paths: Phase3RunPaths) -> Path | None:
    """Move a stale run-local failure sidecar into failure history before retrying."""

    if not paths.failure_metadata_path.exists():
        return None
    history_dir = failure_history_dir(paths)
    history_dir.mkdir(parents=True, exist_ok=True)
    timestamp = _timestamp_for_filename(_utc_now_iso())
    destination = _unique_path(history_dir / f"{timestamp}_{paths.failure_metadata_path.name}")
    paths.failure_metadata_path.replace(destination)
    return destination


def _load_json_object(path: Path) -> dict[str, Any]:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ValueError(f"State file does not exist: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"State file is not valid JSON: {path}: {exc}") from exc
    if not isinstance(payload, dict):
        raise ValueError("State file must contain a JSON object.")
    return payload


def _state_str(state: dict[str, Any], key: str) -> str:
    value = state.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"State field must be a non-empty string: {key}")
    return value.strip()


def _state_bool_false(state: dict[str, Any], key: str) -> None:
    if state.get(key) is not False:
        raise ValueError(f"State field must be false for Phase 3 resume: {key}")


def _state_path_matches(state: dict[str, Any], key: str, expected: Path) -> None:
    value = state.get(key)
    if value is None:
        return
    if Path(str(value)).expanduser().resolve() != expected.resolve():
        raise ValueError(f"State path does not match expected run directory path: {key}")


def _state_exchange_thoughts(entry: dict[str, Any], expected_index: int) -> tuple[str, ...]:
    raw_thoughts = entry.get("thoughts")
    if raw_thoughts is None:
        return ()
    if not isinstance(raw_thoughts, list):
        raise ValueError(f"Exchange {expected_index} thoughts must be a list when present.")
    thoughts: list[str] = []
    for raw_thought in raw_thoughts:
        if not isinstance(raw_thought, str) or not raw_thought.strip():
            raise ValueError(f"Exchange {expected_index} contains an invalid thought block.")
        thoughts.append(raw_thought.strip())
    return tuple(thoughts)


def _exchange_from_state(entry: object, expected_index: int, expected_prompt: str) -> ChatExchange:
    if not isinstance(entry, dict):
        raise ValueError(f"Exchange {expected_index} must be a JSON object.")
    index = entry.get("index")
    if index != expected_index:
        raise ValueError(f"Exchange index mismatch: expected {expected_index}, found {index}.")
    user_prompt = entry.get("user_prompt")
    if user_prompt != expected_prompt:
        raise ValueError(f"Exchange {expected_index} user prompt does not match the canonical prompt.")
    assistant_response = entry.get("assistant_response")
    if not isinstance(assistant_response, str) or not assistant_response.strip():
        raise ValueError(f"Exchange {expected_index} assistant response is empty.")
    submitted_at_utc = entry.get("submitted_at_utc")
    if not isinstance(submitted_at_utc, str):
        submitted_at_utc = None
    captured_at_utc = entry.get("captured_at_utc")
    if not isinstance(captured_at_utc, str):
        captured_at_utc = None
    reasoning_effort_raw = entry.get("reasoning_effort")
    reasoning_effort = (
        normalize_reasoning_effort(reasoning_effort_raw)
        if isinstance(reasoning_effort_raw, str) and reasoning_effort_raw.strip()
        else None
    )
    return ChatExchange(
        index=expected_index,
        user_prompt=expected_prompt,
        assistant_response=assistant_response.strip(),
        submitted_at_utc=submitted_at_utc,
        captured_at_utc=captured_at_utc,
        thoughts=_state_exchange_thoughts(entry, expected_index),
        reasoning_effort=reasoning_effort,
    )


def build_prompt35_candidate(
    *,
    topic: str,
    user_name: str = DEFAULT_PROMPT35_USER_NAME,
    model: str = DEFAULT_MODEL,
    endpoint: str = DEFAULT_OLLAMA_API_ENDPOINT,
    context_policy: str = DEFAULT_CONTEXT_POLICY,
    ollama_options: dict[str, int] | None = None,
    reasoning_effort: str = DEFAULT_REASONING_EFFORT,
    now: datetime | None = None,
) -> tuple[str, str]:
    """Build a Prompt #35 metadata block for a local Ollama session."""

    normalized_topic = normalize_topic(topic)
    normalized_user = normalize_single_line_value(user_name, "user name")
    model = require_supported_model(model, "Prompt #35 candidate")
    effort = normalize_reasoning_effort(reasoning_effort)
    api_endpoint = normalize_ollama_api_endpoint(endpoint)
    timestamp_line, timestamp_utc = build_prompt35_timestamp_line(now=now)
    options = dict(ollama_options or {})
    option_text = ", ".join(f"{key}={value}" for key, value in sorted(options.items())) or "NONE"

    prompt = "\n\n".join(
        [
            f"[{normalized_topic.upper()}]",
            f"ASSISTANT: {model} via Ollama",
            "DEVELOPER: OpenAI",
            f"USER: {normalized_user}",
            (
                "LOCAL RUNTIME\n"
                "RUNTIME: Ollama\n"
                f"LOCAL API ENDPOINT: {api_endpoint}\n"
                f"MODEL: {model}"
            ),
            (
                "RUN CONFIGURATION\n"
                f"CONTEXT POLICY: {context_policy}\n"
                f"REASONING EFFORT: {effort}\n"
                f"OLLAMA OPTIONS: {option_text}\n"
                "WEB ACCESS: None"
            ),
            (
                "PROMPTING AND PROJECT METHOD\n"
                "GRAND CHRONOLOGY PROTOCOL: Fixed 35-prompt protocol\n"
                "PROMPTING METHOD: Canonical Grand Chronology prompts with full-conversation context\n"
                "AUTORUNNER GOVERNANCE: Grand Chronology project rules used for prompt generation, staging, and metadata handling\n"
                "PROJECT INSTRUCTIONS SUPPLIED TO MODEL BY AUTORUNNER: None\n"
                "CUSTOM STYLE SETTINGS SUPPLIED TO MODEL BY AUTORUNNER: None"
            ),
            timestamp_line,
        ]
    )
    return prompt + "\n", timestamp_utc


def load_phase4_base_state(state_path: Path | str) -> tuple[dict[str, Any], Phase3RunPaths, tuple[str, ...], tuple[ChatExchange, ...]]:
    """Load and validate a completed 1-34 run ready for Prompt #35."""

    paths = phase3_paths_from_state_path(state_path)
    state = _load_json_object(paths.state_path)

    if state.get("state_schema_version") != 1:
        raise ValueError("Unsupported or missing state_schema_version.")
    phase = state.get("phase")
    status = state.get("status")
    if phase == "Phase 3" and status != "completed":
        raise ValueError("Prompt #35 requires a completed Phase 3 state.")
    if phase == "Phase 4" and status != "failed":
        raise ValueError("Prompt #35 has already been submitted or this Phase 4 state is not retryable.")
    if phase not in ("Phase 3", "Phase 4"):
        raise ValueError("State file is not a Phase 3 or retryable Phase 4 state file.")
    _state_bool_false(state, "prompt_35_included")
    _state_bool_false(state, "gc_text_files_write")

    topic = normalize_topic(_state_str(state, "topic"))
    model = _state_str(state, "model")
    endpoint = normalize_ollama_api_endpoint(_state_str(state, "api_endpoint"))
    context_policy = _state_str(state, "context_policy")
    if context_policy != DEFAULT_CONTEXT_POLICY:
        raise ValueError(f"Unsupported context policy for Prompt #35: {context_policy}")
    if not is_local_ollama_endpoint(endpoint):
        raise ValueError("Prompt #35 state endpoint must be local.")
    if model != DEFAULT_MODEL:
        raise ValueError(f"Unsupported model for Prompt #35: {model}")

    _state_path_matches(state, "run_dir", paths.run_dir)
    _state_path_matches(state, "transcript_path", paths.transcript_path)
    _state_path_matches(state, "metadata_path", paths.metadata_path)
    _state_path_matches(state, "state_path", paths.state_path)
    _state_path_matches(state, "failure_metadata_path", paths.failure_metadata_path)

    prompts = state.get("prompts")
    if not isinstance(prompts, list) or not all(isinstance(prompt, str) for prompt in prompts):
        raise ValueError("State prompts must be a list of strings.")
    prompts_tuple = tuple(prompts[:PHASE3_PROMPT_COUNT])
    expected_prompts = generate_prompt_sequence(topic)
    if prompts_tuple != expected_prompts:
        raise ValueError("State prompts do not match the canonical prompt sequence.")
    fingerprint = _state_str(state, "prompt_fingerprint")
    if fingerprint != prompt_fingerprint(prompts_tuple):
        raise ValueError("State prompt fingerprint does not match prompts 1-34.")

    exchanges_raw = state.get("exchanges")
    if not isinstance(exchanges_raw, list):
        raise ValueError("State exchanges must be a list.")
    if len(exchanges_raw) != PHASE3_PROMPT_COUNT:
        raise ValueError("Prompt #35 requires exactly 34 completed exchanges.")
    exchanges = tuple(
        _exchange_from_state(entry, index, prompts_tuple[index - 1])
        for index, entry in enumerate(exchanges_raw, start=1)
    )
    if state.get("last_completed_prompt") != PHASE3_PROMPT_COUNT:
        raise ValueError("State last_completed_prompt must be 34 before Prompt #35.")
    if state.get("next_prompt") not in (None, PROMPT35_INDEX):
        raise ValueError("State next_prompt is not valid for Prompt #35.")

    return state, paths, prompts_tuple, exchanges


def load_phase3_resume_state(state_path: Path | str) -> tuple[dict[str, Any], Phase3RunPaths, tuple[str, ...], tuple[ChatExchange, ...]]:
    """Load and validate Phase 3 state for resume."""

    paths = phase3_paths_from_state_path(state_path)
    state = _load_json_object(paths.state_path)

    if state.get("state_schema_version") != 1:
        raise ValueError("Unsupported or missing state_schema_version.")
    if state.get("phase") != "Phase 3":
        raise ValueError("State file is not a Phase 3 state file.")
    _state_bool_false(state, "prompt_35_included")
    _state_bool_false(state, "gc_text_files_write")

    topic = normalize_topic(_state_str(state, "topic"))
    model = _state_str(state, "model")
    endpoint = normalize_ollama_api_endpoint(_state_str(state, "api_endpoint"))
    context_policy = _state_str(state, "context_policy")
    if context_policy != DEFAULT_CONTEXT_POLICY:
        raise ValueError(f"Unsupported context policy for resume: {context_policy}")
    if not is_local_ollama_endpoint(endpoint):
        raise ValueError("Resume state endpoint must be local.")
    if model != DEFAULT_MODEL:
        # Keep the first implementation deliberately narrow and predictable.
        raise ValueError(f"Unsupported model for Phase 3 resume: {model}")

    _state_path_matches(state, "run_dir", paths.run_dir)
    _state_path_matches(state, "transcript_path", paths.transcript_path)
    _state_path_matches(state, "metadata_path", paths.metadata_path)
    _state_path_matches(state, "state_path", paths.state_path)
    _state_path_matches(state, "failure_metadata_path", paths.failure_metadata_path)

    prompts = state.get("prompts")
    if not isinstance(prompts, list) or not all(isinstance(prompt, str) for prompt in prompts):
        raise ValueError("State prompts must be a list of strings.")
    prompts_tuple = tuple(prompts)
    expected_prompts = generate_prompt_sequence(topic)
    if prompts_tuple != expected_prompts:
        raise ValueError("State prompts do not match the canonical prompt sequence.")
    fingerprint = _state_str(state, "prompt_fingerprint")
    if fingerprint != prompt_fingerprint(prompts_tuple):
        raise ValueError("State prompt fingerprint does not match the prompt sequence.")
    if state.get("target_prompt_count") != PHASE3_PROMPT_COUNT:
        raise ValueError("State target_prompt_count is not 34.")

    exchanges_raw = state.get("exchanges")
    if not isinstance(exchanges_raw, list):
        raise ValueError("State exchanges must be a list.")
    exchanges = tuple(
        _exchange_from_state(entry, index, prompts_tuple[index - 1])
        for index, entry in enumerate(exchanges_raw, start=1)
    )
    last_completed_prompt = state.get("last_completed_prompt")
    if last_completed_prompt != len(exchanges):
        raise ValueError("State last_completed_prompt does not match exchange count.")
    if len(exchanges) >= PHASE3_PROMPT_COUNT:
        raise ValueError("Phase 3 state is already complete; there is nothing to resume.")
    expected_next_prompt = len(exchanges) + 1
    if state.get("next_prompt") != expected_next_prompt:
        raise ValueError("State next_prompt does not follow the completed exchanges.")

    return state, paths, prompts_tuple, exchanges


def load_incomplete_phase3_draft_state(
    state_path: Path | str,
) -> tuple[dict[str, Any], Phase3RunPaths, tuple[str, ...], tuple[ChatExchange, ...]]:
    """Load and validate an incomplete Phase 3 state for draft finalization."""

    paths = phase3_paths_from_state_path(state_path)
    state = _load_json_object(paths.state_path)

    if state.get("state_schema_version") != 1:
        raise ValueError("Unsupported or missing state_schema_version.")
    if state.get("phase") != "Phase 3":
        raise ValueError("Incomplete draft finalization requires a Phase 3 state.")
    if state.get("status") not in ("paused", "failed", "running", "safety-aborted"):
        raise ValueError("Incomplete draft finalization requires an incomplete Phase 3 state.")
    _state_bool_false(state, "prompt_35_included")
    _state_bool_false(state, "gc_text_files_write")

    topic = normalize_topic(_state_str(state, "topic"))
    model = _state_str(state, "model")
    endpoint = normalize_ollama_api_endpoint(_state_str(state, "api_endpoint"))
    context_policy = _state_str(state, "context_policy")
    if context_policy != DEFAULT_CONTEXT_POLICY:
        raise ValueError(f"Unsupported context policy for incomplete draft finalization: {context_policy}")
    if not is_local_ollama_endpoint(endpoint):
        raise ValueError("Incomplete draft finalization state endpoint must be local.")
    if model != DEFAULT_MODEL:
        raise ValueError(f"Unsupported model for incomplete draft finalization: {model}")

    _state_path_matches(state, "run_dir", paths.run_dir)
    _state_path_matches(state, "transcript_path", paths.transcript_path)
    _state_path_matches(state, "metadata_path", paths.metadata_path)
    _state_path_matches(state, "state_path", paths.state_path)
    _state_path_matches(state, "failure_metadata_path", paths.failure_metadata_path)

    prompts = state.get("prompts")
    if not isinstance(prompts, list) or not all(isinstance(prompt, str) for prompt in prompts):
        raise ValueError("State prompts must be a list of strings.")
    prompts_tuple = tuple(prompts)
    expected_prompts = generate_prompt_sequence(topic)
    if prompts_tuple != expected_prompts:
        raise ValueError("State prompts do not match the canonical prompt sequence.")
    if state.get("target_prompt_count") != PHASE3_PROMPT_COUNT:
        raise ValueError("State target_prompt_count is not 34.")
    fingerprint = _state_str(state, "prompt_fingerprint")
    if fingerprint != prompt_fingerprint(prompts_tuple):
        raise ValueError("State prompt fingerprint does not match the prompt sequence.")

    exchanges_raw = state.get("exchanges")
    if not isinstance(exchanges_raw, list):
        raise ValueError("State exchanges must be a list.")
    exchanges = tuple(
        _exchange_from_state(entry, index, prompts_tuple[index - 1])
        for index, entry in enumerate(exchanges_raw, start=1)
    )
    last_completed_prompt = state.get("last_completed_prompt")
    if last_completed_prompt != len(exchanges):
        raise ValueError("State last_completed_prompt does not match exchange count.")
    if len(exchanges) >= PHASE3_PROMPT_COUNT:
        raise ValueError("Incomplete draft finalization refuses completed Phase 3 states.")
    expected_next_prompt = len(exchanges) + 1 if len(exchanges) < PHASE3_PROMPT_COUNT else None
    if state.get("next_prompt") != expected_next_prompt:
        raise ValueError("State next_prompt does not follow the completed exchanges.")
    if not paths.transcript_path.exists():
        raise ValueError(f"Transcript draft does not exist: {paths.transcript_path}")
    markdown = paths.transcript_path.read_text(encoding="utf-8")
    if markdown.count("## USER") != len(exchanges) or markdown.count("## ASSISTANT") != len(exchanges):
        raise ValueError("Transcript draft role-block count does not match completed exchanges.")

    return state, paths, prompts_tuple, exchanges


def finalized_draft_path(paths: Phase3RunPaths) -> Path:
    """Return the run-local finalized incomplete draft Markdown path."""

    return paths.run_dir / DRAFT_FINALIZED_FILENAME


def draft_finalization_report_path(paths: Phase3RunPaths) -> Path:
    """Return the run-local incomplete draft finalization JSON report path."""

    return paths.run_dir / DRAFT_FINALIZATION_REPORT_FILENAME


def _display_title(topic: str) -> str:
    normalized = normalize_topic(topic)
    return normalized[:1].upper() + normalized[1:]


def _completed_prompt_range(completed_prompt_count: int) -> str:
    if completed_prompt_count <= 0:
        return "None"
    if completed_prompt_count == 1:
        return "1"
    return f"1-{completed_prompt_count}"


def _unsubmitted_prompt_range(completed_prompt_count: int) -> str:
    next_prompt = completed_prompt_count + 1
    if next_prompt > PHASE3_PROMPT_COUNT:
        return "None"
    if next_prompt == PHASE3_PROMPT_COUNT:
        return str(PHASE3_PROMPT_COUNT)
    return f"{next_prompt}-{PHASE3_PROMPT_COUNT}"


def build_incomplete_draft_finalization_prompt(
    *,
    state: dict[str, Any],
    prompts: Sequence[str],
    exchanges: Sequence[ChatExchange],
    user_name: str = DEFAULT_PROMPT35_USER_NAME,
    profile_history_note: str = DEFAULT_PROFILE_HISTORY_NOTE,
    interruption_note: str = DEFAULT_INCOMPLETE_DRAFT_INTERRUPTION_NOTE,
    final_metadata_note: str | None = None,
    finalization_model_call: bool = False,
    endpoint: str | None = None,
    resource_profile: str | None = None,
    ollama_options: dict[str, int] | None = None,
    reasoning_effort: str | None = None,
    now: datetime | None = None,
) -> tuple[str, str]:
    """Build the Autorunner final draft metadata prompt without calling a model."""

    topic = normalize_topic(_state_str(state, "topic"))
    user = normalize_single_line_value(user_name, "user name")
    model = _state_str(state, "model")
    runtime_endpoint = normalize_ollama_api_endpoint(endpoint or _state_str(state, "api_endpoint"))
    context_policy = _state_str(state, "context_policy")
    profile = resource_profile or _state_resource_profile(state) or "not recorded"
    options = dict(ollama_options if ollama_options is not None else (_state_ollama_options(state) or {}))
    effort = normalize_reasoning_effort(reasoning_effort or _state_reasoning_effort(state))
    option_text = format_ollama_options(options)
    completed_prompt_count = len(exchanges)
    completed = _completed_prompt_range(completed_prompt_count)
    unsubmitted = _unsubmitted_prompt_range(completed_prompt_count)
    timestamp_line, timestamp_utc = build_prompt35_timestamp_line(now=now)
    normalized_final_metadata_note = normalize_optional_single_line_value(
        final_metadata_note,
        "final metadata note",
    )
    final_metadata_note_text = (
        f"\n\nADDITIONAL NOTE: {normalized_final_metadata_note}"
        if normalized_final_metadata_note
        else ""
    )
    notes_text = (
        "This prompt was appended by the Grand Chronology Ollama Autorunner "
        "during incomplete-draft finalization for later manual GC DRAFTS review. "
        "It is not canonical Prompt #35 and was submitted to local Ollama during "
        "automatic finalization. It uses the Grand Chronology gpt-oss:20b Ollama "
        "Autorunner incomplete-draft final metadata template. The final summary following this prompt "
        f"was returned by {model} via Ollama."
        if finalization_model_call
        else (
            "This prompt was appended by the Grand Chronology Ollama Autorunner "
            "during non-generative incomplete-draft finalization for later manual "
            "GC DRAFTS review. It is not canonical Prompt #35 and was not submitted "
            "to Ollama. It uses the Grand Chronology gpt-oss:20b Ollama "
            "Autorunner incomplete-draft final metadata template. The final summary following this prompt was "
            "produced by the Autorunner without a model call."
        )
    )

    prompt = "\n\n".join(
        [
            f"[{topic.upper()} - INCOMPLETE GPT-OSS-20B OLLAMA AUTORUNNER DRAFT]",
            f"ASSISTANT: {model} via Ollama",
            "DEVELOPER: OpenAI",
            f"USER: {user}",
            (
                "DRAFT STATUS\n"
                "STATUS: Incomplete experimental staged draft\n"
                "NONCANONICAL FINAL DRAFT PROMPT: Yes\n"
                "FINAL PROMPT TEMPLATE: Grand Chronology gpt-oss:20b Ollama Autorunner incomplete-draft finalization\n"
                f"COMPLETED CANONICAL PROMPTS: {completed}\n"
                f"UNSUBMITTED CANONICAL PROMPTS: {unsubmitted}\n"
                "CANONICAL PROMPT #35 REACHED: No\n"
                "CANONICAL PROMPT #35 SUBMITTED: No"
            ),
            (
                "LOCAL RUNTIME\n"
                "RUNTIME: Ollama\n"
                f"LOCAL API ENDPOINT: {runtime_endpoint}\n"
                f"MODEL: {model}"
            ),
            (
                "RUN CONFIGURATION\n"
                f"CONTEXT POLICY: {context_policy}\n"
                f"REASONING EFFORT AT FINAL STOP: {effort}\n"
                f"RESOURCE PROFILE AT FINAL STOP: {profile}\n"
                f"RESOURCE PROFILE HISTORY NOTE: {normalize_single_line_value(profile_history_note, 'profile history note')}\n"
                f"OLLAMA OPTIONS AT FINAL STOP: {option_text}\n"
                "WEB ACCESS: None"
            ),
            (
                "NOTES:\n\n"
                f"PILOT NOTE: {notes_text}\n\n"
                f"INTERRUPTION NOTE: {normalize_single_line_value(interruption_note, 'interruption note')}"
                f"{final_metadata_note_text}"
            ),
            timestamp_line,
        ]
    )
    return prompt + "\n", timestamp_utc


def build_incomplete_draft_finalization_summary(
    *,
    state: dict[str, Any],
    prompts: Sequence[str],
    exchanges: Sequence[ChatExchange],
    profile_history_note: str = DEFAULT_PROFILE_HISTORY_NOTE,
    interruption_note: str = DEFAULT_INCOMPLETE_DRAFT_INTERRUPTION_NOTE,
    final_metadata_note: str | None = None,
) -> str:
    """Build a deterministic final summary block without calling Ollama."""

    topic = normalize_topic(_state_str(state, "topic"))
    model = _state_str(state, "model")
    endpoint = normalize_ollama_api_endpoint(_state_str(state, "api_endpoint"))
    context_policy = _state_str(state, "context_policy")
    profile = _state_resource_profile(state) or "not recorded"
    options = _state_ollama_options(state) or {}
    reasoning_effort = _state_reasoning_effort(state)
    option_text = format_ollama_options(options)
    completed_prompt_count = len(exchanges)
    completed = _completed_prompt_range(completed_prompt_count)
    unsubmitted = _unsubmitted_prompt_range(completed_prompt_count)
    first_prompt = prompts[0] if prompts else "None"
    last_prompt = exchanges[-1].user_prompt if exchanges else "None"
    normalized_final_metadata_note = normalize_optional_single_line_value(
        final_metadata_note,
        "final metadata note",
    )

    blocks = [
        "## Conversation Summary",
        (
            "This summary was produced by the Grand Chronology Ollama Autorunner "
            "during non-generative incomplete-draft finalization; no Ollama call "
            "was made for this final summary."
        ),
        (
            f"This file preserves an incomplete experimental Grand Chronology "
            f"Ollama Autorunner draft concerning {topic}. The local run used "
            f"`{model}` through Ollama at `{endpoint}` with `{context_policy}` "
            f"context, reasoning effort `{reasoning_effort}`, resource profile "
            f"`{profile}`, and Ollama options `{option_text}`."
        ),
        (
            f"The completed portion contains {completed_prompt_count} canonical "
            f"user prompt(s) and {completed_prompt_count} assistant response(s), "
            f"covering Prompts {completed} of the canonical 34-prompt drafting "
            f"sequence. The first canonical prompt was `{first_prompt}`. The last "
            f"completed prompt was `{last_prompt}`. The unsubmitted canonical "
            f"prompt range is {unsubmitted}."
        ),
        (
            "Canonical Prompt #35 was not reached or submitted, no Verifier run "
            "was performed, and the Autorunner did not write to `GC TEXT FILES`. "
            "The finalized Markdown remains a run-local draft artifact for later "
            "manual review and possible placement in `GC DRAFTS`."
        ),
        (
            f"Resource-profile history note: "
            f"{normalize_single_line_value(profile_history_note, 'profile history note')}"
        ),
        (
            f"Interruption note: "
            f"{normalize_single_line_value(interruption_note, 'interruption note')}"
        ),
    ]
    if normalized_final_metadata_note:
        blocks.append(f"Additional final metadata note: {normalized_final_metadata_note}")
    summary = "\n\n".join(blocks)
    return summary + "\n"


def _append_finalization_markdown(
    *,
    source_markdown: str,
    final_prompt: str,
    final_summary: str,
    final_summary_thoughts: Sequence[str] = (),
) -> str:
    blocks = [
        source_markdown.rstrip(),
        "## USER",
        final_prompt.strip(),
    ]
    for thought in final_summary_thoughts:
        blocks.extend(["## Thoughts", thought.strip()])
    blocks.extend(["## ASSISTANT", final_summary.strip()])
    return "\n\n".join(blocks).rstrip() + "\n"


def _submit_incomplete_draft_final_summary(
    *,
    model: str,
    endpoint: str,
    exchanges: Sequence[ChatExchange],
    final_prompt: str,
    timeout: float,
    empty_response_retries: int,
    ollama_options: dict[str, int],
    reasoning_effort: str,
    progress_callback: Callable[[str], None] | None,
    urlopen: Callable[..., Any],
) -> OllamaChatResponse:
    """Submit the final incomplete-draft summary request to local Ollama."""

    if empty_response_retries < 0:
        raise ValueError("empty_response_retries must not be negative.")

    def emit_progress(message: str) -> None:
        if progress_callback is not None:
            progress_callback(message)

    messages = _messages_from_exchanges(exchanges)
    messages.append({"role": "user", "content": final_prompt})
    attempts_used = 0
    emit_progress("final draft summary: submitting")
    for attempt in range(1, empty_response_retries + 2):
        attempts_used = attempt
        chat_response = call_ollama_chat_response(
            messages,
            model=model,
            endpoint=endpoint,
            timeout=timeout,
            ollama_options=ollama_options,
            reasoning_effort=reasoning_effort,
            urlopen=urlopen,
        )
        if chat_response.content:
            emit_progress("final draft summary: captured")
            return chat_response
        if attempt <= empty_response_retries:
            emit_progress(
                "final draft summary: empty response; "
                f"retry {attempt}/{empty_response_retries}"
            )

    raise OllamaChatError(
        "Ollama returned an empty final draft summary response "
        f"after {attempts_used} attempt(s)."
    )


def incomplete_draft_finalization_trigger(source_state_status: str) -> str:
    """Return the audit trigger label for an incomplete-draft finalization."""

    if source_state_status == "paused":
        return "controlled stop-after-prompt"
    if source_state_status == "safety-aborted":
        return "manual safety-aborted preservation"
    if source_state_status == "failed":
        return "manual failed-state preservation"
    if source_state_status == "running":
        return "manual running-state preservation"
    return "manual incomplete-draft preservation"


def finalize_incomplete_draft(
    *,
    state_path: Path | str,
    user_name: str = DEFAULT_PROMPT35_USER_NAME,
    profile_history_note: str = DEFAULT_PROFILE_HISTORY_NOTE,
    interruption_note: str = DEFAULT_INCOMPLETE_DRAFT_INTERRUPTION_NOTE,
    final_metadata_note: str | None = None,
    submit_final_summary_to_ollama: bool = True,
    timeout: float = DEFAULT_CHAT_TIMEOUT_SECONDS,
    empty_response_retries: int = DEFAULT_EMPTY_RESPONSE_RETRIES,
    resource_profile: str | None = None,
    num_ctx: int | None = None,
    num_predict: int | None = None,
    reasoning_effort: str | None = None,
    allow_host_risk: bool = False,
    host_safety_monitor_enabled: bool = True,
    host_resource_sampler: Callable[[], HostResourceSnapshot] = sample_host_resources,
    unload_model_after_run: bool = True,
    progress_callback: Callable[[str], None] | None = None,
    urlopen: Callable[..., Any] = urllib.request.urlopen,
    which: Callable[[str], str | None] = shutil.which,
    run_command: Callable[..., Any] = subprocess.run,
    force: bool = False,
    now: datetime | None = None,
) -> DraftFinalizationResult:
    """Write a self-contained noncanonical Markdown draft finalization artifact."""

    state, paths, prompts, exchanges = load_incomplete_phase3_draft_state(state_path)
    final_path = finalized_draft_path(paths)
    report_path = draft_finalization_report_path(paths)
    if final_path.exists() and not force:
        raise ValueError(f"Finalized draft already exists; refusing to overwrite: {final_path}")
    if report_path.exists() and not force:
        raise ValueError(f"Finalization report already exists; refusing to overwrite: {report_path}")

    model = _state_str(state, "model")
    endpoint = normalize_ollama_api_endpoint(_state_str(state, "api_endpoint"))
    effort = normalize_reasoning_effort(reasoning_effort or _state_reasoning_effort(state))
    source_state_status = _state_str(state, "status")
    safety_fallback_used = source_state_status == "safety-aborted"
    finalization_trigger = incomplete_draft_finalization_trigger(source_state_status)
    if state.get("status") == "safety-aborted" and submit_final_summary_to_ollama:
        submit_final_summary_to_ollama = False
        if progress_callback is not None:
            progress_callback(
                "final draft summary: using non-generative summary because state was safety-aborted"
            )
    runtime_endpoint = endpoint
    if submit_final_summary_to_ollama:
        probe = probe_ollama_runtime(
            model=model,
            endpoint=endpoint,
            timeout=min(timeout, DEFAULT_TIMEOUT_SECONDS),
            urlopen=urlopen,
            which=which,
        )
        if not probe.ready:
            detail = "; ".join(probe.errors) if probe.errors else "runtime probe did not pass"
            raise OllamaChatError(f"Ollama runtime is not ready for incomplete draft finalization: {detail}")
        runtime_endpoint = probe.api_endpoint

    resource_profile_name, ollama_options = resolve_ollama_generation_settings(
        resource_profile=resource_profile,
        num_ctx=num_ctx,
        num_predict=num_predict,
        fallback_options=_state_ollama_options(state),
        fallback_resource_profile=_state_resource_profile(state),
    )
    telemetry_recorder = create_host_telemetry_recorder(
        paths=paths,
        phase="Incomplete Draft Finalization",
        topic=_state_str(state, "topic"),
        resource_profile=resource_profile_name,
        ollama_options=ollama_options,
        reasoning_effort=effort,
    )
    previous_host_snapshot: HostResourceSnapshot | None = None
    model_unload_event: dict[str, Any] | None = None
    if submit_final_summary_to_ollama:
        def progress(message: str) -> None:
            if progress_callback is not None:
                progress_callback(message)

        for warning in generation_setting_warnings(
            resource_profile=resource_profile_name,
            ollama_options=ollama_options,
            model=model,
        ):
            progress(f"warning: {warning}")

        if host_safety_monitor_enabled:
            try:
                previous_host_snapshot = _check_host_safety_or_abort(
                    paths=paths,
                    stage="before incomplete-draft final summary",
                    resource_profile=resource_profile_name,
                    ollama_options=ollama_options,
                    reasoning_effort=effort,
                    completed_prompt_count=len(exchanges),
                    previous_snapshot=None,
                    allow_host_risk=allow_host_risk,
                    host_resource_sampler=host_resource_sampler,
                    progress_callback=progress_callback,
                    telemetry_recorder=telemetry_recorder,
                )
            except HostSafetyError:
                safety_fallback_used = True
                submit_final_summary_to_ollama = False
                if progress_callback is not None:
                    progress_callback(
                        "final draft summary: safety check failed; using non-generative summary"
                    )

    final_prompt, timestamp_utc = build_incomplete_draft_finalization_prompt(
        state=state,
        prompts=prompts,
        exchanges=exchanges,
        user_name=user_name,
        profile_history_note=profile_history_note,
        interruption_note=interruption_note,
        final_metadata_note=final_metadata_note,
        finalization_model_call=submit_final_summary_to_ollama,
        endpoint=runtime_endpoint,
        resource_profile=resource_profile_name,
        ollama_options=ollama_options,
        reasoning_effort=effort,
        now=now,
    )
    if submit_final_summary_to_ollama:
        try:
            final_chat_response = _submit_incomplete_draft_final_summary(
                model=model,
                endpoint=runtime_endpoint,
                exchanges=exchanges,
                final_prompt=final_prompt,
                timeout=timeout,
                empty_response_retries=empty_response_retries,
                ollama_options=ollama_options,
                reasoning_effort=effort,
                progress_callback=progress_callback,
                urlopen=urlopen,
            )
            final_summary = final_chat_response.content + "\n"
            final_summary_thoughts = final_chat_response.thoughts
            finalization_summary_source = f"{model} via Ollama"
        finally:
            if unload_model_after_run:
                model_unload_event = unload_model_with_telemetry(
                    paths=paths,
                    model=model,
                    completed_prompt_count=len(exchanges),
                    resource_profile=resource_profile_name,
                    allow_host_risk=allow_host_risk,
                    telemetry_recorder=telemetry_recorder,
                    host_safety_monitor_enabled=host_safety_monitor_enabled,
                    host_resource_sampler=host_resource_sampler,
                    previous_snapshot=previous_host_snapshot,
                    progress_callback=progress_callback,
                    which=which,
                    run_command=run_command,
                )
    else:
        final_summary = build_incomplete_draft_finalization_summary(
            state=state,
            prompts=prompts,
            exchanges=exchanges,
            profile_history_note=profile_history_note,
            interruption_note=interruption_note,
            final_metadata_note=final_metadata_note,
        )
        final_summary_thoughts = ()
        finalization_summary_source = "autorunner-generated non-model preservation summary block"

    source_markdown = paths.transcript_path.read_text(encoding="utf-8").rstrip()
    finalization_markdown = _append_finalization_markdown(
        source_markdown=source_markdown,
        final_prompt=final_prompt,
        final_summary=final_summary,
        final_summary_thoughts=final_summary_thoughts,
    )
    final_path.write_text(finalization_markdown, encoding="utf-8")

    source_digest = file_sha256(paths.transcript_path)
    final_digest = file_sha256(final_path)
    report = {
        "phase": "Incomplete Draft Finalization",
        "status": "completed",
        "archive_status": "run-local finalized incomplete Markdown draft; not copied to GC TEXT FILES",
        "topic": normalize_topic(_state_str(state, "topic")),
        "source_state_status": source_state_status,
        "automatic_finalization_policy": "state-gated",
        "finalization_trigger": finalization_trigger,
        "safety_fallback_used": safety_fallback_used,
        "completed_prompt_count": len(exchanges),
        "next_prompt": state.get("next_prompt"),
        "unsubmitted_canonical_prompts": _unsubmitted_prompt_range(len(exchanges)),
        "canonical_prompt_35_reached": False,
        "canonical_prompt_35_submitted": False,
        "final_draft_metadata_prompt_submitted_to_ollama": submit_final_summary_to_ollama,
        "finalization_model_call": submit_final_summary_to_ollama,
        "finalization_model_assistant_response_generated": submit_final_summary_to_ollama,
        "finalization_assistant_response_generated": submit_final_summary_to_ollama,
        "finalization_autorunner_summary_generated": not submit_final_summary_to_ollama,
        "finalization_summary_source": finalization_summary_source,
        "final_summary_thought_block_count": len(final_summary_thoughts),
        "final_summary_thoughts": list(final_summary_thoughts),
        "gc_text_files_write": False,
        "state_path": str(paths.state_path),
        "source_transcript_path": str(paths.transcript_path),
        "finalized_transcript_path": str(final_path),
        "final_prompt_fingerprint": prompt_fingerprint([final_prompt]),
        "final_summary_fingerprint": prompt_fingerprint([final_summary]),
        "finalized_at_utc": timestamp_utc,
        "source_sha256": source_digest,
        "finalized_sha256": final_digest,
        "resource_profile": resource_profile_name,
        "ollama_options": dict(ollama_options),
        "reasoning_effort": effort,
        "profile_history_note": normalize_single_line_value(profile_history_note, "profile history note"),
        "interruption_note": normalize_single_line_value(interruption_note, "interruption note"),
        "final_metadata_note": normalize_optional_single_line_value(final_metadata_note, "final metadata note"),
        "final_prompt": final_prompt,
        "final_summary": final_summary,
    }
    if safety_fallback_used:
        safety_report_path = safety_abort_report_path(paths)
        report["safety_abort_report_path"] = str(safety_report_path)
        report["safety_abort_report_exists"] = safety_report_path.exists()
    if telemetry_recorder.path.exists():
        report["host_safety_samples_path"] = str(telemetry_recorder.path)
    if model_unload_event is not None:
        report["model_unload"] = dict(model_unload_event)
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    return DraftFinalizationResult(
        topic=normalize_topic(_state_str(state, "topic")),
        completed_prompt_count=len(exchanges),
        next_prompt=state.get("next_prompt") if isinstance(state.get("next_prompt"), int) else None,
        finalized_transcript_path=final_path,
        finalization_report_path=report_path,
        state_path=paths.state_path,
        source_transcript_path=paths.transcript_path,
        final_prompt=final_prompt,
        final_prompt_fingerprint=prompt_fingerprint([final_prompt]),
        final_summary=final_summary,
        final_summary_fingerprint=prompt_fingerprint([final_summary]),
        final_summary_thoughts=final_summary_thoughts,
        finalization_model_call=submit_final_summary_to_ollama,
        finalization_summary_source=finalization_summary_source,
        timestamp_utc=timestamp_utc,
        source_sha256=source_digest,
        finalized_sha256=final_digest,
        gc_text_files_write=False,
    )


def write_staged_transcript_draft(
    *,
    topic: str,
    exchanges: Sequence[ChatExchange],
    output_dir: Path | str = DEFAULT_OUTPUT_DIR,
    model: str = DEFAULT_MODEL,
    endpoint: str = DEFAULT_OLLAMA_API_ENDPOINT,
    context_policy: str = DEFAULT_CONTEXT_POLICY,
    ollama_options: dict[str, int] | None = None,
    reasoning_effort: str = DEFAULT_REASONING_EFFORT,
    fingerprint: str,
    started_at_utc: str,
    completed_at_utc: str,
) -> tuple[Path, Path]:
    """Write a staged Markdown transcript and JSON sidecar metadata."""

    paths = phase3_output_paths(
        topic=topic,
        output_dir=output_dir,
        started_at_utc=completed_at_utc,
    )
    write_phase3_snapshot(
        topic=topic,
        prompts=generate_prompt_sequence(topic),
        exchanges=exchanges,
        paths=paths,
        model=model,
        endpoint=endpoint,
        context_policy=context_policy,
        ollama_options=ollama_options,
        reasoning_effort=reasoning_effort,
        fingerprint=fingerprint,
        started_at_utc=started_at_utc,
        updated_at_utc=completed_at_utc,
        status="completed",
    )
    return paths.transcript_path, paths.metadata_path


def run_phase3_draft(
    *,
    topic: str,
    output_dir: Path | str = DEFAULT_OUTPUT_DIR,
    model: str = DEFAULT_MODEL,
    endpoint: str = DEFAULT_OLLAMA_API_ENDPOINT,
    timeout: float = DEFAULT_CHAT_TIMEOUT_SECONDS,
    empty_response_retries: int = DEFAULT_EMPTY_RESPONSE_RETRIES,
    resource_profile: str | None = DEFAULT_PHASE3_RESOURCE_PROFILE,
    num_ctx: int | None = None,
    num_predict: int | None = None,
    reasoning_effort: str | None = DEFAULT_REASONING_EFFORT,
    stop_after_prompt: int | None = None,
    cooldown_seconds: float = 0.0,
    allow_host_risk: bool = False,
    host_safety_monitor_enabled: bool = True,
    host_resource_sampler: Callable[[], HostResourceSnapshot] = sample_host_resources,
    unload_model_after_run: bool = True,
    progress_callback: Callable[[str], None] | None = None,
    sleep: Callable[[float], None] = time.sleep,
    urlopen: Callable[..., Any] = urllib.request.urlopen,
    which: Callable[[str], str | None] = shutil.which,
    run_command: Callable[..., Any] = subprocess.run,
) -> DraftTranscriptResult:
    """Run prompts 1-34 through local Ollama and write a staged draft transcript."""

    model = require_supported_model(model, "Phase 3 draft generation")
    effort = normalize_reasoning_effort(reasoning_effort)
    prompts = generate_prompt_sequence(topic)
    validation = validate_generated_prompt_sequence(prompts, topic)
    if not validation.valid:
        raise PromptGenerationError("; ".join(validation.errors))
    if len(prompts) != PHASE3_PROMPT_COUNT:
        raise PromptGenerationError(f"Phase 3 requires exactly {PHASE3_PROMPT_COUNT} prompts.")

    probe = probe_ollama_runtime(
        model=model,
        endpoint=endpoint,
        timeout=min(timeout, DEFAULT_TIMEOUT_SECONDS),
        urlopen=urlopen,
        which=which,
    )
    if not probe.ready:
        detail = "; ".join(probe.errors) if probe.errors else "runtime probe did not pass"
        raise OllamaChatError(f"Ollama runtime is not ready for Phase 3: {detail}")

    if empty_response_retries < 0:
        raise ValueError("empty_response_retries must not be negative.")
    run_until = _validate_stop_after_prompt(stop_after_prompt)
    cooldown = _validate_cooldown_seconds(cooldown_seconds)
    resource_profile_name, ollama_options = resolve_ollama_generation_settings(
        resource_profile=resource_profile,
        num_ctx=num_ctx,
        num_predict=num_predict,
    )

    def progress(message: str) -> None:
        if progress_callback is not None:
            progress_callback(message)

    for warning in generation_setting_warnings(
        resource_profile=resource_profile_name,
        ollama_options=ollama_options,
        model=model,
    ):
        progress(f"warning: {warning}")

    started_at_utc = _utc_now_iso()
    paths = phase3_output_paths(
        topic=topic,
        output_dir=output_dir,
        started_at_utc=started_at_utc,
    )
    telemetry_recorder = create_host_telemetry_recorder(
        paths=paths,
        phase="Phase 3",
        topic=topic,
        resource_profile=resource_profile_name,
        ollama_options=ollama_options,
        reasoning_effort=effort,
    )
    exchanges: list[ChatExchange] = []
    messages: list[dict[str, str]] = []

    def write_safety_aborted_snapshot(error: HostSafetyError) -> None:
        aborted_at_utc = _utc_now_iso()
        failure = {
            "error": str(error),
            "completed_prompt_count": len(exchanges),
            "failed_at_utc": aborted_at_utc,
            "resource_profile": resource_profile_name,
            "ollama_options": dict(ollama_options),
            "reasoning_effort": effort,
            "safety_abort_report_path": str(safety_abort_report_path(paths)),
        }
        write_phase3_snapshot(
            topic=topic,
            prompts=prompts,
            exchanges=exchanges,
            paths=paths,
            model=model,
            endpoint=probe.api_endpoint,
            context_policy=DEFAULT_CONTEXT_POLICY,
            resource_profile=resource_profile_name,
            ollama_options=ollama_options,
            reasoning_effort=effort,
            fingerprint=validation.fingerprint,
            started_at_utc=started_at_utc,
            updated_at_utc=aborted_at_utc,
            status="safety-aborted",
            failure=failure,
            host_safety_samples_report_path=telemetry_recorder.path,
        )

    write_phase3_snapshot(
        topic=topic,
        prompts=prompts,
        exchanges=exchanges,
        paths=paths,
        model=model,
        endpoint=probe.api_endpoint,
        context_policy=DEFAULT_CONTEXT_POLICY,
        resource_profile=resource_profile_name,
        ollama_options=ollama_options,
        reasoning_effort=effort,
        fingerprint=validation.fingerprint,
        started_at_utc=started_at_utc,
        updated_at_utc=started_at_utc,
        status="running",
        host_safety_samples_report_path=telemetry_recorder.path,
    )

    previous_host_snapshot: HostResourceSnapshot | None = None
    try:
        if host_safety_monitor_enabled:
            try:
                previous_host_snapshot = _check_host_safety_or_abort(
                    paths=paths,
                    stage="preflight",
                    resource_profile=resource_profile_name,
                    ollama_options=ollama_options,
                    reasoning_effort=effort,
                    completed_prompt_count=0,
                    previous_snapshot=None,
                    allow_host_risk=allow_host_risk,
                    host_resource_sampler=host_resource_sampler,
                    progress_callback=progress_callback,
                    telemetry_recorder=telemetry_recorder,
                )
            except HostSafetyError as exc:
                write_safety_aborted_snapshot(exc)
                raise

        for index, prompt in enumerate(prompts[:run_until], start=1):
            if host_safety_monitor_enabled:
                try:
                    previous_host_snapshot = _check_host_safety_or_abort(
                        paths=paths,
                        stage=f"before prompt {index}",
                        resource_profile=resource_profile_name,
                        ollama_options=ollama_options,
                        reasoning_effort=effort,
                        completed_prompt_count=len(exchanges),
                        previous_snapshot=previous_host_snapshot,
                        allow_host_risk=allow_host_risk,
                        host_resource_sampler=host_resource_sampler,
                        progress_callback=progress_callback,
                        telemetry_recorder=telemetry_recorder,
                    )
                except HostSafetyError as exc:
                    write_safety_aborted_snapshot(exc)
                    raise

            progress(f"prompt {index}/{PHASE3_PROMPT_COUNT}: submitting")
            submitted_at_utc = _utc_now_iso()
            messages.append({"role": "user", "content": prompt})
            assistant_response = ""
            thoughts: tuple[str, ...] = ()
            attempts_used = 0
            for attempt in range(1, empty_response_retries + 2):
                attempts_used = attempt
                chat_response = call_ollama_chat_response(
                    messages,
                    model=model,
                    endpoint=probe.api_endpoint,
                    timeout=timeout,
                    ollama_options=ollama_options,
                    reasoning_effort=effort,
                    urlopen=urlopen,
                )
                assistant_response = chat_response.content
                thoughts = chat_response.thoughts
                if assistant_response:
                    break
                if attempt <= empty_response_retries:
                    progress(
                        f"prompt {index}/{PHASE3_PROMPT_COUNT}: empty response; retry {attempt}/{empty_response_retries}"
                    )

            if not assistant_response:
                completed_at_utc = _utc_now_iso()
                failure = {
                    "failed_prompt_index": index,
                    "failed_prompt": prompt,
                    "attempts": attempts_used,
                    "error": (
                        "Ollama returned an empty assistant response "
                        f"after {attempts_used} attempt(s)."
                    ),
                    "completed_prompt_count": len(exchanges),
                    "failed_at_utc": completed_at_utc,
                    "resource_profile": resource_profile_name,
                    "ollama_options": dict(ollama_options),
                    "reasoning_effort": effort,
                }
                write_phase3_snapshot(
                    topic=topic,
                    prompts=prompts,
                    exchanges=exchanges,
                    paths=paths,
                    model=model,
                    endpoint=probe.api_endpoint,
                    context_policy=DEFAULT_CONTEXT_POLICY,
                    resource_profile=resource_profile_name,
                    ollama_options=ollama_options,
                    reasoning_effort=effort,
                    fingerprint=validation.fingerprint,
                    started_at_utc=started_at_utc,
                    updated_at_utc=completed_at_utc,
                    status="failed",
                    failure=failure,
                    host_safety_samples_report_path=telemetry_recorder.path,
                )
                write_phase3_failure_metadata(
                    paths=paths,
                    failure=failure,
                )
                progress(f"prompt {index}/{PHASE3_PROMPT_COUNT}: failed")
                raise OllamaChatError(
                    f"{failure['error']} Partial draft: {paths.transcript_path}; "
                    f"failure metadata: {paths.failure_metadata_path}; state: {paths.state_path}"
                )

            messages.append({"role": "assistant", "content": assistant_response})
            exchanges.append(
                ChatExchange(
                    index=index,
                    user_prompt=prompt,
                    assistant_response=assistant_response,
                    submitted_at_utc=submitted_at_utc,
                    captured_at_utc=_utc_now_iso(),
                    thoughts=thoughts,
                    reasoning_effort=effort,
                )
            )
            write_phase3_snapshot(
                topic=topic,
                prompts=prompts,
                exchanges=exchanges,
                paths=paths,
                model=model,
                endpoint=probe.api_endpoint,
                context_policy=DEFAULT_CONTEXT_POLICY,
                resource_profile=resource_profile_name,
                ollama_options=ollama_options,
                reasoning_effort=effort,
                fingerprint=validation.fingerprint,
                started_at_utc=started_at_utc,
                updated_at_utc=_utc_now_iso(),
                status="running",
                host_safety_samples_report_path=telemetry_recorder.path,
            )
            progress(f"prompt {index}/{PHASE3_PROMPT_COUNT}: captured")

            if host_safety_monitor_enabled:
                try:
                    previous_host_snapshot = _check_host_safety_or_abort(
                        paths=paths,
                        stage=f"after prompt {index}",
                        resource_profile=resource_profile_name,
                        ollama_options=ollama_options,
                        reasoning_effort=effort,
                        completed_prompt_count=len(exchanges),
                        previous_snapshot=previous_host_snapshot,
                        allow_host_risk=allow_host_risk,
                        host_resource_sampler=host_resource_sampler,
                        progress_callback=progress_callback,
                        telemetry_recorder=telemetry_recorder,
                    )
                except HostSafetyError as exc:
                    write_safety_aborted_snapshot(exc)
                    raise

            if cooldown > 0 and index < run_until:
                progress(f"cooldown: sleeping {cooldown:g} second(s) before next prompt")
                sleep(cooldown)

        completed_at_utc = _utc_now_iso()
        final_status = "completed" if run_until == PHASE3_PROMPT_COUNT else "paused"
        write_phase3_snapshot(
            topic=topic,
            prompts=prompts,
            exchanges=exchanges,
            paths=paths,
            model=model,
            endpoint=probe.api_endpoint,
            context_policy=DEFAULT_CONTEXT_POLICY,
            resource_profile=resource_profile_name,
            ollama_options=ollama_options,
            reasoning_effort=effort,
            fingerprint=validation.fingerprint,
            started_at_utc=started_at_utc,
            updated_at_utc=completed_at_utc,
            status=final_status,
            host_safety_samples_report_path=telemetry_recorder.path,
        )
        if final_status == "paused":
            progress(f"Phase 3 run paused after prompt {run_until}/{PHASE3_PROMPT_COUNT}")
    finally:
        if unload_model_after_run:
            unload_model_with_telemetry(
                paths=paths,
                model=model,
                completed_prompt_count=len(exchanges),
                resource_profile=resource_profile_name,
                allow_host_risk=allow_host_risk,
                telemetry_recorder=telemetry_recorder,
                host_safety_monitor_enabled=host_safety_monitor_enabled,
                host_resource_sampler=host_resource_sampler,
                previous_snapshot=previous_host_snapshot,
                progress_callback=progress_callback,
                which=which,
                run_command=run_command,
            )

    return DraftTranscriptResult(
        topic=normalize_topic(topic),
        model=model,
        api_endpoint=probe.api_endpoint,
        context_policy=DEFAULT_CONTEXT_POLICY,
        prompt_count=len(exchanges),
        prompt_fingerprint=validation.fingerprint,
        run_id=paths.run_id,
        run_dir=paths.run_dir,
        transcript_path=paths.transcript_path,
        metadata_path=paths.metadata_path,
        state_path=paths.state_path,
        started_at_utc=started_at_utc,
        completed_at_utc=completed_at_utc if final_status == "completed" else "",
        exchanges=tuple(exchanges),
        failure_metadata_path=None,
        status=final_status,
        resource_profile=resource_profile_name,
        ollama_options=dict(ollama_options),
        reasoning_effort=effort,
    )


def _messages_from_exchanges(exchanges: Sequence[ChatExchange]) -> list[dict[str, str]]:
    messages: list[dict[str, str]] = []
    for exchange in exchanges:
        messages.append({"role": "user", "content": exchange.user_prompt})
        messages.append({"role": "assistant", "content": exchange.assistant_response})
    return messages


def resume_phase3_draft(
    *,
    state_path: Path | str,
    timeout: float = DEFAULT_CHAT_TIMEOUT_SECONDS,
    empty_response_retries: int = DEFAULT_EMPTY_RESPONSE_RETRIES,
    resource_profile: str | None = None,
    num_ctx: int | None = None,
    num_predict: int | None = None,
    reasoning_effort: str | None = None,
    stop_after_prompt: int | None = None,
    cooldown_seconds: float = 0.0,
    allow_host_risk: bool = False,
    host_safety_monitor_enabled: bool = True,
    host_resource_sampler: Callable[[], HostResourceSnapshot] = sample_host_resources,
    unload_model_after_run: bool = True,
    progress_callback: Callable[[str], None] | None = None,
    sleep: Callable[[float], None] = time.sleep,
    urlopen: Callable[..., Any] = urllib.request.urlopen,
    which: Callable[[str], str | None] = shutil.which,
    run_command: Callable[..., Any] = subprocess.run,
) -> DraftTranscriptResult:
    """Resume a structured Phase 3 run from its validated ``state.json``."""

    state, paths, prompts, saved_exchanges = load_phase3_resume_state(state_path)
    model = _state_str(state, "model")
    endpoint = normalize_ollama_api_endpoint(_state_str(state, "api_endpoint"))
    topic = normalize_topic(_state_str(state, "topic"))
    fingerprint = _state_str(state, "prompt_fingerprint")
    started_at_utc = _state_str(state, "started_at_utc")
    effort = normalize_reasoning_effort(reasoning_effort or _state_reasoning_effort(state))

    probe = probe_ollama_runtime(
        model=model,
        endpoint=endpoint,
        timeout=min(timeout, DEFAULT_TIMEOUT_SECONDS),
        urlopen=urlopen,
        which=which,
    )
    if not probe.ready:
        detail = "; ".join(probe.errors) if probe.errors else "runtime probe did not pass"
        raise OllamaChatError(f"Ollama runtime is not ready for Phase 3 resume: {detail}")

    if empty_response_retries < 0:
        raise ValueError("empty_response_retries must not be negative.")
    run_until = _validate_stop_after_prompt(stop_after_prompt)
    cooldown = _validate_cooldown_seconds(cooldown_seconds)
    if run_until <= len(saved_exchanges):
        raise ValueError("stop_after_prompt must be greater than the number of completed exchanges.")
    resource_profile_name, ollama_options = resolve_ollama_generation_settings(
        resource_profile=resource_profile,
        num_ctx=num_ctx,
        num_predict=num_predict,
        fallback_options=_state_ollama_options(state),
        fallback_resource_profile=_state_resource_profile(state),
    )

    def progress(message: str) -> None:
        if progress_callback is not None:
            progress_callback(message)

    for warning in generation_setting_warnings(
        resource_profile=resource_profile_name,
        ollama_options=ollama_options,
        model=model,
    ):
        progress(f"warning: {warning}")

    telemetry_recorder = create_host_telemetry_recorder(
        paths=paths,
        phase="Phase 3 Resume",
        topic=topic,
        resource_profile=resource_profile_name,
        ollama_options=ollama_options,
        reasoning_effort=effort,
    )
    exchanges = list(saved_exchanges)
    messages = _messages_from_exchanges(exchanges)
    preserve_existing_failure_metadata(paths)

    def write_safety_aborted_snapshot(error: HostSafetyError) -> None:
        aborted_at_utc = _utc_now_iso()
        failure = {
            "error": str(error),
            "completed_prompt_count": len(exchanges),
            "failed_at_utc": aborted_at_utc,
            "resource_profile": resource_profile_name,
            "ollama_options": dict(ollama_options),
            "reasoning_effort": effort,
            "safety_abort_report_path": str(safety_abort_report_path(paths)),
        }
        write_phase3_snapshot(
            topic=topic,
            prompts=prompts,
            exchanges=exchanges,
            paths=paths,
            model=model,
            endpoint=probe.api_endpoint,
            context_policy=DEFAULT_CONTEXT_POLICY,
            resource_profile=resource_profile_name,
            ollama_options=ollama_options,
            reasoning_effort=effort,
            fingerprint=fingerprint,
            started_at_utc=started_at_utc,
            updated_at_utc=aborted_at_utc,
            status="safety-aborted",
            failure=failure,
            host_safety_samples_report_path=telemetry_recorder.path,
        )

    write_phase3_snapshot(
        topic=topic,
        prompts=prompts,
        exchanges=exchanges,
        paths=paths,
        model=model,
        endpoint=probe.api_endpoint,
        context_policy=DEFAULT_CONTEXT_POLICY,
        resource_profile=resource_profile_name,
        ollama_options=ollama_options,
        reasoning_effort=effort,
        fingerprint=fingerprint,
        started_at_utc=started_at_utc,
        updated_at_utc=_utc_now_iso(),
        status="running",
        host_safety_samples_report_path=telemetry_recorder.path,
    )

    start_index = len(exchanges) + 1
    progress(
        f"resuming Phase 3 run {paths.run_id} from prompt "
        f"{start_index}/{PHASE3_PROMPT_COUNT}"
    )

    previous_host_snapshot: HostResourceSnapshot | None = None
    try:
        if host_safety_monitor_enabled:
            try:
                previous_host_snapshot = _check_host_safety_or_abort(
                    paths=paths,
                    stage="resume preflight",
                    resource_profile=resource_profile_name,
                    ollama_options=ollama_options,
                    reasoning_effort=effort,
                    completed_prompt_count=len(exchanges),
                    previous_snapshot=None,
                    allow_host_risk=allow_host_risk,
                    host_resource_sampler=host_resource_sampler,
                    progress_callback=progress_callback,
                    telemetry_recorder=telemetry_recorder,
                )
            except HostSafetyError as exc:
                write_safety_aborted_snapshot(exc)
                raise

        for index in range(start_index, run_until + 1):
            if host_safety_monitor_enabled:
                try:
                    previous_host_snapshot = _check_host_safety_or_abort(
                        paths=paths,
                        stage=f"before prompt {index}",
                        resource_profile=resource_profile_name,
                        ollama_options=ollama_options,
                        reasoning_effort=effort,
                        completed_prompt_count=len(exchanges),
                        previous_snapshot=previous_host_snapshot,
                        allow_host_risk=allow_host_risk,
                        host_resource_sampler=host_resource_sampler,
                        progress_callback=progress_callback,
                        telemetry_recorder=telemetry_recorder,
                    )
                except HostSafetyError as exc:
                    write_safety_aborted_snapshot(exc)
                    raise

            prompt = prompts[index - 1]
            progress(f"prompt {index}/{PHASE3_PROMPT_COUNT}: submitting")
            submitted_at_utc = _utc_now_iso()
            messages.append({"role": "user", "content": prompt})
            assistant_response = ""
            thoughts: tuple[str, ...] = ()
            attempts_used = 0
            for attempt in range(1, empty_response_retries + 2):
                attempts_used = attempt
                chat_response = call_ollama_chat_response(
                    messages,
                    model=model,
                    endpoint=probe.api_endpoint,
                    timeout=timeout,
                    ollama_options=ollama_options,
                    reasoning_effort=effort,
                    urlopen=urlopen,
                )
                assistant_response = chat_response.content
                thoughts = chat_response.thoughts
                if assistant_response:
                    break
                if attempt <= empty_response_retries:
                    progress(
                        f"prompt {index}/{PHASE3_PROMPT_COUNT}: empty response; retry {attempt}/{empty_response_retries}"
                    )

            if not assistant_response:
                failed_at_utc = _utc_now_iso()
                failure = {
                    "failed_prompt_index": index,
                    "failed_prompt": prompt,
                    "attempts": attempts_used,
                    "error": (
                        "Ollama returned an empty assistant response "
                        f"after {attempts_used} attempt(s)."
                    ),
                    "completed_prompt_count": len(exchanges),
                    "failed_at_utc": failed_at_utc,
                    "resource_profile": resource_profile_name,
                    "ollama_options": dict(ollama_options),
                    "reasoning_effort": effort,
                }
                write_phase3_snapshot(
                    topic=topic,
                    prompts=prompts,
                    exchanges=exchanges,
                    paths=paths,
                    model=model,
                    endpoint=probe.api_endpoint,
                    context_policy=DEFAULT_CONTEXT_POLICY,
                    resource_profile=resource_profile_name,
                    ollama_options=ollama_options,
                    reasoning_effort=effort,
                    fingerprint=fingerprint,
                    started_at_utc=started_at_utc,
                    updated_at_utc=failed_at_utc,
                    status="failed",
                    failure=failure,
                    host_safety_samples_report_path=telemetry_recorder.path,
                )
                write_phase3_failure_metadata(paths=paths, failure=failure)
                progress(f"prompt {index}/{PHASE3_PROMPT_COUNT}: failed")
                raise OllamaChatError(
                    f"{failure['error']} Partial draft: {paths.transcript_path}; "
                    f"failure metadata: {paths.failure_metadata_path}; state: {paths.state_path}"
                )

            messages.append({"role": "assistant", "content": assistant_response})
            exchanges.append(
                ChatExchange(
                    index=index,
                    user_prompt=prompt,
                    assistant_response=assistant_response,
                    submitted_at_utc=submitted_at_utc,
                    captured_at_utc=_utc_now_iso(),
                    thoughts=thoughts,
                    reasoning_effort=effort,
                )
            )
            write_phase3_snapshot(
                topic=topic,
                prompts=prompts,
                exchanges=exchanges,
                paths=paths,
                model=model,
                endpoint=probe.api_endpoint,
                context_policy=DEFAULT_CONTEXT_POLICY,
                resource_profile=resource_profile_name,
                ollama_options=ollama_options,
                reasoning_effort=effort,
                fingerprint=fingerprint,
                started_at_utc=started_at_utc,
                updated_at_utc=_utc_now_iso(),
                status="running",
                host_safety_samples_report_path=telemetry_recorder.path,
            )
            progress(f"prompt {index}/{PHASE3_PROMPT_COUNT}: captured")

            if host_safety_monitor_enabled:
                try:
                    previous_host_snapshot = _check_host_safety_or_abort(
                        paths=paths,
                        stage=f"after prompt {index}",
                        resource_profile=resource_profile_name,
                        ollama_options=ollama_options,
                        reasoning_effort=effort,
                        completed_prompt_count=len(exchanges),
                        previous_snapshot=previous_host_snapshot,
                        allow_host_risk=allow_host_risk,
                        host_resource_sampler=host_resource_sampler,
                        progress_callback=progress_callback,
                        telemetry_recorder=telemetry_recorder,
                    )
                except HostSafetyError as exc:
                    write_safety_aborted_snapshot(exc)
                    raise

            if cooldown > 0 and index < run_until:
                progress(f"cooldown: sleeping {cooldown:g} second(s) before next prompt")
                sleep(cooldown)

        completed_at_utc = _utc_now_iso()
        final_status = "completed" if run_until == PHASE3_PROMPT_COUNT else "paused"
        write_phase3_snapshot(
            topic=topic,
            prompts=prompts,
            exchanges=exchanges,
            paths=paths,
            model=model,
            endpoint=probe.api_endpoint,
            context_policy=DEFAULT_CONTEXT_POLICY,
            resource_profile=resource_profile_name,
            ollama_options=ollama_options,
            reasoning_effort=effort,
            fingerprint=fingerprint,
            started_at_utc=started_at_utc,
            updated_at_utc=completed_at_utc,
            status=final_status,
            host_safety_samples_report_path=telemetry_recorder.path,
        )
        if final_status == "paused":
            progress(f"Phase 3 run paused after prompt {run_until}/{PHASE3_PROMPT_COUNT}")
    finally:
        if unload_model_after_run:
            unload_model_with_telemetry(
                paths=paths,
                model=model,
                completed_prompt_count=len(exchanges),
                resource_profile=resource_profile_name,
                allow_host_risk=allow_host_risk,
                telemetry_recorder=telemetry_recorder,
                host_safety_monitor_enabled=host_safety_monitor_enabled,
                host_resource_sampler=host_resource_sampler,
                previous_snapshot=previous_host_snapshot,
                progress_callback=progress_callback,
                which=which,
                run_command=run_command,
            )

    return DraftTranscriptResult(
        topic=topic,
        model=model,
        api_endpoint=probe.api_endpoint,
        context_policy=DEFAULT_CONTEXT_POLICY,
        prompt_count=len(exchanges),
        prompt_fingerprint=fingerprint,
        run_id=paths.run_id,
        run_dir=paths.run_dir,
        transcript_path=paths.transcript_path,
        metadata_path=paths.metadata_path,
        state_path=paths.state_path,
        started_at_utc=started_at_utc,
        completed_at_utc=completed_at_utc if final_status == "completed" else "",
        exchanges=tuple(exchanges),
        failure_metadata_path=None,
        status=final_status,
        resource_profile=resource_profile_name,
        ollama_options=dict(ollama_options),
        reasoning_effort=effort,
    )


def submit_prompt35(
    *,
    state_path: Path | str,
    user_name: str = DEFAULT_PROMPT35_USER_NAME,
    timeout: float = DEFAULT_CHAT_TIMEOUT_SECONDS,
    empty_response_retries: int = DEFAULT_EMPTY_RESPONSE_RETRIES,
    resource_profile: str | None = None,
    num_ctx: int | None = None,
    num_predict: int | None = None,
    reasoning_effort: str | None = None,
    allow_host_risk: bool = False,
    host_safety_monitor_enabled: bool = True,
    host_resource_sampler: Callable[[], HostResourceSnapshot] = sample_host_resources,
    unload_model_after_run: bool = True,
    progress_callback: Callable[[str], None] | None = None,
    urlopen: Callable[..., Any] = urllib.request.urlopen,
    which: Callable[[str], str | None] = shutil.which,
    run_command: Callable[..., Any] = subprocess.run,
    now: datetime | None = None,
) -> Phase4SubmissionResult:
    """Submit Prompt #35 and write a 35x35 staged draft."""

    state, paths, prompts_1_34, exchanges_1_34 = load_phase4_base_state(state_path)
    model = _state_str(state, "model")
    endpoint = normalize_ollama_api_endpoint(_state_str(state, "api_endpoint"))
    topic = normalize_topic(_state_str(state, "topic"))
    context_policy = _state_str(state, "context_policy")
    started_at_utc = _state_str(state, "started_at_utc")
    fingerprint_1_34 = _state_str(state, "prompt_fingerprint")
    effort = normalize_reasoning_effort(reasoning_effort or _state_reasoning_effort(state))

    probe = probe_ollama_runtime(
        model=model,
        endpoint=endpoint,
        timeout=min(timeout, DEFAULT_TIMEOUT_SECONDS),
        urlopen=urlopen,
        which=which,
    )
    if not probe.ready:
        detail = "; ".join(probe.errors) if probe.errors else "runtime probe did not pass"
        raise OllamaChatError(f"Ollama runtime is not ready for Prompt #35: {detail}")

    if empty_response_retries < 0:
        raise ValueError("empty_response_retries must not be negative.")
    resource_profile_name, ollama_options = resolve_ollama_generation_settings(
        resource_profile=resource_profile,
        num_ctx=num_ctx,
        num_predict=num_predict,
        fallback_options=_state_ollama_options(state),
        fallback_resource_profile=_state_resource_profile(state),
    )
    telemetry_recorder = create_host_telemetry_recorder(
        paths=paths,
        phase="Phase 4",
        topic=topic,
        resource_profile=resource_profile_name,
        ollama_options=ollama_options,
        reasoning_effort=effort,
    )
    previous_host_snapshot: HostResourceSnapshot | None = None
    model_unload_event: dict[str, Any] | None = None

    def progress(message: str) -> None:
        if progress_callback is not None:
            progress_callback(message)

    for warning in generation_setting_warnings(
        resource_profile=resource_profile_name,
        ollama_options=ollama_options,
        model=model,
    ):
        progress(f"warning: {warning}")

    prompt_35, submitted_at_utc = build_prompt35_candidate(
        topic=topic,
        user_name=user_name,
        model=model,
        endpoint=probe.api_endpoint,
        context_policy=context_policy,
        ollama_options=ollama_options,
        reasoning_effort=effort,
        now=now,
    )
    prompt_35_path = prompt35_candidate_path(paths)
    prompt_35_path.write_text(prompt_35, encoding="utf-8")
    prompt_35_fp = prompt_fingerprint([prompt_35])

    preserve_existing_failure_metadata(paths)

    if host_safety_monitor_enabled:
        try:
            previous_host_snapshot = _check_host_safety_or_abort(
                paths=paths,
                stage="before Prompt #35",
                resource_profile=resource_profile_name,
                ollama_options=ollama_options,
                reasoning_effort=effort,
                completed_prompt_count=len(exchanges_1_34),
                previous_snapshot=None,
                allow_host_risk=allow_host_risk,
                host_resource_sampler=host_resource_sampler,
                progress_callback=progress_callback,
                telemetry_recorder=telemetry_recorder,
            )
        except HostSafetyError as exc:
            failed_at_utc = _utc_now_iso()
            failure = {
                "failed_prompt_index": PROMPT35_INDEX,
                "failed_prompt": prompt_35,
                "error": str(exc),
                "completed_prompt_count": len(exchanges_1_34),
                "failed_at_utc": failed_at_utc,
                "resource_profile": resource_profile_name,
                "ollama_options": dict(ollama_options),
                "reasoning_effort": effort,
                "safety_abort_report_path": str(safety_abort_report_path(paths)),
            }
            write_phase4_snapshot(
                topic=topic,
                prompts_1_34=prompts_1_34,
                prompt_35=prompt_35,
                exchanges=exchanges_1_34,
                paths=paths,
                model=model,
                endpoint=probe.api_endpoint,
                context_policy=context_policy,
                resource_profile=resource_profile_name,
                ollama_options=ollama_options,
                reasoning_effort=effort,
                prompt_fingerprint_1_34=fingerprint_1_34,
                prompt_35_fingerprint=prompt_35_fp,
                started_at_utc=started_at_utc,
                prompt_35_submitted_at_utc=submitted_at_utc,
                updated_at_utc=failed_at_utc,
                status="safety-aborted",
                failure=failure,
                host_safety_samples_report_path=telemetry_recorder.path,
            )
            if unload_model_after_run:
                unload_model_with_telemetry(
                    paths=paths,
                    model=model,
                    completed_prompt_count=len(exchanges_1_34),
                    resource_profile=resource_profile_name,
                    allow_host_risk=allow_host_risk,
                    telemetry_recorder=telemetry_recorder,
                    host_safety_monitor_enabled=host_safety_monitor_enabled,
                    host_resource_sampler=host_resource_sampler,
                    previous_snapshot=previous_host_snapshot,
                    progress_callback=progress_callback,
                    which=which,
                    run_command=run_command,
                )
            raise

    messages = _messages_from_exchanges(exchanges_1_34)
    messages.append({"role": "user", "content": prompt_35})
    assistant_response = ""
    thoughts: tuple[str, ...] = ()
    attempts_used = 0
    progress(f"prompt {PROMPT35_INDEX}/{PROMPT35_INDEX}: submitting")
    try:
        for attempt in range(1, empty_response_retries + 2):
            attempts_used = attempt
            chat_response = call_ollama_chat_response(
                messages,
                model=model,
                endpoint=probe.api_endpoint,
                timeout=timeout,
                ollama_options=ollama_options,
                reasoning_effort=effort,
                urlopen=urlopen,
            )
            assistant_response = chat_response.content
            thoughts = chat_response.thoughts
            if assistant_response:
                break
            if attempt <= empty_response_retries:
                progress(
                    f"prompt {PROMPT35_INDEX}/{PROMPT35_INDEX}: empty response; "
                    f"retry {attempt}/{empty_response_retries}"
                )
    finally:
        if unload_model_after_run:
            model_unload_event = unload_model_with_telemetry(
                paths=paths,
                model=model,
                completed_prompt_count=(
                    len(exchanges_1_34) + 1 if assistant_response else len(exchanges_1_34)
                ),
                resource_profile=resource_profile_name,
                allow_host_risk=allow_host_risk,
                telemetry_recorder=telemetry_recorder,
                host_safety_monitor_enabled=host_safety_monitor_enabled,
                host_resource_sampler=host_resource_sampler,
                previous_snapshot=previous_host_snapshot,
                progress_callback=progress_callback,
                which=which,
                run_command=run_command,
            )

    if not assistant_response:
        failed_at_utc = _utc_now_iso()
        failure = {
            "failed_prompt_index": PROMPT35_INDEX,
            "failed_prompt": prompt_35,
            "attempts": attempts_used,
            "error": (
                "Ollama returned an empty assistant response "
                f"after {attempts_used} attempt(s)."
            ),
            "completed_prompt_count": len(exchanges_1_34),
            "failed_at_utc": failed_at_utc,
            "resource_profile": resource_profile_name,
            "ollama_options": dict(ollama_options),
            "reasoning_effort": effort,
        }
        write_phase4_snapshot(
            topic=topic,
            prompts_1_34=prompts_1_34,
            prompt_35=prompt_35,
            exchanges=exchanges_1_34,
            paths=paths,
            model=model,
            endpoint=probe.api_endpoint,
            context_policy=context_policy,
            resource_profile=resource_profile_name,
            ollama_options=ollama_options,
            reasoning_effort=effort,
            prompt_fingerprint_1_34=fingerprint_1_34,
            prompt_35_fingerprint=prompt_35_fp,
            started_at_utc=started_at_utc,
            prompt_35_submitted_at_utc=submitted_at_utc,
            updated_at_utc=failed_at_utc,
            status="failed",
            failure=failure,
            host_safety_samples_report_path=telemetry_recorder.path,
            model_unload=model_unload_event,
        )
        write_phase4_failure_metadata(paths=paths, failure=failure)
        progress(f"prompt {PROMPT35_INDEX}/{PROMPT35_INDEX}: failed")
        raise OllamaChatError(
            f"{failure['error']} Partial draft: {paths.transcript_path}; "
            f"failure metadata: {paths.failure_metadata_path}; state: {paths.state_path}"
        )

    exchanges = list(exchanges_1_34)
    exchanges.append(
        ChatExchange(
            index=PROMPT35_INDEX,
            user_prompt=prompt_35,
            assistant_response=assistant_response,
            submitted_at_utc=submitted_at_utc,
            captured_at_utc=_utc_now_iso(),
            thoughts=thoughts,
            reasoning_effort=effort,
        )
    )
    completed_at_utc = _utc_now_iso()
    write_phase4_snapshot(
        topic=topic,
        prompts_1_34=prompts_1_34,
        prompt_35=prompt_35,
        exchanges=exchanges,
        paths=paths,
        model=model,
        endpoint=probe.api_endpoint,
        context_policy=context_policy,
        resource_profile=resource_profile_name,
        ollama_options=ollama_options,
        reasoning_effort=effort,
        prompt_fingerprint_1_34=fingerprint_1_34,
        prompt_35_fingerprint=prompt_35_fp,
        started_at_utc=started_at_utc,
        prompt_35_submitted_at_utc=submitted_at_utc,
        updated_at_utc=completed_at_utc,
        status="completed",
        host_safety_samples_report_path=telemetry_recorder.path,
        model_unload=model_unload_event,
    )
    progress(f"prompt {PROMPT35_INDEX}/{PROMPT35_INDEX}: captured")

    return Phase4SubmissionResult(
        topic=topic,
        model=model,
        api_endpoint=probe.api_endpoint,
        context_policy=context_policy,
        prompt_count=len(exchanges),
        assistant_response_count=len(exchanges),
        prompt_35=prompt_35,
        prompt_35_path=prompt_35_path,
        prompt_35_fingerprint=prompt_35_fp,
        run_id=paths.run_id,
        run_dir=paths.run_dir,
        transcript_path=paths.transcript_path,
        metadata_path=paths.metadata_path,
        state_path=paths.state_path,
        submitted_at_utc=submitted_at_utc,
        completed_at_utc=completed_at_utc,
        exchanges=tuple(exchanges),
        failure_metadata_path=None,
        resource_profile=resource_profile_name,
        ollama_options=dict(ollama_options),
        reasoning_effort=effort,
    )


def _require_completed_phase4_export_state(state_path: Path | str) -> tuple[dict[str, Any], Phase3RunPaths]:
    paths = phase3_paths_from_state_path(state_path)
    state = _load_json_object(paths.state_path)

    if state.get("state_schema_version") != 1:
        raise ValueError("Unsupported or missing state_schema_version.")
    if state.get("phase") != "Phase 4" or state.get("status") != "completed":
        raise ValueError("Phase 6 export requires a completed Phase 4 state.")
    if state.get("prompt_35_included") is not True:
        raise ValueError("Phase 6 export requires Prompt #35 to be included.")
    if state.get("last_completed_prompt") != PROMPT35_INDEX:
        raise ValueError("Phase 6 export requires last_completed_prompt to be 35.")
    if state.get("next_prompt") is not None:
        raise ValueError("Phase 6 export requires next_prompt to be null.")

    topic = normalize_topic(_state_str(state, "topic"))
    require_supported_model(_state_str(state, "model"), "Phase 6 export")
    _state_reasoning_effort(state)
    prompts = state.get("prompts")
    if not isinstance(prompts, list) or len(prompts) != PROMPT35_INDEX:
        raise ValueError("Phase 6 export requires exactly 35 prompts in state.")
    expected_prompts = generate_prompt_sequence(topic)
    if tuple(prompts[:PHASE3_PROMPT_COUNT]) != expected_prompts:
        raise ValueError("State prompts 1-34 do not match the canonical prompt sequence.")

    exchanges = state.get("exchanges")
    if not isinstance(exchanges, list) or len(exchanges) != PROMPT35_INDEX:
        raise ValueError("Phase 6 export requires exactly 35 completed exchanges.")
    for index, entry in enumerate(exchanges, start=1):
        expected_prompt = prompts[index - 1]
        _exchange_from_state(entry, index, expected_prompt)

    _state_path_matches(state, "run_dir", paths.run_dir)
    _state_path_matches(state, "transcript_path", paths.transcript_path)
    _state_path_matches(state, "metadata_path", paths.metadata_path)
    _state_path_matches(state, "state_path", paths.state_path)
    _state_path_matches(state, "failure_metadata_path", paths.failure_metadata_path)

    if not paths.transcript_path.exists():
        raise ValueError(f"Transcript draft does not exist: {paths.transcript_path}")
    if paths.transcript_path.suffix.lower() != ".md":
        raise ValueError("Phase 6 export source transcript must be a Markdown .md file.")
    markdown = paths.transcript_path.read_text(encoding="utf-8")
    if markdown.count("## USER") != PROMPT35_INDEX or markdown.count("## ASSISTANT") != PROMPT35_INDEX:
        raise ValueError("Phase 6 export requires a 35 USER / 35 ASSISTANT Markdown transcript.")

    return state, paths


def _require_finalized_incomplete_draft_export_state(
    state_path: Path | str,
) -> tuple[dict[str, Any], Phase3RunPaths, dict[str, Any], Path]:
    """Load and validate a finalized incomplete draft before archive-candidate export."""

    state, paths, _prompts, exchanges = load_incomplete_phase3_draft_state(state_path)
    final_path = finalized_draft_path(paths)
    report_path = draft_finalization_report_path(paths)
    if not final_path.exists():
        raise ValueError(
            "Run-local finalized draft does not exist; run finalize-draft first: "
            f"{final_path}"
        )
    if final_path.suffix.lower() != ".md":
        raise ValueError("Incomplete draft export source must be a Markdown .md file.")
    report = _load_json_object(report_path)
    if report.get("phase") != "Incomplete Draft Finalization" or report.get("status") != "completed":
        raise ValueError("Incomplete draft export requires a completed finalization report.")
    if report.get("gc_text_files_write") is not False:
        raise ValueError("Incomplete draft export refuses a finalization report that wrote to GC TEXT FILES.")
    if report.get("canonical_prompt_35_submitted") is not False:
        raise ValueError("Incomplete draft export requires canonical Prompt #35 to be unsubmitted.")
    if report.get("completed_prompt_count") != len(exchanges):
        raise ValueError("Finalization report completed_prompt_count does not match state.")
    _state_path_matches(report, "state_path", paths.state_path)
    _state_path_matches(report, "source_transcript_path", paths.transcript_path)
    _state_path_matches(report, "finalized_transcript_path", final_path)

    finalized_at_utc = _state_str(report, "finalized_at_utc")
    _parse_utc_iso8601(finalized_at_utc)
    markdown = final_path.read_text(encoding="utf-8")
    expected_role_count = len(exchanges) + 1
    if (
        markdown.count("## USER") != expected_role_count
        or markdown.count("## ASSISTANT") != expected_role_count
    ):
        raise ValueError("Finalized draft role-block count does not match completed exchanges plus finalization.")
    if "INCOMPLETE GPT-OSS-20B OLLAMA AUTORUNNER DRAFT" not in markdown:
        raise ValueError("Finalized draft does not contain the incomplete-draft title marker.")
    reported_digest = report.get("finalized_sha256")
    if isinstance(reported_digest, str) and reported_digest.strip():
        actual_digest = file_sha256(final_path)
        if actual_digest != reported_digest:
            raise ValueError("Finalized draft checksum does not match finalization report.")

    return state, paths, report, final_path


def archive_candidate_path_for_export(
    *,
    topic: str,
    utc_iso: str,
    archive_candidates_dir: Path | str = DEFAULT_ARCHIVE_CANDIDATES_DIR,
) -> Path:
    """Return the move-ready Markdown candidate path for a Phase 6 export."""

    candidate_dir = Path(archive_candidates_dir).expanduser().resolve()
    _require_not_gc_text_files(candidate_dir)
    return candidate_dir / archive_filename_from_timestamp(topic=topic, utc_iso=utc_iso)


def archive_candidate_path_for_draft_export(
    *,
    topic: str,
    utc_iso: str,
    archive_candidates_dir: Path | str = DEFAULT_ARCHIVE_CANDIDATES_DIR,
) -> Path:
    """Return the move-ready Markdown candidate path for an incomplete draft export."""

    candidate_dir = Path(archive_candidates_dir).expanduser().resolve()
    _require_not_gc_text_files(candidate_dir)
    return candidate_dir / draft_archive_filename_from_timestamp(topic=topic, utc_iso=utc_iso)


def export_completed_transcript(
    *,
    state_path: Path | str,
    confirm_export: bool = False,
    archive_candidates_dir: Path | str = DEFAULT_ARCHIVE_CANDIDATES_DIR,
    now: datetime | None = None,
) -> ArchiveExportResult:
    """Prepare one completed Markdown archive candidate from Autorunner state."""

    state, paths = _require_completed_phase4_export_state(state_path)
    topic = normalize_topic(_state_str(state, "topic"))
    submitted_at_utc = _state_str(state, "prompt_35_submitted_at_utc")
    reasoning_effort = _state_reasoning_effort(state)
    thought_count = state.get("thought_block_count")
    if not isinstance(thought_count, int):
        thought_count = 0

    archive_candidate_path = archive_candidate_path_for_export(
        topic=topic,
        utc_iso=submitted_at_utc,
        archive_candidates_dir=archive_candidates_dir,
    )
    if archive_candidate_path.exists():
        raise ValueError(f"Archive candidate already exists; refusing to overwrite: {archive_candidate_path}")

    source_digest = file_sha256(paths.transcript_path)
    if not confirm_export:
        return ArchiveExportResult(
            source_transcript_path=paths.transcript_path,
            archive_candidate_path=archive_candidate_path,
            export_report_path=None,
            source_sha256=source_digest,
            archive_candidate_sha256=None,
            candidate_prepared=False,
            gc_text_files_write=False,
            manual_archive_placement_required=True,
            manual_archive_category_required=True,
        )

    archive_candidate_path.parent.mkdir(parents=True, exist_ok=True)
    with paths.transcript_path.open("rb") as source, archive_candidate_path.open("xb") as destination:
        shutil.copyfileobj(source, destination)
    candidate_digest = file_sha256(archive_candidate_path)
    if candidate_digest != source_digest:
        raise ValueError("Archive candidate checksum mismatch after copy.")

    exported_at_utc = _coerce_utc_datetime(now).isoformat().replace("+00:00", "Z")
    report_dir = paths.run_dir / EXPORT_REPORTS_SUBDIR
    report_dir.mkdir(parents=True, exist_ok=True)
    report_path = _unique_path(report_dir / f"{_timestamp_for_filename(exported_at_utc)}_archive_export.json")
    report = {
        "phase": "Phase 6",
        "status": "completed",
        "archive_status": "Markdown archive candidate prepared outside GC TEXT FILES",
        "topic": topic,
        "source_transcript_path": str(paths.transcript_path),
        "archive_candidate_path": str(archive_candidate_path),
        "source_sha256": source_digest,
        "archive_candidate_sha256": candidate_digest,
        "reasoning_effort": reasoning_effort,
        "thought_capture": state.get("thought_capture", DEFAULT_THOUGHT_CAPTURE_POLICY),
        "thought_source": state.get("thought_source", DEFAULT_THOUGHT_SOURCE),
        "thought_block_count": thought_count,
        "candidate_prepared": True,
        "gc_text_files_write": False,
        "manual_archive_placement_required": True,
        "manual_archive_category_required": True,
        "sidecars_copied": False,
        "spreadsheet_updated": False,
        "sqlite_index_updated": False,
        "standalone_autorunner_export": True,
        "exported_at_utc": exported_at_utc,
    }
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    return ArchiveExportResult(
        source_transcript_path=paths.transcript_path,
        archive_candidate_path=archive_candidate_path,
        export_report_path=report_path,
        source_sha256=source_digest,
        archive_candidate_sha256=candidate_digest,
        candidate_prepared=True,
        gc_text_files_write=False,
        manual_archive_placement_required=True,
        manual_archive_category_required=True,
    )


def export_finalized_incomplete_draft(
    *,
    state_path: Path | str,
    confirm_export: bool = False,
    archive_candidates_dir: Path | str = DEFAULT_ARCHIVE_CANDIDATES_DIR,
    now: datetime | None = None,
) -> ArchiveExportResult:
    """Prepare one finalized incomplete Markdown draft candidate for manual GC DRAFTS placement."""

    state, paths, finalization_report, final_path = _require_finalized_incomplete_draft_export_state(
        state_path
    )
    topic = normalize_topic(_state_str(state, "topic"))
    finalized_at_utc = _state_str(finalization_report, "finalized_at_utc")
    completed_prompt_count = finalization_report.get("completed_prompt_count")
    if not isinstance(completed_prompt_count, int):
        completed_prompt_count = 0

    archive_candidate_path = archive_candidate_path_for_draft_export(
        topic=topic,
        utc_iso=finalized_at_utc,
        archive_candidates_dir=archive_candidates_dir,
    )
    if archive_candidate_path.exists():
        raise ValueError(f"Archive candidate already exists; refusing to overwrite: {archive_candidate_path}")

    source_digest = file_sha256(final_path)
    if not confirm_export:
        return ArchiveExportResult(
            source_transcript_path=final_path,
            archive_candidate_path=archive_candidate_path,
            export_report_path=None,
            source_sha256=source_digest,
            archive_candidate_sha256=None,
            candidate_prepared=False,
            gc_text_files_write=False,
            manual_archive_placement_required=True,
            manual_archive_category_required=False,
        )

    archive_candidate_path.parent.mkdir(parents=True, exist_ok=True)
    with final_path.open("rb") as source, archive_candidate_path.open("xb") as destination:
        shutil.copyfileobj(source, destination)
    candidate_digest = file_sha256(archive_candidate_path)
    if candidate_digest != source_digest:
        raise ValueError("Incomplete draft archive candidate checksum mismatch after copy.")

    exported_at_utc = _coerce_utc_datetime(now).isoformat().replace("+00:00", "Z")
    report_dir = paths.run_dir / EXPORT_REPORTS_SUBDIR
    report_dir.mkdir(parents=True, exist_ok=True)
    report_path = _unique_path(report_dir / f"{_timestamp_for_filename(exported_at_utc)}_draft_export.json")
    report = {
        "phase": "Incomplete Draft Export",
        "status": "completed",
        "archive_status": "Incomplete Markdown draft archive candidate prepared outside GC TEXT FILES",
        "topic": topic,
        "source_transcript_path": str(final_path),
        "source_finalization_report_path": str(draft_finalization_report_path(paths)),
        "state_path": str(paths.state_path),
        "archive_candidate_path": str(archive_candidate_path),
        "source_sha256": source_digest,
        "archive_candidate_sha256": candidate_digest,
        "completed_prompt_count": completed_prompt_count,
        "canonical_prompt_35_reached": False,
        "canonical_prompt_35_submitted": False,
        "finalization_model_call": bool(finalization_report.get("finalization_model_call")),
        "finalization_summary_source": finalization_report.get("finalization_summary_source"),
        "candidate_prepared": True,
        "gc_text_files_write": False,
        "manual_archive_placement_required": True,
        "manual_archive_category_required": False,
        "intended_manual_archive_category": "GC DRAFTS",
        "sidecars_copied": False,
        "spreadsheet_updated": False,
        "sqlite_index_updated": False,
        "standalone_autorunner_export": True,
        "exported_at_utc": exported_at_utc,
    }
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    return ArchiveExportResult(
        source_transcript_path=final_path,
        archive_candidate_path=archive_candidate_path,
        export_report_path=report_path,
        source_sha256=source_digest,
        archive_candidate_sha256=candidate_digest,
        candidate_prepared=True,
        gc_text_files_write=False,
        manual_archive_placement_required=True,
        manual_archive_category_required=False,
    )


__all__ = [
    "CANONICAL_PROMPT_TEMPLATES",
    "ARCHIVE_CANDIDATES_SUBDIR",
    "ArchiveExportResult",
    "ChatExchange",
    "DEFAULT_ARCHIVE_CANDIDATES_DIR",
    "DEFAULT_CHAT_TIMEOUT_SECONDS",
    "DEFAULT_EMPTY_RESPONSE_RETRIES",
    "DEFAULT_MODEL",
    "DEFAULT_CONTEXT_POLICY",
    "DEFAULT_OLLAMA_API_ENDPOINT",
    "DEFAULT_OLLAMA_HOST",
    "DEFAULT_OUTPUT_DIR",
    "DEFAULT_INCOMPLETE_DRAFT_INTERRUPTION_NOTE",
    "DEFAULT_PHASE3_NUM_CTX",
    "DEFAULT_PHASE3_NUM_PREDICT",
    "DEFAULT_PHASE3_RESOURCE_PROFILE",
    "DEFAULT_PILOT_PROMPT_COUNT",
    "DEFAULT_PROFILE_HISTORY_NOTE",
    "DEFAULT_PROMPT35_USER_NAME",
    "DEFAULT_PROMPT35_TIME_ZONE",
    "DEFAULT_REASONING_EFFORT",
    "DEFAULT_THOUGHT_CAPTURE_POLICY",
    "DEFAULT_THOUGHT_SOURCE",
    "DRAFT_FINALIZATION_REPORT_FILENAME",
    "DRAFT_FINALIZED_FILENAME",
    "DraftTranscriptResult",
    "DraftFinalizationResult",
    "FAILURE_HISTORY_SUBDIR",
    "HostResourceSnapshot",
    "HostSafetyAssessment",
    "HostSafetyError",
    "HostTelemetryRecorder",
    "HOST_SAFETY_SAMPLES_FILENAME",
    "LEGACY_RESOURCE_PROFILE_ALIASES",
    "ModelUnloadResult",
    "Phase4SubmissionResult",
    "OllamaChatError",
    "OllamaChatResponse",
    "PHASE3_PROMPT_COUNT",
    "PROMPT35_INDEX",
    "PROMPT35_SUMMARY_REQUEST",
    "Phase3RunPaths",
    "PromptGenerationError",
    "PromptValidationResult",
    "RUNS_SUBDIR",
    "RESOURCE_PROFILES",
    "ResourceProfile",
    "RuntimeProbeResult",
    "SAFETY_ABORT_REPORT_FILENAME",
    "SUPPORTED_REASONING_EFFORTS",
    "build_ollama_chat_options",
    "build_markdown_transcript",
    "build_incomplete_draft_finalization_prompt",
    "build_incomplete_draft_finalization_summary",
    "build_prompt35_candidate",
    "build_prompt35_timestamp_line",
    "call_ollama_chat",
    "call_ollama_chat_response",
    "create_host_telemetry_recorder",
    "draft_finalization_report_path",
    "draft_archive_filename_from_timestamp",
    "evaluate_host_safety",
    "export_completed_transcript",
    "export_finalized_incomplete_draft",
    "file_sha256",
    "failure_history_dir",
    "finalize_incomplete_draft",
    "finalized_draft_path",
    "format_bytes_gib",
    "format_ollama_options",
    "format_prompt_sequence",
    "format_runtime_probe_report",
    "generate_prompt_sequence",
    "generation_setting_warnings",
    "get_resource_profile",
    "host_resource_snapshot_payload",
    "host_safety_samples_path",
    "incomplete_draft_finalization_trigger",
    "is_local_ollama_endpoint",
    "is_legacy_resource_profile",
    "load_phase3_resume_state",
    "load_incomplete_phase3_draft_state",
    "load_phase4_base_state",
    "ollama_chat_url",
    "normalize_ollama_api_endpoint",
    "normalize_reasoning_effort",
    "normalize_topic",
    "ollama_tags_url",
    "phase3_output_paths",
    "preserve_existing_failure_metadata",
    "prompt35_candidate_path",
    "probe_ollama_runtime",
    "prompt_fingerprint",
    "resolve_ollama_generation_settings",
    "resolve_ollama_executable",
    "resume_phase3_draft",
    "run_ollama_prompt_sequence",
    "run_phase3_draft",
    "safety_abort_report_path",
    "sample_host_resources",
    "submit_prompt35",
    "substitute_topic",
    "system_memory_bytes",
    "thought_block_count",
    "unload_ollama_model",
    "unload_model_with_telemetry",
    "archive_candidate_path_for_draft_export",
    "archive_candidate_path_for_export",
    "archive_filename_from_timestamp",
    "archive_topic_slug",
    "topic_slug",
    "validate_generated_prompt_sequence",
    "write_phase3_failure_metadata",
    "write_phase3_snapshot",
    "write_phase4_failure_metadata",
    "write_phase4_snapshot",
    "write_staged_transcript_draft",
]
