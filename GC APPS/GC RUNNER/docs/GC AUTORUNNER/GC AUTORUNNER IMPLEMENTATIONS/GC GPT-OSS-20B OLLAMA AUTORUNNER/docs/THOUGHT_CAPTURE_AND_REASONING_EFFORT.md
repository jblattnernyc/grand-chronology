# Thought Capture And Reasoning Effort

This note documents the active Grand Chronology Ollama Autorunner policy for
local `gpt-oss:20b` sessions.

## Reasoning Effort

The Autorunner treats reasoning effort as a local model/run configuration. New
Ollama chat requests send the configured reasoning effort through the native
`/api/chat` top-level `think` field.

Supported values:

- `low`
- `medium`
- `high`

Default value:

- `high`

The active reasoning effort is recorded in `metadata.json`, `state.json`, and
new per-exchange state records. Prompt #35 includes `REASONING EFFORT` because
it is a run configuration that affects model behavior.

## Thought Capture

The Autorunner preserves available Ollama thinking content by default. When the
native Ollama response contains `message.thinking`, that text is stored in
operational state and written to the Markdown transcript as one or more
`## Thoughts` blocks.

Transcript order:

```markdown
## USER

Prompt text

## Thoughts

Available Ollama thinking text.

## ASSISTANT

Assistant response.
```

The Autorunner does not reconstruct, summarize, or invent thoughts. If Ollama
does not expose `message.thinking`, no `## Thoughts` block is created for that
exchange.

## Prompt #35 Boundary

Ordinary thought preservation is transcript content, not routine Prompt #35
metadata. Prompt #35 should mention thought handling only when a run uses an
unusual thought-handling path, such as external tools, redaction, omission, or
another documented deviation from default capture.

## Archive Boundary

Thought-bearing transcripts remain staged until user review and manual archival
placement. The Autorunner must not write directly to `GC TEXT FILES`.

## External Runtime References

- OpenAI gpt-oss local Ollama guide:
  `https://developers.openai.com/cookbook/articles/gpt-oss/run-locally-ollama`
- OpenAI Harmony response-format guide:
  `https://developers.openai.com/cookbook/articles/openai-harmony`
- Ollama API documentation:
  `https://github.com/ollama/ollama/blob/main/docs/api.md`
