import copy
import json
import tempfile
import unittest
from pathlib import Path
from paperfig.design_system import audit

ROOT=Path(__file__).resolve().parents[1]/"benchmark/real_papers/rounds/gencast-style/"


class DesignSystemTests(unittest.TestCase):
    def setUp(self):
        self.spec=json.loads((ROOT/"design.json").read_text())

    def test_consistency(self):
        result=audit(**self.spec,directory=ROOT)
        self.assertEqual(result["status"],"clear",result)
        self.assertEqual(result["figures"][0]["entities"],["gencast"])
        self.assertEqual(result["figures"][1]["entities"],["ens","gencast"])

    def test_mutations(self):
        svg=(ROOT/"skill.svg").read_text()
        for old,new,expected in (
            ("#416990","#A05250","stroke color mismatch"),
            ("GenCast</text>","Other</text>","canonical label mismatch"),
            ('stroke-width="1.2"','stroke-width="2"',"stroke mismatch"),
            ('stroke-dasharray="4 2"','stroke-dasharray="none"',"line pattern mismatch"),
            ('data-entity="gencast"','data-entity="unknown"',"undeclared entity"),
            ('font-size="7"','font-size="3"',"effective size")):
            with tempfile.TemporaryDirectory() as d:
                d=Path(d)
                (d/"forecast.svg").write_text((ROOT/"forecast.svg").read_text())
                (d/"skill.svg").write_text(svg.replace(old,new))
                result=audit(**self.spec,directory=d)
                self.assertEqual(result["status"],"fail")
                self.assertTrue(any(expected in e for e in result["errors"]),result)

    def test_scale_namespace_and_paths(self):
        self.spec["figures"][1]["scales"]=["skill"]
        self.assertEqual(audit(**self.spec,directory=ROOT)["status"],"review")
        self.spec["figures"][1]["scales"]=["gencast"]
        self.assertEqual(audit(**self.spec,directory=ROOT)["status"],"fail")
        self.spec["figures"][1]["svg"]="../outside.svg"
        with self.assertRaises(ValueError):
            audit(**self.spec,directory=ROOT)

    def test_insertion_size(self):
        self.spec["figures"][1]["insertion_width_pt"]=120
        self.assertEqual(audit(**self.spec,directory=ROOT)["status"],"fail")
