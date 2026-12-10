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

class AttentionTransferTests(unittest.TestCase):
    def test_same_cardinality_but_distinct_group_geometry(self):
        from paperfig.window_geometry import attention_groups
        for n,size in ((6,3),(8,4),(12,4)):
            block = attention_groups(n,size,"block")
            grid = attention_groups(n,size,"grid")
            for groups in (block,grid):
                self.assertEqual(len(groups),(n//size)**2)
                self.assertTrue(all(len(g)==size**2 for g in groups))
                cells = [xy for group in groups for xy in group]
                self.assertEqual(len(cells),n*n)
                self.assertEqual(set(cells),{(x,y) for y in range(n) for x in range(n)})
            self.assertEqual(block[0][1],(1,0))
            self.assertEqual(grid[0][1],(n//size,0))

    def test_render_group_identity_and_coordinate_alignment(self):
        from paperfig.window_geometry import render_attention
        root = ET.fromstring(render_attention())
        panels = [e for e in root.iter() if e.get("data-panel")]
        self.assertEqual(len(panels),2)
        cells = lambda panel: {e.get("data-cell"):(e.get("x"),e.get("y"),e.get("data-group")) for e in panel if e.get("data-cell")}
        a,b = map(cells,panels)
        self.assertEqual({k:v[:2] for k,v in a.items()},{k:v[:2] for k,v in b.items()})
        for panel in (a,b):
            self.assertEqual(sorted(sum(v[2]==str(i) for v in panel.values()) for i in range(4)),[9]*4)
        self.assertEqual(a["0,0"][2],a["1,0"][2])
        self.assertNotEqual(b["0,0"][2],b["1,0"][2])
        self.assertEqual(b["0,0"][2],b["2,0"][2])

    def test_invalid_transfer_inputs(self):
        from paperfig.window_geometry import attention_groups,render_attention
        for args in ((7,3,"grid"),(6,3,"other"),(6,0,"block")):
            with self.assertRaises(ValueError):
                attention_groups(*args)
        with self.assertRaises(ValueError):
            render_attention(12,3)
