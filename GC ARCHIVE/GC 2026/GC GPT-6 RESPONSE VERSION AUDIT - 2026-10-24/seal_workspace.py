#!/usr/bin/env python3
"""Inventory the active research package. Does not set flags, move files, or use Git."""
import stat
from audit import W,sha,writecsv

def main():
 rows=[]
 for p in sorted(W.rglob('*')):
  assert not p.is_symlink(),p
  if not p.is_file():continue
  assert p.suffix not in ('.pyc','.dmg') and p.name not in ('.DS_Store',),p
  if p.name in ('CHECKSUMS.sha256','FINAL_WORKSPACE_INVENTORY.csv'):continue
  b=p.read_bytes();rows.append({'relative_path':str(p.relative_to(W)),'bytes':len(b),'sha256':sha(b),'purpose':'original user assignment' if p.name.startswith('GC_GPT-6_RESPONSE_VERSION_AUDIT_CODEX_PROMPT') else 'audit evidence, interpretation, or reproducible code'})
 writecsv('FINAL_WORKSPACE_INVENTORY.csv',rows)
 files=sorted(p for p in W.rglob('*') if p.is_file() and p.name!='CHECKSUMS.sha256')
 (W/'CHECKSUMS.sha256').write_text(''.join(sha(p.read_bytes())+'  '+str(p.relative_to(W))+'\n' for p in files))
 for line in (W/'CHECKSUMS.sha256').read_text().splitlines():
  digest,name=line.split('  ',1);assert sha((W/name).read_bytes())==digest
 print('Payload files',len(rows),'checksum entries',len(files),'total workspace files',len(files)+1,'all verify')
if __name__=='__main__':main()
