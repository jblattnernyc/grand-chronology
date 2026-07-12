# AGENTS.md

## Project Identity

Project: Grand Chronology Ollama Autorunner
Former active location: `GC APPS/GC AUTORUNNER`
Preserved location:
`GC APPS/GC RUNNER/docs/GC AUTORUNNER/GC AUTORUNNER IMPLEMENTATIONS/GC GPT-OSS-20B OLLAMA AUTORUNNER`
Supported model: `gpt-oss:20b` only
Runtime: Ollama
Status: development ceased; preserved inactive experimental implementation

The Grand Chronology Ollama Autorunner was the active Autorunner direction for
local-model Grand Chronology sessions. Development has ceased after controlled
local `gpt-oss:20b` pilots showed unacceptable host-resource risk and serious
historical-content reliability concerns on the tested 16 GB Mac. The
implementation, documentation, and run-local records are preserved for
methodological and operational traceability, but this directory is no longer an
active development or live-pilot track.

This preserved folder is intentionally kept close to its former active
application layout. Future development may resume only after an explicit owner
decision to move the folder back under `GC APPS` and reopen the project under
updated governance and safety requirements.

This application is not the manual Grand Chronology Runner, not the archived
ChatGPT desktop automation Autorunner, not the archived Playwright Autorunner,
and not the archived hosted OpenAI API Autorunner.

Other Autorunner implementations are preserved beside this folder under:

```text
GC APPS/GC RUNNER/docs/GC AUTORUNNER/GC AUTORUNNER IMPLEMENTATIONS
```

## Authority Order

Agents and contributors working in this directory must follow these sources in
this order:

1. Repository-level canonical methodology:
   `GC_GUIDELINES.md`
2. Repository-level agent instructions:
   `AGENTS.md`
3. This directory-level `AGENTS.md`
4. This directory's `README.md`, `USER_GUIDE.md`, `SKILLS.md`, `PLANS.md`,
   and `CHANGELOG.md`

If any local Autorunner instruction conflicts with `GC_GUIDELINES.md`, the
canonical guidelines take precedence.

## Inactive Application Boundary

The preserved Autorunner is a local transcript-generation application whose
intended workflow was:

```text
canonical prompt generation
local Ollama chat call
assistant response capture
Markdown transcript construction
automatic final metadata prompt submission
staged transcript output
manual transcript review
manual archival approval
```

No further live Ollama generation, pilot expansion, feature development, or
production-session use should be performed from this directory unless the owner
explicitly reopens the project with a new risk posture, runtime strategy, or
hardware target. If reopened, the application must continue to treat
`gpt-oss:20b` as the sole supported local open-weight model served through
Ollama unless the governing documents are deliberately revised.

## Non-Negotiable Boundaries

The Grand Chronology Ollama Autorunner must not:

1. Modify, overwrite, rename, move, or delete existing archived transcripts under
   `GC TEXT FILES`.
2. Write generated sessions directly into official `GC TEXT FILES` topic
   folders. Final placement under `GC TEXT FILES` is a manual archival action
   outside the Autorunner.
3. Use Chrome, ChatGPT.app, Playwright, Selenium, browser debugging protocols,
   browser profiles, cookies, or ChatGPT web-session automation.
4. Use the hosted OpenAI API as a hidden fallback.
5. Require or store `OPENAI_API_KEY`, browser cookies, account credentials,
   OAuth material, API keys, tokens, or local authentication material.
6. Treat local model output as source-verified historical fact without review.
7. Fabricate citations, dates, source titles, archive metadata, or transcript
   metadata.
8. Alter the canonical Grand Chronology prompt sequence.
9. Reconstruct, invent, summarize, or silently omit Ollama thinking content.
   When the native local response exposes `message.thinking`, the active
   Autorunner policy is to preserve it as transcript `## Thoughts` content.
10. Present an experimental run as an official session before user review and
    archival approval.

## Transcript Policy

Generated transcript drafts must use standard Grand Chronology Markdown role
blocks:

```markdown
## USER

Prompt text

## Thoughts

Available Ollama thinking text, when returned by the local response.

## ASSISTANT

Assistant response
```

