"""Synthetic-only harness with diagnostic inventories and fresh-process cleanup checks."""
import ast,contextlib,fcntl,hashlib,io,json,os,resource,sqlite3,stat,subprocess,sys,time,unittest,uuid,threading
from pathlib import Path
from unittest import mock
sys.dont_write_bytecode=True
if __name__=='__main__':sys.modules['fixture_factory']=sys.modules[__name__]
W=Path('/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC P-03 ATOMIC REBUILD ADAPTATION')
sys.path.insert(0,str(W/'implementation'))
import atomic_rebuild as ar
import build_gc_text_index as builder
EVENTS=[];CLEANUPS=[];FIXTURES=[];PEAK=0
SAMPLE='# Synthetic chronology\n\n## USER\nWhat is a synthetic epoch?\n\n## ASSISTANT\nSyntheticmarker inflationary epoch café.\n'

DATA=None
BATCH=None
RECORDING_FAILED=False

def clone(value):return json.loads(json.dumps(value))

def save_json(path,value):
 global RECORDING_FAILED
 try:ar.append_evidence(path,clone(value))
 except BaseException:
  RECORDING_FAILED=True
  raise

def preserve_failure(reason):
 # Select only this process's explicitly created new runs. Never clean on error.
 for f in FIXTURES:
  if f.cleaned or not hasattr(f,'root_id'):continue
  f.retained=True
  ar.require(ar.identity(f.path.lstat())[:2]==f.root_id,'Failure-preservation root identity changed')
  rec={'batch':BATCH,'run':str(f.path),'token':f.token,'reason':reason,'inventory':f.inventory()}
  DATA['runs'][f.path.name].update(state='preserved_failure',diagnostic_inventory=rec['inventory'])
  # A per-run record is independent of the main evidence journal.
  ar.create_file(f.path/'outputs'/('failure-'+uuid.uuid4().hex+'.json'),(json.dumps(rec,indent=2)+'\n').encode())
 if not RECORDING_FAILED:persist()



def persist():
 if DATA is None:raise ar.Refusal('Evidence has not been initialized')
 DATA['active_events']=clone(EVENTS)
 DATA['cleanup_records']=[{k:clone(v) for k,v in row.items() if k!='entries'} for row in CLEANUPS]
 save_json(W/'evidence/test_results.json',DATA)
 save_json(W/'evidence/cleanup_verification.json',{'scope':'Diagnostic batch only; prior evidence remains in preceding frames and preserved references','batch':BATCH,'records':[{k:clone(v) for k,v in row.items() if k!='entries'} for row in CLEANUPS]})


def event(name,**data):
 save_json(W/'evidence/test_results.json',{'batch':BATCH,'kind':'scenario_event','event':{'scenario':name,**data}})
 EVENTS.append({'scenario':name});persist()

def measure():
 global PEAK
 size=0
 for f in FIXTURES:
  if not hasattr(f,'root_id') or not f.path.exists():continue
  for d,dirs,files in os.walk(f.path,followlinks=False):
   for n in files:
    try:s=os.lstat(Path(d)/n)
    except FileNotFoundError:continue
    if stat.S_ISREG(s.st_mode):size+=s.st_size
 PEAK=max(PEAK,size)
 return size

VERIFY_CODE="""import json,os,sys
from pathlib import Path
p=Path(sys.argv[1]); print(json.dumps({'path':str(p),'absent':not os.path.lexists(p),'pid':os.getpid()}))
raise SystemExit(1 if os.path.lexists(p) else 0)
"""


# Cleanup is a fail-closed decision, independent of the unittest outcome.
RAW_CHUNK_BYTES=128*1024
RAW_RUN_LIMIT=8*1024*1024

