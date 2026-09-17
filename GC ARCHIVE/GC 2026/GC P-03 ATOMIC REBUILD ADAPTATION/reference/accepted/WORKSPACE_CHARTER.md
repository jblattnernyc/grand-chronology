# P-03 synthetic workspace charter

Owner: John Blattner. Authority: the exact P-03 authorization in this Codex task.
Baseline: main at 524f165e1569511ed79ffc9e28462ebada738b73.
Workspace: /Users/john-blattner/Documents/GRAND CHRONOLOGY/GC INDEX SCHEMA 6 AND ATOMIC REBUILD.

This finite phase implements and tests candidate isolation, coordinated publication,
and one recovery generation using invented source files only. Schema 5 and extraction
rules 2026-08-03.1 remain fixed. Canonical integration, production database operations,
actual transcript access, application changes, service control, network access, Git
mutations, archival accession, and backup operations are excluded.

Independent preflight observations: exact repository root, branch, and HEAD matched;
Git porcelain status was empty with optional locking disabled. Workspace components
were ordinary directories with exact case and no symbolic links; the new workspace
had no exact or case-only collision. Its first file was .gitignore containing * and
a newline. git check-ignore confirmed effective exclusion; git ls-files --stage
reported no workspace files. SOURCE_INVENTORY.json records six verified copies and
current runtime versions without opening a production database.

Owner-provided handoff: P-01 is closed and accepted with sampled backup confidence
only. P-02 limited declarative release 0.1.0 is accepted, COMPLETE WITH LIMITATIONS;
its 43 synthetic scenarios are not a production conformance oracle. Neither closed
workspace is inspected. P-02 provenance, disagreements, historical applicability,
missing-value distinctions, component-specific advisory results, Local Ollama
inapplicability, and open-weight experiment preservation remain controlling.
No semantic implementation is inferred from that handoff.

The owner accepts this bounded phase with workspace backup coverage unverified.
The excluded workspace is not protected by private Git history. Synthetic recovery
is on the same local filesystem and is not an independent project backup.
