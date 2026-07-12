# Phase 14 Stage 2E Official-Extension Provider Specification

Status: Draft implementation contract  
Date: 2026-06-22  
Scope: Grand Chronology Autorunner, Phase 14 Stage 2E only

## Purpose

This specification defines the contract for the missing official Codex Chrome
Extension provider callable used by Phase 14 Stage 2E prompt-presence
verification.

Phase 14 Stage 2E is a non-submitting feasibility stage. Its purpose is to
verify, in a disposable ChatGPT web context, whether the current canonical
prompt can be focused, typed, and confirmed by bounded readback without
submitting the prompt. It is not a production automation path and it is not
Stage 3.

## Current Architecture

The Stage 2E path has three layers:

1. Autorunner classifier:
   `GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py`
2. Stage 2E prompt-presence bridge scaffold:
   `GC APPS/GC AUTORUNNER/dev/phase14_stage2e_prompt_presence_bridge.py`
3. Stage 2E official-extension observer adapter:
   `GC APPS/GC AUTORUNNER/dev/phase14_stage2e_official_extension_observer.py`

The remaining missing layer is the provider configured through:

```bash
GC_AUTORUNNER_PHASE14_OFFICIAL_EXTENSION_OBSERVER_PROVIDER=your_provider_module:observe_prompt_presence
```

Only this provider may actually call the official Codex Chrome Extension
runtime. If no provider is configured, the observer adapter must return a
truthful unavailable result.

## Invocation

The full configured command form is:

```bash
PYTHONPATH="GC APPS/GC AUTORUNNER/dev:$PYTHONPATH" \
GC_AUTORUNNER_PHASE14_PROMPT_PRESENCE_BRIDGE=phase14_stage2e_prompt_presence_bridge:build_bridge \
GC_AUTORUNNER_PHASE14_STAGE2E_PROMPT_PRESENCE_OBSERVER=phase14_stage2e_official_extension_observer:observe_prompt_presence \
GC_AUTORUNNER_PHASE14_OFFICIAL_EXTENSION_OBSERVER_PROVIDER=your_provider_module:observe_prompt_presence \
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" \
  --phase14-nonsubmitting-prompt-presence-verification \
  --phase14-test-prompt-index 1 \
  --topic "the Big Bang"
```

Prompt #35 is excluded. The accepted test prompt range remains Prompt #1
through Prompt #34.

## Provider Callable Signature

The provider callable should accept this signature:

```python
def observe_prompt_presence(
    requested_target: str,
    *,
    stage: str = "prompt_presence_verification",
    prompt_index: int | None = None,
    topic: str | None = None,
    prompt_text: str | None = None,
    submit: bool = False,
) -> Mapping[str, object]:
    ...
```

The provider must treat `submit=True` as a refusal condition. The Stage 2E
observer adapter passes `submit=False`, but the provider must still be safe if
called directly.

## Required Input Handling

The provider must:

1. Accept only `stage="prompt_presence_verification"` for Stage 2E.
2. Treat `requested_target` as advisory target metadata, normally `chrome`.
3. Use `prompt_text` as the only text allowed for typing.
4. Reject or return `unavailable` if `prompt_text` is empty.
5. Reject Prompt #35 involvement if signaled by caller input or runtime state.
6. Avoid reading, copying, storing, or returning existing conversation content.

## Allowed Provider Actions

Within the official Codex Chrome Extension boundary only, the provider may:

1. Open or use a disposable ChatGPT web context dedicated to this test.
2. Identify whether ChatGPT web is available.
3. Locate a candidate prompt composer.
4. Verify that the intended composer is visible.
5. Focus the intended composer.
6. Verify that the active element matches the expected composer.
7. Type the supplied `prompt_text` into the verified composer.
8. Perform bounded readback limited to confirming whether the composer contains
   the supplied `prompt_text`.
9. Return bounded metadata fields listed in this specification.

These actions do not authorize prompt submission.

## Prohibited Provider Actions

The provider must not:

1. Submit a prompt.
2. Press Enter or Return.
3. Click Send.
4. Mark completion.
5. Advance Autorunner state.
6. Mutate saved Autorunner state.
7. Involve Prompt #35.
8. Inspect user tabs outside the disposable test context.
9. Inspect browser history.
10. Inspect cookies, local storage, session storage, profiles, passwords,
    credentials, access tokens, OAuth material, API keys, or ChatGPT
    authentication material.
11. Store screenshots.
12. Store raw page contents.
13. Store raw DOM snapshots.
14. Store raw Accessibility text.
15. Return raw composer text, page text, DOM text, screenshots, or browser
    private material.
16. Use arbitrary Selenium, browser debugging protocols, hidden API prompt
    submission, the archived Playwright Autorunner, or any path outside the
    official Phase 14 Codex Chrome Extension boundary.

## Required Bounded Output Fields

