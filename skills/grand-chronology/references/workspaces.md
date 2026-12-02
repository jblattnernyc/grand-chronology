# Active workspaces and archival accession

Read the complete ACTIVE GC PROJECT WORKSPACES AND ARCHIVAL ACCESSION section of `GC_GUIDELINES.md` before workspace creation, closeout, or accession. Apply its historical-archive and Git boundaries.

### Work in an Active GC Project Workspace

- Require the owner to identify the exact root-level `GC <PROJECT NAME>` path and the finite scope before creating or changing the workspace. The `GC ` prefix does not itself provide authority.
- Distinguish the workspace from the permanent roots `GC APPS`, `GC ARCHIVE`, `GC TEXT FILES`, and `GC PUBLIC EDITION`.
- Keep the active workspace outside `GC ARCHIVE`, mutable only within scope, and ordinarily untracked. Never stage, commit, or push it at the development path. Preserve all unrelated repository and archival boundaries.
- Explain that the canonical Git remote does not back up the untracked workspace. Recommend an owner-approved independent backup or shorter phases when loss would be material, but do not make backup availability or verification a prerequisite for authorized workspace work. Do not create a nested repository or commit unfinished work into `GC ARCHIVE` as a workaround.
- Before closeout, identify the terminal disposition, outcome, limitations, preservation purpose, test results, and any continuing active-source location. Remove credentials, dependencies, caches, bytecode, application bundles, disk images, disposable build products, temporary files, and symbolic links.
- If the project produces continuing application source, incorporate accepted maintainable source into its separately authorized canonical `GC APPS` location before accession. Archived project source is historical evidence, not active source.

### Accession a completed project workspace

- Require separate authority for archival movement. Workspace creation or development authority does not authorize accession or Git operations. Applying and verifying `uchg` on eligible preserved files is covered by the canonical standing owner authorization after verified placement.
- Use the year of closeout and accession for the exact destination `GC ARCHIVE/GC YYYY/GC <PROJECT NAME>`. Confirm the accepted source, destination, inventory, terminal status, owner acceptance, and absence of exact or case-only collisions before moving anything.
- Move the complete accepted folder once. Do not leave competing active and archival copies. Stop on ambiguity, an existing destination, a symbolic link, an ineligible artifact, an inventory mismatch, or a destination outside the approved year directory.
- After verified placement, treat the folder as immutable immediately. Apply and verify `uchg` on eligible preserved files under the standing owner authorization, preserving bytes and other flags. Keep shared directories available for additions and preserve existing directory protections. If separately authorized, stage only the intended new archive addition, run `make git-check`, commit, push, and verify the exact result.
- Never revise an accessioned folder. Handle later work through a separately authorized successor workspace, additive erratum or addendum, revised assessment, or canonical active-source maintenance.

