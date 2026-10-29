#!/usr/bin/env python3
"""Read-only source audit. All outputs are confined to this script's workspace."""
import csv,hashlib,json,re,os,stat,sys,itertools,difflib
from pathlib import Path
from collections import Counter,defaultdict
W=Path(__file__).resolve().parent
R=W.parent
T=R/'GC TEXT FILES/GC GPT-6'
H=R/'GC ARCHIVE/GC 2026'
UUID=r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}'
ROLE=re.compile(r'^#{2,6}[ \t]+(Prompt|Response|User|Assistant|ChatGPT|You|Thoughts?)[ \t]*:?[ \t]*$',re.I)
STAMP=re.compile(r'^\d{1,2}/\d{1,2}/\d{4},\s+\d{1,2}:\d{2}(?::\d{2})?\s+[AP]M(?:\s+·\s+\S+)?\s*$',re.I)
TERMS=re.compile(r'\b(?:try\s+(?:(?:a\s+)?(?:different|separate)|another)\s+(?:response|answer)(?:\s+for\s+review)?|regenerat(?:e|ed|ing|ion)(?:\s+(?:response|answer))?|alternat(?:e|ive)\s+(?:response|answer)|(?:response|message)\s+versions?|retry|try\s+again|alternative\s+branch|previous\s+(?:response|answer)|next\s+(?:response|answer)|edit(?:ed)?\s+prompt|which\s+(?:response|answer)\s+do\s+you\s+prefer)\b',re.I)
NUM=re.compile(r'(?<!\d)(?:\d{1,3}\s*/\s*\d{1,3}|\d{1,3}\s+of\s+\d{1,3})(?!\d)',re.I)
STRUCT=re.compile(r'<\s*/?\s*(?:details|summary)\b|(?:parent_id|message_id|current_node|branch_id|data-message-id)|(?:response|version|answer)\s+[1-9]\d*\s+(?:of|/)\s+\d+',re.I)
INTERNAL=re.compile(r'[\ue000-\uf8ff]|\bturn\d+(?:search|view|fetch|news)\d+\b')
def sha(b):return hashlib.sha256(b).hexdigest()
def writecsv(name,rows,fields=None):
 fields=fields or list(dict.fromkeys(k for row in rows for k in row))
 with (W/name).open('w',newline='',encoding='utf-8') as f:
  d=csv.DictWriter(f,fieldnames=fields);d.writeheader();d.writerows(rows)
def walk(root):
 for base,ds,fs in os.walk(root,followlinks=False):
  ds[:]=sorted(ds)
  for n in sorted(fs):yield Path(base)/n

def parse(text):
 lines=text.splitlines();heads=[];fence=None
 for i,line in enumerate(lines):
  m=re.match(r'^\s*(`{3,}|~{3,})',line)
  if m:
   token=m[1]
   if fence is None:fence=token[0]
   elif fence==token[0]:fence=None
   continue
  m=ROLE.fullmatch(line)
  if m and not fence:
   j=i+1
   while j<len(lines) and not lines[j].strip():j+=1
   if j<len(lines) and STAMP.fullmatch(lines[j]):heads.append((i,j,m[1].lower()))
 msgs=[]
 for n,(i,j,label) in enumerate(heads):
  end=heads[n+1][0] if n+1<len(heads) else len(lines)
  body='\n'.join(lines[j+1:end]).strip()
  body=re.sub(r'\n+---\n+Powered by \[ChatGPT Exporter\].*\Z','',body,flags=re.S)
  role='user' if label in ('prompt','user','you') else ('thought' if label.startswith('thought') else 'assistant')
  msgs.append({'role':role,'label':label,'heading_line':i+1,'timestamp_line':j+1,'end_line':end,'timestamp':lines[j], 'body':body})
 return msgs

def field(text,label):
 return re.findall(r'^'+re.escape(label)+r':[ \t]*(.*?)[ \t]*$',text,re.M|re.I)
