from fixture_factory import *

class Recovery(Case):
 def test_process_interruptions_and_retries(self):
  stages=['building','captured','source_read','constructing','before_commit','constructed','validated','candidate_synced','preserving','preserved','before_replace','after_replace','post_verification','publication_control_before_replace','publication_control_after_replace','control_verified']
  for stage in stages:
   with self.subTest(stage=stage):
    f=self.fixture();f.sources();old=f.run.control()['current']
    code="""import os,sys
from pathlib import Path
from atomic_rebuild import Run
r=Run(Path(sys.argv[1]))
def hook(stage,r):
 if stage==sys.argv[2]:os._exit(73)
r.rebuild(True,hook)
"""
    result=f.finish(f.child(code,stage));self.assertEqual(result['returncode'],73)
    out=f.run.recover(True);again=f.run.recover(True)
    if stage not in ['publication_control_after_replace','control_verified']:self.assertEqual(f.run.control()['current'],old)
    self.assertEqual(again['status'],'RECOVERY_NOT_NEEDED');event('rebuild_process_interruption',stage=stage,result=result,recovery=out)
 def test_recovery_process_interruptions(self):
  stages=['recovery_recorded','recovery_before_replace','recovery_after_replace','recovery_verified','recovery_control_before_replace','recovery_control_after_replace']
  for stage in stages:
   f=self.fixture();f.sources();old=f.run.control()['current']
   def fail(s,r):
    if s=='after_replace':raise OSError('postpublication failure')
   with self.assertRaises(OSError):f.run.rebuild(True,fail)
   code="""import os,sys
from pathlib import Path
from atomic_rebuild import Run
r=Run(Path(sys.argv[1]))
def hook(stage,r):
 if stage==sys.argv[2]:os._exit(74)
r.recover(True,hook)
"""
   result=f.finish(f.child(code,stage));self.assertEqual(result['returncode'],74);out=f.run.recover(True)
   self.assertEqual(f.run.control()['current'],old);self.assertEqual(f.run.standalone(f.run.database),old['sha256'])
   event('recovery_process_interruption',stage=stage,result=result,retry=out)
 def test_unknown_newer_recovery_refusal(self):
  f=self.fixture();f.sources()
  def fail(s,r):
   if s=='after_replace':raise OSError('injected')
  with self.assertRaises(OSError):f.run.rebuild(True,fail)
  c=sqlite3.connect(f.run.database);c.execute("INSERT INTO index_metadata VALUES ('unidentified','newer')");c.commit();c.close();unknown=f.run.database.read_bytes()
  with self.assertRaises(ar.Refusal):f.run.recover(True)
  self.assertEqual(unknown,f.run.database.read_bytes());event('unknown_newer_refused',sha256=ar.digest(unknown))
 def test_injected_construction_and_io_failures(self):
  for kind in ['parse','read','disk_full','permission','sync','replace','validation','postpublication']:
   f=self.fixture();f.sources();old=f.run.database.read_bytes()
   stage={'parse':'source_read','read':'source_read','disk_full':'constructing','permission':'preserving','sync':'candidate_synced','replace':'before_replace','validation':'validated','postpublication':'post_verification'}[kind]
   def fail(s,r):
    if s==stage:raise OSError(28 if kind=='disk_full' else 13,'Injected '+kind)
   with self.assertRaises(OSError):f.run.rebuild(True,fail)
   if kind!='postpublication':self.assertEqual(old,f.run.database.read_bytes())
   result=f.run.recover(True);self.assertEqual(old,f.run.database.read_bytes());event('injected_failure',kind=kind,recovery=result)
 def test_real_call_fault_injection(self):
  for target in ['builder.build_record','read_bytes','synchronize','os.replace']:
   f=self.fixture();f.sources();old=f.run.database.read_bytes()
   if target=='builder.build_record':patch=mock.patch.object(builder,'build_record',side_effect=ValueError('injected parser failure'))
   elif target=='read_bytes':
    original=ar.read_bytes
    def deny(p):
     if str(p).endswith('synthetic.md'):raise PermissionError('injected source denial')
     return original(p)
    patch=mock.patch.object(ar,'read_bytes',side_effect=deny)
   elif target=='synchronize':patch=mock.patch.object(ar,'synchronize',side_effect=OSError(5,'injected fsync failure'))
   else:patch=mock.patch.object(ar.os,'replace',side_effect=OSError(13,'injected replace failure'))
   with patch:
    with self.assertRaises(Exception):f.run.rebuild(True)
   self.assertEqual(old,f.run.database.read_bytes());event('call_fault',target=target)
