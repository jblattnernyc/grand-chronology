"""Lightweight transcript parsing helpers for indexed Grand Chronology files."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any, Dict, List, Optional


ROLE_USER = "user"
ROLE_ASSISTANT = "assistant"

_ROLE_HEADING_RE = re.compile(
    r"(?im)^\s*#{2,6}\s*(you|user|assistant|chatgpt|thoughts)\s*$"
)
_LEGACY_ROLE_RE = re.compile(r"(?im)^\s*>>\s*(USER|ASSISTANT):\s*")


@dataclass(frozen=True)
class Message:
    """A normalized transcript message."""

    role: str
    content: str
    line_start: int


@dataclass(frozen=True)
class PromptPair:
    """A prompt and response pair by canonical prompt number."""

    prompt_number: int
    user_prompt: Optional[Message]
    assistant_response: Optional[Message]
    pairing_status: str


def _line_number(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def _normalize_role(label: str) -> Optional[str]:
    lowered = label.strip().lower()
    if lowered in {"user", "you"}:
        return ROLE_USER
    if lowered in {"assistant", "chatgpt"}:
        return ROLE_ASSISTANT
    return None


def _append_message(
    messages: List[Message],
    role: str,
    content: str,
    line_start: int,
) -> None:
    content = content.strip()
    if not content:
        return
    # ChatGPT Markdown exports can split one visible response across consecutive
    # ASSISTANT headings (for example, a short preface followed by the answer).
    # Consecutive USER headings must remain distinct so a missing response is
    # detectable and cannot shift later prompt pairing.
    if messages and role == ROLE_ASSISTANT and messages[-1].role == ROLE_ASSISTANT:
        prior = messages[-1]
        messages[-1] = Message(role=role, content=f"{prior.content}\n\n{content}", line_start=prior.line_start)
        return
    messages.append(Message(role=role, content=content, line_start=line_start))


def _parse_markdown_roles(text: str) -> List[Message]:
    matches = list(_ROLE_HEADING_RE.finditer(text))
    if not matches:
        return []

    messages: List[Message] = []
    for idx, match in enumerate(matches):
        role = _normalize_role(match.group(1))
        if role is None:
            continue
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        content = text[start:end]
        _append_message(messages, role, content, _line_number(text, start))
    return messages


def _parse_legacy_roles(text: str) -> List[Message]:
    matches = list(_LEGACY_ROLE_RE.finditer(text))
    if not matches:
        return []

    messages: List[Message] = []
    for idx, match in enumerate(matches):
        role = _normalize_role(match.group(1))
        if role is None:
            continue
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        content = text[start:end]
        _append_message(messages, role, content, _line_number(text, start))
    return messages


def parse_transcript_messages(text: str) -> List[Message]:
    """Parse common Grand Chronology export formats into normalized messages."""
    return _parse_markdown_roles(text) or _parse_legacy_roles(text)


def get_prompt_pair(messages: List[Message], prompt_number: int) -> PromptPair:
    """Return one prompt and only its chronologically adjacent response."""
    if not 1 <= prompt_number <= 35:
        raise ValueError("prompt_number must be an integer from 1 through 35.")

    user_index = -1
    message_index: Optional[int] = None
    for index, message in enumerate(messages):
        if message.role != ROLE_USER:
            continue
        user_index += 1
        if user_index == prompt_number - 1:
            message_index = index
            break

    user_prompt = messages[message_index] if message_index is not None else None
    assistant_response: Optional[Message] = None
    pairing_status = "prompt_not_found"
    if message_index is not None:
        next_index = message_index + 1
        if next_index < len(messages) and messages[next_index].role == ROLE_ASSISTANT:
            assistant_response = messages[next_index]
            pairing_status = "paired"
        else:
            pairing_status = "missing_adjacent_assistant"

    return PromptPair(
        prompt_number=prompt_number,
        user_prompt=user_prompt,
        assistant_response=assistant_response,
        pairing_status=pairing_status,
    )


def get_pairing_diagnostics(messages: List[Message]) -> Dict[str, Any]:
    """Summarize chronological prompt-response adjacency across a transcript."""
    prompt_number = 0
    paired_prompt_count = 0
    missing_assistant_prompt_numbers: List[int] = []
    orphan_assistant_line_starts: List[int] = []

    for index, message in enumerate(messages):
        if message.role == ROLE_USER:
            prompt_number += 1
            next_index = index + 1
            if next_index < len(messages) and messages[next_index].role == ROLE_ASSISTANT:
                paired_prompt_count += 1
            else:
                missing_assistant_prompt_numbers.append(prompt_number)
            continue

        if index == 0 or messages[index - 1].role != ROLE_USER:
            orphan_assistant_line_starts.append(message.line_start)

    return {
        "user_prompt_count": prompt_number,
        "assistant_message_count": sum(message.role == ROLE_ASSISTANT for message in messages),
        "paired_prompt_count": paired_prompt_count,
        "missing_assistant_prompt_numbers": missing_assistant_prompt_numbers,
        "orphan_assistant_line_starts": orphan_assistant_line_starts,
        "adjacency_valid": not missing_assistant_prompt_numbers and not orphan_assistant_line_starts,
    }
