import importlib.util
import shutil
import tempfile
import unittest
from pathlib import Path
from paperfig.clearance import check_clearance
from paperfig.quality import quality_gate
from paperfig.layout import score_candidate
from paperfig.cli import main


@unittest.skipUnless(shutil.which("inkscape") and importlib.util.find_spec("PIL"),
                     "Inkscape and optional Pillow required")
class ClearanceTests(unittest.TestCase):
    def check(self, body):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"sample.svg"
            p.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="160pt" height="100pt" viewBox="0 0 160 100" font-family="Liberation Serif" font-size="10">'+body+'</svg>')
            result=check_clearance(p,160)
            self.assertEqual(result["status"],"measured",result)
            return {i["flag"] for i in result["issues"]}

    def test_owned_label(self):
        self.assertFalse(self.check('<rect id="b" x="20" y="15" width="80" height="35" fill="white" stroke="black"/><text data-label-for="b" x="60" y="36" text-anchor="middle">Label</text>'))

    def test_text_text(self):
        self.assertIn("text_text_clearance",self.check('<text x="25" y="30">Label</text><text x="27" y="30">Label</text>'))

    def test_padding(self):
        self.assertIn("text_container_padding",self.check('<rect id="b" x="20" y="15" width="80" height="35"/><text data-label-for="b" x="21" y="30">Label</text>'))

    def test_foreign_shape(self):
        self.assertIn("text_shape_clearance",self.check('<rect x="20" y="15" width="60" height="30"/><text x="25" y="30" fill="white">Label</text>'))

    def test_edge(self):
        self.assertIn("text_edge_clearance",self.check('<text x="25" y="30">Label</text><path data-edge="true" d="M10 25H100" stroke="black" fill="none"/>'))

    def test_diagonal_bbox_false_alarm(self):
        self.assertFalse(self.check('<text x="15" y="75">Label</text><path data-edge="true" d="M10 10L145 90" stroke="black" fill="none"/>'))

    def test_unmeasured_fails_strict(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"empty.svg"
            p.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="100pt" height="100pt"/>')
            self.assertEqual(main(["proof",str(p),"--width-pt","100","--strict-clearance"]),2)


class ClearanceGateTests(unittest.TestCase):
    def test_gate_and_candidate_order(self):
        t={"errors":[],"warnings":[]}
        g={"status":"estimated","edge_crossings":{"status":"estimated","pairs":[]}}
        fonts={"status":"inspected","all_embedded":True}
        clear=dict(g,clearance={"status":"measured","issues":[]})
        bad=dict(g,clearance={"status":"measured","issues":[{"flag":"text_edge_clearance"}]})
        unknown=dict(g,clearance={"status":"partial","issues":[]})
        self.assertEqual(quality_gate(t,bad,fonts)["status"],"issues")
        self.assertEqual(quality_gate(t,unknown,fonts)["status"],"review")
        self.assertLess(score_candidate(t,clear,300,0),score_candidate(t,bad,100,1))
        self.assertLess(score_candidate(t,clear,300,0),score_candidate(t,unknown,100,1))


class LabelWrapTests(unittest.TestCase):
    def test_wrap_preserves_literal_escapes(self):
        from paperfig.core import label_quote
        self.assertEqual(label_quote("Independent candidate audit protocol"), r'"Independent candidate audit\nprotocol"')
        self.assertEqual(label_quote(r"a\N"), r'"a\\N"')
        self.assertEqual(label_quote("UnbreakableMathematicalSymbol", 8), '"UnbreakableMathematicalSymbol"')


@unittest.skipUnless(shutil.which("dot"), "Graphviz required")
class RenderClearanceTests(unittest.TestCase):
    def test_clearance_opt_in_preserves_fast_path(self):
        from unittest.mock import patch
        from paperfig.cli import render
        from paperfig.core import read_spec
        spec = read_spec(Path(__file__).resolve().parents[1] / "examples/train-deploy.json")
        measurement = {"status": "partial", "issues": []}
        with tempfile.TemporaryDirectory() as tmp, patch(
            "paperfig.clearance.check_clearance", return_value=measurement
        ) as measure:
            render(spec, Path(tmp) / "fast")
            measure.assert_not_called()
            report = render(spec, Path(tmp) / "proof", clearance=True)
            measure.assert_called_once()
            self.assertEqual(report["geometry"]["clearance"], measurement)
            self.assertIn("clearance_incomplete", report["quality_gate"]["review"])