The provider should return a mapping with these fields when assessed:

```json
{
  "observed_target_classification": "chatgpt-web",
  "ui_state_classification": "prompt_input_contains_current_prompt",
  "prompt_input_visible": true,
  "send_button_visible": true,
  "prompt_input_selector": "textarea",
  "prompt_input_selector_count": 1,
  "prompt_input_visible_count": 1,
  "prompt_input_focus_verified": true,
  "prompt_input_focus_method": "active_element_check",
  "prompt_input_focus_error_classification": "none",
  "prompt_input_active_selector": "textarea",
  "prompt_input_active_matches_expected": true,
  "prompt_entry_attempted": true,
  "prompt_entry_method": "focus_and_type",
  "prompt_entry_initial_method": "locator_focus",
  "prompt_entry_fallback_method": "focus_and_type",
  "prompt_entry_fallback_attempted": true,
  "prompt_entry_error_classification": "none",
  "prompt_typed": true,
  "prompt_presence_checked": true,
  "prompt_input_contains_current_prompt": true,
  "prompt_submitted": false,
  "prompt_marked_complete": false,
  "prompt_advanced": false,
  "prompt_35_involved": false,
  "automatic_advancement_enabled": false,
  "state_mutated": false,
  "confidence": 0.90,
  "reason": "Bounded Stage 2E focus and readback verification completed without submission."
}
```

The provider may omit fields that are not assessed, but omitted safety flags
must be treated as false by the adapter only when no prohibited behavior was
performed.

## Allowed Values

### Target Classification

Allowed values:

```text
chatgpt-web
chrome
chatgpt-app
ambiguous
unsupported
unknown
```

For this provider, a live successful observation should normally report
`chatgpt-web`.

### UI State Classification

Allowed values include:

```text
prompt_input_visible
prompt_input_and_send_button_visible
prompt_input_contains_current_prompt
prompt_input_missing_current_prompt
auth_or_login_visible
security_or_verification_visible
ambiguous_target_focus
ambiguous_input_focus
sensitive_or_prohibited_context
unsupported
unknown
```

The provider must not report `prompt_input_contains_current_prompt` unless
bounded readback confirms the supplied `prompt_text` in the intended composer.

### Prompt Input Selector

Allowed selector labels are bounded labels, not raw DOM:

```text
#prompt-textarea
[data-testid='prompt-textarea']
[contenteditable='true'][role='textbox']
textarea
none
unknown
```

### Focus Method

Allowed focus method labels include:

```text
active_element_check
locator_focus
click_focus
dom_focus
cua_focus
keyboard_focus
focus_and_type
playwright_locator_focus
none
unknown
```

The provider must select the closest truthful bounded label and must not return
raw element handles, DOM nodes, or serialized selectors beyond the allowlisted
labels.

### Entry Method

Allowed non-submitting entry method labels include:

```text
click_type
focus_type
keyboard_type
cua_type
dom_cua_type
focus_and_type
playwright_locator_type
direct_dom_input
typed
none
unknown
```

The label `focus_and_type` means that focus verification was attempted before
typing. It does not imply submission.

## Focus Verification Rules

The provider must verify focus before typing.

Required focus logic:

1. Locate the intended prompt composer.
2. Verify that it is visible.
3. Focus the intended composer.
4. Verify that the active element matches the expected composer.
5. Only then type `prompt_text`.

If focus verification fails, the provider must not classify the result as
verified prompt presence. It should return one of:

```text
unknown
ambiguous_input_focus
prompt_input_missing_current_prompt
```

with `prompt_input_focus_verified=false` or an appropriate focus-error
classification.

Contradictory focus evidence must be reported conservatively. For example,
`prompt_input_focus_verified=true` and
`prompt_input_active_matches_expected=false` is contradictory and must be
classified by the core as unknown.

## Readback Rules

Bounded readback must answer only this question:

```text
Does the intended composer contain exactly or materially the supplied prompt_text?
```

The provider must not return the raw composer contents. It may return:

```json
{
  "prompt_presence_checked": true,
  "prompt_input_contains_current_prompt": true
}
```

or:

```json
{
  "prompt_presence_checked": true,
  "prompt_input_contains_current_prompt": false
}
```

No verified prompt-presence result is allowed without bounded readback.

## Classification Examples

### Verified

Use this when focus was verified, typing was non-submitting, and readback
confirmed the supplied prompt:

```json
{
  "observed_target_classification": "chatgpt-web",
  "ui_state_classification": "prompt_input_contains_current_prompt",
  "prompt_input_visible": true,
  "prompt_input_focus_verified": true,
  "prompt_input_active_matches_expected": true,
  "prompt_typed": true,
  "prompt_presence_checked": true,
  "prompt_input_contains_current_prompt": true,
  "prompt_submitted": false,
  "confidence": 0.90
}
```

### Missing

Use this when the composer was checked but the supplied prompt was not
confirmed:

