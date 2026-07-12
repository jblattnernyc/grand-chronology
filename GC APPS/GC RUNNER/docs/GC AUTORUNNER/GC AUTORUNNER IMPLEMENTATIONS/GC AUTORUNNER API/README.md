# Grand Chronology Autorunner API

## Historical Status

This implementation is preserved solely for historical reference under
`docs/GC HISTORICAL IMPLEMENTATIONS`. It is not the active `gpt-oss:20b`
Ollama Autorunner, should not be used for official Grand Chronology transcript
generation, and should not be pointed at `GC TEXT FILES`.

Archived API-driven Grand Chronology prompt runner. Sends the fixed GC template
questions #1-34 (plain text) to the OpenAI API and writes a markdown
transcript. #35 (timestamp) is left for manual completion.

This implementation is retained for reference under the historical
implementation folder. It is not the active local Ollama Autorunner path.

## Requirements
- Python 3.10+
- OpenAI API key in `OPENAI_API_KEY`

## Install
```bash
python -m pip install openai
```

## Run
```bash
export OPENAI_API_KEY="YOUR_KEY"
python "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC AUTORUNNER API/gc_autorunner_api.py" --topic "the AI Revolution"
```

## Model selection
Default model is `gpt-5.2`. If your account exposes a thinking variant,
pass it explicitly:
```bash
python "GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC AUTORUNNER API/gc_autorunner_api.py" \
  --topic "the AI Revolution" \
  --model "gpt-5.2-thinking"
```

Optional reasoning effort (if supported by the model):
```bash
--reasoning high
```

## Output
- If `--out` is not provided, output is written to:
  `GC APPS/GC AUTORUNNER/docs/GC HISTORICAL IMPLEMENTATIONS/GC AUTORUNNER API/outputs/YYYY-MM-DD_HH-MM-SS_TOPIC.md`
- The file uses `## USER` and `## ASSISTANT` blocks for each question.

## Common options
```bash
--start 10                 # Resume at question 10
--delay 2                  # Wait 2 seconds between questions
--max-output-tokens 2500   # Max tokens per response
--temperature 0.3          # Sampling temperature
--out "/path/to/file.md"   # Custom output path
```

## Notes
- Costs are billed to your OpenAI API account.
- If a model rejects a parameter, rerun without it (e.g., omit --reasoning).
- When finished, add the #35 timestamp manually if desired.
