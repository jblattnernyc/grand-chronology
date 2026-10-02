# Runner 3.2.0 installation report

Status: INSTALLED, VERIFIED, AND OWNER-ACCEPTED.
Date: October 2, 2026, America/New_York.

## Authorization and result

John Blattner explicitly authorized replacing the installed Runner 3.1.0 application with Runner 3.2.0 from the verified DMG, verifying installed version, contents, and signature, preserving recovery copies and personal state, and stopping before launch. Git operations and archival accession were excluded.

Installed application: `/Applications/Grand Chronology Runner.app`.

- CFBundleShortVersionString and CFBundleVersion: **3.2.0**.
- CFBundleIdentifier: **com.johnblattner.grandchronology.v3_2**.
- Complete file contents, byte counts, file permissions, directories, and symlink targets match the previously verified release manifest.
- Info.plist validation and `codesign --verify --deep --strict` passed at the installed path.
- Launch Services registration succeeded without launching the application.

## Preflight and recovery

The DMG SHA-256 matched the validated build record. The pre-existing 3.1.0 installation matched its preservation manifest and passed strict signature verification. No process running from the installed bundle was present before replacement or after registration. Destination checks found no symbolic link or case-only collision.

All copies under `/Users/john-blattner/Documents/Grand Chronology Runner Recovery/2026-10-01` were verified against their recorded file and symlink inventories before and after installation. Their contents remain unchanged. No personal Runner state was read or modified.

The first preflight stopped before installation because the preserved 3.1.0 application now had macOS extended attributes that caused strict signature verification to report resource-fork/Finder metadata detritus. Its file contents still matched the original installed application. Copying it with ditto's noextattr option alone did not resolve the second preflight check. Clearing extended attributes from a task-created temporary copy resolved verification; its complete file inventory remained identical and strict signature verification passed. The preserved recovery copy was never altered. Both initial preflight records are retained, along with the successful result.

## Replacement and final verification

The verified DMG was mounted read-only without opening an application. Its application matched the release manifest and passed version, plist, and strict signature checks. An extended-attribute-free copy was staged in a task-created directory under /Applications and passed the same checks before replacement.

The existing installation was moved into the task-created directory as a temporary rollback copy. The staged 3.2.0 application was moved into the final destination. Final checks passed, so rollback was not required. Recovery copies were reverified. The temporary rollback and staging directory was removed only after successful installation checks. The DMG was detached and the task-created mount directory removed.

The installed app passes strict signature verification; the repository dist copy's previously recorded metadata limitation does not apply to the verified installed destination. The application remains ad-hoc signed and is not notarized.

## Evidence and boundaries

- `validation/installation-3.2.0-result.json`: successful checks, identities, recovery verification, registration, detach, and temporary-directory removal.
- `validation/installation-3.2.0-initial-preflight.json` and `validation/installation-3.2.0-second-preflight.json`: preserved preflight failures and their exact diagnostics.
- `validation/release-3.2.0-manifest.json` and `validation/recovery-manifest.json`: previously recorded inventories used for comparison.
- `BUILD_VALIDATION_REPORT.md`: completed synthetic tests and build validation.

Codex did not launch the installed application. Existing synthetic validation was not rerun because this phase installed the already validated identical application. John Blattner subsequently completed the owner review described below. No personal-state access, recovery-copy modification, application source change, Draft Runner change, Git operation, or archival move occurred.

## Owner acceptance — October 2, 2026

John Blattner confirmed: “I confirm that the saved settings and the updated interface appear correctly.” This owner-reported confirmation completes acceptance of the installed Runner 3.2.0 application. Codex did not launch the application or inspect personal state to record this acceptance. No new behavioral test or independent live-interface inspection is claimed. Implementation, build, installation verification, and owner acceptance are complete; Git operations and archival accession remain separate, unperformed stages.
