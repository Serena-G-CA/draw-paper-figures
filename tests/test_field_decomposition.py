import unittest
import base64
from xml.etree import ElementTree as ET
from paperfig.field_decomposition import fields, render, color, registered_fields, background_uri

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

    def test_supplied_scores_and_zero_scale(self):
        zero = [[0]*3 for _ in range(3)]
        data = dict(distance=zero, direction=zero, semantics=zero, query=[2, 0])
        n, rows, query = registered_fields(**data)
        self.assertEqual((n, query), (3, (2, 0)))
        self.assertEqual(rows, [(0, 0, 0, 0)]*9)
        root = ET.fromstring(render(data=data))
        outlines = [r for r in root.iter() if r.get("stroke") == "#25282B"]
        self.assertEqual(len(outlines), 4)
        self.assertTrue(all(r.get("y") == "20.000000" for r in outlines))
        self.assertIn("Supplied scores (unverified)", render(data=data))

    def test_invalid_data(self):
        zero = [[0]*3 for _ in range(3)]
        for bad in ([[0]], [[float("nan")]*3]*3, [[True]*3]*3):
            with self.assertRaises(ValueError):
                registered_fields(zero, zero, bad, [0, 0])
        with self.assertRaises(ValueError):
            registered_fields(zero, zero, zero, [3, 0])

    def test_registered_background(self):
        png = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+aWuoAAAAASUVORK5CYII=")
        zero = [[0]*3 for _ in range(3)]
        data = dict(distance=zero, direction=zero, semantics=zero, query=[1, 1])
        root = ET.fromstring(render(data=data, background=png, opacity=.5))
        ns = "{http://www.w3.org/2000/svg}"
        images = list(root.iter(ns+"image"))
        self.assertEqual(len(images), 4)
        self.assertEqual(len({e.get("href") for e in images}), 1)
        self.assertTrue(all(e.get("width") == "100" and e.get("y") == "20" for e in images))
        self.assertEqual(sum(e.get("fill-opacity") == "0.5" for e in root.iter(ns+"rect")), 36)
        for invalid in (b"bad", b""):
            with self.assertRaises(ValueError):
                render(data=data, background=invalid)
        with self.assertRaises(ValueError):
            render(background=png)
        with self.assertRaises(ValueError):
            render(data=data, background=png, opacity=0)

    def test_background_requires_complete_png_validation(self):
        png = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+aWuoAAAAASUVORK5CYII=")
        self.assertTrue(background_uri(png).startswith("data:image/png;base64,"))
        damaged = bytearray(png)
        damaged[29] ^= 1
        for invalid in (bytes(damaged), png[:-12], png + b"trailing"):
            with self.assertRaises(ValueError):
                background_uri(invalid)
