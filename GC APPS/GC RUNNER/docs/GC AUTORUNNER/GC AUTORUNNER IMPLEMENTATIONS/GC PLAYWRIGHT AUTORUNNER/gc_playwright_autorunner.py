#!/usr/bin/env python3
# gc_autorunner.py
# Grand Chronology Autorunner (Q1-34) using Playwright.

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import time
from pathlib import Path

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
    from playwright.sync_api import sync_playwright
except ImportError:  # pragma: no cover - dependency check happens in main()
    PlaywrightError = Exception
    PlaywrightTimeoutError = Exception
    sync_playwright = None

ASSISTANT_SELECTOR = "[data-message-author-role='assistant']"
TEXTBOX_NAME_RE = re.compile(r"(message|prompt|ask|chatgpt|send)", re.I)
STOP_GENERATING_RE = re.compile(
    r"(^stop$|stop generating|stop streaming|stop responding|cancel generation)",
    re.I,
)
CONTINUE_RE = re.compile(
    r"(continue|continue generating|continue response|keep going|resume)",
    re.I,
)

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


def open_manual_profile_setup(base_url: str, profile_dir: str) -> int:
    if sys.platform != "darwin":
        print("--manual-profile-setup currently supports macOS only.", file=sys.stderr)
        return 2

    Path(profile_dir).mkdir(parents=True, exist_ok=True)
    cmd = [
        "open",
        "-na",
        "Google Chrome",
        "--args",
        f"--user-data-dir={profile_dir}",
        base_url,
    ]
    print("Opening a normal Chrome window for manual profile setup.")
    print(f"Profile directory: {profile_dir}")
    print("Complete ChatGPT login or verification manually, then close that Chrome window.")
    subprocess.run(cmd, check=False)
    input("Press Enter after the manual Chrome window is closed...")
    return 0


def first_visible(locator, max_candidates: int = 8, require_enabled: bool = False):
    try:
        count = locator.count()
    except Exception:
        return None

    for idx in range(min(count, max_candidates)):
        candidate = locator.nth(idx)
        try:
            if not candidate.is_visible(timeout=250):
                continue
            if require_enabled and not candidate.is_enabled(timeout=250):
                continue
            return candidate
        except Exception:
            continue
    return None


def textbox_locators(page):
    selectors = [
        "[data-testid='composer-textarea']",
        "[data-testid='composer-text-input']",
        "#prompt-textarea",
        "textarea[placeholder*='Message']",
        "textarea[aria-label*='Message']",
        "[contenteditable='true'][role='textbox']",
        "div.ProseMirror[contenteditable='true']",
        "textarea",
        "[contenteditable='true']",
    ]
    for sel in selectors:
        yield page.locator(sel)
    yield page.get_by_role("textbox", name=TEXTBOX_NAME_RE)
    yield page.get_by_placeholder(TEXTBOX_NAME_RE)


def wait_for_textbox(page, timeout_s: float):
    deadline = time.time() + timeout_s
    while time.time() < deadline:
        for loc in textbox_locators(page):
            candidate = first_visible(loc, require_enabled=True)
            if candidate:
                return candidate
        time.sleep(0.2)
    return None


def has_login_cta(page) -> bool:
    login_re = re.compile(r"(log in|login|sign in|sign up)", re.I)
    for role in ("button", "link"):
        try:
            if first_visible(page.get_by_role(role, name=login_re)):
                return True
        except Exception:
            continue
    return False


def has_human_check(page) -> bool:
    checks = [
        r"verify you are human",
        r"checking if the site connection is secure",
        r"security check",
        r"complete.*verification",
    ]
    for pattern in checks:
        try:
            if first_visible(page.get_by_text(re.compile(pattern, re.I))):
                return True
        except Exception:
            continue
    return False


def ensure_ready(page, timeout_s: float) -> None:
    while True:
        if has_human_check(page):
            print("Human verification detected. Please complete it in the browser.")
            input("Press Enter once the verification is complete...")
            continue
        if has_login_cta(page):
            print("Please log in to ChatGPT (Plus if desired) and select your model.")
            input("Press Enter once you are logged in and ready...")
            continue
        box = wait_for_textbox(page, timeout_s)
        if box:
            return
        print("ChatGPT input box not found yet.")
        input("Press Enter once ChatGPT is ready...")


