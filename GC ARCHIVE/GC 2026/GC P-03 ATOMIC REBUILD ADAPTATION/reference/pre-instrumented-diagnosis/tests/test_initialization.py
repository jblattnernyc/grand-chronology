from fixture_factory import *

class Initialization(Case):
 def test_empty_initialization(self):
  f=self.fixture(initial=False);c=f.run.initial('initialize',True)
  self.assertIsNone(c['recovery']);self.assertEqual(f.run.verify(True)['rows'],0)
  event('empty_initialization',control=c)
 def test_legacy_adoption_preserves_bytes(self):
  f=self.fixture(initial=False);f.seed();old=f.run.database.read_bytes();c=f.run.initial('adopt',True)
  self.assertIsNone(c['current']['build_id']);self.assertEqual(old,f.run.database.read_bytes());f.run.verify(True)
  f.sources('newgenerationmarker');f.run.rebuild(True);event('legacy_adoption',sha256=ar.digest(old),control=c)
 def test_missing_and_invalid_catalog(self):
  for value in [None,b'invalid']:
   with self.subTest(value=value):
    f=self.fixture(initial=False)
    if value:f.write('catalog/gc_text_files.sqlite',value)
    with self.assertRaises(Exception):f.run.rebuild(True)
    with self.assertRaises(Exception):f.run.initial('adopt',True)
    self.assertEqual(list(f.run.runtime.iterdir()),[])
 def test_nonempty_initialization_refused(self):
  f=self.fixture(initial=False);f.sources()
  with self.assertRaises(ar.Refusal):f.run.initial('initialize',True)
 def test_initial_interruption_is_ambiguous_and_refused(self):
  for stage in ['ownership_created','initial_before_replace','initial_after_replace','control_before_replace','control_after_replace']:
   f=self.fixture(initial=False)
   def stop(s,r):
    if s==stage:raise OSError('Injected initial interruption')
   with self.assertRaises(OSError):f.run.initial('initialize',True,stop)
   with self.assertRaises(ar.Refusal):f.run.initial('initialize',True)
   event('initial_interruption',stage=stage,entries=[p.name for p in f.run.runtime.iterdir()])

 def test_bootstrap_lock_covers_initialization_and_adoption(self):
  for action in ['initialize','adopt']:
   f=self.fixture(initial=False)
   if action=='adopt':f.seed()
   fd=os.open(f.path,os.O_RDONLY)
   try:
    fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
    with self.assertRaises(ar.Refusal):f.run.initial(action,True)
    self.assertEqual(list(f.run.runtime.iterdir()),[])
   finally:os.close(fd)
   f.run.initial(action,True);event('bootstrap_exclusion',action=action)
