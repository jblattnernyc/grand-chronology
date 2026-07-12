# Grand Chronology Playwright Autorunner

## Historical Status

This implementation is preserved solely for historical reference under
`docs/GC HISTORICAL IMPLEMENTATIONS`. It is not the active `gpt-oss:20b`
Ollama Autorunner, should not be used for official Grand Chronology transcript
generation, and should not be pointed at `GC TEXT FILES`.

Archived Playwright browser-control implementation of the Grand Chronology
Autorunner. This version attempted to submit Grand Chronology prompts directly
through a Playwright-controlled ChatGPT browser session.

This implementation is retained for reference only. It is not the active
Autorunner path because ChatGPT human-verification and profile-state behavior
blocked reliable execution before Prompt #1 could be submitted.

## What it does
- Opens a new ChatGPT thread in a real browser session.
- Asks each GC prompt (Q1-34) with `x` replaced by your topic.
- Waits until the response is done before sending the next prompt.
- Leaves #35 (timestamp) for you to add manually.

## Requirements
- Python 3.10+
- Google Chrome installed (or use Chromium)
- Playwright Python package

## Install Playwright
```bash
python3 -m pip install playwright
```

If you want to use Playwright's bundled Chromium instead of installed Google
Chrome, also run:

```bash
python3 -m playwright install chromium
```

## Smoke Test
If ChatGPT shows a human-verification screen that does not complete inside the
automated browser, first prime the same persistent profile in a normal Chrome
window:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC PLAYWRIGHT AUTORUNNER/gc_playwright_autorunner.py" --manual-profile-setup
```

Complete ChatGPT login or verification manually, then close that Chrome window.
This setup mode does not submit prompts or automate ChatGPT.

Run a bounded one-prompt test before attempting a full session:

```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC PLAYWRIGHT AUTORUNNER/gc_playwright_autorunner.py" --topic "Big Bang" --limit 1
```

On the first run, complete ChatGPT login or human verification manually in the
browser window if prompted. The persistent profile should preserve the login
state for later runs.

## Full Run
```bash
python3 "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC PLAYWRIGHT AUTORUNNER/gc_playwright_autorunner.py" --topic "Big Bang" --auto-continue
```

## Common options
```bash
--start 10                 # Resume at question 10
--manual-profile-setup     # Open normal Chrome for manual login/verification only
--limit 1                  # Send only one prompt in this run
--stop-after 1             # Alias for --limit
--response-timeout 900     # Wait longer per response
--post-delay 2             # Extra pause after a response completes
--auto-continue            # Click "Continue generating" if it appears
--max-continues 5          # Maximum continue clicks per response
--channel chromium         # Use Chromium instead of Chrome
--headless                 # Headless mode (not recommended for login)
```

## Notes
- The script uses a persistent browser profile at `~/.gc_playwright_profile`
  so you only need to log in once.
- If ChatGPT changes its UI, the script may need selector updates.
- If a login or human-verification screen appears, the script will pause so you
  can complete it manually before continuing.
- When it finishes, add the #35 timestamp using your Chrome extension,
  then press Enter to close the browser.
