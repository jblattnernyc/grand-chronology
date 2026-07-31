#!/usr/bin/env python3
"""
gc_nlp.py

CLI-first QA/NLP tool for Grand Chronology transcript files.
"""
from __future__ import annotations

import json
import inspect
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List, Optional, Sequence, Tuple

ROLE_USER = "user"
ROLE_ASSISTANT = "assistant"

DEFAULT_EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
DEFAULT_MODEL_MODE = "local"
NO_EVIDENCE_MESSAGE = "No sufficiently relevant evidence was found in the selected files."

MARKDOWN_ROLE_RE = re.compile(r"^#{2,6}[ \t]+(USER|ASSISTANT)[ \t]*:?[ \t]*$", re.IGNORECASE)
MARK_ZHAO_ROLE_RE = re.compile(r"^#{2,6}[ \t]*(Prompt|Response)[ \t]*:[ \t]*$", re.IGNORECASE)
THOUGHTS_HEADING_RE = re.compile(r"^#{2,6}[ \t]+Thoughts[ \t]*:?[ \t]*$", re.IGNORECASE)
LEGACY_ROLE_RE = re.compile(
    r"^>>[ \t]*(USER|ASSISTANT)[ \t]*:[ \t]*(.*)$",
    re.IGNORECASE,
)
MARK_MESSAGE_TIMESTAMP_RE = re.compile(
    r"^\d{1,2}/\d{1,2}/\d{4},\s+\d{1,2}:\d{2}(?::\d{2})?\s+[AP]M$",
    re.IGNORECASE,
)
DETAILS_BLOCK_RE = re.compile(
    r"(?is)<details\b(?P<attrs>[^>]*)>\s*<summary\b[^>]*>(?P<summary>.*?)</summary>.*?</details>"
)
MARK_FOOTER_RE = re.compile(
    r"(?s)\n*---\s*\nPowered by \[ChatGPT Exporter\]\(https://(?:www\.)?chatgptexporter\.com/?\)\s*$"
)
CHATGPT_HEADER_LINK_RE = re.compile(
    r"(?im)^\s*\*\*Link:\*\*\s*\[(https://(?:chatgpt\.com|chat\.openai\.com)/(?:c|share)/"
    r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\]\(\1\)\s*$"
)
CHATGPT_STANDALONE_URL_RE = re.compile(
    r"(?im)^\s*(https://(?:chatgpt\.com|chat\.openai\.com)/(?:c|share)/"
    r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\s*$"
)
CHATGPT_UUID_RE = re.compile(
    r"/(?:c|share)/([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$",
    re.IGNORECASE,
)

CITE_BLOCK_RE = re.compile(r"\uE200.*?\uE201", re.DOTALL)
CITE_MARK_RE = re.compile(r"[\uE200-\uE203]")
TIME_SIGNAL_RE = re.compile(
    r"\b(\d{3,4}|billion|million|thousand|years?|yr|seconds?|minutes?|hours?|days?|"
    r"bce|ce|bc|ad|ago|utc|t=\d|~|past|earlier|previously|former)\b",
    re.IGNORECASE,
)
TIME_CONTEXT_RE = re.compile(
    r"\b(began|begin|occurred|around|about|approximately|roughly|ago|at|during|"
    r"between|from|to|since|start|end|duration)\b",
    re.IGNORECASE,
)
PLACE_SIGNAL_RE = re.compile(
    r"\b(where|location|place|everywhere|universe|space|earth|galaxy|"
    r"solar system|milky way|region|continent|country|city)\b",
    re.IGNORECASE,
)
LOCATION_ANSWER_RE = re.compile(
    r"\b(?:occurred|happened|took place)\b\s+"
    r"(?:(?:mainly|primarily|especially|largely|chiefly|formally|historically)\s+)?"
    r"(?:in|at|across|throughout)\b|"
    r"\b(?:occurred|happened|took place)\b\s+(?:internationally|globally|worldwide)\b|"
    r"\b(?:located|centered|centred)\b[^.!?]{0,80}\b(?:in|at)\b|"
    r"\bbased\s+(?:in|at)\b|"
    r"\b(internationally|globally|worldwide|around the world|across several|"
    r"global technology industry|regions?|countries|cities)\b",
    re.IGNORECASE,
)
PLACE_SECTION_RE = re.compile(
    r"\b(where|location|locations|place|places|geographic|geographical|regions?)\b",
    re.IGNORECASE,
)
OUTLINE_SECTION_RE = re.compile(r"\boutline\b", re.IGNORECASE)
DOWNWEIGHT_SECTION_RE = re.compile(
    r"\b(significance|importance|historiography|timeline|summary)\b",
    re.IGNORECASE,
)
HISTORY_SECTION_RE = re.compile(r"\b(history|historiography)\b", re.IGNORECASE)
DEFINITION_SECTION_RE = re.compile(r"\b(what is|what the|definition|overview)\b", re.IGNORECASE)
VERB_SIGNAL_RE = re.compile(
    r"\b(is|are|was|were|means|refers|describes|defined as|consists|includes)\b",
    re.IGNORECASE,
)
META_SENTENCE_RE = re.compile(
    r"\b(if you want|if you tell me|tell me|i can|would you like|let me know|"
    r"i can provide|i can go|i can expand)\b",
    re.IGNORECASE,
)
SIGNIFICANCE_SENT_RE = re.compile(r"\b(significant|significance|importance|important)\b", re.IGNORECASE)
DEFINITION_Q_RE = re.compile(
    r"\b(what is|what are|define|definition|meaning of)\b",
    re.IGNORECASE,
)
FACTOID_Q_RE = re.compile(
    r"\b(who|when|where|how many|how much|how long)\b",
    re.IGNORECASE,
)
YESNO_Q_RE = re.compile(
    r"^(is|are|was|were|do|does|did|can|could|should|would|will|has|have|had|may|might|must)\b",
    re.IGNORECASE,
)
NEGATION_RE = re.compile(
    r"\b(no|not|never|none|cannot|can't|dont|don't|doesnt|doesn't|didnt|didn't|"
    r"uncertain|unclear|not settled|not confirmed|unknown)\b",
    re.IGNORECASE,
)
STOPWORDS = {
    "the",
    "a",
    "an",
    "is",
    "are",
    "was",
    "were",
    "be",
    "been",
    "being",
    "of",
    "to",
    "in",
    "on",
    "for",
    "and",
    "or",
    "with",
    "without",
    "by",
    "about",
    "from",
    "as",
    "at",
    "that",
    "this",
    "it",
    "its",
    "what",
    "who",
    "when",
    "where",
    "how",
    "why",
    "did",
    "does",
    "do",
    "can",
    "could",
    "should",
    "would",
    "may",
    "might",
}

