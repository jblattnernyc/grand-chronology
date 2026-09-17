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
import time
import threading
import ctypes

import build_gc_text_index as builder

WORKSPACE = Path('/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC P-03 ATOMIC REBUILD ADAPTATION')
RUNS = WORKSPACE / 'runtime/runs'
SCHEMA = WORKSPACE / 'implementation/gc_schema.sql'
QUERIES = WORKSPACE / 'implementation/gc_queries.sql'
SIDECARS = ('-wal', '-shm', '-journal')
OBSERVE=None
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
        require(not unavailable(s), f'Unavailable input: {part}')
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
        if (s.st_dev,s.st_ino)!=(actual.st_dev,actual.st_ino) or actual.st_nlink!=1:
            source_diagnostic(path,'open_identity_refusal',identity(s),identity(actual),nlink=actual.st_nlink)
            raise Refusal('File identity changed while opening: '+str(path))
        with os.fdopen(fd, 'rb', closefd=False) as f:
            data = f.read()
        after = os.fstat(fd)
        if (actual.st_size,actual.st_mtime_ns,actual.st_ctime_ns)!=(after.st_size,after.st_mtime_ns,after.st_ctime_ns):
            source_diagnostic(path,'read_identity_refusal',identity(actual),identity(after),digest(data))
            raise Refusal('File changed while reading: '+str(path))
        return data, after
    finally:
        os.close(fd)


EVIDENCE_FORMAT='P03_DIAGNOSTIC_FRAME_V2'
_EVIDENCE_CACHE={}
MAX_FRAME_BYTES=2*1024*1024
MAX_NEW_EVIDENCE_BYTES=16*1024*1024
_NEW_EVIDENCE_BYTES=0

def evidence_frame(value):
    payload=json.dumps(value,sort_keys=True,separators=(',',':'))
    result=(json.dumps({'format':EVIDENCE_FORMAT,'sha256':digest(payload.encode()),'payload':value},separators=(',',':'))+'\n').encode()
    require(len(result)<=MAX_FRAME_BYTES,'Synthetic evidence frame budget exceeded')
    return result

def _signature(info):return (info.st_dev,info.st_ino,info.st_size,info.st_mtime_ns,info.st_ctime_ns)

def _frame_value(record):
    require(isinstance(record,dict) and set(record)=={'format','sha256','payload'} and record['format'] in {'P03_DIAGNOSTIC_FRAME_V1',EVIDENCE_FORMAT},'Unknown evidence record')
    payload=json.dumps(record['payload'],sort_keys=True,separators=(',',':'))
    require(digest(payload.encode())==record['sha256'],'Evidence frame checksum mismatch')
    return record['payload']

def _recognizable_fragment(raw):
    prefix=b'{"format":"P03_DIAGNOSTIC_FRAME_V'
    return bool(raw) and (prefix.startswith(raw) or raw.startswith(prefix))

def _parse_evidence(stream):
    # Streaming parser: legacy baseline plus individually bounded frames.
    baseline=bytearray();latest=None;pending=None;pending_complete=False
    for line in stream:
        require(len(line)<=MAX_FRAME_BYTES,'Oversized evidence line')
        if latest is None:
            baseline.extend(line);require(len(baseline)<=MAX_FRAME_BYTES,'Oversized legacy evidence baseline')
            if baseline.startswith(b'{\n') and not line.startswith(b'}'):continue
            try: latest=json.loads(baseline)
            except (json.JSONDecodeError,UnicodeDecodeError):continue
            baseline.clear();continue
        if not line.strip():continue
        if pending is not None:
            try: marker=json.loads(line)
            except (json.JSONDecodeError,UnicodeDecodeError) as exc:raise Refusal('Malformed data following interrupted frame') from exc
            require(marker=={'format':'P03_DIAGNOSTIC_TAIL_DISPOSITION_V2','bytes':len(pending),'sha256':digest(pending)},'Unexplained malformed evidence record')
            pending=None;pending_complete=False;continue
        raw=line.rstrip(b'\n')
        if not line.endswith(b'\n'):
            require(_recognizable_fragment(raw),'Unrecognized incomplete evidence tail')
            pending=raw;continue
        try:record=json.loads(line)
        except (json.JSONDecodeError,UnicodeDecodeError) as exc:
            require(_recognizable_fragment(raw),'Malformed complete evidence line')
            pending=raw;pending_complete=True;continue
        latest=_frame_value(record)
    require(latest is not None and not baseline,'No valid legacy evidence baseline')
    require(not pending_complete,'Malformed complete frame without disposition')
    return latest,pending

def _read_evidence_state(path):
    info=inspect(path);key=str(path);sig=_signature(info)
    cached=_EVIDENCE_CACHE.get(key)
    if cached and cached[0]==sig:return cached[1],cached[2]
    fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW)
    try:
        fcntl.flock(fd,fcntl.LOCK_SH|fcntl.LOCK_NB)
        require(_signature(os.fstat(fd))==sig,'Changed evidence before read')
        with os.fdopen(fd,'rb',closefd=False) as stream:value,pending=_parse_evidence(stream)
        require(_signature(os.fstat(fd))==sig and _signature(os.stat(path,follow_symlinks=False))==sig,'Changed evidence during read')
    finally:os.close(fd)
    _EVIDENCE_CACHE[key]=(sig,value,pending)
    return value,pending

def read_evidence(path):
    value,_=_read_evidence_state(path)
    return json.loads(json.dumps(value))

