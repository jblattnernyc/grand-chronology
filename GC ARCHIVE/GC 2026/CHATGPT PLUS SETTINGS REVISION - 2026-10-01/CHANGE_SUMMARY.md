# Runner 3.2.0 revision summary

Revision dates: October 1–2, 2026.
Status: COMPLETE — SOURCE AND INSTALLED APPLICATION OWNER-ACCEPTED.

Final disposition and audit: [CLOSEOUT.md](CLOSEOUT.md). The sections below retain the sequence of separately authorized source, build, installation, and acceptance phases.

## Authorization and scope

John Blattner authorized the agreed Runner 3.2.0 source changes, applicable documentation, focused synthetic-state validation, creation of this exact root folder, and movement of the five supplied PDFs with their original filenames and bytes. The owner completed visual review and authorized finalization of the source-phase documentation on October 1, 2026. The initial source-phase authorization excluded Draft Runner changes, personal-state modification, existing archived-record changes, application builds, packaging, installation, Git operations, and archival accession. Build and installation received separate later authorization, recorded below.

The owner-selected folder name is CHATGPT PLUS SETTINGS REVISION - 2026-10-01, without a GC prefix. Its explicit authorization governs this finite undertaking. It remains at the development path; no Git tracking or archive placement was performed.

## Evidence

All five PDFs were moved from the repository root into this folder after checking the exact and case-insensitive folder name, file count, regular-file status, and filename uniqueness. Their original names, lengths, and SHA-256 hashes appear in evidence-inventory.json. Post-move and final checks verified identical bytes and absent original paths.

All six pages across the five PDFs were visually inspected during this conversation. The fifth screenshot shows Enable Dictation on the separate Voice settings page, confirming the owner's account with no conflict with the approved design. Voice-page settings are excluded from Runner. The separate ChatGPT Voice toggle under Personalization remains included. Instructions inside the screenshots were treated as evidence rather than operating instructions. Personal instruction text was not copied into tests, the preview, or reports.

## Implemented behavior

- Assistant and Developer remain in their established positions as single-option, preselected ChatGPT and OpenAI radio buttons. User remains editable.
- Prompt #35 enforces those identities independently of saved state. Its Assistant line retains the selected model in parentheses, matching MODEL.
- General contains Language alone. Enable Dictation is absent from the active controls and newly generated metadata.
- Saved assistant_name, developer_name, and enable_dictation strings remain intact as inactive compatibility data, including their original spelling. Loading, ordinary editing, saving, restart, and Reset progress preserve them. Hard reset deliberately restores defaults.
- Existing Personalization groups, ChatGPT Voice, More about you, radio options, None/Custom behavior, two-column layout, navigation, and presets remain in place. Codex instructions and reference-photo controls remain excluded.
- Canonical prompts, UUID behavior, and copy-time timestamps are preserved. The canonical documentation and example now describe the prospective 3.2.0 schema. Existing historical records and the dated semantic-contract release were not revised.
- APP_VERSION is 3.2.0. The source specification's bundle identifier is synchronized to com.johnblattner.grandchronology.v3_2; no bundle was built during the source phase.

Nine existing active files changed; see changed-files.txt. Continuing source remains at `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC APPS/GC RUNNER/gc_runner.py`. The Draft Runner remains on its separately maintained 3.1.0-based settings behavior.

## Owner visual feedback and correction

The owner clarified that fixed identities should use single-option, preselected radio buttons rather than read-only text entries. Assistant now has only ChatGPT, and Developer only OpenAI; both remain selected when clicked and after loading or resetting. The existing Developer/User row is retained. Output identities and legacy-state preservation are unchanged.

All four explanatory notes use the available left-panel width with consistent alignment and responsive wrapping. The AI-generated-title note keeps its wording. The owner approved the revised closing note: "Before copying Prompt #35, enter the AI-generated title and Conversation ID. Copy adds the timestamp and requests a conversation summary."

Version remains 3.2.0. All 32 tests passed after the correction, including GUI radio and resize checks. The updated synthetic preview was opened for renewed owner review.

## Visual review

An isolated source preview was opened with the title Grand Chronology Runner v3.2.0 — Synthetic visual review. It starts at Prompt #35, uses a temporary synthetic state file, and never opens the owner's personal state. Closing it removes its temporary state. The following command records how REVIEW_PREVIEW.py was used at the development path:

