"""P-03 experiment: synthetic-only rebuild, publication, and bounded recovery.

The lock coordinates cooperating processes only. The caller must independently
establish a maintenance window; no claim is made about arbitrary external clients.
"""
from __future__ import annotations
import argparse
from contextlib import contextmanager
from dataclasses import asdict
import errno
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import stat
import sys
import uuid

import build_gc_text_index as builder

WORKSPACE = Path('/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC INDEX SCHEMA 6 AND ATOMIC REBUILD')
RUNS = WORKSPACE / 'runtime/runs'
SCHEMA = WORKSPACE / 'implementation/gc_schema.sql'
QUERIES = WORKSPACE / 'implementation/gc_queries.sql'
SIDECARS = ('-wal', '-shm', '-journal')
PHASES = {'building','validated','preserved','publishing','published','verified','recovering','recovered'}

class Refusal(RuntimeError):
    pass


def require(condition, reason):
    if not condition:
        raise Refusal(reason)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def lexical(path, root):
    """Reject escapes before any filesystem access, including dot components."""
    raw = os.fspath(path)
    require(os.path.isabs(raw), 'Absolute explicit path required')
    require(not any(x in ('.','..') for x in raw.split('/')), 'Dot path component refused')
    p = Path(raw)
    require(p == root or root in p.parents, 'Path outside authorized root')
    return p


def inspect(path, *, missing=False, directory=False):
    """Check every component without resolving a symbolic link."""
    p = lexical(path, WORKSPACE)
    chain = list(p.parents)[::-1] + [p]
    for part in chain:
        if part == Path('/'):
            continue
        matches = [n for n in os.listdir(part.parent) if n.casefold() == part.name.casefold()]
        if not matches and missing and part == p:
            return None
        require(matches == [part.name], f'Missing or case-colliding path: {part}')
        s = os.lstat(part)
        require(not stat.S_ISLNK(s.st_mode), f'Symbolic link refused: {part}')
        if part != p or directory:
            require(stat.S_ISDIR(s.st_mode), f'Ordinary directory required: {part}')
        else:
            require(stat.S_ISREG(s.st_mode) and s.st_nlink == 1,
                    f'Regular single-link file required: {part}')
    return os.lstat(p)


def read_bytes(path):
    s = inspect(path)
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
    try:
        actual = os.fstat(fd)
        require((s.st_dev,s.st_ino) == (actual.st_dev,actual.st_ino) and actual.st_nlink == 1,
                'File identity changed while opening')
        with os.fdopen(fd, 'rb', closefd=False) as f:
            data = f.read()
        after = os.fstat(fd)
        require((actual.st_size,actual.st_mtime_ns,actual.st_ctime_ns) ==
                (after.st_size,after.st_mtime_ns,after.st_ctime_ns), 'File changed while reading')
        return data, after
    finally:
        os.close(fd)


def create_file(path, data):
    require(inspect(path, missing=True) is None, f'Collision: {path}')
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    try:
        with os.fdopen(fd, 'wb', closefd=False) as f:
            f.write(data)
            f.flush()
        os.fsync(fd)
    finally:
        os.close(fd)


def synchronize(path, *, directory=False):
    inspect(path, directory=directory)
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


class SnapshotPath:
    """Immutable bytes/stat passed to unchanged extraction code; no path reopen."""
    def __init__(self, path, data, info):
        self.path, self.data, self.info = path, data, info
    def read_bytes(self): return self.data
    def stat(self): return self.info
    def resolve(self): return self.path
    def relative_to(self, root): return self.path.relative_to(root)
    @property
    def name(self): return self.path.name
    @property
    def suffix(self): return self.path.suffix


def snapshot(root):
    inspect(root, directory=True)
    inventory, selected = {}, []
    def visit(directory):
        names = os.listdir(directory)
        require(len({n.casefold() for n in names}) == len(names), 'Case-only source collision')
        for name in sorted(names):
            p = directory / name
            s = os.lstat(p)
            require(not stat.S_ISLNK(s.st_mode), f'Symbolic source refused: {p}')
            if stat.S_ISDIR(s.st_mode):
                inspect(p, directory=True)
                visit(p)
            else:
                data, info = read_bytes(p)
                relative = p.relative_to(root)
                inventory[relative.as_posix()] = {'sha256':digest(data),'bytes':len(data),
                    'mtime_ns':info.st_mtime_ns,'inode':info.st_ino,'device':info.st_dev}
                # Same selection policy as the unchanged iterator: lowercase suffix,
                # no hidden component, and exclusion of the root GC INDEX subtree.
                if (p.suffix in ('.md','.txt') and relative.parts[0] != 'GC INDEX'
                        and not any(x.startswith('.') for x in relative.parts)):
                    selected.append(SnapshotPath(p,data,info))
    visit(root)
    selected.sort(key=lambda p: str(p.path))
    return inventory, selected


