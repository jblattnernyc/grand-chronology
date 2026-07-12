#!/usr/bin/env python3
"""Deterministic Grand Chronology prompt helpers for the desktop Autorunner.

The desktop Autorunner intentionally automates only prompts 1-34. Prompt #35
remains a manual metadata and timestamp step by default.
"""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from typing import Sequence

AUTOMATED_PROMPT_COUNT = 34
MANUAL_PROMPT_NUMBER = 35
PROMPT_35_SUMMARY_REQUEST_PHRASE = "Could you please provide a summary of this conversation?"

PROMPT_35_REQUIRED_METADATA_FIELDS: tuple[str, ...] = (
    "[TOPIC OF CONVERSATION]",
    'AI-GENERATED TITLE: "..."',
    "ASSISTANT: ...",
    "DEVELOPER: ...",
    "USER: ...",
    "Settings and personalization details, when applicable",
    "TIMESTAMP: ...",
    PROMPT_35_SUMMARY_REQUEST_PHRASE,
)

PROMPT_35_REQUIRED_TIMESTAMP_FORMATS: tuple[str, ...] = (
    "Human-readable local date-time in Eastern Time (America/New_York) with time-zone abbreviation and UTC offset",
    "RFC 2822 local date-time with numeric UTC offset",
    "ISO 8601 UTC with Z at second-level precision",
    "UNIX timestamp in epoch seconds",
)

PROMPT_35_TIMESTAMP_PLACEHOLDER_LINE = (
    "TIMESTAMP: <Weekday>, <Month> <DayOrdinal>, <Year> at <HH:MM:SS> <EST/EDT> (<UTC offset>) - "
    "RFC 2822: <local RFC 2822 with numeric offset> - "
    "ISO 8601: <UTC YYYY-MM-DDTHH:MM:SSZ> - "
    "UNIX TIMESTAMP: <epoch seconds> - "
    "[TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - "
    f"{PROMPT_35_SUMMARY_REQUEST_PHRASE}"
)