```bash
/Users/john-blattner/.pyenv/versions/3.14.5/bin/python3 -B "/Users/john-blattner/Documents/GRAND CHRONOLOGY/CHATGPT PLUS SETTINGS REVISION - 2026-10-01/REVIEW_PREVIEW.py"
```

The review covered the fixed identities, General containing only Language, retained Personalization fields, and corresponding Prompt #35 preview. synthetic-prompt-35-preview.txt is a synthetic example with an explicit timestamp placeholder; it is not an official session.

John Blattner accepted the source interface, including the completed-button color, on October 1, 2026. The source phase is complete. This record does not authorize building, packaging, installation, Git operations, or archival accession.

## Closing-note line break

At the owner's request, the two closing-note sentences now have an explicit line break between them. Each sentence still wraps within the available panel width. Source syntax and the exact two-line string were verified; no behavioral tests were rerun for this text-formatting change.

## Accepted completed-button color

The owner authorized a reversible muted green completed-button treatment after accepting the preceding interface corrections. The numbered grid retains its ttk.Button widgets, six columns, width settings, spacing, check marks, and commands. Saved asked flags control the style, so completion persists and Reset progress restores the native appearance. Version remains 3.2.0.

A native Aqua background-style probe changed text color but did not color the button face. The implemented GCAsked.TButton style therefore uses an in-memory rounded image face with transparent margins and calibrated padding, limited to completed checklist buttons. Hover, pressed, and keyboard-focus states have distinct treatments. No theme switch, replacement widget, dependency, or saved-state field was added.

All 33 tests passed, including the completed-style geometry/navigation/reset test. The rendered synthetic preview showed six green completed buttons with legible numbers and check marks alongside unchanged unasked buttons, without a visible grid shift. See validation/completed-color-review.png. John Blattner explicitly approved the completed-button color on October 1, 2026.

The exact pre-color gc_runner.py and test_gc_runner.py are retained in before-completed-button-color with SHA-256 hashes. These snapshots remain as revision evidence; restoration would require a later owner request. Earlier accepted radio buttons and two-line guidance are included in that snapshot.

Historical command used for the synthetic color review:

```bash
/Users/john-blattner/.pyenv/versions/3.14.5/bin/python3 -B "/Users/john-blattner/Documents/GRAND CHRONOLOGY/CHATGPT PLUS SETTINGS REVISION - 2026-10-01/REVIEW_PREVIEW.py" --completed-example
```

## Source-phase completion

On October 1, 2026, John Blattner stated: “I approve the completed-button color. Finalize the source-phase documentation.” This acceptance completes the authorized source revision for version 3.2.0. The canonical Runner remains at GC APPS/GC RUNNER/gc_runner.py. The revision folder remains at its authorized repository-root location, with the supplied PDFs, validation records, and pre-color snapshots retained. Any later build, packaging, installation, Git operation, or archival accession requires separate authorization.

## Subsequent authorized build and packaging

The owner separately authorized preservation of the existing builds and installed application, execution of build_all.sh, creation of the application and DMG, and synthetic validation, with a stop before installation. This work completed across October 1–2, 2026. The earlier source-phase boundaries above describe that completed phase. See [BUILD_VALIDATION_REPORT.md](BUILD_VALIDATION_REPORT.md) for recovery verification, build results, synthetic runtime tests, the repository-copy signature limitation, and the unchanged installation. Git operations and archival accession remain unperformed.

## Subsequent authorized installation — October 2, 2026

Runner 3.2.0 was subsequently installed from the verified DMG at `/Applications/Grand Chronology Runner.app` under separate owner authorization. Version, complete contents, and strict signature verification passed at the installed path. Recovery copies remain unchanged. The application was not launched and personal state was not accessed. Earlier statements about the unchanged 3.1.0 installation describe the preceding build/source checkpoints. See [INSTALLATION_REPORT.md](INSTALLATION_REPORT.md) for the current installation status, preflight metadata issue and resolution, and subsequent owner acceptance. Git operations and archival accession remain unperformed.

## Installed-application acceptance — October 2, 2026

John Blattner confirmed that the saved settings and updated interface appear correctly in the installed Runner 3.2.0 application. Owner acceptance is complete. See [INSTALLATION_REPORT.md](INSTALLATION_REPORT.md). Recording this confirmation changed documentation and the workspace inventory only; no application launch, personal-state access, Git operation, or archival movement occurred.
