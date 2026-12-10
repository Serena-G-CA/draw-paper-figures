import hashlib
from pathlib import Path
import unittest
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1] / "benchmark/real_papers/rounds"

class FrozenVisualTests(unittest.TestCase):
    def test_frozen_dino(self):
        self.assertEqual(hashlib.sha256((ROOT / "dino/baseline.svg").read_bytes()).hexdigest(),
                         "f5693bbf2d2389eb0d7bc2f37f248e9e99be8b08d20eb543756a1acd06d8088a")

    def test_dino_architecture_identity(self):
        root = ET.parse(ROOT / "dino/revised.svg").getroot()
        ops = {e.get("data-operator"): e for e in root.iter() if e.get("data-operator")}
        self.assertEqual(set(ops), {"student", "teacher"})
        for key in ("fill", "stroke", "width", "height", "rx"):
            self.assertEqual(ops["student"].get(key), ops["teacher"].get(key))

    def test_dino_typed_paths(self):
        root = ET.parse(ROOT / "dino/revised.svg").getroot()
        edges = [(e.get("data-source"), e.get("data-target"), e.get("data-kind"), e.get("data-gradient")) for e in root.iter() if e.get("data-kind")]
        self.assertEqual(len(edges), 8)
        self.assertEqual(set(edges), {("x","student","forward",None), ("x","teacher","forward",None), ("student","ps","forward",None), ("teacher","center","forward",None), ("center","pt","forward",None), ("ps","loss","forward",None), ("pt","loss","forward","blocked"), ("student","teacher","parameter",None)})

    def test_frozen_gat(self):
        self.assertEqual(hashlib.sha256((ROOT / "gat/baseline.svg").read_bytes()).hexdigest(),
                         "535bd015db2cb193a61a4d5b4f5bd8c2309d85ed340cb412f5171aaf276917ab")

    def test_gat_head_topology(self):
        root = ET.parse(ROOT / "gat/revised.svg").getroot()
        edges = [e for e in root.iter() if e.get("data-head")]
        self.assertEqual(len(edges), 12)
        patterns = set()
        for k in ("1", "2", "3"):
            selected = [e for e in edges if e.get("data-head") == k]
            self.assertEqual({(e.get("data-source"), e.get("data-target")) for e in selected}, {(j, "i") for j in ("j1", "j2", "j3", "i")})
            styles = {(e.get("stroke"), e.get("stroke-dasharray", "solid")) for e in selected}
            self.assertEqual(len(styles), 1)
            patterns.add(next(iter(styles))[1])
        self.assertEqual(len(patterns), 3)

    def test_gat_shared_layout_and_outputs(self):
        root = ET.parse(ROOT / "gat/revised.svg").getroot()
        nodes = {e.get("data-head-node"): (float(e.get("cx")), float(e.get("cy"))) for e in root.iter() if e.get("data-head-node")}
        self.assertEqual(len(nodes), 12)
        for k in ("1", "2", "3"):
            x, y = nodes[k+":i"]
            self.assertEqual({j: (nodes[k+":"+j][0]-x, nodes[k+":"+j][1]-y) for j in ("j1","j2","j3")}, {"j1":(-29,-33),"j2":(29,-33),"j3":(-29,25)})
        self.assertEqual([e.get("data-output-head") for e in root.iter() if e.get("data-output-head")], ["1","2","3"])
