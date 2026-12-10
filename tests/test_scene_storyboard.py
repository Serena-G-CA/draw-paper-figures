import copy
import json
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET
from paperfig.scene_storyboard import specification, storyboard

ROOT=Path(__file__).resolve().parents[1]
NS={"s":"http://www.w3.org/2000/svg"}


class SceneTests(unittest.TestCase):
    def setUp(self):
        self.spec=json.loads((ROOT/"benchmark/real_papers/rounds/mobile-aloha/revised.json").read_text())

    def test_shared_scene_and_causal_history(self):
        panels=specification(**self.spec)["panels"]
        self.assertEqual([p["evidence"] for p in panels],["missing","missing"]+["schematic"]*3)
        frames=panels[2:]
        self.assertTrue(all(p["glyphs"][:3]==frames[0]["glyphs"][:3] for p in frames))
        histories=[[g for g in p["glyphs"] if g["kind"]=="curve"] for p in frames]
        self.assertEqual(histories[0],[])
        self.assertEqual([len(h[0]["points"]) for h in histories[1:]],[2,3])
        self.assertEqual(histories[1][0]["points"],histories[2][0]["points"][:2])
        self.assertEqual([p["title"] for p in frames],["step = 0","step = 1","step = 2"])

    def test_render(self):
        src=storyboard(**self.spec)
        root=ET.fromstring(src)
        self.assertEqual(len(root.findall("s:g",NS)),5)
        self.assertEqual(len(root.findall(".//s:image",NS)),0)
        self.assertEqual(src,storyboard(**self.spec))
        self.assertEqual(src.count("Data not supplied"),2)

    def test_invalid(self):
        mutations=[lambda s:s.update(evidence="supplied"),
                   lambda s:s["frames"][1].update(time=0),
                   lambda s:s["frames"][1]["poses"].clear(),
                   lambda s:s["frames"][1]["poses"].update(R=[0,10,0]),
                   lambda s:s["frames"][1]["poses"].update(R=[30,30,True]),
                   lambda s:s["frames"][1].update(time=.5),
                   lambda s:s["tracks"].append(copy.deepcopy(s["tracks"][0]))]
        for mutate in mutations:
            s=copy.deepcopy(self.spec)
            mutate(s)
            with self.assertRaises(ValueError):
                storyboard(**s)

    def test_supplied_provenance_required_and_multitrack(self):
        self.spec.update(evidence="supplied",source="user trajectory.csv",time_unit="s")
        self.spec["tracks"].append({"id":"B","role":"warning","radius":3})
        for i,frame in enumerate(self.spec["frames"]):
            frame["poses"]["B"]=[20+i*2,45,90]
        panels=specification(**self.spec)["panels"][2:]
        self.assertTrue(all(p["source"]=="user trajectory.csv" for p in panels))
        self.assertEqual(len([g for g in panels[-1]["glyphs"] if g["kind"]=="curve"]),2)
        self.assertIn("t = 2 s",storyboard(**self.spec))
