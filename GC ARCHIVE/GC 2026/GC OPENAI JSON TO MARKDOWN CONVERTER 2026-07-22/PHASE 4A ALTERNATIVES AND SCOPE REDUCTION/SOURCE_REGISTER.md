# Phase 4A Source Register

## Evidentiary Method

This register identifies the project evidence and public documentation used to prepare the Phase 4A alternatives decision. The external review was completed before Phase 4A authorization and was limited to public documentation and published source inspection. Phase 4A did not install or execute third-party software and did not transmit Grand Chronology data.

**Research cutoff:** July 22, 2026.

Public-project statements are attributed to their maintainers. A documented feature is not treated as independently validated for Grand Chronology. Absence from reviewed documentation is recorded as “not established,” not as proof that an implementation lacks the behavior.

## Grand Chronology Evidence

### Phase 3

- `../PHASE3_REPORT.md`
  - Cross-export totals, exact visible-content round trips, strict passes, citation quarantine, asset presence, file-signature results, and passing tests.
- `../CROSS_EXPORT_REPORT.md`
  - Retained-conversation stability and schema comparison.
- `../CENSUS_REPORT.md`
  - Full-census conversion and classification results.
- `../INTEGRATION_REQUIREMENTS.md`
  - Technical qualification and unresolved integration requirements.
- `../results/phase3_validation_gate.json`
  - Machine-readable Phase 3 gate.

### Completed Phase 4

- `../PHASE 4 INTEGRATION DESIGN/EXECUTIVE_DECISION_MEMO.md`
  - Adoption decision, blockers, evidence-unit requirements, and original Phase 5 authorization.
- `../PHASE 4 INTEGRATION DESIGN/PROPOSED_APPLICATION_CHANGES.md`
  - Stager responsibilities and component boundaries.
- `../PHASE 4 INTEGRATION DESIGN/ACCEPTANCE_TEST_PLAN.md`
  - Fifty mandatory pre-pilot outcomes.
- `../PHASE 4 INTEGRATION DESIGN/STAGING_REVIEW_AND_ACCEPTANCE_GATES.md`
  - Gate sequence, independent dimensions, and review authority.
- `../PHASE 4 INTEGRATION DESIGN/PACKAGE_AND_MANIFEST_RETENTION_POLICY.md`
  - Evidence-unit components, immutable manifests, and retention relationships.
- `../PHASE 4 INTEGRATION DESIGN/IMPLEMENTATION_SEQUENCE.md`
  - Original implementation, methodology, dry-run, pilot, and adoption sequence.
- `../PHASE 4 INTEGRATION DESIGN/PHASE4_FINAL_REPORT.md`
  - Closure, validation, and preservation results.
- `../PHASE 4 INTEGRATION DESIGN/decisions.json`
  - Machine-readable authority for DEC-001 through DEC-013.
- `../PHASE 4 INTEGRATION DESIGN/requirements.json`
  - Machine-readable authority for the fifty Phase 4 requirements.
- `../PHASE 4 INTEGRATION DESIGN/traceability_matrix.csv`
  - Requirement-to-evidence, responsibility, acceptance, failure, and authorization traceability.
- `../PHASE 4 INTEGRATION DESIGN/TRACEABILITY_MATRIX.md`
  - Human-readable traceability interpretation.
- `../PHASE 4 INTEGRATION DESIGN/CHECKSUMS.sha256`
  - Completed Phase 4 artifact hashes.

## Official OpenAI Documentation

### Exporting ChatGPT history and data

- URL: <https://help.openai.com/en/articles/7260999-how-do-i-export-my-chatgpt-history-and-data>
- Relevant documented points:
  - export request through ChatGPT settings or the Privacy Portal;
  - downloadable ZIP;
  - ZIP includes chat history and other relevant account data.

### Exporting data from a ChatGPT Edu workspace

- URL: <https://help.openai.com/en/articles/20001279-exporting-data-from-a-chatgpt-edu-workspace>
- Relevant documented points:
  - exports may contain `conversations.json` or numbered conversation JSON files;
  - exports may contain files and other conversation resources;
  - exports may contain account and conversation metadata.

