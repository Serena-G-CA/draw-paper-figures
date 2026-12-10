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
