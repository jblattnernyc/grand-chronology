import json
import os
from pathlib import Path
import time
from unittest.mock import patch
from fixture_factory import Case, ar, event

CONSUMER='''
from pathlib import Path
import sys,time,sqlite3
import atomic_rebuild as ar
p=Path(sys.argv[1]);r=ar.Run(str(p),str(p/'sources'),str(p/'catalog/gc_text_files.sqlite'))
with r.coordination(False,consumer=True):
    c=sqlite3.connect(r.database.as_uri()+'?mode='+('rw' if sys.argv[2]=='writer' else 'ro'),uri=True)
    try:
        c.execute('BEGIN')
        c.execute('SELECT count(*) FROM sessions').fetchone()
        if sys.argv[2]=='writer':c.execute("UPDATE index_metadata SET value=value WHERE key='indexed_at'")
        print('READY',flush=True)
        time.sleep(15)
    finally:c.rollback();c.close()
'''
COMPETITOR='''
from pathlib import Path
import sys,time
import atomic_rebuild as ar
p=Path(sys.argv[1]);r=ar.Run(str(p),str(p/'sources'),str(p/'catalog/gc_text_files.sqlite'))
def hook(stage,run):
    if stage=='building':
        print('READY',flush=True)
        time.sleep(15)
r.rebuild(maintenance=True,callback=hook)
'''

class BoundaryTests(Case):
    def test_missing_coordination(self):
        f=self.fixture()
        with self.assertRaisesRegex(ar.Refusal,'Maintenance'):f.run.rebuild()
        self.assert_old(f)
        self.assertFalse(f.run.candidate.exists())
        event('missing_maintenance',f,refused=True)

    def test_concurrent_rebuild_and_active_consumers(self):
        for kind in ['reader','writer','rebuild']:
            with self.subTest(kind=kind):
                f=self.fixture();f.changed()
                p=f.child(COMPETITOR if kind=='rebuild' else CONSUMER,kind)
                try:
                    f.wait_ready(p);start=time.monotonic()
                    with self.assertRaisesRegex(ar.Refusal,'Competing'):f.run.rebuild(maintenance=True)
                    elapsed=time.monotonic()-start
                    self.assertLess(elapsed,2)
                    self.assert_old(f)
                    event('active_'+kind,f,refused=True,refusal_seconds=elapsed)
                finally:
                    outcome=f.stop(p)
                    event('owned_process_terminated_'+kind,f,process=outcome)

    def test_external_destinations_rejected_before_access(self):
        f=self.fixture()
        outside='/Users/john-blattner/Documents/GRAND CHRONOLOGY/GC TEXT FILES/GC INDEX/gc_text_files.sqlite'
        for args in [(outside,str(f.run.sources),str(f.run.database)),
                     (str(f.path),outside,str(f.run.database)),
                     (str(f.path),str(f.run.sources),outside),
                     (str(f.path)+'/../outside',str(f.run.sources),str(f.run.database))]:
            with patch('atomic_rebuild.os.listdir',side_effect=AssertionError('Unexpected enumeration')):
                with self.assertRaises(ar.Refusal):ar.Run(*args)
        event('external_paths',f,refused_before_enumeration=True,production_opened=False)

    def test_symbolic_links_and_hard_link_aliases(self):
        for kind in ['file_symlink','directory_symlink','hard_link']:
            f=self.fixture()
            link=f.path/'boundary_fixtures'/kind
            f.owned.add(link.relative_to(f.path).as_posix())
            if kind=='file_symlink':
                link.symlink_to(f.run.database)
                with self.assertRaises(ar.Refusal):ar.read_bytes(link)
            elif kind=='directory_symlink':
                link.symlink_to(f.run.sources,target_is_directory=True)
                with self.assertRaises(ar.Refusal):ar.snapshot(link)
            else:
                os.link(f.run.database,link)
                with self.assertRaises(ar.Refusal):f.run.rebuild(maintenance=True)
            self.assert_old(f)
            event(kind,f,refused=True,targets_same_run=True)

    def test_collisions_and_lock_identity(self):
        for kind in ['candidate','recovery','state','unknown_lock','case_only_candidate','unknown_catalog_entry']:
            f=self.fixture()
            rel={'candidate':'candidate/candidate.sqlite','recovery':'recovery/previous.sqlite',
                 'state':'catalog/recovery_state.json','unknown_lock':'catalog/rebuild.lock',
                 'case_only_candidate':'candidate/CANDIDATE.sqlite',
                 'unknown_catalog_entry':'catalog/unexpected.txt'}[kind]
            f.write(rel,'occupied')
            before=(f.path/rel).read_bytes()
            with self.assertRaises(ar.Refusal):f.run.rebuild(maintenance=True)
            self.assert_old(f);self.assertEqual((f.path/rel).read_bytes(),before)
            event('collision_'+kind,f,refused=True)

    def test_cleanup_failure_and_unknown_entry_refusal(self):
        f=self.fixture();f.run.rebuild(maintenance=True)
        with self.assertRaises(PermissionError):f.cleanup(inject=True)
        self.assertTrue(f.run.database.exists())
        event('cleanup_injected_permission',f,retained_before_retry=True)
        p=f.write('tmp/known_injection.txt','Harness-created, initially omitted from cleanup manifest.')
        f.owned.remove('tmp/known_injection.txt')
        with self.assertRaisesRegex(ar.Refusal,'Unexpected cleanup'):f.cleanup()
        self.assertTrue(p.exists())
        # Restore only this positively identified harness-created entry.
        f.owned.add('tmp/known_injection.txt')
        event('cleanup_unknown_entry',f,refused_without_deletion=True)
        f.cleanup();self.assertFalse(f.path.exists())

    def test_lock_inode_survives_completed_attempt(self):
        f=self.fixture();f.run.rebuild(maintenance=True)
        before=os.lstat(f.run.lock_path).st_ino
        with self.assertRaises(ar.Refusal):f.run.rebuild(maintenance=True)
        f.run.recover(maintenance=True)
        self.assertEqual(os.lstat(f.run.lock_path).st_ino,before)
        event('stable_lock_inode',f,inode=before)

    def test_orphan_candidate_and_recovery_sidecars(self):
        for directory,db in [('candidate','candidate.sqlite'),('recovery','previous.sqlite')]:
            for suffix in ar.SIDECARS:
                f=self.fixture()
                p=f.write(directory+'/'+db+suffix,b'Owned synthetic orphan')
                with self.assertRaisesRegex(ar.Refusal,'Orphan'):f.run.rebuild(maintenance=True)
                self.assert_old(f);self.assertEqual(p.read_bytes(),b'Owned synthetic orphan')
                event('orphan_'+directory+suffix,f,refused=True)

    def test_database_helper_rejects_other_workspace_locations(self):
        f=self.fixture()
        for p in [ar.SCHEMA,f.path/'sources/fake.sqlite']:
            with patch('atomic_rebuild.read_bytes',side_effect=AssertionError('Unexpected file read')):
                with self.assertRaises(ar.Refusal):f.run.connect(p)
        event('database_helper_location',f,refused_before_read=True)

    def test_unexpected_directory_cleanup(self):
        f=self.fixture();p=f.path/'tmp/known_empty_injection';p.mkdir()
        with self.assertRaisesRegex(ar.Refusal,'Unexpected cleanup directory'):f.cleanup()
        self.assertTrue(p.exists())
        p.rmdir()  # Exact empty directory created in this test; no inferred ownership.
        event('cleanup_unexpected_directory',f,refused_without_deletion=True)
