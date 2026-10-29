#!/usr/bin/env python3
"""Curated historical source register and reproducible supporting-evidence checks."""
import csv,json,re,zipfile,collections
from pathlib import Path
from audit import W,R,H,sha,writecsv,inspect,TERMS,STRUCT,INTERNAL
# Exact relative paths and substantive review conclusions. These are analyst dispositions.
DOCS={
'GC NON-35X35 SESSION ACCOUNTING 2026-07-07/2026-7-7-Final_Non_35x35_Session_Accounting_Report.md':'Parser counts confused inactive user branches, heading depths, and legitimate drafts; count anomalies are not inherently regeneration.',
'GC NON-35X35 SESSION ACCOUNTING 2026-07-07/2026-7-7-Grand_Chronology_Exception_Accounting_Addendum.md':'What_is_nothing includes an inactive alternative USER branch. This is not evidence of unsolicited assistant generation.',
'GC NON-35X35 SESSION ACCOUNTING 2026-07-07/README.md':'Identifies superseded sidecars and active-path extraction changes.',
'GC SUPERPOWER CHATGPT EXPORT FIDELITY AUDIT 2026-07-22/FINAL_REPORT.md':'Two GPT-5.5 branch divergences had uncertain timing; widespread Superpower defects do not establish GPT-6 Mark Zhao defects.',
'GC TEXT-ONLY MARKDOWN EXPORT SCOPE AND WORKFLOW REPORT - 2026-07-28.md':'Text completeness and selected-path identity remain necessary despite exclusion of binary assets.',
'GC SUPERPOWER CHATGPT TEXT COMPLETENESS TEST - MUSICAL PROTOLANGUAGE - 2026-07-28/SUPERPOWER_TEXT_COMPLETENESS_TEST_REPORT.md':'Byte-identical repeated Superpower rendition supports repeatability against its prior rendition, not independent completeness against source; 51 assistant fragments normalize to 35.',
'GC CHATGPT CONVERSATION EXPORT TOOL COMPARISON - 2026-07-28/CHATGPT_EXPORT_TOOL_COMPARISON_REPORT.md':'Research shortlist, not adoption; graph/current-node evidence distinguished from ordinary Markdown.',
'GC CHATGPT CONVERSATION EXPORTER CONTROLLED FIDELITY TEST - 2026-07-28/CONTROLLED_FIDELITY_TEST_REPORT.md':'18 captures: Mark/Pionxzh normalized narrative complete; strict backend URL criterion failed; Superpower interior omissions. Controls had zero off-path nodes.',
'GC CHATGPT VISIBLE-CONVERSATION FIDELITY AND EXPORTER ADOPTION-ELIGIBILITY DECISION - 2026-07-28.md':'Owner selected visible intended conversation standard; Mark/Pionxzh became eligible, Superpower did not.',
'GC CHATGPT EXPORTER MARKDOWN FILE FORMAT COMPARATIVE ANALYSIS REPORT - 2026-07-29.md':'Flattened selected-path Markdown does not supply a complete conversation graph, inactive alternatives, or generation event history.',
'GC MARK ZHAO CHATGPT EXPORTER ADOPTION DECISION - 2026-07-29.md':'Initial 6.8.1 adoption with mandatory human comparison; fixed pin, deterministic renaming, and event-package provisions later superseded.',
'GC MARK ZHAO INITIAL TESTS/ARCHIVAL_PLACEMENT_RECORD.md':'Initial Musical Protolanguage controlled export accepted as evidence; test and production/placement authorizations distinct.',
'GC FIRST MARK ZHAO PRODUCTION EXPORT 2026-07-30/GC FIRST MARK ZHAO PRODUCTION EXPORT REPORT - 2026-07-30.md':'Big Bang source comparison distinguished missing Superpower prose from Mark normalized fragments; owner accepted one specific export.',
'GC CHATGPT EXPORTER ARCHIVE MIGRATION 2026-07-31/REPORTS/GC GPT-5.6 MARK ZHAO TRANSITION COMPLETION REPORT - 2026-08-02.md':'Four-record transition preserved old originals and exact Mark filenames; closed exception not continuing authority.',
'GC SUPERPOWER CHATGPT OPENAI EXPORT ACCOUNTING AUDIT - 2026-08-03/AUDIT_REPORT.md':'161 historical source matches, two alternate-branch classifications and three unresolved identities; earlier-generation context only.',
'GC MARK ZHAO CHATGPT EXPORTER 6.10.0 ASSESSMENT - 2026-08-24/GC MARK ZHAO CHATGPT EXPORTER 6.10.0 ASSESSMENT AND FILENAME POLICY RECOMMENDATION - 2026-08-24.md':'Filename timestamp is local export time at minute precision, not Prompt #35; initial suspension later superseded by rolling-current decision.',
'GC MARK ZHAO CHATGPT EXPORTER 6.10.0 ASSESSMENT - 2026-08-24/GC MARK ZHAO CHATGPT EXPORTER 6.10.0 INSTALLED-STATE AUDIT ADDENDUM - 2026-08-24.md':'Installed options inspection was not a fidelity test; no export performed.',
'GC MARK ZHAO CHATGPT EXPORTER 6.10.0 ASSESSMENT - 2026-08-24/GC MARK ZHAO CHATGPT EXPORTER 6.10.0 DOWNLOAD-SETTING QUALIFICATION ADDENDUM - 2026-08-24.md':'Ask-each-time confirmed; no new evidence of response-branch preservation.',
'GC MARK ZHAO CHATGPT EXPORTER ROLLING-CURRENT-VERSION OWNER DECISION - 2026-08-24.md':'Superseded fixed-release and routine regression requirements; stopped attempts were not exporter failures.',
'GC COMPUTER USE SOURCE-MUTATION INCIDENT AND CORRECTIVE ACTION - STOP-009 - 2026-08-24.md':'An unintended operator-submitted USER message caused a seventh Cowpens response while exporter disabled; not unsolicited response generation.',
'GC MARK ZHAO EXPORT SETTINGS OWNER DECISION - 2026-08-25.md':'Prospective filename profile, Year/Month/Day header format and other preferred controls; separate timestamp meanings.',
'GC MARK ZHAO OWNER-OPERATED STAGING PRESERVATION WORKFLOW DECISION - 2026-08-25.md':'Six-source preservation workflow and direct human review; closed under current guidelines, no continuing authority.',
'GC STOP-009 OPERATIONAL RESTRICTIONS WITHDRAWAL OWNER DECISION - 2026-08-30.md':'Withdraws special owner-only browser restrictions prospectively; does not negate incident evidence or source-change prohibition.',
'GC GPT-6 ACTIVATION - 2026-10-08/CLOSEOUT.md':'GPT-6 activated October 8 with owner acceptance; workflow generation change is not a cause finding about exporter defects.',
'GC GPT-6 EXPORT MAINTENANCE ISSUES - 2026-10-18/GPT-6 Export Maintenance Issues Assessment Report - 2026-10-18.md':'Historical parser did not recognize timestamp model suffix; 84 draft responses misread. Application parsing defect is not transcript branch evidence.',
}
O='GC CHATGPT EXPORTER ISSUES - 2026-10-10/'
DOCS.update({O+k:v for k,v in {
'ChatGPT Exporter Defect Report - 2026-10-10.md':'6.12.1 missing venue names/internal representations; 6.13.0 partial improvement; not proof of GPT-6 rollout causation.',
'ChatGPT Exporter and Native Copy Comparison Report - 2026-10-13.md':'Visible Worked paragraphs and native copy differ; source-section attribution flattened, not established hidden reasoning.',
'ChatGPT Exporter Thought Process Off-On Comparison - 2026-10-14.md':'E7/E8 differ by six process blocks and 4,732 bytes under documented setting change; source prompts unchanged.',
'ChatGPT Exporter Preferred Settings Owner Decision - 2026-10-13.md':'Model-name On and Prompt/Response role preferences; labels existed earlier, not introduction-date evidence.',
'ChatGPT Exporter Version and Settings Policy Clarification - 2026-10-14.md':'Rolling official release policy retained; settings interpreted in evolving UI.',
'ChatGPT Exporter Official Assessment Report - 2026-10-16.md':'6.13.1 E9 resolves screened raw citation/entity/link artifacts; four visible Worked paragraphs accepted with attribution limitation; partial citation validation.',
'ChatGPT Exporter Official Closeout Report - 2026-10-16.md':'Complete with limitations; retained E1-E9; owner acceptance later recorded in PLANS.',
'Grand Chronology Codex Session Report and Handoff - 2026-10-12.md':'Title variation and owner-entered capitalization discrepancy are distinct from exporter damage; records activation and controlled tests.',
'ChatGPT Exporter Support Message - SENT - 2026-10-10.md':'Owner-reported developer message describes missing venue names; no developer causal confirmation.',
'PLANS.md':'Explicit October 16 owner acceptance and closure; visible Worked content accepted, Thought Process Off retained, 6.13.1 not permanent pin.'}.items()})
D='GC GPT-6 FIRST DRAFTS - 2026-10-16/'
DOCS.update({D+k:v for k,v in {
'GPT-6 First Drafts Read-Only Assessment Report - 2026-10-17.md':'All 14 compared; 54 preliminary paragraphs traced to visible Worked content. Source repetition and title discrepancies not export defects; citation-label limitations remain.',
'GPT-6 First Drafts Official Closeout Report - 2026-10-17.md':'All 14 placed and workbook entries validated under separate historical authority; exact hashes link present files to cohort.',
'PLANS.md':'Explicit owner direct comparison, acceptance and closure October 17; per-file hashes and metadata; no continuing operational authority.'}.items()})