OpenAI's documentation is the authority for export acquisition. It does not document a Grand Chronology JSON-to-Markdown or archival-acceptance utility.

## Open-Source Converter Documentation

### `difegam/chatgpt-to-markdown`

- Repository: <https://github.com/difegam/chatgpt-to-markdown>
- Pipeline documentation: <https://difegam.github.io/chatgpt-to-markdown/explanation/pipeline/>
- CLI documentation: <https://difegam.github.io/chatgpt-to-markdown/reference/cli/>
- Relevant documented points:
  - direct ZIP and extracted-directory input;
  - sharded conversation parsing;
  - `current_node`-to-root linearization;
  - asset-pointer resolution;
  - SHA-256 media deduplication;
  - validation for missing assets, broken links, and empty conversations;
  - malformed-entry skipping, warning-based missing-file behavior, and nonfatal validation;
  - active-development and source-of-truth cautions.

### `slyubarskiy/chatgpt-conversation-extractor`

- Repository: <https://github.com/slyubarskiy/chatgpt-conversation-extractor>
- Relevant documented points:
  - backward active-path traversal;
  - citation and URL extraction;
  - metadata and schema-evolution reporting;
  - explicit exclusions for complete preservation, edit-history analysis, multimodal extraction, and forensic reconstruction.

### `daugaard47/ChatGPT_Conversations_To_Markdown`

- Repository: <https://github.com/daugaard47/ChatGPT_Conversations_To_Markdown>
- Relevant documented points:
  - direct full-export processing;
  - legacy and sharded conversation files;
  - image, audio, and DALL-E organization;
  - optional web-image downloading and remote fallback.

### `svandragt/chatgpt-export`

- Repository: <https://github.com/svandragt/chatgpt-export>
- Relevant documented points:
  - one-conversation ID input;
  - authenticated internal backend;
  - timestamp sorting rather than branch-aware traversal;
  - attachments not downloaded.

### `brianjlacy/export-chatgpt`

- Repository: <https://github.com/brianjlacy/export-chatgpt>
- Relevant documented points:
  - bulk internal-backend export;
  - project conversations and files;
  - bearer-token or session-token authentication;
  - experimental and undocumented-endpoint disclaimer.

### `gavi/chatgpt-markdown`

- Repository: <https://github.com/gavi/chatgpt-markdown>
- Published source reviewed: <https://github.com/gavi/chatgpt-markdown/blob/main/convert.py>
- Relevant source behavior:
  - locate root node;
  - recursively visit every child;
  - join string parts and stringify dictionary parts;
  - write title-based Markdown files.

## Browser and Service Documentation

### ChatGPT Exporter Chrome extension

- Listing: <https://chromewebstore.google.com/detail/chatgpt-exporter-chatgpt/ilmdofdhpnhffldihboadndccenlnfll>
- Relevant documented points:
  - Markdown and JSON export;
  - selective content export;
  - web sources, Deep Research, Canvas, reasoning or thought-process presentation, and rich formatting;
  - browser-based operation.

### MemoryPlugin ChatGPT-to-Markdown converter

- URL: <https://www.memoryplugin.com/tools/chatgpt-to-markdown>
- Relevant documented points:
  - ZIP or `conversations.json` browser input;
  - stated local browser processing;
  - conversation selection and Markdown download;
  - images shown as placeholders.

## Interpretation Boundary

The source review supports these conclusions:

1. General conversion is available and need not be rebuilt as a broad product.
2. Some public tools correctly recognize the conversation graph and official-export assets.
3. No reviewed source establishes the entire Grand Chronology evidence and authorization chain.
4. The Phase 3 engine has stronger project-specific qualification evidence than any reviewed alternative.
5. The prudent reuse decision is architectural learning without operational dependency adoption.

It does not support claims that:

- the reviewed tools are unsuitable for their stated personal-archive purposes;
- undocumented capabilities are absent;
- every available product or service was exhaustively reviewed;
- public-tool output has been empirically compared with Phase 3 output; or
- the revised Phase 5 implementation is authorized.
