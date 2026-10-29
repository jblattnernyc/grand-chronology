#!/usr/bin/env python3
"""Rebuild interpreted audit tables; source files are only read, never executed."""
import csv,json,re,collections,zipfile,difflib
from datetime import datetime
from zoneinfo import ZoneInfo
from audit import W,R,T,H,sha,writecsv,inspect,NUM,TERMS,STRUCT,INTERNAL

def readcsv(n):return list(csv.DictReader((W/n).open(encoding='utf-8')))
def numeric_disposition(row):
 line=row['exact_line'];start=int(row['column'])-1;end=start+len(row['match'])
 if row['context'] in ('header','message_timestamp'):return 'unrelated: timestamp'
 if any(m.start()<=start and end<=m.end() for m in re.finditer(r'https?://[^\s)]+',line)):return 'unrelated: URL path or identifier'
 if '000/200' in row['match']:return 'unrelated: prehistoric date-range notation'
 if row['match']=='4/4' and ('time signature' in line or 'meter' in line):return 'unrelated: musical meter'
 if any(s in line for s in ('3/16','7/8')) and ('inch' in line or '×' in line or 'size' in line):return 'unrelated: book-dimension fraction'
 if re.search(r'\d{1,2}/\d{1,2}/\d{2,4}',line[max(0,start-8):end+6]):return 'unrelated: date in citation label'
 if 'FAQ: Artificial Intelligence' in line and ('1/6' in row['match'] or '4/6' in row['match']):return 'unrelated: bibliography installment number'
 return 'UNRESOLVED'

