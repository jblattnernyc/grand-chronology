# C11 Pilot and Replacement Completion Report

## Executive conclusion

The controlled C11 cohort pilot and the separately authorized replacement gate for `GC TEXT FILES/GC GPT-5.6/GC FIELDS/GC FIELDS.xlsx` are **COMPLETE — PASS** as of August 13, 2026.

The active workbook is byte-identical to the accepted native-Microsoft-Excel treatment at SHA-256 `48dc4d2eb5b2a39d543c98f92e9c102cbdcadd2c247a2374b435ced2e3354a14`. Package, semantic, and native visual validation passed. No archived transcript, unrelated workbook, existing archive record, application, configuration, public-edition file, or other repository file was changed by the workbook operation.

One replacement-time filesystem-metadata deviation occurred: macOS changed the quarantine extended attribute and temporarily exposed a `com.apple.decmpfs` attribute during the in-place content replacement. The gate stopped. Under separate owner authorization, the quarantine attribute was restored to its exact original value without rewriting the workbook; `com.apple.decmpfs` was absent afterward. A later change to `com.apple.lastuseddate#PS` was separately classified by the owner as volatile operating-system-managed metadata for this C11 completion gate only. No workbook or extended attribute was altered under that classification.

This report is a new additive historical record. It does not authorize another workbook, cohort, rollout, cleanup, push, or reuse of the C11 result as a package baseline for a structurally different cohort.

## Authorization and boundary

The owner separately authorized:

1. A temporary-copy-only pilot on the exact C11 source workbook.
2. A native Excel no-op control and a one-save treatment using external AppleScript.
3. A corrected treatment-stage continuation after the first treatment workbook was closed without saving.
4. Replacement of only the exact active C11 workbook after acceptance of the pilot.
5. Restoration of only the original quarantine extended attribute after the replacement gate stopped.
6. Classification of `com.apple.lastuseddate#PS` as volatile for this C11 completion gate only.
7. Creation of this one additive report and a later exact two-file local commit.

The operation did not authorize or perform a push, cleanup, broader rollout, transcript change, SQLite-index rebuild, or modification of an existing archive record.

## Repository and source baseline

| Field | Verified value |
|---|---|
| Repository root | `/Users/john-blattner/Documents/GRAND CHRONOLOGY` |
| Branch | `main` |
| Pre-operation and pre-commit parent | `e60b71ec07f4a60fe9b4c48afb4c9e0c77b3386d` |
| Local `origin/main` before the local completion commit | `e60b71ec07f4a60fe9b4c48afb4c9e0c77b3386d` |
| Active path | `GC TEXT FILES/GC GPT-5.6/GC FIELDS/GC FIELDS.xlsx` |
| Pre-replacement Git object | `5bcf8c09ddbc59c8d6542a2125b81ee58000e7af` |
| Pre-replacement SHA-256 | `2dadc3a1e555b3d0d31af2a8af350f1a201ca50db923c82f2c7e7c03387483fd` |
| Pre-replacement byte count | `5553` |
| Pre-push hook | `.githooks/pre-push`, executable, tracked object `e8e5829f580504cd02cf25865fb989d9154e266b` |

The pre-replacement source matched audit record `WB-037` in `WORKBOOK_MANIFEST.json`. Its exact path was regular, tracked, nonsymbolic, and unique under case-folded, NFC, and NFD comparisons.

## Temporary pilot evidence

The isolated pilot directory was:

`/Users/john-blattner/Documents/GC-C11-PILOT-20260813.aAtvBY`

It was outside the repository, `GC TEXT FILES`, `GC ARCHIVE`, and `GC PUBLIC EDITION`. It remains retained pending separate cleanup authority.

| File | Role | SHA-256 | Bytes |
|---|---|---|---:|
| `C11_SOURCE_BASELINE.xlsx` | Byte-identical source reference | `2dadc3a1e555b3d0d31af2a8af350f1a201ca50db923c82f2c7e7c03387483fd` | 5553 |
| `C11_NO_OP_CONTROL.xlsx` | Native Excel one-save no-op control | `0cf6caaa671909dd314f85da8b2602c4896b97e92ea9480d9476355987a60915` | 9376 |
| `C11_TREATMENT.xlsx` | Accepted native Excel treatment | `48dc4d2eb5b2a39d543c98f92e9c102cbdcadd2c247a2374b435ced2e3354a14` | 9367 |

