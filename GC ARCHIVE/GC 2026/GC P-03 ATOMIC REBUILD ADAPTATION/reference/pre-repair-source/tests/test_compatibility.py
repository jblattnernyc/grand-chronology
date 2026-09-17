from fixture_factory import *

class Compatibility(Case):
 def test_ast_schema_queries_and_versions(self):
  ca=ast.parse((W/'reference/canonical/build_gc_text_index.py').read_text());impl=ast.parse((W/'implementation/build_gc_text_index.py').read_text())
  nodes={n.name:ast.dump(n,include_attributes=False) for n in ca.body if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
  count=0
  for n in impl.body:
   if isinstance(n,(ast.FunctionDef,ast.ClassDef)) and n.name!='main':self.assertEqual(ast.dump(n,include_attributes=False),nodes[n.name]);count+=1
  for name in ['gc_schema.sql','gc_queries.sql']:self.assertEqual((W/'implementation'/name).read_bytes(),(W/'reference/canonical'/name).read_bytes())
  self.assertEqual(builder.SCHEMA_VERSION,'5');self.assertEqual(builder.EXTRACTION_RULES_VERSION,'2026-08-03.1');event('semantic_identity',unchanged_functions_and_classes=count)
 def test_parser_regressions_in_bounded_temporary_directory(self):
  f=self.fixture();import tempfile,types
  text=(W/'reference/canonical/test_build_gc_text_index.py').read_text()
  module=types.ModuleType('successor_parser_regressions')
  # Derive in memory, replace temporary construction with explicit owning-run dir.
  text=text.replace('tempfile.TemporaryDirectory()', 'tempfile.TemporaryDirectory(dir=BOUNDED_TMP)')
  module.__dict__['BOUNDED_TMP']=str(f.path/'tmp')
  exec(compile(text,str(W/'tests/test_compatibility.py')+'::derived_parser_regressions','exec'),module.__dict__)
  out=io.StringIO();result=unittest.TextTestRunner(stream=out,verbosity=2).run(unittest.defaultTestLoader.loadTestsFromModule(module))
  event('parser_regressions',tests=result.testsRun,failures=len(result.failures),errors=len(result.errors),output=out.getvalue());self.assertTrue(result.wasSuccessful());self.assertEqual(result.testsRun,7)
 def test_saved_queries_fts_searches_and_metadata(self):
  f=self.fixture();f.sources('newgenerationmarker');f.write('sources/GC GPT-4/GC TEST/bad_utf8.txt',b'USER\nWhat is a synthetic encoding?\nASSISTANT\nSyntheticmarker \xff\n')
  f.run.rebuild(True);v=f.run.verify(True);self.assertEqual(v['saved_queries'],19);self.assertTrue(v['fts_external_content'])
  c=f.run.connect(f.run.database)
  try:
   counts={word:c.execute('SELECT count(*) FROM sessions_fts WHERE sessions_fts MATCH ?',(word,)).fetchone()[0] for word in ['syntheticmarker','inflationary','newgenerationmarker']}
   self.assertEqual(counts,{'syntheticmarker':3,'inflationary':1,'newgenerationmarker':1})
   m=dict(c.execute('SELECT key,value FROM index_metadata'));self.assertEqual(m['database_name'],'gc_text_files.sqlite');self.assertTrue(ar.valid_uuid(m['rebuild_build_id']))
  finally:c.close()
  event('catalog_validation',validation=v,searches=counts,metadata=m)
 def test_candidate_corruption_fts_schema_and_identity_refused(self):
  for kind in ['fts','schema','version','metadata','row','bytes']:
   f=self.fixture();f.sources()
   def corrupt(stage,r):
    if stage!='constructed':return
    p=r.attempt/'candidate.sqlite'
    if kind=='bytes':p.write_bytes(b'corrupt');return
    c=sqlite3.connect(p)
    try:
     sql={'fts':"INSERT INTO sessions_fts(sessions_fts) VALUES ('delete-all')",'schema':'CREATE TABLE extra(x)','version':'PRAGMA user_version=6','metadata':"UPDATE index_metadata SET value='candidate.sqlite' WHERE key='database_name'",'row':"UPDATE sessions SET topic='incorrect'"}[kind]
     c.execute(sql);c.commit()
    finally:c.close()
   with self.assertRaises(Exception):f.run.rebuild(True,corrupt)
   self.assertEqual(ar.digest(f.run.database.read_bytes()),f.old);event('candidate_invalid',kind=kind)
