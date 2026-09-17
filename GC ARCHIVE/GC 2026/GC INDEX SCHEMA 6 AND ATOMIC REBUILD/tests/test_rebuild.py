import errno
import json
import os
import sqlite3
from unittest.mock import patch
from fixture_factory import Case, ar, event, SAMPLE

class RebuildTests(Case):
    def test_success(self):
        f=self.fixture();f.changed()
        result=f.run.rebuild(maintenance=True)
        self.assertEqual(result['status'],'SUCCESS')
        self.assertNotEqual(result['published']['sha256'],f.old)
        self.assertEqual(ar.digest(f.run.previous.read_bytes()),f.old)
        self.assertFalse(f.run.candidate.exists())
        self.assertTrue(result['published']['fts_external_content'])
        event('successful_publication',f,result=result)

    def test_source_read_and_parser_failure(self):
        for mode in ['read','parse']:
            with self.subTest(mode=mode):
                f=self.fixture();f.changed()
                if mode=='read':
                    def callback(stage,run):
                        if stage=='source_read':raise PermissionError('Injected source-read denial')
                else:
                    f.write('sources/GC GPT-5.6/GC TEST/broken.md',
                            '# Broken\n## Response:\n8/3/2026, 9:00:00 AM\n\nOrphan response.\n')
                    callback=None
                with self.assertRaises((ValueError,PermissionError)) as caught:
                    f.run.rebuild(maintenance=True,callback=callback)
                self.assert_old(f)
                event('source_'+mode+'_failure',f,error=str(caught.exception),old_preserved=True)

    def test_candidate_invalid_incomplete_schema_fts_and_metadata(self):
        actions={
            'incomplete':'DELETE FROM sessions WHERE id=1',
            'fts':"INSERT INTO sessions_fts(sessions_fts) VALUES ('delete-all')",
            'schema':'DROP INDEX idx_sessions_topic',
            'version':'PRAGMA user_version=6',
            'metadata':"UPDATE index_metadata SET value='candidate.sqlite' WHERE key='database_name'",
            'build_id':"UPDATE index_metadata SET value='unknown' WHERE key='rebuild_build_id'",
            'extra_structure':'CREATE TABLE unexpected(x)',
        }
        for name,sql in {**actions,'invalid':None}.items():
            with self.subTest(name=name):
                f=self.fixture();f.changed()
                def callback(stage,run):
                    if stage=='constructed':
                        if sql is None:run.candidate.write_bytes(b'Invalid SQLite')
                        else:
                            c=sqlite3.connect(run.candidate)
                            try:c.execute(sql);c.commit()
                            finally:c.close()
                with self.assertRaises((ar.Refusal,sqlite3.DatabaseError)) as caught:
                    f.run.rebuild(maintenance=True,callback=callback)
                self.assert_old(f)
                event('candidate_'+name,f,error=str(caught.exception),old_preserved=True)

    def test_source_add_disappear_change_and_ignored_inventory(self):
        for kind in ['addition','disappearance','changed_bytes','ignored_addition']:
            for stage in ['building','validated','preserved','post_verification']:
                with self.subTest(kind=kind,stage=stage):
                    f=self.fixture();f.changed()
                    def callback(point,run):
                        if point!=stage:return
                        p=f.path/'sources/GC GPT-5.6/GC PREHISTORY/synthetic.md'
                        if kind=='addition':f.write('sources/GC GPT-5.6/GC TEST/new.md',SAMPLE)
                        elif kind=='disappearance':p.unlink()
                        elif kind=='changed_bytes':f.write(p.relative_to(f.path).as_posix(),SAMPLE+'Changed again.')
                        else:f.write('sources/.ignored.txt','Inventory includes ignored files.')
                    with self.assertRaises(ar.Refusal):f.run.rebuild(maintenance=True,callback=callback)
                    recovery=f.run.recover(maintenance=True)
                    self.assert_old(f)
                    event('source_'+kind+'_'+stage,f,recovery=recovery,old_restored_or_preserved=True)

    def test_missing_and_invalid_initial_catalog(self):
        for kind in ['missing','invalid','empty','wrong_schema']:
            with self.subTest(kind=kind):
                f=self.fixture(initial=False)
                if kind=='invalid':f.write('catalog/gc_text_files.sqlite','invalid')
                elif kind=='empty':f.write('catalog/gc_text_files.sqlite',b'')
                elif kind=='wrong_schema':
                    c=sqlite3.connect(f.run.database)
                    try:c.execute('CREATE TABLE unrelated(x)');c.commit()
                    finally:c.close()
                before=f.run.database.read_bytes() if f.run.database.exists() else None
                with self.assertRaises((ar.Refusal,sqlite3.DatabaseError)):
                    f.run.rebuild(maintenance=True)
                self.assertFalse(f.run.candidate.exists())
                self.assertEqual(f.run.database.read_bytes() if f.run.database.exists() else None,before)
                event('initial_'+kind,f,refused=True,initial_unchanged=True)

    def test_wal_and_all_sidecars_refused(self):
        for kind in ['wal_mode','-wal','-shm','-journal','live_wal','live_journal']:
            with self.subTest(kind=kind):
                f=self.fixture();c=None
                try:
                    if kind=='wal_mode':
                        c=sqlite3.connect(f.run.database)
                        c.execute('PRAGMA journal_mode=WAL');c.close();c=None
                    elif kind.startswith('-'):f.write('catalog/gc_text_files.sqlite'+kind,b'synthetic sidecar')
                    elif kind in ['live_wal','live_journal']:
                        c=sqlite3.connect(f.run.database)
                        if kind=='live_wal':c.execute('PRAGMA journal_mode=WAL')
                        c.execute("UPDATE index_metadata SET value='active' WHERE key='indexed_at'")
                    before=f.run.database.read_bytes()
                    sidecars={s:(f.path/('catalog/gc_text_files.sqlite'+s)).read_bytes()
                              for s in ar.SIDECARS if (f.path/('catalog/gc_text_files.sqlite'+s)).exists()}
                    with self.assertRaises(ar.Refusal):f.run.rebuild(maintenance=True)
                    self.assertEqual(f.run.database.read_bytes(),before)
                    self.assertEqual({s:(f.path/('catalog/gc_text_files.sqlite'+s)).read_bytes() for s in sidecars},sidecars)
                    event('unsupported_'+kind,f,refused=True,sidecars_unchanged=True)
                finally:
                    if c:c.rollback();c.close()

    def test_disk_permission_sync_and_replace_errors(self):
        for name,stage,number in [('disk_full','constructing',errno.ENOSPC),
                                  ('permission','preserving',errno.EACCES),
                                  ('sync','candidate_sync',errno.EIO),
                                  ('replace','before_replace',errno.EIO),
                                  ('post_sync','after_replace',errno.EIO)]:
            with self.subTest(name=name):
                f=self.fixture();f.changed()
                def callback(point,run):
                    if point==stage:raise OSError(number,'Injected '+name)
                with self.assertRaises(OSError) as caught:f.run.rebuild(maintenance=True,callback=callback)
                recovery=f.run.recover(maintenance=True)
                self.assert_old(f)
                event('injected_'+name,f,error=str(caught.exception),recovery=recovery)

    def test_actual_operation_faults(self):
        for name in ['fsync','replace','recovery_copy_write']:
            with self.subTest(name=name):
                f=self.fixture();f.changed()
                original_sync=ar.os.fsync;original_replace=ar.os.replace;original_create=ar.create_file
                def sync(fd):
                    if f.run.candidate.exists():raise OSError(errno.EIO,'Injected fsync syscall failure')
                    return original_sync(fd)
                def replace(src,dest):
                    if dest==f.run.database:raise OSError(errno.EACCES,'Injected replacement syscall denial')
                    return original_replace(src,dest)
                def create(path,data):
                    if path==f.run.previous:raise OSError(errno.ENOSPC,'Injected recovery copy disk full')
                    return original_create(path,data)
                target={'fsync':'atomic_rebuild.os.fsync','replace':'atomic_rebuild.os.replace',
                        'recovery_copy_write':'atomic_rebuild.create_file'}[name]
                with patch(target,{'fsync':sync,'replace':replace,'recovery_copy_write':create}[name]):
                    with self.assertRaises(OSError):f.run.rebuild(maintenance=True)
                self.assert_old(f)
                event('operation_'+name,f,old_preserved=True)

    def test_source_open_and_sqlite_insert_faults(self):
        for kind in ['source_open','sqlite_full','partial_recovery_copy']:
            f=self.fixture();f.changed()
            original_read=ar.read_bytes;original_create=ar.create_file
            def read(path):
                if kind=='source_open' and path.suffix in ['.md','.txt']:
                    raise PermissionError(errno.EACCES,'Injected source open denial')
                return original_read(path)
            def create(path,data):
                if path==f.run.previous:
                    original_create(path,data[:100])
                    raise OSError(errno.ENOSPC,'Injected partial recovery-copy write')
                return original_create(path,data)
            if kind=='source_open':manager=patch('atomic_rebuild.read_bytes',read)
            elif kind=='sqlite_full':manager=patch('build_gc_text_index.insert_records',side_effect=sqlite3.OperationalError('database or disk is full'))
            else:manager=patch('atomic_rebuild.create_file',create)
            with manager:
                with self.assertRaises((OSError,sqlite3.OperationalError)):f.run.rebuild(maintenance=True)
            self.assert_old(f)
            event('actual_boundary_'+kind,f,old_preserved=True)

    def test_publication_rechecks_generation_and_sources(self):
        for kind in ['catalog','candidate','sources']:
            f=self.fixture();f.changed()
            observed={}
            def callback(stage,run):
                if stage!='before_replace':return
                if kind=='sources':f.write('sources/GC GPT-4/GC TEST/addition.txt','new source')
                else:
                    path=run.database if kind=='catalog' else run.candidate
                    c=sqlite3.connect(path)
                    try:c.execute("UPDATE index_metadata SET value='unidentified' WHERE key='indexed_at'");c.commit()
                    finally:c.close()
                    observed['bytes']=path.read_bytes()
            with self.assertRaises(ar.Refusal):f.run.rebuild(maintenance=True,callback=callback)
            if kind=='catalog':self.assertEqual(f.run.database.read_bytes(),observed['bytes'])
            else:self.assert_old(f)
            event('replacement_recheck_'+kind,f,refused=True,no_publication=True)
