from fixture_factory import *

class Boundaries(Case):
 def test_escapes_case_links_hardlinks_and_unavailable(self):
  f=self.fixture()
  for path in ['/tmp/forbidden',str(f.path)+'/../outside']:
   with self.assertRaises(ar.Refusal):ar.lexical(path,f.path)
  with self.assertRaises(ar.Refusal):ar.Run(f.path,database=W/'reference/canonical/gc_text_files.sqlite')
  p=f.write('boundary_fixtures/file.md','synthetic');q=f.path/'boundary_fixtures/alias.md';os.link(p,q);f.extra.add('boundary_fixtures/alias.md')
  with self.assertRaises(ar.Refusal):ar.read_bytes(p)
  q.unlink();q.symlink_to(p)
  with self.assertRaises(ar.Refusal):ar.read_bytes(q)
  with self.assertRaises(ar.Refusal):ar.inspect(str(p).replace('file.md','FILE.md'))
  f.sources()
  original=ar.unavailable
  with mock.patch.object(ar,'unavailable',side_effect=lambda s:s.st_ino==p.stat().st_ino or original(s)):
   with self.assertRaises(ar.Refusal):ar.read_bytes(p)
  event('path_boundaries',synthetic_dataless_injection=True)
 def test_eligible_changes_and_ignored_byte_policy(self):
  for mode in ['addition','disappearance','bytes','newly_eligible','ignored']:
   f=self.fixture();f.sources();binary=f.write('sources/unrelated.bin',b'\0binary');hidden=f.write('sources/.hidden.md','ignored');f.write('sources/GC INDEX/runtime/ignored.md','ignored')
   original=ar.read_bytes
   def no_binary(p):
    if p==binary or p==hidden or '/GC INDEX/' in str(p):raise AssertionError('Ignored bytes opened')
    return original(p)
   done=False
   def change(stage,r):
    nonlocal done
    if stage!='captured' or done:return
    done=True
    if mode=='addition':f.write('sources/new.md',SAMPLE)
    elif mode=='disappearance':(f.path/'sources/GC GPT-4/GC TEST/legacy.txt').unlink()
    elif mode=='bytes':f.sources('changed')
    elif mode=='newly_eligible':binary.rename(f.path/'sources/new.md')
    else:binary.write_bytes(b'new ignored bytes')
   with mock.patch.object(ar,'read_bytes',side_effect=no_binary):
    if mode=='ignored':f.run.rebuild(True,change)
    else:
     with self.assertRaises(ar.Refusal):f.run.rebuild(True,change)
     self.assertEqual(ar.digest(f.run.database.read_bytes()),f.old)
   event('source_boundary',mode=mode)
 def test_wal_sidecar_refusal_without_repair(self):
  for suffix in ['-wal','-shm','-journal','wal_header']:
   f=self.fixture(initial=False);f.seed()
   if suffix=='wal_header':
    data=bytearray(f.run.database.read_bytes());data[18:20]=b'\2\2';f.run.database.write_bytes(data)
   else:f.write('catalog/gc_text_files.sqlite'+suffix,b'invented sidecar')
   before=f.inventory()
   with self.assertRaises(ar.Refusal):f.run.initial('adopt',True)
   self.assertEqual(before,f.inventory());event('unsupported_sqlite_refused',kind=suffix)
 def test_changed_identity_and_unsupported_schema(self):
  f=self.fixture();f.sources();original=ar.read_bytes
  def changed(p):
   data,s=original(p)
   if str(p).endswith('synthetic.md'):
    class Info:
     st_dev=s.st_dev;st_ino=s.st_ino+1;st_size=s.st_size;st_mtime_ns=s.st_mtime_ns;st_ctime_ns=s.st_ctime_ns
    return data,Info()
   return data,s
  with mock.patch.object(ar,'read_bytes',side_effect=changed):
   with self.assertRaises(ar.Refusal):ar.snapshot(f.run.sources)
  f=self.fixture(initial=False);f.seed();c=sqlite3.connect(f.run.database);c.execute('CREATE TABLE unsupported(x)');c.commit();c.close()
  with self.assertRaises(ar.Refusal):f.run.initial('adopt',True)
