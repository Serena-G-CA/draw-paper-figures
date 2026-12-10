import copy
import json
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET
from paperfig.narrative import plan,narrative

ROOT=Path(__file__).resolve().parents[1]
NS={"s":"http://www.w3.org/2000/svg"}


class NarrativeTests(unittest.TestCase):
    def setUp(self):
        self.spec=json.loads((ROOT/"benchmark/real_papers/rounds/mattergen-narrative/revised.json").read_text())

    def test_layout_and_missing_evidence(self):
        p=plan(**self.spec)
        panels=p["figure"]["panels"]
        self.assertEqual([x["id"] for x in panels],["xrd","predicted","property","refined"])
        self.assertEqual(panels[1]["size"],panels[3]["size"])
        self.assertEqual([x["letter"] for x in p["audit"]["panels"]],list("abcd"))
        self.assertIn("focal evidence missing",p["audit"]["warnings"][0])
        svg=narrative(**self.spec)
        self.assertEqual(svg.count("Data not supplied"),4)
        self.assertEqual(svg,narrative(**self.spec))

    def test_invalid_layout(self):
        def change(i,**kw):
            s=copy.deepcopy(self.spec)
            s["panels"][i].update(kw)
            return s
        for s in (change(1,cell=[0,1,2,1]),change(1,cell=[3,2,2,1]),
                  change(0,priority="support"),change(2,priority="focus"),
                  change(1,after=["refined"]),change(1,frame="different"),
                  change(1,comparison_group="other"),
                  change(0,evidence="supplied"),
                  change(0,glyphs=[{"kind":"text","at":[5,30],"text":"fake"}])):
            with self.assertRaises(ValueError):
                narrative(**s)

    def test_real_glyphs_and_provenance(self):
        p=self.spec["panels"][0]
        p.update(evidence="supplied",source="user-supplied trace.csv",
                 glyphs=[{"kind":"curve","points":[[10,30],[30,50],[60,35]]}])
        result=plan(**self.spec)
        self.assertEqual(result["audit"]["panels"][0]["source"],"user-supplied trace.csv")
        root=ET.fromstring(narrative(**self.spec))
        self.assertEqual(len(root.findall(".//s:polyline",NS)),1)
        self.assertEqual(root.findall("s:g",NS)[0].get("data-evidence"),"supplied")
        self.assertFalse(result["audit"]["warnings"])

    def test_glyph_bounds(self):
        self.spec["panels"][0].update(evidence="schematic",
               glyphs=[{"kind":"curve","points":[[10,30],[999,50]]}])
        with self.assertRaises(ValueError):
            narrative(**self.spec)
