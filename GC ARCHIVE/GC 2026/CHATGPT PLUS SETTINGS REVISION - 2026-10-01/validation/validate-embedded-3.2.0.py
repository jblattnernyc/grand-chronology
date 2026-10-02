from pathlib import Path
import sys,types,marshal,hashlib,json,unittest,os
from PyInstaller.archive.readers import CArchiveReader
root=Path('/Users/john-blattner/Documents/GRAND CHRONOLOGY'); runner=root/'GC APPS/GC RUNNER'
w=root/'CHATGPT PLUS SETTINGS REVISION - 2026-10-01/validation'
exe=runner/'GC RUNNER BUILDER/dist/Grand Chronology Runner.app/Contents/MacOS/Grand Chronology Runner'
archive=CArchiveReader(str(exe));code=marshal.loads(archive.extract('gc_runner'))
def normalized(c):
 return c.replace(co_filename='<accepted-runner>',co_consts=tuple(normalized(v) if isinstance(v,types.CodeType) else v for v in c.co_consts))
compiled=compile((runner/'gc_runner.py').read_bytes(),'<accepted-runner>','exec')
assert normalized(code)==normalized(compiled),'Embedded source mismatch'
(w/'embedded-source-correspondence.json').write_text(json.dumps({'result':'PASS','source_sha256':hashlib.sha256((runner/'gc_runner.py').read_bytes()).hexdigest(),'executable_sha256':hashlib.sha256(exe.read_bytes()).hexdigest(),'normalized_code_sha256':hashlib.sha256(marshal.dumps(normalized(code))).hexdigest(),'archive_scripts':[k for k,v in archive.toc.items() if v[-1]=='s']},indent=2)+'\n')
module=types.ModuleType('gc_runner');module.__file__=str(runner/'gc_runner.py');sys.modules['gc_runner']=module
exec(code,module.__dict__)
sys.path.insert(0,str(runner));os.environ['GC_RUNNER_GUI_TESTS']='1'
suite=unittest.defaultTestLoader.loadTestsFromName('test_gc_runner')
result=unittest.TextTestRunner(verbosity=2).run(suite)
assert result.wasSuccessful()
