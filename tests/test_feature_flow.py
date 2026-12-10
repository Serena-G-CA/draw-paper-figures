import hashlib
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET
from paperfig.feature_flow import render

class FeatureFlowTests(unittest.TestCase):
    def test_provenance(self):
        for n in range(2,6):
            root=ET.fromstring(render(n))
            cells=[e.attrib for e in root.iter() if 'data-feature' in e.attrib]
            self.assertEqual([(int(c['data-state']),int(c['data-feature'])) for c in cells],[(i,j) for i in range(n+1) for j in range(i+1)])
            styles={}
            for c in cells:
                pair=c['fill'],c['stroke']
                self.assertEqual(styles.setdefault(c['data-feature'],pair),pair)
                self.assertGreaterEqual(float(c['x']),0)
                self.assertLessEqual(float(c['x'])+float(c['width']),420)
            self.assertEqual(len(set(styles.values())),n+1)
    def test_concat_contract(self):
        for n in range(2,6):
            root=ET.fromstring(render(n))
            for attr,start,end in [('data-merge',1,n+1),('data-layer',1,n+1),('data-carry',0,n),('data-result',1,n+1),('data-input',1,n+1),('data-new',1,n+1)]:
                self.assertEqual([int(e.get(attr)) for e in root.iter() if attr in e.attrib],list(range(start,end)))
    def test_invalid(self):
        for n in (True,0,1,6,2.5,'4',None):
            with self.subTest(n=n),self.assertRaises(ValueError): render(n)
    def test_determinism(self):
        self.assertEqual(render(),render())
    def test_frozen_source(self):
        p=Path(__file__).resolve().parents[1]/'benchmark/real_papers/rounds/densenet/baseline.svg'
        self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),'dc90ff7319d318292fde7acee015ae95127e65efaa19b2837611da6cf9bc45a1')

if __name__=='__main__': unittest.main()
