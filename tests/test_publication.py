import tempfile
import unittest
from pathlib import Path
from paperfig.core import compile_dot, read_spec
from paperfig.publication import options, node_colors, PALETTES, PALETTE_REGISTRY, contrast
from paperfig.quality import graphviz_geometry, quality_gate, font_matches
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

    def test_embedded_color_library(self):
        r=PALETTE_REGISTRY
        names=[n for group in r["library_groups"].values() for n in group]
        self.assertEqual(len(names),29)
        self.assertEqual(set(names),set(r["families"]))
        svg=(ROOT/"assets/color-library.svg").read_text(encoding="utf-8")
        for n,c in r["families"].items():
            self.assertIn(c["fill"],svg)
            self.assertGreaterEqual(contrast(c["text"],c["fill"]),4.5)
            self.assertGreaterEqual(contrast(c["stroke"],c["fill"]),3)
            self.assertGreaterEqual(contrast(c["stroke"],"#FFFFFF"),3)
        palette="conference:input=sky,contribution=paper_ochre,output=mint"
        self.assertEqual(node_colors("input",palette),r["families"]["sky"])
        self.assertEqual(node_colors("store",palette),r["families"]["paper_violet"])
        self.assertEqual(options(palette=palette)["palette"],palette)
        spec=read_spec(ROOT/"examples/independent-audit.json")
        self.assertIn(r["families"]["sky"]["fill"],compile_dot(spec,palette=palette))
        self.assertEqual(main(["palettes"]),0)
        for invalid in ("unknown","conference:","conference:foo=sky","conference:input=bad","conference:input=sky,input=mint"):
            with self.assertRaises(ValueError):
                options(palette=invalid)

    def test_monochrome(self):
        self.assertEqual(node_colors("input","monochrome"),node_colors("contribution","monochrome"))

class PreflightTests(unittest.TestCase):
    def test_postscript_families(self):
        for name in ("ABCDEF+TimesNewRomanPSMT", "TimesNewRomanPS-BoldItalicMT"):
            self.assertTrue(font_matches(name, "Times New Roman"))
        self.assertTrue(font_matches("Arial-BoldMT", "Arial"))
        for name in ("ABCDEF+NotoSans-Regular", "TimesNewRomanFake", "Times-Roman"):
            self.assertFalse(font_matches(name, "Times New Roman"))

    def test_embedded_substitute_fails(self):
        gate = quality_gate({"errors": [], "warnings": []}, {},
                            {"status": "inspected", "all_embedded": True,
                             "unexpected_fonts": ["NotoSans-Regular"]})
        self.assertIn("pdf_font_mismatch", gate["issues"])

    def test_route_through_heading(self):
        graph = {"bb": "0,0,100,100", "_ldraw_": [
            {"op":"F", "size":12}, {"op":"T", "pt":[50,50], "width":40, "text":"Matching"}],
            "edges":[{"_draw_":[{"op":"L", "points":[[50,10],[50,90]]}]}]}
        result = graphviz_geometry(graph)
        self.assertEqual(result["edge_crossings"]["label_hits"], [[0,"Matching"]])
        graph["edges"][0]["_draw_"][0]["points"] = [[5,10],[5,90]]
        self.assertFalse(graphviz_geometry(graph)["edge_crossings"]["label_hits"])
