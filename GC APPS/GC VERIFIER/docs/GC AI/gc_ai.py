#!/usr/bin/env python3
"""
GC AI: AI/NLP analysis for Grand Chronology markdown exports.

This script is standalone and independent of gc_verify_v2.py.
It focuses on AI-first analysis (semantic alignment, QA, NLI, RAG, topics,
entities/time expressions) and exports JSON/CSV/HTML summaries plus per-file
details. PDF is optional if ReportLab is installed.
"""

from __future__ import annotations

import csv
import datetime as dt
import json
import math
import os
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

try:
    import tkinter as tk
    from tkinter import filedialog, messagebox, scrolledtext, ttk
except Exception:
    tk = None
    filedialog = None
    messagebox = None
    scrolledtext = None
    ttk = None

try:
    import numpy as np
except Exception:  # pragma: no cover - optional dependency
    np = None

try:
    from sentence_transformers import SentenceTransformer
except Exception:  # pragma: no cover - optional dependency
    SentenceTransformer = None

try:
    from transformers import pipeline
except Exception:  # pragma: no cover - optional dependency
    pipeline = None

try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.cluster import KMeans
except Exception:  # pragma: no cover - optional dependency
    TfidfVectorizer = None
    KMeans = None

try:
    import spacy
except Exception:  # pragma: no cover - optional dependency
    spacy = None


DEFAULT_MODELS = {
    "embeddings": "sentence-transformers/all-MiniLM-L6-v2",
    "qa": "deepset/minilm-uncased-squad2",
    "nli": "cross-encoder/nli-deberta-v3-base",
}

DEFAULT_QA_TOP_K = 4
DEFAULT_QA_REF_CONTEXTS = 3
DEFAULT_QA_MAX_CONTEXT_CHARS = 5000
DEFAULT_PASSAGE_MAX_CHARS = 800

ALLOWED_SUFFIXES = {".md", ".markdown"}
APP_NAME = "Grand Chronology AI"
APP_VERSION = "1.0.0"

USER_ROLE = "USER"
ASSISTANT_ROLE = "ASSISTANT"
THOUGHTS_ROLE = "Thoughts"

PROMPT_COUNT = 35
QUESTION_COUNT = 34


@dataclass
class AnalysisConfig:
    qa_top_k: int = DEFAULT_QA_TOP_K
    qa_ref_contexts: int = DEFAULT_QA_REF_CONTEXTS
    qa_max_context_chars: int = DEFAULT_QA_MAX_CONTEXT_CHARS
    passage_max_chars: int = DEFAULT_PASSAGE_MAX_CHARS


class RunLogger:
    def __init__(self) -> None:
        self.entries: List[str] = []

    def info(self, message: str) -> None:
        line = f"[INFO] {message}"
        self.entries.append(line)
        print(line)

    def warn(self, message: str) -> None:
        line = f"[WARN] {message}"
        self.entries.append(line)
        print(line)

    def error(self, message: str) -> None:
        line = f"[ERROR] {message}"
        self.entries.append(line)
        print(line)

    def write(self, path: str) -> None:
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(self.entries) + "\n")


def safe_mkdir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def pick_files_native(parent: Optional[Any] = None) -> List[str]:
    if tk is None or filedialog is None:
        return []
    files = filedialog.askopenfilenames(
        parent=parent,
        title="Select Grand Chronology markdown files",
        filetypes=[("Markdown", "*.md *.markdown"), ("All files", "*.*")],
    )
    return list(files)


def pick_folder_native(parent: Optional[Any] = None, initialdir: Optional[str] = None) -> Optional[str]:
    if tk is None or filedialog is None:
        return None
    kwargs: Dict[str, Any] = {"parent": parent, "title": "Select export folder", "mustexist": False}
    if initialdir:
        kwargs["initialdir"] = initialdir
    folder = filedialog.askdirectory(**kwargs)
    return folder or None


def normalize_paths(raw_paths: List[str]) -> Tuple[List[str], List[str]]:
    good: List[str] = []
    bad: List[str] = []
    seen: set[str] = set()
    for raw in raw_paths:
        p = raw.strip().strip("\"'")
        if not p:
            continue
        path = Path(p).expanduser()
        if not path.is_absolute():
            path = Path.cwd() / path
        try:
            path = path.resolve()
        except Exception:
            path = path
        if path.suffix.lower() not in ALLOWED_SUFFIXES or not path.exists() or not path.is_file():
            bad.append(str(path))
            continue
        if str(path) in seen:
            continue
        seen.add(str(path))
        good.append(str(path))
    return good, bad


def display_name_for_path(path: str) -> str:
    p = Path(path)
    parent = p.parent.name
    if parent:
        return f"{p.name} ({parent})"
    return p.name


def normalize_superscripts(text: str) -> str:
    mapping = {
        "\u2070": "0",
        "\u00b9": "1",
        "\u00b2": "2",
        "\u00b3": "3",
        "\u2074": "4",
        "\u2075": "5",
        "\u2076": "6",
        "\u2077": "7",
        "\u2078": "8",
        "\u2079": "9",
        "\u207b": "-",
        "\u207a": "+",
    }
    for key, value in mapping.items():
        text = text.replace(key, value)
    return text


