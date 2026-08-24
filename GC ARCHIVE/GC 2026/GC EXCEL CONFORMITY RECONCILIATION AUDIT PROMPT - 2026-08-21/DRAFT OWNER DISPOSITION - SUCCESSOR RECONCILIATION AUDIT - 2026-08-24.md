# Draft Owner Disposition — Successor Excel Conformity Reconciliation Audit

**Date prepared:** August 24, 2026  
**Owner:** John Blattner  
**Status:** DRAFT FOR OWNER REVIEW — NOT OPERATIONAL AUTHORITY  
**Subject:** Authorization framework for one clean successor execution after the mandatory August 22 audit stop

## 1. Draft status and effect

This document is an additive draft for owner review. It does not authorize Codex or another agent to execute a successor audit, create another audit-evidence directory, open Microsoft Excel, control an application, modify a workbook, revise a specification, stage or commit a Git change, or perform any other operational step.

The owner must issue an explicit later approval before this draft may serve as operational authority. Until that approval, the August 22 audit remains stopped and no audit continuation or retry is authorized.

## 2. Controlling records

If later approved, this disposition would govern one new successor audit together with the following records:

1. `GC EXCEL CONFORMITY RECONCILIATION AUDIT - CODEX EXECUTION PROMPT - 2026-08-21.md`
2. `OWNER DISPOSITION - UNIFORM HISTORICAL ST_DEV TRANSITION - 2026-08-22.md`
3. The complete stopped audit directory:
   - `/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC ARCHIVE/GC 2026/GC EXCEL CONFORMITY RECONCILIATION AUDIT - 2026-08-22.CGbYLf`
4. Its controlling stop record:
   - `FAILURE_RECORD.json`

The original execution prompt and August 22 device disposition would remain controlling except where this later-approved disposition expressly authorizes a clean successor execution and corrects the two identified inspection-method defects. No other requirement, preservation control, or stop boundary would be waived.

## 3. Preservation of the stopped audit

The stopped August 22 audit is historical failure evidence. A successor execution must not modify, overwrite, rename, move, delete, repair, normalize, rerun, import, or execute any file inside that directory. This prohibition includes its Python utilities, state record, structural evidence, summaries, preservation checkpoints, and failure record.

The successor audit may read and cite the stopped audit solely to document why the prior run stopped. Its generated structural classifications are not controlling workbook findings because the root-package relationship resolver was defective. Its second preservation checkpoint is not a valid xattr comparison because that checker could not invoke an xattr-reading interface.

Before any successor work, require a deterministic inventory of the entire stopped audit directory, including all files and directories, with path, type, byte count, SHA-256 for regular files, fixed filesystem metadata, and extended attributes. Preserve that inventory as successor evidence and require the stopped directory to remain exact at every successor preservation checkpoint.

## 4. Nature of the authorized successor

If later approved, this disposition would authorize exactly one new audit execution from the beginning. It would not be a continuation, resumption, or retry within the stopped directory.

The successor must:

1. Use a new `mktemp -d` directory under `GC ARCHIVE/GC 2026` with a distinct successor-audit prefix, the actual execution date, and an operating-system-generated random suffix.
2. Reperform every governing-evidence review, preflight gate, workbook inventory, structural comparison, native no-save review, screenshot inspection, disposition analysis, and final preservation gate required by the original execution prompt.
3. Treat prior observations only as historical leads. Do not carry forward a prior `PASS`, `FAIL`, native result, visual result, or disposition without independently reproducing the required successor evidence.
4. Stop without retry on any successor operational failure or unresolved discrepancy.

The new directory would be the only additional repository root created by the successor execution. The preexisting prompt directory and stopped August 22 audit directory must be recognized as authorized preexisting untracked roots during successor preflight. After successor-directory creation, exactly those two preexisting roots and the one new successor root may appear as untracked repository roots unless another independently authorized and fully reconciled repository change exists.

## 5. Mandatory inspector qualification before successor-directory creation

Before creating the successor audit-evidence directory, the executing agent must qualify newly written read-only inspection utilities in a program-owned temporary directory outside the repository. The stopped utilities must not be copied, edited, imported, or executed.

The qualification must use fresh, hash-verified temporary copies and may not open Microsoft Excel. It must establish all of the following:

1. ZIP readability and CRC validation operate without writing to a workbook.
2. Every XML and relationship part is parsed read-only.
3. OPC relationship targets are resolved relative to the source part as required by the package model.
4. For `_rels/.rels`, the relationship source is the package root. A relative target such as `docProps/app.xml`, `docProps/core.xml`, or `xl/workbook.xml` must therefore resolve to that root-relative package member, not beneath `_rels`.
5. For a part relationship such as `xl/_rels/workbook.xml.rels`, targets are resolved relative to `xl/workbook.xml`; for example, `worksheets/sheet1.xml` resolves beneath `xl`.
6. Leading-slash package targets, dot segments, percent encoding, external targets, and traversal attempts receive explicit, standards-consistent handling.
7. A relationship is reported missing only when its correctly resolved internal package target is genuinely absent.
8. The resolver passes fresh-copy tests against at least:
   - one accepted native-Excel treatment using relative root relationships;
   - one original-source package using a leading-slash workbook target;
   - the high-risk excluded workbook, without weakening its exclusion; and
   - deterministic positive and negative relationship-resolution fixtures created only in the external temporary directory.
9. The qualified inspector produces results consistent with direct ZIP member inspection for every qualification copy.

