"""Open the current Runner source with temporary synthetic state for visual review.

This review helper never opens the personal Runner state. It is not an application
build or a session record. Closing the preview removes its temporary state.
"""
import importlib.util
import argparse
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "GC APPS" / "GC RUNNER" / "gc_runner.py"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--completed-example", action="store_true")
    options = parser.parse_args()
    spec = importlib.util.spec_from_file_location("gc_runner_review", SOURCE)
    runner = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = runner
    spec.loader.exec_module(runner)
    with tempfile.TemporaryDirectory(prefix="gc-runner-320-review-") as directory:
        runner.STATE_PATH = Path(directory) / "synthetic-state.json"
        runner.RunnerState(
            topic="the Big Bang",
            conversation_title="SYNTHETIC VISUAL REVIEW",
            ai_generated_title="Synthetic Big Bang Review",
            conversation_id="aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee",
            assistant_name="Synthetic legacy assistant",
            developer_name="Synthetic legacy developer",
            enable_dictation="on",
            user_name="Synthetic Researcher",
            asked=[True] * 6 + [False] * 29 if options.completed_example else [False] * 35,
            current_index=6 if options.completed_example else 34,
        ).save(runner.STATE_PATH)
        app = runner.App()
        app.title(runner.APP_WINDOW_TITLE + (" — Completed-button color review" if options.completed_example else " — Synthetic visual review"))
        print("Preview ready: synthetic state only; close the window to finish.", flush=True)
        try:
            app.mainloop()
        finally:
            try:
                app._cancel_scheduled_save()
                app.destroy()
            except runner.tk.TclError:
                pass


if __name__ == "__main__":
    main()
