# Target Workflow Specification

## Purpose and Status

This specification defines the proposed future lifecycle for official ChatGPT Grand Chronology sessions. It is deterministic, fail-closed, and preservation-safe. It is not implemented or authorized.

## Roles

- **Session operator:** conducts the conversation and records identity and Prompt #35 information.
- **Export custodian:** acquires and preserves the official ZIP and checksum.
- **Staging utility:** verifies sources, selects by exact ID, converts, validates media, and manages staged evidence.
- **Verifier:** performs the separate Grand Chronology structural and metadata audit.
- **Staging reviewer:** performs the required manual review and proposes filename, classification, and spreadsheet values.
- **Grand Chronology owner:** grants or denies target-specific implementation and archive authorizations.
- **Archivist and spreadsheet custodian:** perform only the separately authorized final writes.

## Lifecycle State Model

```mermaid
flowchart TD
    A["Conversation completed; exact ID recorded"] --> B["Official OpenAI ZIP acquired"]
    B --> C{"ZIP checksum and integrity pass?"}
    C -- No --> R1["REFUSED: source-package failure"]
    C -- Yes --> D["Read-only extraction and exact-ID selection"]
    D --> E{"Exactly one matching conversation?"}
    E -- No --> R2["REFUSED: identity or duplicate failure"]
    E -- Yes --> F["Atomic converter staging"]
    F --> G{"Content, citations, assets, decoder, and checksums pass?"}
    G -- Citation review only --> Q["QUARANTINE: diagnostic package outside GC TEXT FILES"]
    G -- Asset, schema, content, or integrity failure --> R3["REFUSED: failure receipt; no transcript package"]
    G -- Yes --> H["READY staged package"]
    H --> I["Independent Grand Chronology Verifier"]
    I --> J{"Verifier PASS and timestamp current?"}
    J -- No --> K["Not official-archive eligible; classify without editing"]
    J -- Yes --> L["Manual review, filename, topic, spreadsheet proposal"]
    L --> M{"Explicit target-specific authorizations?"}
    M -- No --> N["Remain staged and immutable"]
    M -- Yes --> O["Create new transcript at final path; verify hash"]
    O --> P["Treat transcript as immutable"]
    P --> S["Separately authorized spreadsheet update"]
    S --> T["Retain complete evidence unit and acceptance record"]
```

## Normative Stages

### 1. Conduct and identify the conversation

The Runner or manual workflow conducts the canonical 35 prompts. Before the conversation is archived in ChatGPT, the operator records the exact conversation ID, displayed title, Prompt #1 topic, Prompt #35 topic and AI-generated title, and completion date. The ID is the selection key; title and dates are corroborating evidence only.

### 2. Acquire the official export

The operator requests an official OpenAI data export through the then-current official OpenAI interface. Interface labels may change and must be verified during Phase 5 documentation approval. The received ZIP is copied to a controlled preservation location without modification.

### 3. Establish the package master

Before extraction, record the ZIP SHA-256, byte size, original name, acquisition time, custodian, and ZIP integrity-test result. Never overwrite an earlier export. Multiple official exports are separate preservation masters with separate checksums.

### 4. Extract read-only working evidence

Extract into a new location outside `GC TEXT FILES`. Record the extraction tool and version and an inventory of members and hashes. The extracted tree is working evidence; it may be retained read-only or regenerated only when reproducibility has been demonstrated from the preserved ZIP.

### 5. Select by exact ID

Scan all conversation shards and require exactly one exact conversation-ID match. Record the source shard path and hash. Zero or multiple matches cause refusal. Approximate title, content, or timestamp selection is prohibited.

### 6. Produce an atomic staged package

Build `transcript.md`, `manifest.json`, and any `assets/` sidecars in a new temporary sibling. Verify source and destination checksums, fsync as applicable, and commit through a no-overwrite atomic directory operation. The destination must not exist. All output remains outside `GC TEXT FILES`.

### 7. Assign converter outcome

- `READY`: exact content; preserved citations; complete, validated assets; unchanged sources; complete manifest; atomic commit.
- `QUARANTINE`: diagnostic derivative with citation evidence that prevents strict fidelity. It is never an archive candidate.
- `REFUSED`: no transcript package. Use for identity, source, content, schema, missing-asset, media, decoder, or integrity failure. A failure receipt may be retained.

### 8. Review package fidelity

Confirm manifest checksum integrity; examine the Markdown role sequence, first and last content, citation inventory, asset inventory, and source links; and verify that the package status follows from the findings. Do not repair or enrich the transcript.

### 9. Run the Verifier independently

Analyze the staged `transcript.md`. Retain the full Verifier result and its `source_sha256`. Require equality with the manifest Markdown hash. Converter READY remains unchanged by the Verifier; the combined acceptance record separately stores converter and Verifier results.

### 10. Review Prompt #35 and timestamp status

Require quoted nonplaceholder ChatGPT title, required identity metadata, current complete timestamp fields, mutually consistent instants, terminal archival marker, and closing request. For a newly created official session, require `timestamp_convention_status: current` in addition to Verifier PASS.

### 11. Assign filename and classification

Derive the filename timestamp from validated Prompt #35 Eastern Time. Propose one unique topic slug and one authorized model-generation/topic or supplementary folder. Do not use export time, ZIP time, file creation time, or ChatGPT creation time as the filename timestamp.

### 12. Prepare spreadsheet proposal

Prepare, but do not write, the exact topic/title, date, UTC ISO timestamp, AI-generated title, filename, and Notes value. Identify the workbook and worksheet context.

### 13. Request explicit authorization

Request archive-placement authorization naming package checksum and final path. Request spreadsheet authorization naming workbook and row values. Phase 5 implementation permission, converter READY, and Verifier PASS do not constitute either authorization.

### 14. Place the transcript

Create a new final file without overwrite. Verify its SHA-256 equals the reviewed staged transcript. Record the final path and checksum. Upon successful acceptance, the transcript becomes immutable.

### 15. Update the spreadsheet

Only under its explicit authorization, add the approved row using the workbook's current schema and style. If the update fails after transcript placement, do not remove or modify the transcript; create an additive reconciliation record.

### 16. Retain evidence

Retain the complete evidence unit defined in the package-retention policy. Periodically reverify checksums. Do not treat Git alone as backup for excluded preservation masters.

### 17. Handle corrections additively

A later defect produces a separate erratum, annotation, superseding derivative, index record, or replacement session linked by original path and SHA-256. The existing transcript is never edited, renamed, moved, or deleted.
