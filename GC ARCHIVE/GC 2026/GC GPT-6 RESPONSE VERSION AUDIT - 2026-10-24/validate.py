#!/usr/bin/env python3
"""Reconcile outputs and verify source fingerprints without modifying a source."""
import csv,json,stat,hashlib,sys,re
from pathlib import Path
from audit import W,R,T,H,walk,sha,inspect,ROLE

def csvread(n):return list(csv.DictReader((W/n).open()))
def main():
 result={};inv=csvread('GPT6_FILE_INVENTORY.csv');allfiles=csvread('GPT6_ALL_FILES.csv');summ=csvread('GPT6_CONVERSATION_SUMMARY.csv');ev=csvread('GPT6_EVIDENCE_REGISTER.csv')
 actual={str(p) for p in walk(T) if p.is_file() and not p.is_symlink() and p.suffix.lower()=='.md'}
 assert len(actual)==22;assert {x['absolute_path'] for x in inv}==actual=={x['source_path'] for x in summ}=={x['source_path'] for x in ev}
 assert len(inv)==len(summ)==22;assert len({x['conversation_id'] for x in inv})==22;assert len({x['sha256'] for x in inv})==22
 assert sum(int(x['answer_positions']) for x in inv)==219
 assert sum(x['primary_status']=='D' for x in inv)==14;assert sum(x['primary_status']=='F' for x in inv)==8
 assert all(x['alternative_response_status']=='F' for x in inv);assert all(x['parsing_status']=='parsed' for x in inv)
 assert all(not x['issues'] and not x['prompt_sequence_deviations'] for x in csvread('STRUCTURE_REVIEW.csv'))
 assert all(x['classification']!='UNRESOLVED' for x in csvread('CANDIDATES.csv')+csvread('EXTENDED_SCREEN.csv'))
 assert all(x['interpretation']!='UNRESOLVED' for x in csvread('LITERAL_NUMERIC_MATCHES.csv'))
 assert all(x['suggested_prompts']=='OFF' and x['thinking_effort']=='HIGH' and x['model']=='GPT-6' for x in inv)
 data={p:Path(p).read_text().splitlines() for p in actual}
 for x in ev:
  lines=data[x['source_path']];n=int(x['line']);excerpt=x['exact_evidence'].splitlines();assert lines[n-1:n-1+len(excerpt)]==excerpt,x['finding_id'];assert sha(Path(x['source_path']).read_bytes())==x['source_hash']
 for name in ['CANDIDATES.csv','LITERAL_NUMERIC_MATCHES.csv']:
  for x in csvread(name):
   line=data[x['source_path']][int(x['line'])-1];match=x.get('match',x.get('query'));start=int(x['column'])-1;assert line[start:start+len(match)].lower()==match.lower()
 for x in csvread('HISTORICALLY_ATTRIBUTED_WORKED_PARAGRAPHS.csv'):
  lines=data[x['source_path']];n=int(x['line']);excerpt=x['exact_paragraph'].splitlines();assert lines[n-1:n-1+len(excerpt)]==excerpt
 for p in actual:
  _,ms,t=inspect(Path(p));heads={m['heading_line'] for m in ms};assert all(i+1 in heads for i,l in enumerate(t.splitlines()) if ROLE.fullmatch(l))
 result['coverage']={'all_regular_files':len(allfiles),'eligible':22,'examined':22,'unsupported':0,'unique_conversations':22,'assistant_positions':219,'evidence_rows':len(ev),'candidate_rows':len(csvread('CANDIDATES.csv')),'literal_matches':len(csvread('LITERAL_NUMERIC_MATCHES.csv')),'extended_matches':len(csvread('EXTENDED_SCREEN.csv')),'unresolved_candidates':0,'exact_location_checks':'PASS'}
 hist=csvread('GPT6_HISTORICAL_SOURCES_REGISTER.csv')
 for x in hist:assert Path(x['source_path']).is_file();assert sha(Path(x['source_path']).read_bytes())==x['sha256']
 result['historical_register']={'sources':len(hist),'path_hash_checks':'PASS'}
 # Verify fourteen present hashes against the historical acceptance document, not only current audit baseline.
 old=(H/'GC GPT-6 FIRST DRAFTS - 2026-10-16/PLANS.md').read_text()
 cohort=[x for x in inv if x['filename'].startswith('20261016-')]
 assert len(cohort)==14 and all(x['sha256'] in old for x in cohort);result['prior_cohort_hashes']='14/14 match historical PLANS acceptance baseline'
 baseline=json.loads((W/'SOURCE_BASELINE.json').read_text());changes=[]
 for b in baseline:
  p=Path(b['path'])
  try:
   s=p.lstat();now={'size':s.st_size,'mtime_ns':s.st_mtime_ns,'mode':s.st_mode,'flags':getattr(s,'st_flags',0)}
   if stat.S_ISREG(s.st_mode):now['sha256']=sha(p.read_bytes())
   for k,v in now.items():
    if k in b and b[k]!=v:changes.append({'path':str(p),'field':k,'before':b[k],'after':v})
  except OSError as e:changes.append({'path':str(p),'error':str(e)})
 orig={b['path'] for b in baseline};nowpaths={str(p) for root in (T,H,R/'GC TEXT FILES/GC INDEX') for p in walk(root)}
 additions=sorted(nowpaths-orig)
 result['source_preservation']={'baseline_records':len(baseline),'changed_fields':changes,'added_source_paths':additions,'scope':'all GC 2026 files; entire GPT-6 tree; index package; root governing documents; preexisting assignment. atime, ACLs, xattrs and unrelated repository paths not certified.'}
 assert not changes and not additions,'Source preservation mismatch'
 forbidden=[]
 for p in W.rglob('*'):
  if p.is_symlink() or p.name in ('__pycache__','node_modules','.venv') or p.suffix in ('.pyc','.dmg','.app'):forbidden.append(str(p))
 result['workspace_cleanup']={'ineligible_paths':forbidden};assert not forbidden
 report=(W/'GPT6_RESPONSE_VERSION_AUDIT.md').read_text()
 assert len(re.findall(r'^## \d+\.',report,re.M))==18
 assert len(re.findall(r'^\d+\. \*\*',report,re.M))==20
 checked_links=0
 for p in W.glob('*.md'):
  for target in re.findall(r'\]\(<(/[^>]+)>\)',p.read_text()):
   assert Path(target).exists(),(p,target)
   checked_links+=1
 result['document_review']={'numbered_report_sections':18,'explicit_research_answers':20,'existing_local_link_targets_checked':checked_links}
 pairs=csvread('HISTORICAL_CAPTURE_COMPARISONS.csv')
 assert len(pairs)==21 and all(x['same_prompts']=='True' for x in pairs)
 assert sum(x['same_responses']=='True' for x in pairs)==5
 result['capture_comparisons']={'pairs':21,'same_prompts':21,'same_responses':5,'differing_responses':16}
 result['status']='PASS'
 (W/'VALIDATION_RESULTS.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
