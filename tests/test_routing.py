import unittest
from paperfig.routing import (detour, route_hits, crossing_pairs, proper_cross,
                              graphviz_routes, choose_label, label_box, overlap,
                              label_node_conflicts)
from paperfig.layout import score_candidate

def rect(x,y,w,h): return dict(x=x,y=y,w=w,h=h)

class RoutingTests(unittest.TestCase):
    def test_shared_overlap_coordinates(self):
        from paperfig.routing import intersects, overlapping_pairs
        self.assertTrue(intersects((10,10,4,4),(12,12,4,4)))
        self.assertTrue(intersects((10,10,14,14),(12,12,16,16),1,corners=True))
        self.assertFalse(intersects((10,10,14,14),(13,13,16,16),1,corners=True))
        self.assertEqual(overlapping_pairs([("a",(10,10,4,4)),("b",(12,12,4,4)),("c",(30,30,1,1))]),[["a","b"]])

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


class PolishTests(unittest.TestCase):
    def test_label_avoids_node(self):
        node=dict(x=40,y=30,w=30,h=40)
        pos=choose_label("edge",8,[(10,50),(100,50)],[node],[],120,100)
        self.assertEqual(overlap(label_box("edge",*pos,8),(40,30,30,40)),0)
        self.assertEqual(pos,choose_label("edge",8,[(10,50),(100,50)],[node],[],120,100))

    def test_label_near_segment_end(self):
        nodes = [dict(x=25,y=20,w=55,h=60)]
        pos = choose_label("x", 8, [(10,50),(100,50)], nodes, [], 120, 100)
        self.assertEqual(overlap(label_box("x",*pos,8),(25,20,55,60)),0)

    def test_label_avoids_previous_label(self):
        path=[(10,50),(110,50)]
        a=choose_label("label",8,path,[],[],120,100)
        b=choose_label("label",8,path,[],[label_box("label",*a,8)],120,100)
        self.assertEqual(overlap(label_box("label",*a,8),label_box("label",*b,8)),0)

    def test_audit(self):
        nodes={"a":dict(x=0,y=0,w=30,h=30)}
        boxes={"edge_label_0":(5,5,10,10),"node_label_0_0":(5,5,10,10)}
        self.assertEqual(label_node_conflicts(boxes,nodes,{}),[["edge_label_0","a"]])