QUERY_FRAME_WORDS = {
    "begin",
    "began",
    "cause",
    "causes",
    "concept",
    "concepts",
    "development",
    "developments",
    "duration",
    "effect",
    "effects",
    "end",
    "ended",
    "event",
    "events",
    "explain",
    "forms",
    "history",
    "importance",
    "main",
    "named",
    "occur",
    "occurred",
    "outline",
    "please",
    "proposed",
    "provide",
    "significance",
    "term",
    "terms",
    "theories",
    "theory",
    "timeline",
    "understanding",
    "use",
    "used",
    "uses",
    "using",
}


@dataclass
class Paragraph:
    text: str
    role: str
    section: str
    line_start: int
    file_path: str
    exchange_index: int = 0
    prompt_text: str = ""


@dataclass
class Passage:
    text: str
    role: str
    section: str
    line_start: int
    file_path: str
    exchange_index: int = 0
    prompt_text: str = ""


@dataclass
class ExtractiveAnswer:
    text: str
    passage_indices: List[int]
    sentences: List[str]


@dataclass
class RelevanceAssessment:
    is_relevant: bool
    backend: str
    confidence: float
    top_score: float
    lexical_overlap: float
    reason: str


@dataclass(frozen=True)
class ChatGPTIdentity:
    url: Optional[str]
    conversation_uuid: Optional[str]


class TranscriptFormatError(ValueError):
    """Raised when a transcript's role or source-identity structure is ambiguous."""


class EmbeddingIndex:
    backend = "embedding"

    def __init__(self, model, passages: Sequence[Passage]):
        self.model = model
        self.passages = passages
        self.embeddings = None

    def build(self) -> None:
        texts = [passage_search_text(p) for p in self.passages]
        self.embeddings = self.model.encode(
            texts,
            normalize_embeddings=True,
            convert_to_numpy=True,
            show_progress_bar=False,
        )

    def query(self, query: str, k: int) -> List[Tuple[int, float]]:
        import numpy as np

        if self.embeddings is None:
            raise RuntimeError("Index not built.")
        q_vec = self.model.encode(
            [query],
            normalize_embeddings=True,
            convert_to_numpy=True,
            show_progress_bar=False,
        )[0]
        scores = self.embeddings @ q_vec
        top_idx = np.argsort(-scores)[:k]
        return [(int(i), float(scores[i])) for i in top_idx]


class TfidfIndex:
    backend = "tfidf"

    def __init__(self, vectorizer, matrix, passages: Sequence[Passage]):
        self.vectorizer = vectorizer
        self.matrix = matrix
        self.passages = passages

    def query(self, query: str, k: int) -> List[Tuple[int, float]]:
        import numpy as np

        q = self.vectorizer.transform([query])
        scores = (self.matrix @ q.T).toarray().ravel()
        top_idx = np.argsort(-scores)[:k]
        return [(int(i), float(scores[i])) for i in top_idx]


class OverlapIndex:
    backend = "overlap"

    def __init__(self, passages: Sequence[Passage]):
        self.passages = passages

    def query(self, query: str, k: int) -> List[Tuple[int, float]]:
        q_tokens = token_set(query)
        scores = []
        for i, p in enumerate(self.passages):
            score = token_overlap_score(q_tokens, token_set(passage_search_text(p)))
            scores.append((i, score))
        scores.sort(key=lambda x: x[1], reverse=True)
        return scores[:k]


def warn(msg: str) -> None:
    print(f"Warning: {msg}", file=sys.stderr)


def info(msg: str) -> None:
    print(msg, file=sys.stderr)


def select_device() -> str:
    try:
        import torch
    except Exception as exc:
        warn(f"torch unavailable ({exc.__class__.__name__}: {exc}). Using CPU.")
        return "cpu"

    if getattr(torch.backends, "mps", None) and torch.backends.mps.is_available():
        return "mps"
    if torch.cuda.is_available():
        return "cuda"
    return "cpu"


def ensure_models_dir(models_dir: Path) -> None:
    models_dir.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("HF_HOME", str(models_dir))
    os.environ.pop("TRANSFORMERS_CACHE", None)
    os.environ.setdefault("SENTENCE_TRANSFORMERS_HOME", str(models_dir))


def get_model_mode() -> str:
    raw_mode = os.getenv("GC_NLP_MODEL_MODE", DEFAULT_MODEL_MODE).strip().lower()
    aliases = {
        "offline": "local",
        "lightweight": "fallback",
        "tfidf": "fallback",
    }
    mode = aliases.get(raw_mode, raw_mode)
    if mode not in {"local", "download", "fallback"}:
        warn(
            f"Unknown GC_NLP_MODEL_MODE value {raw_mode!r}; using the local-only default."
        )
        return DEFAULT_MODEL_MODE
    return mode


def configure_model_environment(mode: str) -> None:
    if mode == "local":
        os.environ["HF_HUB_OFFLINE"] = "1"
        os.environ["TRANSFORMERS_OFFLINE"] = "1"


def pick_files_dialog() -> List[str]:
    try:
        import tkinter as tk
        from tkinter import filedialog
    except Exception as exc:
        warn(f"Tkinter unavailable ({exc.__class__.__name__}: {exc}).")
        return []

    try:
        root = tk.Tk()
        root.withdraw()
        files = filedialog.askopenfilenames(
            title="Select Grand Chronology files",
            filetypes=[
                ("Markdown/Text", "*.md *.markdown *.txt"),
                ("All files", "*.*"),
            ],
        )
        root.destroy()
        return list(files)
    except Exception as exc:
        warn(f"File picker failed ({exc.__class__.__name__}: {exc}).")
        return []


def strip_private_markers(text: str) -> str:
    text = CITE_BLOCK_RE.sub("", text)
    text = CITE_MARK_RE.sub("", text)
    return text


def normalize_text(text: str) -> str:
    text = strip_private_markers(text)
    return text.strip()


