"""Test-only hook; excluded from the release application."""
from pathlib import Path
import json, os, tkinter as tk, traceback
from tkinter import ttk
synthetic_dir = Path(os.environ['GC_RUNNER_SYNTHETIC_DIR'])
assert synthetic_dir.is_dir()
Path.home = classmethod(lambda cls: synthetic_dir)

def isolated_mainloop(app, n=0):
    result_path = Path(os.environ['GC_RUNNER_TEST_RESULT'])
    try:
        app.update()
        assert 'v3.2.0' in app.title()
        assert app.state_data.topic == 'the Big Bang'
        assert app.state_data.current_index == 34
        assert app.assistant_var.get() == 'ChatGPT'
        assert app.dev_var.get() == 'OpenAI'
        def descendants(w):
            return [item for child in w.winfo_children() for item in [child, *descendants(child)]]
        for var in (app.assistant_var, app.dev_var):
            radios = [w for w in descendants(app.left) if isinstance(w, ttk.Radiobutton) and str(w.cget('variable')) == str(var)]
            assert len(radios) == 1 and radios[0].instate(['selected'])
        preview = app.content_text.get('1.0', 'end-1c')
        assert 'ENABLE DICTATION:' not in preview and 'CHATGPT VOICE:' in preview
        assert 'TIMESTAMP GENERATED WHEN PROMPT #35 IS COPIED' in preview
        copied = []
        app.clipboard_clear = lambda: copied.clear()
        app.clipboard_append = copied.append
        app.copy_current()
        assert len(copied) == 1
        assert 'ASSISTANT: ChatGPT (' in copied[0] and 'DEVELOPER: OpenAI' in copied[0]
        assert 'ISO 8601:' in copied[0] and 'TIMESTAMP GENERATED WHEN' not in copied[0]
        assert copied[0].endswith('Could you please provide a summary of this conversation?')
        geometry = [(b.winfo_x(),b.winfo_y(),b.winfo_width(),b.winfo_height()) for b in app.grid_buttons]
        app.mark_asked_next(); app.update()
        assert app.grid_buttons[34].cget('style') == 'GCAsked.TButton'
        assert app.grid_buttons[34].cget('text') == '35 ✓'
        assert geometry == [(b.winfo_x(),b.winfo_y(),b.winfo_width(),b.winfo_height()) for b in app.grid_buttons]
        state = json.loads((synthetic_dir/'.grand_chronology_state.json').read_text())
        assert state['asked'][34] is True
        for key, value in [('assistant_name','Earlier assistant'),('developer_name','Earlier developer'),('enable_dictation','legacy value')]:
            assert state[key] == value
        app.reset_progress();app.update()
        assert all(b.cget('style') == 'TButton' for b in app.grid_buttons)
        result_path.write_text(json.dumps({'result':'PASS','version':'3.2.0','checks':['single-option identity radios','dictation omitted; ChatGPT Voice retained','copy-time timestamp; mocked clipboard','saved legacy strings preserved','completion color/check mark and stable geometry','reset restores native style'],'synthetic_state':str(synthetic_dir)},indent=2)+'\n')
    except BaseException:
        result_path.write_text(json.dumps({'result':'FAIL','traceback':traceback.format_exc()},indent=2)+'\n')
        raise
    finally:
        app._cancel_scheduled_save();app.destroy()
tk.Tk.mainloop = isolated_mainloop
