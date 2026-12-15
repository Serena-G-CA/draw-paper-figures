import json
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET
from paperfig.panels import render

NS = {"s": "http://www.w3.org/2000/svg"}
ROOT = Path(__file__).resolve().parents[1]


class SpatialTests(unittest.TestCase):
    def scene(self, **patch):
        glyph = {"kind": "spatial", "at": [30, 40], "scale": 2,
                 "entities": [{"id": "chain", "role": "input",
                               "points": [[1, 2, 3], [1, 2, -3], [4, 0, 0]],
                               "edges": [[0, 2]]}]}
        glyph.update(patch)
        return render("Projection", 100, 100, [{"id": "p", "at": [0, 0],
                      "size": [100, 100], "title": "P", "evidence": "schematic",
                      "glyphs": [glyph]}])

    def test_projection_and_depth(self):
        root = ET.fromstring(self.scene())
        scene = root.find(".//s:g[@data-projection]", NS)
        points = scene.findall("s:circle", NS)
        self.assertEqual([p.get("data-point") for p in points], ["1", "2", "0"])
        self.assertEqual((points[0].get("cx"), points[0].get("cy")), ("32", "36"))
        self.assertEqual(points[0].get("data-entity"), "chain")
        self.assertEqual(self.scene(), self.scene())

    def test_reject_invalid(self):
        e = {"id": "chain", "role": "input", "points": [[0, 0, 0], [1, 1, 1]],
             "edges": [[0, 1]]}
        for patch in ({"scale": 0}, {"scale": float("nan")}, {"at": [0, 0]},
                      {"entities": [e, e]}, {"entities": [dict(e, edges=[[0, 2]])]},
                      {"entities": [dict(e, edges=[[0, 1], [1, 0]])]},
                      {"entities": [dict(e, edges=[[0, 0]])]},
                      {"entities": [dict(e, points=[[1, 1, True]])]}):
            with self.assertRaises(ValueError):
                self.scene(**patch)

    def test_af3_fixture_and_missing_evidence(self):
        p = ROOT / "benchmark/real_papers/rounds/af3-spatial/revised.json"
        spec = json.loads(p.read_text())
        svg = ET.fromstring(render(**spec))
        self.assertEqual([g.get("data-evidence") for g in svg.findall("s:g", NS)],
                         ["schematic", "schematic", "missing", "schematic"])
        scenes = svg.findall(".//s:g[@data-projection]", NS)
        self.assertEqual(len(scenes), 2)
        self.assertEqual([g.get("data-scale") for g in scenes], ["8", "8"])
        self.assertTrue(all(g.findall("s:line", NS) for g in scenes))
        self.assertIn("Data not supplied", ET.tostring(svg, encoding="unicode"))

    def test_projected_faces(self):
        entity = {"id":"part","role":"input","points":[[0,0,0],[4,0,0],[4,4,0],[0,4,0]],
                  "faces":[[0,1,2,3]]}
        root = ET.fromstring(self.scene(entities=[entity]))
        face = root.find(".//s:polygon", NS)
        self.assertEqual(face.get("points"),"30,40 38,40 38,32 30,32")
        self.assertEqual(face.get("data_entity",face.get("data-entity")),"part")
        self.assertFalse(root.findall(".//s:circle",NS))
        for indices in ([0,1,4],[0,0,1],[True,1,2]):
            with self.assertRaises(ValueError):
                self.scene(entities=[dict(entity,faces=[indices])])

    def test_revolute_joint_transform(self):
        entity = {"id":"door","role":"contribution",
                  "points":[[1,0,0],[0,1,0],[0,0,0]],
                  "joint":{"type":"revolute","pivot":[0,0,0],"axis":[0,0,1],
                           "angle":1.5707963267948966}}
        root = ET.fromstring(self.scene(entities=[entity]))
        points = {int(p.get("data-point")):p for p in root.findall(".//s:circle",NS)}
        self.assertAlmostEqual(float(points[0].get("cx")),30,places=8)
        self.assertAlmostEqual(float(points[0].get("cy")),38,places=8)
        self.assertAlmostEqual(float(points[1].get("cx")),28,places=8)
        self.assertAlmostEqual(float(points[1].get("cy")),40,places=8)
        self.assertEqual(points[2].get("data-motion"),"revolute")

    def test_prismatic_joint_transform(self):
        entity = {"id":"drawer","role":"contribution","points":[[1,0,0],[0,0,0]],
                  "joint":{"type":"prismatic","pivot":[0,0,0],"axis":[0,1,0],
                           "distance":2}}
        root = ET.fromstring(self.scene(entities=[entity]))
        points = {int(p.get("data-point")):p for p in root.findall(".//s:circle",NS)}
        self.assertEqual((float(points[0].get("cx")),float(points[0].get("cy"))),(32,36))
        self.assertEqual(points[0].get("data-motion"),"prismatic")

    def test_invalid_joint_parameters(self):
        base = {"id":"part","role":"input","points":[[1,0,0],[0,1,0]]}
        invalid = [
            {"type":"revolute","pivot":[0,0,0],"axis":[0,0,0],"angle":1},
            {"type":"revolute","pivot":[0,0],"axis":[0,0,1],"angle":1},
            {"type":"revolute","pivot":[0,0,0],"axis":[0,0,1],"angle":float("nan")},
            {"type":"prismatic","pivot":[0,0,0],"axis":[0,0,1]},
            {"type":"unknown","pivot":[0,0,0],"axis":[0,0,1],"angle":1},
        ]
        for joint in invalid:
            with self.subTest(joint=joint), self.assertRaises(ValueError):
                self.scene(entities=[dict(base,joint=joint)])

    def test_hierarchical_motion(self):
        parent = {"id":"base","role":"input","points":[[0,0,0]],
                  "joint":{"type":"revolute","pivot":[0,0,0],"axis":[0,0,1],
                           "angle":1.5707963267948966}}
        child = {"id":"tip","role":"contribution","points":[[1,0,0]],"parent":"base",
                 "joint":{"type":"prismatic","pivot":[0,0,0],"axis":[1,0,0],"distance":2}}
        root = ET.fromstring(self.scene(entities=[child,parent]))
        tip = root.find(".//s:circle[@data-entity='tip']",NS)
        self.assertAlmostEqual(float(tip.get("cx")),30)
        self.assertAlmostEqual(float(tip.get("cy")),34)
        self.assertEqual(tip.get("data-parent"),"base")
        for bad in (dict(parent,parent="tip"),dict(parent,parent="base"),dict(parent,parent="absent")):
            with self.assertRaises(ValueError):
                self.scene(entities=[child,bad])