def parse_role_marker(stripped_line: str, format_profile: str = "legacy") -> Optional[Tuple[str, str]]:
    if format_profile == "mark_zhao_6.8.1":
        mark_match = MARK_ZHAO_ROLE_RE.fullmatch(stripped_line)
        if mark_match:
            role = ROLE_USER if mark_match.group(1).lower() == "prompt" else ROLE_ASSISTANT
            return role, ""
        return None

    markdown_match = MARKDOWN_ROLE_RE.fullmatch(stripped_line)
    if markdown_match:
        return markdown_match.group(1).lower(), ""

    legacy_match = LEGACY_ROLE_RE.fullmatch(stripped_line)
    if legacy_match:
        return legacy_match.group(1).lower(), legacy_match.group(2).strip()
    return None


def extract_chatgpt_identity(text: str) -> ChatGPTIdentity:
    header_urls = [match.group(1) for match in CHATGPT_HEADER_LINK_RE.finditer(text)]
    urls = header_urls or [match.group(1) for match in CHATGPT_STANDALONE_URL_RE.finditer(text)]
    unique_urls = list(dict.fromkeys(urls))
    identities = {
        match.group(1).lower()
        for url in unique_urls
        if (match := CHATGPT_UUID_RE.search(url)) is not None
    }
    if len(unique_urls) > 1 or len(identities) > 1:
        raise TranscriptFormatError("multiple distinct ChatGPT source identities were found")
    if not unique_urls:
        return ChatGPTIdentity(None, None)
    identity_match = CHATGPT_UUID_RE.search(unique_urls[0])
    if identity_match is None:
        raise TranscriptFormatError("ChatGPT source URL did not contain a complete UUID")
    return ChatGPTIdentity(unique_urls[0], identity_match.group(1).lower())


def strip_inactive_alternative_branches(text: str) -> str:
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

    return DETAILS_BLOCK_RE.sub(replace, text)


def detect_transcript_format(text: str) -> str:
    has_mark = any(MARK_ZHAO_ROLE_RE.fullmatch(line.strip()) for line in text.splitlines())
    has_markdown = any(MARKDOWN_ROLE_RE.fullmatch(line.strip()) for line in text.splitlines())
    has_legacy = any(LEGACY_ROLE_RE.fullmatch(line.strip()) for line in text.splitlines())
    if has_mark and (has_markdown or has_legacy):
        raise TranscriptFormatError("mixed Mark Zhao and legacy role-heading profiles")
    if has_mark:
        identity = extract_chatgpt_identity(text)
        if identity.url is None or identity.conversation_uuid is None:
            raise TranscriptFormatError(
                "Mark Zhao provenance header is missing one unambiguous ChatGPT Link field"
            )
        return "mark_zhao_6.8.1"
    return "legacy"


def parse_gc_transcript(path: Path, include_thoughts: bool = False) -> List[Paragraph]:
    text = path.read_text(encoding="utf-8", errors="replace")
    text = strip_inactive_alternative_branches(text)
    format_profile = detect_transcript_format(text)
    if format_profile == "mark_zhao_6.8.1":
        text = MARK_FOOTER_RE.sub(lambda match: "\n" * max(1, match.group(0).count("\n")), text)
    lines = text.splitlines()

    paragraphs: List[Paragraph] = []
    section_stack: List[str] = []
    current_role: Optional[str] = None
    current_exchange = 0
    current_prompt = ""
    pending_user_parts: List[str] = []
    para_lines: List[str] = []
    para_start_line: Optional[int] = None
    skip_thoughts = False
    pending_mark_timestamp = False
    pending_mark_thought_timestamp = False
    previous_mark_role: Optional[str] = None
    active_mark_heading_line: Optional[int] = None
    active_mark_has_content = False
    inside_mark_thoughts = False

    def flush() -> None:
        nonlocal para_lines, para_start_line, active_mark_has_content
        if not para_lines or current_role is None:
            para_lines = []
            para_start_line = None
            return
        para_text = normalize_text("\n".join(para_lines))
        if para_text:
            if format_profile == "mark_zhao_6.8.1" and not inside_mark_thoughts:
                active_mark_has_content = True
            if current_role == ROLE_USER:
                pending_user_parts.append(para_text)
            paragraphs.append(
                Paragraph(
                    text=para_text,
                    role=current_role,
                    section=" > ".join(section_stack),
                    line_start=para_start_line or 1,
                    file_path=str(path),
                    exchange_index=current_exchange,
                    prompt_text=current_prompt if current_role == ROLE_ASSISTANT else "",
                )
            )
        para_lines = []
        para_start_line = None

    for idx, raw in enumerate(lines, 1):
        line = raw.rstrip("\n")
        stripped = line.strip()
        role_marker = parse_role_marker(stripped, format_profile)

        if pending_mark_thought_timestamp:
            if not stripped:
                continue
            if not MARK_MESSAGE_TIMESTAMP_RE.fullmatch(stripped):
                raise TranscriptFormatError(
                    f"{path}: line {idx}: Mark Zhao Thoughts heading is not followed by a recognized timestamp"
                )
            pending_mark_thought_timestamp = False
            continue

        if skip_thoughts:
            if role_marker is not None:
                skip_thoughts = False
            else:
                continue

        if pending_mark_timestamp:
            if not stripped:
                continue
            if not MARK_MESSAGE_TIMESTAMP_RE.fullmatch(stripped):
                raise TranscriptFormatError(
                    f"{path}: line {idx}: Mark Zhao message heading is not followed by a recognized timestamp"
                )
            pending_mark_timestamp = False
            continue

        if THOUGHTS_HEADING_RE.fullmatch(stripped):
            previous_role = current_role
            flush()
            if (
                format_profile == "mark_zhao_6.8.1"
                and active_mark_heading_line is not None
                and not active_mark_has_content
            ):
                raise TranscriptFormatError(
                    f"{path}: line {active_mark_heading_line}: Mark Zhao message content is empty"
                )
            pending_mark_thought_timestamp = format_profile == "mark_zhao_6.8.1"
            if include_thoughts:
                inside_mark_thoughts = format_profile == "mark_zhao_6.8.1"
                if previous_role == ROLE_USER:
                    current_prompt = normalize_text("\n\n".join(pending_user_parts))
                current_role = ROLE_ASSISTANT
                section_stack = ["Thoughts"]
            else:
                skip_thoughts = True
            continue

        if role_marker is not None:
            next_role, inline_text = role_marker
            previous_role = current_role
            flush()
            inside_mark_thoughts = False
            if format_profile == "mark_zhao_6.8.1":
                if active_mark_heading_line is not None and not active_mark_has_content:
                    raise TranscriptFormatError(
                        f"{path}: line {active_mark_heading_line}: Mark Zhao message content is empty"
                    )
                if next_role == ROLE_USER and previous_mark_role == ROLE_USER:
                    raise TranscriptFormatError(
                        f"{path}: line {idx}: Prompt appeared before the prior prompt received a Response"
                    )
                if next_role == ROLE_ASSISTANT and previous_mark_role is None:
                    raise TranscriptFormatError(f"{path}: line {idx}: Response has no preceding Prompt")
                previous_mark_role = next_role
                pending_mark_timestamp = True
                active_mark_heading_line = idx
                active_mark_has_content = False
            section_stack = []
            if next_role == ROLE_USER:
                current_exchange += 1
                pending_user_parts = []
                current_prompt = ""
                current_role = ROLE_USER
            else:
                if previous_role == ROLE_USER:
                    current_prompt = normalize_text("\n\n".join(pending_user_parts))
                current_role = ROLE_ASSISTANT
            if inline_text:
                para_start_line = idx
                para_lines.append(inline_text)
            continue

        if stripped.startswith("#"):
            level = len(stripped) - len(stripped.lstrip("#"))
            title = stripped.lstrip("#").strip()
            if title and current_role == ROLE_USER:
                if para_start_line is None:
                    para_start_line = idx
                para_lines.append(title)
            elif title:
                flush()
                if format_profile == "mark_zhao_6.8.1":
                    active_mark_has_content = True
                if level <= len(section_stack):
                    section_stack = section_stack[: max(level - 1, 0)]
                section_stack.append(title)
            continue

        if current_role is None:
            continue

        if stripped == "":
            flush()
            continue

        if para_start_line is None:
            para_start_line = idx
        para_lines.append(line)

    flush()
    if pending_mark_timestamp:
        raise TranscriptFormatError(f"{path}: final Mark Zhao message has no timestamp")
    if pending_mark_thought_timestamp:
        raise TranscriptFormatError(f"{path}: final Mark Zhao Thoughts block has no timestamp")
    if (
        format_profile == "mark_zhao_6.8.1"
        and active_mark_heading_line is not None
        and not active_mark_has_content
    ):
        raise TranscriptFormatError(
            f"{path}: line {active_mark_heading_line}: Mark Zhao message content is empty"
        )
    if format_profile == "mark_zhao_6.8.1" and previous_mark_role == ROLE_USER:
        raise TranscriptFormatError(f"{path}: final Prompt has no Response")
    return paragraphs


