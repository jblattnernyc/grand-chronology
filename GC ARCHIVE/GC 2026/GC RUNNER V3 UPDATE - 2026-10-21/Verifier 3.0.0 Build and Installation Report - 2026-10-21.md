# Grand Chronology Verifier 3.0.0: Build and Installation

Date: October 21, 2026 (America/New_York)

Status: BUILD AND INSTALLATION COMPLETE — OWNER-ACCEPTED OCTOBER 21, 2026. Project closure and archival accession are not declared.

## Authorization and deliverables

John Blattner confirmed review of `gc_verifier.py` and authorized building and installing the application. Accepted source was unchanged by packaging.

- Installed application: [Grand Chronology Verifier.app](</Applications/Grand Chronology Verifier.app>).
- Previous installed version: 2.6.0. Installed version and build version: 3.0.0.
- Bundle identifier: `com.johnblattner.grandchronology.verifier`.
- Parser revision: `2026-10-21.1`.
- Release artifact: [Grand Chronology Verifier 3.0.0.dmg](</Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC VERIFIER/GC VERIFIER BUILDER/dist/Grand Chronology Verifier 3.0.0.dmg>).
- DMG SHA-256: `e09a2040dde3238f2a4b6f5ca765a4df7e8122469888aafe64eb4518d73144b2`.
- Accepted source SHA-256: `20d22c0ee24b226dad36a6a9e3858c8eb4fd4a4bfeb6d67c7e277b3c08b41868`.

## Validation

The existing local Make check target passed all 41 tests without skips using the managed Python 3.14.5 environment, together with compilation, documentation, path, and release-metadata checks. No dependency installation was needed.

The existing app and DMG scripts were invoked separately, avoiding unrelated old-build cleanup and the interactive installation pause. The first app build encountered a sandbox restriction on PyInstaller’s shared cache. Retrying with a temporary cache succeeded without changing shared-cache permissions. The first DMG attempt encountered disk-image restrictions; the authorized elevated retry succeeded. Disk-image checksum verification passed.

The executable’s embedded code matched compilation of the accepted source after normalizing code-object filename metadata only. All 41 tests passed against the embedded code in each of the built, read-only DMG, and installed applications. This validates embedded application logic using the managed test interpreter; it is not a substitute for visual testing of the frozen GUI runtime.

All 471 installed regular-file and symbolic-link inventory entries match the verified DMG by SHA-256 or link target. The installed bundle identity and both version fields were checked. Strict deep signature verification passed for both the DMG application and installed application. Signing is ad hoc; the application is not notarized.

## Installation and cleanup

The verified DMG was mounted read-only. The new application was staged beside Applications with a temporary rollback copy of 2.6.0. Replacement occurred after staged content and signature verification. After installed embedded-code tests and strict signature verification succeeded, the task-created installation staging directory and superseded rollback bundle were removed. The mounted DMG was ejected.

The installed application was opened, and its executable was confirmed running from `/Applications/Grand Chronology Verifier.app`. Owner visual acceptance of the installed interface remains separate from process startup and technical validation.

## Preservation and limitations

No source edits, workbook edits, transcript placement, SQLite operation, exporter operation, Git staging/commit/push, or archival movement occurred during this build and installation. The preexisting five source/documentation modifications and owner transcript/workbook changes remain in the working tree.

The final comparison with the earlier implementation baseline matched all 22 GPT-6 transcript hashes and ten of eleven workbook hashes. `GC TEXT FILES/GC GPT-6/GC MUSIC/GC MUSIC.xlsx` differs from that earlier baseline. No build or installation command edited that workbook; the cause and timing of the independent change were not established. It was left untouched. An unchanged-workbook claim is therefore not made for that file. This is scoped preservation checking, not an archive-wide audit.

The repository `dist` application retains filesystem metadata that causes strict signature verification there to fail. The existing builder handles this by using clean temporary staging for signing and DMG creation. The DMG and installed copies pass strict verification; use the verified DMG as the release artifact. No builder or source change was made to address the preexisting repository-filesystem limitation.

No independent visual GUI or PDF-layout assessment was performed during packaging. Subsequent owner acceptance is recorded below. The active workspace remains untracked and is not protected by the private Git remote. No closure, accession, or publication follows automatically from installation.

## Owner acceptance — October 21, 2026

John Blattner confirmed:

> I confirm that the installed application displays and operates correctly. I accept version 3.0.0 of the Grand Chronology Verifier.

This statement completes owner acceptance of the installed Verifier 3.0.0. It is an owner attestation, separate from the technical validation recorded above; no additional test procedure or specific export review is inferred. The documented technical limitations remain unchanged.

This update records acceptance only. It does not declare project closeout or authorize archival accession, Git staging, committing, or pushing. No application source or installed bundle was changed to record acceptance.