class Run:
    def __init__(self, run, sources, database):
        self.path = lexical(run, RUNS)
        require(self.path.parent == RUNS and re.fullmatch(r'[A-Za-z0-9_-]+',self.path.name),
                'Unique direct run directory required')
        # Check lexical destinations before reading even the owner marker.
        self.sources = lexical(sources, self.path)
        self.database = lexical(database, self.path)
        require(self.sources == self.path/'sources', 'Exact synthetic sources path required')
        require(self.database == self.path/'catalog/gc_text_files.sqlite', 'Exact synthetic database required')
        inspect(self.path, directory=True)
        for name in ['sources','catalog','candidate','recovery','boundary_fixtures','tmp']:
            info = inspect(self.path/name, directory=True)
            require(info.st_dev == os.lstat(self.path).st_dev, 'Run directories must share one filesystem')
        self.owner = json.loads(read_bytes(self.path/'RUN_OWNER.json')[0])
        require(self.owner.get('profile') == 'P03_SYNTHETIC' and self.owner.get('run_id') == self.path.name
                and self.owner.get('run_path') == str(self.path)
                and str(uuid.UUID(self.owner.get('token',''))) == self.owner['token'], 'Invalid run owner')
        self.candidate = self.path/'candidate/candidate.sqlite'
        self.previous = self.path/'recovery/previous.sqlite'
        self.state_path = self.path/'catalog/recovery_state.json'
        self.lock_path = self.path/'catalog/rebuild.lock'
        self.check_layout()
        # Environment is set before any synthetic SQLite connection or subprocess.
        for key in ['TMPDIR','TMP','TEMP','SQLITE_TMPDIR']:
            os.environ[key] = str(self.path/'tmp')
        os.environ['PYTHONDONTWRITEBYTECODE'] = '1'

    def check_layout(self):
        require(set(os.listdir(self.path)) == {'RUN_OWNER.json','sources','catalog','candidate',
                'recovery','boundary_fixtures','tmp'}, 'Unexpected run root entries')
        for directory, allowed in [('catalog',{'gc_text_files.sqlite','rebuild.lock','recovery_state.json'}),
                                   ('candidate',{'candidate.sqlite'}),('recovery',{'previous.sqlite'})]:
            permitted = allowed | {n+s for n in allowed if n.endswith('.sqlite') for s in SIDECARS}
            require(set(os.listdir(self.path/directory)) <= permitted, 'Unexpected controlled directory entries')
            for name in os.listdir(self.path/directory): inspect(self.path/directory/name)

    def hook(self, callback, stage):
        if callback:
            callback(stage,self)

    @contextmanager
    def coordination(self, maintenance, *, consumer=False):
        require(maintenance or consumer, 'Maintenance coordination assertion required')
        s = inspect(self.lock_path, missing=True)
        if s is None:
            try:
                create_file(self.lock_path, (self.owner['token']+'\n').encode())
            except FileExistsError:
                pass
        fd = os.open(self.lock_path, os.O_RDONLY | os.O_NOFOLLOW)
        try:
            require(os.read(fd,4096).decode() == self.owner['token']+'\n', 'Unknown lock ownership')
            mode = fcntl.LOCK_SH if consumer else fcntl.LOCK_EX
            try:
                fcntl.flock(fd, mode | fcntl.LOCK_NB)
            except BlockingIOError as e:
                raise Refusal('Competing rebuild or active cooperating consumer') from e
            s = inspect(self.lock_path)
            require((s.st_dev,s.st_ino) == (os.fstat(fd).st_dev,os.fstat(fd).st_ino), 'Lock identity changed')
            yield
        finally:
            os.close(fd)  # Never unlink the stable coordination inode here.

    def standalone(self, path):
        path = lexical(path, self.path)
        require(path in {self.database,self.candidate,self.previous} or
                (path.parent==self.path/'tmp' and re.fullmatch(r'(?:validation|restore)-[0-9a-f]{32}\.sqlite',path.name)),
                'Unapproved synthetic database location')
        data, _ = read_bytes(path)
        for suffix in SIDECARS:
            require(not os.path.lexists(str(path)+suffix), f'SQLite sidecar refused: {path}{suffix}')
        require(len(data)>=100 and data[:16]==b'SQLite format 3\x00', 'Invalid SQLite header')
        require(data[18:20] == b'\x01\x01', 'WAL or unsupported SQLite format refused')
        return digest(data)

    def connect(self, path, *, writable=False):
        self.standalone(path)
        connection = sqlite3.connect(path.as_uri()+('?mode=rw' if writable else '?mode=ro&immutable=1'),
                                     uri=True, timeout=0)
        connection.execute('PRAGMA temp_store=MEMORY')
        if not writable: connection.execute('PRAGMA query_only=ON')
        return connection

    def validate(self, path, *, expected_records=None, build_id=None, fts=False):
        before = self.standalone(path)
        conn = self.connect(path, writable=fts)
        try:
            require(conn.execute('PRAGMA integrity_check').fetchall()==[('ok',)], 'Integrity check failed')
            require(conn.execute('PRAGMA foreign_key_check').fetchall()==[], 'Foreign key check failed')
            require(conn.execute('PRAGMA user_version').fetchone()==(5,), 'Schema user_version mismatch')
            meta = dict(conn.execute('SELECT key,value FROM index_metadata'))
            require(meta.get('schema_version')=='5' and meta.get('extraction_rules_version')=='2026-08-03.1',
                    'Schema or extraction version mismatch')
            require(meta.get('database_name')=='gc_text_files.sqlite', 'Published filename metadata mismatch')
            require(meta.get('text_root')==str(self.sources) and meta.get('schema_file')==str(SCHEMA),
                    'Build path metadata mismatch')
            if build_id is not None:
                require(meta.get('rebuild_build_id')==build_id,'Build identity mismatch')
            actual = {n:sql for n,sql in conn.execute('SELECT name,sql FROM sqlite_master WHERE sql IS NOT NULL')}
            schema = read_bytes(SCHEMA)[0].decode()
            for statement in schema.split(';'):
                statement = statement.strip()
                m = re.match(r'CREATE (?:VIRTUAL TABLE|TABLE|INDEX) (\w+)', statement)
                if m:
                    normalize = lambda s: re.sub(r'\s+',' ',s).strip()
                    require(m[1] in actual and normalize(actual[m[1]])==normalize(statement),
                            'Schema structure mismatch: '+m[1])
            expected_names = set(re.findall(r'CREATE (?:VIRTUAL TABLE|TABLE|INDEX) (\w+)',schema))
            expected_names |= {'sessions_fts_data','sessions_fts_idx','sessions_fts_docsize','sessions_fts_config'}
            # PRAGMA optimize in the preserved builder may add these SQLite-owned
            # statistics tables; verify their exact known structures if present.
            statistics = {'sqlite_stat1':'CREATE TABLE sqlite_stat1(tbl,idx,stat)',
                          'sqlite_stat4':'CREATE TABLE sqlite_stat4(tbl,idx,neq,nlt,ndlt,sample)'}
            for name, sql in statistics.items():
                if name in actual:
                    require(actual[name]==sql, 'Unexpected optimizer statistics structure')
                    expected_names.add(name)
            require(set(actual)==expected_names, 'Unexpected or missing SQLite structures')
            conn.row_factory = sqlite3.Row
            rows=[dict(r) for r in conn.execute('SELECT * FROM sessions ORDER BY relative_path')]
            require(meta.get('session_file_count')==str(len(rows)), 'Catalog count metadata mismatch')
            for row in rows:
                rel = row['relative_path']
                require(not Path(rel).is_absolute() and all(x not in ('','.','..') for x in rel.split('/')),
                        'Invalid stored relative path')
                require(row['absolute_path']==str(self.sources/rel) and row['filename']==Path(rel).name,
                        'Stored source path mismatch')
                require(row['indexed_at']==meta.get('indexed_at'), 'Row build timestamp mismatch')
            if expected_records is not None:
                observed=[{k:v for k,v in r.items() if k!='id'} for r in rows]
                expected=sorted([asdict(r) for r in expected_records],key=lambda r:r['relative_path'])
                require(observed==expected,'Complete source/record correspondence failed')
            # Execute every saved SELECT with a query-only connection setting.
            conn.execute('PRAGMA query_only=ON')
            query_count=0
            for sql in read_bytes(QUERIES)[0].decode().split(';'):
                if re.sub(r'--[^\n]*','',sql).strip():
                    conn.execute(sql).fetchall(); query_count+=1
            conn.execute('PRAGMA query_only=OFF' if fts else 'PRAGMA query_only=ON')
            if fts:
                # rank=1 checks external-content agreement, not merely FTS internals.
                conn.execute("INSERT INTO sessions_fts(sessions_fts,rank) VALUES ('integrity-check',1)")
                conn.rollback()
            result={'sha256':before,'build_id':meta.get('rebuild_build_id'), 'rows':len(rows),
                    'saved_queries':query_count,'integrity':'ok','fts_external_content':fts}
        finally:
            conn.close()
        require(self.standalone(path)==before, 'Validation changed database bytes')
        return result

    def validate_copy(self, path):
        """Run FTS's write-command validation on an isolated copy, never the old catalog."""
        original=self.standalone(path)
        p=self.path/'tmp'/('validation-'+uuid.uuid4().hex+'.sqlite')
        create_file(p,read_bytes(path)[0])
        try:
            result=self.validate(p,fts=True)
            require(self.standalone(path)==original and result['sha256']==original, 'Validation-copy disagreement')
            return result
        finally:
            # This exact, locally created file is removed only if no sidecars remain.
            if os.path.lexists(p):
                self.standalone(p)
                p.unlink()

    def state(self, value):
        p=self.path/'tmp'/('state-'+uuid.uuid4().hex+'.json')
        create_file(p,(json.dumps(value,sort_keys=True,indent=2)+'\n').encode())
        inspect(self.state_path,missing=True)
        os.replace(p,self.state_path)
        synchronize(self.state_path.parent,directory=True)

    def read_state(self):
        state=json.loads(read_bytes(self.state_path)[0])
        require(state.get('owner')==self.owner['token'] and state.get('phase') in PHASES,
                'Unknown recovery state')
        for k in ['old_sha256','candidate_sha256']:
            require(state.get(k) is None or re.fullmatch(r'[0-9a-f]{64}',state[k]), 'Invalid generation identity')
        return state

    def rebuild(self, *, maintenance=False, callback=None):
        with self.coordination(maintenance):
            self.check_layout()
            for p in [self.candidate,self.previous,self.state_path]:
                require(inspect(p,missing=True) is None, 'Attempt collision; use a unique run or recover')
            for p in [self.candidate,self.previous]:
                for suffix in SIDECARS:
                    require(not os.path.lexists(str(p)+suffix), 'Orphan candidate/recovery sidecar refused')
            old = self.validate_copy(self.database)  # Missing/invalid initial catalog is a refusal.
            self.hook(callback,'initial_validated')
            inventory, sources = snapshot(self.sources)
            state={'owner':self.owner['token'],'build_id':str(uuid.uuid4()),'phase':'building',
                   'old_sha256':old['sha256'],'candidate_sha256':None,'source_inventory':inventory}
            self.state(state)
            self.hook(callback,'building')
            indexed_at=builder.utc_now()
            records=[]
            for p in sources:
                self.hook(callback,'source_read')
                records.append(builder.build_record(p,self.sources,indexed_at))
            require(snapshot(self.sources)[0]==inventory,'Sources changed during extraction')
            self.hook(callback,'constructing')
            create_file(self.candidate,b'')
            conn=sqlite3.connect(self.candidate,timeout=0)
            try:
                conn.execute('PRAGMA temp_store=MEMORY')
                conn.execute('PRAGMA synchronous=FULL')
                conn.executescript(read_bytes(SCHEMA)[0].decode())
                builder.write_metadata(conn,self.sources,self.database,SCHEMA,indexed_at,len(records))
                conn.execute('INSERT INTO index_metadata VALUES (?,?)',('rebuild_build_id',state['build_id']))
                builder.insert_records(conn,records)
                self.hook(callback,'before_commit')
                conn.execute('PRAGMA optimize')
                conn.commit()
            finally:
                conn.close()
            self.hook(callback,'constructed')
            result=self.validate(self.candidate,expected_records=records,build_id=state['build_id'],fts=True)
            state.update(phase='validated',candidate_sha256=result['sha256'])
            self.state(state)
            self.hook(callback,'validated')
            self.hook(callback,'candidate_sync')
            synchronize(self.candidate)
            synchronize(self.candidate.parent,directory=True)
            require(snapshot(self.sources)[0]==inventory,'Sources changed before preservation')
            require(self.standalone(self.database)==old['sha256'],'Initial catalog generation changed')
            self.hook(callback,'preserving')
            create_file(self.previous,read_bytes(self.database)[0])
            recovered=self.validate_copy(self.previous)
            require(recovered['sha256']==old['sha256'],'Recovery generation mismatch')
            synchronize(self.previous.parent,directory=True)
            state['phase']='preserved'; self.state(state)
            self.hook(callback,'preserved')
            require(snapshot(self.sources)[0]==inventory,'Sources changed before publication')
            require(self.standalone(self.database)==old['sha256'],'Unknown/newer catalog before publication')
            require(self.standalone(self.candidate)==state['candidate_sha256'],'Candidate changed after validation')
            state['phase']='publishing'; self.state(state)
            self.hook(callback,'before_replace')
            require(self.standalone(self.database)==old['sha256'],'Unknown/newer catalog at replacement')
            require(self.standalone(self.candidate)==state['candidate_sha256'],'Candidate changed at replacement')
            require(snapshot(self.sources)[0]==inventory,'Sources changed at replacement')
            os.replace(self.candidate,self.database)
            self.hook(callback,'after_replace')
            synchronize(self.database.parent,directory=True)
            synchronize(self.candidate.parent,directory=True)
            state['phase']='published'; self.state(state)
            self.hook(callback,'post_verification')
            published=self.validate_copy(self.database)
            require(published['sha256']==state['candidate_sha256'],'Postpublication identity failed')
            self.validate(self.database,expected_records=records,build_id=state['build_id'])
            require(snapshot(self.sources)[0]==inventory,'Sources changed during publication verification')
            state['phase']='verified'; self.state(state)
            self.hook(callback,'verified')
            return {'status':'SUCCESS','phase':state['phase'],'candidate':result,
                    'published':published,'previous':old,'source_inventory':inventory}

    def recover(self, *, maintenance=False, callback=None):
        with self.coordination(maintenance):
            self.check_layout()
            state=self.read_state()
            current=self.standalone(self.database)
            require(current in {state['old_sha256'],state['candidate_sha256']},
                    'Unknown or newer generation; recovery refuses overwrite')
            if current==state['old_sha256']:
                self.validate_copy(self.database)
                return {'status':'RECOVERY_NOT_NEEDED','phase':state['phase'],'sha256':current}
            require(state['phase'] in {'publishing','published','verified','recovering','recovered'},
                    'State does not identify a published candidate')
            old=self.validate_copy(self.previous)
            require(old['sha256']==state['old_sha256'],'Recovery copy identity mismatch')
            self.hook(callback,'recovery_validated')
            state['phase']='recovering'; self.state(state)
            staged=self.path/'tmp'/('restore-'+uuid.uuid4().hex+'.sqlite')
            create_file(staged,read_bytes(self.previous)[0])
            require(self.validate_copy(staged)['sha256']==state['old_sha256'],'Staged recovery invalid')
            self.hook(callback,'recovery_sync')
            synchronize(staged)
            require(self.standalone(self.database)==state['candidate_sha256'],'Newer generation during recovery')
            self.hook(callback,'recovery_replace')
            require(self.standalone(self.database)==state['candidate_sha256'],'Newer generation at recovery replacement')
            require(self.standalone(staged)==state['old_sha256'],'Staged recovery changed at replacement')
            os.replace(staged,self.database)
            self.hook(callback,'recovery_replaced')
            synchronize(self.database.parent,directory=True)
            synchronize(staged.parent,directory=True)
            require(self.validate_copy(self.database)['sha256']==state['old_sha256'],'Recovery verification failed')
            state['phase']='recovered'; self.state(state)
            self.hook(callback,'recovered')
            return {'status':'RECOVERED','phase':'recovered','sha256':state['old_sha256']}


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=['rebuild','verify','recover'])
    parser.add_argument('--run',required=True)
    parser.add_argument('--text-root',required=True)
    parser.add_argument('--db',required=True)
    parser.add_argument('--maintenance-window',action='store_true')
    args=parser.parse_args(argv)
    try:
        run=Run(args.run,args.text_root,args.db)
        if args.action=='rebuild': result=run.rebuild(maintenance=args.maintenance_window)
        elif args.action=='recover': result=run.recover(maintenance=args.maintenance_window)
        else:
            with run.coordination(args.maintenance_window):
                state=run.read_state()
                result=run.validate_copy(run.database)
                require(state['phase']=='verified' and result['sha256']==state['candidate_sha256'],
                        'Unverified or unknown published generation')
                require(snapshot(run.sources)[0]==state['source_inventory'],'Sources changed since publication')
                result['status']='VERIFIED'
        print(json.dumps(result,sort_keys=True))
        return 0
    except KeyboardInterrupt:
        print(json.dumps({'status':'INTERRUPTED','recovery':'Inspect recorded state under maintenance coordination'}))
        return 130
    except Exception as exc:
        print(json.dumps({'status':'REFUSED' if isinstance(exc,Refusal) else 'FAILED',
                          'error':str(exc),'type':type(exc).__name__,
                          'recovery':'No automatic repair; inspect state and use explicit recover if eligible'}))
        return 2

if __name__=='__main__':
    raise SystemExit(main())