def parse_gc_markdown(path: Path, include_thoughts: bool) -> List[Paragraph]:
    """Backward-compatible alias for callers using the original parser name."""
    return parse_gc_transcript(path, include_thoughts=include_thoughts)


def build_passages(
    paragraphs: Iterable[Paragraph],
    include_roles: Sequence[str],
    max_chars: int,
) -> List[Passage]:
    passages: List[Passage] = []
    current_lines: List[str] = []
    current_len = 0
    current_section: Optional[str] = None
    current_role: Optional[str] = None
    current_file: Optional[str] = None
    current_line_start: Optional[int] = None
    current_exchange: Optional[int] = None
    current_prompt: Optional[str] = None

    def flush() -> None:
        nonlocal current_lines, current_len, current_section, current_role, current_file
        nonlocal current_line_start, current_exchange, current_prompt
        if not current_lines:
            return
        text = normalize_text("\n\n".join(current_lines))
        if text:
            passages.append(
                Passage(
                    text=text,
                    role=current_role or ROLE_ASSISTANT,
                    section=current_section or "",
                    line_start=current_line_start or 1,
                    file_path=current_file or "",
                    exchange_index=current_exchange or 0,
                    prompt_text=current_prompt or "",
                )
            )
        current_lines = []
        current_len = 0
        current_section = None
        current_role = None
        current_file = None
        current_line_start = None
        current_exchange = None
        current_prompt = None

    for para in paragraphs:
        if para.role not in include_roles:
            continue
        if (
            current_section != para.section
            or current_role != para.role
            or current_file != para.file_path
            or current_exchange != para.exchange_index
            or current_prompt != para.prompt_text
        ):
            flush()
        if current_len and (current_len + len(para.text) + 2 > max_chars):
            flush()
        if current_len == 0:
            current_section = para.section
            current_role = para.role
            current_file = para.file_path
            current_line_start = para.line_start
            current_exchange = para.exchange_index
            current_prompt = para.prompt_text
        current_lines.append(para.text)
        current_len += len(para.text) + 2

    flush()
    return passages


def passage_search_text(passage: Passage) -> str:
    if passage.prompt_text:
        return f"Prompt: {passage.prompt_text}\nResponse: {passage.text}"
    return passage.text


def sentence_split(text: str) -> List[str]:
    if not text:
        return []
    lines = text.splitlines()
    sentences: List[str] = []
    buffer: List[str] = []

    def flush_buffer() -> None:
        nonlocal buffer
        if not buffer:
            return
        joined = " ".join(buffer).strip()
        buffer = []
        if not joined:
            return
        parts = re.split(r"(?<=[.!?])\s+", joined)
        sentences.extend([p.strip() for p in parts if p.strip()])

    bullet_re = re.compile(r"^([-*•]|\d+\.)\s+(.*)$")
    for raw in lines:
        stripped = raw.strip()
        if not stripped:
            flush_buffer()
            continue
        m = bullet_re.match(stripped)
        if m:
            flush_buffer()
            bullet_text = m.group(2).strip()
            if bullet_text:
                sentences.append(bullet_text)
            continue
        buffer.append(stripped)

    flush_buffer()
    return sentences


def token_set(text: str) -> set:
    tokens = re.findall(r"[A-Za-z0-9']+", text.lower())
    return set(tokens)


def content_token_set(text: str) -> set:
    tokens = token_set(text)
    return {t for t in tokens if t not in STOPWORDS}


def topic_token_set(text: str) -> set:
    return {token for token in content_token_set(text) if token not in QUERY_FRAME_WORDS}


