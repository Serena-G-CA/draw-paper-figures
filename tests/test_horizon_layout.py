import unittest
from xml.etree import ElementTree as ET
from paperfig.horizon_layout import render

class HorizonTests(unittest.TestCase):
    def test_index_contract(self):
        for o,p,a in [(3,6,4),(1,1,1),(6,9,4),(2,8,8),(4,4,1)]:
            root=ET.fromstring(render(o,p,a))
            cells=[e.attrib for e in root.iter() if 'data-lane' in e.attrib]
            for cycle,d in enumerate((0,a)):
                def lane(name):
                    return [int(c['data-index']) for c in cells if c['data-cycle']==str(cycle) and c['data-lane']==name]
                self.assertEqual(lane('observe'),list(range(d-o+1,d+1)))
                self.assertEqual(lane('predict'),list(range(d,d+p)))
                self.assertEqual(lane('execute'),list(range(d,d+a)))
                tail=[int(c['data-index']) for c in cells if c['data-cycle']==str(cycle) and c['data-role']=='planned_tail']
                self.assertEqual(tail,list(range(d+a,d+p)))
            self.assertEqual(len(cells),2*(o+p+a))
    def test_invalid(self):
        for args in [(True,4,2),(0,4,2),(2,3,4),(2,0,0),(6,10,10),(7,2,1),(2,11,2)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                render(*args)
    def test_coordinates(self):
        for o in range(1,7):
            for p in range(1,11):
                for a in range(1,p+1):
                    if o+p+a-1>18: continue
                    root=ET.fromstring(render(o,p,a))
                    cells=[e.attrib for e in root.iter() if 'data-lane' in e.attrib]
                    by_index={}
                    for c in cells:
                        x=float(c['x']); w=float(c['width'])
                        self.assertGreaterEqual(x,120); self.assertLessEqual(x+w,480)
                        key=int(c['data-index']); self.assertEqual(by_index.setdefault(key,x),x)
    def test_deterministic(self):
        self.assertEqual(render(3,6,4),render(3,6,4))

if __name__=='__main__': unittest.main()