Any qualification failure requires safe removal of only the program-owned external temporary directory, a concise report to the owner, and a stop before creation of a successor audit directory. No in-place correction-and-rerun cycle is authorized after a qualification failure.

After successful qualification, calculate the inspection utility's byte count and SHA-256. Copy those exact qualified bytes into the newly created successor audit directory, verify exact identity, and do not modify the utility during the successor execution.

## 6. Mandatory xattr-reader qualification

The successor must not depend on Python `os.listxattr`, because the Python runtime used during the stopped audit did not expose that interface.

Before successor-directory creation, qualify an explicitly read-only xattr method based on the system `/usr/bin/xattr` executable. Require:

1. Verification that `/usr/bin/xattr` exists and is executable.
2. Read-only enumeration of every attribute name.
3. Read-only retrieval of each exact binary attribute value and deterministic base64 encoding for comparison with the controlling historical baseline.
4. Correct handling of spaces and other ordinary characters in absolute paths.
5. A successful comparison against a representative set of files and directories from the exact 618-path population.
6. Zero attribute-read errors, omitted attributes, duplicate attribute names, or undecodable values.
7. No `xattr` option or command capable of writing, deleting, clearing, or replacing an attribute.

Any xattr qualification failure requires the same pre-directory stop. Do not infer equality from path count, device identity, Git status, or absence of an error message.

## 7. Fresh successor preflight

After both inspectors qualify, rerun the original preflight from the beginning before creating the successor audit directory. In addition to the original gates, require:

1. Exact repository root, branch, revision, index, worktree, and remote-tracking identity under the original no-network rule.
2. Exact recognition of the prompt directory and the stopped August 22 audit directory as the only authorized preexisting untracked roots.
3. Exact hashes for the two original controlling prompt records and the later approved successor disposition.
4. Exact preservation of the complete stopped audit directory against its newly established read-only inventory.
5. Complete 45-workbook accounting, uniqueness, regular-file status, absence of locks, and recognized identity relationships.
6. Exact hash identity for all controlling source and accepted-treatment evidence.
7. Exact 618-path reconciliation under the August 22 device disposition: historical `st_dev` `16777229`, current uniform `st_dev` `16777228`, and no other permitted difference.
8. Successful read-only xattr comparison for all 618 paths using the qualified `/usr/bin/xattr` method.
9. Microsoft Excel closed and no workbook lock present.
10. No change to an archived transcript, `GC PUBLIC EDITION`, active workbook, accepted treatment, prior campaign, or historical fingerprint.

If any preflight gate fails, do not create the successor audit directory and do not open Microsoft Excel.

## 8. Structural and semantic audit boundary

After successful preflight and successor-directory creation, use the exact qualified inspector sequentially across the full authoritative population. Retain the original requirements for source-treatment-active comparison, package and relationship inventory, worksheet identity, exact values and formulas, schema, merges, freeze panes, hidden states, defined names, risks, widths, wrapping, row heights, and effective styles.

Require an immediate stop before native Microsoft Excel if:

1. Any package fails correctly implemented ZIP, CRC, XML, content-type, or relationship validation.
2. Any accepted treatment hash differs.
3. Any active workbook has an unexpected identity.
4. Any source-to-treatment semantic difference is unexplained.
5. Any risk feature is introduced or omitted contrary to controlling evidence.
6. Any treatment deviates from its approved cohort specification.
7. The qualified utility changes, its hash differs, or its output cannot be reproduced deterministically.

## 9. Native Microsoft Excel boundary

Native Excel work remains governed by the original execution prompt. Before controlling Excel, the executing agent must apply the complete `computer-use:computer-use` skill instructions.

The successor must never open an active workbook or existing evidence workbook directly. It must open only one fresh, hash-verified external temporary copy at a time, save zero times, close without saving, quit Excel after each controlled sequence, verify the post-readback hash, confirm no lock remains, and directly inspect every persistent screenshot.

This disposition would not authorize installation, removal, activation, deactivation, or reconfiguration of an add-in, task pane, Excel preference, AutoSave setting, or other application state. If the required safe state cannot be established without changing a setting, stop.

## 10. Required successor deliverables

The successor must produce every deliverable required by the original prompt, with complete 45-workbook accounting and a readable report. It must also include:

1. `INSPECTOR_QUALIFICATION.json`
2. `XATTR_READER_QUALIFICATION.json`
3. `STOPPED_AUDIT_PRESERVATION_BASELINE.jsonl`
4. Successor preservation checkpoints that reconcile the stopped audit as well as the original protected populations.
5. A clear statement that the August 22 structural results were invalidated by an audit-utility defect and were not carried forward as workbook findings.

## 11. Excluded authority

This draft and any later approval based on it would not authorize:

- Modification of any active workbook.
- Installation of any accepted treatment.
- Regeneration of any treatment.
- Revision or adoption of a formatting specification.
- Editing, execution, cleanup, or deletion of the stopped audit.
- Modification of an existing campaign, fingerprint, report, prompt, transcript, workbook, public-edition path, application, or configuration.
- Git add, staging, commit, push, pull, fetch, tag, branch change, remote change, or GitHub-settings change.
- A recovery test or network operation.
- Reuse of this authority for a second successor execution.

## 12. Final stop boundary

Even after a successful successor audit, stop before every workbook treatment, replacement, specification revision, Git operation, cleanup, archival disposition, or external transmission. Report the evidence and await a separate owner decision.

If the owner later approves this framework, the approval should identify this exact file by path and SHA-256 and authorize one successor execution under its complete terms. Approval of this framework must not be inferred from a request to review, revise, summarize, or discuss the draft.
