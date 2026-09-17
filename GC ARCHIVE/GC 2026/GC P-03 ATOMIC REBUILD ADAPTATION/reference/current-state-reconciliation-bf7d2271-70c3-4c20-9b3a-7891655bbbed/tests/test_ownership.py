from fixture_factory import *

class Ownership(Case):
 def test_maintenance_assertion(self):
  f=self.fixture()
  for method in [f.run.rebuild,f.run.recover,f.run.cleanup,f.run.verify]:
   with self.assertRaises(ar.Refusal):method()
 def test_foreign_malformed_missing_ownership(self):
  for field,value in [('version',2),('catalog_id','bad'),('database','/not/authorized'),('run_token',str(uuid.uuid4()))]:
   f=self.fixture();p=f.run.owner_path;original=p.read_bytes();owner=json.loads(original);owner[field]=value;p.write_text(json.dumps(owner))
   with self.assertRaises(ar.Refusal):f.run.rebuild(True)
   self.assertEqual(ar.digest(f.run.database.read_bytes()),f.old);p.write_bytes(original)
  f=self.fixture();p=f.run.owner_path;original=p.read_bytes();p.unlink()
  with self.assertRaises(Exception):f.run.rebuild(True)
  p.write_bytes(original)
 def test_lock_inode_replacement_refused(self):
  f=self.fixture();p=f.run.lock_path;b=p.read_bytes();p.unlink();p.write_bytes(b)
  with self.assertRaises(ar.Refusal):f.run.rebuild(True)
 def test_shared_and_exclusive_lock_lifetime(self):
  f=self.fixture();f.sources()
  for consumer in [True,False]:
   code="""import sys,time
from pathlib import Path
from atomic_rebuild import Run
r=Run(Path(sys.argv[1]))
with r.coordination(True,consumer=sys.argv[2]=='True'):
 c=r.connect(r.database);c.execute('SELECT count(*) FROM sessions').fetchone()
 print('READY',flush=True);sys.stdin.read(0);time.sleep(1)
 c.execute('SELECT count(*) FROM sessions').fetchone();c.close()
"""
   p=f.child(code,str(consumer))
   import select
   self.assertTrue(select.select([p.stdout],[],[],5)[0]);self.assertEqual(p.stdout.readline().strip(),'READY')
   for action in [f.run.rebuild,f.run.recover,f.run.cleanup]:
    with self.assertRaises(ar.Refusal):action(True)
   with self.assertRaises(BlockingIOError):f.cleanup()
   result=f.finish(p);self.assertEqual(result['returncode'],0);event('lock_lifetime',consumer=consumer,result=result)
  f.run.rebuild(True)