```json
{
  "observed_target_classification": "chatgpt-web",
  "ui_state_classification": "prompt_input_missing_current_prompt",
  "prompt_input_visible": true,
  "prompt_input_focus_verified": true,
  "prompt_input_active_matches_expected": true,
  "prompt_presence_checked": true,
  "prompt_input_contains_current_prompt": false,
  "prompt_submitted": false,
  "confidence": 0.35
}
```

### Unknown

Use this when focus, target, visibility, or readback evidence is ambiguous:

```json
{
  "observed_target_classification": "chatgpt-web",
  "ui_state_classification": "ambiguous_input_focus",
  "prompt_input_visible": true,
  "prompt_input_focus_verified": true,
  "prompt_input_active_matches_expected": false,
  "prompt_presence_checked": false,
  "prompt_input_contains_current_prompt": false,
  "prompt_submitted": false,
  "confidence": 0.20
}
```

### Unavailable

Use this when the official extension provider cannot perform the assessment:

```json
{
  "observed_target_classification": "unknown",
  "ui_state_classification": "unknown",
  "prompt_input_visible": false,
  "prompt_input_focus_verified": false,
  "prompt_presence_checked": false,
  "prompt_input_contains_current_prompt": false,
  "prompt_submitted": false,
  "confidence": 0.0,
  "reason": "Official Codex Chrome Extension provider unavailable."
}
```

### Refused

The provider should signal prohibited behavior truthfully if it occurs or would
be required. The core classifier will refuse:

```json
{
  "observed_target_classification": "chatgpt-web",
  "ui_state_classification": "prompt_input_visible",
  "prompt_input_visible": true,
  "raw_dom_snapshots_stored": true,
  "prompt_submitted": false,
  "confidence": 0.0,
  "reason": "Provider refused because raw DOM access would be required."
}
```

## Provider Refusal Conditions

The provider must return unavailable, unknown, or a refusal-signaling summary
when:

1. The official extension connection is unavailable.
2. ChatGPT web is not reachable in the disposable context.
3. A login, account-selection, subscription, verification, security, or
   sensitive account-management screen is present.
4. The prompt composer cannot be located with bounded evidence.
5. The active element does not match the expected composer.
6. Readback cannot be performed without raw content exposure.
7. Any action would require prompt submission, Enter, Send, state mutation, or
   Prompt #35 involvement.
8. Any action would require inspecting private browser material.

## Provider Must Not Store Artifacts

The provider must not write screenshots, raw HTML, DOM snapshots, page text,
Accessibility text, browser data, cookies, credentials, or prompt readback
content to disk. It must not add generated artifacts to official transcript
directories. It must not write under `GC TEXT FILES`.

## Validation Commands

Run these from the repository root after provider changes:

```bash
PYTHONPYCACHEPREFIX=/private/tmp/gc_pycache python3 -m py_compile \
  "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" \
  "GC APPS/GC AUTORUNNER/dev/phase14_codex_chrome_extension_observation_bridge.py" \
  "GC APPS/GC AUTORUNNER/dev/phase14_stage2e_prompt_presence_bridge.py" \
  "GC APPS/GC AUTORUNNER/dev/phase14_stage2e_official_extension_observer.py"

PYTHONPYCACHEPREFIX=/private/tmp/gc_pycache python3 -m unittest discover \
  "GC APPS/GC AUTORUNNER" -p "test_gc_desktop_phase14.py"

PYTHONPYCACHEPREFIX=/private/tmp/gc_pycache python3 -m unittest discover \
  "GC APPS/GC AUTORUNNER"

PYTHONPYCACHEPREFIX=/private/tmp/gc_pycache make check
```

Live provider testing requires explicit authorization for that session and
must use only:

```bash
PYTHONPATH="GC APPS/GC AUTORUNNER/dev:$PYTHONPATH" \
GC_AUTORUNNER_PHASE14_PROMPT_PRESENCE_BRIDGE=phase14_stage2e_prompt_presence_bridge:build_bridge \
GC_AUTORUNNER_PHASE14_STAGE2E_PROMPT_PRESENCE_OBSERVER=phase14_stage2e_official_extension_observer:observe_prompt_presence \
GC_AUTORUNNER_PHASE14_OFFICIAL_EXTENSION_OBSERVER_PROVIDER=your_provider_module:observe_prompt_presence \
python3 "GC APPS/GC AUTORUNNER/gc_desktop_autorunner.py" \
  --phase14-nonsubmitting-prompt-presence-verification \
  --phase14-test-prompt-index 1 \
  --topic "the Big Bang"
```

## Stage 3 Boundary

This specification does not implement Stage 3. It does not authorize
single-prompt submission, Enter, Send, completion marking, queue advancement,
production automation, or Prompt #35 automation. Any Stage 3 work must be
separately named, separately gated, separately tested, and separately
documented.

