import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "benchmark" / "real_papers"
ORIGINAL = {"mae", "dp-1", "dp-2", "sam-1", "sam-4", "sam-14",
            "voyager-2", "voyager-4", "openvla-1", "openvla-2",
            "qmix", "af3", "dreamerv3"}
STATUSES = {"pending", "pilot_compared", "partial_pilot_compared", "sequential_pilot_compared"}


class CoverageTests(unittest.TestCase):
    def test_unique_cases(self):
        cases = json.loads((ROOT / "corpus.json").read_text(encoding="utf-8"))
        ids = [c["id"] for c in cases]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(ORIGINAL <= set(ids))

    def test_development_evidence(self):
        cases = json.loads((ROOT / "corpus.json").read_text(encoding="utf-8"))
        for case in cases:
            self.assertEqual(case["split"], "development")
            self.assertIn(case["status"], STATUSES)
            if case["id"] in ORIGINAL:
                self.assertNotEqual(case["status"], "pending")
            if case["status"] != "pending":
                p = (ROOT / case["round"]).resolve()
                self.assertTrue(p.is_relative_to(ROOT))
                self.assertTrue(p.is_file(), case["id"])
            if case["status"] == "partial_pilot_compared":
                self.assertTrue(case.get("remaining"), case["id"])
