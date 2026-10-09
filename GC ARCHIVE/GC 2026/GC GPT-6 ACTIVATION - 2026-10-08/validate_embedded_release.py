"""Validate an accepted Runner bundle using isolated synthetic-state tests."""
from pathlib import Path
import sys,types,marshal,hashlib,json,unittest,os,argparse,plistlib
from PyInstaller.archive.readers import CArchiveReader
parser=argparse.ArgumentParser();parser.add_argument('app',type=Path);parser.add_argument('report',type=Path);args=parser.parse_args()
root=Path(__file__).resolve().parent.parent;runner=root/'GC APPS/GC RUNNER'
exe=args.app/'Contents/MacOS/Grand Chronology Runner'
plist=plistlib.loads((args.app/'Contents/Info.plist').read_bytes())
assert plist['CFBundleShortVersionString']==plist['CFBundleVersion']=='3.3.0'
assert plist['CFBundleIdentifier']=='com.johnblattner.grandchronology.v3_3'
archive=CArchiveReader(str(exe));code=marshal.loads(archive.extract('gc_runner'))
def normalized(c):
 return c.replace(co_filename='<accepted-runner>',co_consts=tuple(normalized(v) if isinstance(v,types.CodeType) else v for v in c.co_consts))
compiled=compile((runner/'gc_runner.py').read_bytes(),'<accepted-runner>','exec')
assert normalized(code)==normalized(compiled),'Embedded source mismatch'
scripts=[k for k,v in archive.toc.items() if v[-1]=='s']
assert not any('qa' in name or 'test' in name or 'synthetic' in name for name in scripts)
module=types.ModuleType('gc_runner');module.__file__=str(runner/'gc_runner.py');sys.modules['gc_runner']=module
exec(code,module.__dict__)
sys.path.insert(0,str(runner));os.environ['GC_RUNNER_GUI_TESTS']='1'
suite=unittest.defaultTestLoader.loadTestsFromName('test_gc_runner')
result=unittest.TextTestRunner(verbosity=2).run(suite)
record={'result':'PASS' if result.wasSuccessful() else 'FAIL','app':str(args.app),'version':plist['CFBundleShortVersionString'],'source_sha256':hashlib.sha256((runner/'gc_runner.py').read_bytes()).hexdigest(),'executable_sha256':hashlib.sha256(exe.read_bytes()).hexdigest(),'archive_scripts':scripts,'tests_run':result.testsRun,'skipped':len(result.skipped),'limitation':'Embedded code tested with managed Python and synthetic state; this does not launch the installed release bootloader or access personal state.'}
args.report.write_text(json.dumps(record,indent=2)+'\n')
assert result.wasSuccessful()
