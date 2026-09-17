from fixture_factory import *

class Cleanup(Case):
 def test_permission_failure_recorded_then_retry(self):
  f=self.fixture();f.sources()
  with self.assertRaises(PermissionError):f.cleanup(inject='permission')
  self.assertTrue(f.path.exists());self.assertFalse(CLEANUPS[-1]['attempted']);f.cleanup()
  self.assertTrue(CLEANUPS[-1]['independently_absent']);event('cleanup_permission_retry',record=CLEANUPS[-1])
 def test_independent_retained_and_reappearing_detection(self):
  f=self.fixture();p=f.path/'boundary_fixtures/retained';p.mkdir();f.extra.add('boundary_fixtures/retained')
  def verify():
   return f.finish(f.spawn([sys.executable,'-B','-c',VERIFY_CODE,str(p)]))
  retained=verify();self.assertEqual(retained['returncode'],1);p.rmdir();removed=verify();self.assertEqual(removed['returncode'],0)
  p.mkdir();reappeared=verify();self.assertEqual(reappeared['returncode'],1)
  event('deliberate_remnant_detection',retained=retained,removed=removed,reappeared=reappeared,deliberate_harness_recreation=True)
 def test_deliberately_recorded_unknown_entry_refusal(self):
  f=self.fixture();p=f.path/'rebuild-runtime/unexpected';p.write_text('deliberately injected');f.extra.add('rebuild-runtime/unexpected')
  with self.assertRaises(ar.Refusal):f.run.cleanup(True)
  event('unknown_runtime_refused',path=str(p))

 def test_persistent_evidence_and_registered_child_readiness(self):
  f=self.fixture(initial=False)
  result=f.finish(f.child("print('readiness-child', flush=True)"))
  self.assertEqual(result['returncode'],0)
  evidence=ar.read_evidence(W/'evidence/test_results.json')
  self.assertEqual(evidence['runs'][f.path.name]['children'][-1]['state'],'exited')
  self.assertIn('readiness-child',evidence['runs'][f.path.name]['children'][-1]['stdout'])
  f.cleanup();self.assertTrue(CLEANUPS[-1]['independently_absent'])
  event('persistent_readiness',child=result,cleanup=CLEANUPS[-1]['verification'])

 def test_diagnostic_journal_interruptions(self):
  f=self.fixture(initial=False)
  p=f.write('tmp/journal.json','{"baseline":1}\n')
  ar.append_evidence(p,{'complete':1})
  for fraction in [0.05,0.5,0.99]:
   code="""import os,sys
from pathlib import Path
from atomic_rebuild import evidence_frame
p=Path(sys.argv[1])/'tmp/journal.json'
frame=b'\\n'+evidence_frame({'interrupted':float(sys.argv[2])})
fd=os.open(p,os.O_WRONLY|os.O_APPEND)
os.write(fd,frame[:max(1,int(len(frame)*float(sys.argv[2])))])
os.fsync(fd)
os.close(fd)
os._exit(77)
"""
   before=ar.read_evidence(p);out=f.finish(f.child(code,str(fraction)))
   self.assertEqual(out['returncode'],77);self.assertEqual(ar.read_evidence(p),before)
   ar.append_evidence(p,{'complete':fraction});self.assertEqual(ar.read_evidence(p),{'complete':fraction})
   event('diagnostic_journal_interruption',fraction=fraction,child=out,previous_record_preserved=True)
  def denied(fd):raise OSError(5,'deliberate synchronization failure')
  with mock.patch.object(ar.os,'fsync',side_effect=denied):
   with self.assertRaises(OSError):ar.append_evidence(p,{'complete':'sync-error'})
  # Complete bytes after a failed fsync are not a durability claim.
  event('diagnostic_journal_sync_error_propagated')

 def test_diagnostic_batch_isolation(self):
  import fixture_factory as ff
  before=clone(ff.DATA['previous_batches']);events=clone(ff.EVENTS);cleanups=clone(ff.CLEANUPS)
  event('diagnostic_isolation_probe')
  self.assertEqual(ff.DATA['previous_batches'],before)
  self.assertIsNot(ff.DATA['active_events'],ff.EVENTS)
  self.assertIsNot(ff.DATA['cleanup_records'],ff.CLEANUPS)
  frozen=clone(ff.DATA['active_events']);ff.EVENTS.append({'scenario':'intentional_in_memory_probe'})
  self.assertEqual(ff.DATA['active_events'],frozen)
  ff.EVENTS.pop();ff.persist()
  event('diagnostic_batch_isolation_passed')

 def test_diagnostic_failure_retention(self):
  import types,fixture_factory as ff
  f=self.fixture(initial=False);f.write('sources/synthetic.md',SAMPLE)
  probe=Case();probe.owned=[f];probe._outcome=types.SimpleNamespace(result=types.SimpleNamespace(errors=[(probe,'deliberately simulated failure')],failures=[]))
  Case.tearDown(probe)
  self.assertTrue(f.path.exists());self.assertEqual(ff.DATA['runs'][f.path.name]['state'],'preserved_failure')
  self.assertTrue(ff.DATA['runs'][f.path.name]['diagnostic_inventory'])
  event('diagnostic_deliberate_failure_retained',run=str(f.path),unexpected=False)
  # This is an explicitly simulated failure fixture, not an unexpected failure.
  f.cleanup();self.assertTrue(ff.CLEANUPS[-1]['independently_absent'])

 def test_diagnostic_capture_records_identity_and_hash(self):
  import types
  f=self.fixture(initial=False);p=f.write('sources/synthetic.md',SAMPLE)
  ar.snapshot(f.run.sources)
  original=ar.read_bytes
  def altered(path):
   data,info=original(path)
   if path==p:
    info=types.SimpleNamespace(st_dev=info.st_dev,st_ino=info.st_ino,st_size=info.st_size,st_mtime_ns=info.st_mtime_ns,st_ctime_ns=info.st_ctime_ns+1)
   return data,info
  with mock.patch.object(ar,'read_bytes',side_effect=altered):
   with self.assertRaises(ar.Refusal):ar.snapshot(f.run.sources)
  observations=[json.loads(q.read_text()) for q in (f.path/'outputs').glob('capture-*.json')]
  difference=[x for x in observations if x.get('identity_equal') is False]
  self.assertEqual(len(difference),1)
  row=difference[0];self.assertEqual(row['source_path'],str(p));self.assertEqual(row['captured_sha256'],ar.digest(SAMPLE.encode()))
  self.assertEqual(row['previous_capture_sha256'],row['captured_sha256'])
  self.assertEqual(row['observed_identity']['ctime_ns'],row['expected_identity']['ctime_ns']+1)
  event('diagnostic_injected_identity_logged',observation=row,deliberately_injected=True)

 def test_diagnostic_malformed_records_refused(self):
  f=self.fixture(initial=False)
  for index,extra in enumerate([b'\nnot-json\n',b'\n{"format":"P03_DIAGNOSTIC_FRAME_V2",broken}\n',b'\n{"format":"unknown","payload":{}}\n',b'\n{"format":"P03_DIAGNOSTIC_FRAME_V2","payload":{},"sha256":"bad"}\n']):
   p=f.write('tmp/malformed-'+str(index)+'.json',b'{"baseline":1}\n'+extra)
   with self.assertRaises(ar.Refusal):ar.read_evidence(p)
  event('malformed_records_refused',cases=4)

 def test_diagnostic_constructor_and_recording_failure(self):
  import fixture_factory as ff
  # These are deliberate injections; their explicitly owned fixtures are disposable.
  with mock.patch.object(ar.Run,'initial',side_effect=OSError('injected constructor failure')):
   with self.assertRaises(OSError):self.fixture()
  f=self.owned[-1];self.assertIn(f,ff.FIXTURES)
  ff.preserve_failure('Deliberate constructor-failure readiness probe')
  self.assertTrue(list((f.path/'outputs').glob('failure-*.json')))
  original=ff.RECORDING_FAILED
  try:
   with mock.patch.object(ar,'append_evidence',side_effect=OSError('injected recording failure')):
    with self.assertRaises(OSError):ff.persist()
   self.assertTrue(ff.RECORDING_FAILED)
   ff.preserve_failure('Deliberate evidence-failure readiness probe')
   self.assertTrue(f.path.exists())
  finally:ff.RECORDING_FAILED=original
  # Restore only deliberately marked probe state for the readiness anchor.
  for record in ff.DATA['runs'].values():
   if record['state']=='preserved_failure':record['state']='created'
  ff.persist();f.cleanup();event('constructor_and_recording_failure_retained')

 def test_diagnostic_bounded_evidence(self):
  import fixture_factory as ff
  self.assertEqual(ff.DATA['previous_batches'],[])
  f=self.fixture(initial=False);p=f.write('tmp/bounded.json','{"baseline":1}\n')
  before=p.stat().st_size
  for i in range(10):ar.append_evidence(p,{'small':i})
  self.assertLess(p.stat().st_size-before,4096)
  self.assertEqual(ar.read_evidence(p),{'small':9})
  with mock.patch.object(ar,'MAX_FRAME_BYTES',32):
   with self.assertRaises(ar.Refusal):ar.append_evidence(p,{'oversize':'x'*100})
  event('bounded_evidence_verified',bytes_added=p.stat().st_size-before)


 def test_instrumented_atomic_records(self):
  f=self.fixture(initial=False)
  first=ar.diagnostic_emit(f.path,'readiness_baseline')
  original=ar.read_bytes(first)[0]
  code="""import os,sys
from pathlib import Path
import atomic_rebuild as ar
def stop(src,dst):os._exit(77)
ar.os.replace=stop
ar.diagnostic_emit(Path(sys.argv[1]),'deliberately_interrupted')
"""
  out=f.finish(f.child(code))
  self.assertEqual(out['returncode'],77)
  self.assertEqual(ar.read_bytes(first)[0],original)
  published=list((f.path/'outputs').glob('diagnostic-*.json'))
  self.assertEqual(published,[first])
  staged=list((f.path/'tmp').glob('diagnostic-*.json'))
  self.assertEqual(len(staged),1)
  self.assertEqual(ar.read_diagnostic(staged[0])['kind'],'deliberately_interrupted')
  malformed=f.write('tmp/deliberately_partial.json',b'{"format":')
  with self.assertRaises(ar.Refusal):ar.read_diagnostic(malformed)
  with mock.patch.object(ar,'DIAGNOSTIC_MAX_RECORDS',0):
   with self.assertRaises(ar.Refusal):ar.diagnostic_emit(f.path,'deliberate_budget_refusal')
  event('instrumented_atomic_readiness',child=out,staging_retained_until_owned_cleanup=True,
        published_checksum=ar.digest(original),malformed_refused=True,budget_refused=True)

 def test_instrumented_source_observations(self):
  f=self.fixture(initial=False)
  p=f.write('sources/synthetic.md',SAMPLE)
  ar.snapshot(f.run.sources)
  rows=[ar.read_diagnostic(p) for p in (f.path/'outputs').glob('diagnostic-*.json')]
  capture=next(x for x in rows if x['kind']=='source_capture')
  for side in ['source_before','source_after']:
   state=capture[side]
   self.assertTrue(state['stable_identity'])
   self.assertEqual(state['sha256'],ar.digest(SAMPLE.encode()))
   self.assertEqual(state['nlink'],1)
   self.assertIn('flags',state);self.assertIn('mode',state);self.assertIsInstance(state['xattrs'],dict)
  self.assertEqual(capture['source_before']['identity'],capture['source_after']['identity'])
  begin=next(x for x in rows if x['kind']=='operation_begin')
  end=next(x for x in rows if x['kind']=='operation_completed')
  self.assertEqual(begin['operation_id'],end['operation_id'])
  self.assertIsNone(begin['source_before'])
  self.assertEqual(end['source_after']['sha256'],ar.digest(SAMPLE.encode()))
  self.assertEqual(len({x['sequence'] for x in rows}),len(rows))
  for x in rows:
   for key in ['wall_time_ns','monotonic_ns','pid','thread_id','phase']:self.assertIn(key,x)
  event('instrumented_source_readiness',capture=capture,operation_begin=begin,operation_completed=end)


 def retention_probe(self,f,name):
  import fixture_factory as ff
  ff.DATA['runs'][f.path.name]['expected_retention_probe']=name
  ff.persist()
  return f

 def history_rows(self,f,change=False):
  p=str(f.run.sources/'injected.md')
  state={'identity':[16777233,98765,1,1789486869752740706,1789486869752740706],
         'read_identity':[16777233,98765,1,1789486869752740706,1789486869752740706],
         'end_identity':[16777233,98765,1,1789486869752740706,1789486869752740706],
         'sha256':ar.digest(b'x'),'mode':420,'flags':0,'uid':501,'gid':20,'nlink':1,'xattrs':{},'stable_identity':True}
  after=clone(state)
  if change:
   for key in ['identity','read_identity','end_identity']:after[key][4]+=1
   after['flags']=64
  op=str(uuid.uuid4())
  return p,[
   {'kind':'operation_begin','operation':'fixture_write','operation_id':op,'path':p,'arguments':{'expectation':'exact_fixture_write_v1','bytes':1,'expected_sha256':ar.digest(b'x')},'source_before':None},
   {'kind':'operation_completed','operation':'fixture_write','operation_id':op,'path':p,'source_after':state},
   {'kind':'source_capture','path':p,'source_before':after,'source_after':after,'captured_identity':after['identity'],'captured_sha256':after['sha256']}]

 def test_retention_exact_history(self):
  import fixture_factory as ff
  f=self.fixture(initial=False)
  p,rows=self.history_rows(f)
  for i,r in enumerate(rows,1):r.update(pid=1,sequence=i,monotonic_ns=i)
  self.assertTrue(ff.evaluate_source_history(rows,{p})['passed'])
  changed=clone(rows)
  for side in ['source_before','source_after']:
   for key in ['identity','read_identity','end_identity']:changed[-1][side][key][4]+=1
  changed[-1]['captured_identity'][4]+=1
  result=ff.evaluate_source_history(changed,{p})
  self.assertFalse(result['passed'])
  self.assertIn('Unexplained source transition',[x['reason'] for x in result['issues']])
  # A proposed write must not erase a transition that happened before its begin record.
  op=str(uuid.uuid4());before=clone(changed[-1]['source_after']);after=clone(before);after['sha256']=ar.digest(b'y')
  rewrite=[{'kind':'operation_begin','operation':'fixture_write','operation_id':op,'path':p,'source_before':before,
            'arguments':{'expectation':'exact_fixture_write_v1','bytes':1,'expected_sha256':ar.digest(b'y')},'pid':1,'sequence':4,'monotonic_ns':4},
           {'kind':'operation_completed','operation':'fixture_write','operation_id':op,'path':p,'source_after':after,'pid':1,'sequence':5,'monotonic_ns':5}]
  self.assertFalse(ff.evaluate_source_history(rows[:2]+rewrite,{p})['passed'])
  event('retention_exact_integer_history',one_nanosecond_detected=True,prewrite_laundering_refused=True)

 def test_retention_pass_with_injected_transition(self):
  import fixture_factory as ff
  f=self.retention_probe(self.fixture(initial=False),'injected_unexplained_observation')
  p,rows=self.history_rows(f,True)
  # Invented diagnostic observations only: no source file or metadata is mutated.
  event('retention_injection_declared',run=str(f.path),injected_source_path=p,expected='cleanup refusal and retained run')
  for row in rows:ar.diagnostic_emit(f.path,**row)
  with self.assertRaisesRegex(ar.Refusal,'Lifetime source evaluation refused'):f.cleanup()
  self.assertTrue(f.retained);self.assertTrue(f.path.exists())
  self.assertEqual(ff.DATA['runs'][f.path.name]['state'],'retained_gate_refusal')
  with self.assertRaisesRegex(ar.Refusal,'latched'):f.cleanup()
  event('passing_test_retains_injected_transition',run=str(f.path),test_outcome='passing; retained by gate',metadata_not_modified=True)

 def test_retention_evidence_failure(self):
  import fixture_factory as ff
  f=self.retention_probe(self.fixture(initial=False),'injected_raw_recording_failure')
  original=ff.save_json
  def fail(path,value):
   if value.get('kind')=='retention_raw_chunk':raise OSError('Deliberate raw evidence write failure')
   return original(path,value)
  event('retention_recording_injection_declared',run=str(f.path))
  with mock.patch.object(ff,'save_json',side_effect=fail):
   with self.assertRaisesRegex(OSError,'Deliberate raw evidence'):f.cleanup()
  self.assertTrue(f.retained);self.assertTrue(f.path.exists())
  with self.assertRaisesRegex(ar.Refusal,'latched'):f.cleanup()
  self.assertTrue(list((f.path/'outputs').glob('failure-*.json')))
  event('raw_recording_failure_prevents_deletion',run=str(f.path))

 def test_retention_child_exit_refusal(self):
  f=self.retention_probe(self.fixture(initial=False),'active_owned_child_refusal')
  child=f.child("import time; time.sleep(2)")
  with self.assertRaisesRegex(ar.Refusal,'Active owned child'):f.cleanup()
  result=f.finish(child);self.assertEqual(result['returncode'],0)
  self.assertTrue(f.retained)
  with self.assertRaisesRegex(ar.Refusal,'latched'):f.cleanup()
  event('child_gate_preserves_run',run=str(f.path),child=result)

 def test_retention_raw_cleanup(self):
  import fixture_factory as ff
  f=self.fixture(initial=False);f.write('tmp/probe.txt','disposable diagnostic probe')
  child=f.finish(f.child("print('retention-readiness')"));self.assertEqual(child['returncode'],0)
  expected={p.relative_to(f.path).as_posix():ar.read_bytes(p)[0] for p in (f.path/'outputs').iterdir()}
  f.cleanup();self.assertTrue(f.cleaned);self.assertFalse(f.path.exists())
  chunks={};complete=None
  with (W/'evidence/cleanup_verification.json').open('rb') as stream:
   for line in stream:
    if not line.startswith(b'{"format":'):continue
    frame=json.loads(line);payload=ar._frame_value(frame)
    if payload.get('batch')!=ff.BATCH or payload.get('run')!=str(f.path):continue
    if payload.get('kind')=='retention_raw_chunk':chunks.setdefault(payload['path'],[]).append(payload)
    if payload.get('kind')=='retention_raw_complete':complete=payload
  self.assertIsNotNone(complete)
  for path,raw in expected.items():
   parts=sorted(chunks[path],key=lambda p:p['part'])
   restored=b''.join(bytes.fromhex(p['data']) for p in parts)
   self.assertEqual(restored,raw)
   self.assertTrue(all(ar.digest(bytes.fromhex(p['data']))==p['chunk_sha256'] for p in parts))
  self.assertTrue(ff.CLEANUPS[-1]['independently_absent'])
  event('raw_bytes_preserved_before_verified_cleanup',run=str(f.path),files=len(expected))

 def test_retention_expected_fixture_rewrite(self):
  import fixture_factory as ff
  f=self.fixture(initial=False)
  f.write('sources/synthetic.md','first synthetic text')
  ar.snapshot(f.run.sources)
  f.write('sources/synthetic.md','second synthetic text')
  ar.snapshot(f.run.sources)
  f.cleanup()
  self.assertTrue(f.cleaned)
  self.assertTrue(ff.CLEANUPS[-1]['independently_absent'])
  event('explicit_fixture_rewrite_accepted',run=str(f.path))

 def test_cleanup_precise_refusal_observation(self):
  import fixture_factory as ff
  f=self.retention_probe(self.fixture(initial=False),'injected_preapproval_identity_observation')
  target=f.path/'RUN_OWNER.json'
  original=ff.cleanup_observation;injected=[]
  event('cleanup_observation_injection_declared',run=str(f.path),path=str(target),
        phase='preapproval_compare',fields={'ctime_ns_delta':1,'flags_xor':64})
  def observation(path,phase):
   row=original(path,phase)
   if path==target and phase=='preapproval_compare':
    row=clone(row);row['identity'][4]+=1;row['flags']^=64
    row['injection']='declared_observation_only';injected.append(row)
   return row
  with mock.patch.object(ff,'cleanup_observation',side_effect=observation):
   with self.assertRaisesRegex(ar.Refusal,'Entry identity changed before deletion approval'):f.cleanup()
  frames=[]
  with (W/'evidence/cleanup_verification.json').open('rb') as stream:
   for line in stream:
    if line.startswith(b'{"format":'):
     row=ar._frame_value(json.loads(line))
     if row.get('batch')==ff.BATCH and row.get('run')==str(f.path):frames.append(row)
  inventory=next(x for x in frames if x.get('kind')=='preapproval_inventory')
  refusal=next(x for x in frames if x.get('kind')=='cleanup_refusal')
  self.assertLess(frames.index(inventory),frames.index(refusal))
  self.assertEqual(refusal['inventory_id'],inventory['inventory_id'])
  self.assertEqual(refusal['path'],str(target))
  self.assertEqual(refusal['observed'],injected[0])
  self.assertEqual(refusal['observed']['identity'][4],refusal['expected']['identity'][4]+1)
  self.assertEqual(refusal['observed']['sha256'],refusal['expected']['sha256'])
  self.assertEqual(refusal['observed']['flags'],refusal['expected']['flags']^64)
  self.assertTrue(all(type(n) is int for n in refusal['expected']['identity']))
  self.assertIs(type(refusal['wall_time_ns']),int)
  self.assertFalse(refusal['attempted']);self.assertTrue(f.retained)
  self.assertEqual({x['path'] for x in inventory['entries']},
                   {x['path'] for x in f.inventory() if not x['path'].startswith('outputs/failure-')})
  with self.assertRaisesRegex(ar.Refusal,'latched'):f.cleanup()
  event('precise_cleanup_refusal_verified',run=str(f.path),inventory_id=inventory['inventory_id'],
        refusal=refusal,metadata_not_modified=True)

 def test_raw_preservation_precise_refusal(self):
  import fixture_factory as ff
  f=self.retention_probe(self.fixture(initial=False),'injected_raw_preservation_observation')
  original=ff.cleanup_observation;injected=[]
  event('raw_preservation_injection_declared',run=str(f.path),phase='raw_preservation',
        fields={'ctime_ns_delta':1,'flags_xor':64})
  def observation(path,phase,captured=None):
   row=original(path,phase,captured)
   if phase=='raw_preservation':
    row=clone(row);row['identity'][4]+=1;row['flags']^=64
    row['injection']='declared_observation_only';injected.append(row)
   return row
  with mock.patch.object(ff,'cleanup_observation',side_effect=observation):
   with self.assertRaisesRegex(ar.Refusal,'Diagnostic changed before preservation'):f.cleanup()
  frames=[]
  with (W/'evidence/cleanup_verification.json').open('rb') as stream:
   for line in stream:
    if line.startswith(b'{"format":'):
     row=ar._frame_value(json.loads(line))
     if row.get('batch')==ff.BATCH and row.get('run')==str(f.path):frames.append(row)
  inventory=next(x for x in frames if x.get('kind')=='preapproval_inventory')
  refusal=next(x for x in frames if x.get('kind')=='cleanup_refusal')
  self.assertLess(frames.index(inventory),frames.index(refusal))
  self.assertEqual(refusal['inventory_id'],inventory['inventory_id'])
  self.assertEqual(refusal['phase'],'raw_preservation')
  self.assertEqual(refusal['observed'],injected[0])
  self.assertEqual(refusal['path'],injected[0]['path'])
  self.assertEqual(refusal['observed']['identity'][:4],refusal['expected']['identity'][:4])
  self.assertEqual(refusal['observed']['identity'][4],refusal['expected']['identity'][4]+1)
  self.assertEqual(refusal['observed']['flags'],refusal['expected']['flags']^64)
  self.assertEqual(refusal['observed']['sha256'],refusal['expected']['sha256'])
  self.assertTrue(all(type(v) is int for v in refusal['expected']['identity']))
  self.assertIs(type(refusal['wall_time_ns']),int)
  self.assertFalse(refusal['attempted']);self.assertTrue(f.retained)
  with self.assertRaisesRegex(ar.Refusal,'latched'):f.cleanup()
  event('raw_preservation_precise_refusal_passed',run=str(f.path),refusal=refusal,
        metadata_not_modified=True)