def inspect(p):
 b=p.read_bytes();text=b.decode('utf-8');msgs=parse(text);users=[m for m in msgs if m['role']=='user'];answers=[m for m in msgs if m['role']=='assistant']
 meta=[m for m in users if field(m['body'],'AI-GENERATED TITLE') and field(m['body'],'TIMESTAMP')]
 mt=meta[-1]['body'] if len(meta)==1 else ''
 header='\n'.join(text.splitlines()[:msgs[0]['heading_line']-1]) if msgs else ''
 ids=re.findall(r'https://(?:chatgpt.com|chat.openai.com)/(?:c|share)/('+UUID+')',header)
 hid=sorted(set(ids));pid=field(mt,'CONVERSATION ID')
 validpid=pid[0] if len(pid)==1 and re.fullmatch(UUID,pid[0]) else ''
 cid=validpid if pid else (hid[0] if len(hid)==1 else '')
 row={'absolute_path':str(p),'relative_path':str(p.relative_to(T)) if p.is_relative_to(T) else str(p.relative_to(R)), 'filename':p.name,'size_bytes':len(b),'sha256':sha(b),'extension':p.suffix,'parsing_status':'parsed' if msgs else 'unsupported','title':text.splitlines()[0].removeprefix('# '),'conversation_id':cid,'header_uuid':'|'.join(hid),'prompt35_uuid':'|'.join(pid),'ai_generated_title':'|'.join(field(mt,'AI-GENERATED TITLE')),'session_timestamp_line':'|'.join(field(mt,'TIMESTAMP')),'prompt35_iso8601':'|'.join(re.findall(r'ISO 8601:\s*(\d{4}-\d\d-\d\dT[^ ]+)',mt)),'model':'|'.join(field(mt,'MODEL')),'assistant':'|'.join(field(mt,'ASSISTANT')),'thinking_effort':'|'.join(field(mt,'THINKING EFFORT')),'suggested_prompts':'|'.join(field(mt,'SUGGESTED PROMPTS')),'classification':'draft' if 'GC DRAFTS' in p.parts else ('extra' if 'GC EXTRA CHATS' in p.parts else ('protocol_error' if 'GC PROTOCOL ERRORS' in p.parts else 'official_topic')),'user_count':len(users),'assistant_blocks':len(answers),'answer_positions':sum(m['role']=='assistant' and (i==0 or msgs[i-1]['role']=='user') for i,m in enumerate(msgs)), 'role_labels':'|'.join(sorted(set(m['label'] for m in msgs))),'exporter_model_labels':'|'.join(sorted(set(m['timestamp'].split(' · ')[1] for m in msgs if ' · ' in m['timestamp']))),'first_message_timestamp':msgs[0]['timestamp'] if msgs else '', 'filename_timestamp_literal':p.name.split('-ChatGPT-')[0], 'metadata_block_line':meta[0]['heading_line'] if len(meta)==1 else '', 'primary_status':'F'}
 for k in ('Created','Updated','Exported'):
  found=re.search(r'^\*\*'+k+r':\*\*\s*(.*?)\s*$',header,re.M);row[k.lower()+'_header']=found[1] if found else ''
 return row,msgs,text

def candidates(row,msgs,text):
 out=[]
 for ln,line in enumerate(text.splitlines(),1):
  msg=next((m for m in msgs if m['heading_line']<=ln<=m['end_line']),None)
  for kind,rx in [('term',TERMS),('number',NUM),('structural',STRUCT),('internal_token',INTERNAL)]:
   matches=list(rx.finditer(line))
   if not matches:continue
   # Number runs within dates remain recorded to make denominator/false-positive handling explicit.
   for match in matches:
    context='header' if msg is None else ('message_timestamp' if ln==msg['timestamp_line'] else msg['role'])
    out.append({'source_path':row['absolute_path'],'source_hash':row['sha256'],'conversation_id':row['conversation_id'],'line':ln,'column':match.start()+1,'kind':kind,'match':match[0],'exact_line':line,'context':context,'message_heading_line':msg['heading_line'] if msg else '', 'classification':'unreviewed'})
 return out

