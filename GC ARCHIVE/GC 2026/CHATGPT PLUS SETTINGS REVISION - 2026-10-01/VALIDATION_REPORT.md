# Runner 3.2.0 validation record

Validation dates: October 1–2, 2026.
Result: PASS for source and automated interface validation. Source and installed-application acceptance are complete. See [CLOSEOUT.md](CLOSEOUT.md) for the final audit and documented limitations.

## Checks performed

| Check | Result |
|---|---|
| Root make runner-check, docs-check, paths-check with Python 3.14.5 | PASS; 30 non-GUI tests passed, three opt-in GUI tests skipped (latest color revision) |
| Complete unittest suite with GC_RUNNER_GUI_TESTS=1 and desktop access | PASS; all 33 tests, including three real Tk interface tests (latest color revision) |
| Release metadata | PASS; 3.2.0 and com.johnblattner.grandchronology.v3_2 agree across source, specification, and current application guides |
| Synthetic metadata interoperability | PASS; earlier schema, 3.1.0, and 3.2.0 examples accepted by the unchanged Verifier parser |
| Evidence verification | PASS; all five PDFs match original byte counts and SHA-256 values; original root paths absent |
| Targeted preservation comparison | PASS; eight protected files: five Draft Runner files, Verifier source, root AGENTS.md, and Runner AGENTS.md, match pre-change hashes |
| Source comparison | PASS; canonical 34 questions, option lists, timestamp builder, question assembly, and selected UI/navigation methods match the pre-change AST |
| Historical changelog entries | PASS; 3.1.0 and earlier entries unchanged |
| Preview helper | Syntax checked; launched successfully with temporary synthetic state |

## Behavioral coverage

Tests exercise fixed identities despite blank or alternative saved values; selected-model agreement; omission of Dictation and retention of ChatGPT Voice; exact preservation of retired strings and unknown data over repeated saves; single-option identity radio buttons remaining selected on repeated invocation, with no identity text entries; explanatory notes matching the available width at 950-, 1400-, and 1100-pixel window widths; unrelated edits, copy, progress reset, reload, actual application restart, and Hard reset. Existing tests cover canonical prompts, UUID handling, unsupported model/effort values, None/Custom behavior, timestamp consistency and DST cases, and metadata field order.

All GUI tests redirect STATE_PATH before constructing App. Clipboard methods are mocked during GUI tests. No actual personal state was read or written. The manual review preview also redirects STATE_PATH before App construction; its normal Copy button may copy synthetic content when the owner uses it.

## Attempts and resolution

The initial source check exposed one old field-order assertion that still expected Enable Dictation. That assertion was updated to the approved General schema. The successful source rerun is recorded in validation/source-checks.txt; the earlier failure remains in validation/initial-source-checks.txt.

The sandboxed GUI attempt failed during Tk initialization with macOS display-access errors and a nonnumeric scaling value, before the Runner interface initialized. The same suite passed with desktop access, without application changes or dependency installation. Both results are retained in validation/gui-checks.txt and validation/gui-desktop-checks.txt.

The active Runner USER_GUIDE.md had mode 0444. Its owner-write bit was temporarily enabled for the authorized documentation edit and restored to 0444. No immutable archive or transcript flags were changed.

## Validation after owner visual feedback

All 32 tests passed after replacing read-only entries with single-option radio buttons and applying responsive note wrapping. The owner-approved closing wording is in the source. Final results are in validation/radio-note-gui-final.txt; the focused source and documentation checks are in validation/radio-note-source-checks.txt.

The first follow-up GUI run found a test comparison between a Tcl index object and a Python string. Converting the returned value to a string corrected the assertion; no application change was needed. The earlier result remains in validation/radio-note-gui-checks.txt.

validation/radio-note-changes.diff records this follow-up against the first 3.2.0 review checkpoint; validation/source-changes.diff retains the original implementation diff. A targeted AST comparison confirmed that Prompt #35 generation, question generation, timestamp generation, and RunnerState did not change during this UI correction. The eight protected-file hashes and all five PDF hashes still match the initial records. The earlier preview had closed; the revised isolated preview opened successfully.

## Commands and records

```text
make runner-check docs-check paths-check PYTHON=/Users/john-blattner/.pyenv/versions/3.14.5/bin/python3
GC_RUNNER_GUI_TESTS=1 /Users/john-blattner/.pyenv/versions/3.14.5/bin/python3 -m unittest test_gc_runner.py
```

The second command ran from GC APPS/GC RUNNER with desktop access. Both runs used PYTHONPYCACHEPREFIX pointing into a task-created temporary directory outside the repository. Tests create their own temporary synthetic files. The preview uses -B and disables bytecode writing.

