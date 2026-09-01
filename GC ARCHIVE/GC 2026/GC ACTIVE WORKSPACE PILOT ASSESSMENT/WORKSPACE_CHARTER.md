# Active GC Workspace Pilot Assessment: Workspace Charter

## Administrative Record

| Field | Value |
|---|---|
| Project | Active GC Workspace Pilot Assessment |
| Owner | John Blattner |
| Authorized active path | `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ACTIVE WORKSPACE PILOT ASSESSMENT` |
| Authorization date | September 1, 2026 |
| Workspace class | Active GC Project Workspace |
| Current state | Mutable, untracked, and outside `GC ARCHIVE` |
| Canonical active-source destination | None; this project produces documentation only |
| Anticipated accession year if later authorized | 2026 |

## Purpose

This finite pilot evaluates whether the Active GC Project Workspace and Archival Accession policy provides a practical, preservation-safe environment for revisable project work before historical accession. It also creates a reusable closeout checklist for later Grand Chronology projects.

The pilot is an operational assessment of the workspace lifecycle. It is not an official Grand Chronology research session, an application-development project, a transcript workflow, or an archival accession.

## Authorized Scope

Work is confined to the exact authorized directory. Within it, the project may create and revise:

1. This workspace charter.
2. A policy assessment.
3. A reusable closeout and accession-readiness checklist.
4. A terminal project report.
5. A workspace-local Git exclusion rule needed to keep the active development path outside Git tracking.

The permanent repository and the canonical roots `GC APPS`, `GC TEXT FILES`, and `GC ARCHIVE` may be inspected only as read-only evidence. Read-only Git inspection may be used to establish repository state and confirm exclusion from tracking.

## Prohibited Operations

This authorization does not permit:

- Modification of canonical policy, documentation, application source, transcripts, spreadsheets, index source, or historical archive records.
- Creation of a nested Git repository.
- Movement or copying of this workspace into `GC ARCHIVE`.
- Application of immutable filesystem flags.
- Git staging, committing, pushing, tagging, or remote-configuration changes.
- SQLite reconstruction or another network recovery test.
- Creation of continuing application source.

## Deliverables

| Deliverable | Purpose | Completion criterion |
|---|---|---|
| `WORKSPACE_CHARTER.md` | Establish exact authority, scope, boundaries, and success criteria | Exact path and finite scope are documented |
| `POLICY_ASSESSMENT.md` | Evaluate the adopted lifecycle and safeguards | Strengths, residual risks, and recommendations are evidence-based |
| `CLOSEOUT_CHECKLIST.md` | Provide a reusable closeout and accession-readiness procedure | Procedural stages and separate authorization boundaries are explicit |
| `TERMINAL_REPORT.md` | Record outcome, limitations, preservation purpose, and disposition | Terminal status and next authorized decision are explicit |

The workspace-local `.gitignore` is an operational control, not a substantive deliverable. It deliberately excludes the entire active workspace from ordinary Git discovery. It must be removed during a later, separately authorized closeout immediately before final inventory and archival movement; otherwise it would conceal accession contents from ordinary Git staging. `git add -f` must not be used as a workaround.

## Evidence Base

The assessment uses the following read-only evidence:

- `GC_GUIDELINES.md`, especially “Active GC Project Workspaces and Archival Accession.”
- Root `AGENTS.md` workspace, Git, conduct, and definition-of-done rules.
- `USER_GUIDE.md`, especially section 2A.
- The repository-owned Grand Chronology skill.
- The Git scope and preservation safeguard source and regression tests.
- Commit `3d6a31abc56de82bc3579ed60922160228e35440` and its successful GitHub Actions and network-recovery validation.

## Success Criteria

The pilot succeeds when:

1. The exact authorized directory exists as an ordinary directory, not a symbolic link.
2. All created material is confined to that directory.
3. The directory contains no nested `.git` repository.
4. Git reports no tracked or staged file at the active path, and ordinary Git discovery ignores the workspace.
5. The permanent repository remains clean and its tested commit remains unchanged.
6. The assessment distinguishes procedural safeguards, automated safeguards, and residual operational responsibilities.
7. The terminal report states an explicit disposition and does not imply authority for accession or Git publication.

## Backup and Loss-Risk Treatment

The pilot was performed as one bounded, low-volume documentation phase. No independent backup destination was specified or created under this authorization. Consequently, the private Git remote does not protect this active workspace. If the workspace is retained for further revision rather than promptly reviewed for closeout, the owner should authorize an independent backup appropriate to its value before additional work begins.

## Lifecycle Boundary

Completion of the deliverables ends the authorized assessment work but does not accession the workspace. Owner review and acceptance come next. Closeout revision, archival movement, filesystem protection, Git staging, committing, and pushing remain separate operations requiring their own authority.
