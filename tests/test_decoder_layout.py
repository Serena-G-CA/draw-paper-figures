import unittest
from xml.etree import ElementTree as ET
from paperfig.decoder_layout import BLOCK, operations, render

class DecoderTests(unittest.TestCase):
    def test_order(self):
        for n in range(1,9):
            self.assertEqual(operations(n),BLOCK*n+(('cross','token','image'),))
    def test_query_and_update(self):
        for n in range(1,9):
            root=ET.fromstring(render(n))
            steps=[e.attrib for e in root.iter() if 'data-step' in e.attrib]
            self.assertEqual([(s['data-op'],s['data-query'],s['data-kv'] or None) for s in steps],list(BLOCK))
            self.assertTrue(all(s['data-query']==s['data-update'] for s in steps))
            self.assertEqual([e.attrib['data-repeat'] for e in root.iter() if 'data-repeat' in e.attrib],[str(n)])
    def test_invalid(self):
        for n in (True,0,9,1.5,'2',None):
            with self.assertRaises(ValueError): render(n)
    def test_determinism(self):
        self.assertEqual(render(),render())

if __name__=='__main__': unittest.main()
