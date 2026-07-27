# Independent Phase 5 Implementation-Evidence Review

**Review date:** July 24, 2026  
**Reviewer:** Independent Codex subagent assigned solely to Phase 5 implementation-evidence review  
**Review disposition:** `NO-GO_FOR_PHASE5_PRODUCTION_IMPLEMENTATION_ACCEPTANCE`  
**Operational adoption:** not reviewed and not authorized  
**Live pilot:** not reviewed and not authorized  
**Archive placement:** not reviewed and not authorized

## Independence and Scope

This review was conducted independently of the implementation work. The
reviewer did not modify the Stager application, remediate findings, or inspect
or change a protected application. The only retained write made by the
reviewer is this additive review record in the authorized Phase 5 evidence
directory.

The review covered:

- the owner-approved superseding Phase 5 authorization;
- the Phase 4B requirements and acceptance-test deltas;
- the retained unaffected Phase 4 requirements, acceptance outcomes, and
  fidelity, asset, citation, package, review, retention, and recovery controls;
- the Stager `AGENTS.md`, source, copied Phase 3 source, schemas, tests, tools,
  documentation, and source-identity records;
- the preimplementation preservation baseline and pre-review Phase 5 evidence;
- correctness and fail-closed behavior for source ZIP intake, exact-ID
  selection, schema comparison, active-branch conversion, citations, assets,
  decoding, atomicity, no-overwrite behavior, package verification,
  immutability, optional evidence, status separation, and protected paths; and
- evidence sufficiency for the claimed effective acceptance outcomes.

The review did not authorize or assess operational adoption, methodology
change, a live official-export pilot, protocol conformance of a real session,
factual accuracy, archival placement, or spreadsheet activity.

## Principal Evidence Inspected

| Evidence | SHA-256 |
|---|---|
| Superseding Phase 5 authorization | `36441ee4bbd0d76eef3bb98060c22428cbfaae8afa56e91c0f3791741c1e0266` |
| Phase 4B requirements delta | `f666b625171c61965892958c95c44a04f6873200bf2feec03968ce631d0d3969` |
| Phase 4B acceptance-test delta | `7a896e2361620c13abaa1a6d450a40969c12b4a65750d8bf0572a399dcabf93f` |
| Complete preimplementation preservation baseline | `b2a1a11c82a9f7021b70dfb8eeb2f932f58504c1a11c4e2950ffbc65e3376bd6` |
| Pre-review application inventory | `b2039acbfe391965a7214fd86615f628f4ce9063972d07e655bbf6a072f0a89f` |
| Pre-review automated test evidence | `1af3fd20d091c4097a7f4b7cfd8a4d61035df2d07f3786df11d498d2072029c6` |
| Pre-review static boundary audit | `9113bfee859ab3925e0b06b23da8ce59a72280149283549375b2f7a4e48e49f7` |
| Manual surface inspection | `31d0e8460ef2a5e3fea88e2733b0ea81c4f1091aec34f421ebae3c95d8d82794` |
| Schema compatibility record | `bbfaeffe4ce85ecb87095b10227f3f13c2a8df1d1823a5c16e655bf411afff55` |
| `stager.py` | `4ae2a3b1e01278cf0f46df0955e291816ef90662f8055e55e5a803327108791e` |
| Effective acceptance test source | `ca4d885dd2e99f05ca69136bd1cb8fc0da350d5133c196041680daef3848e3a3` |
| Effective traceability builder | `f3779150f00db3bfcd96dbcb3fccfc1d1f5a50b39f5109cea8842ce84e538eb2` |

The pre-review inventory listed 30 application files, no symlinks, and the
combined application inventory identity
`bf5110caedd3e8b804528bc0800399a6d91ccc2dd251d932dff885d89d1a71d7`.
Independent comparison found no missing, changed, or unlisted application file
relative to that inventory.

The copied Phase 3 production sources remain byte-identical to their protected
sources:

- `converter_core.py`:
  `74b1232b83cabf2f97903909b63c8e1bdfd332dcc28325c4adfd037c5d697593`;
