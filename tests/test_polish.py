import unittest
from paperfig.polish import choose_label,label_box,overlap,label_node_conflicts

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
