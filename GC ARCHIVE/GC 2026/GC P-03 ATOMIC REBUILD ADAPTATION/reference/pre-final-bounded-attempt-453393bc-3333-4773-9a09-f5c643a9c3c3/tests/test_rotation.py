from fixture_factory import *

class Rotation(Case):
 def test_three_successive_publications(self):
  f=self.fixture();lock=ar.identity(f.run.lock_path.stat())[:2];generations=[f.run.control()['current']];observed=[]
  for i in range(3):
   f.sources(' generation'+str(i))
   def hook(stage,r):
    if stage=='control_verified':observed.append(len(list((r.runtime/'recovery').iterdir())))
    measure()
   result=f.run.rebuild(True,hook);c=f.run.control();generations.append(c['current'])
   self.assertEqual(c['recovery'],generations[-2]);self.assertEqual(len(list((f.run.runtime/'recovery').iterdir())),1)
   self.assertEqual(ar.identity(f.run.lock_path.stat())[:2],lock);f.run.verify(True)
  self.assertEqual(observed,[1,2,2]);self.assertEqual(len({g['id'] for g in generations}),4)
  event('three_publications',generations=generations,temporary_recovery_counts=observed,stable_lock=lock)
 def test_rotation_cleanup_retries(self):
  for stage in ['rotation_before_unlink','rotation_after_unlink','publication_control_after_replace','control_verified']:
   f=self.fixture();f.sources();f.run.rebuild(True);prior=f.run.control();f.sources('newgenerationmarker')
   def fail(s,r):
    if s==stage:raise PermissionError('Injected rotation interruption')
   with self.assertRaises(PermissionError):f.run.rebuild(True,fail)
   new=f.run.control();self.assertNotEqual(new['current'],prior['current'])
   f.run.cleanup(True);f.run.cleanup(True);f.run.verify(True)
   self.assertEqual(len(list((f.run.runtime/'recovery').iterdir())),1)
   event('rotation_retry',stage=stage,control=new)
