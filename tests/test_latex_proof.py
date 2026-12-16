import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from paperfig.latex_proof import (
    compile_figure,
    font_issues,
    validate_tex_source,
)


def inventory(*names):
    return {
        "status": "inspected",
        "all_embedded": bool(names),
        "fonts": [{"name": name} for name in names],
    }


VALID_TEX = r"""
\documentclass[tikz,border=5pt]{standalone}
\usepackage{amsmath}
\usepackage{mathspec}
\setmainfont{Times New Roman}
\setmathsfont(Digits,Latin){Times New Roman}
\newcommand{\PaperFigText}[1]{#1}
\newcommand{\PaperFigMath}[1]{\ensuremath{#1}}
\begin{document}
\begin{tikzpicture}
  \node[draw] {\PaperFigText{Input} \PaperFigMath{x_1}};
  \node[draw] {\PaperFigText{Horizon } \PaperFigMath{10}};
  \node[draw] {\PaperFigMath{\arg\min_{u} \|u-u_0\|^2}};
\end{tikzpicture}
\end{document}
"""


class LatexProofTests(unittest.TestCase):
    def test_exact_times_new_roman_family(self):
        self.assertEqual(
            font_issues(
                inventory(
                    "ABCDEF+TimesNewRomanPSMT",
                    "XYZABC+TimesNewRomanPS-ItalicMT",
                    "XYZDEF+TimesNewRomanPS-BoldMT",
                )
            ),
            [],
        )

    def test_fallback_and_fake_times_fonts_are_blocked(self):
        self.assertTrue(font_issues(inventory("Tinos-Regular")))
        self.assertTrue(font_issues(inventory("TimesNewRomanPSMT", "LiberationSerif")))
        self.assertTrue(font_issues(inventory("TimesNewRomanFake")))
        self.assertTrue(font_issues(inventory("TimesNewRomanPSMT", "ArialMT")))

    def test_explicit_non_latin_math_font_exception(self):
        data = inventory("TimesNewRomanPSMT", "CMSY10")
        self.assertTrue(font_issues(data))
        self.assertEqual(font_issues(data, ["CMSY10"]), [])
        self.assertTrue(font_issues(inventory("CMSY10"), ["CMSY10"]))

    def test_missing_inventory(self):
        self.assertTrue(font_issues({"status": "unavailable"}))
        self.assertTrue(font_issues(inventory()))

    def test_valid_latex_source_contract(self):
        self.assertEqual(validate_tex_source(VALID_TEX), [])

    def test_missing_times_mapping_is_rejected(self):
        source = VALID_TEX.replace(
            r"\setmathsfont(Digits,Latin){Times New Roman}", ""
        )
        self.assertTrue(
            any("map math digits and Latin letters" in issue
                for issue in validate_tex_source(source))
        )

    def test_raw_number_in_prose_label_is_rejected(self):
        source = VALID_TEX.replace(
            r"\PaperFigText{Horizon } \PaperFigMath{10}",
            r"\PaperFigText{Horizon 10}",
        )
        self.assertTrue(
            any("digits or mathematical notation" in issue
                for issue in validate_tex_source(source))
        )

    def test_unwrapped_math_and_raw_label_content_are_rejected(self):
        source = VALID_TEX.replace(
            r"\PaperFigText{Input} \PaperFigMath{x_1}",
            "Input x_1",
        )
        self.assertTrue(
            any("unwrapped visible label content" in issue
                for issue in validate_tex_source(source))
        )

    def test_unicode_math_is_rejected(self):
        source = VALID_TEX.replace(
            r"\PaperFigMath{x_1}", "α"
        )
        self.assertTrue(
            any("Unicode mathematical" in issue
                for issue in validate_tex_source(source))
        )

    def test_tex_math_command_inside_prose_is_rejected(self):
        source = VALID_TEX.replace(
            r"\PaperFigText{Input}", r"\PaperFigText{\alpha}"
        )
        self.assertTrue(
            any("digits or mathematical notation" in issue
                for issue in validate_tex_source(source))
        )

    def test_inline_tikz_node_label_is_rejected(self):
        source = VALID_TEX.replace(
            r"\node[draw] {", r"\draw (0,0) -- node[above] {"
        )
        self.assertTrue(
            any("inline TikZ node labels are unsupported" in issue
                for issue in validate_tex_source(source))
        )

    def test_trust_and_invalid_source_block_compilation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            tex = root / "figure.tex"
            tex.write_text(VALID_TEX, encoding="utf-8")
            output = root / "build"
            with self.assertRaises(ValueError):
                compile_figure(tex, output)
            self.assertFalse(output.exists())

            with patch("paperfig.latex_proof.shutil.which", return_value=None):
                report = compile_figure(tex, output, trusted=True)
            self.assertEqual(report["status"], "blocked")
            self.assertIn("XeLaTeX unavailable", report["issues"])
            self.assertTrue((output / "audit.json").exists())

    def test_source_contract_failure_skips_compiler(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            tex = root / "figure.tex"
            tex.write_text("not a valid figure", encoding="utf-8")
            output = root / "build"
            with patch("paperfig.latex_proof.shutil.which") as which:
                report = compile_figure(tex, output, trusted=True)
            which.assert_not_called()
            self.assertEqual(report["status"], "blocked")
            self.assertTrue(any("source contract failed" in x for x in report["issues"]))


if __name__ == "__main__":
    unittest.main()
