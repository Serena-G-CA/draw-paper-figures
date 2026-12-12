import copy
import json
from pathlib import Path
import shutil
import tempfile
import unittest

from paperfig.core import compile_dot, SpecError
from paperfig.editorial import compose, fingerprint, concerns

ROOT = Path(__file__).resolve().parents[1]


class EditorialTests(unittest.TestCase):
    def setUp(self):
        self.spec = json.loads((ROOT/"examples/independent-audit.json").read_text())
        self.spec["nodes"].append({"id":"context","label":"Prepare",
            "role":"process","phase":"development","evidence":"Synthetic"})
        self.spec["edges"].append({"source":"dev","target":"context",
            "label":"prepare","kind":"data","evidence":"Synthetic"})

    def test_only_approved_border_changes(self):
        original = compile_dot(self.spec)
        revised = compile_dot(self.spec, open_context=["context"])
        old = [x for x in original.splitlines() if x.lstrip().startswith('"context" [label=')]
        new = [x for x in revised.splitlines() if x.lstrip().startswith('"context" [label=')]
        self.assertEqual(len(old), 1)
        self.assertEqual(len(new), 1)
        self.assertIn("shape=plaintext", new[0])
        self.assertEqual(original.replace(old[0], new[0]), revised)

    def test_protect_other_roles(self):
        for node in ("candidate", "test", "audit", "absent"):
            with self.assertRaises(SpecError):
                compile_dot(self.spec, open_context=[node])

    def test_identity_mutations(self):
        graph = {"objects":[{"name":"cluster_0","_gvid":0,"nodes":[1,2]},
                    {"name":"a","_gvid":1,"pos":"1,1","width":"1","height":"1","label":"A"},
                    {"name":"b","_gvid":2,"pos":"2,2","width":"1","height":"1","label":"B"}],
                 "edges":[{"tail":1,"head":2,"label":"data","style":"dashed"}]}
        altered=copy.deepcopy(graph)
        altered["objects"][1]["pos"]="3,3"
        self.assertEqual(fingerprint(graph), fingerprint(altered))
        altered["edges"][0]["head"]=1
        self.assertNotEqual(fingerprint(graph), fingerprint(altered))
        altered=copy.deepcopy(graph)
        altered["objects"][0]["nodes"]=[1]
        self.assertNotEqual(fingerprint(graph), fingerprint(altered))

    @unittest.skipUnless(shutil.which("dot"), "Graphviz required")
    def test_render_compositions(self):
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/"bundle"
            report=compose(self.spec,out,["context"],palette="classic")
            self.assertEqual(len(report["candidates"]),4)
            self.assertTrue(all(r["status"]=="rendered" for r in report["candidates"]))
            self.assertTrue(all(r["graph_identity_matches_baseline"] for r in report["candidates"]))
            self.assertIsNone(report["selected"])
            self.assertEqual(json.loads((out/"spec.json").read_text()),self.spec)
            self.assertTrue(all((out/r["id"]/"figure.pdf").exists() for r in report["candidates"]))
            if shutil.which("inkscape"):
                self.assertTrue(all(r["preview"]["status"]=="rendered" for r in report["candidates"]))
                self.assertTrue(all(r["rendered_labels"]["status"]=="measured" for r in report["candidates"]))
                self.assertTrue(all(r["rendered_labels"]["checked"]>0 for r in report["candidates"]))
            with self.assertRaises(FileExistsError):
                compose(self.spec,out,["context"],palette="classic")

    def test_requires_permission(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                compose(self.spec,Path(tmp)/"bundle")

    @unittest.skipUnless(shutil.which("dot"), "Graphviz required")
    def test_reference_feedback(self):
        reference = {"width":100,"height":60,"landmarks":{"context":[10,10,20,10]}}
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)/"reference"
            report = compose(self.spec,out,["context"],palette="classic",reference=reference)
            ranking = report["reference_ranking"]
            self.assertEqual(len(ranking["candidates"]),4)
            self.assertIsNone(ranking["selected"])
            self.assertTrue(all("loss" in row for row in ranking["candidates"]))
            self.assertEqual(json.loads((out/"reference.json").read_text()), reference)
            for row, candidate in zip(ranking["candidates"],report["candidates"]):
                self.assertEqual(row["eligible"],candidate["eligible_for_review"])