validation/source-changes.diff records the nine active-file changes against the filesystem baseline. baseline-inventory.json records their pre-change hashes. validation/preservation-checks.json records the targeted preservation checks. workspace-inventory.json inventories the review records and evidence, excluding itself.

## Boundaries and limitations

No Git command, build, packaging, installation, archive movement, database operation, exporter operation, or external-service interaction was performed. The Draft Runner, Verifier source, paused applications, historical semantic-contract release, and archived transcripts were not modified. No archive-wide checksum comparison is claimed; preservation verification was limited to the named protected files and supplied PDFs. Git status was not inspected because Git operations were excluded.

Automated widget tests establish behavior and layout structure. John Blattner completed the separate visual acceptance checkpoint on October 1, 2026, including explicit approval of the completed-button color. No claim is made that a 3.2.0 installed application exists or has been accepted.

## Closing-note line break

At the owner's request, the two closing-note sentences now have an explicit line break between them. Each sentence still wraps within the available panel width. Source syntax and the exact two-line string were verified; no behavioral tests were rerun for this text-formatting change.

## Completed-button color validation

The owner authorized this reversible experiment. validation/completed-color-gui.txt records all 33 tests passing. validation/completed-color-source.txt records the successful source, documentation, and release-metadata checks. The new test verifies completion style, retained number/check mark, unchanged coordinates and dimensions for all 35 buttons before and after marking and resetting, click navigation, saved asked state, state reload, and unchanged application theme.

The native Aqua button element exposed no face-color options, and a rendered probe confirmed that its configured background was ignored. The completed-only style uses a rounded in-memory image face while preserving ttk.Button bindings and calibrating padding to native requested dimensions. No whole-application theme or widget-class replacement was used.

The initial screenshot preflight was rejected because it could request Screen Recording permission. A subsequent read-only permission check reported requested=false and screenCapture=true. No permission change occurred. Native Python window discovery through computer use timed out; the screenshot skill's bounded window capture was used instead. An approval-service usage-limit error interrupted window discovery, and work resumed after the owner's explicit continuation request.

The reopened synthetic preview was captured in isolation and visually inspected. Its six completed buttons are muted green, numbers and check marks remain legible, and the grid shows no visible displacement. Evidence: validation/completed-color-review.png (copied without editing from /tmp/gc-runner-completed-color-review.png). The earlier native-face probe was captured at /tmp/gc-button-color-probe.png. John Blattner approved the completed-button color on October 1, 2026.

validation/completed-color-changes.diff records source and test differences from the exact before-completed-button-color snapshot. Both snapshot hashes, the five original PDFs, and the eight protected files were reverified. No personal state, Draft Runner, archive, Git, build, or installation operation occurred.

## Documentation finalization after owner acceptance

On October 1, 2026, the owner explicitly approved the completed-button color and authorized source-phase documentation finalization. Acceptance status was synchronized across the change summary, this validation record, Runner changelog and guides, and the project documentation. Scoped text checks confirmed consistent version 3.2.0 and removal of pending visual-acceptance wording from the current status passages. The workspace inventory was refreshed and verified. Runner source, tests, and builder specification hashes were unchanged during this documentation-only step. Existing validation remains 33 passing tests, including three real Tk interface tests; application tests were not rerun because no executable behavior changed. File permissions were preserved. No build, packaging, installation, Git operation, archival move, or personal-state access occurred.

## Subsequent authorized build and packaging

The owner separately authorized preservation of the existing builds and installed application, execution of build_all.sh, creation of the application and DMG, and synthetic validation, with a stop before installation. This work completed across October 1–2, 2026. The earlier source-phase boundaries above describe that completed phase. See [BUILD_VALIDATION_REPORT.md](BUILD_VALIDATION_REPORT.md) for recovery verification, build results, synthetic runtime tests, the repository-copy signature limitation, and the unchanged installation. Git operations and archival accession remain unperformed.

## Subsequent authorized installation — October 2, 2026

Runner 3.2.0 was subsequently installed from the verified DMG at `/Applications/Grand Chronology Runner.app` under separate owner authorization. Version, complete contents, and strict signature verification passed at the installed path. Recovery copies remain unchanged. The application was not launched and personal state was not accessed. Earlier statements about the unchanged 3.1.0 installation describe the preceding build/source checkpoints. See [INSTALLATION_REPORT.md](INSTALLATION_REPORT.md) for the current installation status, preflight metadata issue and resolution, and subsequent owner acceptance. Git operations and archival accession remain unperformed.

## Installed-application acceptance — October 2, 2026

John Blattner confirmed that the saved settings and updated interface appear correctly in the installed Runner 3.2.0 application. Owner acceptance is complete. See [INSTALLATION_REPORT.md](INSTALLATION_REPORT.md). Recording this confirmation changed documentation and the workspace inventory only; no application launch, personal-state access, Git operation, or archival movement occurred.