def append_evidence(path,value):
    global _NEW_EVIDENCE_BYTES
    _,tail=_read_evidence_state(path)
    before=_signature(inspect(path));fd=os.open(path,os.O_RDWR|os.O_APPEND|os.O_NOFOLLOW)
    try:
        fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
        require(_signature(os.fstat(fd))==before,'Changed evidence before append')
        data=b'\n'
        if tail is not None:
            data+=(json.dumps({'format':'P03_DIAGNOSTIC_TAIL_DISPOSITION_V2','bytes':len(tail),'sha256':digest(tail)},separators=(',',':'))+'\n').encode()
        data+=evidence_frame(value)
        require(_NEW_EVIDENCE_BYTES+len(data)<=MAX_NEW_EVIDENCE_BYTES,'Synthetic diagnostic evidence growth budget exceeded')
        _NEW_EVIDENCE_BYTES+=len(data);remaining=memoryview(data)
        while remaining:
            count=os.write(fd,remaining);require(count>0,'Evidence write made no progress');remaining=remaining[count:]
        os.fsync(fd)
        os.lseek(fd,before[2],os.SEEK_SET)
        observed=bytearray()
        while len(observed)<len(data):
            part=os.read(fd,len(data)-len(observed));require(bool(part),'Incomplete evidence readback');observed.extend(part)
        require(observed==data,'Evidence append readback mismatch')
        after=_signature(os.fstat(fd));require(after[2]==before[2]+len(data) and _signature(os.stat(path,follow_symlinks=False))==after,'Evidence changed during append')
        _EVIDENCE_CACHE[str(path)]=(after,json.loads(json.dumps(value)),None)
    finally:os.close(fd)

CAPTURE_HISTORY={}

# Bounded diagnostic instrumentation. These are observations, not an OS-wide audit.
DIAGNOSTIC_COUNTS={}
DIAGNOSTIC_BYTES={}
DIAGNOSTIC_PHASE={}
DIAGNOSTIC_LOCK=threading.RLock()
DIAGNOSTIC_LIMIT=8*1024*1024
DIAGNOSTIC_MAX_RECORDS=2048
INTENT_SEQUENCE=0

def diagnostic_root(path):
    roots=[Path(r) for r in AUTHORIZED if str(path)==r or str(path).startswith(r+'/')]
    require(len(roots)==1,'Diagnostic path must belong to this process registered run')
    return roots[0]

def diagnostic_clock(root):
    return {'wall_time_ns':time.time_ns(),'monotonic_ns':time.monotonic_ns(),
            'pid':os.getpid(),'thread_id':threading.get_ident(),
            'phase':DIAGNOSTIC_PHASE.get(str(root),'fixture_or_bootstrap')}

def diagnostic_emit(root,kind,**details):
    root=diagnostic_root(root)
    with DIAGNOSTIC_LOCK:
        key=(str(root),os.getpid())
        sequence=DIAGNOSTIC_COUNTS.get(key,0)+1
        payload={'format':'P03_SOURCE_DIAGNOSTIC_V1','run':str(root),
                 'token':AUTHORIZED[str(root)],'sequence':sequence,
                 **diagnostic_clock(root),'kind':kind,**details}
        raw=evidence_frame(payload)
        require(sequence<=DIAGNOSTIC_MAX_RECORDS and DIAGNOSTIC_BYTES.get(key,0)+len(raw)<=DIAGNOSTIC_LIMIT,
                'Diagnostic evidence budget exceeded')
        DIAGNOSTIC_COUNTS[key]=sequence
        DIAGNOSTIC_BYTES[key]=DIAGNOSTIC_BYTES.get(key,0)+len(raw)
        name=uuid.uuid4().hex
        staged=root/'tmp'/('diagnostic-'+name+'.json')
        target=root/'outputs'/('diagnostic-'+name+'.json')
        create_file(staged,raw)
        # Any interruption leaves an owned staging entry, never an accepted prefix.
        os.replace(staged,target)
        synchronize(target.parent,directory=True)
        synchronize(staged.parent,directory=True)
        require(read_bytes(target)[0]==raw,'Diagnostic readback mismatch')
        return target

def read_diagnostic(path):
    raw,_=read_bytes(path)
    require(raw.endswith(b'\n'),'Interrupted diagnostic record')
    try:record=json.loads(raw)
    except (ValueError,UnicodeError) as exc:raise Refusal('Malformed diagnostic record') from exc
    value=_frame_value(record)
    require(value.get('format')=='P03_SOURCE_DIAGNOSTIC_V1','Unknown diagnostic payload')
    return value

