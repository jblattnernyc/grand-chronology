import json
import os
import sqlite3
from fixture_factory import Case, ar, event

CHILD='''
from pathlib import Path
import os, sys
import atomic_rebuild as ar
p=Path(sys.argv[1]);stage=sys.argv[2]
r=ar.Run(str(p),str(p/'sources'),str(p/'catalog/gc_text_files.sqlite'))
def hook(point,run):
    if point==stage:os._exit(73)
r.rebuild(maintenance=True,callback=hook)
'''
RECOVERY_CHILD=CHILD.replace('r.rebuild(maintenance=True,callback=hook)','r.recover(maintenance=True,callback=hook)')

class RecoveryTests(Case):
    def test_process_interruption_matrix(self):
        stages=['initial_validated','building','source_read','constructing','before_commit','constructed',
                'validated','candidate_sync','preserving','preserved','before_replace','after_replace',
                'post_verification','verified']
        for stage in stages:
            with self.subTest(stage=stage):
                f=self.fixture();f.changed()
                p=f.child(CHILD,stage);out,err=p.communicate(timeout=20)
                self.assertEqual(p.returncode,73,(out,err))
                if stage=='initial_validated':
                    self.assert_old(f);result={'status':'NO_STATE_OLD_UNCHANGED'}
                else:result=f.run.recover(maintenance=True);self.assert_old(f)
                event('process_exit_'+stage,f,exit_code=p.returncode,stdout=out,stderr=err,recovery=result)

    def test_recovery_interruption_matrix(self):
        for stage in ['recovery_validated','recovery_sync','recovery_replace','recovery_replaced','recovered']:
            with self.subTest(stage=stage):
                f=self.fixture();f.changed();f.run.rebuild(maintenance=True)
                p=f.child(RECOVERY_CHILD,stage);out,err=p.communicate(timeout=20)
                self.assertEqual(p.returncode,73,(out,err))
                result=f.run.recover(maintenance=True);self.assert_old(f)
                self.assertEqual(ar.digest(f.run.previous.read_bytes()),f.old)
                event('recovery_process_exit_'+stage,f,exit_code=p.returncode,recovery=result)

    def test_postpublication_verification_failure(self):
        f=self.fixture();f.changed()
        def hook(stage,run):
            if stage=='post_verification':raise ar.Refusal('Injected fresh-connection verification failure')
        with self.assertRaises(ar.Refusal):f.run.rebuild(maintenance=True,callback=hook)
        self.assertNotEqual(ar.digest(f.run.database.read_bytes()),f.old)
        self.assertEqual(ar.digest(f.run.previous.read_bytes()),f.old)
        result=f.run.recover(maintenance=True);self.assert_old(f)
        event('postpublication_verification_failed',f,recovery=result)

    def test_unknown_and_newer_generation_refusal(self):
        for kind in ['unknown_bytes','newer_valid_database','wrong_recovery','invalid_state','generation_during_recovery']:
            with self.subTest(kind=kind):
                f=self.fixture();f.changed();f.run.rebuild(maintenance=True)
                hook=None
                if kind=='unknown_bytes':f.run.database.write_bytes(b'unknown database')
                elif kind=='newer_valid_database':
                    c=sqlite3.connect(f.run.database)
                    try:c.execute("UPDATE index_metadata SET value='newer' WHERE key='rebuild_build_id'");c.commit()
                    finally:c.close()
                elif kind=='wrong_recovery':f.run.previous.write_bytes(f.run.database.read_bytes())
                elif kind=='invalid_state':
                    state=f.run.read_state();state['owner']='unidentified';f.run.state_path.write_text(json.dumps(state))
                else:
                    def hook(stage,run):
                        if stage=='recovery_sync':
                            c=sqlite3.connect(run.database)
                            try:c.execute("UPDATE index_metadata SET value='newer' WHERE key='rebuild_build_id'");c.commit()
                            finally:c.close()
                before=f.run.database.read_bytes()
                with self.assertRaises(ar.Refusal):f.run.recover(maintenance=True,callback=hook)
                if kind!='generation_during_recovery':self.assertEqual(f.run.database.read_bytes(),before)
                else:self.assertNotEqual(ar.digest(f.run.database.read_bytes()),f.old)
                event('recovery_refuses_'+kind,f,refused=True,no_recovery_overwrite=True)

    def test_recovery_operation_errors(self):
        for stage in ['recovery_sync','recovery_replace','recovery_replaced']:
            f=self.fixture();f.changed();f.run.rebuild(maintenance=True)
            def hook(point,run):
                if point==stage:raise OSError('Injected recovery operation failure')
            with self.assertRaises(OSError):f.run.recover(maintenance=True,callback=hook)
            result=f.run.recover(maintenance=True);self.assert_old(f)
            event('recovery_operation_'+stage,f,retry=result)

    def test_generation_changes_at_last_recovery_boundary(self):
        f=self.fixture();f.changed();f.run.rebuild(maintenance=True)
        observed={}
        def hook(stage,run):
            if stage=='recovery_replace':
                c=sqlite3.connect(run.database)
                try:c.execute("UPDATE index_metadata SET value='newer' WHERE key='rebuild_build_id'");c.commit()
                finally:c.close()
                observed['bytes']=run.database.read_bytes()
        with self.assertRaises(ar.Refusal):f.run.recover(maintenance=True,callback=hook)
        self.assertEqual(f.run.database.read_bytes(),observed['bytes'])
        event('recovery_last_boundary_generation',f,refused=True,newer_preserved=True)
