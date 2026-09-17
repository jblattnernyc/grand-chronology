"""Invented fixtures and positively owned, no-follow cleanup for P-03 only."""
from __future__ import annotations
import hashlib
import io
import json
import os
from pathlib import Path
import re
import sqlite3
import stat
import subprocess
import sys
import time
import unittest
import uuid

WORKSPACE=Path('/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC INDEX SCHEMA 6 AND ATOMIC REBUILD')
sys.dont_write_bytecode=True
sys.path.insert(0,str(WORKSPACE/'implementation'))
import atomic_rebuild as ar
import build_gc_text_index as builder

_prior_path=WORKSPACE/'evidence/test_results.json'
_PRIOR=json.loads(_prior_path.read_text()) if _prior_path.exists() else {}
HISTORY=_PRIOR.get('history',[])
if _PRIOR.get('events') or 'unittest' in _PRIOR:
    HISTORY.append({k:v for k,v in _PRIOR.items() if k!='history'})
EVENTS=[]
FIXTURES=[]

SAMPLE='''# Synthetic Chronology

## USER
What is a synthetic epoch?

## ASSISTANT
Syntheticmarker inflationary epoch radiocarbon café.

## USER
[SYNTHETIC EPOCH]

AI-GENERATED TITLE: "Synthetic Chronology"

CONVERSATION ID: aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee

ASSISTANT: ChatGPT (GPT-5.6 Sol)

DEVELOPER: OpenAI

USER: Synthetic Researcher

TIMESTAMP: Monday, June 29th, 2026 at 11:49:03 EDT (-04:00) - RFC 2822: Mon, 29 Jun 2026 11:49:03 -0400 - ISO 8601: 2026-06-29T15:49:03Z - UNIX TIMESTAMP: 1782748143 - [TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - Could you please provide a summary of this conversation?

## ASSISTANT
Synthetic summary.
'''