def diagnostic_xattrs(path):
    # Installed Darwin libc, read-only/no-follow APIs; no helper child or cache.
    require(sys.platform=='darwin','Diagnostic xattr implementation requires Darwin')
    lib=ctypes.CDLL(None,use_errno=True)
    listing=lib.listxattr;listing.argtypes=[ctypes.c_char_p,ctypes.c_void_p,ctypes.c_size_t,ctypes.c_int];listing.restype=ctypes.c_ssize_t
    getter=lib.getxattr;getter.argtypes=[ctypes.c_char_p,ctypes.c_char_p,ctypes.c_void_p,ctypes.c_size_t,ctypes.c_uint32,ctypes.c_int];getter.restype=ctypes.c_ssize_t
    raw=os.fsencode(path)
    n=listing(raw,None,0,1)
    if n<0:raise OSError(ctypes.get_errno(),'Diagnostic listxattr failed',str(path))
    require(n<=8192,'Diagnostic xattr-name budget exceeded')
    buf=ctypes.create_string_buffer(max(n,1));got=listing(raw,buf,n,1)
    require(got==n,'Extended attribute names changed during observation')
    names=[x for x in buf.raw[:n].split(b'\0') if x]
    require(len(names)<=32,'Diagnostic xattr-count budget exceeded')
    result={};total=0
    for name in sorted(names):
        size=getter(raw,name,None,0,0,1)
        if size<0:raise OSError(ctypes.get_errno(),'Diagnostic getxattr failed',str(path))
        total+=size;require(size<=16384 and total<=65536,'Diagnostic xattr-value budget exceeded')
        b=ctypes.create_string_buffer(max(size,1));got=getter(raw,name,b,size,0,1)
        require(got==size,'Extended attribute changed during observation')
        value=b.raw[:size]
        result[os.fsdecode(name)]={'bytes':size,'sha256':digest(value),'hex':value.hex()}
    return result

def diagnostic_source_state(path):
    info=inspect(path)
    data=None
    try:
        data,after=read_bytes(path)
        attrs=diagnostic_xattrs(path)
        end=inspect(path)
    except BaseException as exc:
        diagnostic_emit(diagnostic_root(path),'source_observation_failed',path=str(path),
                        expected_identity=identity(info),captured_sha256=None if data is None else digest(data),
                        exception_type=type(exc).__name__,exception=str(exc))
        raise
    return {'identity':identity(info),'read_identity':identity(after),'end_identity':identity(end),
            'sha256':digest(data),'mode':stat.S_IMODE(info.st_mode),'flags':info.st_flags,
            'uid':info.st_uid,'gid':info.st_gid,'nlink':info.st_nlink,'xattrs':attrs,
            'stable_identity':identity(info)==identity(after)==identity(end)}

@contextmanager
def diagnostic_operation(path,operation,**arguments):
    root=diagnostic_root(path)
    source=str(path).startswith(str(root/'sources')+'/')
    before=diagnostic_source_state(path) if source and os.path.lexists(path) else None
    operation_id=str(uuid.uuid4())
    diagnostic_emit(root,'operation_begin',operation_id=operation_id,operation=operation,
                    path=str(path),arguments=arguments,source_before=before)
    if before is not None:require(before['stable_identity'],'Source changed before instrumented operation')
    try:yield
    except BaseException as exc:
        diagnostic_emit(root,'operation_failed',operation_id=operation_id,operation=operation,
                        path=str(path),exception_type=type(exc).__name__,exception=str(exc))
        raise
    else:
        after=diagnostic_source_state(path) if source and os.path.lexists(path) else None
        diagnostic_emit(root,'operation_completed',operation_id=operation_id,operation=operation,
                        path=str(path),source_after=after)
        if after is not None:require(after['stable_identity'],'Source changed during instrumented operation')

def source_diagnostic(path,stage,expected,observed,checksum=None,**details):
    roots=[r for r in AUTHORIZED if str(path).startswith(r+'/sources/')]
    if not roots:return
    root=Path(roots[0]);previous=CAPTURE_HISTORY.get(str(path))
    names=('device','inode','size','mtime_ns','ctime_ns')
    record={'stage':stage,'source_path':str(path),'expected_identity':dict(zip(names,expected)),
            'observed_identity':dict(zip(names,observed)), 'captured_sha256':checksum,
            'previous_capture_sha256':previous,'expected_checksum_at_namespace_inventory':None,
            'checksum_note':'Namespace inventory reads metadata only. Previous checksum is from a prior capture, not an inferred checksum at inventory.',**details}
    create_file(root/'outputs'/('capture-'+uuid.uuid4().hex+'.json'),(json.dumps(record,indent=2)+'\n').encode())
    if checksum is not None:CAPTURE_HISTORY[str(path)]=checksum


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



def unavailable(info):
    return bool(getattr(info, "st_flags", 0) & stat.SF_DATALESS)

def identity(s):
    return [s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns]


def inventory(root):
    """Inventory names/metadata without opening ignored bytes or excluded subtrees."""
    inspect(root,directory=True)
    selected={}
    def visit(d):
        names=sorted(os.listdir(d))
        require(len({n.casefold() for n in names})==len(names),'Case-only source collision')
        for name in names:
            p=d/name
            # Exclude before traversal. Hidden content cannot become eligible without
            # a visible namespace change, which a subsequent inventory will detect.
            if name.startswith('.') or p==root/'GC INDEX': continue
            s=os.lstat(p)
            require(not stat.S_ISLNK(s.st_mode),'Symbolic source refused')
            require(not unavailable(s),'Unavailable source metadata')
            if stat.S_ISDIR(s.st_mode):
                inspect(p,directory=True);visit(p)
            elif p.suffix in ('.md','.txt'):
                inspect(p)
                selected[p.relative_to(root).as_posix()]=identity(s)
            else:
                require(stat.S_ISREG(s.st_mode),'Unsupported source entry')
    visit(root)
    return selected


