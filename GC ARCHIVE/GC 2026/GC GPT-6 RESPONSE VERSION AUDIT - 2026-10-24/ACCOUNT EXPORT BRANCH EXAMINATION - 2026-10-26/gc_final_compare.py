exec(open('/tmp/gc_refine.py').read().split('rs=json.loads')[0])
from urllib.parse import urlsplit,parse_qsl,urlencode

def key(url):
 p=urlsplit(html.unescape(url));return p.netloc.lower().removeprefix('www.')+p.path.rstrip('/')+('?' + urlencode([(k,v) for k,v in parse_qsl(p.query) if not k.startswith('utm_')]) if any(not k.startswith('utm_') for k,v in parse_qsl(p.query)) else '')
def pairnorm(a,b):
 b=re.sub(r'\\\[\[.*?\\\]','',b,flags=re.S)
 urls={key(m[1]):' LINKTOKEN'+str(i)+' ' for i,m in enumerate(re.finditer(r'<Link\b[^>]*?\burl="([^"]*)"[^>]*?/>',a))}
 for i,m in enumerate(re.finditer(r'\[([^\]]*)\]\((https?://(?:[^()\s]|\([^()]*\))*)\)',a)):
  urls.setdefault(key(m[2]),' LINKMD'+str(i)+' ')
 a=re.sub(r'\[([^\]]*)\]\((https?://(?:[^()\s]|\([^()]*\))*)\)',lambda m:urls[key(m[2])],a)
 a=re.sub(r'<Link\b[^>]*?\burl="([^"]*)"[^>]*?/>',lambda m:urls[key(m[1])],a)
 b=re.sub(r'\[([^\]]*)\]\((https?://(?:[^()\s]|\([^()]*\))*)\)',lambda m:urls.get(key(m[2]),m[0]),b)
 def tokens(s):return re.findall(r'\w+',norm(s.replace('\\(', '(').replace('\\)', ')')).replace('<text></text>',''))
 return tokens(a),tokens(b)
rs=json.loads((W/'comparisons.json').read_text());out=[]
for r in rs:
 a,b=pairnorm(r['joined'],r['markdown']);r['body_tokens_equal']=a==b
 r['remaining_diffs']=[{'op':op,'json':' '.join(a[i:j]),'md':' '.join(b[k:l])} for op,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if op!='equal']
 if a!=b:out.append(r)
(W/'final_comparisons.json').write_text(json.dumps(rs,indent=2));print('MATCH',len(rs)-len(out),'RESIDUAL',len(out))
for r in out:print(r['title'],r['position'],json.dumps(r['remaining_diffs'],ensure_ascii=False))
