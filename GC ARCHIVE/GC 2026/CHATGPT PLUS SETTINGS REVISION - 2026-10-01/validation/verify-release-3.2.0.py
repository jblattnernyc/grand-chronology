from pathlib import Path
import os,hashlib,json,plistlib,subprocess,stat
root=Path('/Users/john-blattner/Documents/GRAND CHRONOLOGY');b=root/'GC APPS/GC RUNNER/GC RUNNER BUILDER';w=root/'CHATGPT PLUS SETTINGS REVISION - 2026-10-01/validation'
app=b/'dist/Grand Chronology Runner.app';mounted=Path('/Volumes/Grand Chronology Runner v3.2.0/Grand Chronology Runner.app');dmg=b/'release/Grand Chronology Runner v3.2.0.dmg'
def manifest(path):
 out={}
 for base,dirs,files in os.walk(path,followlinks=False):
  for name in sorted(dirs+files):
   p=Path(base)/name;rel=str(p.relative_to(path))
   if p.is_symlink():out[rel]={'type':'symlink','target':os.readlink(p)}
   elif p.is_file():out[rel]={'type':'file','bytes':p.stat().st_size,'sha256':hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),'mode':stat.S_IMODE(p.stat().st_mode)}
   elif p.is_dir():out[rel]={'type':'directory'}
   else:raise RuntimeError(str(p))
 return out
assert manifest(app)==manifest(mounted),'DMG app mismatch'
result={'version':'3.2.0','app':str(app),'dmg':str(dmg),'bundle_entries':manifest(app),'dmg_sha256':hashlib.file_digest(dmg.open('rb'),'sha256').hexdigest(),'checks':{}}
for p in (app,mounted):
 info=plistlib.loads((p/'Contents/Info.plist').read_bytes())
 assert info['CFBundleShortVersionString']==info['CFBundleVersion']=='3.2.0'
 assert info['CFBundleIdentifier']=='com.johnblattner.grandchronology.v3_2'
 for tool,args in [('plist',['/usr/bin/plutil','-lint',str(p/'Contents/Info.plist')]),('signature',['/usr/bin/codesign','--verify','--deep','--strict',str(p)])]:
  q=subprocess.run(args,capture_output=True,text=True);result['checks'][str(p)+' '+tool]={'exit_code':q.returncode,'output':q.stdout+q.stderr}
  if p==mounted or tool=='plist':assert q.returncode==0,q.stderr
original=json.loads((w/'recovery-manifest.json').read_text())['copies']
installed=[x for x in original if x['source']=='/Applications/Grand Chronology Runner.app'][0]
assert manifest(Path(installed['source']))==installed['entries'],'Installed app changed'
for record in original:
 assert manifest(Path(record['copy']))==record['entries'],'Recovery copy changed'
result['installed_3.1.0_unchanged']=True;result['all_recovery_copies_reverified']=True
inputs=json.loads((w/'build-3.2.0-inputs.json').read_text());changes=[name for name,h in inputs.items() if hashlib.sha256((root/name).read_bytes()).hexdigest()!=h]
result['build_input_files_changed']=changes
assert changes==[],changes
protected=json.loads((w/'preservation-checks.json').read_text())['protected_file_checksums']
for name,h in protected.items():assert hashlib.sha256((root/name).read_bytes()).hexdigest()==h,name
result['protected_files_verified']=len(protected)
q=subprocess.run(['/usr/bin/file',str(app/'Contents/MacOS/Grand Chronology Runner')],capture_output=True,text=True,check=True);result['executable_architecture']=q.stdout.strip()
(w/'release-3.2.0-manifest.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='bundle_entries'},indent=2))
