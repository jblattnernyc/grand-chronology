from fixture_factory import *

class Make(Case):
 def test_serial_parallel_and_combined_graphs(self):
  for root in [False,True]:
   for jobs,goals in [(1,['rebuild-check']),(4,['rebuild-check']),(4,['rebuild','check','rebuild-check'])]:
    f=self.fixture();f.sources();before=len(list((f.run.runtime/'attempts').iterdir()))
    cmd=['make','-j'+str(jobs)]
    if root:cmd+=['-f','root.Makefile'];goals=['index-'+x for x in goals]
    cmd+=goals+['RUN='+str(f.path),'MAINTENANCE=1','PYTHON='+sys.executable]
    p=f.spawn(cmd,cwd=W/('tests' if root else 'implementation'));result=f.finish(p)
    self.assertEqual(result['returncode'],0,result);self.assertEqual(len(list((f.run.runtime/'attempts').iterdir())),before+1);f.run.verify(True)
    event('make_graph',root=root,jobs=jobs,goals=goals,result=result)
 def test_missing_and_generic_clean_refused(self):
  for goal in ['check','clean']:
   f=self.fixture(initial=False);p=f.spawn(['make',goal,'RUN='+str(f.path),'MAINTENANCE=1','PYTHON='+sys.executable],cwd=W/'implementation');result=f.finish(p);self.assertNotEqual(result['returncode'],0);self.assertFalse(f.run.database.exists())