def token_overlap_score(q_tokens: set, s_tokens: set) -> float:
    if not q_tokens or not s_tokens:
        return 0.0
    return len(q_tokens & s_tokens) / float(len(q_tokens))


def jaccard_similarity(a: set, b: set) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / float(len(a | b))


def is_redundant_sentence(sentence: str, chosen: Sequence[str]) -> bool:
    s_norm = sentence.strip().lower()
    s_tokens = token_set(sentence)
    for other in chosen:
        o_norm = other.strip().lower()
        if s_norm in o_norm or o_norm in s_norm:
            return True
        if jaccard_similarity(s_tokens, token_set(other)) > 0.85:
            return True
    return False


def is_time_question(question: str) -> bool:
    return bool(
        re.search(
            r"\b(when|what time|what date|what year|how long|duration|begin|end|start|past|earlier|previous)\b",
            question,
            re.I,
        )
    )


def is_place_question(question: str) -> bool:
    return bool(re.search(r"\b(where|location|place)\b", question, re.I))


def is_definition_question(question: str) -> bool:
    return bool(DEFINITION_Q_RE.search(question))


def is_factoid_question(question: str) -> bool:
    return bool(FACTOID_Q_RE.search(question))


def is_yesno_question(question: str) -> bool:
    return bool(YESNO_Q_RE.search(question.strip()))


def has_time_signal(text: str) -> bool:
    return bool(TIME_SIGNAL_RE.search(text))


def has_place_signal(text: str) -> bool:
    return bool(PLACE_SIGNAL_RE.search(text) or LOCATION_ANSWER_RE.search(text))


def is_fragment_answer(answer: str, time_question: bool) -> bool:
    words = answer.split()
    if len(words) < 4:
        return True
    if time_question:
        return False
    if not VERB_SIGNAL_RE.search(answer) and not answer.strip().endswith((".", "!", "?")):
        return True
    return False


def infer_yesno(question: str, sentences: Sequence[str]) -> Optional[str]:
    q_tokens = content_token_set(question)
    if not sentences:
        return None
    pos = 0
    neg = 0
    for sent in sentences:
        sent_tokens = token_set(sent)
        overlap = len(q_tokens & sent_tokens)
        if overlap == 0 and not has_time_signal(sent):
            continue
        if NEGATION_RE.search(sent):
            neg += 1
        if has_time_signal(sent) or VERB_SIGNAL_RE.search(sent):
            pos += 1
    if pos > neg and pos > 0:
        return "Yes"
    if neg > pos and neg > 0:
        return "No"
    return None


def format_yesno_answer(question: str, summary: ExtractiveAnswer) -> str:
    if not is_yesno_question(question):
        return summary.text
    decision = infer_yesno(question, summary.sentences)
    if decision is None:
        if summary.text:
            return f"Not explicitly stated in the sources. {summary.text}"
        return "Not explicitly stated in the sources."
    if summary.text:
        return f"{decision}. {summary.text}"
    return f"{decision}."


def best_sentence_answer(
    question: str,
    passages: Sequence[Passage],
    results: Sequence[Tuple[int, float]],
    max_sentences: int,
) -> ExtractiveAnswer:
    q_tokens = token_set(question)
    time_question = is_time_question(question)
    place_question = is_place_question(question)
    best_score = None
    best_sentence = ""
    best_tail = ""
    best_tail_list: List[str] = []
    best_passage_idx: Optional[int] = None

    if not passages or not results:
        return ExtractiveAnswer("", [], [])

    max_rank = max(1, len(results))
    for rank, (idx, _score) in enumerate(results, 1):
        p = passages[idx]
        sentences = sentence_split(p.text)
        if not sentences:
            continue
        rank_boost = 1.0 - ((rank - 1) / max_rank) * 0.15
        section_penalty = 0.7 if OUTLINE_SECTION_RE.search(p.section or "") else 1.0
        for s_idx, sent in enumerate(sentences):
            base = token_overlap_score(q_tokens, token_set(sent))
            if time_question and has_time_signal(sent):
                base += 0.35
            if place_question and has_place_signal(sent):
                base += 0.2
            if len(sent) < 40:
                base *= 0.8
            score = base * rank_boost * section_penalty
            if best_score is None or score > best_score:
                best_score = score
                best_sentence = sent
                tail = sentences[s_idx : s_idx + max_sentences]
                best_tail_list = tail
                best_tail = " ".join(tail)
                best_passage_idx = idx

    if not best_sentence:
        fallback_idx = results[0][0]
        text = shorten_text(passages[fallback_idx].text, 240)
        return ExtractiveAnswer(text, [fallback_idx], [text])

    if max_sentences <= 1:
        text = best_sentence
        sentences = [best_sentence]
    else:
        text = best_tail or best_sentence
        sentences = best_tail_list or [best_sentence]

    if best_passage_idx is None:
        best_passage_idx = results[0][0]
    return ExtractiveAnswer(text, [best_passage_idx], sentences)


