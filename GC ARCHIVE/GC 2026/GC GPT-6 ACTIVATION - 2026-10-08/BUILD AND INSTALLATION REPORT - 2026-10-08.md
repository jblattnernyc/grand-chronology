# Runner 3.3.0 build and installation

Date: October 8, 2026  
Status: **Installed, technically verified, and owner-accepted; GPT-6 activated October 8, 2026.**

John Blattner explicitly accepted both Runner 3.3.0 and Draft Runner 0.10.0-personal source interfaces before packaging. The invoked October 8 authorization already covers building, installation, and validation. The owner subsequently confirmed both interfaces and saved settings and explicitly accepted the completed result for GPT-6 activation on October 8, 2026.

## Build and package

The canonical builder inputs were copied to a program-created temporary staging directory. The existing managed Python/PyInstaller environment was reused. The staged application-build script was adapted only to use that environment by absolute path and omit its immutable-flag and recursive-permission changes. No environment recreation or dependency replacement was requested. The canonical DMG script created its established background, application icon, and Applications shortcut. macOS emitted deprecation notices for hdiutil, but creation and checksum verification succeeded.

Accepted source SHA-256: `fd4b9ff08926515a957e3cf1a10cd69e9d6d153d62059c4a1f8d5fe74d95a53d`.

The normalized embedded Python code exactly matches the accepted source. The built application passed all 36 Runner tests, including GUI tests, using synthetic state. Its archive contains only the standard bootstrap/runtime hooks and Runner entry script; no test hook was added to the release.

DMG: `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/GC RUNNER BUILDER/release/Grand Chronology Runner v3.3.0.dmg`  
DMG SHA-256: `9d880ca8ebd053939491f6f4f7290d945e30d6093f765c9d1875c8bebbf78d62`.

The DMG was mounted read-only. Its complete application file/directory/symlink inventory matched the verified build. The Applications shortcut and background were present. Strict signature verification passed before installation.

## Installation and verification

Installed application: `/Applications/Grand Chronology Runner.app`  
Version and build version: `3.3.0`  
Bundle identifier: `com.johnblattner.grandchronology.v3_3`.

The application was copied from the verified, read-only DMG to a new installation staging path, verified, and moved into the established location. The previous installation was retained as a rollback copy. Installed contents matched the accepted bundle inventory, and strict signature verification passed. Launch Services registration completed without launching the app.

After the usage interruption, version, file contents, DMG hash, recovery inventories, and installed/rollback signatures were verified again. All 36 tests then passed against the installed embedded code with isolated synthetic state. These tests execute the installed code under managed Python; they do not constitute a normal launch of the release bootloader. The owner subsequently completed normal installed-interface inspection and confirmed that the interface and saved settings appeared correct. Personal saved state was not read or changed by these checks, and existing preferences were not replaced with new presets.

## Recovery and temporary material

Recovery arrangements protected the previous installation and canonical dist/release contents during replacement. Following final owner acceptance, temporary recovery copies, the task-created build staging directory, and the hidden rollback application were disposed of under the authorization's closeout provision. Exact verification and disposition results are retained in `temporary-material-disposition.json`. The canonical 3.3.0 installation, dist, and DMG remain; the existing 3.2.0 DMG also remains in the canonical release directory. No application bundles or disk images are retained in the activation evidence workspace.

## Evidence and limitations

- `release-build-plan.json` and `release-recovery-manifest.json`: bounded workflow adaptations and verified recovery inventory.
- `build-3.3.0.log` and `package-3.3.0.log`: build and packaging results.
- `built-embedded-validation.json` and `built-embedded-tests.log`: built-code correspondence and 36 passing tests.
- `installation-3.3.0-result.json`: full installed bundle inventory, identity, package hash, and command results.
- `installed-embedded-validation.json` and `installed-embedded-tests.log`: installed-code correspondence and 36 passing tests.

The application is ad-hoc signed and not notarized. Manifest verification covers recorded file bytes, permissions, directories, and symlink targets; it does not preserve or certify every macOS metadata attribute. No Git, SQLite, transcript, workbook, exporter, historical-archive, or immutable-flag operation occurred. Draft Runner remains an independently maintained, unpackaged script with its accepted six-prompt distinctions.

## Repository build-copy signature limitation

The canonical repository dist copy acquired macOS metadata that causes strict signature verification to report “resource fork, Finder information, or similar detritus not allowed.” Its recorded file and symlink inventory still matches the verified installed bundle. A task-created temporary copy required clearing that temporary copy’s extended attributes before strict verification passed without re-signing; the temporary copy was removed. The canonical build and recovery copies were not altered to remove metadata. The installed application and read-only DMG application pass strict verification.
