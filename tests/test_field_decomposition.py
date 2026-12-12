import unittest
from xml.etree import ElementTree as ET
from paperfig.field_decomposition import fields, render, color

class FieldDecompositionTests(unittest.TestCase):
    def test_additivity_and_query(self):
        rows, q = fields(9)
        self.assertEqual(len(rows), 81)
        for total, distance, direction, semantics in rows:
            self.assertAlmostEqual(total, distance+direction+semantics)
            self.assertLessEqual(distance, 0)
        self.assertEqual(rows[q*9+q][1:3], (0, 0))
    def test_svg(self):
        root = ET.fromstring(render())
        ns = "{http://www.w3.org/2000/svg}"
        outlines = [r for r in root.iter(ns+"rect") if r.get("stroke") == "#25282B"]
        self.assertEqual(len(outlines), 4)
        self.assertEqual(len({r.get("y") for r in outlines}), 1)
        self.assertEqual(color(0, 1), "#f7f7f7")
        self.assertNotEqual(color(-1, 1), color(1, 1))
        self.assertIn("Illustrative fields", render())
    def test_invalid_grid(self):
        for n in (0, 4, 23, True, 3.5):
            with self.assertRaises(ValueError):
                fields(n)