The intended official threshold is exactly 35 `USER` turns and exactly 35
`ASSISTANT` turns, with Prompt #35 containing the required metadata and terminal
timestamp line.
`## Thoughts` blocks, when available, are preserved between the corresponding
user prompt and assistant answer and do not change the required USER/ASSISTANT
counts. Ordinary thought preservation is transcript content and is not normally
listed in Prompt #35 metadata.

Draft output must be staged outside `GC TEXT FILES` until review is complete.
The active implementation uses a local staging path under:

```text
GC APPS/GC AUTORUNNER/outputs
```

No staged draft becomes an archived transcript merely because it was generated.
Archival status begins only after the user deliberately places a reviewed file
under `GC TEXT FILES`.

## Prompt #35 Policy

Prompt #35 is an archival metadata prompt. The Ollama Autorunner may construct a
candidate Prompt #35 block and should submit it automatically after prompts 1-34
complete. Human review remains required before a staged transcript is treated as
approved for archival placement.

For `gpt-oss:20b` sessions, Prompt #35 metadata must accurately identify the
local runtime. The identity block should use language consistent with:

```text
ASSISTANT: gpt-oss:20b via Ollama
DEVELOPER: OpenAI
MODEL: gpt-oss:20b
RUNTIME: Ollama
REASONING EFFORT: high
WEB ACCESS: None during local inference unless source material was separately supplied
```

Do not copy ChatGPT-specific settings into a local Ollama transcript unless they
are clearly marked as not applicable or historically relevant to the workflow.
Ordinary preservation of available `## Thoughts` blocks is not routine Prompt
#35 metadata; Prompt #35 should mention thought handling only when a run uses
external tools, redaction, omission, or another documented deviation from the
default capture policy.

## Context Policy

The preferred initial context policy is full-conversation context because it
most closely resembles a continuous Grand Chronology conversation. If full
conversation context becomes impractical on local hardware, a rolling-summary or
reduced-context mode may be added only when it is explicitly documented and
clearly labeled as methodologically different.

Official pilot sessions should avoid unmarked context reduction. If a transcript
uses a non-full-context policy, that fact should be visible in run metadata.

## Output And Review Policy

The Autorunner may generate draft files, logs, and validation reports inside its
own application directory. It must not place generated reports, cache files,
temporary files, or incomplete sessions inside official transcript folders.
The `export` command may write only to
`GC APPS/GC AUTORUNNER/outputs/archive_candidates` and must never write to
`GC TEXT FILES`. Final archive category selection and placement are manual
archival actions.

Before any generated transcript is treated as complete, the workflow should
require:

1. Complete 35-prompt transcript.
2. Prompt #35 identity metadata and timestamp fields.
3. Standard Grand Chronology Markdown role structure.
4. User review of content and metadata.
5. Manual archival placement, if approved.
6. SQLite index rebuild or metadata update only through the documented index
   workflow.

## Relationship To Archived Implementations

Archived Autorunner lineages are preserved for reference:

```text
GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC CHATGPT DESKTOP AUTORUNNER
GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC ASSISTED WORKFLOW AUTORUNNER
GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC AUTORUNNER API
GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC PLAYWRIGHT AUTORUNNER
```

Do not silently reactivate archived implementations. Concepts may be reused only
when they are appropriate for the local Ollama workflow and are documented in
the active application.

## Definition Of Done For The Pilot Application

The Ollama Autorunner should not be described as a working Grand Chronology
Autorunner until it can:

1. Generate canonical prompts without altering the fixed sequence.
2. Run prompts 1-34 through local Ollama.
3. Construct and submit Prompt #35 automatically after prompts 1-34 complete.
4. Produce a staged Markdown transcript with 35 user turns and 35 assistant
   turns.
5. Preserve accurate `gpt-oss:20b via Ollama` metadata.
6. Avoid direct writes to official archive folders.
7. Preserve all existing archived transcript files unchanged.

## Validation Expectations

Validation for source-maintenance changes should include:

```bash
python3 -m py_compile "GC APPS/GC AUTORUNNER/gc_ollama_autorunner.py"
python3 -m unittest discover "GC APPS/GC AUTORUNNER"
```
