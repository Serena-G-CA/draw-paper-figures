import hashlib
from pathlib import Path
import unittest
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1] / "benchmark/real_papers/rounds/simsiam"

class SimSiamFixtureTests(unittest.TestCase):
    def test_frozen_source(self):
        self.assertEqual(hashlib.sha256((ROOT / "baseline.svg").read_bytes()).hexdigest(),
                         "e546faba051592cae4690407e05a4a81504cd096ef74a6c4f251a91336c97006")

    def test_operator_roles_and_gradient(self):
        root = ET.parse(ROOT / "revised.svg").getroot()
        ops = {e.get("data-operator"): e for e in root.iter() if e.get("data-operator")}
        self.assertEqual(set(ops), {"encoder1", "encoder2", "predictor"})
        for key in ("fill", "stroke", "width", "height"):
            self.assertEqual(ops["encoder1"].get(key), ops["encoder2"].get(key))
        self.assertEqual(sum(e.get("data-forward") == "target" for e in root.iter()), 1)
        self.assertEqual(sum(e.get("data-gradient") == "blocked" for e in root.iter()), 1)
