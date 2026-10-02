from pathlib import Path
import tempfile,subprocess,os,json
root=Path('/Users/john-blattner/Documents/GRAND CHRONOLOGY');b=root/'GC APPS/GC RUNNER/GC RUNNER BUILDER';w=root/'CHATGPT PLUS SETTINGS REVISION - 2026-10-01/validation'
with tempfile.TemporaryDirectory(prefix='gc-runner-320-packaged-qa-') as directory:
 t=Path(directory);synthetic=t/'synthetic';synthetic.mkdir()
 (synthetic/'.grand_chronology_state.json').write_text(json.dumps({'topic':'the Big Bang','ai_generated_title':'Synthetic packaged review','conversation_id':'aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee','current_index':34,'assistant_name':'Earlier assistant','developer_name':'Earlier developer','enable_dictation':'legacy value','user_name':'Synthetic Researcher'}))
 env=os.environ.copy();env.update({'PYINSTALLER_CONFIG_DIR':str(t/'cache'),'PYTHONDONTWRITEBYTECODE':'1','GC_RUNNER_SYNTHETIC_DIR':str(synthetic),'GC_RUNNER_TEST_RESULT':str(w/'qa-3.2.0-result.json')})
 args=[str(b/'.venv/bin/python'),'-B','-m','PyInstaller','--noconfirm','--windowed','--name','GC Runner Synthetic QA','--distpath',str(t/'dist'),'--workpath',str(t/'build'),'--specpath',str(t),'--runtime-hook',str(w/'qa-3.2.0-runtime-hook.py'),'--icon',str(b/'icon-windowed.icns'),str(root/'GC APPS/GC RUNNER/gc_runner.py')]
 with (w/'qa-3.2.0-build.log').open('w') as log:subprocess.run(args,env=env,stdout=log,stderr=subprocess.STDOUT,check=True,cwd=t)
 exe=t/'dist/GC Runner Synthetic QA.app/Contents/MacOS/GC Runner Synthetic QA'
 with (w/'qa-3.2.0-run.log').open('w') as log:subprocess.run([str(exe)],env=env,stdout=log,stderr=subprocess.STDOUT,check=True,timeout=45)
 result=json.loads((w/'qa-3.2.0-result.json').read_text());print(json.dumps(result,indent=2));assert result['result']=='PASS'
print('Temporary QA bundle, cache, and synthetic state removed.')
