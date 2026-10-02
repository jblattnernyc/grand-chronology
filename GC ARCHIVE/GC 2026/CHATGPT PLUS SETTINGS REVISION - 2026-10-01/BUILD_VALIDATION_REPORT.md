# Runner 3.2.0 build and validation

Status at the build checkpoint: APPLICATION AND DMG BUILT AND VALIDATED — NOT YET INSTALLED.
Final status: subsequently installed, verified, and owner-accepted; see [INSTALLATION_REPORT.md](INSTALLATION_REPORT.md) and [CLOSEOUT.md](CLOSEOUT.md).
Build and validation dates: October 1–2, 2026, America/New_York.

## Authority and recovery

John Blattner authorized preserving and verifying the existing Runner builds and installed application in the proposed recovery folder, running build_all.sh with replacement of old outputs, and synthetic-state validation. Installation, Git operations, and archival accession were excluded.

Recovery folder: `/Users/john-blattner/Documents/Grand Chronology Runner Recovery/2026-10-01`.

It contains complete copies of the previous `dist` and `release` directories and a separate `installed/Grand Chronology Runner.app` copy of the installed 3.1.0 application. File bytes, sizes, permissions, directory entries, and symbolic-link targets matched the originals before cleanup and were reverified afterward. Both the original installed application and its recovery copy passed strict signature verification. The manifest does not claim complete macOS metadata preservation. Records: `validation/recovery-manifest.json` and `validation/recovery-signatures.json`; a duplicate recovery manifest is stored with the recovery copies.

The existing dist contained 3.1.0, two 3.0.0 bundles (including the installed recovery copy), and 2.11.0. The release directory contained DMGs named for 3.0.0, 2.11.0, and 2.10.0. After recovery verification, build_all.sh moved release, dist, and build to `/Users/john-blattner/.Trash/GC_RUNNER_BUILD_CLEAN_20261001_235851`. The separate verified recovery folder is the retained recovery location.

## Build outputs

- Application: `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/GC RUNNER BUILDER/dist/Grand Chronology Runner.app`
- DMG: `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/GC RUNNER BUILDER/release/Grand Chronology Runner v3.2.0.dmg`
- Version and build: `3.2.0`; bundle identifier: `com.johnblattner.grandchronology.v3_2`; executable architecture: arm64.

The unmodified build_all.sh workflow used the existing managed Python 3.14.5 environment and PyInstaller 6.21.0. No dependency installation was needed. Metadata verification, application creation, staging signature verification, DMG creation, and DMG checksum verification succeeded. The script opened the DMG and was deliberately interrupted at its drag-to-Applications prompt, so the wrapper did not report normal completion. No application was dragged or installed. The verified DMG was subsequently ejected.

The builder's initial attempt to Set CFBundleVersion reported the absent key and then successfully added it through its existing fallback. macOS emitted hdiutil deprecation notices; the operations succeeded. No builder or application source edit was needed. `validation/build-all-3.2.0.log` records the build. Source, tests, builder scripts, and regenerated specification still match the recorded build-input hashes.

## Validation results

| Check | Result |
|---|---|
| Application and DMG application identity/plist | PASS: version 3.2.0, expected bundle identifier, valid plist |
| Embedded Runner code compared with accepted source | PASS: equal after normalizing only compilation filenames |
| Tests against extracted release code | PASS: all 33 tests, including three real Tk tests, with temporary synthetic state |
| Separate packaged-process test | PASS: single-option identity radios, retired Dictation omission, retained ChatGPT Voice, copy-time timestamp, legacy data preservation, completed-button style/check/geometry, and reset |
| DMG checksum | PASS |
| DMG application versus built bundle | PASS: complete regular-file and symlink inventory matches |
| DMG application strict signature | PASS |
| Repository build-copy strict signature | FAIL: macOS resource-fork/Finder metadata error; see limitation below |
| Installed 3.1.0 application | Unchanged against the pre-build complete manifest |
| Recovery copies | Reverified against pre-cleanup manifests |
| Eight protected files | Unchanged, including Draft Runner files and Verifier source |

The release bundle has no synthetic-state runtime hook. Its code was extracted for the complete test suite. A separate temporary QA bundle used a test-only runtime hook to redirect Path.home() before Runner execution and mocked clipboard operations. The temporary QA bundle, cache, and synthetic state were removed after a successful process exit. The unmodified release bundle was not launched against the owner's home directory. No personal Runner state was read or modified.

Evidence includes `validation/embedded-source-correspondence.json`, `validation/embedded-3.2.0-tests.txt`, `validation/qa-3.2.0-result.json`, QA logs and hook, and `validation/release-3.2.0-manifest.json`. Validation helpers are retained for traceability; rerunning build or mount helpers requires applicable authorization.

## Signature limitation and installation boundary

Strict signature verification on the repository dist copy reports “resource fork, Finder information, or similar detritus not allowed,” matching the previously documented File Provider behavior. Its file contents match the DMG copy, which passes strict verification. Use the verified DMG application for any separately authorized installation, with final destination verification. The application uses ad-hoc signing and is not notarized.

At the build checkpoint, the installed application remained 3.1.0. The 3.2.0 source interface was already owner-accepted; this record establishes technical build validation, not owner acceptance of an installed 3.2.0 application. No Git operation, installation, archive movement, Draft Runner modification, or personal-state access occurred. The revision folder remains at its authorized root location.

## Final documentation and evidence check

Runner documentation and release-metadata checks passed after updating build status. The five supplied PDFs retain their exact filenames and original bytes. Build inputs remain unchanged, the Runner guide retains mode 0444, and the DMG is ejected. See `validation/build-3.2.0-final-checks.txt`. The workspace inventory was refreshed and verified after all record updates.

## Subsequent authorized installation — October 2, 2026

Runner 3.2.0 was subsequently installed from the verified DMG at `/Applications/Grand Chronology Runner.app` under separate owner authorization. Version, complete contents, and strict signature verification passed at the installed path. Recovery copies remain unchanged. The application was not launched and personal state was not accessed. Earlier statements about the unchanged 3.1.0 installation describe the preceding build/source checkpoints. See [INSTALLATION_REPORT.md](INSTALLATION_REPORT.md) for the current installation status, preflight metadata issue and resolution, and subsequent owner acceptance. Git operations and archival accession remain unperformed.

## Installed-application acceptance — October 2, 2026

John Blattner confirmed that the saved settings and updated interface appear correctly in the installed Runner 3.2.0 application. Owner acceptance is complete. See [INSTALLATION_REPORT.md](INSTALLATION_REPORT.md). Recording this confirmation changed documentation and the workspace inventory only; no application launch, personal-state access, Git operation, or archival movement occurred.
