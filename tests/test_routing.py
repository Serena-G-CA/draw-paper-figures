import unittest
from paperfig.routing import (detour, route_hits, crossing_pairs, proper_cross,
                              graphviz_routes)
from paperfig.layout import score_candidate

def rect(x,y,w,h): return dict(x=x,y=y,w=w,h=h)

class RoutingTests(unittest.TestCase):
    def test_detour(self):
        a,b,o=rect(10,30,20,20),rect(110,30,20,20),rect(60,20,20,40)
        original=[(30,40),(110,40)]
        self.assertTrue(route_hits(original,o))
        path=detour(original,a,b,[o],140,100)
        self.assertEqual((path[0],path[-1]),(original[0],original[-1]))
        self.assertFalse(route_hits(path,o))
        self.assertFalse(route_hits(path,a))
        self.assertFalse(route_hits(path,b))
        self.assertTrue(all(x[0]==y[0] or x[1]==y[1] for x,y in zip(path,path[1:])))
        self.assertEqual(path,detour(original,a,b,[o],140,100))

    def test_no_change_or_failure(self):
        a,b=rect(10,30,20,20),rect(110,30,20,20)
        p=[(30,40),(110,40)]
        self.assertEqual(detour(p,a,b,[rect(60,0,20,10)],140,100),p)
        self.assertEqual(detour(p,a,b,[rect(60,0,20,100)],140,100),p)

    def test_crossings(self):
        paths=[[(0,0),(10,10)],[(0,10),(10,0)],[(10,10),(12,12)]]
        self.assertEqual(crossing_pairs(paths)["pairs"],[[0,1]])
        self.assertEqual(crossing_pairs(paths,1)["status"],"partial")
        self.assertFalse(proper_cross((0,0),(10,0),(3,0),(5,0)))

    def test_graphviz_proxy(self):
        g={"edges":[{"_draw_":[{"op":"L","points":[[0,0],[10,10]]}]},
                    {"_draw_":[{"op":"L","points":[[0,10],[10,0]]}]}]}
        self.assertEqual(graphviz_routes(g)["pairs"],[[0,1]])

    def test_layout_prefers_fewer_crossings_after_typography(self):
        t={"errors":[],"warnings":[]}
        g={"status":"estimated","possible_outside":[],"possible_overlaps":[],
           "edge_crossings":{"status":"estimated","pairs":[]}}
        bad=dict(g,edge_crossings={"status":"estimated","pairs":[[0,1]]})
        self.assertLess(score_candidate(t,g,300,0),score_candidate(t,bad,100,1))
        self.assertLess(score_candidate(t,bad,100,1),
                        score_candidate(dict(t,errors=["small"]),g,100,0))
