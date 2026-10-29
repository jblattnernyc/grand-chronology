import json,collections,zipfile,re,hashlib,datetime
from pathlib import Path
W=Path('/var/folders/q9/5qjrvd516d7db1rvcsz8tvmw0000gn/T/gc-branch-audit-20261026-v367xz6h');cs=json.loads((W/'targets.json').read_text());ids={c['conversation_id'] for c in cs};b=json.loads((W/'zip_baseline.json').read_text());p=Path(b['path']);sources=[];scan_count=0
with zipfile.ZipFile(p) as z:
 for name in z.namelist():
  if not re.fullmatch(r'conversations(?:-\d+)?\.json',name):continue
  raw=z.read(name);data=json.loads(raw);scan_count+=len(data)
  for index,c in enumerate(data):
   if c.get('conversation_id',c.get('id')) in ids:
    sources.append({'conversation_id':c['conversation_id'],'zip_member':name,'array_index':index,'member_sha256':hashlib.sha256(raw).hexdigest()})
checks=[];allmeta=collections.Counter();types=collections.Counter();meta_missing=0
for c in cs:
 m=c['mapping'];children=collections.defaultdict(list);roots=[]
 for k,n in m.items():
  assert n['id']==k
  msg=n.get('message')
  if msg:assert msg['id']==k
  parent=n.get('parent')
  if parent is None:roots.append(k)
  else:assert parent in m;children[parent].append(k)
  if msg:
   types[msg['author']['role']+':'+msg['content']['content_type']]+=1
   meta=msg.get('metadata',{});allmeta.update(meta.keys())
   if meta.get('parent_id') and meta['parent_id'] not in m:meta_missing+=1
 assert len(roots)==1
 stack=[roots[0]];visited=set();leaves=[]
 while stack:
  k=stack.pop();assert k not in visited;visited.add(k)
  if not children[k]:leaves.append(k)
  stack.extend(children[k])
 assert visited==set(m)
 checks.append({'conversation_id':c['conversation_id'],'root_count':len(roots),'node_count':len(m),'leaf_count':len(leaves),'fork_count':sum(len(v)>1 for v in children.values()),'connected_acyclic':True,'current_node_is_leaf':c['current_node'] in leaves,'leaf_ids':leaves})
f=json.loads((W/'feedback_matches.json').read_text())['matches'];assert all(x['id'] in next(c for c in cs if c['conversation_id']==x['conversation_id'])['mapping'] for x in f)
s=p.stat();assert hashlib.file_digest(p.open('rb'),'sha256').hexdigest()==b['sha256'];assert (s.st_size,s.st_mtime_ns,s.st_mode,s.st_flags)==(b['size'],b['mtime_ns'],b['mode'],b['flags'])
rows=json.loads((W/'inventory.json').read_text());assert all(hashlib.sha256(Path(r['source_path']).read_bytes()).hexdigest()==r['source_hash'] for r in rows)
result={'export_conversations_scanned':scan_count,'matches':len(sources),'unique_matches':len({s['conversation_id'] for s in sources}),'nodes':sum(x['node_count'] for x in checks),'leaves':sum(x['leaf_count'] for x in checks),'forks':sum(x['fork_count'] for x in checks),'types':dict(types),'feedback_count':len(f),'feedback_all_ids_resolve':True,'metadata_parent_ids_not_in_mapping':meta_missing,'zip_hash_size_mtime_mode_flags_unchanged':True,'all22_markdown_hashes_match_prior_audit':True,'graph_checks':checks}
(W/'verification.json').write_text(json.dumps(result,indent=2));(W/'source_locations.json').write_text(json.dumps(sources,indent=2));print(json.dumps({k:v for k,v in result.items() if k!='graph_checks'},indent=2));print('SOURCE_MEMBERS',sorted({x['zip_member'] for x in sources}))
