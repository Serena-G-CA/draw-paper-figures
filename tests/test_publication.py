import tempfile
import unittest
from pathlib import Path
from paperfig.core import compile_dot, read_spec
from paperfig.publication import options, node_colors, PALETTES, contrast
from paperfig.quality import graphviz_geometry, quality_gate
from paperfig.typography import check_svg
from paperfig.cli import main

ROOT = Path(__file__).resolve().parents[1]

class PublicationTests(unittest.TestCase):
    def test_profiles(self):
        spec = read_spec(ROOT/"examples/independent-audit.json")
        dot = compile_dot(spec, "nature", "architecture")
        self.assertEqual(dot.count('fontname="Arial"'), 3)
        self.assertIn("#E3ECF5",dot)
        self.assertEqual(compile_dot(spec).count('fontname="Times New Roman"'),3)
        for p in PALETTES:
            self.assertTrue(compile_dot(spec, palette=p))
        with self.assertRaises(ValueError):
            options("nature", minimum_pt=8)

    def test_nature_labels(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/"f.svg"
            path.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="100pt" height="100pt" viewBox="0 0 100 100"><text font-family="Arial" font-size="6">x</text></svg>')
            self.assertFalse(check_svg(path,100,5,"Arial",7)["errors"])
            self.assertTrue(check_svg(path,150,5,"Arial",7)["errors"])
            self.assertEqual(main(["lint",str(path),"--profile","nature","--width-pt","100"]),0)

    def test_geometry(self):
        def label(x,y,s):
            return {"_ldraw_":[{"op":"F","size":10},{"op":"T","pt":[x,y],"width":20,"align":"c","text":s}]}
        graph = {"bb":"0,0,100,100","objects":[label(20,20,"a"),label(21,21,"b"),label(2,40,"c")]}
        report = graphviz_geometry(graph)
        self.assertEqual(report["status"],"estimated")
        self.assertEqual(report["possible_overlaps"],[["a","b"]])
        self.assertEqual(report["possible_outside"],["c"])
        self.assertEqual(graphviz_geometry({})["status"],"unavailable")

    def test_label_node_geometry(self):
        def label(text, x, y):
            return [{"op":"F","size":10},{"op":"T","pt":[x,y],"width":10,"align":"c","text":text}]
        graph = {"bb":"0,0,100,100","objects":[
            {"name":"a","pos":"20,20","width":"0.5","height":"0.4","_ldraw_":label("own",20,20)},
            {"name":"b","pos":"70,70","width":"0.5","height":"0.4","_ldraw_":label("other",70,70)}
        ],"edges":[{"_ldraw_":label("edge",70,58)}]}
        result = graphviz_geometry(graph)
        self.assertEqual(result["nodes_with_geometry"],2)
        self.assertEqual(result["possible_label_node_overlaps"],[["edge","b"]])

    def test_quality_gate(self):
        t={"errors":[],"warnings":[]}
        g={"status":"estimated","edge_crossings":{"status":"estimated","pairs":[]}}
        fonts={"status":"inspected","all_embedded":True}
        self.assertEqual(quality_gate(t,g,fonts)["status"],"checks_clear")
        self.assertEqual(quality_gate(t,g,{"status":"unavailable"})["status"],"review")
        self.assertEqual(quality_gate(t,dict(g,possible_label_node_overlaps=[["a","b"]]),fonts)["status"],"issues")
        self.assertTrue(quality_gate(t,g,fonts)["manual_review_required"])

    def test_conference_palette(self):
        spec = read_spec(ROOT/"examples/independent-audit.json")
        roles = {"input": "#DFEAF5", "contribution": "#F6E5CD",
                 "output": "#DDEDE7", "store": "#EAE4F2",
                 "process": "#F7F7F5", "decision": "#F7F7F5"}
        for role, fill in roles.items():
            with self.subTest(role=role):
                c = node_colors(role, "conference")
                self.assertEqual(c["fill"], fill)
                self.assertGreaterEqual(contrast(c["text"], c["fill"]), 4.5)
                self.assertGreaterEqual(contrast(c["stroke"], c["fill"]), 3)
                self.assertGreaterEqual(contrast(c["stroke"], "#FFFFFF"), 3)
        dot = compile_dot(spec, palette="conference")
        self.assertIn("#F6E5CD", dot)
        self.assertIn("shape=diamond", dot)
        self.assertIn("peripheries=2", dot)
        self.assertEqual(dot.count('fontname="Times New Roman"'), 3)

    def test_monochrome(self):
        self.assertEqual(node_colors("input","monochrome"),node_colors("contribution","monochrome"))
