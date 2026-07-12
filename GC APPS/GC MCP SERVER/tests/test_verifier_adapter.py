from __future__ import annotations

import hashlib
import tempfile
import unittest
from pathlib import Path

from gc_mcp_server.verifier_adapter import verify_transcript


class VerifierAdapterTests(unittest.TestCase):
    def test_propagates_verifier_source_sha256(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            transcript = root / "sample.md"
            transcript.write_text("## USER\nWhat is x?", encoding="utf-8")
            expected_sha256 = hashlib.sha256(transcript.read_bytes()).hexdigest()

            verifier = root / "fake_verifier.py"
            verifier.write_text(
                """
import hashlib
from pathlib import Path
from types import SimpleNamespace

def analyze_file(path):
    source = Path(path)
    return SimpleNamespace(
        filename=source.name,
        path=str(source.resolve()),
        source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        pass_status=False,
        user_count=1,
        assistant_count=0,
        is_35x35=False,
        alternation_ok=False,
        prompt_35_present=False,
        summary_request_present=False,
        fail_reasons=["sample"],
        warnings=[],
        prompt_stem_results=[],
        timestamp_diagnostic={},
        insights={},
    )
""".strip(),
                encoding="utf-8",
            )

            result = verify_transcript(transcript, verifier)
            self.assertEqual(result["source_sha256"], expected_sha256)


if __name__ == "__main__":
    unittest.main()
