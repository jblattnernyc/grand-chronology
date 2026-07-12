# Grand Chronology - Agent Instructions (gc_ai.py)

This AGENTS.md is for a new, standalone AI application named `gc_ai.py`. The tool is dedicated to AI/ML/QA/NLP analysis of Grand Chronology `.md` files and is independent of the verifier app.

## Objective
- Build an advanced AI/ML/QA/NLP application focused on Grand Chronology `.md` exports.
- The program must produce AI/NLP outputs only (no verifier PASS/FAIL logic).

## Scope and boundaries
- Do NOT modify `gc_verify_v2.py`, its build scripts, or its requirements.
- Do NOT reintroduce Protocol (quality-assurance) checks; those remain in the verifier.
- In this program, "QA" means question answering (not quality assurance).
- Keep the program CLI-first; GUI is optional and must gracefully fall back if Tk is unavailable.
- Network access is optional; if models are missing, auto-download and cache them locally.

## Required reading
- `GC ARCHIVE/GC 2026/GC GUIDELINES.txt` (format rules and metadata expectations).
- `GC VERIFIER/GC_VERIFIER_CHANGELOG.md` (use the 2.2.0 "Abandoned" section as a reference for prior AI features, not a hard limit).
- Sample files for validation:
  - `GC TEXT FILES/GC GPT-5.2/GC COSMOLOGY/2026-1-1 2-54-25-Big_Bang_Explained.md`
  - `GC TEXT FILES/GC GPT-5.2/GC COSMOLOGY/2026-1-3 2-38-53-Planck_Epoch_Overview.md`
  - `GC TEXT FILES/GC GPT-5.2/GC COSMOLOGY/2026-1-4 23-33-14-Grand_Unification_Epoch.md`

## Location and layout
- Place the new program in this folder:
  - `GC AI/gc_ai.py`
- Store AI model assets here:
  - `GC AI/models/`
- Use a separate requirements file here:
  - `GC AI/requirements.txt`
- Do not hard-code an output folder. Always prompt the user to choose an export destination.

## Feature requirements (AI-first scope)
Implement a focused AI/ML/QA/NLP feature set for GC `.md` files, including:
- Semantic alignment (prompt-response, summary-thread, outline-thread) using local embeddings.
- Question answering coverage (extractive QA + coverage scoring).
- NLI entailment/contradiction checks (response vs reference passages).
- RAG-style retrieval of supporting snippets.
- Topic/keyword extraction or clustering across responses (lightweight, local).
- Entity/time expression extraction and timeline signals.
- Optional embedding index export for semantic search (qa_index.json).

Keep field names and output structure consistent and documented for future integration.

## Model handling
- Prefer local/offline models when available.
- If models are missing, auto-download and cache them locally without prompting.
- If network is unavailable, log warnings and skip those features rather than crashing.

## Outputs
- Summary JSON/CSV/HTML (PDF optional if ReportLab is available).
- Per-file JSON/CSV with AI/NLP fields.
- Optional run log.
- Include `qa_index.json` if implementing Q/A embedding search.

## Dependencies
- Use a dedicated requirements file for AI/NLP deps only.
- Do not update the verifier's requirements or packaging scripts.

## Validation
- Run on the sample files listed above and confirm the program completes without errors.
- Ensure outputs are written to the AI outputs folder and contain the expected AI/NLP fields.

## Non-goals
- Do not package a macOS app in this effort.
- Do not add Protocol (quality-assurance) checks or modify existing verifier artifacts.