def snapshot(root):
    names=inventory(root)
    records=[];captured={}
    for rel,expected in names.items():
        before=diagnostic_source_state(root/rel)
        data,info=read_bytes(root/rel)
        after=diagnostic_source_state(root/rel)
        diagnostic_emit(diagnostic_root(root),'source_capture',path=str(root/rel),
                        expected_identity=expected,source_before=before,source_after=after,
                        captured_identity=identity(info),captured_sha256=digest(data))
        require(before['stable_identity'] and after['stable_identity'] and
                before['identity']==identity(info)==after['identity'] and
                before['sha256']==digest(data)==after['sha256'] and
                before['mode']==after['mode'] and before['flags']==after['flags'] and
                before['xattrs']==after['xattrs'],'Source changed during diagnostic capture')
        source_diagnostic(root/rel,'namespace_to_capture',expected,identity(info),digest(data),identity_equal=identity(info)==expected)
        require(identity(info)==expected,'Source changed before capture: '+str(root/rel))
        captured[rel]={'identity':expected,'sha256':digest(data),'bytes':len(data)}
        records.append(SnapshotPath(root/rel,data,info))
    require(inventory(root)==names,'Source namespace changed during capture')
    return captured,records


def valid_uuid(value):
    try:return isinstance(value,str) and str(uuid.UUID(value))==value
    except (ValueError,TypeError,AttributeError):return False


# Continuation-only authorization and write-intent journal. Historical run
# namespaces cannot be selected by the CLI or harness. No production defaults.
AUTHORIZED = {}
_AUDITING = False

def register_run(path, token):
    path = lexical(path, RUNS)
    require(path.parent == RUNS and valid_uuid(path.name), 'Run authorization path')
    evidence = read_evidence(WORKSPACE/'evidence/test_results.json')
    record = evidence.get('runs', {}).get(path.name)
    require(record is not None and record['token'] == token and record['batch'] == os.environ.get('P03_BATCH'),
            'Run is not owned by this continuation')
    AUTHORIZED[str(path)] = token

def audit_intent(event, args):
    global _AUDITING,INTENT_SEQUENCE
    if _AUDITING or not AUTHORIZED: return
    paths=[]
    if event == 'open':
        path, mode, flags=args
        if isinstance(path, (str, bytes, os.PathLike)) and (flags & (os.O_CREAT|os.O_WRONLY|os.O_RDWR|os.O_TRUNC)):
            paths=[os.fsdecode(path)]
    elif event == 'os.mkdir':
        if isinstance(args[0], (str,bytes,os.PathLike)): paths=[os.fsdecode(args[0])]
    elif event in ('os.rename','os.link','os.symlink'):
        paths=[os.fsdecode(x) for x in args[:2]]
    elif event in ('os.chmod','os.chown','os.utime','os.chflags','os.setxattr','os.removexattr'):
        if isinstance(args[0],(str,bytes,os.PathLike)):paths=[os.fsdecode(args[0])]
    elif event == 'sqlite3.connect':
        raw=str(args[0])
        if raw.startswith('file:'): return # read-only validation; no creation
        paths=[raw]+[raw+x for x in SIDECARS]
    if not paths:return
    # All experimental mutations must select an explicitly registered new run.
    # Evidence is separately written through the harness; no runtime scan occurs.
    for raw in paths:
        path=os.path.abspath(raw)
        if path.startswith(str(WORKSPACE/'evidence')+'/'):continue
        roots=[r for r in AUTHORIZED if path==r or path.startswith(r+'/')]
        require(len(roots)==1, 'Unregistered write intent: '+path)
        root=roots[0]
        _AUDITING=True
        try:
            log=Path(root)/'outputs'/('ownership-'+str(os.getpid())+'.jsonl')
            # Bootstrapping creates outputs before any audited operation.
            fd=os.open(log,os.O_WRONLY|os.O_APPEND|os.O_CREAT|os.O_NOFOLLOW,0o600)
            try:
                INTENT_SEQUENCE+=1
                arguments=[repr(x)[:512] for x in args]
                payload=json.dumps({'pid':os.getpid(),'token':AUTHORIZED[root],'event':event,'path':path,
                                    'sequence':INTENT_SEQUENCE,**diagnostic_clock(root),
                                    'arguments':arguments,'record_type':'intent_only'})+'\n'
                require(os.fstat(fd).st_size+len(payload.encode())<=8*1024*1024,'Intent journal budget exceeded')
                pending=memoryview(payload.encode())
                while pending:
                    count=os.write(fd,pending);require(count>0,'Intent journal short write');pending=pending[count:]
                os.fsync(fd)
            finally:os.close(fd)
        finally:_AUDITING=False

sys.addaudithook(audit_intent)

