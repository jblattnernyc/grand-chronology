# AGENTS.md

## Project Identity

Project: Grand Chronology Assisted Workflow Autorunner  
Location: `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER`  
Purpose: Preserve the previous reliable assisted-runner application for
official Grand Chronology sessions.

This archived implementation is not the active `GC AUTORUNNER` root. The
active root now contains the local `gpt-oss:20b` Ollama Autorunner. This
preserved implementation remains an assisted workflow tool for reducing
repetitive manual labor while preserving the user's normal, human-operated
Google Chrome ChatGPT session.

## Authority Order

Agents working in this directory must follow the sources below in this order:

1. Repository-level Grand Chronology methodology:
   `GC_GUIDELINES.md`
2. Repository-level agent instructions:
   `AGENTS.md`
3. Assisted Workflow Autorunner planning document:
   `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/PLANS.md`
4. Assisted Workflow Autorunner README:
   `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/README.md`
5. Existing production baseline:
   `GC APPS/GC RUNNER/gc_runner.py`

If any local instruction conflicts with `GC_GUIDELINES.md`, the canonical
guidelines take precedence.

## Preserved Implementation

The preserved implementation entry point is:

`GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py`

This archived Autorunner should be maintained as a reliable assisted-runner
around the established human-operated Chrome workflow.

The current production baseline is:

`GC APPS/GC RUNNER/gc_runner.py`

Agents should reuse or extract stable logic from `gc_runner.py` where
practical, especially canonical prompt generation, topic substitution, Prompt
#35 metadata support, state handling, and clipboard workflow behavior.

## Archived Implementations

The following implementations are archival references, not the active
implementation path:

1. Playwright browser-control Autorunner:
   `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC PLAYWRIGHT AUTORUNNER`
2. API-driven Autorunner:
   `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC AUTORUNNER API`

Agents must not delete archived implementations unless explicitly instructed.
Agents must not silently reactivate the Playwright or API implementation as the
top-level Autorunner.

## Non-Negotiable Boundaries

This preserved assisted-workflow Autorunner must not:

1. Automate ChatGPT login.
2. Attempt to solve or bypass human-verification challenges.
3. Control the ChatGPT DOM.
4. Submit prompts through browser automation.
5. Use Playwright, Selenium, browser debugging protocols, or similar browser
   control mechanisms in this preserved assisted implementation.
6. Replace the Grand Chronology verifier.
7. Silently modify official historical transcripts.
8. Store passwords, API keys, browser cookies, access tokens, or other
   credentials.

The reliable workflow is intentionally human-operated at the ChatGPT boundary.
The local application may prepare, copy, track, and validate workflow state,
but the user remains responsible for interacting with ChatGPT in Chrome.

## Canonical Protocol Requirements

The Autorunner must preserve the fixed Grand Chronology 35-prompt protocol.

Implementation must ensure:

1. Exactly 35 prompts are generated for an official session.
2. Prompts 1-34 match the canonical sequence after substituting the topic for
   `x`.
3. Prompt #35 is a metadata and timestamp block, not a topical question.
4. Prompt #35 includes required metadata fields.
5. Prompt #35 includes the required summary request phrase:
   `Could you please provide a summary of this conversation?`
6. Timestamp formatting includes human-readable UTC, RFC 2822, and ISO 8601
   UTC with zero-padded microseconds.

## Preserved User Workflow

The preserved assisted workflow supports this sequence:

1. User enters topic and session metadata.
2. Autorunner generates the canonical prompt sequence.
3. Autorunner displays the current prompt.
4. User copies the current prompt through the Autorunner.
5. User pastes and sends the prompt in normal Chrome ChatGPT.
6. User marks the prompt complete in the Autorunner.
7. Autorunner advances to the next prompt.
8. Autorunner prepares Prompt #35 metadata and timestamp support.
9. Autorunner presents a post-session archival checklist.

The application should make the manual step small, repeatable, and auditable.
It should not make the manual ChatGPT step invisible.

