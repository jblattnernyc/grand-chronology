# Converter Specification

## Objective and authority

Generate reproducible Markdown derivatives from official OpenAI conversation
JSON without modifying the export or any existing Grand Chronology record.
Official JSON is the visible-content authority; the official ZIP is the
package-level preservation master. Generated Markdown remains a derivative.

## Branch and visibility rules

The converter follows `current_node` through parent relationships to the root,
then reverses the chain. Mapping insertion order and inactive siblings do not
determine the transcript.

It retains nonempty visible user and assistant messages, including legitimate
preambles, asset-only messages, and consecutive assistant responses. It
excludes system and tool nodes, hidden reasoning content, empty messages, and
assistant messages addressed to non-visible recipients under the versioned
visibility policy.

## Text rule

String parts are preserved in order without paraphrase. Unsupported visible
parts are blockers. A content line exactly equal to `## USER` or
`## ASSISTANT` is reversibly backslash-escaped to prevent a false transcript
boundary.

## Citation rule

Internal wrappers are resolved only from message-level official-export
`content_references`. The converter neither searches for nor invents a missing
URL. Auxiliary metadata URLs remain in the manifest when not visibly cited.

Every unresolved item is recorded with its message index, node ID, role, and a
specific category:

- `RAW_INTERNAL_REFERENCE`
- `SOURCE_CITATION_INVALID_URL_PLACEHOLDER`
- `SOURCE_CITATION_WITHOUT_USABLE_URL`
- `UNRESOLVED_WRAPPER_NO_MATCHING_REFERENCE`
- `UNRESOLVED_WRAPPER_UNPARSEABLE_TOKEN`
- `UNRESOLVED_WRAPPER_NO_CONTENT_REFERENCES`, when applicable

Any citation-quarantine item prevents a strict `READY` package.

## Asset rule

Visible `file-service://` and `sediment://` pointers are resolved only to files
inside the same official export. A resolved asset is copied to a package-local
`assets/` directory under a collision-safe name:

```text
asset-NNNN-<first-16-SHA-256-characters>.<safe-suffix>
```

The Markdown uses a relative link. The manifest records the pointer, original
and export filenames, declared and detected media types, signature family,
header prefix, dimensions when supplied, byte size, source path, source
SHA-256, and destination SHA-256. The sidecar suffix derives from detected
bytes. Missing official assets, unrecognized signatures, absent declared
types, and declared/detected type mismatches cause strict refusal. Header
validation identifies format; it is not complete decoder-level validation of
every media byte.

## Package and atomicity rule

A format-version `1.1` conversation package contains `transcript.md`,
`manifest.json`, and an optional `assets/` directory. The writer builds the complete package in a
temporary sibling directory, verifies hashes, flushes files, and commits with
one directory rename. It refuses an existing destination and removes temporary
state after failure. It never overwrites a completed package.

`READY` requires all strict gates. Review mode may produce `QUARANTINE` solely
for diagnosis. Both statuses remain unauthorized for `GC TEXT FILES` in this
workspace.

## Validation gate

Strict conversion requires:

1. Direct conversation-ID selection.
2. Exact ordered role-and-content round trip.
3. No unresolved wrapper or raw internal reference.
4. No visible source citation without a usable URL.
5. No unsupported visible content.
6. Complete checksum-backed packaging of every visible asset.
7. Unchanged source ZIP, shard, and copied source-asset hashes.
8. Successful atomic commit to a new destination.
9. Stable behavior against the supported export-schema regression corpus.

The converter does not validate historical accuracy, the 35-prompt protocol,
Prompt #35, timestamp convention, spreadsheet metadata, or final archive
placement.
