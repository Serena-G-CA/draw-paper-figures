import copy
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from xml.etree import ElementTree as ET

from paperfig.core import SpecError, compile_dot, read_spec, validate
from paperfig.cli import main, render

ROOT = Path(__file__).resolve().parents[1]

class CompilerTests(unittest.TestCase):
    def setUp(self):
        self.spec = read_spec(ROOT / "examples/independent-audit.json")

    def test_examples(self):
        for path in sorted((ROOT / "examples").glob("*.json")):
            with self.subTest(path=path):
                self.assertEqual(validate(read_spec(path))["status"], "valid")

    def test_evidence_index(self):
        report = validate(self.spec)
        self.assertEqual(len(report["evidence_index"]["nodes"]), len(self.spec["nodes"]))
        self.assertEqual(len(report["evidence_index"]["edges"]), len(self.spec["edges"]))
        self.assertEqual(report["checked_forbidden_paths"], self.spec["forbidden_paths"])

    def test_narrative_review_advisory(self):
        before = self.spec.copy()
        report = validate(self.spec)["narrative_review"]
        self.assertEqual(report["foreground_candidates"],
                         [n["id"] for n in self.spec["nodes"] if n["role"] == "contribution"])
        self.assertEqual(report["protected_endpoints"],
                         sorted({c[k] for c in self.spec["forbidden_paths"] for k in ("source", "target")}))
        self.assertEqual(self.spec, before)

    def test_compression_review_respects_boundaries(self):
        from paperfig.core import narrative_review
        spec = {"nodes": [{"id": x,"label":x,"role": "process" if x in ("b","c","d") else "input","phase": "p" if x != "d" else "q"} for x in "abcde"],
                "edges": [{"source":a,"target":b,"kind":"data"} for a,b in zip("abcd","bcde")],
                "forbidden_paths": [{"source":"c","target":"a"}]}
        self.assertEqual(narrative_review(spec)["compression_review_candidates"],["b"])
        spec["edges"][0]["kind"] = "control"
        self.assertEqual(narrative_review(spec)["compression_review_candidates"],[])

    def test_duplicate_edge(self):
        self.spec["edges"].append(copy.deepcopy(self.spec["edges"][0]))
        with self.assertRaisesRegex(SpecError, "duplicate edge"):
            validate(self.spec)

    def test_feedback_allowed_without_forbidden_path(self):
        self.spec["edges"].append(dict(source="candidate", target="dev", label="next round", kind="feedback", evidence="synthetic recurrence"))
        self.assertEqual(validate(self.spec)["status"], "valid")

    def test_unknown_keys(self):
        self.spec["invented"] = "unexpected"
        with self.assertRaisesRegex(SpecError, "unknown keys"):
            validate(self.spec)

    def test_schema_contract(self):
        schema = json.loads((ROOT / "schema/figure-v1.schema.json").read_text())
        self.assertEqual(schema["properties"]["version"]["const"], self.spec["version"])
        self.assertEqual(set(schema["required"]), set(self.spec) - {"notes"})

    def test_deterministic(self):
        self.assertEqual(compile_dot(self.spec), compile_dot(copy.deepcopy(self.spec)))

    def test_publication_style_keeps_editable_roles(self):
        source = compile_dot(self.spec)
        self.assertIn('labeljust="l"', source)
        self.assertIn('penwidth=0.85', source)
        self.assertIn('shape=diamond', source)
        self.assertNotIn('peripheries=2', source)
        self.assertIn('penwidth=1.0', source)
        self.assertEqual(source.count('fontname="Times New Roman"'), 3)

    def test_unknown_endpoint(self):
        self.spec["edges"][0]["target"] = "missing"
        with self.assertRaisesRegex(SpecError, "unknown endpoint"):
            validate(self.spec)

    def test_backward_phase(self):
        self.spec["edges"].append(dict(source="audit", target="candidate", label="leak", kind="data", evidence="negative test"))
        with self.assertRaisesRegex(SpecError, "backward phase"):
            validate(self.spec)

    def test_transitive_leak_even_if_feedback(self):
        self.spec["edges"].append(dict(source="test", target="candidate", label="update", kind="feedback", evidence="negative test"))
        with self.assertRaisesRegex(SpecError, "audit -> test -> candidate"):
            validate(self.spec)

    def test_missing_evidence(self):
        del self.spec["nodes"][0]["evidence"]
        with self.assertRaisesRegex(SpecError, "missing"):
            validate(self.spec)

    def test_duplicate_node(self):
        self.spec["nodes"].append(copy.deepcopy(self.spec["nodes"][0]))
        with self.assertRaisesRegex(SpecError, "duplicate"):
            validate(self.spec)

    def test_invalid_width(self):
        for value in (True, float("nan"), float("inf"), 20):
            self.spec["width_pt"] = value
            with self.assertRaises(SpecError):
                validate(self.spec)

    def test_bad_role_type(self):
        self.spec["nodes"][0]["role"] = []
        with self.assertRaises(SpecError):
            validate(self.spec)

    def test_dot_escaping(self):
        self.spec["nodes"][0]["label"] = 'a"b\\N<test>'
        self.assertIn(r'label="a\"b\\N<test>"', compile_dot(self.spec))

    def test_duplicate_json_key(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.json"
            path.write_text('{"version":1,"version":2}', encoding="utf-8")
            with self.assertRaisesRegex(SpecError, "duplicate JSON key"):
                read_spec(path)

    def test_nonstandard_json_constants(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.json"
            for constant in ("NaN", "Infinity", "-Infinity"):
                path.write_text('{"width_pt":' + constant + "}", encoding="utf-8")
                with self.assertRaisesRegex(SpecError, "invalid JSON constant"):
                    read_spec(path)

    def test_invalid_xml_character(self):
        for value in ("\ud800", "\uffff"):
            self.spec["nodes"][0]["label"] = "invalid" + value
            with self.assertRaises(SpecError):
                validate(self.spec)

    def test_cli_invalid(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "invalid.json"
            path.write_text("{}", encoding="utf-8")
            self.assertEqual(main(["validate", str(path)]), 2)

    @unittest.skipUnless(shutil.which("dot"), "Graphviz unavailable")
    def test_render_bundle(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "result"
            report = render(self.spec, out)
            self.assertEqual(set(p.name for p in out.iterdir()), {"figure.dot", "figure.svg", "figure.pdf", "caption.txt", "spec.json", "audit.json"})
            self.assertTrue((out / "figure.pdf").read_bytes().startswith(b"%PDF"))
            root = ET.parse(out / "figure.svg").getroot()
            texts = [t.text for t in root.iter() if t.tag.endswith("}text")]
            self.assertIn("Frozen candidate", texts)
            self.assertGreater(report["estimated_minimum_text_pt"], 0)
            self.assertEqual(report["rendered_width_pt"], report["typography"]["source_width_pt"])
            self.assertEqual(report["estimated_minimum_text_pt"], round(report["typography"]["minimum_effective_pt"], 2))
            self.assertTrue(report["manual_review_required"])
            self.assertIn(report["quality_gate"]["status"], ("issues","review","checks_clear"))
            self.assertEqual(json.loads((out / "audit.json").read_text()), report)
            with self.assertRaisesRegex(SpecError, "already exists"):
                render(self.spec, out)

    @unittest.skipUnless(shutil.which("dot"), "Graphviz unavailable")
    def test_strict_render_preserves_failed_bundle(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "strict"
            code = main(["render", str(ROOT/"examples/independent-audit.json"),
                         "--out", str(out), "--min-pt", "1000", "--strict"])
            self.assertEqual(code,2)
            report = json.loads((out/"audit.json").read_text())
            self.assertIn("typography_errors",report["quality_gate"]["issues"])
            self.assertGreater(report["typography"]["size_violation_pt"],0)
            self.assertTrue((out/"figure.pdf").is_file())

if __name__ == "__main__":
    unittest.main()
