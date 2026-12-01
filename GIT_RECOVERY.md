# Grand Chronology Git Recovery Guide

## Purpose

This guide defines the deterministic procedure for testing whether the canonical Grand Chronology Git repository can restore its tracked scholarly core. It covers Git and GitHub recovery validation only. It does not configure, schedule, or test storage for material outside the private Git repository.

The canonical remote is:

```text
https://github.com/jblattnernyc/grand-chronology-private.git
```

The default and protected-by-procedure branch is `main`.

## Recovery Boundary

A successful clone restores the canonical methodology, project documentation, repository-owned Codex skill source, application and active-builder source, append-only historical evidence under `GC ARCHIVE`, the owner-designated active private Draft Runner source, archived transcripts, spreadsheet indexes, and reproducible SQLite index source tracked by the private repository.

The following paths are deliberately absent from a recovery clone:

- `GC PUBLIC EDITION/`
- Active GC Project Workspaces, which remain untracked at their root-level development paths
- `GC TEXT FILES/GC INDEX/gc_text_files.sqlite`
- Downloaded models, dependency folders, application build products, historical builder snapshots, generated reports, and Autorunner `outputs/runs` directories

The excluded local trees remain outside this Git recovery procedure. `GC PUBLIC EDITION` also retains its own independent Git history. The generated SQLite database is reconstructed from tracked transcripts, schema, builder source, and extraction rules.

Committed and pushed `GC ARCHIVE` files are restored by a clone and verified through a separate SHA-256 manifest comparison. A separate external backup of `GC ARCHIVE` is not required by project policy. Git does not preserve all macOS extended attributes, Finder metadata, immutable flags, or creation timestamps, and no metadata-preserving backup of this tree is required; a successful Git recovery proves tracked content recovery, not metadata-complete restoration. Unpushed archive additions are outside the remote recovery boundary. Under the owner-confirmed standing rule of October 23, 2026, apply and verify `uchg` on eligible preserved files after validating a retained clone or restoration; see `GC_GUIDELINES.md`, FILESYSTEM PROTECTION OF PRESERVED RECORDS. Disposable recovery-test clones are excluded so their authorized temporary lifecycle remains intact. This does not authorize clearing protections on existing preserved records.

The clone restores `skills/grand-chronology`, including `SKILL.md` and `agents/openai.yaml`, but it does not recreate the local discovery link at `~/.codex/skills/grand-chronology`. Recreate that link explicitly through the post-clone procedure in `USER_GUIDE.md`. The recovery utility must not create or modify personal Codex configuration under the user's home directory.

## Current Protection Model

The private repository's current GitHub plan does not provide the planned server-side protection for `main`. GitHub Actions validates pushes after they occur, but it cannot prevent an unauthorized or defective update from reaching an unprotected branch.

The tracked `.githooks/pre-push` hook therefore provides the local fallback. Git does not activate a tracked hook automatically after cloning. Every clone must run the following command before it is permitted to push `main`:

```bash
make git-hooks-install
```

The hook rejects deletion and non-fast-forward updates of `main`, rejects changes to existing archived transcripts and tracked historical-archive records, scans committed content for high-confidence credential patterns, and runs the complete project and SQLite validation before a push. The scope check also rejects tracked noncanonical root-level `GC ` project workspaces, archive content outside `GC YYYY` year directories, case-only tracked-path collisions, archive symbolic links, and ineligible dependencies, caches, bytecode, and application build products. New completed project folders remain eligible only as additions under an approved `GC ARCHIVE/GC YYYY` destination. Thirteen exact reviewed public-source URL fragments are approved by SHA-256 digest. A separately classified historical-evidence exception permits one reviewed AWS identifier only in its exact archived path and exact file-content SHA-256; it is not a general credential or file exemption. Scans hash the selected Git blob, never the working copy, and fail if staging changes during a staged scan. All other unapproved matches remain blocked. The hook can protect only clones in which it has been activated.

## Automated Recovery Test

Run the complete recovery test from a clean, synchronized `main` checkout:

```bash
make recovery-test
```

The default expectation is `private`. Use it during preparation for the conversion selected on December 1, 2026. After an authorized change to public visibility, use the following command for an authorized recovery test against the same canonical remote:

```bash
make recovery-test RECOVERY_EXPECTED_VISIBILITY=public
```

The direct Python option is `--expected-visibility private|public`. A mismatch or missing visibility field stops validation before cloning. The option defines the required state for that run. Only a separate GitHub operation can change the actual visibility.