Excel was initially closed, no workbook lock file was present, no task pane was visible or active, and the two listed legacy Excel add-ins (`ATP.xll` and `Solver.xlam`) reported `installed=false`. The first treatment-stage attempt did not produce an authorized treatment save; the workbook was closed without saving. After separate owner authorization, the treatment resumed with the corrected explicit entire-row AppleScript form and completed exactly one treatment save.

## Authorized treatment

The treatment applied only these native Excel formatting operations:

- Column-width targets, in points: `180`, `70`, `150`, `180`, `240`, and `260` for columns A through F.
- Existing body wrapping preserved across `A3:F19`.
- Row 1 preserved at `24` points.
- Row 2 preserved at `30` points.
- Native entire-row AutoFit applied only to rows 3 through 19.
- Exactly one accepted treatment save.

MUSIC informed the six-column visual targets. Neither MUSIC nor COSMOLOGY served as the package-preservation baseline. Package preservation was evaluated against the C11 source and native no-op control.

## Package comparison

All source, control, treatment, and active packages passed ZIP readability, CRC, XML parsing, and OOXML structural-validity checks.

- The source package contained 8 parts.
- The native no-op control and treatment each contained the same 10-part inventory.
- The active replacement package was byte-for-byte and part-for-part identical to the treatment.
- No duplicate entries, traversal paths, malformed XML, invalid worksheet target, external relationship, unknown content type, unknown package entry, unexplained binary part, Office Script indicator, web extension, task pane, VBA project, macro sheet, dialog sheet, custom XML, external link, connection, query table, embedded package, OLE object, or ActiveX control was introduced.

The control and treatment differed in exactly three package parts:

1. `docProps/core.xml`
2. `xl/workbook.xml`
3. `xl/worksheets/sheet1.xml`

After normalization, the first two differences were limited to the native save timestamp and native revision document identifier. Worksheet differences were limited to:

- Column A stored width changing from `27.5` to `30`, corresponding to the authorized 180-point target.
- Rows 3 through 19 changing from stored `19.75`-point custom heights to native AutoFit results of `14` points without `customHeight`.

The remaining five stored treatment widths were `11.6640625`, `25`, `30`, `40`, and `43.33203125`, corresponding to native read-backs of 70, 150, 180, 240, and 260 points. The control and treatment `xl/styles.xml` and `xl/sharedStrings.xml` parts were identical.

## Semantic validation

Semantic comparison across the source, no-op control, treatment, and active replacement confirmed preservation of:

- One visible worksheet named `Sheet 1 - GRAND CHRONOLOGY - FI`.
- Worksheet order and ID.
- Used range `A1:F19`.
- Merge `A1:F1`.
- The exact six-column schema: `TOPIC`, `DATE`, `TIMESTAMP (ISO 8601)`, `AUTO-GENERATED TITLE`, `CONVERSATION ID`, and `FILE NAME`.
- Every cell reference, displayed value, formula, and stored formula result.
- All 17 Topic values in rows 3 through 19.
- Placeholder-row identity for rows 3 through 19.
- Body wrapping in all six semantic columns.
- Fonts, fills, borders, number formats, protection, and nonauthorized alignment properties after native no-op normalization.
- Hidden-row and hidden-column states, merges, freeze-pane state, worksheet protection, and defined-name inventory.
- Workbook-object inventory.

There were zero formulas and zero stored formula-error values. This is a stored-value and package-preservation result, not a recalculation claim. No Notes column or Notes value was added.

## Native visual validation

Native Microsoft Excel read-back and protected visual review confirmed:

| Property | Result |
|---|---|
| Workbook count during review | 1 |
| Worksheet count | 1 |
| Used range | `A1:F19` |
| Zoom | 100% |
| Column widths | `180`, `70`, `150`, `180`, `240`, `260` points |
| Row 1 height | 24 points |
| Row 2 height | 30 points |
| Rows 3–19 | 14 points each |
| Body wrapping | `true` for `A3:F19` |
| Visible task pane | None |
| Legacy add-ins | `ATP.xll=false`; `Solver.xlam=false` |

The complete used range, six headers, and all Topic values were visible without clipping, hidden text, awkward wrapping, unexplained height, unexpected sheet, or content outside the intended range. The ChatGPT ribbon control was present, but no ChatGPT or Copilot task pane was open.

