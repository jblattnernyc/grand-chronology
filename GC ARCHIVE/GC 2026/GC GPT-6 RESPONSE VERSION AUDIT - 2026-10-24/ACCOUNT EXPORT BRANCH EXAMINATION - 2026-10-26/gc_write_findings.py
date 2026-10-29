import json,csv,hashlib,difflib,datetime,zoneinfo,shutil
from pathlib import Path
W=Path('/var/folders/q9/5qjrvd516d7db1rvcsz8tvmw0000gn/T/gc-branch-audit-20261026-v367xz6h')
cs=json.loads((W/'targets.json').read_text());rs=json.loads((W/'final_comparisons.json').read_text());ss=json.loads((W/'summary.json').read_text());loc={x['conversation_id']:x for x in json.loads((W/'source_locations.json').read_text())};inv={x['conversation_id']:x for x in json.loads((W/'inventory.json').read_text())};v=json.loads((W/'verification.json').read_text());z=json.loads((W/'zip_baseline.json').read_text())
c=next(c for c in cs if c['title']=='Define proto music');m=c['mapping'];uid='80824b58-9ae0-49fc-a90a-f42e1030600a';aid='d4d31ef0-c38d-4b0d-b278-12cea4d6aac5';bid='1b6374f7-7cd7-490c-b666-d6390cbe1e47';r=next(r for r in rs if r['conversation_id']==c['conversation_id'] and r['position']==13)
a=m[aid]['message']['content']['parts'][0];b=m[bid]['message']['content']['parts'][0]
assert a!=b and r['body_tokens_equal']
branchids=[uid,'31a2254b-6822-4639-a346-5579af6c772f','c53d61cf-6c05-40c7-9713-f35d65b7b762','2c1e545f-9e3d-45b3-b088-365449fd407b',aid,'44e6492e-c2e1-4cf5-a117-663b3d08e1a0',bid,'1749ebfb-9165-4be8-89cf-ca115d24a357']
evidence={'conversation_id':c['conversation_id'],'conversation_title':c['title'],'source':loc[c['conversation_id']],'export_sha256':z['sha256'],'current_node':c['current_node'],'prompt_number':13,'selected_answer_id':aid,'alternative_answer_id':bid,'markdown_path':inv[c['conversation_id']]['source_path'],'markdown_answer_heading_line':r['md_line'],'nodes':{k:m[k] for k in branchids}}
(W/'BRANCH_EVIDENCE.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
(W/'BRANCH_COMPARISON.md').write_text('# Confirmed alternative answer: proto-music, Prompt 13\n\nThe two answer texts below are transcribed from the supplied account-export JSON. Embedded Cite and Link notation is retained as source data. These are answers to the same user-message ID. The earlier answer matches the preserved Markdown after rendering normalization; the later answer is absent from that response.\n\n## Earlier answer — selected path and archived Markdown\n\nMessage ID: `'+aid+'`\n\n'+a+'\n\n## Later answer — outside selected path\n\nMessage ID: `'+bid+'`\n\n'+b+'\n\n## Raw-text unified difference\n\n```diff\n'+''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='earlier-selected-answer',tofile='later-alternative-answer'))+'\n```\n')
fields=['conversation_id','title','position','user_id','prompt_exact','text_nodes','final_id','md_line','body_tokens_equal','comparison_disposition']
with (W/'ANSWER_COMPARISON.csv').open('w',newline='') as f:
 wr=csv.DictWriter(f,fieldnames=fields);wr.writeheader()
 for x in rs:
  y={k:x[k] for k in fields if k in x};y['comparison_disposition']='Normalized lexical match; not byte or full rendering equivalence' if x['body_tokens_equal'] else ('Dynamic entity reference versus rendered name; other text corresponds; value not independently resolved' if x['position']==1 and x['title'] in ['Rock And Roll Overview','Books about AI','Rock Music Venues'] else 'Residual manually reviewed: citation parsing or bare URL versus hyperlink rendering; no alternative answer indicated');wr.writerow(y)
with (W/'CONVERSATION_COVERAGE.csv').open('w',newline='') as f:
 fields=['conversation_id','title','prompts','nodes','off_path','source_hash_matches_prior','zip_member','array_index'];wr=csv.DictWriter(f,fieldnames=fields);wr.writeheader()
 for x in ss:wr.writerow({k:({**x,**loc[x['conversation_id']]})[k] for k in fields})
