# GC ARCHIVE Backup Policy Clarification

**Date:** September 25, 2026  
**Status:** Owner-directed policy clarification; historical closeout records remain unchanged

The owner directed that the separate external-backup requirement for `GC ARCHIVE` be retired because the tree is tracked in the private Grand Chronology Git repository. The active policy in `GC_GUIDELINES.md`, `AGENTS.md`, `USER_GUIDE.md`, `GIT_RECOVERY.md`, `README.md`, and the repository-owned Grand Chronology skill now reflects that decision.

The September 22 Phase 2 archival completion record states that an independent metadata-preserving backup of `GC ARCHIVE` was required. That statement accurately records the policy then in force; it is not a current requirement. This clarification does not alter the completed archival batch, its checks, or its Git publication record.

The private Git remote provides recovery of archive file contents and paths after an authorized addition has been committed and pushed. Git does not preserve all macOS extended attributes, Finder metadata, immutable flags, or creation timestamps. Project policy no longer requires separate preservation of those metadata for `GC ARCHIVE`; a Git clone must not be described as restoring them. An addition not yet pushed is not protected by the remote.

This clarification does not change backup expectations for untracked Active GC Project Workspaces, `GC PUBLIC EDITION`, or other excluded material that cannot be reconstructed from tracked sources. It does not authorize archive modifications, accession, Git operations, or execution of the P-06 review.