- `gc_openai_json_to_markdown.py`:
  `b9479806d339ebc7913fb76ea5f2d7a2a8e6e8b65e56f41f4835170ab0c13836`.

## Checks Performed

1. Read the governing Grand Chronology skill, canonical guidelines, root
   instructions, Stager instructions, superseding authorization, Phase 4B
   delta package, retained Phase 4 requirements, acceptance outcomes, and
   relevant design policies.
2. Verified the completed evidence checksum inventories:
   - Phase 4: `53 of 53 OK`;
   - Phase 4A: `6 of 6 OK`;
   - Phase 4B: `10 of 10 OK`.
3. Compared both copied Phase 3 source files with the protected originals and
   confirmed byte identity.
4. Inspected all Stager application source, tests, schemas, tools, fixtures,
   README, user guide, changelog, version, and source-identity records.
5. Independently reran the complete local synthetic test suite with
   `PYTHONDONTWRITEBYTECODE=1` and `PYTHONHASHSEED=0` under Python 3.12.13 and
   Pillow 12.2.0:
   - tests run: `59`;
   - passed: `59`;
   - failed: `0`;
   - errors: `0`;
   - skipped: `0`;
   - effective automated acceptance identifiers exercised: `49` of `49`
     pre-preservation identifiers.
6. Performed read-only static review of imports and command surfaces. The
   public command set is exactly `inspect`, `stage`, `verify-package`, and
   `prepare-review`.
7. Performed two bounded adversarial checks with synthetic material in a
   program-created Phase 5 test directory:
   - working-evidence-root symlink redirection; and
   - package verification after manifest inconsistency, stale inventory
     metadata, and insertion of an unlisted symlink.
   Both temporary test trees were removed completely after the checks.
8. Confirmed Git retained no tracked diff. Git reported
   `main...origin/main`; the new Stager application remained the expected
   untracked Phase 5 application tree.

## Findings

### High — P5-IR-001: `verify-package` does not verify manifest, provenance, asset, or complete inventory consistency

`verify_package_data` verifies hashes listed in `PACKAGE_CHECKSUMS.sha256`,
compares only the set of paths in `package_inventory.json`, accepts two status
values, checks the archive-authorization flag, and checks owner-write mode.
It does not:

- compare the manifest's recorded transcript SHA-256 with `transcript.md`;
- verify package-inventory row sizes or hashes;
- validate the manifest against the versioned schema;
- verify selected-source, ZIP, shard, canonical-JSON, citation, asset,
  decoder, lifecycle, or status invariants;
- compare asset manifest hashes with packaged asset bytes; or
- reject every symlink contained in a package.

The relevant implementation is
`src/gc_openai_export_stager/stager.py:1604-1702`. In particular, symlinks are
excluded from the actual-file set at lines 1626-1630 rather than rejected.

A bounded synthetic adversarial check changed
`manifest.package.transcript_sha256` to sixty-four zeroes, refreshed only the
manifest entry in `PACKAGE_CHECKSUMS.sha256`, left the package-inventory
manifest metadata stale, and inserted an unlisted symlink. The actual
transcript SHA-256 remained
`bfe8203260ffdcf2d163eb9efaa37032b5b68af25304e0040ea3806139cef148`.
`verify_package_data` nevertheless returned
`package_integrity_status: VERIFIED`.

This violates the authorized `verify-package` responsibility for package
integrity, provenance, asset sidecars, manifest consistency, and complete
inventory verification. It also makes the current AT-046 evidence
insufficient. Because package integrity and path safety are mandatory
production gates, this finding is independently blocking.

### High — P5-IR-002: the internal working-evidence extraction root can follow a symlink

`extracted_export` calls `WORKING_EVIDENCE_ROOT.mkdir(...)` and passes the
nominal path directly to `tempfile.mkdtemp` without first requiring that the
fixed internal root and all path components are nonsymlinks and resolve inside
the authorized Phase 5 evidence root. See
`src/gc_openai_export_stager/stager.py:459-475`.

