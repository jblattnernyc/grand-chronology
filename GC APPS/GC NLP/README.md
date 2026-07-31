# GC NLP

CLI-first retrieval and question-answering tool for Grand Chronology Markdown and legacy text transcripts.

## Read-Only Archive Policy

GC NLP treats transcript files under `GC TEXT FILES` as read-only source records. It may read, parse, retrieve from, cite, and summarize those files, but it must not modify, overwrite, rename, move, or delete them. Model caches and generated support files belong in application-controlled locations, not in official transcript folders.

## Install (Conda / Miniforge)

```bash
mamba env create -f "GC APPS/GC NLP/environment.yml"
mamba activate gc-nlp
```

## Install (pip)

```bash
pip install -r "GC APPS/GC NLP/requirements.txt"
```

## Local Makefile Workflow

From this folder:

```bash
make help
make env-check
make test
make check
make run
make clean-preview
```

`make test` runs the focused parser, retrieval, citation, and model-mode regression suite. `make check` validates active paths, environment definition files, documentation strings, Python syntax, and the tests without starting an interactive NLP session. `make env-check` verifies that the local environment files are present and correctly named; it does not create or modify an environment.

## Usage

Examples assume commands are run from the Grand Chronology repository root. `GC GPT-5.6` is the current model-generation tree. The examples retain stable `GC GPT-5.5` template-conforming and `GC GPT-5.2` legacy clean-export sample paths.

Default (file picker + interactive questions):

```bash
python3 "GC APPS/GC NLP/gc_nlp.py"
```

Single question against the latest populated template-conforming sample:

```bash
python3 "GC APPS/GC NLP/gc_nlp.py" \
  "GC TEXT FILES/GC GPT-5.5/GC AI/2026-4-25 10-51-58-What_is_AI.md" \
  "What is AI?"
```

Interactive mode with legacy clean-export files passed:

```bash
python3 "GC APPS/GC NLP/gc_nlp.py" \
  "GC TEXT FILES/GC GPT-5.2/GC COSMOLOGY/2026-1-1 2-54-25-Big_Bang_Explained.md" \
  "GC TEXT FILES/GC GPT-5.2/GC COSMOLOGY/2026-1-4 23-33-14-Grand_Unification_Epoch.md"
```

Legacy `>> USER:` / `>> ASSISTANT:` text export:

```bash
GC_NLP_MODEL_MODE=fallback python3 "GC APPS/GC NLP/gc_nlp.py" \
  "GC TEXT FILES/GC GPT-4/EARLY COSMIC CHATS/19-39-4-Gas_Giants_Formation__Early_Era.txt" \
  "Where did the Gas Giant Era occur?"
```

Single question over one or more files (question is the trailing argument):

```bash
python3 "GC APPS/GC NLP/gc_nlp.py" \
  "GC TEXT FILES/GC GPT-5.2/GC COSMOLOGY/2026-1-1 2-54-25-Big_Bang_Explained.md" \
  "GC TEXT FILES/GC GPT-5.2/GC COSMOLOGY/2026-1-3 2-38-53-Planck_Epoch_Overview.md" \
  "What is the Planck Epoch?"
```

Single question with file picker:

```bash
python3 "GC APPS/GC NLP/gc_nlp.py" "When did the Grand Unification Epoch occur?"
```

JSON output (set an environment variable):

```bash
GC_NLP_OUTPUT=json python3 "GC APPS/GC NLP/gc_nlp.py" \
  "GC TEXT FILES/GC GPT-5.2/GC COSMOLOGY/2026-1-4 23-33-14-Grand_Unification_Epoch.md" \
  "When did the Grand Unification Epoch occur?"
```

## Notes

- Role parsing recognizes exact legacy Markdown role headings from levels 2 through 6 and the verified Mark Zhao `6.8.1` timestamped `## Prompt:` / `## Response:` exchange structure. A content heading such as `## User-Friendly Operation` remains part of the assistant response.
- Legacy text exports using `>> USER:` and `>> ASSISTANT:` are also supported.
- For Mark files, one unambiguous header conversation URL and UUID are required; legitimate consecutive response fragments remain associated with one prompt, thoughts and closed inactive alternatives are excluded, and open active branches remain included.
- Mixed, malformed, orphaned, incomplete, or identity-ambiguous Mark structures fail explicitly. Visible citations, links, Markdown, and Unicode remain intact in parsed passages. Parser acceptance does not prove official status, factual correctness, or source fidelity.
- Each assistant passage retains its chronological exchange number and preceding user prompt. Retrieval searches the prompt and response together; citations display the response passage and its associated prompt.
- A response is produced only when the selected files meet a backend-specific relevance threshold. Otherwise, the tool reports `No sufficiently relevant evidence was found in the selected files.` and does not attach misleading citations.
- Every passage used to compose an answer is included in the source list; sources are not truncated to a fixed five-citation limit.

## Local Models and First-Run Acquisition

The default `GC_NLP_MODEL_MODE=local` is strictly local-only. It searches the cache under `GC APPS/GC NLP/models/` and does not contact Hugging Face. If a complete cached embedding model or its runtime dependencies are unavailable, GC NLP reports the fallback and uses local TF-IDF; if scikit-learn is also unavailable, it uses token-overlap retrieval.

To allow acquisition of `sentence-transformers/all-MiniLM-L6-v2` from Hugging Face on a first run, explicitly select download mode while connected to the internet:

```bash
GC_NLP_MODEL_MODE=download python3 "GC APPS/GC NLP/gc_nlp.py" \
  "GC TEXT FILES/GC GPT-5.5/GC AI/2026-4-25 10-51-58-What_is_AI.md" \
  "What is AI?"
```

After acquisition completes, return to the default local mode for later runs. To skip embedding-model loading entirely, use:

```bash
GC_NLP_MODEL_MODE=fallback python3 "GC APPS/GC NLP/gc_nlp.py" \
  "GC TEXT FILES/GC GPT-5.5/GC AI/2026-4-25 10-51-58-What_is_AI.md" \
  "What is AI?"
```

The accepted mode values are `local`, `download`, and `fallback`; `offline` is an alias for `local`.