class Run:
    def __init__(self,run,sources=None,database=None):
        self.path=lexical(run,RUNS)
        require(str(self.path) in AUTHORIZED, 'Run not registered for this continuation')
        require(self.path.parent==RUNS and valid_uuid(self.path.name),'Exact UUID run required')
        self.sources=lexical(sources if sources is not None else self.path/'sources',self.path)
        self.database=lexical(database if database is not None else self.path/'catalog/gc_text_files.sqlite',self.path)
        require(self.sources==self.path/'sources' and self.database==self.path/'catalog/gc_text_files.sqlite','Exact synthetic paths required')
        inspect(self.path,directory=True)
        for name in ['sources','catalog','rebuild-runtime','boundary_fixtures','tmp','outputs']:
            require(inspect(self.path/name,directory=True).st_dev==self.path.stat().st_dev,'Cross-device run')
        self.owner=json.loads(read_bytes(self.path/'RUN_OWNER.json')[0])
        require(self.owner=={'profile':'P03_SUCCESSOR_SYNTHETIC','run_id':self.path.name,'run_path':str(self.path),'token':self.owner.get('token')}
                and valid_uuid(self.owner['token']),'Malformed run ownership')
        self.runtime=self.path/'rebuild-runtime'
        self.owner_path=self.runtime/'CATALOG_OWNER.json'
        self.lock_path=self.runtime/'rebuild.lock'
        self.control_path=self.runtime/'control.json'
        self.attempt=None
        for key in ['TMPDIR','TMP','TEMP','SQLITE_TMPDIR','XDG_CACHE_HOME']:
            os.environ[key]=str(self.path/'tmp')
        os.environ['PYTHONDONTWRITEBYTECODE']='1'
        self.check_layout()

    def check_layout(self):
        require(set(os.listdir(self.path))=={'RUN_OWNER.json','sources','catalog','rebuild-runtime','boundary_fixtures','tmp','outputs'},'Unexpected run root')
        require(set(os.listdir(self.path/'catalog'))<={'gc_text_files.sqlite'},'Catalog sidecar or unknown entry')
        for p in (self.path/'catalog').iterdir():inspect(p)
        require(set(os.listdir(self.runtime))<={'CATALOG_OWNER.json','rebuild.lock','control.json','attempts','recovery'},'Unknown runtime entry')
        for p in self.runtime.iterdir():inspect(p,directory=p.name in {'attempts','recovery'})
        for d in ['attempts','recovery']:
            if not (self.runtime/d).exists():continue
            for p in (self.runtime/d).iterdir():
                if d=='recovery':
                    require(p.suffix=='.sqlite' and valid_uuid(p.stem),'Unknown recovery entry');inspect(p)
                else:
                    require(valid_uuid(p.name),'Unknown attempt directory');inspect(p,directory=True)
                    require(set(os.listdir(p))<={'ATTEMPT_OWNER.json','state.json','candidate.sqlite','tmp'},'Unknown attempt entry')
                    for q in p.iterdir():inspect(q,directory=q.name=='tmp')
                    marker=json.loads(read_bytes(p/'ATTEMPT_OWNER.json')[0])
                    require(marker=={'version':1,'catalog_id':self.catalog_owner()['catalog_id'],'attempt_id':p.name,'run_token':self.owner['token']},'Foreign attempt ownership')

    def catalog_owner(self):
        value=json.loads(read_bytes(self.owner_path)[0])
        require(set(value)=={'version','catalog_id','database','runtime','run_token','lock_identity'},'Malformed catalog ownership')
        require(value['version']==1 and valid_uuid(value['catalog_id']) and value['database']==str(self.database)
                and value['runtime']==str(self.runtime) and value['run_token']==self.owner['token'],'Foreign/unsupported catalog ownership')
        lock=inspect(self.lock_path)
        require(value['lock_identity']==[lock.st_dev,lock.st_ino] and read_bytes(self.lock_path)[0]==(value['catalog_id']+'\n').encode(),'Changed lock identity')
        return value

    @contextmanager
    def coordination(self,maintenance=False,*,consumer=False,bootstrap=False):
        require(maintenance or consumer,'Explicit maintenance assertion required')
        if bootstrap:
            require(set(os.listdir(self.runtime))==set(),'Ambiguous initial runtime; no inferred ownership')
            catalog_id=str(uuid.uuid4())
            create_file(self.lock_path,(catalog_id+'\n').encode())
        else:catalog_id=self.catalog_owner()['catalog_id']
        fd=os.open(self.lock_path,os.O_RDONLY|os.O_NOFOLLOW)
        try:
            try:fcntl.flock(fd,(fcntl.LOCK_SH if consumer else fcntl.LOCK_EX)|fcntl.LOCK_NB)
            except BlockingIOError as e:raise Refusal('Active cooperating consumer or concurrent maintenance') from e
            s=inspect(self.lock_path)
            require((s.st_dev,s.st_ino)==(os.fstat(fd).st_dev,os.fstat(fd).st_ino),'Lock identity changed')
            if bootstrap:
                require(set(os.listdir(self.runtime))=={'rebuild.lock'},'Concurrent ownership initialization')
                owner={'version':1,'catalog_id':catalog_id,'database':str(self.database),'runtime':str(self.runtime),'run_token':self.owner['token'],'lock_identity':[s.st_dev,s.st_ino]}
                create_file(self.owner_path,(json.dumps(owner,sort_keys=True)+'\n').encode())
                for name in ['attempts','recovery']:(self.runtime/name).mkdir()
                synchronize(self.runtime,directory=True)
            else:self.catalog_owner()
            yield
        finally:os.close(fd)

    def hook(self,callback,stage):
        DIAGNOSTIC_PHASE[str(self.path)]=stage
        diagnostic_emit(self.path,'phase',stage=stage)
        if OBSERVE:OBSERVE()
        if callback:callback(stage,self)

    def standalone(self,path):
        path=lexical(path,self.path)
        allowed=(path==self.database or (path.parent==self.runtime/'recovery' and valid_uuid(path.stem) and path.suffix=='.sqlite')
                 or (path.name=='candidate.sqlite' and path.parent.parent==self.runtime/'attempts' and valid_uuid(path.parent.name))
                 or (path.parent==self.path/'tmp' and re.fullmatch(r'(?:validation|restore)-[0-9a-f]{32}\.sqlite',path.name)))
        require(allowed,'Unapproved database location')
        for suffix in SIDECARS:require(not os.path.lexists(str(path)+suffix),'SQLite sidecar refused without repair')
        data,_=read_bytes(path)
        require(len(data)>=100 and data[:16]==b'SQLite format 3\0','Invalid SQLite header')
        require(data[18:20]==b'\1\1','WAL or unsupported format refused')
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

    def validate_copy(self,path):
        original=self.standalone(path)
        p=self.path/'tmp'/('validation-'+uuid.uuid4().hex+'.sqlite')
        create_file(p,read_bytes(path)[0])
        result=self.validate(p,fts=True)
        require(self.standalone(path)==original and result['sha256']==original,'Validation-copy disagreement')
        # Retain for diagnostic-first harness cleanup and independent verification.
        return result

    def put(self,path,value,callback=None,label='state'):
        p=self.path/'tmp'/('state-'+uuid.uuid4().hex+'.json')
        create_file(p,(json.dumps(value,sort_keys=True,indent=2)+'\n').encode())
        inspect(path,missing=True)
        self.hook(callback,label+'_before_replace')
        with diagnostic_operation(path,'state_replace',source=str(p)):
            os.replace(p,path)
        self.hook(callback,label+'_after_replace')
        synchronize(path.parent,directory=True)

    def control(self):
        c=json.loads(read_bytes(self.control_path)[0]);owner=self.catalog_owner()
        require(set(c)=={'version','catalog_id','phase','current','recovery','attempt'} and c['version']==1
                and c['catalog_id']==owner['catalog_id'] and c['phase'] in {'ready','working','recovering'},'Malformed control record')
        for item in [c['current'],c['recovery']]:
            if item is not None:
                require(set(item)=={'id','sha256','build_id'} and valid_uuid(item['id'])
                        and re.fullmatch('[0-9a-f]{64}',item['sha256']) and (item['build_id'] is None or valid_uuid(item['build_id'])),'Malformed generation identity')
        require(c['current'] is not None and (c['attempt'] is None or valid_uuid(c['attempt'])),'Missing/ambiguous current generation')
        require((c['phase']=='ready')==(c['attempt'] is None),'Ambiguous attempt state')
        return c

    def generation(self,path,generation_id=None):
        v=self.validate_copy(path)
        return {'id':generation_id or str(uuid.uuid4()),'sha256':v['sha256'],'build_id':v['build_id']}

    def assert_generation(self,path,g):
        require(g is not None and self.standalone(path)==g['sha256'],'Unknown/newer generation')
        v=self.validate_copy(path)
        require(v['build_id']==g['build_id'],'Generation build identity mismatch')
        return v

    def recovery_path(self,g):return self.runtime/'recovery'/(g['id']+'.sqlite')

    def initial(self,action,maintenance=False,callback=None):
        require(maintenance,'Explicit maintenance assertion required')
        # The ordinary run directory is the stable bootstrap lock before a
        # catalog lock exists. Validation/adoption writes also occur under it.
        info=inspect(self.path,directory=True)
        fd=os.open(self.path,os.O_RDONLY|os.O_NOFOLLOW)
        try:
            require([info.st_dev,info.st_ino]==[os.fstat(fd).st_dev,os.fstat(fd).st_ino],'Changed bootstrap directory')
            try:fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except BlockingIOError as exc:raise Refusal('Concurrent bootstrap maintenance') from exc
            return self._initial_locked(action,maintenance,callback)
        finally:os.close(fd)

    def _initial_locked(self,action,maintenance=False,callback=None):
        require(action in {'initialize','adopt'},'Explicit initial action required')
        require(maintenance,'Explicit maintenance assertion required')
        self.check_layout()
        require(set(os.listdir(self.runtime))==set(),'Ambiguous initial ownership state')
        if action=='initialize':
            require(set(os.listdir(self.path/'catalog'))==set(),'Initialization requires empty catalog namespace')
            require(set(os.listdir(self.sources))==set(),'Initialization requires empty synthetic source namespace')
        else:
            old=self.validate_copy(self.database)
            require(old['build_id'] is None,'Adoption requires a legacy catalog without build identity')
        with self.coordination(maintenance,bootstrap=True):
            self.hook(callback,'ownership_created')
            if action=='initialize':
                attempt=self.new_attempt(None,action,callback)
                candidate=attempt/'candidate.sqlite'
                _,records=self.construct(candidate,str(uuid.uuid4()),callback)
                new=self.generation(candidate)
                self.put(attempt/'state.json',{'version':1,'catalog_id':self.catalog_owner()['catalog_id'],'action':action,'phase':'initializing','old':None,'new':new,'prior_recovery':None},callback)
                self.hook(callback,'initial_before_replace')
                require(not os.path.lexists(self.database),'Initial catalog collision')
                os.replace(candidate,self.database)
                synchronize(self.database.parent,directory=True)
                self.hook(callback,'initial_after_replace')
                self.assert_generation(self.database,new)
            else:new={'id':str(uuid.uuid4()),'sha256':old['sha256'],'build_id':None}
            c={'version':1,'catalog_id':self.catalog_owner()['catalog_id'],'phase':'ready','current':new,'recovery':None,'attempt':None}
            self.put(self.control_path,c,callback,'control')
            require(self.control()==c,'Initial control verification failed')
            self.assert_generation(self.database,new)
            self.hook(callback,'initial_verified')
            return c

    def new_attempt(self,c,action,callback):
        p=self.runtime/'attempts'/str(uuid.uuid4());p.mkdir();(p/'tmp').mkdir()
        create_file(p/'ATTEMPT_OWNER.json',(json.dumps({'version':1,'catalog_id':self.catalog_owner()['catalog_id'],'attempt_id':p.name,'run_token':self.owner['token']})+'\n').encode())
        self.attempt=p
        self.hook(callback,'attempt_created')
        return p

    def construct(self,candidate,build_id,callback):
        inv,sources=snapshot(self.sources)
        self.hook(callback,'captured')
        records=[];indexed_at=builder.utc_now()
        for p in sources:
            self.hook(callback,'source_read')
            records.append(builder.build_record(p,self.sources,indexed_at))
        require(snapshot(self.sources)[0]==inv,'Sources changed during parsing')
        self.hook(callback,'constructing')
        create_file(candidate,b'')
        conn=sqlite3.connect(candidate,timeout=0)
        try:
            conn.execute('PRAGMA temp_store=MEMORY');conn.execute('PRAGMA synchronous=FULL')
            conn.executescript(read_bytes(SCHEMA)[0].decode())
            builder.write_metadata(conn,self.sources,self.database,SCHEMA,indexed_at,len(records))
            conn.execute('INSERT INTO index_metadata VALUES (?,?)',('rebuild_build_id',build_id))
            builder.insert_records(conn,records)
            self.hook(callback,'before_commit');conn.execute('PRAGMA optimize');conn.commit()
        finally:conn.close()
        self.hook(callback,'constructed')
        self.validate(candidate,expected_records=records,build_id=build_id,fts=True)
        self.hook(callback,'validated')
        synchronize(candidate);synchronize(candidate.parent,directory=True)
        self.hook(callback,'candidate_synced')
        require(snapshot(self.sources)[0]==inv,'Sources changed after construction')
        return inv,records

    def read_attempt(self,c):
        require(c['attempt'] is not None,'No pending attempt')
        p=self.runtime/'attempts'/c['attempt'];inspect(p,directory=True)
        state=json.loads(read_bytes(p/'state.json')[0])
        require(state.get('version')==1 and state.get('catalog_id')==c['catalog_id']
                and state.get('action')=='rebuild' and state.get('phase') in {'building','preserving','publishing','recovering','verified'}
                and state.get('old')==c['current'] and state.get('prior_recovery')==c['recovery'],'Unrecognized attempt state')
        new=state.get('new')
        require(new is None or (set(new)=={'id','sha256','build_id'} and valid_uuid(new['id']) and valid_uuid(new['build_id'])
                and re.fullmatch('[0-9a-f]{64}',new['sha256'])),'Malformed candidate generation')
        return p,state

    def rebuild(self,maintenance=False,callback=None):
        with self.coordination(maintenance):
            self.check_layout();c=self.control()
            require(c['phase']=='ready','Pending attempt requires recovery')
            self.assert_generation(self.database,c['current'])
            if c['recovery']:self.assert_generation(self.recovery_path(c['recovery']),c['recovery'])
            expected={self.recovery_path(c['recovery']).name} if c['recovery'] else set()
            require(set(os.listdir(self.runtime/'recovery'))==expected,'Unresolved recovery rotation; explicit cleanup required')
            p=self.new_attempt(c,'rebuild',callback)
            state={'version':1,'catalog_id':c['catalog_id'],'action':'rebuild','phase':'building','old':c['current'],'new':None,'prior_recovery':c['recovery']}
            self.put(p/'state.json',state,callback)
            c.update(phase='working',attempt=p.name);self.put(self.control_path,c,callback,'control')
            self.hook(callback,'building')
            inv,records=self.construct(p/'candidate.sqlite',str(uuid.uuid4()),callback)
            new=self.generation(p/'candidate.sqlite');state.update(new=new,phase='preserving')
            self.put(p/'state.json',state,callback)
            require(snapshot(self.sources)[0]==inv,'Sources changed before preservation')
            self.assert_generation(self.database,c['current'])
            self.hook(callback,'preserving')
            previous=self.recovery_path(c['current'])
            create_file(previous,read_bytes(self.database)[0])
            self.assert_generation(previous,c['current']);synchronize(previous.parent,directory=True)
            self.hook(callback,'preserved')
            state['phase']='publishing';self.put(p/'state.json',state,callback)
            self.hook(callback,'before_replace')
            require(snapshot(self.sources)[0]==inv,'Sources changed before publication')
            self.assert_generation(self.database,c['current']);self.assert_generation(p/'candidate.sqlite',new)
            with diagnostic_operation(self.database,'catalog_replace',source=str(p/'candidate.sqlite')):
                os.replace(p/'candidate.sqlite',self.database)
            self.hook(callback,'after_replace')
            with diagnostic_operation(self.database,'publication_directory_synchronization'):
                synchronize(self.database.parent,directory=True);synchronize(p,directory=True)
            self.hook(callback,'post_verification')
            self.assert_generation(self.database,new)
            self.validate(self.database,expected_records=records,build_id=new['build_id'])
            require(snapshot(self.sources)[0]==inv,'Sources changed during verification')
            state['phase']='verified';self.put(p/'state.json',state,callback)
            final=dict(c,phase='ready',attempt=None,current=new,recovery=c['current'])
            self.put(self.control_path,final,callback,'publication_control')
            require(self.control()==final,'Control publication verification failed')
            self.assert_generation(self.database,new)
            self.hook(callback,'control_verified')
            self.rotate(final,callback)
            return {'status':'SUCCESS','control':final,'source_inventory':inv}

    def rotate(self,c,callback=None):
        # Retired generation authorization comes from verified completed attempt state.
        active={self.recovery_path(c['recovery']).name} if c['recovery'] else set()
        for p in sorted((self.runtime/'recovery').iterdir()):
            if p.name in active:continue
            authorized=None
            for attempt in (self.runtime/'attempts').iterdir():
                sp=attempt/'state.json'
                if not sp.exists():continue
                s=json.loads(read_bytes(sp)[0]);old=s.get('prior_recovery')
                if (s.get('phase')=='verified' and s.get('new')==c['current'] and s.get('old')==c['recovery']
                    and old and self.recovery_path(old)==p):authorized=old
                # Aborted attempt recovery duplicates current; retained previous stays.
                if s.get('phase')=='recovering' and s.get('old')==c['current'] and self.recovery_path(c['current'])==p:authorized=c['current']
            require(authorized is not None,'Unidentified recovery generation; cleanup refused')
            self.assert_generation(p,authorized);self.hook(callback,'rotation_before_unlink')
            require(self.standalone(p)==authorized['sha256'],'Recovery identity changed before cleanup')
            p.unlink();synchronize(p.parent,directory=True)
            self.hook(callback,'rotation_after_unlink')
        require(set(os.listdir(self.runtime/'recovery'))==active,'Recovery steady-state mismatch')
        if c['recovery']:self.assert_generation(self.recovery_path(c['recovery']),c['recovery'])

    def cleanup(self,maintenance=False,callback=None):
        with self.coordination(maintenance):
            self.check_layout();c=self.control();require(c['phase']=='ready','Pending recovery; cleanup refused')
            self.assert_generation(self.database,c['current']);self.rotate(c,callback)
            return {'status':'ROTATION_CLEAN','control':c}

    def recover(self,maintenance=False,callback=None):
        with self.coordination(maintenance):
            self.check_layout();c=self.control()
            if c['phase']=='ready':
                self.assert_generation(self.database,c['current'])
                self.rotate(c,callback)
                return {'status':'RECOVERY_NOT_NEEDED','control':c}
            p,s=self.read_attempt(c);old=s['old'];new=s['new'];current=self.standalone(self.database)
            require(current==old['sha256'] or (new is not None and current==new['sha256']),'Unknown/newer bytes; recovery refused')
            if current!=old['sha256']:
                require(s['phase'] in {'publishing','verified','recovering'},'Replacement not recorded')
                self.assert_generation(self.recovery_path(old),old)
            s['phase']='recovering';self.put(p/'state.json',s,callback)
            self.hook(callback,'recovery_recorded')
            if current!=old['sha256']:
                staged=self.path/'tmp'/('restore-'+uuid.uuid4().hex+'.sqlite')
                create_file(staged,read_bytes(self.recovery_path(old))[0]);self.assert_generation(staged,old)
                synchronize(staged);self.hook(callback,'recovery_before_replace')
                require(self.standalone(self.database)==new['sha256'],'Newer generation at recovery replacement')
                require(self.standalone(staged)==old['sha256'],'Changed restore copy')
                os.replace(staged,self.database);self.hook(callback,'recovery_after_replace')
                synchronize(self.database.parent,directory=True);synchronize(staged.parent,directory=True)
            self.assert_generation(self.database,old)
            self.hook(callback,'recovery_verified')
            final=dict(c,phase='ready',attempt=None)
            self.put(self.control_path,final,callback,'recovery_control')
            require(self.control()==final,'Recovery control mismatch')
            self.rotate(final,callback)
            return {'status':'RECOVERED','control':final}

    def verify(self,maintenance=False):
        with self.coordination(maintenance):
            self.check_layout();c=self.control();require(c['phase']=='ready','Pending attempt')
            result=self.assert_generation(self.database,c['current'])
            inv,items=snapshot(self.sources)
            conn=self.connect(self.database)
            try:indexed_at=dict(conn.execute('SELECT key,value FROM index_metadata'))['indexed_at']
            finally:conn.close()
            records=[builder.build_record(p,self.sources,indexed_at) for p in items]
            self.validate(self.database,expected_records=records,build_id=c['current']['build_id'])
            result['status']='VERIFIED';return result


def main(argv=None):
    p=argparse.ArgumentParser(description='Successor synthetic catalog experiment; no production defaults.')
    p.add_argument('action',choices=['initialize','adopt','rebuild','recover','verify','cleanup'])
    p.add_argument('--run',required=True);p.add_argument('--text-root',required=True);p.add_argument('--db',required=True)
    p.add_argument('--maintenance-window',action='store_true');args=p.parse_args(argv)
    try:
        r=Run(args.run,args.text_root,args.db)
        if args.action in {'initialize','adopt'}:result=r.initial(args.action,args.maintenance_window)
        else:result=getattr(r,args.action)(maintenance=args.maintenance_window)
        print(json.dumps(result,sort_keys=True));return 0
    except Exception as e:
        print(json.dumps({'status':'REFUSED' if isinstance(e,Refusal) else 'FAILED','type':type(e).__name__,'error':str(e)}));return 2

if os.environ.get('P03_OWNED_RUN'):
    register_run(Path(os.environ['P03_OWNED_RUN']), os.environ['P03_RUN_TOKEN'])

if __name__=='__main__':raise SystemExit(main())