A bounded safe-replica test replaced the working-root variable with a symlink
to another authorized test directory. Extraction followed the symlink and
created the working directory under the resolved target. The production
constant currently names a real directory, but the implementation does not
fail closed if that path is later replaced or encountered as a symlink.
Moreover, cleanup authorizes against `WORKING_EVIDENCE_ROOT.resolve()`, so the
same redirection would also redefine its cleanup boundary.

This conflicts with the express requirement that extraction occur only inside
Stager-created working evidence under the authorized root and with the
symlink-resolved path-guard invariant. A path-guard failure is a mandatory
production `NO-GO`.

### High — P5-IR-003: several claimed acceptance outcomes are not established by the cited tests

The pre-review record reports 49 passing acceptance identifiers, but test
success is not equivalent to outcome sufficiency.

- AT-039 assigns an arbitrary current-status string to an in-memory dictionary
  and checks only that all fields are nonempty.
- AT-040 assigns an arbitrary noncurrent-status string and then asserts the
  tautology `"READY" == "READY"`; it does not validate a recognized historical
  timestamp fixture or enforce the official-candidate block.
- AT-041 checks a hard-coded synthetic filename against a regular expression;
  it does not establish derivation from a Prompt #35 Eastern Time timestamp.
- AT-046 checks only a package file-count floor and caller-supplied generic
  strings. It does not verify an actual linked advisory record's bytes and
  checksum.

These tests appear at
`tests/test_acceptance.py:576-607` and
`tests/test_acceptance.py:647-663`. The manual surfaces also omit the retained
draft/incomplete-session, current-timestamp, historical-timestamp, and
optional-evidence-mismatch surfaces identified by the effective Phase 4B
manual-test guidance, while `MANUAL_SURFACE_INSPECTION.md` claims all effective
manual surfaces were inspected.

The traceability builder then marks a requirement satisfied whenever all
mapped test methods return `PASS`, without evaluating whether their assertions
establish the effective acceptance criterion
(`tools/build_effective_traceability.py:165-200`).

The owner expressly prohibited reporting an acceptance test as passing
without corresponding evidence. Until each effective outcome has substantive,
checksum-backed evidence, the fifty-outcome and fifty-requirement completion
claims are not supportable.

### Medium — P5-IR-004: generic optional-evidence association accepts an invalid record checksum

`validate_optional_advisory_evidence` requires the presence of
`record_sha256`, but it neither validates that value as a SHA-256 digest nor
verifies it against a referenced record. A read-only call supplied
`record_sha256: "not-a-digest"` with a matching analyzed-source hash and
received `association_valid: true`.

See `src/gc_openai_export_stager/stager.py:1734-1759`. This does not alter the
underlying Stager package, so the principal Phase 4B status-separation rule is
preserved; however, it does not establish a valid evidence association and
does not satisfy the checksum-verification portion of effective AT-046.

### Medium — P5-IR-005: the schema compatibility record contains incorrect profile checksums

`SCHEMA_COMPATIBILITY_RECORD.md` records:

- July 6: `7c339376e862dadfc5923605a90b9e70c511e9de812f3e5d483da4d29527aa8f`;
- July 21: `cdb8d58a57e9ebebc95602dc7cc37351e60a43aac5cc6f8b17db35f96993ca80`.

The actual application copies and protected Phase 3 originals independently
hash to:

- July 6: `7c3393a293fe8e76e560849e7abf24471d1882ac557f498a122fbb47513b7f34`;
- July 21: `cdb8d5254abded136219bff52c78a21ca83f90ca24b3eba99576d408a0da1326`.

The application uses the correct files and dynamically records their correct
hashes, but the required Phase 5 schema-compatibility evidence is inaccurate.

### Medium — P5-IR-006: refusal and failure paths do not retain the complete pre/post source and lifecycle evidence

The general post-operation ZIP hash in `extracted_export` is executed after the
context-manager `yield`. If an exception is thrown through the context before
that point completes, cleanup occurs but the general post-hash comparison does
not. `stage_export` performs another source-hash comparison only after
conversion and asset copying. Earlier refusals therefore retain a single
`official_zip_sha256` in the refusal record rather than explicit pre- and
post-operation hashes and the complete extraction/source evidence required by
the authorization.

