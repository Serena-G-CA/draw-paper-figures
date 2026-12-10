import tempfile
import unittest
from pathlib import Path
from paperfig.typography import check_svg
from paperfig.core import compile_dot, read_spec

ROOT=Path(__file__).resolve().parents[1]

class TypographyTests(unittest.TestCase):
    def audit(self,body,width=None):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"f.svg"
            p.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="240pt" height="100pt" viewBox="0 0 240 100">'+body+'</svg>')
            return check_svg(p,width)

    def test_inherited_font(self):
        r=self.audit('<g font-family="Times New Roman, Liberation Serif, serif" font-size="10"><text>Label</text></g>')
        self.assertEqual(r["errors"],[])
        self.assertEqual(r["minimum_effective_pt"],10)

    def test_bad_fonts(self):
        for family in ("Arial","Liberation Serif, Times New Roman","Times New Roman, sans-serif"):
            self.assertTrue(self.audit(f'<text font-family="{family}" font-size="10">Label</text>')["errors"])

    def test_insertion_size(self):
        r=self.audit('<text font-family="Times New Roman" font-size="10">Label</text>',120)
        self.assertEqual(r["minimum_effective_pt"],5)
        self.assertTrue(r["errors"])

    def test_inline_override(self):
        self.assertTrue(self.audit('<text font-family="Times New Roman" font-size="10" style="font-family:Arial">Label</text>')["errors"])

    def test_missing_text(self):
        self.assertTrue(self.audit('<path d="M0 0L2 2"/>')["errors"])

    def test_transform_review(self):
        self.assertTrue(self.audit('<g transform="scale(.5)"><text font-family="Times New Roman" font-size="10">Label</text></g>')["warnings"])

    def test_compiler_font(self):
        self.assertEqual(compile_dot(read_spec(ROOT/"examples/independent-audit.json")).count('fontname="Times New Roman"'),3)

    def test_repository_assets_obey_typography_contract(self):
        for path in sorted((ROOT / "assets").glob("*.svg")):
            with self.subTest(asset=path.name):
                report = check_svg(path)
                self.assertEqual(report["errors"], [])
                self.assertEqual(report["warnings"], [])
