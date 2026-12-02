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
_MARK_ROLE_HEADING_RE = re.compile(
    r"(?im)^\s*#{2,6}\s*(prompt|response|thoughts?)\s*:\s*$"
)
_LEGACY_ROLE_RE = re.compile(r"(?im)^\s*>>\s*(USER|ASSISTANT):\s*")
_MARK_MESSAGE_TIMESTAMP_RE = re.compile(
    r"^\s*\d{1,2}/\d{1,2}/\d{4},\s+\d{1,2}:\d{2}(?::\d{2})?\s+[AP]M(?: (?-i:· gpt-6(?:-2)?-thinking))?\s*$",
    re.IGNORECASE,
)
_DETAILS_BLOCK_RE = re.compile(
    r"(?is)<details\b(?P<attrs>[^>]*)>\s*<summary\b[^>]*>(?P<summary>.*?)</summary>.*?</details>"
)
_MARK_FOOTER_RE = re.compile(
    r"(?s)\n*---\s*\nPowered by \[ChatGPT Exporter\]\(https://(?:www\.)?chatgptexporter\.com/?\)\s*$"
)
_CHATGPT_HEADER_LINK_RE = re.compile(
    r"(?im)^\s*\*\*Link:\*\*\s*\[(https://(?:chatgpt\.com|chat\.openai\.com)/(?:c|share)/"
    r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\]\(\1\)\s*$"
)
_CHATGPT_STANDALONE_URL_RE = re.compile(
    r"(?im)^\s*(https://(?:chatgpt\.com|chat\.openai\.com)/(?:c|share)/"
    r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\s*$"
)
_CHATGPT_UUID_RE = re.compile(
    r"/(?:c|share)/([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$",
    re.IGNORECASE,
)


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


@dataclass(frozen=True)
class ChatGPTIdentity:
    """Conservatively extracted source-conversation identity."""

    url: Optional[str]
    conversation_uuid: Optional[str]


class TranscriptParseError(ValueError):
    """Raised when transcript structure is malformed or ambiguous."""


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


def extract_chatgpt_identity(text: str) -> ChatGPTIdentity:
    """Extract one source URL and UUID without following external links."""
    header_urls = [match.group(1) for match in _CHATGPT_HEADER_LINK_RE.finditer(text)]
    urls = header_urls or [match.group(1) for match in _CHATGPT_STANDALONE_URL_RE.finditer(text)]
    unique_urls = list(dict.fromkeys(urls))
    identities = {
        match.group(1).lower()
        for url in unique_urls
        if (match := _CHATGPT_UUID_RE.search(url)) is not None
    }
    if len(unique_urls) > 1 or len(identities) > 1:
        raise TranscriptParseError("multiple distinct ChatGPT source identities were found")
    if not unique_urls:
        return ChatGPTIdentity(None, None)
    match = _CHATGPT_UUID_RE.search(unique_urls[0])
    if match is None:
        raise TranscriptParseError("ChatGPT source URL did not contain a complete UUID")
    return ChatGPTIdentity(unique_urls[0], match.group(1).lower())


def _strip_inactive_alternative_branches(text: str) -> str:
    def replace(match: re.Match[str]) -> str:
        attrs = match.group("attrs") or ""
        summary = re.sub(r"<[^>]+>", "", match.group("summary") or "").strip()
        if not summary.casefold().startswith("alternative branch:"):
            return match.group(0)
        if re.search(
            r"(?:^|\s)open(?:\s*=\s*(?:\"[^\"]*\"|'[^']*'|[^\s]+))?(?=\s|$)",
            attrs,
            re.IGNORECASE,
        ):
            return match.group(0)
        return "\n" * max(1, match.group(0).count("\n"))

    return _DETAILS_BLOCK_RE.sub(replace, text)


def _mark_content(text: str, match: re.Match[str], end: int) -> tuple[str, int]:
    block = text[match.end() : end]
    lines = block.splitlines()
    first_index = next((index for index, line in enumerate(lines) if line.strip()), None)
    heading_line = _line_number(text, match.start())
    if first_index is None:
        raise TranscriptParseError(f"line {heading_line}: Mark Zhao message block is empty")
    if not _MARK_MESSAGE_TIMESTAMP_RE.fullmatch(lines[first_index]):
        raise TranscriptParseError(
            f"line {heading_line}: Mark Zhao message heading is not followed by a recognized timestamp"
        )
    content = "\n".join(lines[first_index + 1 :]).strip()
    if not content:
        raise TranscriptParseError(f"line {heading_line}: Mark Zhao message content is empty")
    return content, _line_number(text, match.end()) + first_index + 1


def _parse_mark_zhao_roles(text: str) -> List[Message]:
    identity = extract_chatgpt_identity(text)
    if identity.url is None or identity.conversation_uuid is None:
        raise TranscriptParseError(
            "Mark Zhao provenance header is missing one unambiguous ChatGPT Link field"
        )
    matches = list(_MARK_ROLE_HEADING_RE.finditer(text))
    messages: List[Message] = []
    for index, match in enumerate(matches):
        label = match.group(1).lower()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        content, line_start = _mark_content(text, match, end)
        if label.startswith("thought"):
            continue
        role = ROLE_USER if label == "prompt" else ROLE_ASSISTANT
        if index == len(matches) - 1 and role == ROLE_ASSISTANT:
            content = _MARK_FOOTER_RE.sub("", content).strip()
        if role == ROLE_USER and messages and messages[-1].role == ROLE_USER:
            raise TranscriptParseError(
                f"line {_line_number(text, match.start())}: Prompt appeared before the prior prompt received a Response"
            )
        if role == ROLE_ASSISTANT and not messages:
            raise TranscriptParseError(
                f"line {_line_number(text, match.start())}: Response has no preceding Prompt"
            )
        _append_message(messages, role, content, line_start)
    if messages and messages[-1].role == ROLE_USER:
        raise TranscriptParseError("final Prompt has no Response")
    return messages


def parse_transcript_messages(text: str) -> List[Message]:
    """Parse common Grand Chronology export formats into normalized messages."""
    active_text = _strip_inactive_alternative_branches(text)
    has_mark = bool(_MARK_ROLE_HEADING_RE.search(active_text))
    has_markdown = bool(_ROLE_HEADING_RE.search(active_text))
    has_legacy = bool(_LEGACY_ROLE_RE.search(active_text))
    if has_mark and (has_markdown or has_legacy):
        raise TranscriptParseError("mixed Mark Zhao and legacy role-heading profiles")
    if has_mark:
        return _parse_mark_zhao_roles(active_text)
    return _parse_markdown_roles(active_text) or _parse_legacy_roles(active_text)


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