def extractive_summary(
    question: str,
    passages: Sequence[Passage],
    results: Sequence[Tuple[int, float]],
    max_sentences: int,
) -> ExtractiveAnswer:
    if not passages or not results or max_sentences <= 0:
        return ExtractiveAnswer("", [], [])

    q_tokens = token_set(question)
    q_content_tokens = content_token_set(question)
    if not q_content_tokens:
        q_content_tokens = q_tokens
    time_question = is_time_question(question)
    place_question = is_place_question(question)
    def_question = is_definition_question(question)
    yesno_question = is_yesno_question(question)
    factoid_question = is_factoid_question(question) or yesno_question

    candidates = []
    passage_sentences: dict[int, List[str]] = {}
    max_rank = max(1, len(results))
    for rank, (idx, _score) in enumerate(results, 1):
        p = passages[idx]
        sentences = sentence_split(p.text)
        if not sentences:
            continue
        passage_sentences[idx] = sentences
        rank_boost = 1.0 - ((rank - 1) / max_rank) * 0.15
        section_title = p.section or ""
        section_penalty = 1.0
        if OUTLINE_SECTION_RE.search(section_title):
            section_penalty *= 0.7
        if (def_question or time_question) and DOWNWEIGHT_SECTION_RE.search(section_title):
            section_penalty *= 0.6
        if time_question and HISTORY_SECTION_RE.search(section_title):
            section_penalty *= 0.35
        if def_question and HISTORY_SECTION_RE.search(section_title):
            section_penalty *= 0.4
        if def_question and DEFINITION_SECTION_RE.search(section_title):
            section_penalty *= 1.15
        for s_idx, sent in enumerate(sentences):
            if len(sent) < 40:
                continue
            if factoid_question and sent.rstrip().endswith(":"):
                continue
            if factoid_question and "|" in sent:
                continue
            if META_SENTENCE_RE.search(sent):
                continue
            sent_tokens = token_set(sent)
            base = token_overlap_score(q_content_tokens, sent_tokens)
            overlap_count = len(q_content_tokens & sent_tokens)
            base += min(0.3, 0.08 * overlap_count)
            if time_question and has_time_signal(sent):
                base += 0.35
            if place_question and has_place_signal(sent):
                base += 0.2
            if def_question and VERB_SIGNAL_RE.search(sent):
                base += 0.15
            if def_question and DEFINITION_SECTION_RE.search(sent):
                base += 0.1
            if time_question and TIME_CONTEXT_RE.search(sent):
                base += 0.15
            if len(sent) < 80:
                base *= 0.9
            if factoid_question and base < 0.05:
                base *= 0.6
            if def_question and SIGNIFICANCE_SENT_RE.search(sent):
                base *= 0.7
            score = base * rank_boost * section_penalty
            candidates.append(
                {
                    "score": score,
                    "rank": rank,
                    "s_idx": s_idx,
                    "p_idx": idx,
                    "section": section_title,
                    "sent": sent,
                }
            )

    if not candidates:
        return ExtractiveAnswer("", [], [])

    candidates.sort(key=lambda c: c["score"], reverse=True)
    chosen = []
    chosen_texts: List[str] = []
    def_or_time = def_question or time_question or yesno_question
    filtered = [
        c
        for c in candidates
        if not (HISTORY_SECTION_RE.search(c["section"]) or SIGNIFICANCE_SENT_RE.search(c["sent"]))
    ]
    allow_history = not def_or_time or len(filtered) < max_sentences
    active_candidates = candidates if allow_history else filtered

    def pick(predicate) -> None:
        for cand in active_candidates:
            if not predicate(cand):
                continue
            if def_question and not allow_history and HISTORY_SECTION_RE.search(cand["section"]):
                continue
            if def_question and not allow_history and SIGNIFICANCE_SENT_RE.search(cand["sent"]):
                continue
            if is_redundant_sentence(cand["sent"], chosen_texts):
                continue
            chosen.append(cand)
            chosen_texts.append(cand["sent"])
            return

    if time_question:
        pick(lambda c: has_time_signal(c["sent"]) and TIME_CONTEXT_RE.search(c["sent"]))
    if place_question:
        pick(lambda c: has_place_signal(c["sent"]))
    if def_question:
        pick(lambda c: DEFINITION_SECTION_RE.search(c["sent"]) or VERB_SIGNAL_RE.search(c["sent"]) is not None)

    if chosen and len(chosen) < max_sentences:
        anchor = chosen[0]
        sent_list = passage_sentences.get(anchor["p_idx"], [])
        for delta in (1, -1):
            if len(chosen) >= max_sentences:
                break
            adj_idx = anchor["s_idx"] + delta
            if adj_idx < 0 or adj_idx >= len(sent_list):
                continue
            adj_sent = sent_list[adj_idx]
            if len(adj_sent) < 40:
                continue
            if META_SENTENCE_RE.search(adj_sent):
                continue
            if def_question and not allow_history and HISTORY_SECTION_RE.search(anchor["section"]):
                continue
            if time_question and not has_time_signal(adj_sent):
                continue
            if place_question and not has_place_signal(adj_sent):
                continue
            if is_redundant_sentence(adj_sent, chosen_texts):
                continue
            if (time_question or place_question) and token_overlap_score(
                q_content_tokens, token_set(adj_sent)
            ) < 0.05:
                continue
            chosen.append(
                {
                    "score": anchor["score"] * 0.95,
                    "rank": anchor["rank"],
                    "s_idx": adj_idx,
                    "p_idx": anchor["p_idx"],
                    "sent": adj_sent,
                }
            )
            chosen_texts.append(adj_sent)

    time_selected = sum(1 for c in chosen if has_time_signal(c["sent"]))
    for cand in active_candidates:
        if len(chosen) >= max_sentences:
            break
        if is_redundant_sentence(cand["sent"], chosen_texts):
            continue
        if def_question and not allow_history and HISTORY_SECTION_RE.search(cand["section"]):
            continue
        if def_question and not allow_history and SIGNIFICANCE_SENT_RE.search(cand["sent"]):
            continue
        if time_question and not has_time_signal(cand["sent"]) and time_selected < 2:
            continue
        if place_question and not has_place_signal(cand["sent"]):
            continue
        if (time_question or place_question) and token_overlap_score(
            q_content_tokens, token_set(cand["sent"])
        ) < 0.05:
            continue
        chosen.append(cand)
        chosen_texts.append(cand["sent"])
        if has_time_signal(cand["sent"]):
            time_selected += 1

    if not chosen_texts:
        return ExtractiveAnswer("", [], [])

    sentences = [c["sent"] for c in chosen]
    passage_indices: List[int] = []
    for cand in chosen:
        if cand["p_idx"] not in passage_indices:
            passage_indices.append(cand["p_idx"])
    return ExtractiveAnswer(" ".join(sentences), passage_indices, sentences)


def shorten_text(text: str, max_chars: int) -> str:
    flat = " ".join(text.split())
    if len(flat) <= max_chars:
        return flat
    return flat[: max_chars - 3].rstrip() + "..."


def load_embedding_index(
    passages: Sequence[Passage],
    model_name: str,
    models_dir: Path,
    device_name: str,
    model_mode: str,
):
    if model_mode == "fallback":
        info("Embedding retrieval is disabled; using a lightweight local index.")
        return None, "fallback"

    try:
        from sentence_transformers import SentenceTransformer

        model_kwargs = {
            "cache_folder": str(models_dir),
            "device": device_name,
        }
        if model_mode == "local":
            signature = inspect.signature(SentenceTransformer.__init__)
            if "local_files_only" in signature.parameters:
                model_kwargs["local_files_only"] = True
        model = SentenceTransformer(model_name, **model_kwargs)
        index = EmbeddingIndex(model, passages)
        index.build()
        return index, "embedding"
    except Exception as exc:
        if model_mode == "local":
            warn(
                "A complete local embedding model was unavailable "
                f"({exc.__class__.__name__}: {exc}). Falling back without network access. "
                "Use GC_NLP_MODEL_MODE=download once while online to acquire the model."
            )
        else:
            warn(f"Embedding model unavailable ({exc.__class__.__name__}: {exc}). Falling back.")
        return None, "fallback"


