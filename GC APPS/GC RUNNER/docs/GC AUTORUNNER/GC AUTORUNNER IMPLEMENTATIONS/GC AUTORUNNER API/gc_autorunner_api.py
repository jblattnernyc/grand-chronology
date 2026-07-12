#!/usr/bin/env python3
# gc_autorunner_api.py
# Grand Chronology Autorunner API (Q1-34) using OpenAI API.

from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import sys
import time
from pathlib import Path

try:
    from openai import OpenAI
except ImportError:  # pragma: no cover
    OpenAI = None

GC_QUESTIONS_BASE: list[str] = [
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
]


def replace_x_with_topic(s: str, topic: str) -> str:
    if not topic:
        return s
    return re.sub(r"\bx\b", lambda _m: topic, s)


def build_questions(topic: str) -> list[str]:
    return [replace_x_with_topic(q, topic) for q in GC_QUESTIONS_BASE]


def slugify(text: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9]+", "_", text.strip())
    cleaned = cleaned.strip("_")
    return cleaned or "topic"


def extract_output_text(response) -> str:
    if hasattr(response, "output_text") and response.output_text:
        return response.output_text

    chunks: list[str] = []
    output = getattr(response, "output", [])
    for item in output:
        if getattr(item, "type", None) != "message":
            continue
        for content in getattr(item, "content", []) or []:
            if getattr(content, "type", None) == "output_text":
                text = getattr(content, "text", "")
                if text:
                    chunks.append(text)
    return "\n".join(chunks).strip()


def call_model(client, model: str, messages: list[dict[str, str]], max_tokens: int, temperature: float | None, reasoning_effort: str | None):
    kwargs = {
        "model": model,
        "input": messages,
        "max_output_tokens": max_tokens,
    }
    if temperature is not None:
        kwargs["temperature"] = temperature
    if reasoning_effort:
        kwargs["reasoning"] = {"effort": reasoning_effort}
    return client.responses.create(**kwargs)


def ensure_openai() -> None:
    if OpenAI is None:
        print("Missing dependency: openai", file=sys.stderr)
        print("Install with: python -m pip install openai", file=sys.stderr)
        raise SystemExit(2)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Grand Chronology Autorunner API (Q1-34) using OpenAI API."
    )
    parser.add_argument("--topic", help="Topic to substitute for 'x'.")
    parser.add_argument(
        "--model",
        default="gpt-5.2",
        help="Model name (default: gpt-5.2).",
    )
    parser.add_argument(
        "--reasoning",
        default=None,
        help="Optional reasoning effort (e.g., low, medium, high).",
    )
    parser.add_argument(
        "--max-output-tokens",
        type=int,
        default=2000,
        help="Max output tokens per response.",
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=None,
        help="Sampling temperature (omit to use model default).",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=1.0,
        help="Seconds to wait between questions.",
    )
    parser.add_argument(
        "--start",
        type=int,
        default=1,
        help="1-based question index to start from (default: 1).",
    )
    parser.add_argument(
        "--out",
        default=None,
        help="Output markdown path. If omitted, a timestamped file is created.",
    )
    args = parser.parse_args()

    ensure_openai()

    topic = (args.topic or "").strip()
    if not topic:
        topic = input("Enter the topic for x: ").strip()
    if not topic:
        print("Topic is required.", file=sys.stderr)
        return 2

    start_index = max(1, min(len(GC_QUESTIONS_BASE), args.start))
    questions = build_questions(topic)

    out_path: Path
    if args.out:
        out_path = Path(args.out).expanduser()
    else:
        timestamp = dt.datetime.utcnow().strftime("%Y-%m-%d_%H-%M-%S")
        slug = slugify(topic)
        out_dir = Path(__file__).resolve().parent / "outputs"
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / f"{timestamp}_{slug}.md"

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("OPENAI_API_KEY is not set.", file=sys.stderr)
        return 2

    client = OpenAI(api_key=api_key)

    messages: list[dict[str, str]] = []

    with out_path.open("w", encoding="utf-8") as f:
        f.write(f"# {topic}\n\n")
        f.write(f"Model: {args.model}\n")
        f.write("Source: OpenAI API\n\n")

    print(f"Writing output to: {out_path}")
    print(f"Starting GC prompts for topic: {topic}")

    for i, prompt in enumerate(questions, start=1):
        if i < start_index:
            continue

        print(f"Q{i}/34: {prompt}")
        messages.append({"role": "user", "content": prompt})

        for attempt in range(1, 4):
            try:
                response = call_model(
                    client,
                    model=args.model,
                    messages=messages,
                    max_tokens=args.max_output_tokens,
                    temperature=args.temperature,
                    reasoning_effort=args.reasoning,
                )
                answer = extract_output_text(response).strip()
                if not answer:
                    answer = "[NO OUTPUT RECEIVED]"
                break
            except Exception as exc:  # pragma: no cover
                if attempt == 3:
                    raise
                wait_s = 2 ** attempt
                print(f"API error, retrying in {wait_s}s: {exc}")
                time.sleep(wait_s)
        else:
            answer = "[NO OUTPUT RECEIVED]"

        messages.append({"role": "assistant", "content": answer})

        with out_path.open("a", encoding="utf-8") as f:
            f.write("## USER\n")
            f.write(prompt + "\n\n")
            f.write("## ASSISTANT\n")
            f.write(answer + "\n\n")

        time.sleep(args.delay)

    print("All prompts sent. Add the #35 timestamp manually if desired.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
