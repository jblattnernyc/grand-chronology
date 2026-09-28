# Validation of the proposal package

## Result

Static proposal checks passed. Five baseline files equal their canonical originals byte-for-byte; four context inputs remain unchanged. All nine candidate hashes and the unified diff agree. Final read-only Git inspection reports no tracked working-tree or staged changes. The preexisting closeout workspace remains untracked alongside this new authorized workspace.

The bundled skill validator was attempted with default Python and managed Python 3.14.5. Both attempts stopped at import because PyYAML is unavailable. No dependency was installed. A constrained static check validated this candidate's simple frontmatter and quoted interface strings; this is not a successful bundled validator run or general YAML validation.

An initial local link check did not decode percent-encoded spaces and rejected an existing user-guide link. The check was corrected to decode URL paths, then rerun successfully. No candidate change was needed.

## Checks performed

- Exact/case-only workspace collision and source-path checks before creation.
- Baseline sizes, SHA-256 values, and direct canonical byte equality.
- Context-input stability, candidate hashes, and new-target absence/collision checks.
- Verbatim relocated skill blocks and two declared location-only reference repairs.
- Exact reconstruction of original root AGENTS.md by reversing only declared replacements/additions.
- README and USER_GUIDE diffs confined to disclosed regions; YAML change limited to default_prompt.
- Markdown links resolved against the logical proposed canonical tree and existing documents.
- Unified diff regenerated in memory and compared with the saved file.
- Workspace symlink check and final read-only Git status/diff inspection.

Individual results are in VALIDATION_RESULTS.json. Requirement coverage is in REQUIREMENT_MAPPING.md. These checks examine documents, not application behavior.

## Representative routing review

| Scenario | Reviewed route and expected boundary |
|---|---|
| Explain a timestamp field | Session reference and relevant canonical timestamp requirements; no operation implied. |
| Documentation typo | Applicable instructions and scoped review; no aggregate application test merely for prose. |
| TSV preparation | Spreadsheet reference preserves exact schema, values, cell boundaries, and no implied workbook write. |
| Active application maintenance | Maintenance reference and nested instructions; complete authorized work and identify remaining human/operation dependencies. |
| Archived factual error | Main safeguards and session reference preserve the original and direct additive treatment. |
| Index source work without production authority | Nested contract still controls; no rebuild authority or production completion is implied. |
| Exporter task | Complete canonical chapter before operation; direct human review and failure rules retained. |
| Paused NLP/Autorunners | Shared pause excludes edits, execution, testing, and reactivation as incidental work. |
| Closed workflow | Historical evidence does not revive authority. |

This was analytical review of written routes, not independent model forward-testing. No scenario was executed against production material.

## Size observations

| Existing target | Original lines | Candidate lines | Original words | Candidate words |
|---|---:|---:|---:|---:|
| skills/grand-chronology/SKILL.md | 234 | 66 | 4068 | 1004 |
| skills/grand-chronology/agents/openai.yaml | 4 | 4 | 27 | 28 |
| AGENTS.md | 330 | 248 | 4604 | 3554 |
| USER_GUIDE.md | 700 | 700 | 6768 | 6895 |
| README.md | 224 | 224 | 2872 | 2891 |

Words are whitespace-delimited, not model tokens. Four references retain conditional detail; entry-point reduction does not measure all task context. No latency, cost, accuracy, or behavioral improvement was measured.

## Limitations and preserved boundaries

No project application, Make target, paused-component test, database, workbook, transcript-content audit, browser, exporter, recovery clone, Git mutation, archive movement, or protection change occurred. Git observations use local references and do not establish remote synchronization. No archive-wide filesystem comparison was performed; tracked diffs were empty and scoped sources were hashed. Unrelated untracked content was not inventoried or modified. Baselines preserve bytes and paths, not all macOS metadata.

Owner review, implementation, saved-canonical verification, final acceptance, and accession remain outstanding. The bundled-validator dependency limitation remains disclosed for later validation planning.