Prerequisites:

- Git
- Python 3
- GNU Make
- GitHub CLI authenticated with read access to the canonical repository and its workflow runs
- The project validation dependencies already required by `make check` and `make index-rebuild-check`
- Network access to GitHub

The command performs the following operations:

1. Confirms that the source checkout is on `main` and that `HEAD`, the local `origin/main` reference, and the live remote `main` commit agree.
2. Confirms that GitHub’s visibility and private-status fields both match the expected visibility, that `main` is the default branch, and that the workflow result for the exact recovery commit succeeded.
3. Verifies that the source checkout contains no archived-transcript or tracked historical-archive changes.
4. Creates a uniquely named, program-owned temporary directory through Python's `TemporaryDirectory` interface.
5. Clones only `main`, without tags, into that temporary directory.
6. Runs Git object-integrity and repository-scope checks.
7. Confirms that excluded trees and the generated SQLite database are initially absent.
8. Generates separate SHA-256 manifests for all tracked archived transcripts and `GC ARCHIVE` files and compares the source and clone byte-for-byte.
9. Activates the tracked pre-push hook and simulates its `main` deletion and non-fast-forward rejection paths without contacting or modifying the remote.
10. Runs `make check`, `make index-rebuild-check`, and `make git-check` in the clone.
11. Confirms SQLite integrity, required build metadata, dynamic session counts, and agreement between database checksums and transcript checksums.
12. Confirms that validation changed no archived transcript, tracked historical-archive record, or other tracked file and that the clone remains clean.
13. Removes the program-owned temporary directory after success or failure.

The utility reports current file and session counts, but it does not hardcode them as permanent requirements. The inventory is expected to grow as new sessions are added through the official workflow.

## Authorized Implementation Testing

The normal recovery test requires a clean source checkout. During an explicitly authorized local implementation that must be validated before commit, non-transcript source changes may be permitted with:

```bash
make recovery-test RECOVERY_ALLOW_SOURCE_CHANGES=1
```

This mode does not permit transcript or historical-archive working-tree changes. The utility requires all working archived transcripts and tracked `GC ARCHIVE` files to match the remote baseline, and it reports that authorized non-preservation source changes were present. Commit and synchronize an explicitly owner-authorized Draft Runner update before running the network recovery test from a clean checkout. This mode must not be used to conceal unreviewed preservation additions or modifications.

## Manual Clean-Clone Procedure

If the automated utility cannot be used, perform the core recovery procedure manually in an operating-system-created temporary directory:

```bash
git clone --branch main --single-branch --no-tags \
  https://github.com/jblattnernyc/grand-chronology-private.git \
  grand-chronology-private
cd grand-chronology-private
make git-hooks-install
make check
make index-rebuild-check
make git-check
git status --short
```

The final Git status must be clean. The locally generated `gc_text_files.sqlite` database must exist and remain ignored. A manual procedure does not replace transcript or historical-archive manifest comparison when another trusted copy is available.

## Interpreting the Result

A successful automated test reports:

- Verified repository visibility matching the expected value
- Exact tested commit
- Dynamically discovered tracked-file and transcript counts
- Identical transcript SHA-256 manifests
- Dynamically discovered historical-archive file count
- Identical historical-archive SHA-256 manifests
- Successful SQLite reconstruction and integrity
- Successful hook activation and guard simulations
- Successful project and Git checks
- Successful GitHub Actions status for the tested commit
- Clean clone status
- Confirmed temporary-clone removal

Any failed requirement makes the command return a nonzero status. The remote repository is never committed to, pushed to, tagged, or reconfigured by the recovery utility.

## Safety Guarantees

The recovery utility must:

1. Use subprocess argument lists without a command shell.
2. Accept only the configured canonical GitHub HTTPS repository URL and reject credential-bearing URLs.
3. Avoid printing tokens, credential-helper output, environment secrets, or URL user information.
4. Create its own temporary directory and never accept an arbitrary cleanup target.
5. Never call `rm -rf`.
6. Never modify the primary source repository.
7. Never modify, overwrite, rename, move, or delete archived transcripts or tracked historical-archive records.
8. Never commit, push, create tags, or modify GitHub settings.
9. Remove the temporary recovery directory after either success or failure.

Network-independent regression tests exercise these safety rules during ordinary `make check`. The actual network recovery clone remains an explicit `make recovery-test` operation.