def evaluate_source_history(records,final_paths):
 """Pure evaluation; JSON integers remain Python integers, including nanoseconds."""
 history={};pending={};issues=[];expected_writes=0
 def issue(message,row):issues.append({'reason':message,'path':row.get('path'),'sequence':row.get('sequence'),'pid':row.get('pid')})
 def checked(state,row):
  if not isinstance(state,dict):issue('Missing source observation',row);return False
  ids=[state.get(k) for k in ['identity','read_identity','end_identity']]
  if not all(isinstance(v,list) and len(v)==5 and all(type(n) is int for n in v) for v in ids):
   issue('Invalid exact integer source identity',row);return False
  if not state.get('stable_identity') or not ids[0]==ids[1]==ids[2]:
   issue('Unstable source observation',row);return False
  return True
 def observe(path,state,row,initial=False):
  if not checked(state,row):return
  if path not in history and not initial:issue('Unrecorded source creation',row)
  elif path in history and history[path]!=state:issue('Unexplained source transition',row)
  history[path]=state
 # Per-process sequence is authoritative; monotonic clocks order different processes.
 ordered=sorted(records,key=lambda r:(r['monotonic_ns'],r['pid'],r['sequence']))
 sequences={}
 for row in ordered:
  key=(row['pid'],row['sequence'])
  if key in sequences:issue('Duplicate diagnostic sequence',row)
  sequences[key]=True
  kind=row['kind'];path=row.get('path','')
  is_source='/sources/' in path
  if kind=='source_observation_failed':issue('Failed source observation',row)
  if kind=='source_capture':
   before=row['source_before'];after=row['source_after']
   observe(path,before,row)
   if before!=after:issue('Source changed within capture',row)
   observe(path,after,row)
   if row.get('captured_identity')!=after.get('identity') or row.get('captured_sha256')!=after.get('sha256'):
    issue('Captured bytes or identity disagree',row)
  elif is_source and kind=='operation_begin':
   if row['operation']!='fixture_write':issue('Unsupported source mutation',row);continue
   args=row.get('arguments',{})
   if args.get('expectation')!='exact_fixture_write_v1' or not isinstance(args.get('expected_sha256'),str):
    issue('Fixture mutation lacks explicit expected bytes',row)
   before=row.get('source_before')
   if before is not None:observe(path,before,row)
   elif path in history:issue('Unexplained source disappearance',row)
   if any(x['path']==path for x in pending.values()):issue('Overlapping source operations',row)
   pending[row['operation_id']]=row
  elif is_source and kind in ('operation_completed','operation_failed'):
   begin=pending.pop(row['operation_id'],None)
   if begin is None:issue('Unpaired source operation',row);continue
   if kind=='operation_failed':issue('Failed fixture operation',row);continue
   before=begin.get('source_before');after=row.get('source_after')
   if not checked(after,row):continue
   args=begin['arguments']
   if after['sha256']!=args.get('expected_sha256') or after['identity'][2]!=args.get('bytes'):
    issue('Fixture result differs from expected bytes',row)
   if before is not None:
    if before['identity'][:2]!=after['identity'][:2]:issue('Fixture rewrite changed device or inode',row)
    if any(before[k]!=after[k] for k in ['mode','flags','uid','gid','nlink','xattrs']):
     issue('Fixture rewrite changed unapproved metadata',row)
   elif after.get('nlink')!=1:issue('Fixture creation is aliased',row)
   history[path]=after;expected_writes+=1
 for row in pending.values():issue('Incomplete source operation',row)
 if set(history)!=set(final_paths):
  issues.append({'reason':'Final source namespace differs from recorded lifetime','recorded_paths':sorted(history),'final_paths':sorted(final_paths)})
 return {'passed':not issues,'issues':issues,'expected_fixture_writes':expected_writes,'source_paths':sorted(history),'records_evaluated':len(records)}

