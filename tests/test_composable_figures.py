import copy
import unittest
from xml.etree import ElementTree as ET
from paperfig.compose import compose, glyphs_for, NS
from paperfig.paired_eval import aggregate, WEIGHTS

def spec():
    return {"version":1,"title":"Illustrative aggregation","caption":"Schematic only.",
            "width_pt":480,"direction":"LR","phases":["encode","merge","readout"],
            "nodes":[{"id":i,"label":label,"role":role,"phase":phase,"evidence":"Author example"}
            for i,label,role,phase in [("a","Input A","input","encode"),("b","Input B","input","encode"),
            ("m","Merge","contribution","merge"),("o","Readout","output","readout")]],
            "edges":[{"source":a,"target":b,"label":"signal","kind":"data","evidence":"Author example"}
            for a,b in [("a","m"),("b","m"),("m","o")]],"forbidden_paths":[]}

DESIGN={"profile":"default","palette":"classic","concepts":{"m":{"label":"Merge","role":"contribution"}}}
GRAMMAR={"a":{"kind":"tensor"},"b":{"kind":"tokens"},"m":{"kind":"operator","operator":"concat"},"o":{"kind":"vector"}}

class ComposeTests(unittest.TestCase):
    def test_native_determinism_and_identity(self):
        s=spec(); original=copy.deepcopy(s)
        svg,audit=compose(s,GRAMMAR,DESIGN)
        self.assertEqual((svg,audit),compose(s,GRAMMAR,DESIGN))
        self.assertEqual(s,original)
        root=ET.fromstring(svg)
        groups=root.findall(".//{"+NS+"}g")
        self.assertEqual({g.get("data-node") for g in groups if g.get("data-node")}, {"a","b","m","o"})
        self.assertEqual([(g.get("data-source"),g.get("data-target")) for g in groups if g.get("data-edge") is not None],
                         [("a","m"),("b","m"),("m","o")])
        self.assertEqual(len(audit["candidates"]),6)
        self.assertEqual(audit["candidates"][audit["selected"]]["status"],"evaluated")
        self.assertTrue(audit["manual_review_required"])
    def test_unknown_and_inconsistent(self):
        with self.assertRaises(ValueError): glyphs_for(spec(),{"unknown":{"kind":"matrix"}},DESIGN)
        d=copy.deepcopy(DESIGN);d["concepts"]["m"]["role"]="process"
        with self.assertRaises(ValueError): compose(spec(),GRAMMAR,d)
    def test_palette_changes_paint_not_selected_geometry(self):
        svg,a=compose(spec(),GRAMMAR,DESIGN)
        d=copy.deepcopy(DESIGN);d["palette"]="classic:input=sky"
        other,b=compose(spec(),GRAMMAR,d)
        self.assertNotEqual(svg,other)
        self.assertEqual(a["spec_sha256"],b["spec_sha256"])
        self.assertEqual(a["candidates"][a["selected"]]["direction"],b["candidates"][b["selected"]]["direction"])

class BenchmarkTests(unittest.TestCase):
    def record(self):
        arm={"ratings":dict.fromkeys(WEIGHTS,3),"hard_failure":False}
        return {"paper_family":"external-1","split":"held-out","frozen_before_reveal":True,
                "budget":{"model":"fixture","tokens":100,"seconds":20,"tools":[]},
                "reviewers":[{"id":i,"baseline":copy.deepcopy(arm),"skill":copy.deepcopy(arm)} for i in ("a","b")]}
    def test_paired_and_failure(self):
        r=self.record()
        self.assertEqual(aggregate([r],set())["mean_delta_complete_pairs"],0)
        r["reviewers"][0]["skill"]["hard_failure"]=True
        a=aggregate([r],set())
        self.assertIsNone(a["mean_delta_complete_pairs"])
        self.assertEqual(a["hard_failures"]["skill"],1)
    def test_leakage_and_missing(self):
        r=self.record()
        with self.assertRaises(ValueError): aggregate([r],{"external-1"})
        with self.assertRaises(ValueError): aggregate([r,r],set())
        r["reviewers"][1]["skill"]["ratings"].pop("accuracy")
        with self.assertRaises(ValueError): aggregate([r],set())
