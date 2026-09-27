from pathlib import Path
import json
import os
import tkinter as tk

synthetic_dir = Path(os.environ['GC_RUNNER_SYNTHETIC_DIR'])
assert synthetic_dir.is_dir()
Path.home = classmethod(lambda cls: synthetic_dir)

def isolated_test_mainloop(app, n=0):
    try:
        assert app.state_data.topic == 'the Big Bang'
        assert app.state_data.current_index == 34
        assert app.model_var.get() == 'GPT-5.6 Sol'
        assert app.intelligence_level_var.get() == 'HIGH'
        assert 'LANGUAGE: ENGLISH' in app.content_text.get('1.0', 'end-1c')
        copied = []
        app.clipboard_clear = lambda: copied.clear()
        app.clipboard_append = copied.append
        app.copy_current()
        assert len(copied) == 1
        assert 'ISO 8601:' in copied[0]
        assert copied[0].endswith('Could you please provide a summary of this conversation?')
        app.mark_asked_next()
        state_file = synthetic_dir / '.grand_chronology_state.json'
        state = json.loads(state_file.read_text())
        assert state['asked'][34] is True
        assert state['conversation_id'] == 'aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee'
        result = {'result': 'PASS', 'version': app.title(), 'metadata_lines': [line for line in copied[0].splitlines() if line.startswith(('MODEL:', 'THINKING EFFORT:', 'LANGUAGE:'))], 'synthetic_state': str(state_file)}
        Path(os.environ['GC_RUNNER_TEST_RESULT']).write_text(json.dumps(result, indent=2) + '\n')
    finally:
        app.destroy()

tk.Tk.mainloop = isolated_test_mainloop
