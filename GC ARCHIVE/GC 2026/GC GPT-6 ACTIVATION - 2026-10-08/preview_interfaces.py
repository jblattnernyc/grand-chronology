#!/usr/bin/env python3
"""Open an owner-review interface with isolated synthetic state only.

Usage: managed-python -B preview_interfaces.py runner|draft
The application source remains in GC APPS. No personal state is loaded.
"""
import argparse
from pathlib import Path
import sys
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('component', choices=('runner', 'draft'))
args = parser.parse_args()
root = Path(__file__).resolve().parent.parent
runner_dir = root / 'GC APPS/GC RUNNER'
with tempfile.TemporaryDirectory(prefix='gc-gpt6-visual-review-') as temporary:
    if args.component == 'runner':
        sys.path.insert(0, str(runner_dir))
        import gc_runner as component
        component.STATE_PATH = Path(temporary) / 'synthetic-runner.json'
        state = component.RunnerState(current_index=34, topic='the Big Bang', conversation_title='SYNTHETIC VISUAL REVIEW', ai_generated_title='Synthetic Big Bang Review', conversation_id='aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee')
        state.asked[0] = True
        state.save(component.STATE_PATH)
        app = component.App()
    else:
        sys.path.insert(0, str(runner_dir / 'docs/GC DRAFT RUNNER'))
        import gc_draft_runner as component
        app = component.App(state_path=Path(temporary) / 'synthetic-draft.json', persist=False)
        for key, value in {'topic': 'the Big Bang', 'conversation_title': 'SYNTHETIC VISUAL REVIEW',
                           'ai_generated_title': 'Synthetic Big Bang Review',
                           'conversation_id': 'aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee'}.items():
            app.vars[key].set(value)
        app.state_data.current_index = component.LAST_INDEX
        app.state_data.asked[0] = True
        app.render_all()
    app.title(component.APP_WINDOW_TITLE + ' — Synthetic visual review')
    app.mainloop()
