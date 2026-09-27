# Grand Chronology Runner 3.1.0 installation report

**Status: INSTALLED, VERIFIED, AND OWNER-ACCEPTED**  
Date: September 27, 2026

## Authorization and result

John Blattner authorized installation of the previously accepted and validated Runner 3.1.0 bundle, with a recoverable copy of the existing 3.0.0 installation and verification before and after replacement. The installed application is `/Applications/Grand Chronology Runner.app`. No application launch was part of this installation; the owner's Runner state was neither read nor modified.

## Preflight and recovery

- The existing installed application was version `3.0.0`, bundle identifier `com.johnblattner.grandchronology.v3_0`, and passed `codesign --verify --deep --strict` before replacement. The application was not running in the available application inventory.
- The installed 3.0.0 app was copied to `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/GC RUNNER BUILDER/dist/Grand Chronology Runner v3.0.0 installed recovery.app` before installation. Its 385 regular files and 16 symlinks matched the prior installation byte for byte, and its version and bundle identifier were checked. A clean temporary copy also passed strict signature verification. This recovery copy remains available at that path.
- Exact and case-only destination collisions were checked. The sole exact `/Applications` destination was the expected 3.0.0 app; the recovery destination did not exist.
- A clean temporary copy of the validated 3.1.0 bundle passed strict signature verification, had `CFBundleShortVersionString` and `CFBundleVersion` `3.1.0`, had bundle identifier `com.johnblattner.grandchronology.v3_1`, and matched the validated build manifest for all 385 regular files and 16 symlinks. The accepted source SHA-256 remained `06a99452eb8e50409a22db82fc6d6accfd3c0bcf7ac1e4c70e509cf096906482`.

## Replacement and verification

The previous installed app was held in task-specific temporary storage while the clean 3.1.0 copy was placed at `/Applications/Grand Chronology Runner.app`. The installation procedure included rollback on verification failure; no rollback was needed. The installed app's version and bundle identifier are `3.1.0` and `com.johnblattner.grandchronology.v3_1`. Its complete regular-file and symlink inventory matches the validated build, and `codesign --verify --deep --strict` passes at the installed path. Launch Services registration returned exit code 0. Runner documentation and release-metadata checks passed after the installation-status update.

The temporary copies used for staging and immediate rollback were removed after the durable 3.0.0 recovery copy and installed 3.1.0 app passed final checks. Installation did not itself test the launched application's interface or clipboard; the accepted source interface and isolated packaged-process behavior were validated earlier in [VALIDATION_REPORT.md](VALIDATION_REPORT.md) and [BUILD_VALIDATION_REPORT.md](BUILD_VALIDATION_REPORT.md). The release bundle was not launched here because it has a fixed personal-state path and the owner prohibited access to actual state.

## Evidence and scope

The machine-readable preflight, original-installation manifest, replacement result, validated-bundle manifest, and final check outputs are in `validation/install-preflight.json`, `validation/installed-3.0.0-recovery-manifest.json`, `validation/installation-result.json`, `validation/bundle-manifest.json`, `validation/install-final-checks.txt`, and `validation/install-final-audit.txt`. The retained 3.1.0 build remains in the Runner builder's `dist` directory.

No application or builder source code, Draft Runner, actual Runner state, archived material, spreadsheet, index, or public-edition file was changed. During Codex's installation workflow, no Git operation, DMG creation, application launch, or archival accession occurred. The existing active workspace remains untracked at its development path, and no private-remote recovery of this workspace is claimed.

## Owner's installed-app acceptance

On September 27, 2026, John Blattner reported launching the installed 3.1.0 GUI application. He confirmed that it opens, retains the accepted radio-button layout, and displays his saved selections. He explicitly accepted the installed application and supplied an example copied from its Prompt #35 control.

The supplied example follows the approved identity, composer-control, General, and Personalization field order. Its local Eastern, RFC 2822, UTC ISO 8601, and Unix timestamp components agree to the second. The example still contains placeholder AI-generated-title and conversation-ID values, so it is evidence of the copy behavior rather than an archival-ready Prompt #35 for an official session. The personal Custom Instructions and profile values in the example are not reproduced here. This is owner-reported live GUI evidence; Codex did not launch the installed app or access the owner's state.

This acceptance does not authorize a DMG, Git operation, Draft Runner work, or archival accession.
