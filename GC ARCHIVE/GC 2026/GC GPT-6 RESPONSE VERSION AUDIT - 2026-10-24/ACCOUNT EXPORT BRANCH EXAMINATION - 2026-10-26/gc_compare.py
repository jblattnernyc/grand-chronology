import json,re,csv,hashlib,collections,importlib.util,difflib,html
from pathlib import Path
W=Path('/var/folders/q9/5qjrvd516d7db1rvcsz8tvmw0000gn/T/gc-branch-audit-20261026-v367xz6h')
spec=importlib.util.spec_from_file_location('prior',Path('GC GPT-6 RESPONSE VERSION AUDIT - 2026-10-24/audit.py'));prior=importlib.util.module_from_spec(spec);spec.loader.exec_module(prior)
cs=json.loads((W/'targets.json').read_text()); inv={r['conversation_id']:r for r in json.loads((W/'inventory.json').read_text())}
def text(m):return '\n'.join(x for x in m.get('content',{}).get('parts',[]) if isinstance(x,str))
def norm(s):
 s=re.sub(r'<Cite\b[^>]*?/>','',s)
 s=re.sub(r'<Entity\b[^>]*?\bvalue="([^"]*)"[^>]*?/>',lambda m:m[1],s)
 s=re.sub(r'<Link\b[^>]*?\btitle="([^"]*)"[^>]*?/>',lambda m:m[1],s)
 s=re.sub(r'\[([^\]]*)\]\([^\n]*?\)',lambda m:'' if re.fullmatch(r'\d+|[^\s]+(?: \+\d+)?',m[1]) else m[1],s)
 s=html.unescape(s).replace('\\','')
 s=re.sub(r'[*#_`|]','',s)
 return re.sub(r'\s+',' ',s).strip()
results=[];segments=[];summ=[];nodes=[]
for c in cs:
 cid=c['conversation_id'];m=c['mapping'];path=[];k=c['current_node']
 while k is not None:
  assert k in m and k not in path
  path.append(k);k=m[k].get('parent')
 path.reverse();aset=set(path);row=inv[cid];p=Path(row['source_path']);md=prior.parse(p.read_text());users=[x['body'] for x in md if x['role']=='user'];answers=[x['body'] for x in md if x['role']=='assistant'];groups=[]
 for k in path:
  msg=m[k].get('message') or {};role=msg.get('author',{}).get('role')
  if role=='user':groups.append({'id':k,'prompt':text(msg),'nodes':[]})
  elif role=='assistant':groups[-1]['nodes'].append(k)
 assert len(groups)==len(users)
 for i,(g,u,a) in enumerate(zip(groups,users,answers),1):
  texts=[k for k in g['nodes'] if m[k]['message']['content']['content_type']=='text'];assert texts
  final=text(m[texts[-1]]['message']); joined='\n\n'.join(text(m[k]['message']) for k in texts)
  # Thoughts are exported summaries, kept separate from answer texts.
  pre=[text(m[k]['message']) for k in texts[:-1]]
  eq=norm(joined)==norm(a);finaleq=norm(final)==norm(a)
  ratio=difflib.SequenceMatcher(None,norm(joined).split(),norm(a).split(),autojunk=False).ratio()
  r={'conversation_id':cid,'title':c['title'].strip(),'position':i,'user_id':g['id'],'prompt_exact':g['prompt']==u,'text_nodes':len(texts),'final_id':texts[-1],'normalized_joined_equal':eq,'normalized_final_equal':finaleq,'ratio':ratio,'md_line': [x for x in md if x['role']=='assistant'][i-1]['heading_line']}
  results.append(r);segments.append({**r,'prompt':g['prompt'],'markdown':a,'final':final,'joined':joined,'preliminary_texts':pre,'all_nodes':g['nodes']})
 for k,n in m.items():
  msg=n.get('message') or {};nodes.append({'conversation_id':cid,'node_id':k,'parent':n.get('parent'),'on_current_path':k in aset,'role':msg.get('author',{}).get('role'),'content_type':msg.get('content',{}).get('content_type'),'create_time':msg.get('create_time'),'text':text(msg),'metadata_keys':list((msg.get('metadata') or {}).keys())})
 summ.append({'conversation_id':cid,'title':c['title'].strip(),'nodes':len(m),'off_path':len(set(m)-aset),'prompts':len(groups),'source_hash_matches_prior':hashlib.sha256(p.read_bytes()).hexdigest()==row['source_hash'],'off_ids':list(set(m)-aset)})
(W/'comparisons.json').write_text(json.dumps(segments,indent=2));(W/'nodes.json').write_text(json.dumps(nodes,indent=2));(W/'summary.json').write_text(json.dumps(summ,indent=2))
print('SUMMARY',summ)
print('COUNTS',len(results),collections.Counter((r['prompt_exact'],r['normalized_joined_equal'],r['normalized_final_equal']) for r in results))
for r in sorted(results,key=lambda r:r['ratio'])[:30]:print('LOW',r)
for r in segments:
 if not r['normalized_joined_equal']:
  diffs=[]
  aa=norm(r['joined']).split();bb=norm(r['markdown']).split()
  for op,a,b,c,d in difflib.SequenceMatcher(None,aa,bb,autojunk=False).get_opcodes():
   if op!='equal':diffs.append({'op':op,'json':' '.join(aa[a:b]),'md':' '.join(bb[c:d])})
  r['diffs']=diffs
(W/'diffs.json').write_text(json.dumps([r for r in segments if 'diffs'in r],indent=2))
