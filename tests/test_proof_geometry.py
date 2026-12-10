import json
import math
import unittest
from pathlib import Path
from statistics import NormalDist
from xml.etree import ElementTree as ET
from paperfig.proof_geometry import halfspace_witness, specification, smoothing_figure
from paperfig.panels import render

NS = {"s": "http://www.w3.org/2000/svg"}
ROOT = Path(__file__).resolve().parents[1]


class ProofGeometryTests(unittest.TestCase):
    def test_strict_boundary_and_witness(self):
        for delta, state in ((.75, "inside"), (1., "boundary"), (1.5, "outside")):
            r = halfspace_witness(1., 1., delta)
            self.assertEqual(r["status"], state)
            self.assertAlmostEqual(r["p_a"], NormalDist().cdf(1))
            self.assertAlmostEqual(r["q_a"], NormalDist().cdf(1-delta))
        self.assertGreater(halfspace_witness(1, 1, .75)["q_a"], .5)
        self.assertEqual(halfspace_witness(1, 1, 1)["q_a"], .5)
        self.assertLess(halfspace_witness(1, 1, 1.5)["q_a"], .5)
        self.assertAlmostEqual(halfspace_witness(2, 2, 3)["q_a"],
                               halfspace_witness(1, 1, 1.5)["q_a"])

    def test_matched_geometry_and_region_containment(self):
        a, b, _ = specification()["panels"]
        self.assertEqual(a["size"], b["size"])
        self.assertEqual(a["glyphs"][2:12], b["glyphs"][2:12])
        curve = a["glyphs"][0]["rings"][0][1:-1]
        line = b["glyphs"][0]["rings"][0][1:-1]
        self.assertTrue(all(p[0] >= q[0] and p[1] == q[1] for p, q in zip(curve, line)))
        self.assertEqual(len({p[0] for p in line}), 1)

    def test_fixture(self):
        p = ROOT / "benchmark/real_papers/rounds/smoothing-proof/revised.json"
        src = smoothing_figure(**json.loads(p.read_text()))
        root = ET.fromstring(src)
        groups = root.findall("s:g", NS)
        self.assertEqual(len(groups), 3)
        for g in groups[:2]:
            self.assertEqual(len(g.findall("s:polyline[@stroke-dasharray]", NS)), 4)
            self.assertEqual(len(g.findall("s:path[@fill-rule]", NS)), 2)
        self.assertIn("not every classifier", src)
        self.assertEqual(src, smoothing_figure(**json.loads(p.read_text())))
        self.assertIn("tie; no class guarantee", smoothing_figure(displacement=1))

    def test_invalid(self):
        for args in ((0, 1, 1), (1, -1, 1), (1, 1, math.inf), (True, 1, 1)):
            with self.assertRaises(ValueError):
                halfspace_witness(*args)
        with self.assertRaises(ValueError):
            specification(displacement=10)
        s = specification()
        s["panels"][0]["glyphs"][2]["style"] = "unknown"
        with self.assertRaises(ValueError):
            render(**s)
