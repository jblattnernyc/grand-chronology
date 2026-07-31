# Grand Chronology NLP Changelog

This changelog is compiled from gc_nlp.py, environment.yml, and documentation in the GRAND CHRONOLOGY directory.

## [Unreleased]
### Added
- Added backward-compatible parsing for the verified Mark Zhao / ChatGPTExporter.com `6.8.1` metadata header and timestamped Prompt/Response exchanges.
- Added conservative source conversation URL and UUID extraction plus synthetic tests for fragments, prompt adjacency, visible links and Unicode, thoughts, inactive alternatives, and malformed or mixed structures.
- Added a local `Makefile` with `help`, `run`, `check`, `test`, `env-check`, `python-check`, `docs-check`, `clean-preview`, and `clean` targets for conservative source and environment-definition maintenance.
- Documented the read-only archive policy for source transcript files under `GC TEXT FILES`.
- Added focused `unittest` coverage for exact role parsing, thought exclusion, legacy text exports, prompt-response association, relevance safeguards, citation completeness, and model modes; `make check` now runs the suite.
- Added explicit `GC_NLP_MODEL_MODE` behavior: local-only loading by default, opt-in first-run acquisition with `download`, and lightweight local retrieval with `fallback`.
- Added backend-specific relevance assessments and an explicit insufficient-evidence result for embedding, TF-IDF, and token-overlap retrieval.
### Changed
- Preserved legacy text, Superpower Markdown, and local retrieval behavior while making malformed or ambiguous Mark structures explicit parser errors.
- Clarified that parser acceptance does not determine official status, factual correctness, source fidelity, or archival authorization.
- Improved dependency-light retrieval for location questions by boosting direct place-answer passages and filtering non-location sentences from `where` answers.
- Lazy-loaded NumPy inside embedding and TF-IDF query paths so overlap retrieval can still run when NumPy is unavailable.
- Restricted current Markdown role markers to exact `## USER` and `## ASSISTANT` headings so content headings such as `## User-Friendly Operation` remain assistant content.
- Added parsing for legacy `>> USER:` / `>> ASSISTANT:` `.txt` exports.
- Preserved chronological prompt-response association in assistant passages and included the exchange and prompt in citations.
- Indexed each assistant passage together with its associated prompt to improve retrieval while keeping answer snippets limited to assistant evidence.
- Removed the five-source citation cap and added a runtime invariant requiring every distinct passage used in an answer to be cited.
- Corrected plain-path recognition for nonexistent `.md`, `.markdown`, and `.txt` arguments.

### Documentation
- 2026-07-11: Identified `GC GPT-5.6` as the current model-generation tree while retaining `GC GPT-5.5` paths as the latest populated Markdown sample set until a GPT-5.6 transcript is available.
- 2026-07-09: Updated the current GPT-5.5 AI example paths from `GC AI-ML` to the canonical `GC AI` directory name.
- 2026-07-09: Documented current and legacy formats, relevance/no-answer behavior, citation association, local-only operation, and the opt-in Hugging Face first-run acquisition workflow.

## [1.0.2] - 2026-04-26
### Documentation
- Updated examples to use the active `GC APPS/GC NLP` application path from the Grand Chronology repository root.
- Added current `GC GPT-5.5` validation wording while preserving `GC GPT-5.2` examples as legacy clean-export samples.
- Updated cross-application guidance to reference the renamed `gc_verifier.py` entry point.
### Clarification
- No model, retrieval, or interface behavior changes in 1.0.2; this release is documentation consistency only.

## [1.0.1] - 2026-02-22
### Added
- Provenance linkage to the project-history artifacts documenting the methodology and template lineage that the NLP layer queries:
  - `GC ARCHIVE/GC 2026/GC HISTORY/2026-2-22 5-9-39-Grand_Chronology_Master_Chronology_Report.md`
  - `GC ARCHIVE/GC 2026/GC HISTORY/2026-2-22 5-24-36-Grand_Chronology_Evidence_Ledger.csv`
- Documentation note clarifying that NLP retrieval/QA operates over a corpus shaped by the pre-application evolution of the fixed 35-prompt protocol.
### Clarification
- No model, retrieval, or interface behavior changes in 1.0.1; this release is documentation/provenance only.

## [1.0.0] - 2026-01-08
### Added
- Standalone `gc_nlp.py` for QA over GC markdown with retrieval plus extractive summaries and citations.
- Multi-file selection via Tkinter file picker with default interactive prompt.
- Passage parsing and section-aware indexing for assistant responses in GC files.
- Local model caching under `GC NLP/models/` (HF_HOME and sentence-transformers cache).
- JSON output via `GC_NLP_OUTPUT` or `GC_NLP_JSON`.
- Retrieval fallbacks (TF-IDF and token overlap) when embeddings are unavailable.
### Changed
- Device selection prefers MPS, then CUDA, then CPU with graceful fallbacks and warnings.
- Summary generation tuned for longer, multi-sentence answers with time/place/definition heuristics and de-duplication.
- Sources now cite the passages actually used in the summary (file, section, line start, snippet).
- CLI flow uses plain arguments: files plus optional trailing question; no flag parsing.
### Removed
- CLI flags and modes to keep interaction default and consistent.
- TRANSFORMERS_CACHE usage (replaced by HF_HOME).
### Documentation
- README updated with no-flag usage patterns and JSON output example.
- USER_GUIDE.md added with setup, workflows, and troubleshooting.
### Environment
- environment.yml aligned to conda-forge with python.app, tk, pytorch, transformers, sentence-transformers, and pyarrow<15.
- requirements.txt added for pip installs.
