# Broader synthetic validation — blocked

## Exact executed outcomes

| Group | Batch | Executed | Passed | Failures | Errors |
|---|---|---:|---:|---:|---:|
| Cleanup/harness | 89f1be63-9d30-4220-86af-bb4808658b61 | 11 | 11 | 0 | 0 |
| Initialization/adoption, stopped early | 0114a64b-b7ba-4cbf-9902-a953a21c0260 | 4 | 3 | 0 | 1 |

The initialization passes were bootstrap-lock exclusion, empty initialization, and deliberate initial-interruption refusal. test_legacy_adoption_preserves_bytes errored during its subsequent rebuild with Sources changed during verification. The error was not an injected condition. Execution stopped immediately after that method; no retry or further group was run.

## Source observations

The failed run is runtime/runs/a45ad126-2823-4390-8027-b4d4effcf0d6. Its 16 capture records preserve eight observations per source. The test intentionally rewrote synthetic sources before rebuilding. Within each subsequent group having identical bytes, device, inode, size and mtime, the source ctime changed:

| Source | Size | Fixed mtime_ns | Earlier ctime_ns | Later ctime_ns |
|---|---:|---:|---:|---:|
| GC GPT-4/GC TEST/legacy.txt | 65 | 1789485790428359898 | 1789485790428359898 | 1789485790592206740 |
| GC GPT-5.6/GC TEST/synthetic.md | 134 | 1789485790427140139 | 1789485790427140139 | 1789485790587096619 |

The captured hashes in those groups were respectively 4af9fe23381ca76c53cb507bca63ea2b7cf77b4514974923b40a0bb2720dbb7d and f35b5ecf75ff92d2481694265a2433950eae4a98c1a7e2ba0789a4dbf8649cad. ctime is inode-status-change time, not file creation time. These observations isolate metadata variation; they do not identify its cause, prove that no transient byte change ever occurred, or justify removing the safeguard. No iCloud attribution is made.

## Requirement coverage

| Requirement | This phase |
|---|---|
| Bounded evidence, batch isolation, failure retention, independent cleanup | 11-method cleanup/harness group passed |
| Bootstrap coordination, empty initialization, initial interruption refusal | Passed |
| Legacy adoption followed by rebuild | Incomplete: verification refused source identity change |
| Remaining initial-state cases | Not reached |
| Persistent ownership and consumer concurrency group | Not reached |
| Three successive publications and recovery rotation group | Not reached |
| Recovery/retry and interruption/fault group | Not reached |
| Full source/path-boundary group | Not reached |
| Compatibility group | Not reached; prior targeted acceptance preserved separately |
| Serial/parallel/combined root/index Make group | Not reached |

## Cleanup and resources

Twenty-one new run directories were created. Nineteen successful runs were removed with recorded inventories and fresh-process verification; an additional exact-path check confirmed their absence. Two roots remain: anchor 3a9af8c3-7d5a-4523-9ac7-fa8d00649b9d (7,026 regular-file bytes) and failed run a45ad126-2823-4390-8027-b4d4effcf0d6 (1,530,043 bytes). Those are postfailure retained sizes, not peaks. All registered children are recorded exited. Exact identities, inventories, hashes and diagnostic paths are in evidence/failure_matrix.json. No historical runtime directory was inspected or changed.

Successful cleanup/harness measurements: sampled peak live runtime 529,996 bytes; process peak RSS 49,446,912 bytes; child peak RSS 37,650,432 bytes; new evidence writes 4,488,046 bytes. The failed group's peaks were not saved and are unavailable. Sampling can miss intermediate peaks. No production sizing, power-loss, physical-drive or backup assurance follows from these measurements.

Sixty-one preserved package payloads and all 31 permitted original/reference source pairs matched. Fifty-nine extraction/helper definitions and both SQL files remain unchanged. Schema 5 and extraction rules 2026-08-03.1 remain unchanged.

P-03 SUCCESSOR SYNTHETIC PHASE BLOCKED — OWNER DIRECTION REQUIRED
