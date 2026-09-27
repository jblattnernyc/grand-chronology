# Runner 3.1.0 validation report

Status: **COMPLETE — OWNER-ACCEPTED SOURCE REVISION**. All data used in Codex tests and its isolated preview were synthetic. Codex neither read nor modified the actual Runner state. The owner subsequently ran the source independently and supplied screenshots of that review.

## Commands and results

| Command/check | Result |
|---|---|
| `PYTHONPYCACHEPREFIX=/tmp/gc-runner-310-pycache make runner-check` | PASS: source compile, 29 non-GUI tests, one GUI test intentionally skipped, docs, paths, and release metadata 3.1.0 / v3_1 |
| `GC_RUNNER_GUI_TESTS=1 PYTHONPYCACHEPREFIX=/tmp/gc-runner-310-pycache /Users/john-blattner/.pyenv/versions/3.14.5/bin/python3 -m unittest test_gc_runner.py` from Runner | PASS: all 30 tests including real Tk widgets, synthetic state and mocked clipboard |
| `make verifier-check` with temporary Python cache prefix | PASS: 33 tests; Verifier 2.6.0 unchanged |
| `make docs-check` | PASS |
| `make paths-check` | PASS |
| `git diff --check` | PASS |
| Read-only HEAD/current AST comparison | Fixed 34-question list unchanged; 13 baseline UI helper/navigation/rendering methods unchanged |
| Preservation SHA-256 comparison | All 25 attempt-snapshot files match inventory |
| Evidence SHA-256 comparison | Original authorization and all nine supplied evidence files unchanged |
| Read-only Git scope review | Exactly ten approved active paths modified; no staged changes; unrelated preexisting workspace retained |

Command output is retained in validation/. Initial non-GUI tests also passed before the final full field-order GUI assertion. Final GUI execution includes that assertion.

## Coverage

Exact revised settings order and renamed labels; absence of excluded/removed controls; English migration and known spelling normalization; unsupported model/effort retention and #35-only warning behavior; retired and unknown data round trips; inert legacy profile keys; explicit memory precedence; invalid-state refusal; None/Custom enablement and original row/column placement; radio-only choices and complete interface field order; progress reset, hard reset, and saved-state reload; canonical UUID handling; fresh copy-time timestamp and agreement across DST/date boundaries; old and revised synthetic Verifier sessions.

Synthetic old/new interoperability is part of the Runner tests and needs no archived transcript input. The Verifier remains advisory, with no modification required.

## Source preview and limitations

An isolated source preview was launched with synthetic identity values and a temporary state path established before App construction. Window title: `Grand Chronology Runner v3.1.0 — Synthetic source preview`. It begins on Prompt #35. Closing it saves only temporary synthetic state and removes that preview's temporary directory. The preview was left open at the implementation checkpoint; its current running state was not inspected during acceptance recording.

The native computer-use service could not resolve the running Python window: display-name lookup timed out, and executable/bundle-name attempts returned Invalid app. Therefore no screenshot was captured and no independent rendered-appearance acceptance is claimed. Automated Tk layout and interaction tests passed. The owner subsequently ran gc_runner.py, accepted the interface, and supplied three screenshots. Those screenshots now provide visual evidence; the earlier capture limitation remains a historical fact.

The final synthetic-prompt-35.txt uses a fixed test instant, September 26, 2026 at 12:00:00 EDT, and a synthetic UUID and user name. It is a test example, not an official chronology session or a live timestamp.

During the corrective source implementation phase, no build, install, network recovery test, archive/index workflow, personal state access, or Git mutation was performed. The dated semantic contract remains historical; its successor requires separate authorization. No live ChatGPT verification was repeated in this corrective phase.

## Artifacts

- Attempt preservation directory and its checksum inventory.
- Updated assessment, decisions, validation report, closeout, and workspace inventory.
- synthetic-prompt-35.txt and the ten-file changed-files.txt list.
- validation/ command outputs and preservation checks.
- Disposable test caches and synthetic preview state under temporary storage, outside archival trees.

## September 26 owner visual acceptance evidence

The owner supplied `Screenshot 2026-09-26 at 10.55.25 PM.png`, `Screenshot 2026-09-26 at 10.55.44 PM.png`, and `Screenshot 2026-09-26 at 10.55.52 PM.png` in evidence/. They were inventoried in place with byte counts and SHA-256, without modification. Personal custom-instruction and profile contents are not reproduced in this report.

The screenshots show the restored two-column layout, radio selections, original None/Custom controls, approved field grouping and order, English labeling, matching visible Prompt #35 values, and expected copy-time timestamp placeholder. Fields set to None emit NONE while retaining disabled editor text. No unintended overlap or horizontal clipping is apparent at the captured size. The owner's explicit acceptance establishes visual approval; screenshots alone do not independently establish saved-state migration or clipboard behavior. Earlier synthetic test results remain the technical validation evidence.

Acceptance recording changed documentation and inventories only. No application code, tests, builder specification, screenshot bytes, or preserved attempt records changed. No Git command, application launch, build, installation, Draft Runner operation, personal-state access, or archival accession was performed in this phase. The workspace remains at its existing active path. Build, installation, and accession remain separate decisions.

## Subsequent authorized application build

The separately authorized 3.1.0 macOS bundle was built and validated on September 26, 2026. See [BUILD_VALIDATION_REPORT.md](BUILD_VALIDATION_REPORT.md) for the artifact, source correspondence, synthetic packaged-process test, signature results, and installation boundary. No installation or DMG creation occurred.

The subsequent, separately authorized September 27 installation is documented in [INSTALLATION_REPORT.md](INSTALLATION_REPORT.md). The preceding statement records the status at the build checkpoint; no DMG was created during installation.