def load_tfidf_index(passages: Sequence[Passage]):
    try:
        from sklearn.feature_extraction.text import TfidfVectorizer

        vectorizer = TfidfVectorizer(stop_words="english", max_features=50000)
        matrix = vectorizer.fit_transform([passage_search_text(p) for p in passages])
        return TfidfIndex(vectorizer, matrix, passages)
    except Exception as exc:
        warn(f"TF-IDF unavailable ({exc.__class__.__name__}: {exc}). Using overlap scoring.")
        return OverlapIndex(passages)


def retrieve_passages(index, query: str, top_k: int) -> List[Tuple[int, float]]:
    return index.query(query, top_k)


def _bounded_confidence(value: float) -> float:
    return round(max(0.0, min(1.0, value)), 3)


def assess_relevance(
    question: str,
    passages: Sequence[Passage],
    results: Sequence[Tuple[int, float]],
    backend: str,
) -> RelevanceAssessment:
    if not results:
        return RelevanceAssessment(
            is_relevant=False,
            backend=backend,
            confidence=0.0,
            top_score=0.0,
            lexical_overlap=0.0,
            reason="The retrieval index returned no candidate passages.",
        )

    question_content = content_token_set(question) or token_set(question)
    question_topics = topic_token_set(question)
    candidate_metrics = []
    for idx, score in results[:3]:
        if idx < 0 or idx >= len(passages):
            continue
        passage_tokens = content_token_set(passage_search_text(passages[idx]))
        content_overlap = token_overlap_score(question_content, passage_tokens)
        if question_topics:
            topic_matches = len(question_topics & passage_tokens)
            required_topic_matches = 1 if len(question_topics) <= 2 else 2
            topical_overlap = topic_matches / float(len(question_topics))
            has_required_overlap = topic_matches >= required_topic_matches
            lexical_overlap = topical_overlap
        else:
            has_required_overlap = content_overlap > 0.0
            lexical_overlap = content_overlap
        candidate_metrics.append(
            {
                "score": float(score),
                "lexical_overlap": lexical_overlap,
                "has_required_overlap": has_required_overlap,
            }
        )

    if not candidate_metrics:
        return RelevanceAssessment(
            is_relevant=False,
            backend=backend,
            confidence=0.0,
            top_score=0.0,
            lexical_overlap=0.0,
            reason="The retrieval index returned invalid candidate references.",
        )

    top_score = max(metric["score"] for metric in candidate_metrics)
    lexical_overlap = max(metric["lexical_overlap"] for metric in candidate_metrics)
    relevant = False

    if backend == "embedding":
        relevant = any(
            (metric["score"] >= 0.16 and metric["has_required_overlap"])
            or metric["score"] >= 0.48
            for metric in candidate_metrics
        )
        confidence = top_score * 1.25 + lexical_overlap * 0.35
        reason = (
            "Embedding similarity and topical evidence met the relevance threshold."
            if relevant
            else "Embedding similarity lacked sufficient topical support."
        )
    elif backend == "tfidf":
        relevant = any(
            metric["score"] >= 0.01 and metric["has_required_overlap"]
            for metric in candidate_metrics
        )
        confidence = top_score * 2.5 + lexical_overlap * 0.45
        reason = (
            "TF-IDF similarity included a matching topical term."
            if relevant
            else "TF-IDF similarity did not include sufficient topical overlap."
        )
    else:
        relevant = any(
            metric["score"] > 0.0 and metric["has_required_overlap"]
            for metric in candidate_metrics
        )
        confidence = top_score * 0.7 + lexical_overlap * 0.3
        reason = (
            "Lexical retrieval included a matching topical term."
            if relevant
            else "Lexical retrieval found no sufficiently relevant topical overlap."
        )

    return RelevanceAssessment(
        is_relevant=relevant,
        backend=backend,
        confidence=_bounded_confidence(confidence if relevant else min(confidence, 0.49)),
        top_score=round(top_score, 6),
        lexical_overlap=round(lexical_overlap, 6),
        reason=reason,
    )


def rerank_place_results(
    question: str,
    passages: Sequence[Passage],
    results: Sequence[Tuple[int, float]],
    limit: int,
) -> List[Tuple[int, float]]:
    if not is_place_question(question):
        return list(results)

    q_tokens = content_token_set(question) or token_set(question)
    score_map = {idx: score for idx, score in results}
    for idx, passage in enumerate(passages):
        section = passage.section or ""
        text = passage.text
        overlap = token_overlap_score(q_tokens, token_set(passage_search_text(passage)))
        if overlap < 0.15:
            continue

        boost = 0.0
        if LOCATION_ANSWER_RE.search(text):
            boost += 0.55
        if PLACE_SECTION_RE.search(section):
            boost += 0.45
        if OUTLINE_SECTION_RE.search(section):
            boost *= 0.55

        if boost <= 0:
            continue
        score_map[idx] = max(score_map.get(idx, 0.0), overlap + boost)

    return sorted(score_map.items(), key=lambda item: item[1], reverse=True)[:limit]


def format_sources(
    passages: Sequence[Passage],
    results: Sequence[Tuple[int, float]],
    used_passage_indices: Sequence[int],
) -> List[dict]:
    score_map = {idx: score for idx, score in results}
    sources = []
    seen = set()
    indices = list(used_passage_indices)
    for idx in indices:
        if idx in seen:
            continue
        seen.add(idx)
        p = passages[idx]
        sources.append(
            {
                "rank": len(sources) + 1,
                "score": score_map.get(idx, 0.0),
                "file": Path(p.file_path).name,
                "path": p.file_path,
                "section": p.section or "(no section)",
                "line_start": p.line_start,
                "exchange": p.exchange_index,
                "prompt": shorten_text(p.prompt_text, 220) if p.prompt_text else "",
                "snippet": shorten_text(p.text, 280),
            }
        )
    return sources