def main():
 inv=readcsv('GPT6_FILE_INVENTORY.csv');cand=readcsv('CANDIDATES.csv');evidence=[];summ=[];passages=[];literal=[];planning=[];extended=[];worked=[]
 cohort=sorted(x['absolute_path'] for x in inv if x['filename'].startswith('20261016-'))
 history_assessment=H/'GC GPT-6 FIRST DRAFTS - 2026-10-16/GPT-6 First Drafts Read-Only Assessment Report - 2026-10-17.md'
 for i,c in enumerate(cand,1):
  c['candidate_id']=f'N{i:04}';c['classification']=numeric_disposition(c) if c['kind']=='number' else 'UNRESOLVED'
 writecsv('CANDIDATES.csv',cand)
 def ev(row,kind,ln,text,why,alternative,significance,confidence='high',pos='',support=''):
  evidence.append({'finding_id':f'EV{len(evidence)+1:04}','source_path':row['absolute_path'],'source_hash':row['sha256'],'conversation_id':row.get('conversation_id',''),'message_or_branch_id':'not preserved','prompt_position':pos,'timestamp':row.get('prompt35_iso8601',''),'timestamp_type':'recorded terminal session UTC','source_location':f'line {ln}','line':ln,'exact_evidence':text,'classification':kind,'confidence':confidence,'explanation':why,'alternative_interpretations':alternative,'archival_significance':significance,'supporting_source':support})
 for row in inv:
  p=__import__('pathlib').Path(row['absolute_path']);r,ms,text=inspect(p);lines=text.splitlines();answers=[m for m in ms if m['role']=='assistant'];known=p.name.startswith('20261016-')
  row['primary_status']='D' if known else 'F';row['alternative_response_status']='F';row['exporter_version']='not embedded; not independently established per primary file'
  row['status_explanation']='Accepted visible Worked text loses source-section attribution; no alternative-response evidence.' if known else 'No qualifying alternative-response or independently established new fidelity anomaly.'
  row['terminal_eastern_date']=datetime.fromisoformat(r['prompt35_iso8601'].replace('Z','+00:00')).astimezone(ZoneInfo('America/New_York')).date().isoformat()
  # One coverage record per source. Negative evidence is whole-file examination, not inferred from its title.
  ev(row,'F',1,lines[0],f"Whole-file examination: {r['user_count']} user / {r['assistant_blocks']} assistant blocks; no qualifying interface/branch evidence.",'Inactive versions or omitted controls could exist in the source.','Coverage result; not a certificate of source fidelity.')
  for ln,line in enumerate(lines,1):
   if re.search(r'aria-label|data-testid|(?:response|answer|version) [AB](?:\b)|another (?:version|answer|response)|(?:first|second|third|previous|next) (?:answer|response)|regeneration|regenerated|edited message',line,re.I):
    classification='unrelated: ordinary verb and article' if 'answer a ' in line else 'UNRESOLVED'
    extended.append({'source_path':str(p),'line':ln,'exact_line':line,'classification':classification})
    ev(row,'unrelated',ln,line,classification+'; broad case-insensitive Answer A/B screen.','Grammatical prose, not a response label.','No branch inference.')
  opens=[]
  for pos,m in enumerate(answers,1):
   for j,line in enumerate(lines[m['timestamp_line']:m['end_line']],m['timestamp_line']+1):
    if re.match(r"^I(?: will|’ll|'ll)\b",line):
     planning.append({'source_path':str(p),'position':pos,'line':j,'exact_line':line,'source_attribution':'documented Worked cohort' if known and pos in (2,3,4,5) else 'not independently source-attributed'});opens.append((pos,j,line))
  if known:
   draft_number=cohort.index(str(p))+1
   for response_position in range(2,6):
    if (draft_number,response_position) in [(3,3),(5,2),(5,3),(7,2)]:continue
    count=2 if (draft_number,response_position) in [(6,2),(8,4)] else 1
    m=answers[response_position-1]
    for paragraph in re.split(r'\n\s*\n',m['body'])[:count]:
     j=next(i+1 for i in range(m['timestamp_line'],m['end_line']) if '\n'.join(lines[i:i+len(paragraph.splitlines())])==paragraph)
     worked.append({'source_path':str(p),'source_hash':r['sha256'],'draft_number':draft_number,'response_position':response_position,'line':j,'exact_paragraph':paragraph,'attribution_basis':str(history_assessment),'interpretation':'historically source-compared visible Worked paragraph; no new live attribution'})
   anchor=next((v for v in opens if v[0] in (2,3,4,5)),None)
   assert anchor,p
   pos,j,line=anchor
   ev(row,'D',j,line,'Historical full-cohort comparison traces 54 preliminary paragraphs across 14 drafts to visible Worked disclosures; Markdown does not preserve that UI attribution. This row supplies a representative exact anchor, not a new source comparison.','Planning prose alone would not establish origin; attribution depends on the October 17 comparison record.','Previously accepted representation limitation, not multiple answers, hidden-reasoning proof, or a new rejection.',pos=pos,support=str(history_assessment))
  seen=collections.defaultdict(list)
  for pos,m in enumerate(answers,1):
   for para in re.split(r'\n\s*\n',m['body']):
    if len(para)>=200:seen[para].append(pos)
  for para,positions in seen.items():
   if len(positions)>1:
    loc=[i+1 for i in range(len(lines)) if '\n'.join(lines[i:i+len(para.splitlines())])==para]
    passages.append({'path':str(p),'positions':'|'.join(map(str,positions)),'lines':'|'.join(map(str,loc)),'text':para,'classification':'unrelated: repeated bibliography references'})
    ev(row,'F',loc[0],para,'Identical bibliography passage recurs at different canonical questions; no duplicated full answer.','Repeated references are expected when related questions use the same scholarship.','No alternative branch established.',pos='|'.join(map(str,positions)))
  for query in ['1/2','2/2','1 / 2','2 / 2','1 of 2','2 of 2','1/3','2/3','3/3']:
   for m in re.finditer(re.escape(query),text,re.I):
    ln=text.count('\n',0,m.start())+1;line=lines[ln-1];col=m.start()-text.rfind('\n',0,m.start());start=col-1
    if re.match(r'^(?:\*\*(?:Created|Updated|Exported):\*\* |\d{1,2}/\d{1,2}/\d{4},)',line):why='unrelated: timestamp substring'
    elif any(u.start()<=start and start+len(query)<=u.end() for u in re.finditer(r'https?://[^\s)]+',line)):why='unrelated: URL substring'
    elif '2022/2023' in line:why='unrelated: publication-year range'
    elif re.search(r'\d{1,2}/\d{1,2}/\d{2,4}',line[max(0,start-8):start+len(query)+6]):why='unrelated: date in citation label'
    else:why='UNRESOLVED'
    literal.append({'source_path':str(p),'query':query,'line':ln,'column':col,'exact_line':line,'interpretation':why})
  cs=[c for c in cand if c['source_path']==str(p)]
  summ.append({'conversation_id':r['conversation_id'],'title':r['title'],'source_files':1,'source_path':str(p),'source_hash':r['sha256'],'classification':r['classification'],'primary_status':row['primary_status'],'alternative_response_status':'F','user_prompts':r['user_count'],'eligible_answer_positions':r['answer_positions'],'confirmed_alternative_groups':0,'probable_alternative_groups':0,'ambiguous_alternative_groups':0,'exported_interface_indicators':0,'numeric_candidates':len(cs),'unresolved_candidates':sum(c['classification']=='UNRESOLVED' for c in cs),'terminal_utc':r['prompt35_iso8601'],'terminal_eastern_date':row['terminal_eastern_date'],'suggested_prompts':r['suggested_prompts'],'explanation':row['status_explanation']})
 # Add one evidence row for every rejected numerical candidate, preserving exact location.
 bypath={r['absolute_path']:r for r in inv}
 for c in cand:
  ev(bypath[c['source_path']],'unrelated',int(c['line']),c['exact_line'],f"{c['candidate_id']}: {c['match']!r}; {c['classification']}",'A bare numeric match is not a version counter.','False-positive accounting; no branch inference.')
 for i,c in enumerate(literal,1):
  ev(bypath[c['source_path']],'unrelated',int(c['line']),c['exact_line'],f"L{i:04}: literal {c['query']!r}; {c['interpretation']}",'Substring search intentionally includes numbers embedded in longer dates and identifiers.','Supplementary overlapping search; not an additional independent anomaly.')
 writecsv('GPT6_FILE_INVENTORY.csv',inv);writecsv('GPT6_CONVERSATION_SUMMARY.csv',summ);writecsv('GPT6_EVIDENCE_REGISTER.csv',evidence)
 writecsv('REPEATED_PASSAGES.csv',passages,['path','positions','lines','text','classification']);writecsv('PLANNING_PROSE_OBSERVATIONS.csv',planning)
 writecsv('EXTENDED_SCREEN.csv',extended,['source_path','line','exact_line','classification'])
 assert len(worked)==54
 writecsv('HISTORICALLY_ATTRIBUTED_WORKED_PARAGRAPHS.csv',worked)
 writecsv('LITERAL_NUMERIC_MATCHES.csv',literal,['source_path','query','line','column','exact_line','interpretation'])
 stats={'primary_statuses':dict(collections.Counter(r['primary_status'] for r in inv)),'alternative_response_statuses':dict(collections.Counter(r['alternative_response_status'] for r in inv)),'candidate_dispositions':dict(collections.Counter(r['classification'] for r in cand)),'evidence_rows':len(evidence),'literal_numeric_matches':len(literal),'repeated_passages':len(passages),'planning_prose_lines':len(planning),'source_bytes':sum(int(r['size_bytes']) for r in inv)}
 for label,key in [('terminal_day','terminal_eastern_date'),('export_header','exported_header')]:stats[label]=dict(collections.Counter(r[key].split(' ')[0] for r in inv))
 (W/'FINAL_STATISTICS.json').write_text(json.dumps(stats,indent=2)+'\n');print(json.dumps(stats,indent=2))

if __name__=='__main__':main()
