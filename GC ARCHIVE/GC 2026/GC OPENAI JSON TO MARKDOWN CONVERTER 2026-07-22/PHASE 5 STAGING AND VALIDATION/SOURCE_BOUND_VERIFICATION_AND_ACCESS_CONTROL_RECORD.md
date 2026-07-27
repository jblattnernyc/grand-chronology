# Source-Bound Verification and Access-Control Record

## Status

`IMPLEMENTED — ADDITIVE REMEDIATION OF P5-IR-008 AND P5-IR-010`

## Source-Bound Verification

Version `1.0.1-phase5` does not treat a coherently rewritten package checksum
inventory as a source-authenticity trust anchor. `verify-package` performs a new
bounded extraction of the retained source ZIP, requires the complete source
record to match, selects exactly one conversation by exact identifier equality,
and reruns the checksum-identified copied Phase 3 conversion.

Verification then requires:

1. byte-for-byte equality between independently regenerated Markdown and
   `transcript.md`;
2. exact equality between independently regenerated and retained conversion
   evidence, including ordered visible roles and content and all citation
   quarantine items;
3. independently recomputed technical, citation, and asset statuses;
4. exact approved decoder identity and limits;
5. a new bounded full decode of every authoritative source asset and every
   packaged destination asset; and
6. exact equality between independently reconstructed and retained asset
   records.

Coherently rehashed transcript forgery, citation-quarantine erasure with status
promotion, and fabricated decoder evidence are explicit deterministic refusal
tests.

## Access-Control Selection

An authorized synthetic diagnostic beneath the Phase 5 test root demonstrated
that the local macOS File Provider removed `UF_IMMUTABLE` and reset directory
modes approximately two seconds after application. It preserved a macOS
extended deny ACL for more than three seconds, and an attempted file creation
was refused by the operating system.

The implementation therefore uses:

- file mode `0444` for completed package files;
- a precommit deny ACL on every package path;
- an atomic no-replace directory rename;
- a final no-write/no-delete deny ACL on the committed package root; and
- current-state ACL enumeration and `os.access(..., os.W_OK)` refusal checks
  during package verification.

The package verifier also rejects any symlink, unexpected file, unexpected
directory, owner-writable file, missing ACL, or writable path.

## Local System Tools

No third-party dependency was installed. The implementation invokes the fixed
macOS system paths without a shell and with bounded execution time:

| Tool | SHA-256 | Role |
|---|---|---|
| `/bin/chmod` | `8146d61f2d2c100b512e8cefc190698133889317404563bfc93aba6ab5c148e1` | Apply and clear macOS ACLs within owned test or package paths |
| `/bin/ls` | `a97c50d34f912a5ada66959c231897ec2144e3c9cb922cd8150e4f2b0c9470e7` | Read ACL state during verification |

Validated operating system: macOS `26.5.2`, build `25F84`.

## Boundary

All diagnostics used synthetic Phase 5 paths. No official export, archived
transcript, spreadsheet, database, or protected application was modified. The
Grand Chronology Verifier was neither invoked nor inspected.