Refusal and inspection records also do not contain the same responsible-role
and authorization-identifier fields carried by the completed-package
`lifecycle.ndjson`. The result is an incomplete append-only lifecycle record
for some terminal attempts.

### Medium — P5-IR-007: the declared final source-identity artifact is absent

`SOURCE_IDENTITY.json` states that the release identity is the digest of the
sorted application source inventory recorded in
`RELEASE_CHECKSUMS.sha256`. No such application artifact exists. The external
pre-review application inventory does provide a full checksum inventory and
combined digest, but the application's declared production-identity rule and
delivered files are inconsistent.

## Controls That Were Substantively Confirmed

Subject to the blocking findings above, the review confirmed:

- exact conversation-ID equality across all discovered shards with zero- and
  duplicate-match refusal;
- copied Phase 3 active-visible-branch and round-trip conversion logic;
- all six citation-quarantine categories and zero-item strict `READY`;
- no citation URL retrieval, search, waiver, or external substitution path;
- same-export asset resolution, source/destination checksums, signature
  validation, bounded full decoder validation, and hard missing-asset refusal;
- local PNG, JPEG, GIF, and WebP decoder controls under the recorded runtime;
- atomic no-overwrite package construction on the reviewed macOS runtime;
- immutable completed package modes and additive review preparation;
- separate technical, protocol, timestamp, classification, factual, and
  archive-authorization fields;
- incomplete-by-default review and acceptance-request records;
- no runtime network, spreadsheet, SQLite, browser, account-token, or
  external-service interface; and
- no Grand Chronology Verifier dependency or execution.

## Verifier-Independence Confirmation

The reviewer did not import, invoke, launch, test, adapt, emulate, or inspect
the implementation logic of the Grand Chronology Verifier. No Verifier test or
Makefile target was run. Static inspection of the Stager runtime found no
Verifier import, subprocess path, report prerequisite, or required
Verifier-shaped schema. The empty generic optional-evidence list is accepted
without warning or incompleteness.

**Verifier execution during this independent review:** `NONE`.

## Preservation and Write-Boundary Confirmation

The reviewer made no lasting change to:

- `GC_GUIDELINES.md`, root `AGENTS.md`, or the repository-owned skill;
- the Runner, Verifier, NLP, or MCP Server;
- completed Phase 1-4B evidence;
- an official OpenAI export;
- a transcript or any path under `GC TEXT FILES`;
- a spreadsheet, SQLite database, or index;
- the Stager application; or
- Git history or branch state.

All temporary adversarial-test material was synthetic, was created under the
authorized Phase 5 evidence root, and was completely removed. The only
retained reviewer-created file is this additive review record.

The final Phase 5 preservation comparison and AT-050 report did not yet exist
at review time and remain required. This review does not pre-approve their
outcomes.

## Limitations

- No official OpenAI export was opened, extracted, or converted by this
  reviewer.
- No real session, Prompt #35 block, archived transcript, spreadsheet, or
  SQLite record was used.
- No network, browser automation, GUI, external service, or external
  transmission was used.
- The complete synthetic suite passed, but the findings above show that the
  suite does not cover all materially required integrity and evidence
  conditions.
- The final preservation comparison was intentionally pending until after this
  independent review.

## Final Decision

**Phase 5 production implementation acceptance: `NO-GO`.**

This decision concerns implementation acceptance only. It does not authorize
or decline operational adoption, a methodology change, a live pilot, archival
placement, spreadsheet activity, or factual classification.

The blocking bases are:

1. incomplete and symlink-permissive package verification;
2. symlink-redirection of the internal working-evidence root; and
3. insufficient evidence for several mandatory effective acceptance outcomes.

The incorrect schema-profile checksums, incomplete failure-path lifecycle
evidence, optional-evidence checksum validation gap, and unresolved final
source-identity declaration also require correction and independent
reverification. After remediation, a new checksum-bound independent review of
the changed application and regenerated evidence is required before a
production implementation `GO` can be supported.
