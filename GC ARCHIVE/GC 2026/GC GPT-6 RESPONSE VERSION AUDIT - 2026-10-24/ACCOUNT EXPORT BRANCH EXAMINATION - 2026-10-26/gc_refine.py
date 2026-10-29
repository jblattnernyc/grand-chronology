import json,re,html,difflib,collections
from pathlib import Path
W=Path('/var/folders/q9/5qjrvd516d7db1rvcsz8tvmw0000gn/T/gc-branch-audit-20261026-v367xz6h')
def norm(s):
 s=html.unescape(s)
 s=re.sub(r'\\\[\[.*?\\\]','',s,flags=re.S)
 s=re.sub(r'<Cite\b[^>]*?/>','',s)
 s=re.sub(r'<Entity\b[^>]*?\bvalue="([^"]*)"[^>]*?/>',lambda m:m[1],s)
 s=re.sub(r'<Link\b[^>]*?\btitle="([^"]*)"[^>]*?/>',lambda m:m[1],s)
 s=re.sub(r'\[([^\]]*)\]\((?:[^()]|\([^()]*\))*\)',lambda m:m[1],s)
 s=re.sub(r'^\s*\|?\s*:?-{2,}:?\s*(?:\|\s*:?-{2,}:?\s*)*\|?\s*$','',s,flags=re.M)
 s=s.replace('\\[','').replace('\\]','').replace('$$','').replace('\\(','').replace('\\)','')
 s=s.replace('\\','').replace('–','-').replace('—','-')
 s=re.sub(r'[*#_`|]','',s)
 return re.sub(r'\s+',' ',s).strip()
rs=json.loads((W/'comparisons.json').read_text());out=[]
for r in rs:
 aa=norm(r['joined']);bb=norm(r['markdown']);r['refined_equal']=aa==bb
 if aa!=bb:
  a=aa.split();b=bb.split();r['refined_diffs']=[{'op':op,'json':' '.join(a[i:j]),'md':' '.join(b[k:l])} for op,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if op!='equal'];out.append(r)
(W/'refined.json').write_text(json.dumps(rs,indent=2));print('EQUAL',len(rs)-len(out),'UNMATCHED',len(out))
for r in out:print('\n',r['title'],r['position'],json.dumps(r['refined_diffs'],ensure_ascii=False))
