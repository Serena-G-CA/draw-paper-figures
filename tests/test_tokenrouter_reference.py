import hashlib
import json
from pathlib import Path
import unittest
from paperfig.schedule_timeline import render

ROOT = Path(__file__).resolve().parents[1] / "benchmark" / "real_papers" / "rounds" / "tokenrouter"


class TokenRouterReferenceTests(unittest.TestCase):
    def test_reference_render_is_reproducible(self):
        spec_path = ROOT / "reference-transcription.json"
        spec = json.loads(spec_path.read_text(encoding="utf-8"))
        svg = render(**spec)
        self.assertEqual(hashlib.sha256(spec_path.read_bytes()).hexdigest(),
                         "7d3c41c89ba6a0379a25ba84b4e133dfb53ba2a7f1a04833b08c3b547b353ee7")
        self.assertEqual(hashlib.sha256(svg.encode()).hexdigest(),
                         "d90a9234e2ef57195d2d17c63a73cb2b541933cc5abea7db33c8d0a9271a0660")
        self.assertEqual(svg.count('data-event="true"'), 60)
        self.assertEqual(svg.count("data-label="), 60)
        self.assertEqual(svg.count("avg latency ="), 4)
        self.assertIn("avg latency = 13.00", svg)
        self.assertIn("time (SLM batch units)", svg)

    def test_gap_ledger_has_explicit_limits_and_transfer_rule(self):
        ledger = json.loads((ROOT / "gap-ledger.json").read_text(encoding="utf-8"))
        self.assertEqual(ledger["comparison_mode"], "post_reveal_development")
        self.assertFalse(ledger["reference"]["original_pixels_stored"])
        self.assertTrue(ledger["remaining_gaps"])
        self.assertIn("different paper family", ledger["transfer_rule"])
        self.assertGreaterEqual(len(ledger["gaps"]), 4)


if __name__ == "__main__":
    unittest.main()
