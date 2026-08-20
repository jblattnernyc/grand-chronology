# Retry Authorizations

## Corrected-controller retry authorization

Preserve the stopped August 20, 2026 campaign folder unchanged as failed campaign evidence. Authorize a new six-workbook campaign attempt beginning with a completely new preflight. If the preflight passes, create a new campaign directory using the authorized prefix with an operating-system-generated unique suffix.

In the new campaign directory only, correct the controller’s xattr-reading implementation by using the previously proven Darwin-compatible `listxattr` and `getxattr` interface through `ctypes`; do not modify, restore, or manipulate filesystem flags or xattrs. Before any active-workbook write, run syntax validation, read-only xattr smoke tests, and the complete same-inode controller qualification and rollback tests on campaign copies. Preserve the existing failed campaign directory byte-for-byte.

Continue with the original six-workbook active-replacement and installed-state validation campaign only if every new preflight and controller-qualification gate passes. Process the six workbooks sequentially in the originally authorized order. Any further unexpected script, controller, monitor, metadata, package, native Excel, visual, repository, or preservation failure remains a mandatory stop with no retry.

Retain the August 20 Public Edition disposition: for `GC PUBLIC EDITION/.git/info/exclude` only, BSD flags `32832` (`0x8040`) are the authorized baseline. Require every other property and Git mapping to remain exact. Do not access the external active Pages document.

Stop before Git staging, commit, push, tag, GitHub settings changes, archival decisions, or any recovery test.

## Dynamic ancestor-mtime disposition

Preserve both stopped August 20, 2026 campaign folders unchanged as failed campaign evidence:

- `GC EXCEL CONFORMITY RESIDUAL ACTIVE REPLACEMENT AND INSTALLED-STATE VALIDATION - 2026-08-20`
- `GC EXCEL CONFORMITY RESIDUAL ACTIVE REPLACEMENT AND INSTALLED-STATE VALIDATION - 2026-08-20.Q2MEn7`

Authorize another six-workbook attempt beginning with a completely new preflight. If it passes, create a new campaign directory using the same authorized prefix with an operating-system-generated unique suffix.

For `GC ARCHIVE` and `GC ARCHIVE/GC 2026` only, authorize modification-time changes caused solely by creating the new campaign directory and writing authorized evidence inside it. Also authorize the `GC ARCHIVE/GC 2026` directory-size change caused solely by adding that one new directory entry. Record every observed transition; do not restore or manipulate timestamps, flags, xattrs, ownership, permissions, or other metadata.

In the new controller, treat those two ancestor mtimes as authorized dynamic observations rather than static preservation mismatches. Require every other property of those directories to remain exact. No other path or metadata exception is authorized.

Retain all current Public Edition dispositions and require all Public Edition Git inspections to use `GIT_OPTIONAL_LOCKS=0`. Preserve exact cleanliness, HEAD, tracked-entry count, mapping, administrative metadata, and `.git/info/exclude` state.

In the new campaign directory only, carry forward the corrected Darwin `ctypes` xattr implementation and correct the ancestor-mtime monitor logic. Before any active-workbook write, complete syntax validation, read-only xattr smoke testing, and rollback and same-inode controller qualification for all six source/treatment pairs.

Continue the original six-workbook campaign sequentially only if every gate passes. Any other script, controller, monitor, metadata, package, native Excel, visual, repository, or preservation failure remains a mandatory stop without retry.

Stop before Git staging, commit, push, tag, GitHub settings changes, archival decisions, or any recovery test.

## Public Edition administrative-metadata disposition

Preserve the stopped August 20, 2026 campaign folder unchanged. For `GC PUBLIC EDITION` only, accept the following current pre-campaign administrative metadata as the new baseline, superseding the corresponding historical values:

- `.git`: device `16777229`, inode `53560402`, mode `40755`, UID `501`, GID `20`, flags `32768`, size `416`, mtime `1787252440426887098`, ctime `1787252440426887098`, birthtime `1779944687948522752`, and xattr `com.apple.provenance=AQIAgB7PLMtd8pg=`.
- `.git/index`: device `16777229`, inode `67879716`, mode `100644`, UID `501`, GID `20`, flags `32832`, size `19040`, mtime `1787251756116541363`, ctime `1787251764182436995`, birthtime `1787251756112826880`, SHA-256 `51335b0d789f2773b288311af8203b0412b736a1d90db340860f5e125cb412c7`, and the currently recorded `com.apple.macl` and `com.apple.provenance` xattrs.

Retain the existing `.git/info/exclude` disposition, including flags `32832`. Do not restore or manipulate filesystem flags, xattrs, timestamps, or other metadata. Require Public Edition to remain clean at HEAD `dc090d84a4ac6ddfff03df8a7bf72b0113fb89c1`, with 137 tracked entries and mapping SHA-256 `09cf9231ddbab29155f13da75592523b00411771b5754e35233a081efa71c606`.

Run every Public Edition Git inspection with `GIT_OPTIONAL_LOCKS=0` to prevent index refreshes. Begin another completely new preflight. If it passes, create the uniquely suffixed campaign directory and continue the previously authorized corrected-controller and six-workbook campaign. Any further deviation or failure remains a mandatory stop with no retry.

Stop before Git staging, commit, push, tag, GitHub settings changes, archival decisions, or any recovery test.
