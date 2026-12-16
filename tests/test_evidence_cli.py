import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from paperfig.cli import main


class EvidenceCommandTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.manuscript = self.root / "method.txt"
        self.manuscript.write_text(
            "The encoder maps each observation to a latent state.\n"
            "The controller selects an action from the latent state.\n",
            encoding="utf-8",
        )
        self.spec = self.root / "figure.json"
        self.base_spec = {
            "version": 1,
            "title": "Evidence audit",
            "caption": "A minimal evidence-audit fixture.",
            "width_pt": 240,
            "direction": "LR",
            "phases": ["method"],
            "nodes": [
                {"id": "observation", "label": "Observation", "role": "input",
                 "phase": "method", "evidence": "L1: The encoder maps each observation to a latent state."},
                {"id": "action", "label": "Action", "role": "output",
                 "phase": "method", "evidence": "L2: The controller selects an action from the latent state."},
            ],
            "edges": [
                {"source": "observation", "target": "action", "label": "latent state",
                 "kind": "data", "evidence": "L1-L2: The encoder maps each observation to a latent state. The controller selects an action from the latent state."}
            ],
            "forbidden_paths": [],
        }
        self.spec.write_text(json.dumps(self.base_spec), encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def invoke(self, strict=False):
        args = ["evidence", str(self.spec), str(self.manuscript)]
        if strict:
            args.append("--strict")
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            status = main(args)
        return status, json.loads(output.getvalue())

    def test_reports_exact_quote_coverage(self):
        status, report = self.invoke(strict=True)
        self.assertEqual(status, 0)
        self.assertEqual(report["checked"], 3)
        self.assertEqual(report["matched"], 3)
        self.assertEqual(report["unmatched"], 0)
        self.assertEqual(report["coverage"], 1.0)

    def test_strict_mode_blocks_unmatched_evidence(self):
        self.base_spec["nodes"][0]["evidence"] = "L1: The encoder predicts a fabricated state."
        self.spec.write_text(json.dumps(self.base_spec), encoding="utf-8")
        status, report = self.invoke(strict=True)
        self.assertEqual(status, 2)
        self.assertEqual(report["unmatched"], 1)
        self.assertEqual(report["coverage"], 2 / 3)

    def test_non_strict_mode_reports_without_blocking(self):
        self.base_spec["nodes"][0]["evidence"] = "Section 2.1, paragraph 3"
        self.spec.write_text(json.dumps(self.base_spec), encoding="utf-8")
        status, report = self.invoke(strict=False)
        self.assertEqual(status, 0)
        self.assertEqual(report["unmatched"], 1)


if __name__ == "__main__":
    unittest.main()
