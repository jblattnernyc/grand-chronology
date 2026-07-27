# Phase 4B Preservation Baseline

**Baseline date:** July 23, 2026  
**Baseline status:** `PASS`  
**Authorized activity:** additive documentation only

## Purpose

This baseline records the protected state before creation of the substantive Phase 4B Verifier Optionality Alignment documents. It permits a final comparison without modifying completed Phase 1–4A evidence, active applications, canonical methodology, archived transcripts, spreadsheets, SQLite, or official exports.

## Authorized Write Boundary

The only authorized write location is:

`GC ARCHIVE/GC 2026/GC OPENAI JSON TO MARKDOWN CONVERTER 2026-07-22/PHASE 4B VERIFIER OPTIONALITY ALIGNMENT`

Every preexisting path in the converter-project parent remains protected and read-only. All active repository paths remain protected and read-only.

## Converter-Project Baseline

Before the Phase 4B directory existed:

- preexisting regular-file count outside the future Phase 4B directory: `295`;
- combined SHA-256 digest of the sorted per-file SHA-256 inventory:  
  `a958da750667b1a4e0ecae2033f9a2945be585b652bc1e5da01053e0aa0aa088`;
- completed Phase 4 checksum entries: `53 of 53 OK`; and
- completed Phase 4A checksum entries: `6 of 6 OK`.

The combined digest was produced by hashing the sorted lines of the per-file SHA-256 inventory. It supplements rather than replaces the completed artifact-level checksum files.

## Active Policy and Verifier Baseline

| Protected file | SHA-256 |
|---|---|
| `AGENTS.md` | `e5dbc41ab19b7d2a4880c3729d219efa765b022e756fbc52f57280e9bd0eaf15` |
| `GC_GUIDELINES.md` | `66569f55b5ed9e16c0df01276c3aea29ffe771b32f61aff89a791c11dabf22df` |
| `USER_GUIDE.md` | `c2fbcecb6111f6d874966139f2f44e2ff57676f08feac9f162eb0ebfcc0b014e` |
| `skills/grand-chronology/SKILL.md` | `e58270e7be8e2e552873340a05396912e4c9f735ff22bdab394ac5f80068343f` |
| `GC APPS/GC VERIFIER/AGENTS.md` | `f4d1a95cdb088f506a03db7977da6fe6d429acf8694e64393d49fbc0507e4971` |
| `GC APPS/GC VERIFIER/README.md` | `b2126f26c42d53a9aa54d044998156c8407ff81bdc7fcf5ec43a217514750886` |
| `GC APPS/GC VERIFIER/USER_GUIDE.md` | `23fdade905503cb39dab40a51a879f7751fb01376f5d9d76878c10f6cbc596b0` |
| `GC APPS/GC VERIFIER/CHANGELOG.md` | `416fcd03140cf5ad7a6949c79a101955e9a58b1bae74b52844f530de93f0e946` |
| `GC APPS/GC VERIFIER/gc_verifier.py` | `e10f7bf6ef1bcda0baa815a8b3715f4a520981ac33b835dc49b87489ed6f0c2a` |

The 34 Git-tracked paths under `GC APPS/GC VERIFIER` had the following combined sorted-inventory digest:

`592ebcdacbb9531c327fab84fb3c3eb6afcae924bf61a995aa225b7474290d7c`

## Archived-Transcript Baseline

The existing `.md` and `.txt` files under `GC TEXT FILES` were treated as immutable and inspected only through file enumeration and hashing:

- file count: `436`;
- combined SHA-256 digest of the sorted per-file SHA-256 inventory:  
  `d2f567ec23f64d81e6a1735877f9188a1a471048aeaf6eb9073a22e371395333`.

No transcript content was opened for editing or changed.

## Git Baseline

Git reported:

```text
## main...origin/main
```

No tracked working-tree change was present. `GC ARCHIVE` is excluded from the repository and therefore requires the independent converter-project digest above.

## Required Final Comparison

The Phase 4B final validation must confirm:

1. the same 295 preexisting converter-project files and combined digest;
2. all completed Phase 4 and Phase 4A checksum entries still pass;
3. every active policy and Verifier file hash above remains identical;
4. the tracked Verifier inventory count and combined digest remain identical;
5. the archived-transcript count and combined digest remain identical;
6. Git remains free of tracked Phase 4B changes; and
7. every new artifact is confined to the authorized Phase 4B directory.