## Implementation Standards

Agents should implement conservatively and keep code easy to verify.

Preferred practices:

1. Extract shared protocol logic into a reusable module if doing so prevents
   drift from `gc_runner.py`.
2. Keep GUI code separate from protocol and state logic where practical.
3. Use deterministic formatting for prompts, timestamps, state, and checklist
   data.
4. Persist state in readable JSON.
5. Avoid storing sensitive data.
6. Keep backward compatibility with the canonical prompt sequence.
7. Prefer simple, testable functions for prompt generation and Prompt #35
   formatting.
8. Add tests when modifying canonical prompt behavior, timestamp generation,
   state persistence, or Prompt #35 construction.

Candidate shared module:

`GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner_core.py`

Potential contents:

1. Canonical prompt list.
2. Topic substitution.
3. Prompt sequence generation.
4. Prompt #35 metadata-block construction.
5. UTC timestamp formatting.
6. Session-state dataclasses.
7. Filename and checklist helpers.

## State Policy

The Autorunner should persist enough state to resume interrupted sessions.

Recommended state file:

`~/.grand_chronology_autorunner_state.json`

State may include:

1. Topic.
2. Conversation title.
3. AI-generated title.
4. Assistant, developer, and user metadata.
5. Settings and personalization metadata.
6. Prompt completion flags.
7. Current prompt index.
8. Include-numbering preference.
9. Session checklist state.

State must not include credentials, browser cookies, API keys, or authentication
tokens.

## Completion Checklist Requirements

After all prompts are marked complete, the Autorunner should present an
archival checklist aligned with the Grand Chronology workflow:

1. Prompt #35 completed in ChatGPT.
2. Assistant summary received.
3. Chat exported as Markdown.
4. Markdown file renamed with timestamp-leading filename.
5. Transcript moved to the correct topic directory under `GC TEXT FILES`.
6. Spreadsheet metadata updated.
7. Verifier run against the exported transcript.
8. Verifier result reviewed and any failures documented.

Checklist state should be advisory and explicit. It must not silently alter
official archival files.

## Validation Commands

At minimum, agents should run syntax checks after modifying Python files:

```bash
python3 -m py_compile "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner.py"
```

If shared modules or tests are added, validate them explicitly:

```bash
python3 -m py_compile "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER/gc_autorunner_core.py"
python3 -m unittest discover "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER"
```

If verifier integration is added later, test exported transcripts with:

```bash
python3 "GC APPS/GC VERIFIER/gc_verify_v2.py"
```

## Documentation Requirements

When changing implementation behavior, update relevant documentation:

1. `README.md` for user-facing behavior.
2. `PLANS.md` when implementation direction or phases change.
3. `CHANGELOG.md` for meaningful project changes.
4. Archived implementation README files only when archival references or paths
   change.

Documentation must clearly distinguish:

1. Active supervised desktop Autorunner root for Chrome ChatGPT web sessions
   or ChatGPT.app.
2. Preserved Assisted Workflow Autorunner archive.
3. Archived Playwright browser-control implementation.
4. Archived API-driven implementation.
5. Existing `gc_runner.py` manual Runner baseline.

## Change Control

Agents must preserve the project distinction between active and archived
implementations.

Before replacing, deleting, or substantially moving files, confirm that the
change is consistent with:

1. `PLANS.md`
2. The top-level Autorunner `README.md`
3. Repository-level Grand Chronology standards

Substantive changes should be documented in `CHANGELOG.md` with date,
rationale, and affected behavior.

## Definition of Done

A change to the new Grand Chronology Autorunner is complete only when:

1. It preserves the canonical 35-prompt protocol.
2. It preserves the human-operated Chrome workflow.
3. It does not reintroduce direct ChatGPT browser automation.
4. It keeps active and archived implementations clearly separated.
5. It updates documentation when behavior or file organization changes.
6. Relevant syntax checks or tests pass.
7. Any remaining limitations are documented clearly.
