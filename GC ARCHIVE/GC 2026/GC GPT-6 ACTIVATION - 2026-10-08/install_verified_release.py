"""Bounded, owner-authorized Runner 3.3.0 promotion and installation."""
from pathlib import Path
import json,hashlib,os,stat,subprocess,plistlib
ws=Path(__file__).resolve().parent;root=ws.parent
plan=json.loads((ws/'release-build-plan.json').read_text());stage=Path(plan['build_stage']);bd=Path(plan['builder'])
canonical=root/'GC APPS/GC RUNNER/GC RUNNER BUILDER';name='Grand Chronology Runner.app'
app=bd/'dist'/name;dmg=bd/'release/Grand Chronology Runner v3.3.0.dmg'
installed=Path('/Applications')/name
new_install=Path('/Applications/.gc-runner-3.3.0-staging-20261008.app')
rollback=Path('/Applications/.gc-runner-3.2.0-rollback-20261008.app')
logs=[]
def run(*args):
 result=subprocess.run([str(a) for a in args],check=True,capture_output=True,text=True)
 logs.append({'command':[str(a) for a in args],'stdout':('Process check completed; unrelated listing not retained.' if str(args[0])=='ps' else result.stdout),'stderr':result.stderr})
 return result.stdout
def absent(p):
 assert not any(x.name.casefold()==p.name.casefold() for x in p.parent.iterdir()),f'Collision: {p}'
def manifest(path):
 result={}
 for p in sorted(path.rglob('*')):
  k=str(p.relative_to(path));st=p.lstat()
  if p.is_symlink():result[k]={'link':os.readlink(p),'mode':stat.S_IMODE(st.st_mode)}
  elif p.is_file():result[k]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':st.st_size,'mode':stat.S_IMODE(st.st_mode)}
  elif p.is_dir():result[k]={'directory':True,'mode':stat.S_IMODE(st.st_mode)}
  else:raise RuntimeError('Special file '+str(p))
 return result
assert hashlib.sha256((canonical.parent/'gc_runner.py').read_bytes()).hexdigest()==plan['accepted_source_sha256']
assert json.loads((ws/'built-embedded-validation.json').read_text())['result']=='PASS'
assert not installed.is_symlink() and installed.is_dir()
assert not any(line.strip().startswith(str(installed/'Contents/MacOS/Grand Chronology Runner')) for line in run('ps','-axo','command').splitlines()),'Installed app is running'
recovery=json.loads((ws/'release-recovery-manifest.json').read_text())
for record in recovery.values():assert manifest(Path(record['copy']))==record['manifest'],'Recovery changed'
assert manifest(installed)==recovery['installed-3.2.0.app']['manifest'],'Installed app changed since recovery'
for p in (new_install,rollback,canonical/'release'/dmg.name,canonical/'.dist-3.3.0-staging'):absent(p)
run('codesign','--verify','--deep','--strict',app)
run('hdiutil','verify',dmg)
mount=stage/'mounted-release';mount.mkdir(exist_ok=False)
run('hdiutil','attach','-readonly','-nobrowse','-noautoopen','-mountpoint',mount,dmg)
try:
 packaged=mount/name
 assert (mount/'Applications').is_symlink() and os.readlink(mount/'Applications')=='/Applications'
 assert (mount/'.background/bg.png').is_file()
 run('codesign','--verify','--deep','--strict',packaged)
 accepted=manifest(app);assert manifest(packaged)==accepted,'DMG bundle mismatch'
 run('ditto','--noextattr','--noqtn',packaged,new_install)
 assert manifest(new_install)==accepted,'Install staging mismatch'
 run('codesign','--verify','--deep','--strict',new_install)
 os.rename(installed,rollback)
 try:
  os.rename(new_install,installed)
  assert manifest(installed)==accepted,'Installed contents mismatch'
  run('codesign','--verify','--deep','--strict',installed)
 except BaseException:
  if installed.exists():os.rename(installed,new_install)
  os.rename(rollback,installed)
  raise
finally:
 run('hdiutil','detach',mount)
# Preserve canonical previous outputs in verified recovery and temporary staging.
assert manifest(canonical/'dist')==recovery['previous-dist']['manifest']
assert manifest(canonical/'release')==recovery['previous-release']['manifest']
new_dist=canonical/'.dist-3.3.0-staging'
run('ditto','--noextattr','--noqtn',bd/'dist',new_dist)
assert manifest(new_dist)==manifest(bd/'dist')
os.rename(canonical/'dist',stage/'previous-canonical-dist')
os.rename(new_dist,canonical/'dist')
run('ditto','--noextattr','--noqtn',dmg,canonical/'release'/dmg.name)
assert hashlib.sha256(dmg.read_bytes()).digest()==hashlib.sha256((canonical/'release'/dmg.name).read_bytes()).digest()
run('/System/Library/Frameworks/CoreServices.framework/Frameworks/LaunchServices.framework/Support/lsregister','-f',installed)
plist=plistlib.loads((installed/'Contents/Info.plist').read_bytes())
assert plist['CFBundleShortVersionString']==plist['CFBundleVersion']=='3.3.0'
assert plist['CFBundleIdentifier']=='com.johnblattner.grandchronology.v3_3'
run('codesign','-dv','--verbose=2',installed)
record={'result':'PASS','installed_app':str(installed),'version':plist['CFBundleShortVersionString'],'bundle_identifier':plist['CFBundleIdentifier'],'dmg':str(canonical/'release'/dmg.name),'dmg_sha256':hashlib.sha256(dmg.read_bytes()).hexdigest(),'rollback_app':str(rollback),'temporary_recovery':plan['recovery'],'source_sha256':plan['accepted_source_sha256'],'bundle_manifest':accepted,'commands':logs,'limitations':['Ad-hoc signature; not notarized.','No personal state accessed and no normal installed application launch performed.','Temporary recovery and rollback copies retained pending final owner acceptance.']}
(ws/'installation-3.3.0-result.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({k:v for k,v in record.items() if k not in ('commands','bundle_manifest')},indent=2))
