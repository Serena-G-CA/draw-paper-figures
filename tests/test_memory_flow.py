import unittest
from pathlib import Path
from paperfig.memory_flow import audit

FIXTURE = Path(__file__).resolve().parents[1] / "benchmark/real_papers/voyager_memory.svg"


class MemoryFlowTests(unittest.TestCase):
    def setUp(self):
        self.svg = FIXTURE.read_text(encoding="utf-8")

    def test_valid(self):
        self.assertEqual((audit(self.svg)["roles"], audit(self.svg)["edges"]), (10, 10))

    def test_payload_mutations(self):
        for old, new in [
            ('data-source="keyenc" data-target="store" data-payload="key"', 'data-source="program" data-target="store" data-payload="key"'),
            ('data-payload="verified_value"', 'data-payload="unverified_value"'),
            ('data-source="feedback" data-target="context"', 'data-source="feedback" data-target="store"'),
            ('data-source="queryenc" data-target="store"', 'data-source="store" data-target="queryenc"'),
            ('data-payload="retrieve_values"', 'data-payload="retrieve_keys"'),
            ('data-memory-role="key_encoder"', 'data-memory-role="query_encoder"'),
            ('data-target="results"', 'data-target="absent"'),
            ('data-payload="query"', 'data-other="query"'),
        ]:
            with self.subTest(old=old), self.assertRaises(ValueError):
                self.assertIn(old, self.svg)
                audit(self.svg.replace(old, new, 1))

    def test_duplicate_edge(self):
        duplicate = '<path data-source="program" data-target="description" data-payload="describe"/>'
        with self.assertRaisesRegex(ValueError, "duplicate"):
            audit(self.svg.replace("</svg>", duplicate + "</svg>"))

    def test_label_independent_transfer(self):
        renamed = self.svg.replace('="program"', '="artifact"').replace("Verified", "Approved")
        # Role metadata remains semantic; change IDs and edge endpoints only.
        renamed = renamed.replace('data-memory-role="artifact"', 'data-memory-role="program"')
        self.assertEqual(audit(renamed), audit(self.svg))


if __name__ == "__main__":
    unittest.main()
