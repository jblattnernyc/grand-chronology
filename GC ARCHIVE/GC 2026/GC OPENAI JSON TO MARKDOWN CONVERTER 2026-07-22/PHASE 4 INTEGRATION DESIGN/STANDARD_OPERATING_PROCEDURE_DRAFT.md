# Draft Standard Operating Procedure

## Status and Preconditions

This SOP is a proposed future procedure. It must not be used operationally until the methodology and production applications are separately authorized. All processing occurs locally and outside `GC TEXT FILES` until final target-specific authorization.

Required preconditions are an official 35-prompt session, an exact conversation ID, an unmodified official OpenAI export ZIP, an approved production converter/stager version, and a new empty staging destination.

## Procedure

1. Complete the conversation and Prompt #35 through the Runner-guided workflow.
2. Copy the exact conversation ID into the session custody record. Also record title, topic, and completion date for corroboration.
3. Request the official OpenAI data export. Do not use Superpower Markdown for archival production.
4. Save the received ZIP under a unique, nonoverwriting name in the approved preservation-master location.
5. Compute SHA-256 and record byte size before extraction. Run a complete ZIP integrity test.
6. If either check fails, stop and record `SOURCE_PACKAGE_INTEGRITY_FAILURE`.
7. Extract into a new read-only working-evidence directory outside `GC TEXT FILES`. Retain an extraction-member inventory and tool version.
8. Invoke the approved staging utility with the explicit ZIP path, extraction path, exact conversation ID, and a new package destination.
9. Require exactly one matching ID. Confirm title, Prompt #1, and Prompt #35 are consistent with the intended session.
10. Permit the utility to construct only a new atomic staged package. Never provide an existing directory or a protected destination.
11. Interpret the terminal result:
    - `READY`: proceed to fidelity review.
    - `QUARANTINE`: retain only as diagnostic evidence outside `GC TEXT FILES`; do not request archive acceptance.
    - `REFUSED`: retain the refusal receipt; do not create or manually assemble a transcript package.
12. For READY, reverify the manifest, Markdown, and sidecar checksums.
13. Review every citation category count. The count must be zero. Do not search for or supply a missing URL.
14. Review every visible asset. Confirm pointer, original and export filenames, declared and detected media types, header signature, full decoder result, sidecar relative path, byte size, and source/destination checksums.
15. Open the Markdown and confirm the intended beginning, ending, role order, Prompt #35, and absence of obvious truncation or unresolved internal markers. Do not edit the file.
16. Run the Grand Chronology Verifier on staged `transcript.md` as a separate check. Export the complete JSON result outside `GC TEXT FILES`.
17. Confirm the Verifier `source_sha256` equals the manifest Markdown SHA-256.
18. Require Verifier `PASS`. Separately require `timestamp_convention_status: current` for a new official session.
19. Record factual-review status separately as `NOT_REVIEWED`, `REVIEW_IN_PROGRESS`, `REVIEWED_NO_MATERIAL_ISSUE_FOUND`, or `MATERIAL_ISSUE_IDENTIFIED`. Do not derive it from PASS.
20. Derive the proposed filename from Prompt #35 Eastern Time and the approved topic slug. Check that the final path does not exist.
21. Select the model-generation and topic or supplementary classification. Record the basis.
22. Prepare the exact spreadsheet values without opening the workbook for editing.
23. Complete and sign the manual review record, including all reviewed checksums.
24. Request explicit archive-placement authorization naming the staged checksum and absolute destination.
25. Request explicit spreadsheet authorization naming the workbook and exact proposed row.
26. If either authorization is absent, stop. Retain the staged package unchanged.
27. Under archive authorization, create the new final transcript through the approved no-overwrite placement mechanism and immediately verify its checksum.
28. Record the final path and checksum. From this point, treat the transcript as immutable.
29. Under spreadsheet authorization, add the approved row without changing unrelated workbook content or style.
30. If the spreadsheet step fails, retain the transcript unchanged and open an additive reconciliation record.
31. Finalize the evidence-unit inventory and reverify all checksums.
32. Archive or disable the live ChatGPT conversation according to the user's account practice only after identity and export evidence are secured.

## Prohibited Actions

- Selecting by title or approximate text.
- Editing official JSON, the ZIP, extracted assets, staged Markdown, or a completed manifest.
- Searching for or inferring citation URLs.
- Omitting, repairing, converting, substituting, or reconstructing assets.
- Treating converter EXACT as Verifier PASS or PASS as factual accuracy.
- Writing a transcript or spreadsheet without explicit authorization.
- Repairing, renaming, moving, or deleting an existing archived transcript.
- Reusing a fixed pilot destination or overwriting a completed package.

## Completion Record

The terminal record must state the conversation ID, ZIP checksum, converter identity, package status and checksum, Verifier result and source checksum, timestamp status, manual reviewer and date, factual-review status, authorization identifiers, final transcript path and checksum, spreadsheet workbook and row identity, and evidence-unit location.
