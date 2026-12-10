import unittest
from xml.etree import ElementTree as ET
from paperfig.conditioning import causal_mask, render

class ConditioningTests(unittest.TestCase):
    def test_causality(self):
        for n in range(2,7):
            mask=causal_mask(n)
            self.assertEqual(len(mask),n)
            self.assertEqual(sum(map(sum,mask)),n*(n+1)//2)
            self.assertEqual(mask,[[j<=i for j in range(n)] for i in range(n)])
    def test_svg_matrix(self):
        for n in range(2,7):
            root=ET.fromstring(render(n))
            cells=[e.attrib for e in root.iter() if 'data-allowed' in e.attrib]
            tokens=[e.attrib['data-token'] for e in root.iter() if 'data-token' in e.attrib]
            self.assertEqual(len(cells),n*n)
            self.assertEqual(tokens,list(map(str,range(n))))
            self.assertEqual({(int(c['data-query']),int(c['data-key'])) for c in cells}, {(i,j) for i in range(n) for j in range(n)})
            for c in cells:
                i,j=int(c['data-query']),int(c['data-key'])
                self.assertEqual(c['data-allowed'],str(j<=i).lower())
                self.assertTrue(0<=float(c['x'])<=480-float(c['width']))
                self.assertTrue(0<=float(c['y'])<=218-float(c['height']))
    def test_invalid(self):
        for n in (True,0,1,7,2.5,'4',None):
            with self.subTest(n=n),self.assertRaises(ValueError): render(n)
    def test_determinism(self):
        self.assertEqual(render(5),render(5))

if __name__=='__main__': unittest.main()
