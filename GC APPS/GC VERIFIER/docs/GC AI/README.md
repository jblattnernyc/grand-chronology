# GC AI (gc_ai.py)

Standalone AI/NLP analysis tool for Grand Chronology markdown exports.

## What it does
- Parses GC `.md` files in canonical format.
- Semantic alignment (prompt-response, summary-thread, outline-thread).
- Question answering (extractive QA + coverage scoring).
- NLI entailment/contradiction checks vs guideline/reference passages.
- RAG-style retrieval of supporting passages.
- Topic/keyword extraction and clustering across responses.
- Entity and time expression extraction with timeline signals.
- Optional `qa_index.json` embedding export for semantic search.

## Models and caching
Default model stack (auto-downloaded if missing):
- Embeddings: `sentence-transformers/all-MiniLM-L6-v2`
- QA: `deepset/minilm-uncased-squad2`
- NLI: `cross-encoder/nli-deberta-v3-base`

Models cache to `GC AI/models/` (local offline-first). If network is unavailable, GC AI logs warnings and skips those features.

## Install
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r "GC AI/requirements.txt"
```

Optional extras:
- `pip install spacy && python -m spacy download en_core_web_sm` for richer entity extraction.
- `pip install reportlab` for PDF summary export.

## Run
```bash
python "GC AI/gc_ai.py"
```

The app opens a GUI to select `.md` files and export options. If Tkinter is unavailable, GC AI falls back to a terminal prompt for file paths and export folder.

## Outputs (chosen export folder)
- `gc_ai_summary.json`, `gc_ai_summary.csv`, `gc_ai_summary.html` (PDF optional).
- Per-file: `<filename>__gc_ai.json`, `<filename>__gc_ai.csv`.
- Optional: `qa_index.json`, `run_log.txt`.
