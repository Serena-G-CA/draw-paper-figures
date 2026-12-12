import tempfile
import unittest
from pathlib import Path

from paperfig.art_direction import screen, composition_metrics, composition_feedback


class ArtDirectionTests(unittest.TestCase):
    def scan(self, body):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "figure.svg"
            p.write_text('<svg xmlns="http://www.w3.org/2000/svg">' + body + '</svg>', encoding="utf-8")
            return screen(p)

    def test_box_patterns_are_advisory(self):
        result = self.scan('<rect width="20" height="10"/>' * 6)
        self.assertEqual(result["largest_equal_rectangle_group"], 6)
        self.assertEqual(len(result["review_prompts"]), 2)
        self.assertTrue(result["manual_review_required"])
        self.assertNotIn("score", result)

    def test_non_rectangular_geometry(self):
        result = self.scan('<circle r="5"/>' * 6 + '<path d="M0 0 L1 1"/>')
        self.assertEqual(result["review_prompts"], [])
        self.assertTrue(result["manual_review_required"])

    def test_fills_normalized_and_text_excluded(self):
        result = self.scan('<rect fill="#abc"/><circle fill="#AABBCC"/><text fill="#123456">A</text>')
        self.assertEqual(result["explicit_shape_fills"], {"#aabbcc": 2})

    def test_color_prompt(self):
        result = self.scan("".join('<circle fill="#00000%d"/>' % i for i in range(6)))
        self.assertEqual(len(result["review_prompts"]), 1)
        self.assertIn("many_explicit_fills", result["review_prompts"][0])

    def test_defs_and_hidden(self):
        result = self.scan('<defs><rect width="5" height="5"/></defs><g display="none"><rect/></g><use href="#a"/><g transform="scale(2)"><circle/></g>')
        self.assertEqual(result["primitive_counts"], {"circle": 1})
        self.assertTrue(result["limitations"])

    def test_unresolved_sizes(self):
        result = self.scan('<rect width="10pt" height="4"/><rect width="-1" height="5"/>')
        self.assertEqual(result["largest_equal_rectangle_group"], 0)
        self.assertEqual(len(result["limitations"]), 2)

    def test_empty_is_not_a_pass(self):
        result = self.scan("")
        self.assertEqual(result["review_prompts"], [])
        self.assertTrue(result["manual_review_required"])

    def test_composition_metrics_union(self):
        page = {"width":100,"height":100,"landmarks":{"a":[0,0,50,50],"b":[0,0,50,50]}}
        result = composition_metrics(page)
        self.assertAlmostEqual(result["node_box_coverage"],.25)
        self.assertEqual(result["area_weighted_center"],[.25,.25])
        self.assertEqual(result["similar_area_group"],2)
        self.assertEqual(composition_feedback(page,page)["review_prompts"],[])

    def test_reference_relative_feedback(self):
        ref = {"width":100,"height":100,"landmarks":{"a":[0,0,20,20]}}
        cand = {"width":100,"height":100,"landmarks":{"a":[60,60,40,40]}}
        report = composition_feedback(ref,cand)
        self.assertEqual({p["issue"] for p in report["review_prompts"]},
                         {"coverage_difference","center_difference"})
        self.assertTrue(report["manual_review_required"])
        self.assertNotIn("score",report)
