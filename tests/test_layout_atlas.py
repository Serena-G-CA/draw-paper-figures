import copy
import shutil
import tempfile
import unittest
from pathlib import Path
from paperfig.atlas import load_atlas, search_atlas
from paperfig.core import compile_dot, read_spec
from paperfig.cli import render
from paperfig.layout import candidate_settings, score_candidate
from paperfig.publication import options

ROOT = Path(__file__).resolve().parents[1]

class LayoutAtlasTests(unittest.TestCase):
    def test_candidates(self):
        self.assertEqual(candidate_settings("LR","fixed"),[("LR","normal")])
        self.assertEqual(len(set(candidate_settings("LR","auto"))),6)
        self.assertEqual(candidate_settings("TB","auto-fixed-direction"),[( "TB", s) for s in ("normal","compact","spacious")])
        with self.assertRaises(ValueError):
            candidate_settings("TB","bad")

    def test_composition_review_is_advisory(self):
        from paperfig.quality import composition_review, overlap
        self.assertIsNone(composition_review([])["similar_node_area_fraction"])
        self.assertEqual(composition_review([(0,0,10,10),(10,0,20,10),(0,0,30,10)])["similar_node_area_fraction"],.667)
        self.assertTrue(overlap((0,0,10,10),(8,8,12,12)))
        self.assertFalse(overlap((0,0,10,10),(9,9,12,12)))

    @unittest.skipUnless(shutil.which("dot"), "Graphviz unavailable")
    def test_selected_graph_reused(self):
        from paperfig.layout import select_layout
        from unittest.mock import patch
        from paperfig import layout
        spec = read_spec(ROOT/"examples/independent-audit.json")
        with tempfile.TemporaryDirectory() as tmp:
            result = {}
            with patch.object(layout, "graphviz_json", wraps=layout.graphviz_json) as call:
                select_layout(spec, options(), shutil.which("dot"), Path(tmp), "fixed", graph_out=result)
                self.assertEqual(call.call_count,1)
            self.assertIn("bb",result["graph"])

    def test_score(self):
        typo = {"errors":[],"warnings":[]}
        good = {"status":"estimated","possible_overlaps":[],"possible_outside":[]}
        overlap = dict(good,possible_overlaps=[["a","b"]])
        self.assertLess(score_candidate(typo,good,300,0),score_candidate(typo,overlap,100,1))
        self.assertLess(score_candidate(typo,good,300,0),score_candidate(typo,{"status":"unavailable"},100,1))

    def test_score_prefers_readable_labels(self):
        t = {"errors":["small"],"warnings":[],"size_violation_pt":1.0}
        g = {"status":"estimated","edge_crossings":{"status":"estimated","pairs":[]}}
        self.assertLess(score_candidate(t,g,300,0),
                        score_candidate(dict(t,size_violation_pt=3.0),g,100,1))
        self.assertLess(score_candidate(t,g,300,0),
                        score_candidate(t,dict(g,possible_label_node_overlaps=[["label","node"]]),100,1))

    def test_preserve_label(self):
        spec = read_spec(ROOT/"examples/independent-audit.json")
        spec["nodes"][0]["label"] = 'fontname="Times New Roman"'
        dot = compile_dot(spec,"nature")
        self.assertIn(r'fontname=\"Times New Roman\"',dot)
        self.assertEqual(dot.count('fontname="Arial"'),3)

    def test_nature_floor(self):
        with self.assertRaises(ValueError):
            options("nature",minimum_pt=4)

    def test_atlas(self):
        cases = load_atlas()
        self.assertEqual(len(cases),24)
        self.assertTrue(all(x["url"].startswith("https://") and x["figures"] and x["caveat"] for x in cases))
        self.assertTrue(any(x["title"]=="TimesFM" for x in search_atlas("forecasting time grid",10)))
        self.assertEqual(search_atlas("zzzznotaword"),[])
        self.assertEqual(len(search_atlas("",3)),3)

    @unittest.skipUnless(shutil.which("dot"),"Graphviz unavailable")
    def test_auto_render(self):
        spec = read_spec(ROOT/"examples/independent-audit.json")
        before = copy.deepcopy(spec)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)/"bundle"
            result = render(spec,out,layout="auto")
            choice = result["layout_selection"]
            self.assertTrue(6 <= len(choice["candidates"]) <= 12)
            scores = [x["score"] for x in choice["candidates"] if x["status"]=="evaluated"]
            self.assertEqual(choice["selected"]["score"],min(scores))
            self.assertFalse(result["typography"]["errors"], result["typography"])
            self.assertEqual(spec,before)
            self.assertFalse(list(out.glob("candidate-*")))
            self.assertEqual(read_spec(out/"spec.json"),before)