def preserve_raw_diagnostics(f,entries,inventory_id=None):
 """Retain exact bytes in independently framed chunks, then a completion record."""
 sources=[]
 for entry in entries:
  rel=entry['path'];p=f.path/rel
  if entry['mode']==stat.S_IFREG and (rel.startswith('outputs/') or (rel.startswith('tmp/') and p.name.startswith('diagnostic-'))):
   sources.append(entry)
 total=sum(v['identity'][2] for v in sources)
 ar.require(total<=RAW_RUN_LIMIT,'Raw diagnostic preservation budget exceeded')
 archive_id=str(uuid.uuid4());saved=[]
 for entry in sources:
  p=f.path/entry['path'];captured=[]
  # Capture exact bytes and the metadata of the same open descriptor.
  observed=cleanup_observation(p,'raw_preservation',captured)
  keys=['identity','mode','permissions','flags','nlink','uid','gid','sha256']
  if not observed['stable'] or any(observed.get(k)!=entry.get(k) for k in keys):
   cleanup_refusal(f,p,'raw_preservation',entry,observed,
                   'Diagnostic changed before preservation',inventory_id)
  raw=b''.join(captured)
  parts=max(1,(len(raw)+RAW_CHUNK_BYTES-1)//RAW_CHUNK_BYTES)
  for part in range(parts):
   chunk=raw[part*RAW_CHUNK_BYTES:(part+1)*RAW_CHUNK_BYTES]
   frame={'batch':BATCH,'kind':'retention_raw_chunk','archive_id':archive_id,'run':str(f.path),'owner':f.token,
          'path':entry['path'],'part':part,'parts':parts,'file_bytes':len(raw),'file_sha256':ar.digest(raw),
          'chunk_sha256':ar.digest(chunk),'encoding':'hex','data':chunk.hex()}
   save_json(W/'evidence/cleanup_verification.json',frame)
   ar.require(ar.read_evidence(W/'evidence/cleanup_verification.json')==frame,'Raw evidence readback failed')
  saved.append({'path':entry['path'],'bytes':len(raw),'sha256':ar.digest(raw),'parts':parts})
 done={'batch':BATCH,'kind':'retention_raw_complete','archive_id':archive_id,'run':str(f.path),'owner':f.token,'files':saved,'total_bytes':total}
 save_json(W/'evidence/cleanup_verification.json',done)
 ar.require(ar.read_evidence(W/'evidence/cleanup_verification.json')==done,'Raw completion readback failed')
 return {k:v for k,v in done.items() if k not in ('files',)}


def cleanup_observation(path,phase,captured=None):
 """Read-only exact observation. Read failures and within-read changes are data."""
 def metadata(s):
  return {'identity':ar.identity(s),'mode':stat.S_IFMT(s.st_mode),
          'permissions':stat.S_IMODE(s.st_mode),'flags':s.st_flags,
          'nlink':s.st_nlink,'uid':s.st_uid,'gid':s.st_gid}
 row={'path':str(path),'phase':phase,'wall_time_ns':time.time_ns(),
      'monotonic_ns':time.monotonic_ns(),'pid':os.getpid(),'thread_id':threading.get_ident()}
 try:
  ar.inspect(path) if phase=='raw_preservation' else None
  before=path.lstat();row.update(metadata(before))
  if stat.S_ISREG(before.st_mode):
   fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW)
   try:
    row['opened']=metadata(os.fstat(fd))
    with os.fdopen(fd,'rb',closefd=False) as stream:
     digest=hashlib.sha256()
     total=0
     while chunk:=stream.read(128*1024):
      digest.update(chunk);total+=len(chunk)
      if captured is not None:
       if total>RAW_RUN_LIMIT:raise OSError('Raw capture budget exceeded')
       captured.append(chunk)
    row['sha256']=digest.hexdigest();row['read_end']=metadata(os.fstat(fd))
   finally:os.close(fd)
  elif stat.S_ISLNK(before.st_mode):row['target']=os.readlink(path)
  row['end']=metadata(path.lstat())
  baseline=metadata(before)
  row['stable']=all(row.get(key,baseline)==baseline for key in ['opened','read_end','end'])
 except OSError as exc:
  row['error']={'type':type(exc).__name__,'errno':exc.errno,'message':str(exc)}
  row['stable']=False
 return row

def cleanup_record(value):
 save_json(W/'evidence/cleanup_verification.json',value)
 ar.require(ar.read_evidence(W/'evidence/cleanup_verification.json')==value,'Cleanup diagnostic readback failed')

def cleanup_refusal(f,path,phase,expected,observed,reason,inventory_id=None):
 record={'batch':BATCH,'kind':'cleanup_refusal','run':str(f.path),'owner':f.token,
         'path':str(path),'phase':phase,'expected':clone(expected),'observed':clone(observed),
         'reason':reason,'inventory_id':inventory_id,'attempted':False,
         'wall_time_ns':time.time_ns(),'monotonic_ns':time.monotonic_ns(),
         'pid':os.getpid(),'thread_id':threading.get_ident()}
 # Persist and verify before raising; failure here still propagates and latches retention.
 cleanup_record(record)
 raise ar.Refusal(reason+': '+str(path))

