# Targeted diagnostic decisions

- Owner authority: preserve four pre-repair sources; repair diagnostic harness; run focused readiness and then one compatibility attempt if readiness/resource checks permit.
- Independent preflight: exact repository identity and clean Git status; no preservation destination collision.
- Preservation: four source copies and inventory added under reference/pre-repair-source/. Existing packages remain unchanged.
- Implementation: bounded V2 journal frames, streaming/cached reads, explicit interrupted-tail disposition, strict malformed-frame refusal, isolated batch snapshots and constructor/recording-failure retention.
- Executed readiness: seven tests passed. The ctime mismatch in readiness was deliberately injected.
- Resource decision: readiness RSS approximately 46.5 MB with approximately 31.2 GB free storage permitted the bounded compatibility attempt.
- Executed compatibility: one method passed; 21 capture records had no identity mismatch. No second attempt or full suite was run.
- Cleanup: all nine new registered paths independently absent; historical runtime uninspected.
- Interpretation: the previous uninjected discrepancy did not recur; its cause remains unresolved. Earlier appended batch provenance remains unresolved. Do not attribute either to iCloud.
- Later authority: complete P-03 validation, canonical integration, production storage/maintenance decisions and historical runtime disposition remain separate.
