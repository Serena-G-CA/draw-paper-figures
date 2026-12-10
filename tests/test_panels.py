import json
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET
from paperfig.panels import render

ROOT = Path(__file__).resolve().parents[1]
NS = {"s": "http://www.w3.org/2000/svg"}


class PanelTests(unittest.TestCase):
    def test_statistical_fixture(self):
        p = ROOT / "benchmark/real_papers/rounds/conformal-risk/revised.json"
        source = render(**json.loads(p.read_text()))
        root = ET.fromstring(source)
        groups = root.findall("s:g", NS)
        self.assertEqual([g.get("data-evidence") for g in groups], ["schematic", "missing", "missing"])
        self.assertIn("Data not supplied", source)

    def test_composition(self):
        panel = {"id": "a", "at": [0, 0], "size": [100, 100], "title": "A",
                 "evidence": "schematic", "glyphs": [
                    {"kind": "matrix", "at": [2, 16], "size": [20, 20], "cells": [["input", "warning"]]},
                    {"kind": "graph", "points": [[30, 30], [40, 40]], "edges": [[0, 1]]},
                    {"kind": "trajectory", "points": [[50, 50], [60, 60]]},
                    {"kind": "ellipse", "at": [70, 20], "size": [10, 20]}]}
        svg = ET.fromstring(render("A", 100, 100, [panel]))
        self.assertEqual(len(svg.findall(".//s:line", NS)), 2)
        self.assertEqual(len(svg.findall(".//s:ellipse", NS)), 1)
        for patch in [{"evidence": "missing"}, {"evidence": "supplied"}, {"at": [10, 0]}]:
            with self.assertRaises(ValueError):
                render("A", 100, 100, [dict(panel, **patch)])
        with self.assertRaises(ValueError):
            render("A", 100, 100, [panel, panel])

    def test_neural_ode_fixture(self):
        p = ROOT / "benchmark/real_papers/rounds/neural-ode/revised.json"
        spec = json.loads(p.read_text())
        self.assertEqual(spec["panels"][0]["size"], spec["panels"][1]["size"])
        root = ET.fromstring(render(**spec))
        groups = root.findall("s:g", NS)
        self.assertEqual([len(g.findall("s:circle", NS)) for g in groups], [15, 14])
        self.assertEqual(len(groups[0].findall("s:line", NS)), 0)
        self.assertEqual(len(groups[1].findall("s:line", NS)), 24)

    def test_curve_marks_and_vectors(self):
        panel = {"id": "a", "at": [0, 0], "size": [100, 100],
                 "title": "A", "evidence": "schematic"}
        curve = {"kind": "curve", "points": [[10, 20], [30, 40], [50, 60]], "marks": [0, 2]}
        root = ET.fromstring(render("A", 100, 100, [dict(panel, glyphs=[curve])]))
        self.assertEqual([e.get("data-mark") for e in root.findall(".//s:circle", NS)], ["0", "2"])
        for marks in ([0, 0], [3], [-1], [True]):
            with self.assertRaises(ValueError):
                render("A", 100, 100, [dict(panel, glyphs=[dict(curve, marks=marks)])])
        for to in ([10, 20], [101, 20]):
            with self.assertRaises(ValueError):
                render("A", 100, 100, [dict(panel, glyphs=[{"kind": "vector", "at": [10, 20], "to": to}])])

    def test_constraint_region_fixture(self):
        p = ROOT / "benchmark/real_papers/rounds/cbf/revised.json"
        root = ET.fromstring(render(**json.loads(p.read_text())))
        path = root.find(".//s:path[@fill-rule='evenodd']", NS)
        self.assertIsNotNone(path)
        self.assertEqual(path.get("d").count(" Z"), 2)

    def test_region_validation(self):
        panel = {"id": "a", "at": [0, 0], "size": [100, 100],
                 "title": "Region", "evidence": "schematic"}
        for rings in ([], [[[1, 1], [2, 2], [3, 3]]],
                      [[[1, 1], [20, 2], [101, 3]]]):
            with self.assertRaises(ValueError):
                render("A", 100, 100, [dict(panel, glyphs=[{"kind": "region", "rings": rings}])])
