# Runner 3.2.0 final closeout

**Disposition: COMPLETE — IMPLEMENTED, VALIDATED, INSTALLED, AND OWNER-ACCEPTED.**
Closeout date: October 2, 2026 (America/New_York).
Archival and Git status: no archival movement or Git operation performed.

## Scope and outcome

This finite revision updated the canonical Runner to the owner-approved October 1 ChatGPT settings design, using five supplied PDFs. Version 3.2.0 implements single-option ChatGPT/OpenAI identity radio buttons, removes Enable Dictation from the active form and new Prompt #35 output, preserves inactive historical saved values, retains ChatGPT Voice and accepted Personalization controls, makes explanatory notes use the available width, separates the closing guidance into two lines, and adds muted green completed buttons without changing checklist geometry or navigation.

The fifth screenshot confirmed that Enable Dictation had moved to the separate Voice page, whose settings are outside the approved Runner scope. No conflict with the approved design was identified. Canonical prompts, conversation UUID behavior, and copy-time timestamps were preserved. The Draft Runner was not modified.

The owner approved the source interface and completed-button color on October 1. Under separate authorization, existing builds and the installed 3.1.0 application were preserved, the application and DMG were built and validated across October 1–2, and version 3.2.0 was installed on October 2. John Blattner then confirmed: “I confirm that the saved settings and the updated interface appear correctly.” This establishes owner acceptance of the installed application.

## Continuing source and retained artifacts

- Canonical active source: `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/gc_runner.py`.
- Installed application: `/Applications/Grand Chronology Runner.app` (3.2.0).
- Build outputs: `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/GC RUNNER BUILDER/dist` and `release`.
- Verified recovery copies: `/Users/john-blattner/Documents/Grand Chronology Runner Recovery/2026-10-01`.
- Nine affected active files: [changed-files.txt](changed-files.txt). Their closeout hashes are in [validation/closeout-active-files.json](validation/closeout-active-files.json).

The revision folder preserves supplied evidence, implementation decisions, accepted visual evidence, exact pre-color snapshots, intermediate failures and resolutions, synthetic test evidence, release and recovery manifests, and acceptance records. No application bundle or DMG is inside this folder. Its preservation purpose is to document the decisions and verified outcome of this revision.

The before-completed-button-color snapshots, REVIEW_PREVIEW.py, and validation Python helpers are historical evidence. They are not continuing application source or operational authorization. Some helpers use development-time absolute paths, generate reports, or require temporary mounts; do not execute them from an accessioned archive. Temporary paths in logs are historical execution locations, not missing deliverables. The preserved screenshot and logs provide the durable evidence.

## Validation and audit

- All 33 tests passed against code extracted from the release bundle, including three real Tk interface tests using synthetic state. Embedded code matched the accepted source after normalizing compilation filenames.
- A separate temporary packaged-process test passed with synthetic state and a mocked clipboard.
- DMG checksum, version, bundle identity, full application file/symlink inventory, and strict signature checks passed for the DMG application. Installed contents matched the verified release; installed version, plist, and strict signature checks passed.
- Owner confirmation establishes live acceptance of the installed interface and saved settings. Codex did not access personal Runner state.
- Closeout verified the existing workspace inventory before editing, original filenames and hashes for all five PDFs, both pre-color snapshots, all recovery inventories, nine build-input files, and eight protected files. No archive-wide content audit is claimed.
- The folder audit found no symbolic links, case-only collisions, special files, dependency directories, caches, bytecode, application bundles, disk images, or disposable temporary artifacts. No removal was needed. Targeted credential-pattern inspection of text records found no matches; this is not an exhaustive secret audit. The original PDFs retain their supplied content unchanged.
- Local Markdown references were checked. Documentation-only closeout did not require rerunning application tests. Existing failed attempts remain identified as historical results rather than deleted.

Detailed records: [VALIDATION_REPORT.md](VALIDATION_REPORT.md), [BUILD_VALIDATION_REPORT.md](BUILD_VALIDATION_REPORT.md), [INSTALLATION_REPORT.md](INSTALLATION_REPORT.md), [validation/closeout-preservation-checks.json](validation/closeout-preservation-checks.json), and [validation/closeout-audit.json](validation/closeout-audit.json).

## Known limitations

The repository build copy and later the recovery application at its Documents path exhibited macOS extended-attribute signature errors. Their regular-file and symlink contents matched their recorded manifests. The DMG and installed 3.2.0 application passed strict signature verification. A temporary clean recovery copy passed after clearing only that temporary copy's extended attributes; the preserved recovery copy was not modified. The application is ad-hoc signed and is not notarized. Inventories verify recorded file contents, permissions, and links; they do not establish preservation of every macOS extended attribute or Finder property.

The dated September 8 semantic-contract release and private Draft Runner remain outside this revision's scope. Their existing historical/settings behavior was not updated as part of this work.

## Archival boundary

The owner explicitly selected the folder name `CHATGPT PLUS SETTINGS REVISION - 2026-10-01`, without a GC prefix. It remains at that exact authorized repository-root path. The proposed later destination retains that name:

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/CHATGPT PLUS SETTINGS REVISION - 2026-10-01`

A read-only preliminary check found the year directory present and no exact or case-only destination collision. This is not accession authority. Recheck the final inventory, eligibility, destination, and collisions immediately before any separately authorized move. No filesystem immutable flags were changed. Git tracking status was not inspected, and no remote protection of this active folder is claimed.

The final workspace-inventory.json records every regular file except itself. The accepted folder may be moved only under separate owner authorization; Git staging, committing, and pushing also require explicit authority. Once accessioned and verified, its contents become immutable historical evidence. Continuing Runner maintenance belongs in the canonical active-source location.