def open_new_chat(page, base_url: str) -> None:
    page.goto(base_url, wait_until="domcontentloaded")
    # Attempt to click "New chat" if available (non-fatal if it fails).
    for role in ("button", "link"):
        try:
            new_chat = first_visible(
                page.get_by_role(role, name=re.compile(r"new chat", re.I)),
                require_enabled=True,
            )
            if new_chat:
                new_chat.click(timeout=1500)
                break
        except (PlaywrightError, PlaywrightTimeoutError):
            pass


def send_prompt(page, prompt: str, timeout_s: float) -> None:
    box = wait_for_textbox(page, timeout_s)
    if not box:
        raise RuntimeError("Unable to find ChatGPT input box.")
    box.click()
    box.fill(prompt)
    box.press("Enter")


def assistant_count(page) -> int:
    return page.locator(ASSISTANT_SELECTOR).count()


def is_generating(page) -> bool:
    locators = [
        page.get_by_role("button", name=STOP_GENERATING_RE),
        page.locator("[data-testid='stop-button']"),
        page.locator("button[aria-label*='Stop']"),
        page.locator("button[title*='Stop']"),
    ]
    for loc in locators:
        if first_visible(loc):
            return True
    return False


def latest_assistant_text(page) -> str:
    loc = page.locator(ASSISTANT_SELECTOR)
    count = loc.count()
    if count == 0:
        return ""
    try:
        return loc.nth(count - 1).inner_text(timeout=1000).strip()
    except Exception:
        return ""


def wait_for_new_assistant(page, prev_assistant_count: int, timeout_s: float) -> None:
    deadline = time.time() + timeout_s
    while time.time() < deadline:
        if assistant_count(page) > prev_assistant_count:
            return
        time.sleep(0.25)
    raise RuntimeError("Timed out waiting for a new assistant message.")


def wait_for_response_stable(page, timeout_s: float, stable_s: float = 2.0) -> bool:
    deadline = time.time() + timeout_s
    last_text = None
    stable_since = None

    while time.time() < deadline:
        if is_generating(page):
            last_text = None
            stable_since = None
            time.sleep(0.5)
            continue

        text = latest_assistant_text(page)
        now = time.time()
        if text and text == last_text:
            if stable_since is None:
                stable_since = now
            if now - stable_since >= stable_s:
                return True
        else:
            last_text = text
            stable_since = now if text else None
        time.sleep(0.5)

    return False


def find_continue_button(page):
    locators = [
        page.get_by_role("button", name=CONTINUE_RE),
        page.locator("button[aria-label*='Continue']"),
        page.locator("button[title*='Continue']"),
        page.locator("button[data-testid*='continue']"),
    ]
    for loc in locators:
        candidate = first_visible(loc, require_enabled=True)
        if candidate:
            return candidate
    return None


