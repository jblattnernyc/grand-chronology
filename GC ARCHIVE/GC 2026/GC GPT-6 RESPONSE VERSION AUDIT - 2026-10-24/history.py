#!/usr/bin/env python3
"""Inventory every historical file; screen text without executing historical code."""
import json,re,stat
from collections import Counter
from audit import W,R,H,walk,sha,writecsv,inspect,compare
RX=re.compile(r'Mark Zhao|ChatGPT Exporter|export.{0,35}fidelity|branch|response.version|message.version|regenerat|try.{0,20}(?:response|answer)|ChatGPT.{0,30}interface|GPT-6.{0,30}activat',re.I)
def main():
 rows=[];hits=[]
 for p in walk(H):
  s=p.lstat();row={'path':str(p),'relative_path':str(p.relative_to(H)),'size_bytes':s.st_size,'extension':p.suffix,'screening':'nontext inventory only','matching_lines':0}
  if stat.S_ISREG(s.st_mode) and p.suffix.lower() in {'.md','.txt','.json','.jsonl','.ndjson','.csv','.log','.py','.sql','.yaml','.mjs','.sh','.patch','.diff','.sha256'}:
   try:
    t=p.read_text(encoding='utf-8');row['screening']='complete text content screened';row['sha256']=sha(p.read_bytes())
    for n,line in enumerate(t.splitlines(),1):
     if RX.search(line):
      row['matching_lines']+=1
      if len(line)<4000:hits.append({'source_path':str(p),'line':n,'text':line})
   except (UnicodeError,OSError) as e:row['screening']='unreadable text: '+str(e)
  rows.append(row)
 writecsv('HISTORICAL_ALL_FILES.csv',rows);writecsv('HISTORICAL_SCREENING_HITS.csv',hits)
 ep=H/'GC CHATGPT EXPORTER ISSUES - 2026-10-10/evidence'
 data=[inspect(p) for p in sorted(ep.glob('*.md'))]
 from itertools import combinations
 out=[]
 for a,am,at in data:
  for b,bm,bt in [inspect(p) for p in (R/'GC TEXT FILES/GC GPT-6').rglob('*.md')]:
   if a['conversation_id']==b['conversation_id']:
    row=compare(a,am,b,bm);row['body_equal_excluding_updated_exported']=re.sub(r'^\*\*(?:Updated|Exported):\*\*.*\n','',at,flags=re.M)==re.sub(r'^\*\*(?:Updated|Exported):\*\*.*\n','',bt,flags=re.M);out.append(row)
 for (a,am,at),(b,bm,bt) in combinations(data,2):
  if a['conversation_id']==b['conversation_id']:out.append(compare(a,am,b,bm))
 writecsv('HISTORICAL_CAPTURE_COMPARISONS.csv',out)
 print('Historical file records',len(rows),Counter(r['screening'] for r in rows),'capture comparisons',len(out))
if __name__=='__main__':main()
