import unittest
from xml.etree import ElementTree as ET
from paperfig.window_geometry import edges, regions, render


class WindowGeometryTests(unittest.TestCase):
    def test_partitions_cover_each_cell_once(self):
        for n, w, s in [(6,3,1), (8,4,2), (7,3,2), (12,5,4)]:
            for shift in (0,s):
                rr = regions(n,w,shift)
                cells = [(x,y) for x0,y0,x1,y1 in rr for y in range(y0,y1) for x in range(x0,x1)]
                self.assertEqual(len(cells), n*n)
                self.assertEqual(set(cells), {(x,y) for x in range(n) for y in range(n)})
                self.assertTrue(all(x1-x0 <= w and y1-y0 <= w for x0,y0,x1,y1 in rr))

    def test_stable_geometry_and_crossing(self):
        root = ET.fromstring(render())
        panels = [e for e in root.iter() if e.get("data-panel")]
        self.assertEqual(len(panels), 2)
        cells = lambda p: [(e.get("data-cell"),e.get("x"),e.get("y"),e.get("fill"))
                           for e in p if e.get("data-cell")]
        self.assertEqual(cells(panels[0]), cells(panels[1]))
        self.assertEqual(len(cells(panels[0])), 36)
        self.assertEqual(len([e for e in panels[0] if e.get("data-window")]),4)
        self.assertEqual(len([e for e in panels[1] if e.get("data-window")]),9)
        self.assertTrue(any(e.get("data-prior-regions") == "4" for e in panels[1]))
        self.assertTrue(all(e.get("data-prior-regions") == "1" for e in panels[0]
                            if e.get("data-window")))

    def test_invalid(self):
        for args in [(6,3,0),(6,3,3),(3,2,1),(13,4,1),(6,4,1),(6,2,-1),(6.0,2,1)]:
            with self.assertRaises(ValueError):
                render(*args)