def clean_text(text: str) -> str:
    text = re.sub(r"[\uE200-\uE2FF]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def tokenize(text: str) -> List[str]:
    return re.findall(r"[A-Za-z0-9']+", text.lower())


def jaccard_similarity(text_a: str, text_b: str) -> float:
    set_a = set(tokenize(text_a))
    set_b = set(tokenize(text_b))
    if not set_a or not set_b:
        return 0.0
    return len(set_a & set_b) / float(len(set_a | set_b))


def cosine_similarity(vec_a: Iterable[float], vec_b: Iterable[float]) -> float:
    if np is not None:
        a = np.array(list(vec_a), dtype=float)
        b = np.array(list(vec_b), dtype=float)
        denom = (np.linalg.norm(a) * np.linalg.norm(b))
        if denom == 0.0:
            return 0.0
        return float(np.dot(a, b) / denom)
    # Fallback without numpy
    a_list = list(vec_a)
    b_list = list(vec_b)
    if not a_list or not b_list or len(a_list) != len(b_list):
        return 0.0
    dot = sum(x * y for x, y in zip(a_list, b_list))
    norm_a = math.sqrt(sum(x * x for x in a_list))
    norm_b = math.sqrt(sum(y * y for y in b_list))
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    return dot / (norm_a * norm_b)


def tfidf_similarity(text_a: str, text_b: str) -> float:
    if TfidfVectorizer is None:
        return jaccard_similarity(text_a, text_b)
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform([text_a, text_b])
    a_vec = matrix[0].toarray()[0]
    b_vec = matrix[1].toarray()[0]
    return cosine_similarity(a_vec, b_vec)


def tfidf_scores(query: str, passages: List[str]) -> List[float]:
    if TfidfVectorizer is None:
        return [jaccard_similarity(query, passage) for passage in passages]
    vectorizer = TfidfVectorizer(stop_words="english")
    texts = [query] + passages
    matrix = vectorizer.fit_transform(texts)
    query_vec = matrix[0]
    scores = (matrix[1:] @ query_vec.T).toarray().ravel()
    return [float(score) for score in scores]


class SimilarityEngine:
    def __init__(self, embedder: Optional[Any], logger: RunLogger) -> None:
        self.embedder = embedder
        self.logger = logger

    def embed(self, texts: List[str]) -> Optional[Any]:
        if not self.embedder:
            return None
        try:
            return self.embedder.encode(
                texts,
                show_progress_bar=False,
                normalize_embeddings=True,
            )
        except Exception as exc:
            self.logger.warn(f"Embedding failed; falling back to lexical similarity: {exc}")
            return None

    def similarity(self, text_a: str, text_b: str) -> float:
        if self.embedder:
            vectors = self.embed([text_a, text_b])
            if vectors is not None:
                return float(np.dot(vectors[0], vectors[1])) if np is not None else cosine_similarity(vectors[0], vectors[1])
        return tfidf_similarity(text_a, text_b)

    def rank_passages(self, query: str, passages: List[Dict[str, Any]], top_k: int) -> List[Dict[str, Any]]:
        if not passages:
            return []
        if self.embedder:
            p_texts = [p["text"] for p in passages]
            p_vectors = self.embed(p_texts)
            q_vector = self.embed([query])
            if p_vectors is not None and q_vector is not None:
                q_vec = q_vector[0]
                if np is not None:
                    scores = p_vectors @ q_vec
                else:
                    scores = [cosine_similarity(vec, q_vec) for vec in p_vectors]
                ranked = sorted(enumerate(scores), key=lambda x: x[1], reverse=True)[:top_k]
                return [
                    {**passages[idx], "score": float(score)}
                    for idx, score in ranked
                ]
        scores = tfidf_scores(query, [p["text"] for p in passages])
        ranked = sorted(enumerate(scores), key=lambda x: x[1], reverse=True)[:top_k]
        return [
            {**passages[idx], "score": float(score)}
            for idx, score in ranked
        ]


class ModelManager:
    def __init__(self, models_dir: str, logger: RunLogger) -> None:
        self.models_dir = models_dir
        self.logger = logger
        self.cache_dir = os.path.join(models_dir, "hf_cache")
        safe_mkdir(self.cache_dir)
        os.environ.setdefault("HF_HOME", self.cache_dir)
        os.environ.setdefault("TRANSFORMERS_CACHE", self.cache_dir)
        os.environ.setdefault("HUGGINGFACE_HUB_CACHE", self.cache_dir)

        self.embedding_model = None
        self.qa_pipeline = None
        self.nli_pipeline = None
        self._embedding_attempted = False
        self._qa_attempted = False
        self._nli_attempted = False

    def resolve_model_path(self, model_name: str) -> str:
        candidates = [
            os.path.join(self.models_dir, model_name.replace("/", os.sep)),
            os.path.join(self.models_dir, model_name.split("/")[-1]),
            os.path.join(self.models_dir, model_name.replace("/", "-")),
        ]
        for candidate in candidates:
            if os.path.isdir(candidate):
                self.logger.info(f"Using local model at {candidate}")
                return candidate
        return model_name

    def load_embeddings(self) -> Optional[Any]:
        if self._embedding_attempted:
            return self.embedding_model
        self._embedding_attempted = True
        if SentenceTransformer is None:
            self.logger.warn("sentence-transformers not available; embeddings disabled.")
            return None
        model_name = DEFAULT_MODELS["embeddings"]
        model_path = self.resolve_model_path(model_name)
        try:
            self.embedding_model = SentenceTransformer(model_path, cache_folder=self.cache_dir)
            self.logger.info(f"Embeddings ready: {model_name}")
        except Exception as exc:
            self.logger.warn(f"Failed to load embeddings model ({model_name}): {exc}")
            self.embedding_model = None
        return self.embedding_model

    def load_qa(self) -> Optional[Any]:
        if self._qa_attempted:
            return self.qa_pipeline
        self._qa_attempted = True
        if pipeline is None:
            self.logger.warn("transformers not available; QA disabled.")
            return None
        model_name = DEFAULT_MODELS["qa"]
        model_path = self.resolve_model_path(model_name)
        try:
            self.qa_pipeline = pipeline(
                "question-answering",
                model=model_path,
                tokenizer=model_path,
                device=-1,
            )
            self.logger.info(f"QA pipeline ready: {model_name}")
        except Exception as exc:
            self.logger.warn(f"Failed to load QA model ({model_name}): {exc}")
            self.qa_pipeline = None
        return self.qa_pipeline

    def load_nli(self) -> Optional[Any]:
        if self._nli_attempted:
            return self.nli_pipeline
        self._nli_attempted = True
        if pipeline is None:
            self.logger.warn("transformers not available; NLI disabled.")
            return None
        model_name = DEFAULT_MODELS["nli"]
        model_path = self.resolve_model_path(model_name)
        try:
            try:
                self.nli_pipeline = pipeline(
                    "text-classification",
                    model=model_path,
                    tokenizer=model_path,
                    top_k=None,
                    device=-1,
                )
            except TypeError:
                self.nli_pipeline = pipeline(
                    "text-classification",
                    model=model_path,
                    tokenizer=model_path,
                    return_all_scores=True,
                    device=-1,
                )
            self.logger.info(f"NLI pipeline ready: {model_name}")
        except Exception as exc:
            self.logger.warn(f"Failed to load NLI model ({model_name}): {exc}")
            self.nli_pipeline = None
        return self.nli_pipeline


def parse_gc_markdown(text: str, file_path: str, logger: RunLogger) -> Dict[str, Any]:
    lines = text.splitlines()
    title = ""
    source_url = ""

    for idx, line in enumerate(lines):
        if line.startswith("# "):
            title = line[2:].strip()
            for line_after in lines[idx + 1 : idx + 5]:
                if line_after.strip().startswith("http"):
                    source_url = line_after.strip()
                    break
            break

    sections: List[Dict[str, str]] = []
    current_role: Optional[str] = None
    buffer: List[str] = []

    for line in lines:
        role_header = line.strip()
        if role_header in ("## USER", "## ASSISTANT", "## Thoughts"):
            if current_role is not None:
                sections.append({"role": current_role, "text": "\n".join(buffer).strip()})
            current_role = role_header.replace("## ", "")
            buffer = []
            continue
        if current_role is not None:
            buffer.append(line)

    if current_role is not None:
        sections.append({"role": current_role, "text": "\n".join(buffer).strip()})

    user_msgs = [s["text"] for s in sections if s["role"] == USER_ROLE]
    assistant_msgs = [s["text"] for s in sections if s["role"] == ASSISTANT_ROLE]

    if len(user_msgs) != len(assistant_msgs):
        logger.warn(
            f"Message count mismatch in {file_path}: {len(user_msgs)} user vs {len(assistant_msgs)} assistant."
        )

    pairs = []
    for idx, user_msg in enumerate(user_msgs):
        assistant_msg = assistant_msgs[idx] if idx < len(assistant_msgs) else ""
        pairs.append(
            {
                "index": idx + 1,
                "question": user_msg.strip(),
                "response": assistant_msg.strip(),
            }
        )

    metadata = {}
    summary_text = ""
    if pairs:
        last_user_text = pairs[-1]["question"]
        if "AI-GENERATED TITLE:" in last_user_text or "TIMESTAMP:" in last_user_text:
            metadata = parse_metadata_block(last_user_text)
            summary_text = pairs[-1]["response"]
            pairs = pairs[:-1]

    outline_text = ""
    if len(pairs) >= QUESTION_COUNT:
        outline_text = pairs[QUESTION_COUNT - 1]["response"]

    topic = infer_topic_from_q1(pairs[0]["question"]) if pairs else ""
    if not topic and metadata.get("topic_line"):
        topic = metadata["topic_line"]

    thread_text = "\n\n".join(
        [pair["response"] for pair in pairs[:QUESTION_COUNT]]
    )

    return {
        "file_path": file_path,
        "title": title,
        "source_url": source_url,
        "pairs": pairs,
        "metadata": metadata,
        "topic": topic,
        "summary_text": summary_text,
        "outline_text": outline_text,
        "thread_text": thread_text,
    }


def infer_topic_from_q1(question: str) -> str:
    match = re.match(r"(?i)\s*what\s+is\s+(.*?)[\?\.]?\s*$", question.strip())
    if match:
        return match.group(1).strip().strip('"').strip("'")
    return question.strip()


def parse_metadata_block(text: str) -> Dict[str, Any]:
    metadata: Dict[str, Any] = {
        "topic_line": "",
        "ai_generated_title": "",
        "assistant": "",
        "developer": "",
        "user": "",
        "timestamp": "",
        "timestamp_iso": "",
        "raw_lines": [],
        "sections": {},
    }
    current_section = None
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        metadata["raw_lines"].append(stripped)
        if re.match(r"^\[.+\]$", stripped):
            metadata["topic_line"] = stripped.strip("[]")
            continue
        if stripped.isupper() and ":" not in stripped:
            current_section = stripped
            metadata["sections"].setdefault(current_section, {})
            continue
        if ":" in stripped:
            key, value = [part.strip() for part in stripped.split(":", 1)]
            lower_key = key.lower().replace(" ", "_")
            if key == "AI-GENERATED TITLE":
                metadata["ai_generated_title"] = value.strip('"')
            elif key == "ASSISTANT":
                metadata["assistant"] = value
            elif key == "DEVELOPER":
                metadata["developer"] = value
            elif key == "USER":
                metadata["user"] = value
            elif key == "TIMESTAMP":
                metadata["timestamp"] = value
                iso_match = re.search(r"ISO 8601:\s*([0-9T:\.\-]+Z)", value)
                if iso_match:
                    metadata["timestamp_iso"] = iso_match.group(1)
            if current_section:
                metadata["sections"].setdefault(current_section, {})[lower_key] = value
            else:
                metadata[lower_key] = value
    return metadata


def split_passages(text: str, max_chars: int) -> List[str]:
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    passages: List[str] = []
    current = ""
    for paragraph in paragraphs:
        if not current:
            current = paragraph
            continue
        if len(current) + len(paragraph) + 2 <= max_chars:
            current = current + "\n\n" + paragraph
        else:
            passages.append(current)
            current = paragraph
    if current:
        passages.append(current)
    return passages


def build_reference_passages(
    guidelines_text: str,
    other_responses: List[str],
    max_chars: int,
) -> List[Dict[str, Any]]:
    passages: List[Dict[str, Any]] = []
    if guidelines_text:
        for idx, chunk in enumerate(split_passages(guidelines_text, max_chars)):
            passages.append(
                {"source": "guidelines", "index": idx, "text": chunk}
            )
    for idx, response in enumerate(other_responses):
        for sub_idx, chunk in enumerate(split_passages(response, max_chars)):
            passages.append(
                {
                    "source": "assistant_responses",
                    "index": f"{idx}-{sub_idx}",
                    "text": chunk,
                }
            )
    return passages


def qa_answer(question: str, context: str, qa_pipeline: Any, max_chars: int) -> Dict[str, Any]:
    if not qa_pipeline:
        return {"answer": "", "score": None}
    trimmed = context[:max_chars]
    try:
        result = qa_pipeline(question=question, context=trimmed)
        return {"answer": result.get("answer", ""), "score": result.get("score")}
    except Exception:
        return {"answer": "", "score": None}


def trim_text(text: str, max_chars: int) -> str:
    if len(text) <= max_chars:
        return text
    return text[:max_chars]


def nli_scores(premise: str, hypothesis: str, nli_pipeline: Any) -> Dict[str, Any]:
    if not nli_pipeline:
        return {
            "entailment": None,
            "contradiction": None,
            "neutral": None,
            "label": "",
        }
    premise_trimmed = trim_text(premise, 1500)
    hypothesis_trimmed = trim_text(hypothesis, 400)
    try:
        results = nli_pipeline(
            {"text": premise_trimmed, "text_pair": hypothesis_trimmed},
            truncation=True,
            max_length=512,
        )
    except Exception:
        return {
            "entailment": None,
            "contradiction": None,
            "neutral": None,
            "label": "",
        }
    scores: Dict[str, Any] = {}

    if isinstance(results, dict):
        results_list = [results]
    elif isinstance(results, list) and results and isinstance(results[0], dict):
        results_list = results
    elif isinstance(results, list) and results and isinstance(results[0], list):
        results_list = results[0]
    else:
        results_list = []

    for item in results_list:
        label = item.get("label", "").lower()
        scores[label] = item.get("score")

    entailment = None
    contradiction = None
    neutral = None
    label = ""

    if scores and not any(key in scores for key in ("entailment", "contradiction", "neutral")):
        mapped: Dict[str, Any] = {}
        for key, value in scores.items():
            if "label_0" in key:
                mapped["contradiction"] = value
            elif "label_1" in key:
                mapped["neutral"] = value
            elif "label_2" in key:
                mapped["entailment"] = value
        if mapped:
            scores = mapped

    if scores:
        for key, value in scores.items():
            if "entail" in key:
                entailment = value
            elif "contradict" in key:
                contradiction = value
            elif "neutral" in key:
                neutral = value
        if entailment is not None or contradiction is not None or neutral is not None:
            label = max(
                [("entailment", entailment), ("contradiction", contradiction), ("neutral", neutral)],
                key=lambda x: -1 if x[1] is None else x[1],
            )[0]
        else:
            label = max(scores.items(), key=lambda x: x[1])[0]
    return {
        "entailment": entailment,
        "contradiction": contradiction,
        "neutral": neutral,
        "label": label,
    }


def extract_time_expressions(text: str) -> List[str]:
    normalized = normalize_superscripts(text)
    patterns = [
        r"\b\d{1,3}(?:,\d{3})+(?:\.\d+)?\s*(?:years?|yr|yrs|seconds?|secs|s|minutes?|mins|hours?|days?)\b",
        r"\b\d+(?:\.\d+)?\s*(?:billion|million|thousand)?\s*(?:years?|yr|yrs|seconds?|secs|s|minutes?|mins|hours?|days?)\b",
        r"\b\d+(?:\.\d+)?\s*(?:K|GeV|MeV|eV)\b",
        r"\b10\^?-?\d+\s*(?:s|sec|seconds|yr|yrs|years|K|GeV|MeV|eV)\b",
        r"\b(1[0-9]{3}|20[0-9]{2}|21[0-9]{2})\b",
        r"\b(?:BC|BCE|CE|AD)\b",
    ]
    matches: List[str] = []
    for pattern in patterns:
        for match in re.finditer(pattern, normalized):
            matches.append(match.group(0))
    seen = set()
    ordered = []
    for match in matches:
        if match not in seen:
            seen.add(match)
            ordered.append(match)
    return ordered


def extract_timeline_signals(text: str) -> Dict[str, Any]:
    lowered = text.lower()
    keywords = ["before", "after", "during", "then", "later", "earlier", "century", "epoch", "era", "timeline"]
    counts = {key: lowered.count(key) for key in keywords}
    return {
        "keyword_counts": counts,
        "total_keyword_hits": sum(counts.values()),
    }


def extract_entities(text: str, nlp: Optional[Any]) -> List[Dict[str, str]]:
    entities: List[Dict[str, str]] = []
    if nlp:
        doc = nlp(text)
        for ent in doc.ents:
            entities.append({"text": ent.text, "label": ent.label_})
        return entities

    candidates = re.findall(r"\b(?:[A-Z][a-z]+(?:\s+[A-Z][a-z]+){0,3})\b", text)
    stop = {"The", "A", "An", "In", "On", "At", "Of", "For", "And", "Or", "To"}
    for candidate in candidates:
        if candidate in stop:
            continue
        entities.append({"text": candidate, "label": "PROPN"})
    return entities


def extract_keywords(responses: List[str], top_n: int = 5) -> List[List[str]]:
    if not responses:
        return []
    if TfidfVectorizer is None:
        keywords = []
        stop = {"the", "and", "for", "with", "that", "this", "from", "are", "was", "were", "have", "has"}
        for response in responses:
            tokens = [t for t in tokenize(response) if t not in stop and len(t) > 2]
            freq: Dict[str, int] = {}
            for token in tokens:
                freq[token] = freq.get(token, 0) + 1
            top = sorted(freq.items(), key=lambda x: x[1], reverse=True)[:top_n]
            keywords.append([token for token, _ in top])
        return keywords

    vectorizer = TfidfVectorizer(stop_words="english", max_features=2000, ngram_range=(1, 2))
    matrix = vectorizer.fit_transform(responses)
    feature_names = vectorizer.get_feature_names_out()
    keywords = []
    for row in matrix:
        row_array = row.toarray()[0]
        top_indices = row_array.argsort()[::-1][:top_n]
        keywords.append([feature_names[idx] for idx in top_indices if row_array[idx] > 0])
    return keywords


def cluster_responses(responses: List[str]) -> Tuple[List[int], Dict[int, List[str]]]:
    if not responses or len(responses) < 2:
        return [0 for _ in responses], {}
    if TfidfVectorizer is None or KMeans is None:
        return [0 for _ in responses], {}
    vectorizer = TfidfVectorizer(stop_words="english", max_features=2000, ngram_range=(1, 2))
    matrix = vectorizer.fit_transform(responses)
    n_clusters = min(6, max(2, int(round(math.sqrt(len(responses))))))
    model = KMeans(n_clusters=n_clusters, n_init=10, random_state=42)
    labels = model.fit_predict(matrix)
    feature_names = vectorizer.get_feature_names_out()
    cluster_keywords: Dict[int, List[str]] = {}
    centers = model.cluster_centers_
    for idx in range(n_clusters):
        top_indices = centers[idx].argsort()[::-1][:5]
        cluster_keywords[idx] = [feature_names[i] for i in top_indices]
    return labels.tolist(), cluster_keywords


def format_list(value: Any) -> str:
    return json.dumps(value, ensure_ascii=True)


def find_guidelines_path(base_dir: str) -> Optional[str]:
    base = Path(base_dir).expanduser()
    candidates = [base] + list(base.parents)
    for parent in candidates:
        target = parent / "GC ARCHIVE" / "GC 2026" / "GC GUIDELINES.txt"
        if target.is_file():
            return str(target)
    return None


def load_spacy_model(logger: RunLogger) -> Optional[Any]:
    if spacy is None:
        logger.warn("spaCy not available; entity extraction will use regex fallback.")
        return None
    try:
        return spacy.load("en_core_web_sm")
    except Exception:
        logger.warn("spaCy model en_core_web_sm not available; using regex fallback.")
        return None


def analyze_file(
    file_data: Dict[str, Any],
    guidelines_text: str,
    other_responses: List[str],
    models: ModelManager,
    similarity_engine: SimilarityEngine,
    config: AnalysisConfig,
    nlp: Optional[Any],
    logger: RunLogger,
) -> Dict[str, Any]:
    pairs = file_data["pairs"]
    topic = file_data["topic"]

    reference_passages = build_reference_passages(
        guidelines_text,
        other_responses,
        config.passage_max_chars,
    )

    qa_pipeline = models.load_qa()
    nli_pipeline = models.load_nli()

    qa_rows: List[Dict[str, Any]] = []

    for pair in pairs[:QUESTION_COUNT]:
        question = clean_text(pair["question"])
        response = clean_text(pair["response"])
        prompt_alignment = similarity_engine.similarity(question, response)

        qa_main = qa_answer(question, response, qa_pipeline, config.qa_max_context_chars)
        coverage_score = similarity_engine.similarity(question, response)

        top_passages = similarity_engine.rank_passages(question, reference_passages, config.qa_top_k)
        ref_context = "\n\n".join([p["text"] for p in top_passages[: config.qa_ref_contexts]])
        qa_ref = qa_answer(question, ref_context, qa_pipeline, config.qa_max_context_chars)

        reference_alignment = similarity_engine.similarity(response, ref_context) if ref_context else 0.0
        nli = nli_scores(ref_context, response, nli_pipeline) if ref_context else {
            "entailment": None,
            "contradiction": None,
            "neutral": None,
            "label": "",
        }

        entities = extract_entities(response, nlp)
        time_expressions = extract_time_expressions(response)
        timeline_signals = extract_timeline_signals(response)

        qa_rows.append(
            {
                "question_index": pair["index"],
                "question": pair["question"],
                "response": pair["response"],
                "prompt_response_alignment": prompt_alignment,
                "qa_answer": qa_main["answer"],
                "qa_answer_score": qa_main["score"],
                "qa_coverage_score": coverage_score,
                "qa_reference_answer": qa_ref["answer"],
                "qa_reference_score": qa_ref["score"],
                "qa_reference_alignment": reference_alignment,
                "rag_top_passages": top_passages,
                "nli_entailment_score": nli["entailment"],
                "nli_contradiction_score": nli["contradiction"],
                "nli_neutral_score": nli["neutral"],
                "nli_label": nli["label"],
                "entities": entities,
                "time_expressions": time_expressions,
                "timeline_signals": timeline_signals,
            }
        )

    responses = [row["response"] for row in qa_rows]
    keywords = extract_keywords(responses, top_n=5)
    labels, cluster_keywords = cluster_responses(responses)

    for idx, row in enumerate(qa_rows):
        row["keywords"] = keywords[idx] if idx < len(keywords) else []
        row["cluster_id"] = labels[idx] if idx < len(labels) else 0
        row["cluster_keywords"] = cluster_keywords.get(row["cluster_id"], [])

    summary_alignment = similarity_engine.similarity(
        clean_text(file_data["summary_text"]),
        clean_text(file_data["thread_text"]),
    ) if file_data["summary_text"] else 0.0

    outline_alignment = similarity_engine.similarity(
        clean_text(file_data["outline_text"]),
        clean_text(file_data["thread_text"]),
    ) if file_data["outline_text"] else 0.0

    file_summary = {
        "topic": topic,
        "title": file_data["title"],
        "source_url": file_data["source_url"],
        "question_count": len(qa_rows),
        "mean_prompt_alignment": mean([row["prompt_response_alignment"] for row in qa_rows]),
        "mean_qa_answer_score": mean([row["qa_answer_score"] for row in qa_rows]),
        "mean_qa_coverage_score": mean([row["qa_coverage_score"] for row in qa_rows]),
        "mean_nli_entailment": mean([row["nli_entailment_score"] for row in qa_rows]),
        "mean_nli_contradiction": mean([row["nli_contradiction_score"] for row in qa_rows]),
        "summary_alignment": summary_alignment,
        "outline_alignment": outline_alignment,
        "cluster_keywords": cluster_keywords,
    }

    return {
        "file_path": file_data["file_path"],
        "metadata": file_data["metadata"],
        "summary": file_summary,
        "rows": qa_rows,
    }


def mean(values: List[Optional[float]]) -> Optional[float]:
    valid = [v for v in values if isinstance(v, (int, float))]
    if not valid:
        return None
    return sum(valid) / float(len(valid))


def collect_input_files(paths: List[str]) -> List[str]:
    files = []
    for path in paths:
        if os.path.isdir(path):
            for root, _, filenames in os.walk(path):
                for filename in filenames:
                    if Path(filename).suffix.lower() in ALLOWED_SUFFIXES:
                        files.append(os.path.join(root, filename))
        elif os.path.isfile(path) and Path(path).suffix.lower() in ALLOWED_SUFFIXES:
            files.append(path)
    return sorted(set(files))


def build_other_responses(all_files: List[Dict[str, Any]], current_path: str) -> List[str]:
    responses = []
    for file_data in all_files:
        if file_data["file_path"] == current_path:
            continue
        for pair in file_data["pairs"][:QUESTION_COUNT]:
            responses.append(pair["response"])
    return responses


def export_per_file_json(file_report: Dict[str, Any], output_dir: str) -> str:
    base = os.path.splitext(os.path.basename(file_report["file_path"]))[0]
    output_path = os.path.join(output_dir, f"{base}__gc_ai.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(file_report, f, indent=2, ensure_ascii=False)
    return output_path


def export_per_file_csv(file_report: Dict[str, Any], output_dir: str) -> str:
    base = os.path.splitext(os.path.basename(file_report["file_path"]))[0]
    output_path = os.path.join(output_dir, f"{base}__gc_ai.csv")
    rows = file_report["rows"]
    fieldnames = [
        "question_index",
        "question",
        "response",
        "prompt_response_alignment",
        "qa_answer",
        "qa_answer_score",
        "qa_coverage_score",
        "qa_reference_answer",
        "qa_reference_score",
        "qa_reference_alignment",
        "nli_entailment_score",
        "nli_contradiction_score",
        "nli_neutral_score",
        "nli_label",
        "keywords",
        "cluster_id",
        "cluster_keywords",
        "entities",
        "time_expressions",
        "timeline_signals",
        "rag_top_passages",
    ]
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {
                    "question_index": row["question_index"],
                    "question": row["question"],
                    "response": row["response"],
                    "prompt_response_alignment": row["prompt_response_alignment"],
                    "qa_answer": row["qa_answer"],
                    "qa_answer_score": row["qa_answer_score"],
                    "qa_coverage_score": row["qa_coverage_score"],
                    "qa_reference_answer": row["qa_reference_answer"],
                    "qa_reference_score": row["qa_reference_score"],
                    "qa_reference_alignment": row["qa_reference_alignment"],
                    "nli_entailment_score": row["nli_entailment_score"],
                    "nli_contradiction_score": row["nli_contradiction_score"],
                    "nli_neutral_score": row["nli_neutral_score"],
                    "nli_label": row["nli_label"],
                    "keywords": format_list(row["keywords"]),
                    "cluster_id": row["cluster_id"],
                    "cluster_keywords": format_list(row["cluster_keywords"]),
                    "entities": format_list(row["entities"]),
                    "time_expressions": format_list(row["time_expressions"]),
                    "timeline_signals": format_list(row["timeline_signals"]),
                    "rag_top_passages": format_list(row["rag_top_passages"]),
                }
            )
    return output_path


def build_summary(file_reports: List[Dict[str, Any]]) -> Dict[str, Any]:
    summary_files = [
        {"file_path": report["file_path"], "summary": report["summary"]}
        for report in file_reports
    ]
    return {
        "run": {
            "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
            "model_paths": DEFAULT_MODELS,
            "files_analyzed": len(file_reports),
        },
        "files": summary_files,
        "overall": {
            "file_count": len(file_reports),
            "mean_prompt_alignment": mean([f["summary"]["mean_prompt_alignment"] for f in file_reports]),
            "mean_qa_coverage_score": mean([f["summary"]["mean_qa_coverage_score"] for f in file_reports]),
            "mean_nli_entailment": mean([f["summary"]["mean_nli_entailment"] for f in file_reports]),
            "mean_nli_contradiction": mean([f["summary"]["mean_nli_contradiction"] for f in file_reports]),
        },
    }


def export_summary(
    summary: Dict[str, Any],
    output_dir: str,
    logger: RunLogger,
    kinds: Optional[set[str]] = None,
) -> Dict[str, str]:
    kinds = kinds or set()
    output_paths: Dict[str, str] = {}
    html: Optional[str] = None

    if "summary_json" in kinds:
        json_path = os.path.join(output_dir, "gc_ai_summary.json")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(summary, f, indent=2, ensure_ascii=False)
        output_paths["summary_json"] = json_path

    if "summary_csv" in kinds:
        csv_path = os.path.join(output_dir, "gc_ai_summary.csv")
        with open(csv_path, "w", encoding="utf-8", newline="") as f:
            fieldnames = [
                "file_path",
                "topic",
                "title",
                "question_count",
                "mean_prompt_alignment",
                "mean_qa_answer_score",
                "mean_qa_coverage_score",
                "mean_nli_entailment",
                "mean_nli_contradiction",
                "summary_alignment",
                "outline_alignment",
            ]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for file_summary in summary["files"]:
                writer.writerow(
                    {
                        "file_path": file_summary["file_path"],
                        "topic": file_summary["summary"].get("topic"),
                        "title": file_summary["summary"].get("title"),
                        "question_count": file_summary["summary"].get("question_count"),
                        "mean_prompt_alignment": file_summary["summary"].get("mean_prompt_alignment"),
                        "mean_qa_answer_score": file_summary["summary"].get("mean_qa_answer_score"),
                        "mean_qa_coverage_score": file_summary["summary"].get("mean_qa_coverage_score"),
                        "mean_nli_entailment": file_summary["summary"].get("mean_nli_entailment"),
                        "mean_nli_contradiction": file_summary["summary"].get("mean_nli_contradiction"),
                        "summary_alignment": file_summary["summary"].get("summary_alignment"),
                        "outline_alignment": file_summary["summary"].get("outline_alignment"),
                    }
                )
        output_paths["summary_csv"] = csv_path

    if "summary_html" in kinds or "summary_pdf" in kinds:
        html = render_html_summary(summary)
        if "summary_html" in kinds:
            html_path = os.path.join(output_dir, "gc_ai_summary.html")
            with open(html_path, "w", encoding="utf-8") as f:
                f.write(html)
            output_paths["summary_html"] = html_path

    if "summary_pdf" in kinds:
        if html is None:
            html = render_html_summary(summary)
        pdf_path = os.path.join(output_dir, "gc_ai_summary.pdf")
        pdf_written = export_pdf_summary(html, pdf_path, logger)
        if pdf_written:
            output_paths["summary_pdf"] = pdf_path
        else:
            output_paths["summary_pdf_error"] = "PDF export failed."

    return output_paths


def render_html_summary(summary: Dict[str, Any]) -> str:
    files_rows = ""
    for file_summary in summary["files"]:
        data = file_summary["summary"]
        files_rows += (
            "<tr>"
            f"<td>{html_escape(file_summary['file_path'])}</td>"
            f"<td>{html_escape(data.get('topic', ''))}</td>"
            f"<td>{html_escape(data.get('title', ''))}</td>"
            f"<td>{data.get('question_count')}</td>"
            f"<td>{format_float(data.get('mean_prompt_alignment'))}</td>"
            f"<td>{format_float(data.get('mean_qa_coverage_score'))}</td>"
            f"<td>{format_float(data.get('mean_nli_entailment'))}</td>"
            f"<td>{format_float(data.get('summary_alignment'))}</td>"
            f"<td>{format_float(data.get('outline_alignment'))}</td>"
            "</tr>"
        )
    overall = summary["overall"]
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>GC AI Summary</title>
<style>
body {{ font-family: Arial, sans-serif; margin: 24px; color: #111; }}
h1 {{ font-size: 22px; margin-bottom: 4px; }}
table {{ border-collapse: collapse; width: 100%; margin-top: 12px; }}
th, td {{ border: 1px solid #ddd; padding: 6px 8px; font-size: 12px; }}
th {{ background: #f2f2f2; text-align: left; }}
.meta {{ margin-top: 6px; font-size: 12px; color: #444; }}
</style>
</head>
<body>
<h1>GC AI Summary</h1>
<div class="meta">Generated: {html_escape(summary['run']['generated_at'])}</div>
<div class="meta">Files analyzed: {overall['file_count']}</div>
<div class="meta">Mean prompt alignment: {format_float(overall.get('mean_prompt_alignment'))}</div>
<div class="meta">Mean QA coverage: {format_float(overall.get('mean_qa_coverage_score'))}</div>
<table>
<thead>
<tr>
<th>File</th>
<th>Topic</th>
<th>Title</th>
<th>Q Count</th>
<th>Prompt Align</th>
<th>QA Coverage</th>
<th>NLI Entail</th>
<th>Summary Align</th>
<th>Outline Align</th>
</tr>
</thead>
<tbody>
{files_rows}
</tbody>
</table>
</body>
</html>
"""
    return html


def export_pdf_summary(html: str, pdf_path: str, logger: RunLogger) -> bool:
    try:
        from reportlab.lib.pagesizes import letter
        from reportlab.pdfgen import canvas
    except Exception:
        logger.warn("ReportLab not available; PDF summary skipped.")
        return False
    try:
        c = canvas.Canvas(pdf_path, pagesize=letter)
        width, height = letter
        y = height - 50
        for line in strip_html(html).splitlines():
            if not line.strip():
                continue
            c.drawString(40, y, line[:140])
            y -= 14
            if y < 40:
                c.showPage()
                y = height - 50
        c.save()
        return True
    except Exception as exc:
        logger.warn(f"Failed to write PDF summary: {exc}")
        return False


def html_escape(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&#39;")
    )


def strip_html(html: str) -> str:
    return re.sub(r"<[^>]+>", "", html)


def format_float(value: Any) -> str:
    if value is None:
        return ""
    try:
        return f"{float(value):.3f}"
    except Exception:
        return ""


def _human_label(key: str) -> str:
    return {
        "summary_json": "Summary JSON",
        "summary_csv": "Summary CSV",
        "summary_html": "Summary HTML",
        "summary_pdf": "Summary PDF",
        "file_json": "Per-file JSON",
        "file_csv": "Per-file CSV",
        "qa_index": "QA Index",
        "run_log": "Run Log",
        "run_log_error": "Run Log Error",
        "summary_pdf_error": "PDF Error",
    }.get(key, key)


def _flatten_created(created: Dict[str, Any]) -> List[Tuple[str, str]]:
    rows: List[Tuple[str, str]] = []
    for key, value in created.items():
        if isinstance(value, dict):
            for _, path in value.items():
                rows.append((_human_label(key), str(path)))
        elif value:
            rows.append((_human_label(key), str(value)))
    return rows


def truncate_text(text: str, max_chars: int) -> str:
    if len(text) <= max_chars:
        return text
    return text[: max_chars - 3].rstrip() + "..."


def format_ai_report(report: Dict[str, Any]) -> str:
    summary = report["summary"]
    metadata = report.get("metadata", {})
    filename = Path(report["file_path"]).name
    lines = [
        f"File: {filename}",
        f"Path: {report['file_path']}",
        f"Topic: {summary.get('topic') or ''}",
        f"Title: {summary.get('title') or ''}",
        f"Source URL: {summary.get('source_url') or ''}",
        f"Questions analyzed: {summary.get('question_count', 0)}",
    ]

    if metadata:
        lines.append("Metadata:")
        if metadata.get("ai_generated_title"):
            lines.append(f"- AI-generated title: {metadata.get('ai_generated_title')}")
        if metadata.get("assistant"):
            lines.append(f"- Assistant: {metadata.get('assistant')}")
        if metadata.get("developer"):
            lines.append(f"- Developer: {metadata.get('developer')}")
        if metadata.get("user"):
            lines.append(f"- User: {metadata.get('user')}")
        if metadata.get("timestamp"):
            lines.append(f"- Timestamp: {metadata.get('timestamp')}")

    lines.append("")
    lines.append("Summary metrics:")
    lines.append(f"- Mean prompt alignment: {format_float(summary.get('mean_prompt_alignment'))}")
    lines.append(f"- Mean QA answer score: {format_float(summary.get('mean_qa_answer_score'))}")
    lines.append(f"- Mean QA coverage score: {format_float(summary.get('mean_qa_coverage_score'))}")
    lines.append(f"- Mean NLI entailment: {format_float(summary.get('mean_nli_entailment'))}")
    lines.append(f"- Mean NLI contradiction: {format_float(summary.get('mean_nli_contradiction'))}")
    lines.append(f"- Summary alignment: {format_float(summary.get('summary_alignment'))}")
    lines.append(f"- Outline alignment: {format_float(summary.get('outline_alignment'))}")

    cluster_keywords = summary.get("cluster_keywords", {})
    if cluster_keywords:
        lines.append("")
        lines.append("Cluster keywords:")
        for cluster_id in sorted(cluster_keywords.keys(), key=lambda x: int(x)):
            keywords = ", ".join(cluster_keywords.get(cluster_id, []))
            lines.append(f"- Cluster {cluster_id}: {keywords}")

    lines.append("")
    lines.append("Per-question highlights:")
    for row in report["rows"]:
        question_text = truncate_text(clean_text(row["question"]), 120)
        lines.append(f"Q{row['question_index']}: {question_text}")
        lines.append(
            "  "
            + f"Prompt align: {format_float(row['prompt_response_alignment'])} | "
            + f"QA coverage: {format_float(row['qa_coverage_score'])} | "
            + f"NLI: {row.get('nli_label') or '-'}"
        )
        qa_answer = row.get("qa_answer") or ""
        if qa_answer:
            lines.append(
                "  "
                + f"QA answer: {truncate_text(qa_answer, 160)} "
                + f"(score: {format_float(row.get('qa_answer_score'))})"
            )
        keywords = ", ".join(row.get("keywords", [])[:6])
        if keywords:
            lines.append(f"  Keywords: {keywords}")
        entities = [ent.get("text") for ent in row.get("entities", [])][:6]
        if entities:
            lines.append(f"  Entities: {', '.join(entities)}")
        time_expr = row.get("time_expressions", [])[:6]
        if time_expr:
            lines.append(f"  Time expressions: {', '.join(time_expr)}")
        passages = row.get("rag_top_passages", [])
        if passages:
            top = passages[0]
            snippet = truncate_text(clean_text(top.get("text", "")), 180)
            lines.append(
                "  "
                + f"Top passage ({top.get('source')}, score {format_float(top.get('score'))}): "
                + snippet
            )
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def format_insights_summary(report: Dict[str, Any]) -> str:
    summary = report["summary"]
    rows = report["rows"]
    entity_total = sum(len(row.get("entities", [])) for row in rows)
    time_total = sum(len(row.get("time_expressions", [])) for row in rows)
    rag_total = sum(len(row.get("rag_top_passages", [])) for row in rows)
    lines = [
        f"- Questions analyzed: {summary.get('question_count', 0)}",
        f"- Mean prompt alignment: {format_float(summary.get('mean_prompt_alignment'))}",
        f"- Mean QA answer score: {format_float(summary.get('mean_qa_answer_score'))}",
        f"- Mean QA coverage score: {format_float(summary.get('mean_qa_coverage_score'))}",
        f"- Mean NLI entailment: {format_float(summary.get('mean_nli_entailment'))}",
        f"- Mean NLI contradiction: {format_float(summary.get('mean_nli_contradiction'))}",
        f"- Summary alignment: {format_float(summary.get('summary_alignment'))}",
        f"- Outline alignment: {format_float(summary.get('outline_alignment'))}",
        f"- Entities extracted: {entity_total}",
        f"- Time expressions extracted: {time_total}",
        f"- RAG passages retrieved: {rag_total}",
    ]
    return "\n".join(lines)


def write_per_file_json(reports: List[Dict[str, Any]], out_dir: str) -> Dict[str, str]:
    created: Dict[str, str] = {}
    for report in reports:
        created[report["file_path"]] = export_per_file_json(report, out_dir)
    return created


def write_per_file_csv(reports: List[Dict[str, Any]], out_dir: str) -> Dict[str, str]:
    created: Dict[str, str] = {}
    for report in reports:
        created[report["file_path"]] = export_per_file_csv(report, out_dir)
    return created


def export_selected_artifacts(
    reports: List[Dict[str, Any]],
    out_dir: str,
    kinds: set[str],
    logger: RunLogger,
    similarity_engine: SimilarityEngine,
    include_qa_index: bool,
) -> Dict[str, Any]:
    created: Dict[str, Any] = {}
    summary = build_summary(reports)
    summary_kinds = {k for k in kinds if k.startswith("summary_")}
    if summary_kinds:
        created.update(export_summary(summary, out_dir, logger, summary_kinds))
    if "file_json" in kinds:
        created["file_json"] = write_per_file_json(reports, out_dir)
    if "file_csv" in kinds:
        created["file_csv"] = write_per_file_csv(reports, out_dir)
    if include_qa_index:
        qa_path = build_qa_index(reports, similarity_engine, out_dir, logger)
        if qa_path:
            created["qa_index"] = qa_path
    return created


def build_qa_index(
    file_reports: List[Dict[str, Any]],
    similarity_engine: SimilarityEngine,
    output_dir: str,
    logger: RunLogger,
) -> Optional[str]:
    if not similarity_engine.embedder:
        logger.warn("Embedding model unavailable; qa_index.json skipped.")
        return None
    entries = []
    for file_report in file_reports:
        for row in file_report["rows"]:
            entries.append(
                {
                    "file_path": file_report["file_path"],
                    "question_index": row["question_index"],
                    "question": row["question"],
                    "answer": row["qa_answer"],
                }
            )
    questions = [entry["question"] for entry in entries]
    answers = [entry["answer"] for entry in entries]
    question_vecs = similarity_engine.embed(questions) if questions else None
    answer_vecs = similarity_engine.embed(answers) if answers else None
    if question_vecs is None or answer_vecs is None:
        logger.warn("Embedding failed; qa_index.json skipped.")
        return None
    for idx, entry in enumerate(entries):
        entry["question_embedding"] = question_vecs[idx].tolist() if hasattr(question_vecs[idx], "tolist") else list(question_vecs[idx])
        entry["answer_embedding"] = answer_vecs[idx].tolist() if hasattr(answer_vecs[idx], "tolist") else list(answer_vecs[idx])
    output_path = os.path.join(output_dir, "qa_index.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(entries, f, indent=2, ensure_ascii=False)
    return output_path


GCAIApp = None
if tk is not None and ttk is not None and scrolledtext is not None:

    class GCAIApp(tk.Tk):
        def __init__(self) -> None:
            super().__init__()
            self.title(f"{APP_NAME} v{APP_VERSION}")
            self.geometry("1200x760")
            self.minsize(980, 640)

            self.selected_paths: List[str] = []
            self.file_reports: List[Dict[str, Any]] = []
            self.report_by_file: Dict[str, str] = {}
            self.report_all_text = ""
            self.report_search_index: Optional[str] = None
            self.last_export_dir: Optional[str] = None

            self.config = AnalysisConfig()
            self.logger = RunLogger()
            self.models_dir = str(Path(__file__).resolve().parent / "models")
            safe_mkdir(self.models_dir)
            self.model_manager = ModelManager(self.models_dir, self.logger)
            self.similarity_engine = SimilarityEngine(None, self.logger)
            self.nlp = None

            self.include_run_log_var = tk.BooleanVar(value=True)
            self.include_qa_index_var = tk.BooleanVar(value=True)
            self.export_vars: Dict[str, tk.BooleanVar] = {
                "summary_json": tk.BooleanVar(value=True),
                "summary_csv": tk.BooleanVar(value=True),
                "summary_html": tk.BooleanVar(value=True),
                "summary_pdf": tk.BooleanVar(value=True),
                "file_json": tk.BooleanVar(value=True),
                "file_csv": tk.BooleanVar(value=True),
            }

            self._build_ui()

        def _build_ui(self) -> None:
            style = ttk.Style(self)
            style.configure("Primary.TButton", font=("TkDefaultFont", 10, "bold"))

            self.columnconfigure(0, weight=1)
            self.rowconfigure(1, weight=1)

            top = ttk.Frame(self, padding=10)
            top.grid(row=0, column=0, sticky="nsew")
            top.columnconfigure(1, weight=1)

            self.file_list_label_var = tk.StringVar(value="Selected files (0)")
            ttk.Label(top, textvariable=self.file_list_label_var, font=("TkDefaultFont", 10, "bold")).grid(
                row=0, column=0, sticky="w"
            )

            list_frame = ttk.Frame(top)
            list_frame.grid(row=1, column=0, columnspan=2, sticky="nsew", pady=(4, 4))
            list_frame.columnconfigure(0, weight=1)

            self.file_list = tk.Listbox(list_frame, height=3, selectmode=tk.EXTENDED)
            self.file_list.grid(row=0, column=0, sticky="nsew")
            list_scroll = ttk.Scrollbar(list_frame, orient="vertical", command=self.file_list.yview)
            list_scroll.grid(row=0, column=1, sticky="ns")
            self.file_list.configure(yscrollcommand=list_scroll.set)
            self.file_list.bind("<<ListboxSelect>>", self._on_file_list_select)

            path_frame = ttk.Frame(top)
            path_frame.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(0, 4))
            path_frame.columnconfigure(1, weight=1)
            ttk.Label(path_frame, text="Full path:").grid(row=0, column=0, sticky="w")
            self.selected_path_var = tk.StringVar(value="")
            self.selected_path_entry = ttk.Entry(path_frame, textvariable=self.selected_path_var, state="readonly")
            self.selected_path_entry.grid(row=0, column=1, sticky="ew", padx=(6, 0))

            btns = ttk.Frame(top)
            btns.grid(row=3, column=0, columnspan=2, sticky="w")
            ttk.Button(btns, text="Add files", command=self.add_files).grid(row=0, column=0, padx=(0, 6))
            ttk.Button(btns, text="Remove selected", command=self.remove_selected).grid(row=0, column=1, padx=(0, 6))
            ttk.Button(btns, text="Clear", command=self.clear_files).grid(row=0, column=2, padx=(0, 6))
            self.run_btn = ttk.Button(btns, text="Run", command=self.run_analysis, style="Primary.TButton")
            self.run_btn.grid(row=0, column=3)

            self.status_var = tk.StringVar(value="No files selected.")
            ttk.Label(top, textvariable=self.status_var, foreground="#64748b").grid(
                row=4, column=0, columnspan=2, sticky="w"
            )

            self.notebook = ttk.Notebook(self)
            self.notebook.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 10))

            self._build_overview_tab()
            self._build_report_tab()
            self._build_insights_tab()
            self._build_exports_tab()
            self._refresh_status()

        def _build_overview_tab(self) -> None:
            tab = ttk.Frame(self.notebook)
            self.notebook.add(tab, text="Overview")

            tab.columnconfigure(0, weight=1)
            tab.rowconfigure(0, weight=1)

            columns = ("file", "topic", "qcount", "prompt_align", "qa_cov", "nli_entail", "summary_align", "outline_align")
            self.overview = ttk.Treeview(tab, columns=columns, show="headings", height=8)
            for col, label, width, anchor, stretch in [
                ("file", "File", 320, "w", True),
                ("topic", "Topic", 220, "w", True),
                ("qcount", "Q Count", 70, "center", False),
                ("prompt_align", "Prompt Align", 110, "center", False),
                ("qa_cov", "QA Coverage", 110, "center", False),
                ("nli_entail", "NLI Entail", 100, "center", False),
                ("summary_align", "Summary Align", 110, "center", False),
                ("outline_align", "Outline Align", 110, "center", False),
            ]:
                self.overview.heading(col, text=label)
                self.overview.column(col, width=width, anchor=anchor, stretch=stretch)
            self.overview.grid(row=0, column=0, sticky="nsew")
            ov_scroll = ttk.Scrollbar(tab, orient="vertical", command=self.overview.yview)
            ov_scroll.grid(row=0, column=1, sticky="ns")
            self.overview.configure(yscrollcommand=ov_scroll.set)

            bottom = ttk.Frame(tab, padding=(0, 8, 0, 0))
            bottom.grid(row=1, column=0, columnspan=2, sticky="ew")
            bottom.columnconfigure(1, weight=1)
            self.summary_var = tk.StringVar(value="Analyzed: 0")
            ttk.Label(bottom, textvariable=self.summary_var).grid(row=0, column=0, sticky="w")
            self.progress = ttk.Progressbar(bottom, mode="determinate", length=260)
            self.progress.grid(row=0, column=1, sticky="e")

        def _build_report_tab(self) -> None:
            tab = ttk.Frame(self.notebook)
            self.notebook.add(tab, text="Report")
            tab.columnconfigure(0, weight=1)
            tab.rowconfigure(1, weight=1)

            top = ttk.Frame(tab, padding=(0, 6, 0, 6))
            top.grid(row=0, column=0, sticky="ew")
            top.columnconfigure(1, weight=1)

            ttk.Label(top, text="Report for:").grid(row=0, column=0, sticky="w")
            self.report_file_var = tk.StringVar(value="All files")
            self.report_combo = ttk.Combobox(top, textvariable=self.report_file_var, state="readonly")
            self.report_combo.grid(row=0, column=1, sticky="ew", padx=(6, 12))
            self.report_combo.bind("<<ComboboxSelected>>", self._on_report_select)

            ttk.Label(top, text="Find:").grid(row=0, column=2, sticky="e")
            self.report_search_var = tk.StringVar(value="")
            self.report_search_entry = ttk.Entry(top, textvariable=self.report_search_var, width=24)
            self.report_search_entry.grid(row=0, column=3, sticky="e", padx=(6, 6))
            self.report_search_entry.bind("<Return>", self._find_next_report)
            ttk.Button(top, text="Find next", command=self._find_next_report).grid(row=0, column=4, padx=(0, 6))
            ttk.Button(top, text="Clear", command=self._clear_report_search).grid(row=0, column=5)

            self.report_text = scrolledtext.ScrolledText(tab, wrap="word", state="disabled", font=("TkFixedFont", 11))
            self.report_text.grid(row=1, column=0, sticky="nsew")

        def _build_insights_tab(self) -> None:
            tab = ttk.Frame(self.notebook)
            self.notebook.add(tab, text="Insights")
            tab.columnconfigure(0, weight=1)
            tab.rowconfigure(2, weight=1)

            top = ttk.Frame(tab, padding=(0, 6, 0, 6))
            top.grid(row=0, column=0, sticky="ew")
            top.columnconfigure(1, weight=1)
            ttk.Label(top, text="File:").grid(row=0, column=0, sticky="w")
            self.insight_file_var = tk.StringVar(value="")
            self.insight_combo = ttk.Combobox(top, textvariable=self.insight_file_var, state="normal")
            self.insight_combo.grid(row=0, column=1, sticky="ew")
            self.insight_combo.bind("<<ComboboxSelected>>", self._on_insight_select)
            self.insight_combo.bind("<KeyRelease>", self._on_insight_typed)
            self.insight_all_names: List[str] = []

            summary = ttk.LabelFrame(tab, text="Top metrics", padding=6)
            summary.grid(row=1, column=0, sticky="ew", padx=6, pady=(0, 6))
            summary.columnconfigure(0, weight=1)
            self.insight_summary_text = tk.Text(summary, height=8, wrap="word", state="disabled", font=("TkFixedFont", 10))
            self.insight_summary_text.grid(row=0, column=0, sticky="ew")

            self.insight_text = scrolledtext.ScrolledText(tab, wrap="word", state="disabled", font=("TkFixedFont", 11))
            self.insight_text.grid(row=2, column=0, sticky="nsew")

        def _build_exports_tab(self) -> None:
            tab = ttk.Frame(self.notebook)
            self.notebook.add(tab, text="Exports")
            tab.columnconfigure(0, weight=1)
            tab.rowconfigure(3, weight=1)

            opts_row = ttk.Frame(tab)
            opts_row.grid(row=0, column=0, sticky="ew", padx=6, pady=(6, 4))
            opts_row.columnconfigure(0, weight=1)
            opts_row.columnconfigure(1, weight=1)

            summary_opts = ttk.LabelFrame(opts_row, text="Summary exports", padding=10)
            summary_opts.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
            for i, (key, label) in enumerate([
                ("summary_json", "Summary JSON"),
                ("summary_csv", "Summary CSV"),
                ("summary_html", "Summary HTML"),
                ("summary_pdf", "Summary PDF"),
            ]):
                ttk.Checkbutton(summary_opts, text=label, variable=self.export_vars[key]).grid(
                    row=i, column=0, sticky="w", padx=6, pady=2
                )

            file_opts = ttk.LabelFrame(opts_row, text="Per-file exports", padding=10)
            file_opts.grid(row=0, column=1, sticky="nsew", padx=(6, 0))
            for i, (key, label) in enumerate([
                ("file_json", "Per-file JSON"),
                ("file_csv", "Per-file CSV"),
            ]):
                ttk.Checkbutton(file_opts, text=label, variable=self.export_vars[key]).grid(
                    row=i, column=0, sticky="w", padx=6, pady=2
                )

            misc_opts = ttk.LabelFrame(tab, text="Other options", padding=10)
            misc_opts.grid(row=1, column=0, sticky="ew", padx=6, pady=(0, 4))
            ttk.Checkbutton(misc_opts, text="Include run log", variable=self.include_run_log_var).grid(
                row=0, column=0, sticky="w", padx=6, pady=2
            )
            ttk.Checkbutton(misc_opts, text="Export qa_index.json", variable=self.include_qa_index_var).grid(
                row=1, column=0, sticky="w", padx=6, pady=2
            )

            self.export_btn = ttk.Button(tab, text="Export now", command=self.export_now, state="disabled")
            self.export_btn.grid(row=2, column=0, sticky="w", padx=6, pady=(2, 6))

            self.export_text = scrolledtext.ScrolledText(tab, wrap="word", height=12, state="disabled")
            self.export_text.grid(row=3, column=0, sticky="nsew", padx=6, pady=(4, 6))

        def add_files(self) -> None:
            paths = pick_files_native(self)
            if not paths:
                return
            good, bad = normalize_paths(paths)
            if bad and messagebox:
                messagebox.showwarning("Invalid files", f"Ignored invalid paths: {len(bad)}")
            dupes: List[str] = []
            existing_names = {Path(p).name for p in self.selected_paths}
            for path in good:
                name = Path(path).name
                if name in existing_names:
                    dupes.append(path)
                    continue
                existing_names.add(name)
                if path not in self.selected_paths:
                    self.selected_paths.append(path)
                    self.file_list.insert(tk.END, display_name_for_path(path))
            if dupes and messagebox:
                messagebox.showwarning("Duplicate filenames", f"Ignored duplicate filenames: {len(dupes)}")
            self._refresh_status()

        def remove_selected(self) -> None:
            sel = list(self.file_list.curselection())
            if not sel:
                return
            for idx in reversed(sel):
                if idx < len(self.selected_paths):
                    self.selected_paths.pop(idx)
                self.file_list.delete(idx)
            self._refresh_status()

        def clear_files(self) -> None:
            self.selected_paths = []
            self.file_list.delete(0, tk.END)
            self._refresh_status()

        def _on_file_list_select(self, _event: Any) -> None:
            sel = list(self.file_list.curselection())
            if not sel:
                self.selected_path_var.set("")
                return
            idx = sel[0]
            if idx < len(self.selected_paths):
                self.selected_path_var.set(self.selected_paths[idx])

        def _refresh_status(self) -> None:
            count = len(self.selected_paths)
            self.file_list_label_var.set(f"Selected files ({count})")
            if count:
                self.status_var.set(f"{count} file(s) selected.")
                self.run_btn.config(state="normal")
            else:
                self.status_var.set("No files selected.")
                self.run_btn.config(state="disabled")
                self.selected_path_var.set("")

        def run_analysis(self) -> None:
            if not self.selected_paths:
                return
            self.run_btn.config(state="disabled")
            self.export_btn.config(state="disabled")
            self.overview.delete(*self.overview.get_children())
            self._set_report_text("")
            self._set_insight_text("")
            self._set_insight_summary_text("")
            self.export_text.config(state="normal")
            self.export_text.delete("1.0", tk.END)
            self.export_text.config(state="disabled")
            self.report_by_file = {}
            self.report_all_text = ""
            self.report_file_var.set("All files")
            self.report_search_index = None

            total = len(self.selected_paths)
            self.progress.configure(maximum=total, value=0)
            self.summary_var.set(f"Analyzed: 0 / {total}")
            self.file_reports = []

            self.logger = RunLogger()
            self.model_manager = ModelManager(self.models_dir, self.logger)
            self.logger.info(f"Model cache directory: {self.models_dir}")
            embedder = self.model_manager.load_embeddings()
            self.similarity_engine = SimilarityEngine(embedder, self.logger)
            self.nlp = load_spacy_model(self.logger)

            guidelines_path = find_guidelines_path(str(Path.cwd()))
            guidelines_text = ""
            if guidelines_path:
                try:
                    with open(guidelines_path, "r", encoding="utf-8") as f:
                        guidelines_text = f.read()
                    self.logger.info(f"Guidelines loaded from {guidelines_path}")
                except Exception as exc:
                    self.logger.warn(f"Failed to load guidelines: {exc}")
            else:
                self.logger.warn("Guidelines not found; reference retrieval limited.")

            parsed_files: List[Dict[str, Any]] = []
            for path in self.selected_paths:
                try:
                    with open(path, "r", encoding="utf-8") as f:
                        parsed_files.append(parse_gc_markdown(f.read(), path, self.logger))
                except Exception as exc:
                    self.logger.error(f"Failed to read {path}: {exc}")

            if not parsed_files:
                self.status_var.set("No valid files loaded.")
                if messagebox:
                    messagebox.showwarning("No files", "No readable markdown files were loaded.")
                self.run_btn.config(state="normal")
                return

            errors: List[str] = []
            for idx, file_data in enumerate(parsed_files, 1):
                filename = Path(file_data["file_path"]).name
                self.status_var.set(f"Running: {filename}")
                self.update_idletasks()

                other_responses = build_other_responses(parsed_files, file_data["file_path"])
                try:
                    report = analyze_file(
                        file_data,
                        guidelines_text,
                        other_responses,
                        self.model_manager,
                        self.similarity_engine,
                        self.config,
                        self.nlp,
                        self.logger,
                    )
                    self.file_reports.append(report)
                    self._insert_overview_row(report)

                    file_text = format_ai_report(report)
                    self.report_by_file[filename] = file_text
                    separator = "\n" + ("-" * 80) + "\n"
                    self.report_all_text += file_text + separator
                    if self.report_file_var.get() == "All files":
                        self._append_report_text(file_text + separator)
                except Exception as exc:
                    error_msg = f"{filename}: {exc}"
                    errors.append(error_msg)
                    self.logger.error(f"Analysis failed for {filename}: {exc}")

                self.progress.configure(value=idx)
                self.summary_var.set(f"Analyzed: {idx} / {total}")
                self.update_idletasks()

            self.status_var.set("Run complete.")
            self._populate_insights()
            self._populate_report_selector()
            self.export_btn.config(state="normal")
            if self.selected_paths:
                self.run_btn.config(state="normal")
            if errors and messagebox:
                messagebox.showwarning(
                    "Analysis issues",
                    "Some files failed to analyze:\n" + "\n".join(errors[:5]),
                )

        def _insert_overview_row(self, report: Dict[str, Any]) -> None:
            summary = report["summary"]
            filename = Path(report["file_path"]).name
            self.overview.insert(
                "",
                tk.END,
                values=(
                    filename,
                    summary.get("topic", ""),
                    summary.get("question_count", 0),
                    format_float(summary.get("mean_prompt_alignment")),
                    format_float(summary.get("mean_qa_coverage_score")),
                    format_float(summary.get("mean_nli_entailment")),
                    format_float(summary.get("summary_alignment")),
                    format_float(summary.get("outline_alignment")),
                ),
            )

        def _set_report_text(self, text: str) -> None:
            self.report_text.config(state="normal")
            self.report_text.delete("1.0", tk.END)
            if text:
                self.report_text.insert(tk.END, text)
            self.report_text.tag_remove("search_match", "1.0", tk.END)
            self.report_text.config(state="disabled")
            self.report_search_index = None

        def _append_report_text(self, text: str) -> None:
            self.report_text.config(state="normal")
            self.report_text.insert(tk.END, text)
            self.report_text.see(tk.END)
            self.report_text.config(state="disabled")

        def _populate_report_selector(self) -> None:
            names = ["All files"] + [Path(r["file_path"]).name for r in self.file_reports]
            self.report_combo["values"] = names
            current = self.report_file_var.get()
            if current not in names:
                self.report_file_var.set("All files")
                current = "All files"
            if current == "All files":
                self._set_report_text(self.report_all_text)
            else:
                self._set_report_text(self.report_by_file.get(current, ""))

        def _on_report_select(self, _event: Any) -> None:
            name = self.report_file_var.get()
            if name == "All files":
                self._set_report_text(self.report_all_text)
            else:
                self._set_report_text(self.report_by_file.get(name, ""))

        def _find_next_report(self, _event: Any = None) -> None:
            needle = self.report_search_var.get().strip()
            if not needle:
                return
            start = self.report_search_index or "1.0"
            pos = self.report_text.search(needle, start, stopindex=tk.END, nocase=True)
            if not pos:
                pos = self.report_text.search(needle, "1.0", stopindex=tk.END, nocase=True)
            if not pos:
                return
            end = f"{pos}+{len(needle)}c"
            self.report_text.config(state="normal")
            self.report_text.tag_remove("search_match", "1.0", tk.END)
            self.report_text.tag_add("search_match", pos, end)
            self.report_text.tag_config("search_match", background="#ffe58a")
            self.report_text.see(pos)
            self.report_text.config(state="disabled")
            self.report_search_index = end

        def _clear_report_search(self) -> None:
            self.report_search_var.set("")
            self.report_search_index = None
            self.report_text.config(state="normal")
            self.report_text.tag_remove("search_match", "1.0", tk.END)
            self.report_text.config(state="disabled")

        def _populate_insights(self) -> None:
            names = [Path(r["file_path"]).name for r in self.file_reports]
            self.insight_all_names = names
            self.insight_combo["values"] = names
            if names:
                self.insight_file_var.set(names[0])
                self._update_insights_text(self.file_reports[0])

        def _on_insight_select(self, _event: Any) -> None:
            name = self.insight_file_var.get()
            for report in self.file_reports:
                if Path(report["file_path"]).name == name:
                    self._update_insights_text(report)
                    break

        def _on_insight_typed(self, _event: Any) -> None:
            text = self.insight_file_var.get().strip().lower()
            if not text:
                self.insight_combo["values"] = self.insight_all_names
                return
            matches = [n for n in self.insight_all_names if text in n.lower()]
            self.insight_combo["values"] = matches
            if len(matches) == 1 and matches[0].lower() == text:
                self.insight_file_var.set(matches[0])
                self._on_insight_select(None)

        def _update_insights_text(self, report: Dict[str, Any]) -> None:
            summary_text = format_insights_summary(report)
            self._set_insight_summary_text(summary_text)
            payload = json.dumps(report, indent=2, ensure_ascii=False)
            self._set_insight_text(payload)

        def _set_insight_summary_text(self, text: str) -> None:
            self.insight_summary_text.config(state="normal")
            self.insight_summary_text.delete("1.0", tk.END)
            if text:
                self.insight_summary_text.insert(tk.END, text)
            self.insight_summary_text.config(state="disabled")

        def _set_insight_text(self, text: str) -> None:
            self.insight_text.config(state="normal")
            self.insight_text.delete("1.0", tk.END)
            if text:
                self.insight_text.insert(tk.END, text)
            self.insight_text.config(state="disabled")

        def export_now(self) -> None:
            if not self.file_reports:
                return
            kinds = {k for k, v in self.export_vars.items() if v.get()}
            include_qa_index = self.include_qa_index_var.get()
            include_run_log = self.include_run_log_var.get()
            if not kinds and not include_qa_index and not include_run_log:
                if messagebox:
                    messagebox.showwarning("No exports selected", "Select at least one export option.")
                return
            initial = self.last_export_dir
            folder = pick_folder_native(self, initialdir=initial)
            if not folder:
                return
            export_dir = folder
            self.last_export_dir = export_dir

            try:
                safe_mkdir(export_dir)
                created = export_selected_artifacts(
                    self.file_reports,
                    export_dir,
                    kinds,
                    self.logger,
                    self.similarity_engine,
                    include_qa_index,
                )
            except Exception as exc:
                if messagebox:
                    messagebox.showerror("Export failed", str(exc))
                return

            if include_run_log:
                try:
                    log_path = os.path.join(export_dir, "run_log.txt")
                    self.logger.write(log_path)
                    created["run_log"] = log_path
                except Exception as exc:
                    created["run_log_error"] = f"Run log export failed: {exc}"

            self.export_text.config(state="normal")
            self.export_text.delete("1.0", tk.END)
            self.export_text.insert(tk.END, "Export complete. Files written:\n")
            for label, path in _flatten_created(created):
                self.export_text.insert(tk.END, f"  - {label}: {path}\n")
            self.export_text.config(state="disabled")
            if messagebox:
                messagebox.showinfo("Export complete", "Export finished successfully.")


def run_headless() -> int:
    logger = RunLogger()
    print("Tkinter not available. Running in headless mode.")
    raw = input("Enter markdown files or folders (comma-separated): ").strip()
    if not raw:
        logger.error("No input paths provided.")
        return 1
    raw_paths = [p.strip() for p in raw.split(",") if p.strip()]
    input_files = collect_input_files(raw_paths)
    if not input_files:
        logger.error("No markdown files found in the provided paths.")
        return 1

    output_dir = input("Export folder (default: current directory): ").strip() or os.getcwd()
    safe_mkdir(output_dir)

    models_dir = str(Path(__file__).resolve().parent / "models")
    safe_mkdir(models_dir)
    model_manager = ModelManager(models_dir, logger)
    logger.info(f"Model cache directory: {models_dir}")
    embedder = model_manager.load_embeddings()
    similarity_engine = SimilarityEngine(embedder, logger)
    nlp = load_spacy_model(logger)
    config = AnalysisConfig()

    guidelines_path = find_guidelines_path(str(Path.cwd()))
    guidelines_text = ""
    if guidelines_path:
        try:
            with open(guidelines_path, "r", encoding="utf-8") as f:
                guidelines_text = f.read()
            logger.info(f"Guidelines loaded from {guidelines_path}")
        except Exception as exc:
            logger.warn(f"Failed to load guidelines: {exc}")
    else:
        logger.warn("Guidelines not found; reference retrieval limited.")

    parsed_files: List[Dict[str, Any]] = []
    for path in input_files:
        try:
            with open(path, "r", encoding="utf-8") as f:
                parsed_files.append(parse_gc_markdown(f.read(), path, logger))
        except Exception as exc:
            logger.error(f"Failed to read {path}: {exc}")

    file_reports = []
    for file_data in parsed_files:
        other_responses = build_other_responses(parsed_files, file_data["file_path"])
        report = analyze_file(
            file_data,
            guidelines_text,
            other_responses,
            model_manager,
            similarity_engine,
            config,
            nlp,
            logger,
        )
        file_reports.append(report)

    kinds = {"summary_json", "summary_csv", "summary_html", "summary_pdf", "file_json", "file_csv"}
    export_selected_artifacts(
        file_reports,
        output_dir,
        kinds,
        logger,
        similarity_engine,
        include_qa_index=True,
    )
    logger.write(os.path.join(output_dir, "run_log.txt"))
    logger.info(f"GC AI export complete: {output_dir}")
    return 0


def main() -> int:
    if GCAIApp is None:
        return run_headless()
    app = GCAIApp()
    app.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
