# Runner 3.1.0 macOS application build validation

**Status at the September 26 build checkpoint: BUILT AND VALIDATED — NOT INSTALLED**  
Date: September 26, 2026

## Authorization and artifact

The owner separately authorized an app build and validation from the accepted Runner 3.1.0 source, using isolated synthetic state and stopping before installation. The retained app is:

`/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/GC RUNNER BUILDER/dist/Grand Chronology Runner v3.1.0.app`

The source SHA-256 is `06a99452eb8e50409a22db82fc6d6accfd3c0bcf7ac1e4c70e509cf096906482`. The retained executable SHA-256 is `4db4d9739731593c46ae6c1794c68478186c31d691e007a582c695093a6d23a3`. The app is a build product in the active Runner builder's `dist` directory. Existing 3.0.0 and 2.11.0 outputs remain at their prior paths. No DMG was created.

## Build method

The existing `build_mac_app_pyinstaller.sh`, release metadata checks, icon, specification, and required documentation were copied byte for byte to a program-created temporary build tree. The accepted source was copied byte for byte; the pre-existing managed builder environment was reused through a temporary link. The normal builder script produced and signed the app there. The validated app was then copied to the collision-free, versioned destination above. This avoided overwriting the previous 3.0.0 builder output. `validation/build-inputs.json` records the exact build-time inputs and checksums; `validation/build-app.log` records the builder output. Six active documentation files were subsequently updated solely to replace their obsolete unbuilt-status wording; their current hashes therefore differ from the build-time documentation hashes. The accepted source and builder scripts did not change.

The build script reported completion. Its existing plist update path printed `Set: Entry, ":CFBundleVersion", Does Not Exist` before successfully adding that key; final plist inspection confirms the key and correct value. No application source or builder script was edited.

## Identity and source correspondence

- `CFBundleShortVersionString`: **3.1.0**.
- `CFBundleVersion`: **3.1.0**.
- `CFBundleIdentifier`: **com.johnblattner.grandchronology.v3_1**.
- `Info.plist`: `plutil -lint` passed.
- Executable: arm64 Mach-O.
- The embedded `gc_runner` code object in the retained PyInstaller archive equals a fresh compilation of the accepted source after normalizing only the compilation filename. Normalized bytecode SHA-256: `60fc55da667728fd79c3fd59ede40a362bb3696785f7eb0f231544eb43f81a25`.
- Every staged and retained bundle entry matched: 385 regular files and 16 symbolic links. `validation/bundle-manifest.json` records the complete byte-level file inventory.

## Synthetic runtime validation

The retained release bundle was not launched against the owner's home directory. Its fixed personal-state path has no runtime override. Launching it directly would risk reading the actual Runner state.

A temporary QA bundle was built from the same accepted source with a test-only runtime hook. The hook redirected `Path.home()` to a task-specific temporary directory **before** `gc_runner.py` executed, and intercepted `Tk.mainloop` to exercise the packaged process. The hook was never placed in the retained release bundle. The test executable launched and exited successfully. Its synthetic checks verified the 3.1.0 title, saved model and effort selections, English metadata, Prompt #35 copy with a generated timestamp and closing summary request, and persistence of Prompt #35 progress. Clipboard methods were mocked. The synthetic state and QA bundle lived only in the temporary build tree. The initial QA packaging attempts encountered a user-cache permission error and then a relative-icon path error; an isolated PyInstaller cache and absolute icon path resolved both. `validation/qa-runtime-hook.py`, `validation/qa-build.log`, `validation/qa-run.log`, and `validation/qa-result.json` preserve the reproducible test evidence.

The embedded code was also executed independently in a real Tk instance with a temporary state file and mocked clipboard. That run verified radio controls, approved fields, Prompt #35 preview and copied timestamp, and synthetic progress persistence. See `validation/built-bytecode-gui.txt`.

`make runner-check` passed after the documentation update: source compilation, 29 ordinary unit tests (one opt-in Tk test skipped in that target), path and documentation checks, and synchronized release metadata. See `validation/post-build-runner-check.txt`. Earlier full opt-in GUI and Verifier results remain in `VALIDATION_REPORT.md`.

## Signature and remaining boundary

Strict `codesign` verification passed on the staging bundle and on a clean temporary copy of the retained bundle. It failed on the bundle at its repository `dist` path with `resource fork, Finder information, or similar detritus not allowed`. The staging and retained file trees matched byte for byte, and strict verification passed after excluding the workspace's attached extended attributes in the temporary copy. This matches the documented File Provider behavior observed for the earlier Runner build. The destination-path verification result is a material limitation for later distribution or installation work; no repair or installation was attempted here. Exact command results are in `validation/codesign-check.txt`.

The build product is not notarized. A final installation review would require separate authorization and should validate the installed copy. No direct launch of the unmodified release bundle was performed because the owner required strict isolation from the personal state file. The temporary QA executable provides packaged-process runtime evidence under a synthetic state path.

## Scope and disposition

No actual Runner state was read or modified by Codex. No Draft Runner, archive, transcript, index, public edition, or exporter operation occurred. No Git command, branch change, staging, commit, push, tag, installation, DMG creation, or archival accession occurred. Only the versioned app build product, narrow status corrections in six active documentation files, and records in this existing authorized workspace were created or updated. The temporary build tree was removed after its logs and test evidence were retained here.

## Subsequent installation

Under separate owner authorization, Runner 3.1.0 was installed and verified on September 27, 2026. The status above describes the earlier build-validation checkpoint. See [INSTALLATION_REPORT.md](INSTALLATION_REPORT.md) for the installed bundle, recoverable 3.0.0 copy, signature and file-tree checks, and current disposition.
