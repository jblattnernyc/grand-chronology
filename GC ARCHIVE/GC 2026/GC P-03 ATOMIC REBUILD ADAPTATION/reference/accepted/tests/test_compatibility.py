import ast
from dataclasses import asdict
import functools
import io
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import types
import unittest
from unittest.mock import patch
from fixture_factory import Case, ar, builder, event, WORKSPACE, SAMPLE

class CompatibilityTests(Case):
    def test_extraction_ast_and_schema_query_identity(self):
        reference=(WORKSPACE/'reference/build_gc_text_index.py').read_text()
        implementation=(WORKSPACE/'implementation/build_gc_text_index.py').read_text()
        nodes=lambda source:{n.name:ast.dump(n,include_attributes=False) for n in ast.parse(source).body
                             if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
        original=nodes(reference);derived=nodes(implementation)
        allowed={'build_database','parse_args','main'}
        for name,value in original.items():
            if name not in allowed:self.assertEqual(derived[name],value,name)
        for name in ['gc_schema.sql','gc_queries.sql']:
            self.assertEqual((WORKSPACE/'implementation'/name).read_bytes(),(WORKSPACE/'reference'/name).read_bytes())
        self.assertEqual(builder.SCHEMA_VERSION,'5')
        self.assertEqual(builder.EXTRACTION_RULES_VERSION,'2026-08-03.1')
        self.assertNotIn('DEFAULT_DB_PATH',implementation)

    def test_existing_parser_regressions_in_bounded_synthetic_tmp(self):
        f=self.fixture()
        # Execute copied test definitions only; import resolves exclusively to the
        # experimental builder. Never execute/import the reference builder.
        code=(WORKSPACE/'reference/test_build_gc_text_index.py').read_text()
        module=types.ModuleType('p03_original_parser_tests')
        module.__file__=str(WORKSPACE/'reference/test_build_gc_text_index.py')
        exec(compile(code,module.__file__,'exec'),module.__dict__)
        temp_original=tempfile.TemporaryDirectory
        with patch.object(tempfile,'TemporaryDirectory',functools.partial(temp_original,dir=f.path/'tmp')):
            stream=io.StringIO()
            result=unittest.TextTestRunner(stream=stream,verbosity=2).run(unittest.defaultTestLoader.loadTestsFromModule(module))
        self.assertTrue(result.wasSuccessful(),stream.getvalue())
        self.assertEqual(list((f.path/'tmp').iterdir()),[])
        event('existing_parser_regressions',f,tests=result.testsRun,raw_output=stream.getvalue())

    def test_semantic_records_and_representative_searches(self):
        f=self.fixture()
        ollama=SAMPLE.replace('AI-GENERATED TITLE: "Synthetic Chronology"','SESSION PROFILE: LOCAL_OLLAMA')
        ollama=ollama.replace('ASSISTANT: ChatGPT (GPT-5.6 Sol)','ASSISTANT: gpt-oss:20b via Ollama')
        ollama=ollama.replace('CONVERSATION ID: aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee',
                              'LOCAL RUNTIME\nRUNTIME: Ollama\nMODEL: gpt-oss:20b\nLOCAL API ENDPOINT: http://localhost:11434/api')
        f.write('sources/GC GPT-OSS-20B/GC EXTRA CHATS/local.md',ollama)
        f.write('sources/.hidden.md','Ignored fixture')
        f.write('sources/GC INDEX/excluded.txt','Ignored fixture')
        f.changed();result=f.run.rebuild(maintenance=True)
        with f.run.coordination(False,consumer=True):
            c=f.run.connect(f.run.database)
            try:
                self.assertEqual(c.execute('SELECT count(*) FROM sessions').fetchone()[0],3)
                rows=c.execute("SELECT count(*) FROM sessions_fts WHERE sessions_fts MATCH 'syntheticmarker'").fetchone()[0]
                self.assertEqual(rows,3)
                self.assertEqual(c.execute("SELECT count(*) FROM sessions_fts WHERE sessions_fts MATCH '\"inflationary epoch\"'").fetchone()[0],2)
                self.assertEqual(c.execute("SELECT count(*) FROM sessions_fts WHERE sessions_fts MATCH 'newgenerationmarker'").fetchone()[0],1)
                self.assertEqual(c.execute("SELECT ai_generated_title,conversation_id FROM sessions WHERE filename='local.md'").fetchone(),(None,None))
                before=ar.digest(f.run.database.read_bytes())
                with self.assertRaises(sqlite3.OperationalError):c.execute('CREATE TABLE forbidden_write(x)')
                self.assertEqual(ar.digest(f.run.database.read_bytes()),before)
            finally:c.close()
        event('schema_queries_fts_and_profiles',f,result=result,searches={'syntheticmarker':3,'inflationary epoch':2,'newgenerationmarker':1},readonly_write_refused=True)

    def test_independent_rebuild_meaningful_content(self):
        fixtures=[self.fixture(),self.fixture()]
        collected=[]
        for f in fixtures:
            f.changed();f.run.rebuild(maintenance=True)
            c=f.run.connect(f.run.database)
            try:
                c.row_factory=sqlite3.Row
                rows=[dict(r) for r in c.execute('SELECT * FROM sessions ORDER BY relative_path')]
                for row in rows:
                    for name in ['absolute_path','file_modified_at','indexed_at']:row.pop(name)
                collected.append(rows)
            finally:c.close()
        self.assertEqual(*collected)
        event('independent_logical_contents',fixtures[0],excluded=['absolute_path','file_modified_at','indexed_at'],equal=True)

    def test_make_serial_parallel_and_refusal(self):
        for jobs in [1,4]:
            f=self.fixture();f.changed()
            command=['make','-j'+str(jobs),'-C',str(WORKSPACE/'implementation'),
                     'RUN='+str(f.path),'SOURCES='+str(f.run.sources),'DB='+str(f.run.database),
                     'MAINTENANCE=1','rebuild-check']
            p=subprocess.run(command,capture_output=True,text=True,env=f.env(),timeout=30)
            self.assertEqual(p.returncode,0,p.stdout+p.stderr)
            self.assertLess(p.stdout.find('"status": "SUCCESS"'),p.stdout.find('"status": "VERIFIED"'))
            event('make_serial' if jobs==1 else 'make_parallel',f,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr)
        f=self.fixture(initial=False)
        for target in ['check','rebuild']:
            p=subprocess.run(['make','-C',str(WORKSPACE/'implementation'),'RUN='+str(f.path),
                              'SOURCES='+str(f.run.sources),'DB='+str(f.run.database),'MAINTENANCE=1',target],
                             capture_output=True,text=True,env=f.env(),timeout=15)
            self.assertNotEqual(p.returncode,0);self.assertFalse(f.run.database.exists())
            event('make_missing_'+target,f,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr)
        for target in ['clean','rebuild-check']:
            p=subprocess.run(['make','-C',str(WORKSPACE/'implementation'),target],
                             capture_output=True,text=True,env=f.env(),timeout=15)
            self.assertNotEqual(p.returncode,0)
            event('make_no_authorized_inputs_'+target,f,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr)

    def test_make_combined_goals_share_one_ordered_rebuild(self):
        for goals in [['rebuild','check'],['rebuild-check','check','rebuild']]:
            f=self.fixture();f.changed()
            p=subprocess.run(['make','-j4','-C',str(WORKSPACE/'implementation'),'RUN='+str(f.path),
                              'SOURCES='+str(f.run.sources),'DB='+str(f.run.database),'MAINTENANCE=1',*goals],
                             capture_output=True,text=True,env=f.env(),timeout=30)
            self.assertEqual(p.returncode,0,p.stdout+p.stderr)
            self.assertEqual(p.stdout.count('"status": "SUCCESS"'),1)
            self.assertEqual(p.stdout.count('"status": "VERIFIED"'),1)
            self.assertLess(p.stdout.index('"status": "SUCCESS"'),p.stdout.index('"status": "VERIFIED"'))
            event('make_combined_'+'_'.join(goals),f,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr)