def main():
 rows=[]
 def add(p,review,subject,relation,findings,authority='historical context; current authority remains canonical guidelines and this assignment',location='complete document'):
  b=p.read_bytes();rows.append({'source_id':f'H{len(rows)+1:03}','source_path':str(p),'title':p.name,'sha256':sha(b),'size_bytes':len(b),'historical_period':'July–October 2026; exact event dates in source' if not re.search(r'2026-\d\d-\d\d',str(p)) else '; '.join(dict.fromkeys(re.findall(r'2026-\d\d-\d\d',str(p)))),'review_level':review,'subject_matter':subject,'relationship_to_investigation':relation,'findings_or_decisions':findings,'authority_status':authority,'location':location})
 for rel,meaning in DOCS.items():add(H/rel,'complete substantive document reviewed','Exporter/preservation chronology','Context and attribution; not added to primary GPT-6 denominator',meaning)
 # Supporting structured records: parse all bytes; retain exact checks as evidence rather than running old programs.
 base=H/'GC CHATGPT CONVERSATION EXPORTER CONTROLLED FIDELITY TEST - 2026-07-28'
 for name in ['TEST_MATRIX.csv','DISCREPANCY_LOG.csv','SOURCE_AND_CONFIGURATION_INVENTORY.csv']:
  p=base/name;rs=list(csv.DictReader(p.open()));add(p,'complete CSV parsed; substantive result fields reviewed','Controlled test supporting records','Checks reported outcomes',f'{len(rs)} rows; selected-path checks and citation/fragment distinctions inspected.')
 manifest_summary=[]
 for p in sorted((base/'REFERENCE_MANIFESTS').glob('*.json')):
  d=json.loads(p.read_text());manifest_summary.append({'path':str(p),'conversation':d['conversation'],'active_path':d['active_path'],'counts':d['observed_normalized_counts']})
  add(p,'complete JSON parsed; graph/count and representation fields inspected; no new full narrative fact-check','Structured earlier-generation reference','Controls bound branch inference',f"{d['active_path']['nodes_outside_active_path_count']} off-path nodes; {d['active_path']['visible_user_assistant_text_fragment_count']} visible fragments; {d['observed_normalized_counts']}")
 check_rows=[]
 for row in csv.DictReader((base/'TEST_MATRIX.csv').open()):
  matches=list((base/'RAW_EXPORTS').rglob(row['preserved filename']));assert len(matches)==1
  p=matches[0];b=p.read_bytes();assert sha(b)==row['SHA-256'];assert len(b)==int(row['byte count'])
  add(p,'entire raw text screened; checksum/identity and supporting result reviewed','Earlier-generation controlled export','Secondary control only',row['branch result']+'; '+row['fragment result']+'; '+row['overall outcome'])
  check_rows.append({'run_id':row['run ID'],'path':str(p),'checksum_matches_matrix':True,'branch_result_reported':row['branch result']})
 for p in sorted((H/O/'evidence').glob('*.md')):
  r,ms,t=inspect(p);add(p,'complete raw bytes parsed and compared at every answer position','GPT-6 historical test capture','Repeated same-ID state comparison','Preserved test rendition; citation/entity/settings differences documented; no structural alternative branches detected.')
 z=H/O/'evidence/2026-10-09-conversations.zip';zsummary=[]
 with zipfile.ZipFile(z) as a:
  assert a.testzip() is None
  for n in a.namelist():
   b=a.read(n);t=b.decode('utf-8');zsummary.append({'member':n,'bytes':len(b),'sha256':sha(b),'role_counts':dict(collections.Counter(re.findall(r'^#{2,6} (USER|ASSISTANT)\s*$',t,re.M))),'alternative_branch_markup':bool(re.search(r'Alternative branch|<details',t,re.I))})
  manifest=json.loads(a.read('manifest.json'));assert manifest[0]['conversation_id']=='6ac91cee-c724-83e9-a176-3b13924bd9ce'
 add(z,'ZIP integrity tested; all members read in memory; manifest and raw-role/branch structure inspected','Superpower 8.4.7 GPT-6 comparator','E4; not a primary Mark transcript','Six USER and ten ASSISTANT blocks; no alternative-branch markup; graph absent. No extraction or software execution.')
 p=H/'GC SUPERPOWER CHATGPT OPENAI EXPORT ACCOUNTING AUDIT - 2026-08-03/results/UNRESOLVED_ITEMS.csv'
 add(p,'complete five-row CSV reviewed','Earlier-generation branch divergence','Corroborates report and limits', 'Two alternate-branch classifications plus three unmatched identities; similarities alone are not new graph proof.')
 for p in sorted((H/'GC MARK ZHAO 6.10.0 EXPORT SETTINGS EVIDENCE - 2026-08-25').glob('*.png')):
  add(p,'image viewed','Historical settings screenshot','Corroborates settings decision','Thought Process Off, chronology-first filename menu, Year/Month/Day and 24h presentation visible across four screenshots; not proof of later per-file capture settings.',location='image surface')
 writecsv('GPT6_HISTORICAL_SOURCES_REGISTER.csv',rows)
 (W/'HISTORICAL_TECHNICAL_CHECKS.json').write_text(json.dumps({'controlled_reference_manifests':manifest_summary,'matrix_checksum_checks':check_rows,'E4_zip_members':zsummary},indent=2)+'\n')
 # Give every historical inventory item a disposition; screening is not falsely represented as substantive reading.
 inventory=list(csv.DictReader((W/'HISTORICAL_ALL_FILES.csv').open()));by={x['source_path']:x for x in rows}
 for r in inventory:
  if r['path'] in by:r['review_disposition']=by[r['path']]['review_level'];r['rationale']=by[r['path']]['findings_or_decisions']
  elif 'bad_utf8.txt' in r['path']:r['review_disposition']='excluded synthetic malformed-encoding fixture';r['rationale']='P-03 rebuild test fixture, not a historical source conversation or exporter decision.'
  elif r['screening']=='nontext inventory only':r['review_disposition']='inventory-only exclusion';r['rationale']='Binary/build/workbook/asset or unsupported auxiliary format; no independent claim relies on its uninspected content. Relevant settings evidence is separately registered.'
  else:r['review_disposition']='full-text discovery screening; not substantive independent source review';r['rationale']='Ancillary implementation evidence, superseded proposals, repeated policy snapshots, unrelated subject content, or background evidence; conclusions rely on the specifically registered outcome records. Not a claim of exhaustive manual review of every historical file.'
 writecsv('HISTORICAL_REVIEW_DISPOSITIONS.csv',inventory)
 print('Registered historical sources',len(rows),'substantive documents',len(DOCS))
if __name__=='__main__':main()
