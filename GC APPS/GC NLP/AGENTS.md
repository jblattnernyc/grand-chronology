# AGENTS.md

## Scope
This file governs agent behavior for:
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC NLP`

This local policy inherits and specializes:
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/AGENTS.md`
- `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC_GUIDELINES.md`

If conflicts occur, follow the canonical guidelines first, then root `AGENTS.md`, then this file.

## Component Mission
`gc_nlp.py` is the retrieval and question-answering interface over archived Grand Chronology transcripts.

Primary responsibilities:
1. Parse Grand Chronology markdown exports reliably.
2. Retrieve relevant passages from selected files.
3. Produce grounded, citation-backed answers.
4. Remain usable in constrained environments through graceful fallback behavior.

## Non-Negotiable Invariants
1. The tool must remain grounded in selected local files; no fabricated source claims.
2. Every answer must include usable source attribution (file and contextual snippet).
3. CLI-first interaction is mandatory.
4. No protocol-compliance auditing logic should be added here (that belongs to Verifier).
5. No session-template generation features should be added here (that belongs to Runner).

## Read-Only Archive Policy
GC NLP treats transcript files under `GC TEXT FILES` as read-only source records. It may read, parse, retrieve from, cite, and summarize those files, but it must not modify, overwrite, rename, move, or delete them. Corrections must be handled through additive errata, annotations, revised sessions, index metadata, or supplementary documentation rather than by altering preserved transcript records.

## Scope and Boundaries
1. Do not modify `gc_runner.py` or `gc_verifier.py` as part of NLP-only work unless explicitly instructed.
2. Keep command interaction simple: plain arguments (files plus optional trailing question), no complex flag matrix.
3. GUI file selection is optional convenience; failure to load Tk must not terminate core CLI use.

## Implementation Targets
Primary files:
1. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC NLP/gc_nlp.py`
2. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC NLP/requirements.txt`
3. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC NLP/environment.yml`
4. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC NLP/README.md`
5. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC NLP/USER_GUIDE.md`
6. `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC NLP/CHANGELOG.md`

Model cache location:
`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC NLP/models`

## Retrieval and Answering Requirements
1. Parse canonical GC markdown format (USER/ASSISTANT sections and headings).
2. Support multi-file querying.
3. Build passage-level retrieval with ranking.
4. Produce concise, grounded extractive summaries.
5. Return citations with enough context to inspect evidence quickly.
6. Support optional JSON output for downstream workflows.

## Model and Runtime Policy
1. Prefer local/offline models when available.
2. If embedding or ML dependencies are unavailable, degrade gracefully to lighter retrieval.
3. Do not crash when model downloads fail or the environment is partially provisioned.
4. Emit explicit warnings on fallback paths.

## Out of Scope
1. macOS app packaging and notarization.
2. Prompt-template conformance validation.
3. Editing, overwriting, renaming, moving, or deleting official archived transcripts in `GC TEXT FILES`.

## Required Validation Before Completion
1. Run:
   - `python3 "/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC NLP/gc_nlp.py"`
2. Run a representative single-question query against the latest populated `GC GPT-5.5` Markdown sample set and, once `GC GPT-5.6` Markdown transcripts are available, include representative current-generation files; when relevant, also test older `GC GPT-5.2` samples.
3. Confirm:
   - answer is produced
   - citations are printed
   - fallback path works when heavy ML dependencies are absent
4. If behavior changes, update README, user guide, and changelog in the same work unit.

## Definition of Done (NLP Changes)
A NLP change is complete only when:
1. Parsing and retrieval run without crashes on representative files.
2. Answers remain grounded in selected files with citations.
3. Fallback behavior remains functional.
4. Documentation reflects the actual user workflow.