def answer_question(
    question: str,
    passages: Sequence[Passage],
    results: Sequence[Tuple[int, float]],
    max_answer_sentences: int,
) -> Tuple[str, List[int]]:
    if not results:
        return "", []

    if is_place_question(question):
        summary_sentences = min(max_answer_sentences, 3)
    elif is_factoid_question(question):
        summary_sentences = max(5, max_answer_sentences)
    else:
        summary_sentences = max(7, max_answer_sentences)
    summary = extractive_summary(question, passages, results, summary_sentences)
    if not summary.text:
        summary = best_sentence_answer(question, passages, results, max_answer_sentences)
    answer_text = format_yesno_answer(question, summary)
    return answer_text, summary.passage_indices


def validate_files(paths: Sequence[str]) -> List[Path]:
    files = []
    for raw in paths:
        p = Path(raw).expanduser().resolve()
        if not p.exists() or not p.is_file():
            warn(f"Transcript file not found: {raw}")
            continue
        files.append(p)
    return files


def build_index(
    passages: Sequence[Passage],
    model_name: str,
    models_dir: Path,
    device_name: str,
    model_mode: str,
):
    index, _status = load_embedding_index(
        passages,
        model_name,
        models_dir,
        device_name,
        model_mode,
    )
    if index is not None:
        return index
    tfidf = load_tfidf_index(passages)
    return tfidf


def run_query(
    question: str,
    passages: Sequence[Passage],
    index,
    top_k: int,
    max_answer_sentences: int,
) -> dict:
    retrieval_k = max(top_k, 20) if is_place_question(question) else top_k
    results = retrieve_passages(index, question, retrieval_k)
    results = rerank_place_results(question, passages, results, retrieval_k)
    backend = getattr(index, "backend", "overlap")
    relevance = assess_relevance(question, passages, results, backend)
    relevance_output = {
        "backend": relevance.backend,
        "confidence": relevance.confidence,
        "top_score": relevance.top_score,
        "lexical_overlap": relevance.lexical_overlap,
        "reason": relevance.reason,
    }
    if not relevance.is_relevant:
        return {
            "question": question,
            "status": "insufficient_evidence",
            "answer": NO_EVIDENCE_MESSAGE,
            "relevance": relevance_output,
            "sources": [],
        }

    answer, used_passages = answer_question(
        question,
        passages,
        results,
        max_answer_sentences,
    )
    if not answer or not used_passages:
        return {
            "question": question,
            "status": "insufficient_evidence",
            "answer": NO_EVIDENCE_MESSAGE,
            "relevance": relevance_output,
            "sources": [],
        }
    sources = format_sources(passages, results, used_passages)
    unique_used_passages = len(dict.fromkeys(used_passages))
    if len(sources) != unique_used_passages:
        raise RuntimeError("Citation generation omitted a passage used in the answer.")
    return {
        "question": question,
        "status": "answered",
        "answer": answer,
        "relevance": relevance_output,
        "sources": sources,
    }


def print_result(result: dict, as_json: bool) -> None:
    if as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return

    print("Answer:")
    print(result.get("answer", ""))
    print("\nSources:")
    sources = result.get("sources", [])
    if not sources:
        print("  None (no passage met the relevance threshold).")
    for src in sources:
        label = f"[{src['rank']}] {src['file']}:{src['line_start']}"
        section = src.get("section") or "(no section)"
        snippet = src.get("snippet", "")
        print(f"{label} | {section}")
        if src.get("prompt"):
            print(f"  Prompt {src.get('exchange', 0)}: {src['prompt']}")
        print(f"  {snippet}")


def split_inputs(args: Sequence[str]) -> Tuple[List[str], Optional[str]]:
    files: List[str] = []
    question_parts: List[str] = []
    for arg in args:
        p = Path(arg).expanduser()
        if p.exists() and p.is_file():
            files.append(str(p))
            continue
        if re.search(r"\.(md|markdown|txt)$", arg, re.IGNORECASE):
            files.append(arg)
            continue
        question_parts.append(arg)
    question = " ".join(question_parts).strip()
    return files, question or None


def want_json_output() -> bool:
    val = os.getenv("GC_NLP_OUTPUT", "").strip().lower()
    if val in {"json", "1", "true", "yes"}:
        return True
    val = os.getenv("GC_NLP_JSON", "").strip().lower()
    return val in {"json", "1", "true", "yes"}


def main() -> int:
    argv = sys.argv[1:]
    if any(arg.startswith("-") for arg in argv):
        print("No flags are supported. Run without flags and pass files/questions as plain arguments.")
        return 2

    files, question = split_inputs(argv)
    if not files:
        picked = pick_files_dialog()
        if picked:
            files.extend(picked)

    if not files:
        print("No files provided. Pass file paths or run without arguments to pick files.")
        return 2

    paths = validate_files(files)
    if not paths:
        print("No valid files to process.")
        return 2

    models_dir = Path(__file__).resolve().parent / "models"
    ensure_models_dir(models_dir)
    model_mode = get_model_mode()
    configure_model_environment(model_mode)
    device_name = select_device()
    info(f"Using device: {device_name}")
    info(f"Using model mode: {model_mode}")

    paragraphs: List[Paragraph] = []
    for path in paths:
        paragraphs.extend(parse_gc_transcript(path, include_thoughts=False))

    include_roles = [ROLE_ASSISTANT]

    max_chars = 1200
    passages = build_passages(paragraphs, include_roles, max_chars)
    if not passages:
        print("No passages to index. Check input files or include roles.")
        return 2

    index = build_index(
        passages,
        DEFAULT_EMBED_MODEL,
        models_dir,
        device_name,
        model_mode,
    )
    info(f"Using retrieval backend: {getattr(index, 'backend', 'overlap')}")
    output_json = want_json_output()
    top_k = 5
    max_answer_sentences = 6

    def handle_question(q: str) -> dict:
        return run_query(
            q,
            passages,
            index,
            top_k,
            max_answer_sentences,
        )

    if question:
        result = handle_question(question)
        print_result(result, output_json)
        return 0

    if not question:
        print("\nInteractive mode. Type 'exit' to quit.")
        while True:
            try:
                q = input("\nQuestion> ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nExiting.")
                break
            if not q:
                continue
            if q.lower() in {"exit", "quit"}:
                break
            result = handle_question(q)
            print_result(result, output_json)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
