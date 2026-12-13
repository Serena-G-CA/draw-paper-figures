import copy
import json
from pathlib import Path
import shutil
import tempfile
import unittest

from paperfig.core import compile_dot, SpecError
from paperfig.editorial import compose, fingerprint, concerns, spacing_grid, adaptive_proposals, best_spacing, search_candidates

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

    def test_spacing_grid(self):
        self.assertEqual(len(spacing_grid()), 6)
        original = compile_dot(self.spec)
        revised = compile_dot(self.spec, spacing_points=(20,44))
        self.assertEqual(original.replace("nodesep=0.30", "nodesep=0.20"), revised)
        for bad in ((0,44), (True,44), (20,91), (20,), "20"):
            with self.assertRaises(SpecError):
                compile_dot(self.spec, spacing_points=bad)
        with self.assertRaises(ValueError):
            compose(self.spec, "unused", ["context"], optimize=True)

    @unittest.skipUnless(shutil.which("dot"), "Graphviz required")
    def test_optimized_reference(self):
        reference = {"width":100,"height":60,"landmarks":{"context":[10,10,20,10]}}
        with tempfile.TemporaryDirectory() as tmp:
            report = compose(self.spec,Path(tmp)/"grid",["context"],palette="classic",
                             reference=reference,optimize=True)
            self.assertEqual(len(report["candidates"]),10)
            self.assertTrue(all(r["graph_identity_matches_baseline"] for r in report["candidates"]))
            rows = report["reference_ranking"]["candidates"]
            self.assertTrue(all("loss" in r for r in rows))
            old = [r["loss"] for r in rows[:4] if r["eligible"]]
            new = [r["loss"] for r in rows if r["eligible"]]
            if old:
                self.assertLessEqual(min(new),min(old))
            self.assertIsNone(report["selected"])

    def test_adaptive_policy(self):
        self.assertEqual(adaptive_proposals((10,10), {(22,10)}, 12), [(10,22)])
        self.assertEqual(best_spacing({(20,30):.2,(30,44):.1}), (30,44))
        self.assertEqual(best_spacing({(20,30):.1,(30,44):.1}), (20,30))
        self.assertIsNone(best_spacing({}))
        for bad in (-1,13,True):
            with self.assertRaises(ValueError):
                compose(self.spec,"unused",["context"],adaptive_budget=bad)
        with self.assertRaises(ValueError):
            compose(self.spec,"unused",["context"],adaptive_budget=1)

    @unittest.skipUnless(shutil.which("dot") and shutil.which("inkscape"), "render tools required")
    def test_adaptive_reference(self):
        reference = {"width":100,"height":60,"landmarks":{"context":[10,10,20,10]}}
        with tempfile.TemporaryDirectory() as tmp:
            report = compose(self.spec,Path(tmp)/"adaptive",["context"],palette="classic",
                             reference=reference,adaptive_budget=3)
            search = report["adaptive_search"]
            rows = report["reference_ranking"]["candidates"]
            self.assertLessEqual(search["evaluated"],3)
            self.assertEqual(len(rows),4+search["evaluated"])
            self.assertEqual(len({r["id"] for r in rows}),len(rows))
            old = [r["loss"] for r in rows[:4] if r["eligible"]]
            new = [r["loss"] for r in rows if r["eligible"]]
            if old:
                self.assertLessEqual(min(new),min(old))
            if any(r["eligible"] for r in rows[1:4]):
                self.assertGreater(search["evaluated"],0)
            self.assertIsNone(report["selected"])

    def test_live_search_policy(self):
        for delta, expected in ((.2,(42,44)),(-.2,(18,44)),(0,(18,44))):
            trace, observations, feedback = [], {}, {}
            gen = search_candidates([("editorial-normal",(30,44))],
                                    observations, 1, trace, feedback)
            self.assertEqual(next(gen), ("editorial-normal",(30,44)))
            observations[(30,44)] = .1
            feedback[(30,44)] = delta
            self.assertEqual(next(gen)[1],expected)
            self.assertEqual(len(list(gen)),0)
            self.assertEqual(len(trace),1)
        trace = []
        self.assertEqual(list(search_candidates([],{},8,trace,{})),[])
        self.assertEqual(trace,[])

    def test_semantic_glyphs(self):
        original = compile_dot(self.spec)
        revised = compile_dot(self.spec, glyphs={"context":"operation"})
        self.assertIn("shape=ellipse", revised)
        self.assertEqual(original, compile_dot(self.spec, glyphs={}))
        for bad in ({"context":"dataset"},{"absent":"operation"},{"context":"bad"}):
            with self.assertRaises(SpecError):
                compile_dot(self.spec, glyphs=bad)
        with self.assertRaises(SpecError):
            compile_dot(self.spec, open_context=["context"], glyphs={"context":"operation"})

    @unittest.skipUnless(shutil.which("dot"), "Graphviz required")
    def test_glyph_render(self):
        with tempfile.TemporaryDirectory() as tmp:
            report = compose(self.spec,Path(tmp)/"glyph",glyphs={"context":"operation"})
            self.assertEqual(report["approved_glyphs"],{"context":"operation"})
            self.assertTrue(all(r["graph_identity_matches_baseline"] for r in report["candidates"]))
            self.assertIsNone(report["selected"])

    @unittest.skipUnless(shutil.which("dot"), "Graphviz required")
    def test_glyph_ablation(self):
        reference = {"width":100,"height":60,"landmarks":{"context":[10,10,20,10]}}
        glyphs = {"context":"operation"}
        with tempfile.TemporaryDirectory() as tmp:
            report = compose(self.spec,Path(tmp)/"ablation",glyphs=glyphs,
                             reference=reference,glyph_ablation=True)
            rows = report["candidates"]
            self.assertEqual(len(rows),5)
            self.assertEqual(rows[-1]["id"],"ablate-context")
            self.assertEqual(rows[-1]["glyphs"],{})
            self.assertTrue(all(r["graph_identity_matches_baseline"] for r in rows))
            self.assertEqual(len(report["reference_ranking"]["candidates"]),5)
            self.assertIsNone(report["selected"])
        with self.assertRaises(ValueError):
            compose(self.spec,"unused",glyphs=glyphs,glyph_ablation=True)

    def test_invalid_approved_nodes_fail_before_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)/"bundle"
            with self.assertRaises(ValueError):
                compose(self.spec, out, ["candidate"], palette="classic")
            self.assertFalse(out.exists())

    def test_boolean_controls_are_strict(self):
        for kwargs in ({"optimize":"yes"}, {"glyph_ablation":1}):
            with tempfile.TemporaryDirectory() as tmp:
                with self.assertRaises(ValueError):
                    compose(self.spec, Path(tmp)/"bundle", ["context"],
                            palette="classic", **kwargs)