CANONICAL_PROMPT_STEMS: tuple[str, ...] = (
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


@dataclass(frozen=True)
class PromptRecord:
    """A canonical prompt with 1-based numbering metadata."""

    index: int
    text: str

    @property
    def numbered_text(self) -> str:
        return f"{self.index}. {self.text}"


def normalize_topic(topic: str | None) -> str:
    """Return a whitespace-normalized topic string.

    The canonical fallback is the literal placeholder ``x`` so imports, status
    checks, and tests remain deterministic even before a real topic is supplied.
    """

    cleaned = " ".join((topic or "").strip().split())
    return cleaned or "x"


def replace_x_with_topic(stem: str, topic: str | None) -> str:
    """Replace standalone lowercase ``x`` in a canonical stem with the topic."""

    normalized_topic = normalize_topic(topic)
    return re.sub(r"\bx\b", lambda _match: normalized_topic, stem)


def generate_prompt_records(topic: str | None) -> list[PromptRecord]:
    """Generate canonical prompt records for prompts 1-34."""

    return [
        PromptRecord(index=i, text=replace_x_with_topic(stem, topic))
        for i, stem in enumerate(CANONICAL_PROMPT_STEMS, start=1)
    ]


def generate_prompts(topic: str | None, *, include_numbers: bool = False) -> list[str]:
    """Generate canonical prompts 1-34 for a topic.

    Prompt #35 is deliberately excluded. Use ``manual_prompt_35_notice`` to
    display the handoff policy instead of constructing a Prompt #35 payload.
    """

    records = generate_prompt_records(topic)
    if include_numbers:
        return [record.numbered_text for record in records]
    return [record.text for record in records]


def get_prompt(topic: str | None, index: int, *, include_number: bool = False) -> str:
    """Return one 1-based prompt from the automated prompt range."""

    if index < 1 or index > AUTOMATED_PROMPT_COUNT:
        raise ValueError(f"Prompt index must be between 1 and {AUTOMATED_PROMPT_COUNT}.")
    record = generate_prompt_records(topic)[index - 1]
    return record.numbered_text if include_number else record.text


def strip_prompt_number(prompt: str) -> str:
    """Remove a leading numeric prompt prefix, if present."""

    return re.sub(r"^\s*\d{1,2}\.\s+", "", prompt or "").strip()


def expected_prompts_for_validation(topic: str | None) -> list[str]:
    return generate_prompts(topic, include_numbers=False)


def validate_prompt_sequence(prompts: Sequence[str], topic: str | None) -> list[str]:
    """Validate prompt count and exact canonical wording for prompts 1-34."""

    errors: list[str] = []
    expected = expected_prompts_for_validation(topic)
    if len(prompts) != AUTOMATED_PROMPT_COUNT:
        errors.append(
            f"Expected {AUTOMATED_PROMPT_COUNT} automated prompts; found {len(prompts)}."
        )
        return errors
    for index, (actual, wanted) in enumerate(zip(prompts, expected), start=1):
        if strip_prompt_number(actual) != wanted:
            errors.append(f"Prompt #{index} does not match the canonical stem.")
    return errors


def protocol_fingerprint(topic: str | None) -> str:
    """Return a stable fingerprint for the generated prompt set."""

    payload = "\n".join(generate_prompts(topic, include_numbers=True))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def manual_prompt_35_notice() -> str:
    """Return the desktop Autorunner handoff notice for Prompt #35."""

    return (
        "Prompt #35 remains manual by default. The desktop Autorunner generates "
        "and automates only prompts 1-34 by default and does not construct, "
        "insert, or submit the Prompt #35 metadata block."
    )


def prompt_35_required_metadata_fields() -> tuple[str, ...]:
    """Return the canonical required Prompt #35 metadata fields."""

    return PROMPT_35_REQUIRED_METADATA_FIELDS


def prompt_35_required_timestamp_formats() -> tuple[str, ...]:
    """Return the canonical required timestamp formats for Prompt #35."""

    return PROMPT_35_REQUIRED_TIMESTAMP_FORMATS


def render_prompt_35_metadata_skeleton(topic: str | None = None) -> str:
    """Render a safe manual Prompt #35 metadata skeleton.

    The skeleton deliberately uses placeholders for user-entered values and
    does not generate live timestamp values. The AI-generated title is not
    inferred from the topic.
    """

    normalized_topic = normalize_topic(topic)
    topic_line = "[TOPIC OF CONVERSATION]" if normalized_topic == "x" else f"[{normalized_topic}]"
    lines = [
        topic_line,
        "",
        'AI-GENERATED TITLE: "(ENTER AI-GENERATED CONVERSATION TITLE HERE)"',
        "",
        "ASSISTANT: (ENTER ASSISTANT AND MODEL HERE)",
        "",
        "DEVELOPER: (ENTER DEVELOPER HERE)",
        "",
        "USER: (ENTER USER NAME HERE)",
        "",
        "SETTINGS",
        "LANGUAGE: (ENTER LANGUAGE SETTING HERE)",
        "",
        "PERSONALIZATION",
        "(ENTER SETTINGS AND PERSONALIZATION DETAILS WHEN APPLICABLE)",
        "",
        "[OPTIONAL AND EXTRA INFORMATION MAY BE PLACED HERE WHEN APPLICABLE]",
        "",
        PROMPT_35_TIMESTAMP_PLACEHOLDER_LINE,
    ]
    return "\n".join(lines)


def validate_phase1_protocol(topic: str | None) -> list[str]:
    """Run internal invariant checks for the Phase 1 protocol core."""

    prompts = generate_prompts(topic)
    errors = validate_prompt_sequence(prompts, topic)
    if len(CANONICAL_PROMPT_STEMS) != AUTOMATED_PROMPT_COUNT:
        errors.append("The canonical prompt stem table must contain exactly 34 prompts.")
    if any("35. " in prompt for prompt in prompts):
        errors.append("Prompt #35 must not be generated as an automated prompt.")
    return errors


__all__ = [
    "AUTOMATED_PROMPT_COUNT",
    "MANUAL_PROMPT_NUMBER",
    "CANONICAL_PROMPT_STEMS",
    "PromptRecord",
    "PROMPT_35_SUMMARY_REQUEST_PHRASE",
    "PROMPT_35_REQUIRED_METADATA_FIELDS",
    "PROMPT_35_REQUIRED_TIMESTAMP_FORMATS",
    "PROMPT_35_TIMESTAMP_PLACEHOLDER_LINE",
    "normalize_topic",
    "replace_x_with_topic",
    "generate_prompt_records",
    "generate_prompts",
    "get_prompt",
    "strip_prompt_number",
    "validate_prompt_sequence",
    "protocol_fingerprint",
    "manual_prompt_35_notice",
    "prompt_35_required_metadata_fields",
    "prompt_35_required_timestamp_formats",
    "render_prompt_35_metadata_skeleton",
    "validate_phase1_protocol",
]
