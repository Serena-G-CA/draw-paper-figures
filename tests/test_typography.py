import tempfile
import unittest
from pathlib import Path
from paperfig.typography import check_svg
from paperfig.core import compile_dot, read_spec

ROOT = Path(__file__).resolve().parents[1]


class TypographyTests(unittest.TestCase):
    def audit(self, body, width=None, font="Times New Roman"):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "figure.svg"
            path.write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" width="240pt" '
                'height="100pt" viewBox="0 0 240 100">' + body + '</svg>',
                encoding="utf-8",
            )
            return check_svg(path, width, font=font)

    def test_exact_times_new_roman_passes(self):
        report = self.audit(
            '<g font-family="Times New Roman" font-size="10">'
            '<text>Label</text></g>'
        )
        self.assertEqual(report["errors"], [])
        self.assertEqual(report["minimum_effective_pt"], 10)

    def test_all_font_fallbacks_are_rejected(self):
        for family in (
            "Times New Roman, Liberation Serif, serif",
            "Times New Roman, Times, serif",
            "Tinos",
            "Liberation Serif",
            "Nimbus Roman",
        ):
            with self.subTest(family=family):
                report = self.audit(
                    f'<text font-family="{family}" font-size="10">Label</text>'
                )
                self.assertTrue(report["errors"])

    def test_non_times_fonts_are_rejected(self):
        for family in ("Arial", "Liberation Serif", "Times"):
            with self.subTest(family=family):
                self.assertTrue(
                    self.audit(
                        f'<text font-family="{family}" font-size="10">Label</text>'
                    )["errors"]
                )

    def test_documented_non_times_profile_keeps_its_approved_stack(self):
        report = self.audit(
            '<text font-family="Arial, Liberation Sans, sans-serif" '
            'font-size="10">Label</text>',
            font="Arial",
        )
        self.assertEqual(report["errors"], [])

    def test_insertion_size(self):
        report = self.audit(
            '<text font-family="Times New Roman" font-size="10">Label</text>',
            120,
        )
        self.assertEqual(report["minimum_effective_pt"], 5)
        self.assertTrue(report["errors"])

    def test_inline_override(self):
        report = self.audit(
            '<text font-family="Times New Roman" font-size="10" '
            'style="font-family:Arial">Label</text>'
        )
        self.assertTrue(report["errors"])

    def test_missing_text(self):
        self.assertTrue(self.audit('<path d="M0 0L2 2"/>')["errors"])

    def test_transform_review(self):
        report = self.audit(
            '<g transform="scale(.5)"><text font-family="Times New Roman" '
            'font-size="10">Label</text></g>'
        )
        self.assertTrue(report["warnings"])

    def test_compiler_font(self):
        compiled = compile_dot(read_spec(ROOT / "examples/independent-audit.json"))
        self.assertEqual(compiled.count('fontname="Times New Roman"'), 3)

    def test_repository_assets_obey_exact_font_contract(self):
        for path in sorted((ROOT / "assets").glob("*.svg")):
            with self.subTest(asset=path.name):
                report = check_svg(path)
                self.assertEqual(report["errors"], [])
                self.assertEqual(report["warnings"], [])


if __name__ == "__main__":
    unittest.main()