def run():
 inv=[];allfiles=[];cand=[];messages=[];structures=[];parsed={}
 for p in walk(T):
  s=p.lstat(); regular=stat.S_ISREG(s.st_mode)
  allfiles.append({'path':str(p),'relative_path':str(p.relative_to(T)),'size':s.st_size,'extension':p.suffix,'type':'regular' if regular else 'special','eligible':regular and p.suffix.lower()=='.md','sha256':sha(p.read_bytes()) if regular else ''})
  if not regular or p.suffix.lower()!='.md':continue
  try:row,ms,tx=inspect(p)
  except (UnicodeError,OSError) as exc:
   inv.append({'absolute_path':str(p),'relative_path':str(p.relative_to(T)),'filename':p.name,'size_bytes':s.st_size,'sha256':allfiles[-1]['sha256'],'extension':p.suffix,'parsing_status':str(exc),'primary_status':'U'})
   continue
  if not ms:row['primary_status']='U'
  inv.append(row);parsed[str(p)]=(row,ms,tx);cand.extend(candidates(row,ms,tx))
  ui=0;seen=defaultdict(list)
  for i,m in enumerate(ms):
   if m['role']=='user':ui+=1
   messages.append({'source_path':str(p),'conversation_id':row['conversation_id'],'prompt_position':ui, **{k:v for k,v in m.items() if k!='body'},'body_sha256':sha(m['body'].encode()),'body_characters':len(m['body']),'opening':m['body'][:250],'ending':m['body'][-250:]})
   if m['role']=='assistant':seen[sha(m['body'].encode())].append(ui)
  issues=[]
  roles=[m['role'] for m in ms]
  if roles!=['user','assistant']*len([x for x in roles if x=='user']):issues.append('nonalternating roles')
  for h,ps in seen.items():
   if len(ps)>1:issues.append('exact repeated assistant body at '+str(ps))
  if row['header_uuid']!=row['prompt35_uuid']:issues.append('identity field discrepancy')
  # Canonical prompts are read from authoritative documentation; x only substitutes subject.
  template=re.search(r'Fixed template for Grand Chronology sessions:\n\n(.*?)\n\nPrompt #1', (R/'GC_GUIDELINES.md').read_text(),re.S)[1]
  canon=[re.sub(r'^\d+\. ','',v) for v in template.splitlines()]
  us=[m['body'] for m in ms if m['role']=='user'];topic=''
  if len(us)>1:
   x=re.fullmatch(r'Could you please explain (.+) in depth\?',us[1]);topic=x[1] if x else ''
  expected=list(range(1,36)) if row['classification']=='official_topic' else [1,2,14,30,31,35]
  deviations=[]
  if len(us)!=len(expected):deviations.append('count')
  for pos,(body,n) in enumerate(zip(us,expected),1):
   if n==1:ok=bool(re.fullmatch(r'What is .+\?',body))
   elif n==35:ok=bool(field(body,'AI-GENERATED TITLE')) and 'Could you please provide a summary of this conversation?' in body
   else:ok=body==re.sub(r'\bx\b',lambda _:topic,canon[n-1])
   if not ok:deviations.append(str(pos))
  structures.append({'source_path':str(p),'expected_profile':'35 prompts' if len(expected)==35 else 'six-prompt draft','prompt_sequence_deviations':'|'.join(deviations),'issues':'|'.join(issues),'topic_from_prompt2':topic})
 writecsv('GPT6_FILE_INVENTORY.csv',inv);writecsv('GPT6_ALL_FILES.csv',allfiles);writecsv('CANDIDATES.csv',cand);writecsv('MESSAGE_REGISTER.csv',messages);writecsv('STRUCTURE_REVIEW.csv',structures)
 comparisons=[]
 groups=defaultdict(list)
 for row,ms,tx in parsed.values():groups[row['conversation_id'] or row['absolute_path']].append((row,ms,tx))
 for cid,group in groups.items():
  for (a,am,at),(b,bm,bt) in itertools.combinations(group,2):comparisons.append(compare(a,am,b,bm))
 writecsv('REPEATED_EXPORT_COMPARISONS.csv',comparisons,['conversation_id','path_a','path_b','same_bytes','same_prompts','same_responses','different_answer_positions'])
 summary={'files':len(inv),'all_regular_files':sum(x['type']=='regular' for x in allfiles),'unique_recorded_ids':len(set(x.get('conversation_id') for x in inv if x.get('conversation_id'))),'classes':dict(Counter(x.get('classification','undetermined') for x in inv)),'counts':dict(Counter(str((x.get('user_count'),x.get('assistant_blocks'))) for x in inv)),'candidate_kinds':dict(Counter(x['kind'] for x in cand)),'assistant_positions':sum(x.get('answer_positions',0) for x in inv),'suggested_prompts':dict(Counter(x.get('suggested_prompts','unavailable') for x in inv)),'repeated_groups':sum(len(g)>1 for g in groups.values())}
 (W/'SCAN_SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))

def compare(a,am,b,bm):
 au=[m['body'] for m in am if m['role']=='user'];bu=[m['body'] for m in bm if m['role']=='user'];aa=[m['body'] for m in am if m['role']=='assistant'];ba=[m['body'] for m in bm if m['role']=='assistant']
 return {'conversation_id':a['conversation_id'],'path_a':a['absolute_path'],'path_b':b['absolute_path'],'same_bytes':a['sha256']==b['sha256'],'same_prompts':au==bu,'same_responses':aa==ba,'different_answer_positions':'|'.join(str(i+1) for i,(x,y) in enumerate(itertools.zip_longest(aa,ba)) if x!=y)}
if __name__=='__main__':run()
