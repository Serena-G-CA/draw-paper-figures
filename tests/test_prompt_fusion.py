import unittest
from xml.etree import ElementTree as ET
from paperfig.prompt_fusion import render

class FusionTests(unittest.TestCase):
    def test_routes(self):
        for n in range(1,5):
            root=ET.fromstring(render(n))
            edges={(e.attrib['data-source'],e.attrib['data-target']) for e in root.iter() if 'data-source' in e.attrib}
            self.assertEqual(edges,{('image','encoder'),('encoder','cache'),('cache','add'),('mask','conv'),('conv','add'),('add','decoder'),('sparse','prompt'),('prompt','decoder')} | {('decoder',f'mask{i}') for i in range(n)})
    def test_candidate_identity(self):
        for n in range(1,5):
            root=ET.fromstring(render(n))
            self.assertEqual([e.attrib['data-candidate'] for e in root.iter() if 'data-candidate' in e.attrib],list(map(str,range(n))))
            self.assertEqual(len([e for e in root.iter() if (e.text or '').startswith('score ')]),n)
    def test_invalid(self):
        for n in (True,0,5,2.5,'3',None):
            with self.assertRaises(ValueError): render(n)
    def test_deterministic(self):
        self.assertEqual(render(),render())

if __name__=='__main__': unittest.main()