def wait_until_response_done(
    page,
    prev_assistant_count: int,
    timeout_s: float,
    auto_continue: bool,
    max_continues: int,
) -> None:
    wait_for_new_assistant(page, prev_assistant_count, timeout_s)

    continue_count = 0
    while True:
        if not wait_for_response_stable(page, timeout_s):
            print("Warning: response did not reach a stable completed state before timeout.")
            return

        if not auto_continue:
            return

        cont_btn = find_continue_button(page)
        if not cont_btn:
            return

        if continue_count >= max_continues:
            print("Warning: continue button is still visible after max continues.")
            return

        continue_count += 1
        print(f"Continuing response ({continue_count}/{max_continues})...")
        try:
            cont_btn.click(timeout=3000)
        except (PlaywrightError, PlaywrightTimeoutError) as exc:
            print(f"Warning: unable to click continue button: {exc}")
            return
        time.sleep(0.5)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Grand Chronology Autorunner (Q1-34) using Playwright."
    )
    parser.add_argument("--topic", help="Topic to substitute for 'x'.")
    parser.add_argument(
        "--base-url",
        default="https://chatgpt.com/",
        help="ChatGPT base URL for a new thread.",
    )
    parser.add_argument(
        "--profile-dir",
        default="~/.gc_playwright_profile",
        help="Persistent browser profile directory.",
    )
    parser.add_argument(
        "--manual-profile-setup",
        action="store_true",
        help="Open ChatGPT in normal Chrome with the Autorunner profile and exit without automation.",
    )
    parser.add_argument(
        "--channel",
        default="chrome",
        help="Browser channel: chrome or chromium.",
    )
    parser.add_argument(
        "--start",
        type=int,
        default=1,
        help="1-based question index to start from (default: 1).",
    )
    parser.add_argument(
        "--limit",
        "--stop-after",
        dest="limit",
        type=int,
        default=None,
        help="Maximum number of prompts to send in this run.",
    )
    parser.add_argument(
        "--response-timeout",
        type=int,
        default=600,
        help="Seconds to wait for each response to finish.",
    )
    parser.add_argument(
        "--post-delay",
        type=float,
        default=1.0,
        help="Seconds to wait after each response completes.",
    )
    parser.add_argument(
        "--auto-continue",
        action="store_true",
        help="Click 'Continue generating' if it appears.",
    )
    parser.add_argument(
        "--max-continues",
        type=int,
        default=3,
        help="Maximum continue-button clicks per response when --auto-continue is enabled.",
    )
    parser.add_argument(
        "--headless",
        action="store_true",
        help="Run browser in headless mode (not recommended for login).",
    )
    args = parser.parse_args()

    profile_dir = str(Path(args.profile_dir).expanduser())
    if args.manual_profile_setup:
        return open_manual_profile_setup(args.base_url, profile_dir)

    if sync_playwright is None:
        print("Missing dependency: playwright", file=sys.stderr)
        print("Install with: python3 -m pip install playwright", file=sys.stderr)
        return 2
    if args.limit is not None and args.limit < 1:
        print("--limit must be 1 or greater.", file=sys.stderr)
        return 2
    if args.max_continues < 0:
        print("--max-continues must be 0 or greater.", file=sys.stderr)
        return 2

    topic = (args.topic or "").strip()
    if not topic:
        topic = input("Enter the topic for x: ").strip()
    if not topic:
        print("Topic is required.", file=sys.stderr)
        return 2

    start_index = max(1, min(len(GC_QUESTIONS_BASE), args.start))
    questions = build_questions(topic)

    print("Configuration:")
    print(f"  Topic: {topic}")
    print(f"  Base URL: {args.base_url}")
    print(f"  Browser channel: {args.channel}")
    print(f"  Profile directory: {profile_dir}")
    print(f"  Headless: {args.headless}")
    print(f"  Start index: {start_index}")
    print(f"  Limit: {args.limit if args.limit is not None else 'none'}")
    print(f"  Response timeout: {args.response_timeout}s")
    print(f"  Post delay: {args.post_delay}s")
    print(f"  Auto-continue: {args.auto_continue}")
    print(f"  Max continues: {args.max_continues}")

    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            profile_dir,
            headless=args.headless,
            channel=args.channel,
            args=["--start-maximized"],
            viewport=None,
        )
        context.set_default_timeout(30000)

        page = context.pages[0] if context.pages else context.new_page()
        open_new_chat(page, args.base_url)
        ensure_ready(page, timeout_s=60)

        print(f"Starting GC prompts for topic: {topic}")
        sent_count = 0
        stopped_by_limit = False
        for i, prompt in enumerate(questions, start=1):
            if i < start_index:
                continue
            ensure_ready(page, timeout_s=10)
            prev_count = assistant_count(page)
            print(f"Q{i}/34: {prompt}")
            send_prompt(page, prompt, timeout_s=30)
            wait_until_response_done(
                page,
                prev_count,
                timeout_s=args.response_timeout,
                auto_continue=args.auto_continue,
                max_continues=args.max_continues,
            )
            sent_count += 1
            time.sleep(args.post_delay)
            if args.limit is not None and sent_count >= args.limit:
                print(f"Limit reached after {sent_count} prompt(s).")
                stopped_by_limit = True
                break

        if stopped_by_limit:
            print("Bounded run complete. Resume with --start when ready.")
        else:
            print("All prompts sent. Add the #35 timestamp manually.")
        input("Press Enter to close the browser...")
        context.close()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