f=json.loads((W/'feedback_matches.json').read_text())
clean=[{k:x[k] for k in ('conversation_id','id','rating','content','create_time','update_time')} for x in f['matches']]
(W/'TARGET_FEEDBACK.json').write_text(json.dumps(clean,indent=2)+'\n')
table='\n'.join('| '+x['title'].replace('\n',' ').strip()+' | `'+x['conversation_id']+'` | '+str(x['prompts'])+' | '+str(x['nodes'])+' | '+str(x['off_path'])+' |' for x in ss)
mdpath=inv[c['conversation_id']]['source_path']
report=f'''# Grand Chronology GPT-6 account-export branch examination

Analysis date: October 26, 2026, America/New_York. Scope: the 22 conversations from the completed October 24 audit. This supplementary examination preserves that audit and every source file unchanged. Findings are evidence about this export, not a claim to exhaustive backend event history.

## Principal finding

**One confirmed alternative-answer group was found: “Define proto music,” Prompt #13, “What was the duration of proto-music?”** Two distinct substantive assistant answers descend from the same user-message node. The earlier, longer answer is on the export's selected path and corresponds to the archived Markdown. The later, shorter answer is retained outside that path and is absent from the archived response. The other 21 conversations have no retained forks; no additional competing substantive answers were identified.

This supplies evidence unavailable to the earlier Markdown-only examination. Its finding of zero identifiable groups in that corpus remains a description of that corpus; it must not be generalized to the newly available account-export graph.

## Source and coverage

ZIP: `{z['path']}`

ZIP size: {z['size']:,} bytes. SHA-256: `{z['sha256']}`.

All conversation JSON members were read, totaling 2,563 conversation records. Exactly one record matched each of the 22 target UUIDs. All targets occur in `conversations-019.json`; its SHA-256 is `{loc[c['conversation_id']]['member_sha256']}`. Array positions and identifiers are recorded in `source_locations.json`. Account profiles, user settings, unrelated conversation content, attached media, and unrelated product exports were not substantively investigated. `message_feedback.json` was filtered to target conversation IDs.

The cohort comprises three 35-prompt official-topic records and nineteen six-prompt drafts: **219 user prompts, all matching the archived prompt bodies exactly**. The structure contains 1,210 nodes: 22 empty roots, 219 user text nodes, 330 assistant text nodes, 419 assistant `thoughts` nodes, and 220 assistant `reasoning_recap` nodes. These export content-type names describe record categories; they do not establish access to complete internal reasoning.

Of the 330 assistant text nodes, 110 are preliminary plans or progress updates, reviewed separately from the final answers. They include short research updates and are not independent competing answer branches. There are 219 terminal substantive answers on selected paths and one additional substantive answer outside those paths.

## The confirmed fork

Conversation UUID: `{c['conversation_id']}`. JSON array index: 66 (zero-based).

User-message ID: `{uid}`.

| Attribute | Earlier answer | Later answer |
|---|---|---|
| Message ID | `{aid}` | `{bid}` |
| Recorded creation time, EDT, October 20, 2026 | 00:31:05.286329 | 00:31:22.558378 |
| Raw answer-text characters | 2,190 | 1,752 |
| On the path ending at current_node | Yes | No |
| Corresponds to the archived response | Yes | No |
| Feedback record for this answer | None found | None found |

These are exported message creation timestamps, not independently verified user-action or completion timestamps. They differ by approximately 17.272 seconds.

The earlier path contains two thought-summary nodes, a “Worked for 16s” recap, and its answer. The other path contains a “Worked for 4s” recap and its answer. The later branch terminates there. Prompt #14, “Could you please provide a timeline of proto-music?”, is a child of the earlier answer and has a recorded creation time of 00:34:56.910 EDT. That establishes the retained continuation relationship, not why the user or system selected it.

The complete node evidence is in [BRANCH_EVIDENCE.json](BRANCH_EVIDENCE.json), and both answer texts and their difference are in [BRANCH_COMPARISON.md](BRANCH_COMPARISON.md). The preserved answer begins at [Markdown line 2161](<{mdpath}:2161>).

Both versions say that proto-music's exact duration is unknown, describe a proposed 400,000-year reference point and approximately 40,000-year archaeological reference point, and reject treating their 360,000-year difference as an established duration. The later version condenses the opening, revises table wording, combines the two numbered caveats into a paragraph, and removes the separately headed conclusion. It is a distinct answer version, not a duplicate or a formatting-only transformation. This examination does not independently validate the historical or scientific claims in either answer.

## Preference evidence and causal limits

The ZIP contains 3,359 feedback records. Of these, 101 match the 22 target conversations; all 101 are `thumbs_up`, all have `content` equal to the string `{{}}`, and all their message IDs resolve to nodes in the corresponding target conversation. Neither answer at the fork has a feedback record. The sanitized target records are in [TARGET_FEEDBACK.json](TARGET_FEEDBACK.json).

A recursive key inspection of the 22 conversation records found no keys matching preference, comparison, experiment, regeneration, rating, feedback, choice, selection, variant, or request terms. This is a schema observation, not proof that every possible undocumented encoding was excluded. No explicit pairwise-preference event was identified in the examined conversation and feedback records. Ordinary thumbs-up feedback elsewhere is not evidence of a two-answer preference comparison.

The defensible conclusion is **a retained alternative answer without an identified pairwise-preference record**. The export does not establish that the alternative was unsolicited, that a comparison interface appeared, that the owner dismissed it, or that a regeneration action occurred. Absence of a feedback record does not prove absence of user review. The graph's selected path does not itself record an explicit preference vote.

## Comparison with preserved Markdown

All 219 user bodies match exactly. For assistant responses, all 219 positions were aligned by their user messages and sequence, rather than by title or answer similarity alone. Selected-path preliminary text nodes were combined with the associated final text for comparison, matching the Markdown's response grouping.

A documented lexical comparison matched **211 of 219** response groups after removing citation wrappers, resolving literal entity labels, reconciling explicit link destinations, decoding HTML entities, and normalizing whitespace, punctuation, Markdown/table syntax, and math delimiters. This comparison is deliberately limited to answer identity and lexical correspondence; it is not a byte-for-byte fidelity certificate. Citation labels, formatting, and punctuation are not fully tested by lexical equality. The proto-music Prompt #13 match also passes the stricter rendering-normalized comparison.

The remaining eight groups were inspected directly:

- Five contain comparison-parser residue from nested citation labels or bare URLs rendered as linked domain labels. The underlying relevant URLs and surrounding content were checked; these do not indicate competing answers.
- Three first responses contain dynamic entity references in the account export where Markdown contains rendered venue or product names: Rock And Roll Overview, Books about AI, and Rock Music Venues. The surrounding answer text corresponds. The six dynamic entity values were not independently resolved from original interface state; equivalence of those displayed names remains qualified. No additional branch or alternative answer was inferred from them.

[ANSWER_COMPARISON.csv](ANSWER_COMPARISON.csv) gives every prompt position, user and final-answer IDs, Markdown heading line, automated result, and disposition. `final_comparisons.json` retains the source bodies and residual differences for inspection. The archived record therefore corresponds to the selected response sequence, subject to these rendering qualifications. It does not preserve the additional proto-music answer.

## Structural validation and completeness limits

Every mapping key agrees with its node ID and, when present, message ID. Every top-level non-null parent resolves within its conversation. Independent traversal from each root confirms connected, acyclic structures, with one root per conversation, 23 terminal leaves across 22 conversations, and exactly one fork. Two nodes lie outside selected paths, both in the confirmed proto-music branch. No retained alternative user-prompt branches were found.

The top-level mapping parent links are distinct from `metadata.parent_id` and `source_analysis_msg_id`. There are 472 metadata parent references absent from the exported mapping. These do not invalidate the internally connected top-level graph, but they underscore that this export must not be treated as a complete raw execution log. The examination uses the explicit exported mapping topology; it does not invent omitted nodes or infer extra answers from unresolved metadata references.

A positive alternative-answer finding is supported by retained text and relationships. A negative finding is limited to this snapshot. Other versions may have been omitted, deleted, or represented in inaccessible historical state. No browser session, live ChatGPT conversation, exporter, or external service was operated. No substantive research into unrelated conversations was undertaken. This is not a factual review of the research content or a new archival acceptance decision.

## Conversation coverage

| Conversation title | UUID | Prompts | Nodes | Off-path nodes |
|---|---|---:|---:|---:|
{table}

## Preservation and disposition

The supplied ZIP was opened read-only; only the 22 matching conversation records and relevant evidence were saved to a newly created system temporary directory. At verification, its SHA-256, size, modification timestamp, mode, and flags matched the baseline recorded during this examination. All 22 Markdown hashes match the completed audit's recorded hashes. No existing file was intentionally written, renamed, moved, deleted, or unlocked. Access times and filesystem attributes not listed above were not verified. No Git, SQLite, workbook, archive-accession, or filesystem-protection operation occurred.

This report and its supporting outputs remain in a temporary working directory, not an accessioned project workspace. They have not been added to the completed audit or to the historical archive. Recommended disposition: preserve the finding additively in a subsequently authorized location, retaining the original Markdown and documenting the additional branch rather than replacing the accepted transcript.

The research question is resolved positively for one prompt: this account export retains multiple substantive answers to the same user message even though no explicit pairwise-preference record was found. The mechanism that produced the second answer remains undetermined.
'''
(W/'REPORT.md').write_text(report)
for p in ['/tmp/gc_branch_inspect.py','/tmp/gc_compare.py','/tmp/gc_refine.py','/tmp/gc_final_compare.py','/tmp/gc_verify.py','/tmp/gc_write_findings.py']:
 shutil.copyfile(p,W/Path(p).name)
print('REPORT',W/'REPORT.md');print('REPORT_WORDS',len(report.split()))
