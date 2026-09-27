# Validation report

Date: September 26, 2026. Result: PASS for the implemented Runner revision, with the evidence limitations stated below.

## Commands and outcomes

| Command or check | Outcome |
|---|---|
| `make runner-check` | PASS: paths, documentation strings, Python compilation, 27 executed regression tests, one opt-in GUI test skipped, release metadata 4.0.0 / v4_0 |
| `GC_RUNNER_GUI_TESTS=1 /Users/john-blattner/.pyenv/versions/3.14.5/bin/python3 -m unittest test_gc_runner.py` from active Runner directory | PASS: all 28 tests, including isolated Tk GUI regression; no skips |
| `make verifier-check` | PASS: 33 tests plus paths, documentation strings, compilation, unchanged 2.6.0 release metadata |
| `make docs-check` | PASS: active repository documentation checks |
| `make paths-check` | PASS: repository path checks |
| Imported `gc_runner.run_self_tests()` | PASS; did not launch the application's normal main entry point |
| AST comparison of `GC_QUESTIONS_BASE` with `git show HEAD:GC APPS/GC RUNNER/gc_runner.py` | PASS: all 34 prompt strings unchanged |
| `git diff --check` | PASS |
| Scoped tracked-file comparison and empty staged-diff check | PASS: only the ten listed authorized active files changed; nothing staged |
| Evidence inventory verification | PASS: authorization plus all nine evidence files retain exact names, byte counts, and SHA-256; all root sources absent |

Command output is retained under validation/. The GUI suite ran with desktop access because the first sandboxed attempt could not initialize macOS Tk: the reported scaling value was NaN and the window service connection was unavailable. The authorized retry succeeded; no library installation or configuration workaround was needed. The initial pre-documentation Runner check passed its tests but correctly failed release-metadata synchronization; synchronized documentation/specification resolved that expected intermediate failure.

## Behavior validated

- Exact revised setting hierarchy and order, renamed fields, and exclusion of obsolete/out-of-scope fields.
- Identity and UUID placement/validation, canonical prompt substitution, and unchanged 35-prompt count.
- Exact model/effort/language preservation, multiline synthetic custom instructions, retired fields, arbitrary nested unknown keys, and a colliding unknown key named extra_state across repeated load/save cycles.
- Legacy memory consolidation, explicit Enable memory precedence, and retention of original legacy keys.
- Atomic persistence, non-durable save behavior, and debounced ordinary edits.
- Invalid JSON, invalid types/progress/profiles/inclusion modes, and unknown legacy memory values reject loading without changing their synthetic input files.
- Tk controls initialize from unfamiliar values, retain hidden legacy fields after edits, refresh generated metadata, switch profiles without imposing Plus controls on Local Ollama, preserve settings through Reset progress, reload saved selections, and synchronize controls after Hard reset. Long custom-instruction labels and inclusion controls use separate rows.
- Copy uses a mocked clipboard in GUI tests; no test replaces the owner's clipboard. The real personal state path is patched before App construction, and every test uses a temporary directory. The owner's actual state is not used, restored, or modified.
- Existing timestamp tests cover exact formatting, all four representations of the same instant, daylight saving boundaries, date/year rollover, ordinal suffixes, fresh copy readings, clock failures, and absence of generated timestamps from preview and saved state.
- Synthetic complete old, revised, and Local Ollama sessions pass the active Verifier. The revised field names are parsed as metadata extras. No Verifier incompatibility was demonstrated; no Verifier source/test change was made. Its PASS remains structural and advisory.

## Preservation and scope

The ten changed active files are listed in changed-files.txt. The dated semantic contract and its fixtures remain unchanged. No tracked transcript, historical-archive, public-edition, private Draft Runner, spreadsheet, SQLite-index, exporter, or unrelated application file changed. This is a scoped Git preservation check, not an independent bytewise audit of the entire repository.

No branch change, staging, commit, push, tag, Git configuration change, immutable-flag operation, accession, app build, or installation occurred. The active workspace remains untracked. The Runner guide's prior read-only Unix permissions were restored after its authorized content edit; this did not alter immutable flags.

`make check` was not run because it includes unrelated application and index targets. No database rebuild or recovery test was appropriate to this scope.

## Generated artifacts

- evidence-inventory.json: pre-move and verified destination information for the ten original files.
- ASSESSMENT.md and IMPLEMENTATION_DECISIONS.md: mapping, provenance, choices, and compatibility treatment.
- synthetic-prompt-35.txt: a synthetic preview example with the explicit copy-time placeholder, not an official transcript.
- changed-files.txt and validation/*.txt: bounded source-validation evidence.
- VALIDATION_REPORT.md and CLOSEOUT.md: outcomes and limits.
- workspace-inventory.json: final review inventory excluding its own checksum.

PDF renders and scratch editing scripts were temporary files under /tmp and are removed at closeout. Python compilation/test caches are ordinary ignored runtime artifacts in the active application directories, not workspace deliverables. No build product or dependency was added to the workspace.

## Limitations

The supplied screenshots do not expand all choice menus. The restored live General page corroborated its labels, but browser controls were unavailable to the automation tool; live Personalization/composer menus were not verified. More about you lies outside the captured custom-instructions image and is retained under the explicit owner requirement and existing schema. Existing unverified convenience choices are identified in the guides and assessment; manual entry prevents forced substitutions. No account setting was changed.

The old semantic contract's field order is intentionally preserved as dated release evidence. A separately authorized successor is proposed in ASSESSMENT.md. Installed Runner 3.0.0 remains unchanged; this authorization delivered source 4.0.0 rather than a replacement installed application.
