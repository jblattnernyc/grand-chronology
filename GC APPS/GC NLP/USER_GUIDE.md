# GC NLP User Guide

GC NLP is a standalone CLI tool for question answering over Grand Chronology transcripts. It reads selected current `.md` exports and legacy `.txt` exports, retrieves relevant passages, and returns grounded summaries with citations.

## Quick Start

1) Create and activate the environment:

```bash
mamba env create -f "GC APPS/GC NLP/environment.yml"
mamba activate gc-nlp
```

2) Run the tool (file picker opens, then interactive questions):

```bash
python3 "GC APPS/GC NLP/gc_nlp.py"
```

Examples assume commands are run from the Grand Chronology repository root. `GC GPT-5.6` is the current model-generation tree. The examples retain stable `GC GPT-5.5` template-conforming and `GC GPT-5.2` legacy clean-export sample paths.

## How It Works

- You select one or more GC transcript files.
- The tool recognizes legacy Markdown role headings, legacy `>> USER:` / `>> ASSISTANT:` text roles, and the verified Mark Zhao `6.8.1` timestamped `## Prompt:` / `## Response:` structure.
- Mark parsing requires one unambiguous header conversation URL and UUID, preserves legitimate response fragments with their prompt, excludes thoughts and closed inactive branches, and retains open active branches. Malformed, mixed, or ambiguous structures fail explicitly.
- It retains the user prompt and chronological exchange number associated with every assistant passage.
- It splits assistant responses into passages and ranks the combined prompt-response context by relevance.
- It generates a concise multi-sentence summary grounded in those passages.
- It prints citations with file name, section, and a snippet.
- If the evidence is below the retrieval backend's relevance threshold, it returns an explicit insufficient-evidence message instead of an off-topic answer.

Parsing does not rewrite the selected transcript; visible links, citations, Markdown, and Unicode remain available to retrieval. Parser acceptance does not prove official status, factual correctness, source fidelity, or archival authorization.

## Usage Patterns (No Flags)

### 1) Interactive mode with file picker

```bash
python3 "GC APPS/GC NLP/gc_nlp.py"
```

- A file picker opens.
- Choose one or more `.md`, `.markdown`, or `.txt` files.
- Ask multiple questions until you type `exit`.

### 2) Interactive mode with file paths

```bash
python3 "GC APPS/GC NLP/gc_nlp.py" \
  "GC TEXT FILES/GC GPT-5.2/GC COSMOLOGY/2026-1-1 2-54-25-Big_Bang_Explained.md" \
  "GC TEXT FILES/GC GPT-5.2/GC COSMOLOGY/2026-1-4 23-33-14-Grand_Unification_Epoch.md"
```

- Files are loaded directly.
- You can ask multiple questions.

### 3) Single question with file picker

```bash
python3 "GC APPS/GC NLP/gc_nlp.py" "When did the Big Bang occur?"
```

- A file picker opens.
- You select files.
- The tool answers once and exits.

### 4) Single question with file paths

```bash
python3 "GC APPS/GC NLP/gc_nlp.py" \
  "GC TEXT FILES/GC GPT-5.5/GC AI/2026-4-25 10-51-58-What_is_AI.md" \
  "What is AI?"
```

Legacy clean-export example:

```bash
python3 "GC APPS/GC NLP/gc_nlp.py" \
  "GC TEXT FILES/GC GPT-5.2/GC COSMOLOGY/2026-1-1 2-54-25-Big_Bang_Explained.md" \
  "What is the Big Bang?"
```

Legacy text-export example:

```bash
GC_NLP_MODEL_MODE=fallback python3 "GC APPS/GC NLP/gc_nlp.py" \
  "GC TEXT FILES/GC GPT-4/EARLY COSMIC CHATS/19-39-4-Gas_Giants_Formation__Early_Era.txt" \
  "Where did the Gas Giant Era occur?"
```

## JSON Output

If you need structured output, set an environment variable:

```bash
GC_NLP_OUTPUT=json python3 "GC APPS/GC NLP/gc_nlp.py" \
  "GC TEXT FILES/GC GPT-5.2/GC COSMOLOGY/2026-1-4 23-33-14-Grand_Unification_Epoch.md" \
  "When did the Grand Unification Epoch occur?"
```

The JSON includes the question, answer status, relevance details, and citation entries.

## Citations

Each answer includes citations formatted as:

- File name
- Section
- Line start (approximate)
- Chronological exchange number and associated user prompt
- Snippet

These are the exact passages used to build the summary. The source list includes every distinct passage used in an answer and is not truncated to five citations. When no passage meets the relevance threshold, the answer is `No sufficiently relevant evidence was found in the selected files.` and the source list is empty.

## Model Behavior

- The default `GC_NLP_MODEL_MODE=local` is local-only. It does not download a model or contact Hugging Face.
- The tool searches for the embedding model in `GC APPS/GC NLP/models/`.
- The tool prefers MPS on macOS, then CUDA, then CPU.
- If a complete local embedding model or its dependencies are unavailable, retrieval continues with TF-IDF and then token overlap as needed.

To authorize first-run acquisition of `sentence-transformers/all-MiniLM-L6-v2` from Hugging Face, run a normal query once with download mode while connected to the internet:

```bash
GC_NLP_MODEL_MODE=download python3 "GC APPS/GC NLP/gc_nlp.py" \
  "GC TEXT FILES/GC GPT-5.5/GC AI/2026-4-25 10-51-58-What_is_AI.md" \
  "What is AI?"
```

After the download completes, omit the environment variable or set `GC_NLP_MODEL_MODE=local` for local-only reuse. To bypass embedding loading and use lightweight local retrieval immediately, set `GC_NLP_MODEL_MODE=fallback`. The accepted values are `local`, `download`, and `fallback`; `offline` is an alias for `local`.

## Tips for Best Results

- Ask specific questions tied to the loaded files.
- Load only the files relevant to your question.
- If answers feel too broad, load fewer files or ask a narrower question.

## Troubleshooting

### File picker does not open
- Ensure the conda environment includes `tk` and `python.app` (already in `environment.yml`).
- Try launching from an interactive terminal rather than a remote shell.

### Model downloads are slow
- Downloads occur only when `GC_NLP_MODEL_MODE=download` is explicitly set.
- Once acquisition completes, the model is cached and can be reused in local-only mode.
- If acquisition fails or you are offline, the tool reports the fallback and continues with lightweight local retrieval.

### Answers are off-topic
- Reduce the number of files loaded.
- Ask a more specific question.
- An answer below the backend-specific confidence safeguard is withheld automatically. The reported confidence is a retrieval relevance signal, not a factual-accuracy score.

## Limitations

- The tool does not use external services or general knowledge.
- Answers are grounded only in the selected GC files.
- Relevance safeguards reduce unsupported retrieval, but they do not validate the historical or scientific accuracy of archived source content.

## Support

If you want changes to summary length, formatting, or citation behavior, share a sample question and output and I can tune the summarizer.