class Fixture:
    def __init__(self,label='test',initial=True):
        self.name=re.sub('[^A-Za-z0-9_-]','_',label)+'_'+uuid.uuid4().hex
        self.path=ar.RUNS/self.name
        ar.inspect(ar.RUNS,directory=True)
        self.path.mkdir(mode=0o700)
        self.owned={'RUN_OWNER.json','catalog/rebuild.lock','catalog/recovery_state.json',
                    'catalog/gc_text_files.sqlite','candidate/candidate.sqlite','recovery/previous.sqlite'}
        for d in ['sources','catalog','candidate','recovery','boundary_fixtures','tmp']:
            (self.path/d).mkdir()
        self.token=str(uuid.uuid4())
        ar.create_file(self.path/'RUN_OWNER.json',json.dumps({'profile':'P03_SYNTHETIC','run_id':self.name,
                      'run_path':str(self.path),'token':self.token}).encode())
        self.children=[]
        self.cleaned=False
        FIXTURES.append(self)
        self.run=ar.Run(str(self.path),str(self.path/'sources'),str(self.path/'catalog/gc_text_files.sqlite'))
        self.write('sources/GC GPT-5.6/GC PREHISTORY/synthetic.md',SAMPLE)
        self.write('sources/GC GPT-4/GC TEST/legacy.txt','USER\nWhat is synthetic legacy?\nASSISTANT\nSyntheticmarker legacy.\n')
        if initial:
            self.seed()
        self.old=ar.digest(self.run.database.read_bytes()) if initial else None

    def write(self,rel,data):
        p=ar.lexical(str(self.path/rel),self.path)
        require_parent=p.parent
        # Only harness-created directories beneath this run.
        require_parent.mkdir(parents=True,exist_ok=True)
        ar.inspect(require_parent,directory=True)
        if os.path.lexists(p): ar.inspect(p)
        if isinstance(data,str):data=data.encode()
        p.write_bytes(data)
        self.owned.add(rel)
        return p

    def seed(self):
        require=ar.require
        require(not os.path.lexists(self.run.database),'Initial seed collision')
        inventory,items=ar.snapshot(self.run.sources)
        records=[builder.build_record(p,self.run.sources,'2026-09-13T00:00:00Z') for p in items]
        connection=sqlite3.connect(self.run.database)
        try:
            connection.execute('PRAGMA temp_store=MEMORY')
            connection.executescript(ar.read_bytes(ar.SCHEMA)[0].decode())
            builder.write_metadata(connection,self.run.sources,self.run.database,ar.SCHEMA,
                                   '2026-09-13T00:00:00Z',len(records))
            builder.insert_records(connection,records)
            connection.commit()
        finally: connection.close()
        self.run.validate(self.run.database,expected_records=records,fts=True)

    def changed(self):
        p=self.path/'sources/GC GPT-5.6/GC PREHISTORY/synthetic.md'
        self.write(p.relative_to(self.path).as_posix(),SAMPLE+'\nNewgenerationmarker.\n')

    def env(self):
        env=os.environ.copy()
        env.update({k:str(self.path/'tmp') for k in ['TMPDIR','TMP','TEMP','SQLITE_TMPDIR']})
        env['PYTHONDONTWRITEBYTECODE']='1'
        env['PYTHONPATH']=str(WORKSPACE/'implementation')+os.pathsep+str(WORKSPACE/'tests')
        return env

    def child(self,code,*args):
        p=subprocess.Popen([sys.executable,'-B','-c',code,str(self.path),*args],cwd=self.path/'tmp',
                           env=self.env(),stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
        self.children.append(p)
        return p

    def wait_ready(self,p):
        # Child writes a single handshake before waiting on its own bounded timer.
        import select
        ready,_,_=select.select([p.stdout],[],[],10)
        ar.require(bool(ready),'Child handshake timeout')
        line=p.stdout.readline().strip()
        ar.require(line=='READY','Child did not confirm readiness: '+line)

    def stop(self,p):
        ar.require(p in self.children,'Unowned process')
        if p.poll() is None:p.terminate()
        try: out,err=p.communicate(timeout=10)
        except subprocess.TimeoutExpired:
            p.kill();out,err=p.communicate(timeout=10)
        return {'returncode':p.returncode,'stdout':out,'stderr':err}

    def inventory(self):
        entries=[]
        def visit(d):
            for name in sorted(os.listdir(d)):
                p=d/name;s=os.lstat(p);rel=p.relative_to(self.path).as_posix()
                entry={'path':rel,'mode':stat.S_IFMT(s.st_mode),'bytes':s.st_size}
                if stat.S_ISLNK(s.st_mode):entry['target']=os.readlink(p)
                elif stat.S_ISREG(s.st_mode):entry['sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
                elif not stat.S_ISDIR(s.st_mode):raise ar.Refusal('Unexpected special entry')
                entries.append(entry)
                if stat.S_ISDIR(s.st_mode):visit(p)
        visit(self.path)
        return entries

    def cleanup(self,inject=False):
        ar.require(all(p.poll() is not None for p in self.children),'Active harness child at cleanup')
        ar.require(json.loads(ar.read_bytes(self.path/'RUN_OWNER.json')[0])['token']==self.token,
                   'Uncertain cleanup ownership')
        entries=self.inventory()
        owned_directories={'sources','catalog','candidate','recovery','boundary_fixtures','tmp'}
        for rel in self.owned:
            owned_directories.update(str(p) for p in Path(rel).parents if str(p)!='.')
        for entry in entries:
            rel=entry['path'];mode=entry['mode']
            if mode==stat.S_IFDIR:
                ar.require(rel in owned_directories, 'Unexpected cleanup directory: '+rel)
                continue
            base=rel
            for suffix in ar.SIDECARS:
                if base.endswith(suffix):base=base[:-len(suffix)]
            allowed=(base in self.owned or
                     bool(re.fullmatch(r'tmp/(?:state-[0-9a-f]{32}\.json|(?:validation|restore)-[0-9a-f]{32}\.sqlite)(?:-wal|-shm|-journal)?',rel)))
            ar.require(allowed,'Unexpected cleanup entry: '+rel)
            if mode==stat.S_IFLNK:
                ar.require(rel.startswith('boundary_fixtures/'),'Link outside boundary fixture area')
                target=os.readlink(self.path/rel)
                ar.lexical(target,self.path)
            elif mode==stat.S_IFREG and os.lstat(self.path/rel).st_nlink!=1:
                ar.require(rel.startswith('boundary_fixtures/') or
                           any(e.get('path','').startswith('boundary_fixtures/') and e['mode']==stat.S_IFREG
                               and os.lstat(self.path/e['path']).st_ino==os.lstat(self.path/rel).st_ino for e in entries),
                           'Unknown hard-link ownership')
        # Record diagnostic identities before any deletion. Never descend a link.
        EVENTS.append({'kind':'cleanup_inventory','run':self.name,'entries':entries})
        persist()
        if inject:raise PermissionError('Injected cleanup permission failure before unlink')
        for entry in sorted(entries,key=lambda e:len(Path(e['path']).parts),reverse=True):
            p=self.path/entry['path']
            if entry['mode']==stat.S_IFDIR:p.rmdir()
            else:p.unlink()
        self.path.rmdir();self.cleaned=True
        EVENTS.append({'kind':'cleanup','run':self.name,'status':'removed'})


def persist(results=None):
    target=WORKSPACE/'evidence/test_results.json'
    payload={'scope':'P-03 synthetic only','history':HISTORY,'events':EVENTS}
    if results is not None:payload['unittest']=results
    target.write_text(json.dumps(payload,indent=2)+'\n')


def event(name,fixture,**values):
    EVENTS.append({'scenario':name,'run':fixture.name,**values})
    persist()


class Case(unittest.TestCase):
    def fixture(self,**kwargs):return Fixture(self._testMethodName,**kwargs)
    def assert_old(self,f):self.assertEqual(ar.digest(f.run.database.read_bytes()),f.old)


def execute_suite():
    stream=io.StringIO()
    suite=unittest.defaultTestLoader.discover(str(WORKSPACE/'tests'),pattern='test_*.py')
    result=unittest.TextTestRunner(stream=stream,verbosity=2).run(suite)
    output={'tests_run':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),
            'skipped':len(result.skipped),'successful':result.wasSuccessful(),'raw_output':stream.getvalue()}
    persist(output)
    cleanup_errors=[]
    for f in FIXTURES:
        if not f.cleaned:
            try:
                for child in f.children:
                    if child.poll() is None:f.stop(child)
                f.cleanup()
            except Exception as exc:cleanup_errors.append({'run':str(f.path),'error':str(exc)})
    output['cleanup_errors']=cleanup_errors
    output['retained_runs']=[str(f.path) for f in FIXTURES if not f.cleaned]
    persist(output)
    print(stream.getvalue())
    print(json.dumps({k:v for k,v in output.items() if k!='raw_output'},indent=2))
    return 0 if result.wasSuccessful() and not cleanup_errors else 1

if __name__=='__main__':
    # Keep one module identity for shared test evidence and fixture ownership.
    sys.modules['fixture_factory']=sys.modules[__name__]
    raise SystemExit(execute_suite())
