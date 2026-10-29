import json,collections
from pathlib import Path
W=Path('/var/folders/q9/5qjrvd516d7db1rvcsz8tvmw0000gn/T/gc-branch-audit-20261026-v367xz6h')
cs=json.loads((W/'targets.json').read_text())
allmeta=collections.Counter(); alltypes=collections.Counter()
for c in cs:
 m=c['mapping'];children=collections.defaultdict(list);issues=[]
 for k,n in m.items():
  if n.get('parent') is not None:
   children[n['parent']].append(k)
   if n['parent'] not in m:issues.append(('missing_parent',k,n['parent']))
  msg=n.get('message') or {};allmeta.update((msg.get('metadata') or {}).keys());alltypes[(msg.get('author',{}).get('role'),msg.get('content',{}).get('content_type'))]+=1
 active=[];k=c['current_node']
 while k in m and k not in active:active.append(k);k=m[k].get('parent')
 if k is not None:issues.append(('path_end',k))
 branches={k:v for k,v in children.items() if len(v)>1}
 print('\nCONV',c['title'].strip(),c['conversation_id'],'nodes',len(m),'active',len(active),'off',len(set(m)-set(active)),'branches',len(branches),'issues',issues)
 for k,ns in branches.items():
  print('FORK',k)
  for a in [k]+ns:
   n=m.get(a,{});msg=n.get('message') or {};print(a,'role',msg.get('author',{}).get('role'),'type',msg.get('content',{}).get('content_type'),'text',str(msg.get('content',{}))[:260])
 print('ROLES_TYPES',dict(collections.Counter((n.get('message') or {}).get('author',{}).get('role','null')+':'+(n.get('message') or {}).get('content',{}).get('content_type','null') for n in m.values())))
print('METAKEYS',allmeta);print('TYPES',alltypes)
