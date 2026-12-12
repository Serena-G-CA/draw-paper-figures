import unittest
from paperfig.reference_geometry import geometry, compare, rank, graph_landmarks


def page(x=10, scale=1):
    return dict(width=100*scale, height=60*scale,
                landmarks={"a":[x*scale,10*scale,20*scale,10*scale]})


class ReferenceGeometryTests(unittest.TestCase):
    def test_scale_invariance(self):
        self.assertEqual(compare(page(), page(scale=3))["loss"], 0)
        self.assertAlmostEqual(compare(page(), page(20))["metrics"]["center"], .1)

    def test_gate_and_tie(self):
        candidates = [{"id":"unsafe","geometry":page(),"eligible_for_review":False},
                      {"id":"b","geometry":page(20),"eligible_for_review":True},
                      {"id":"a","geometry":page(20),"eligible_for_review":True},
                      {"id":"bad","geometry":page(99),"eligible_for_review":True}]
        result = rank(page(), candidates)
        self.assertEqual(result["geometry_preference"], "a")
        self.assertIsNone(result["selected"])
        self.assertFalse(result["candidates"][-1]["eligible"])
        self.assertIsNone(rank(page(), candidates[:1])["geometry_preference"])

    def test_invalid(self):
        for bad in (page(99), dict(width=0,height=60,landmarks={"a":[1,1,1,1]})):
            with self.assertRaises(ValueError):
                geometry(**bad)
        with self.assertRaises(ValueError):
            compare(page(), dict(width=100,height=60,landmarks={"b":[1,1,1,1]}))

    def test_graph_landmarks(self):
        graph = {"bb":"10,20,110,80","objects":[
            {"name":"a","pos":"30,65","width":str(20/72),"height":str(10/72)}]}
        result = graph_landmarks(graph, ["a"])
        self.assertAlmostEqual(compare(page(), result)["loss"], 0)
        with self.assertRaises(ValueError):
            graph_landmarks(graph, ["missing"])
