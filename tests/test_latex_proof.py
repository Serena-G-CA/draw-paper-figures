import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from paperfig.latex_proof import compile_figure, font_issues


def inventory(*names):
    return {"status": "inspected", "all_embedded": bool(names),
            "fonts": [{"name": name} for name in names]}


class LatexProofTests(unittest.TestCase):
    def test_real_family(self):
        self.assertEqual(font_issues(inventory("ABCDEF+TimesNewRomanPSMT",
                                               "XYZABC+TimesNewRomanPS-ItalicMT")), [])

    def test_fallback_blocked(self):
        self.assertTrue(font_issues(inventory("Tinos-Regular")))
        self.assertTrue(font_issues(inventory("TimesNewRomanPSMT", "LiberationSerif")))

    def test_explicit_math_exception(self):
        data = inventory("TimesNewRomanPSMT", "CMSY10")
        self.assertTrue(font_issues(data))
        self.assertEqual(font_issues(data, ["CMSY10"]), [])
        self.assertTrue(font_issues(inventory("CMSY10"), ["CMSY10"]))

    def test_missing_inventory(self):
        self.assertTrue(font_issues({"status": "unavailable"}))
        self.assertTrue(font_issues(inventory()))

    def test_trust_and_missing_engine(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            tex = root / "test.tex"
            tex.write_text("trusted fixture")
            out = root / "build"
            with self.assertRaises(ValueError):
                compile_figure(tex, out)
            self.assertFalse(out.exists())
            with patch("paperfig.latex_proof.shutil.which", return_value=None):
                result = compile_figure(tex, out, trusted=True)
            self.assertEqual(result["status"], "blocked")
            self.assertTrue((out / "audit.json").exists())


if __name__ == "__main__":
    unittest.main()