class Fixture:
 def __init__(self,initial=True,run_id=None):
  self.path=ar.RUNS/(run_id or str(uuid.uuid4()));self.token=str(uuid.uuid4());self.children=[];self.extra=set();self.cleaned=False;self.retained=False
  FIXTURES.append(self)
  if DATA is None:raise ar.Refusal('Evidence readiness required before run creation')
  DATA['runs'][self.path.name]={'token':self.token,'batch':BATCH,'path':str(self.path),'state':'creation_intent','children':[]};persist()
  ar.inspect(ar.RUNS,directory=True)
  if any(n.casefold()==self.path.name.casefold() for n in os.listdir(ar.RUNS)):raise ar.Refusal('Run collision')
  ar._AUDITING=True
  try:
   self.path.mkdir()
   self.root_id=ar.identity(self.path.lstat())[:2]
   (self.path/'outputs').mkdir()
  finally:ar._AUDITING=False
  ar.register_run(self.path,self.token)
  for d in ['sources','catalog','rebuild-runtime','boundary_fixtures','tmp']:(self.path/d).mkdir()
  ar.create_file(self.path/'RUN_OWNER.json',json.dumps({'profile':'P03_SUCCESSOR_SYNTHETIC','run_id':self.path.name,'run_path':str(self.path),'token':self.token}).encode())
  self.root_id=ar.identity(self.path.stat())[:2]
  DATA['runs'][self.path.name].update(state='created',root_identity=self.root_id);persist()
  self.run=ar.Run(self.path)
  if initial:self.run.initial('initialize',True)
  self.old=ar.digest(self.run.database.read_bytes()) if self.run.database.exists() else None
 def write(self,rel,data):
  p=ar.lexical(str(self.path/rel),self.path);p.parent.mkdir(parents=True,exist_ok=True);ar.inspect(p.parent,directory=True)
  if p.exists():ar.inspect(p)
  raw=data.encode() if isinstance(data,str) else data
  with ar.diagnostic_operation(p,'fixture_write',bytes=len(raw),expected_sha256=ar.digest(raw),expectation='exact_fixture_write_v1'):
   p.write_bytes(data.encode() if isinstance(data,str) else data)
  self.extra.add(rel);return p
 def sources(self,marker=''):
  self.write('sources/GC GPT-5.6/GC TEST/synthetic.md',SAMPLE+marker)
  self.write('sources/GC GPT-4/GC TEST/legacy.txt','USER\nWhat is synthetic legacy?\nASSISTANT\nSyntheticmarker legacy.\n')
 def env(self):
  e=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONPATH=str(W/'implementation')+os.pathsep+str(W/'tests'))
  e.update(P03_BATCH=BATCH,P03_OWNED_RUN=str(self.path),P03_RUN_TOKEN=self.token)
  e.update({k:str(self.path/'tmp') for k in ['TMPDIR','TMP','TEMP','SQLITE_TMPDIR','XDG_CACHE_HOME']});return e
 def spawn(self,cmd,*,cwd=None):
  record={'launch_id':str(uuid.uuid4()),'command':cmd,'state':'launch_intent','pid':None}
  DATA['runs'][self.path.name]['children'].append(record);persist()
  p=subprocess.Popen(cmd,cwd=cwd or self.path/'tmp',env=self.env(),stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
  self.children.append(p);record.update(pid=p.pid,state='launched');persist()
  return p
 def child(self,code,*args):
  return self.spawn([sys.executable,'-B','-c',code,str(self.path),*args])
 def finish(self,p):
  ar.require(p in self.children,'Unowned child')
  try:o,e=p.communicate(timeout=30)
  except subprocess.TimeoutExpired:
   p.kill();o,e=p.communicate(timeout=10)
   self.record_exit(p,o,e)
   raise ar.Refusal('Owned child timeout; exact result persisted')
  self.record_exit(p,o,e)
  return {'returncode':p.returncode,'stdout':o,'stderr':e}
 def record_exit(self,p,o,e):
  rec=next(x for x in DATA['runs'][self.path.name]['children'] if x['pid']==p.pid)
  rec.update(state='exited',returncode=p.returncode,stdout=o,stderr=e);persist()
 def seed(self):
  self.sources();inv,items=ar.snapshot(self.run.sources);records=[builder.build_record(p,self.run.sources,'2026-09-14T00:00:00Z') for p in items]
  ar.create_file(self.run.database,b'');c=sqlite3.connect(self.run.database)
  try:
   c.execute('PRAGMA temp_store=MEMORY');c.executescript(ar.read_bytes(ar.SCHEMA)[0].decode());builder.write_metadata(c,self.run.sources,self.run.database,ar.SCHEMA,'2026-09-14T00:00:00Z',len(records));builder.insert_records(c,records);c.commit()
  finally:c.close()
 def inventory(self):
  entries=[]
  def visit(p):
   for n in sorted(os.listdir(p)):
    q=p/n;rel=q.relative_to(self.path).as_posix();v=cleanup_observation(q,'inventory_capture')
    if not v['stable']:
     cleanup_refusal(self,q,'inventory_capture',{'stable':True},v,'Entry changed during inventory')
    s=q.lstat()
    v['path']=rel
    if not (stat.S_ISREG(s.st_mode) or stat.S_ISLNK(s.st_mode) or stat.S_ISDIR(s.st_mode)):raise ar.Refusal('Special cleanup entry')
    entries.append(v)
    if stat.S_ISDIR(s.st_mode):visit(q)
  visit(self.path);return entries

 def retain(self,reason):
  if self.retained:return
  self.retained=True
  ar.require(ar.identity(self.path.lstat())[:2]==self.root_id,'Retention root changed')
  ar.require(json.loads(ar.read_bytes(self.path/'RUN_OWNER.json')[0])['token']==self.token,'Retention owner changed')
  record={'batch':BATCH,'run':str(self.path),'owner':self.token,'reason':reason,'inventory':self.inventory()}
  DATA['runs'][self.path.name].update(state='retained_gate_refusal',retention_reason=reason)
  ar.create_file(self.path/'outputs'/('failure-'+uuid.uuid4().hex+'.json'),(json.dumps(record,indent=2)+'\n').encode())
  if not RECORDING_FAILED:persist()
 def cleanup(self,inject=None):
  if self.cleaned:return
  ar.require(not self.retained,'Run has a latched retention refusal')
  try:return self._cleanup(inject)
  except BaseException as exc:
   self.retain(type(exc).__name__+': '+str(exc))
   raise
 def _cleanup(self,inject=None):

  if self.cleaned:return
  ar.require(not RECORDING_FAILED,'Evidence recording failure prevents cleanup')
  ar.require(all(p.poll() is not None for p in self.children),'Active owned child prevents cleanup')
  ar.require(all(c['state']=='exited' for c in DATA['runs'][self.path.name]['children']),'Unverified child exit prevents cleanup')
  ar.require(ar.identity(self.path.stat())[:2]==self.root_id,'Changed run identity')
  ar.require(json.loads(ar.read_bytes(self.path/'RUN_OWNER.json')[0])['token']==self.token,'Unknown run owner')
  lock=self.path/'rebuild-runtime/rebuild.lock';fd=None
  if lock.exists():
   ar.inspect(lock);fd=os.open(lock,os.O_RDONLY|os.O_NOFOLLOW)
   try:fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
   except BaseException:os.close(fd);raise
  try:
   final_names,unused=ar.snapshot(self.run.sources)
   diagnostics=[ar.read_diagnostic(p) for p in sorted((self.path/'outputs').glob('diagnostic-*.json'))]
   for row in diagnostics:
    ar.require(row['run']==str(self.path) and row['token']==self.token,'Foreign diagnostic ownership')
   lifetime=evaluate_source_history(diagnostics,{str(self.run.sources/n) for n in final_names})
   entries=self.inventory()
   inventory_id=str(uuid.uuid4())
   cleanup_record({'batch':BATCH,'kind':'preapproval_inventory','inventory_id':inventory_id,
                   'run':str(self.path),'owner':self.token,'root_identity':self.root_id,
                   'entries':clone(entries),'phase':'before_preapproval_comparison',
                   'wall_time_ns':time.time_ns(),'monotonic_ns':time.monotonic_ns(),
                   'pid':os.getpid(),'thread_id':threading.get_ident(),'attempted':False})
   expected={'RUN_OWNER.json','sources','catalog','rebuild-runtime','boundary_fixtures','tmp','outputs'}
   for log in (self.path/'outputs').glob('ownership-*.jsonl'):
    expected.add(log.relative_to(self.path).as_posix())
    for line in ar.read_bytes(log)[0].decode().splitlines():
     row=json.loads(line);ar.require(row['token']==self.token,'Foreign intent journal')
     q=ar.lexical(row['path'],self.path);expected.add(q.relative_to(self.path).as_posix())
   for v in entries:
    rel=v['path'];parts=Path(rel).parts
    ar.require(rel in expected,'Unregistered cleanup entry: '+rel)
    if v['mode']==stat.S_IFLNK:
     ar.require(parts[0]=='boundary_fixtures','Link outside fixtures');ar.lexical(v['target'],self.path)
    if v['nlink']>1 and v['mode']==stat.S_IFREG:ar.require(parts[0]=='boundary_fixtures','Hard link outside fixtures')
   archive=preserve_raw_diagnostics(self,entries,inventory_id)
   save_json(W/'evidence/cleanup_verification.json',{'batch':BATCH,'kind':'retention_lifetime','run':str(self.path),'owner':self.token,'evaluation':lifetime,'archive':archive})
   ar.require(lifetime['passed'],'Lifetime source evaluation refused: '+json.dumps(lifetime['issues']))
   ar.require(not any(v['path'].startswith('tmp/diagnostic-') for v in entries),'Interrupted diagnostic staging prevents cleanup')
   for v in entries:
    q=self.path/v['path'];now=cleanup_observation(q,'preapproval_compare')
    keys=['identity','mode','permissions','flags','nlink','uid','gid','sha256','target']
    if not now['stable'] or any(now.get(k)!=v.get(k) for k in keys):
     cleanup_refusal(self,q,'preapproval_compare',v,now,
                     'Entry identity changed before deletion approval',inventory_id)
   capture_records=[json.loads(ar.read_bytes(p)[0]) for p in sorted((self.path/'outputs').glob('capture-*.json'))]
   DATA.setdefault('capture_summary',{'records':0,'mismatches':0})
   DATA['capture_summary']['records']+=len(capture_records)
   DATA['capture_summary']['mismatches']+=sum(x.get('identity_equal') is False for x in capture_records)
   persist()
   rec={'run':str(self.path),'owner':self.token,'root_identity':self.root_id,'children_exited':True,'entries':entries,'attempted':False,'independently_absent':False}
   save_json(W/'evidence/cleanup_verification.json',{'batch':BATCH,'kind':'predeletion_inventory','record':clone(rec),'capture_records':capture_records,'instrumentation_records':diagnostics,'lifetime':lifetime,'raw_archive':archive})
   CLEANUPS.append(rec);measure();persist()
   if inject=='permission':raise PermissionError('Injected deletion refusal')
   rec['attempted']=True;persist()
   # Stop journaling this run before deleting its already captured journal.
   ar.AUTHORIZED.pop(str(self.path))
   for v in sorted(entries,key=lambda x:len(Path(x['path']).parts),reverse=True):
    p=self.path/v['path'];s=p.lstat()
    # Directory sizes/times change as owned children are deleted; inode/type must not.
    ar.require(ar.identity(s)[:2]==v['identity'][:2] and stat.S_IFMT(s.st_mode)==v['mode'],'Identity changed before deletion')
    if stat.S_ISDIR(s.st_mode):p.rmdir()
    else:
     if stat.S_ISREG(s.st_mode):ar.require(hashlib.sha256(p.read_bytes()).hexdigest()==v['sha256'],'Changed cleanup bytes')
     p.unlink()
   if inject!='retain_root':self.path.rmdir()
   # Verification runs in a surviving new run. Final anchor verification uses
   # the workspace cwd and the anchor's now-absent tmp path: no temporary I/O.
   owner=next((f for f in FIXTURES if f is not self and not f.cleaned and not f.retained and (f.path/'tmp').is_dir()),None)
   if owner:
    proc=owner.spawn([sys.executable,'-B','-c',VERIFY_CODE,str(self.path)])
    result=owner.finish(proc)
   else:
    record={'launch_id':str(uuid.uuid4()),'state':'launch_intent','purpose':'final_anchor_absence','pid':None};DATA['final_verifiers'].append(record);persist()
    e=self.env();e.pop('P03_OWNED_RUN',None);e.pop('P03_RUN_TOKEN',None)
    proc=subprocess.Popen([sys.executable,'-B','-c',VERIFY_CODE,str(self.path)],cwd=W,env=e,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    record.update(pid=proc.pid,state='launched');persist()
    o,e=proc.communicate(timeout=10);result={'returncode':proc.returncode,'stdout':o,'stderr':e}
    record.update(state='exited',**result);persist()
   rec['verification']=result;rec['independently_absent']=result['returncode']==0
   persist();ar.require(rec['independently_absent'],'Independent cleanup found retained directory')
   self.cleaned=True
   DATA['runs'][self.path.name]['state']='independently_removed';persist()
  finally:
   if fd is not None:os.close(fd)

class Case(unittest.TestCase):
 def setUp(self):self.owned=[]
 def fixture(self,**kwargs):
  f=Fixture.__new__(Fixture);self.owned.append(f)
  Fixture.__init__(f,**kwargs);return f
 def tearDown(self):
  measure()
  result=self._outcome.result
  failed=any(t is self or getattr(t,'test_case',None) is self for t,_ in result.errors+result.failures)
  if failed or RECORDING_FAILED:
   preserve_failure('Unexpected test or recording failure');return
  for f in self.owned:
   if not f.cleaned and not f.retained:f.cleanup()

ANCHOR=None

class PersistentStream:
 def write(self,text):
  DATA['raw_output']+=text;persist();sys.stdout.write(text);sys.stdout.flush()
 def flush(self):sys.stdout.flush()

class RecordedResult(unittest.TextTestResult):
 def startTest(self,test):
  DATA['methods'].append({'name':test.id(),'status':'running'});persist();super().startTest(test)
 def addSuccess(self,test):
  DATA['methods'][-1]['status']='passed';persist();super().addSuccess(test)
 def addFailure(self,test,err):
  DATA['methods'][-1].update(status='failed',traceback=self._exc_info_to_string(err,test));persist();super().addFailure(test,err)
 def addError(self,test,err):
  DATA['methods'][-1].update(status='error',traceback=self._exc_info_to_string(err,test));persist();super().addError(test,err)
 def addSubTest(self,test,subtest,err):
  DATA.setdefault('subtests',[]).append({'name':str(subtest),'status':'passed' if err is None else 'failed','traceback':None if err is None else self._exc_info_to_string(err,test)});persist();super().addSubTest(test,subtest,err)

def run_suite(selection):
 global ANCHOR,DATA,BATCH
 ar.inspect(W/'evidence',directory=True)
 # Existing evidence is preserved before each invocation; do not discard batches.
 previous=ar.read_evidence(W/'evidence/test_results.json')
 BATCH=str(uuid.uuid4());os.environ['P03_BATCH']=BATCH
 DATA={'batch':BATCH,'status':'READINESS','previous_batches':[], 'previous_batch_id':previous.get('batch'), 'prior_evidence_policy':'Prior frames remain in place; no repeated history copies','runs':{},'methods':[],'raw_output':'','active_events':[],'final_verifiers':[]}
 persist();ar.require(ar.read_evidence(W/'evidence/test_results.json')['batch']==BATCH,'Evidence readiness')
 anchor_id=os.environ.get('P03_ANCHOR_UUID')
 ar.require(ar.valid_uuid(anchor_id),'Explicit new anchor UUID required')
 ANCHOR=Fixture(initial=False,run_id=anchor_id)
 ar.OBSERVE=measure
 DATA['status']='RUNNING';persist();start=time.monotonic()
 names={
  'raw-diagnostic-readiness':['test_cleanup.Cleanup.test_raw_preservation_precise_refusal'],
  'cleanup-diagnostic-readiness':['test_cleanup.Cleanup.test_cleanup_precise_refusal_observation'],
   'retention-readiness':['test_cleanup.Cleanup.test_retention_exact_history','test_cleanup.Cleanup.test_retention_pass_with_injected_transition','test_cleanup.Cleanup.test_retention_evidence_failure','test_cleanup.Cleanup.test_retention_child_exit_refusal','test_cleanup.Cleanup.test_retention_raw_cleanup','test_cleanup.Cleanup.test_retention_expected_fixture_rewrite'],
  'readiness':['test_cleanup.Cleanup.test_diagnostic_journal_interruptions','test_cleanup.Cleanup.test_diagnostic_batch_isolation','test_cleanup.Cleanup.test_diagnostic_failure_retention','test_cleanup.Cleanup.test_diagnostic_capture_records_identity_and_hash','test_cleanup.Cleanup.test_diagnostic_malformed_records_refused','test_cleanup.Cleanup.test_diagnostic_constructor_and_recording_failure','test_cleanup.Cleanup.test_diagnostic_bounded_evidence'],
  'compatibility':['test_compatibility.Compatibility.test_saved_queries_fts_searches_and_metadata'],
  'instrumentation-readiness':['test_cleanup.Cleanup.test_instrumented_atomic_records','test_cleanup.Cleanup.test_instrumented_source_observations','test_cleanup.Cleanup.test_diagnostic_constructor_and_recording_failure','test_cleanup.Cleanup.test_diagnostic_failure_retention','test_cleanup.Cleanup.test_persistent_evidence_and_registered_child_readiness'],
  'adoption-diagnostic':['test_initialization.Initialization.test_legacy_adoption_preserves_bytes']}
 names.update({'group:'+name:['test_'+name] for name in ['initialization','ownership','rotation','recovery','boundaries','cleanup','compatibility','make']})
 ar.require(selection in names,'Only authorized diagnostic selections are permitted')
 suite=unittest.defaultTestLoader.loadTestsFromNames(names[selection])
 ar.require(suite.countTestCases()>0,'No tests selected')
 result=unittest.TextTestRunner(stream=PersistentStream(),resultclass=RecordedResult,verbosity=2,failfast=True).run(suite)
 DATA['summary']={'tests':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'skips':len(result.skipped),'seconds':time.monotonic()-start};persist()
 # On failure preserve new runtime; no speculative broad cleanup or rerun.
 unexpected_retained=[f for f in FIXTURES if f.retained and not DATA['runs'][f.path.name].get('expected_retention_probe')]
 if not result.wasSuccessful() or unexpected_retained:
  DATA['status']='BLOCKED';persist();preserve_failure('Unexpected suite failure')
  save_json(W/'evidence/resource_measurements.json',{'batch':BATCH,'status':'BLOCKED','peak_sampled_live_runtime_bytes':PEAK,'python_peak_rss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'children_peak_rss_bytes':resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,'new_evidence_bytes':ar._NEW_EVIDENCE_BYTES,'measurement_limit':'Sampled disk; failures can precede final samples; RSS is per-process high-water, not simultaneous aggregate'})
  return 1
 ANCHOR.cleanup()
 DATA['status']='PASSED_WITH_EXPECTED_RETENTION' if any(f.retained for f in FIXTURES) else 'PASSED';persist()
 save_json(W/'evidence/resource_measurements.json',{'batch':BATCH,'synthetic_only':True,'peak_sampled_live_runtime_bytes':PEAK,'python_peak_rss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'children_peak_rss_bytes':resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,'new_evidence_bytes':ar._NEW_EVIDENCE_BYTES,'method':'macOS getrusage; disk sampled at coordinator hooks, test boundaries and cleanup; intermediate peaks may be higher','historical_runtime':'not inspected or included','coexistence':'Live, candidate, recovery, validation copies, source files, logs and temporary work included when sampled; captured source bytes also in RSS.'})
 return 0

if __name__=='__main__':
 if len(sys.argv)!=2 or sys.argv[1] not in ['raw-diagnostic-readiness','cleanup-diagnostic-readiness','readiness','compatibility','instrumentation-readiness','adoption-diagnostic','retention-readiness']+['group:'+x for x in ['initialization','ownership','rotation','recovery','boundaries','cleanup','compatibility','make']]:raise SystemExit('Explicit authorized selection required')
 try:code=run_suite(sys.argv[1])
 except BaseException as exc:
  try:preserve_failure(type(exc).__name__+': '+str(exc))
  except BaseException as diagnostic:print('Failure diagnostics incomplete: '+str(diagnostic),file=sys.stderr)
  raise
 raise SystemExit(code)