To prevent another operating-system update to the active workbook's last-used-date metadata, the post-replacement native visual review reopened the accepted treatment copy rather than the active path. The active workbook had already been proven byte-for-byte and package-for-package identical to that treatment. Excel reported the validation copy as `read_only=false`, but its saved state remained `true`; it was closed with `saving no`, Excel quit, and the treatment SHA-256 remained unchanged.

## Replacement and metadata chronology

Immediately before replacement, the active source again matched SHA-256 `2dadc3a1e555b3d0d31af2a8af350f1a201ca50db923c82f2c7e7c03387483fd`. Only the active C11 path was replaced from the accepted treatment bytes. The path, device, inode, ownership, mode, BSD flags, modification time, creation time, provenance, and last-used-date metadata initially remained preserved.

The first post-copy metadata comparison detected:

- `com.apple.quarantine` changed from Base64 `MDI4Mjs2YTc4ZTk2ZTs7` (`0282;6a78e96e;;`) to `MDI4Mzs2YTdkZmVkODs7` (`0283;6a7dfed8;;`).
- `com.apple.decmpfs` temporarily appeared during immediate post-copy inspection.

The gate stopped before package, semantic, or native visual validation. No rollback, repair, staging, commit, push, or cleanup was inferred.

Under separate owner authorization, only `com.apple.quarantine` was restored to Base64 `MDI4Mjs2YTc4ZTk2ZTs7` without rewriting the workbook. After repair:

- The active SHA-256 remained the accepted treatment SHA-256.
- `com.apple.decmpfs` was absent.
- Device, inode, ownership, mode, flags, byte count, modification time, creation time, provenance, and quarantine matched the preserved requirements.
- Package, semantic, and native visual validation then passed.

## Last-used-date classification

The original preserved `com.apple.lastuseddate#PS` value was:

- Hex: `1C05796A000000001B6A323800000000`
- Base64: `HAV5agAAAAAbajI4AAAAAA==`

A later pre-report gate observed:

- Hex: `1E037E6A000000003FB5253B00000000`
- Base64: `HgN+agAAAAA/tSU7AAAAAA==`

The workbook SHA-256, package, fixed filesystem metadata, provenance, and quarantine remained unchanged. The owner therefore classified `com.apple.lastuseddate#PS` as volatile operating-system-managed metadata for this C11 completion gate only and directed that neither the workbook nor any extended attribute be modified. This classification does not apply automatically to another workbook, cohort, pilot, replacement, or future rollout.

## Final active identity and fixed metadata

| Field | Final verified value |
|---|---|
| SHA-256 | `48dc4d2eb5b2a39d543c98f92e9c102cbdcadd2c247a2374b435ced2e3354a14` |
| Bytes | 9367 |
| Device | 16777228 |
| Inode | 66421530 |
| UID:GID | `501:20` |
| Mode | `0644` |
| BSD flags numeric | 64 |
| Modification time, nanoseconds | `1786308974775611365` |
| Creation time | `1786308974.7754712` |
| `com.apple.provenance` | Base64 `AQIAgB7PLMtd8pg=` |
| `com.apple.quarantine` | Base64 `MDI4Mjs2YTc4ZTk2ZTs7` |
| `com.apple.decmpfs` | Absent |
| `com.apple.lastuseddate#PS` | Present; owner-classified volatile for this gate only |

## Repository state and preservation boundary

Immediately before creation of this report:

- The branch was `main` at `e60b71ec07f4a60fe9b4c48afb4c9e0c77b3386d`.
- Only `GC TEXT FILES/GC GPT-5.6/GC FIELDS/GC FIELDS.xlsx` was modified and unstaged.
- The index contained no staged change.
- Excel was closed and no workbook lock file existed.
- The temporary pilot directory and all three pilot files remained present at their verified hashes.
- The tracked pre-push hook remained active and executable.
- No existing archived transcript or existing `GC ARCHIVE` record changed.

The separately authorized local commit is limited to the modified active workbook and this one new additive report, with commit message `Complete C11 workbook conformity pilot and replacement`. The exact resulting commit identifier and the post-creation `make git-check` result are post-record facts and cannot be embedded in the commit without changing its identity. They must be reported separately. No push or pilot-directory cleanup is authorized by this report.

## Completion status

The C11 pilot and replacement are complete and accepted. The result qualifies this exact six-column C11 structure and treatment under the evidence documented here. It does not qualify COSMOLOGY or MUSIC as package baselines, does not authorize treatment of any other workbook, and does not supersede the cohort restrictions and future-authorization requirements in `ROLLOUT_AND_VALIDATION_PLAN.md`.
