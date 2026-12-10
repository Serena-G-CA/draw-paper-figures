import unittest
from xml.etree import ElementTree as ET
from paperfig.token_layout import render

class TokenLayoutTests(unittest.TestCase):
    def test_index_identity(self):
        for rows, cols, visible in [(3,4,[10,1,5]), (2,2,[0]), (5,5,[0,3,8,12,19,24])]:
            root=ET.fromstring(render(rows,cols,visible))
            cells=[x.attrib for x in root.iter() if 'data-stage' in x.attrib]
            def stage(name):
                return {int(x['data-index']):x['data-role'] for x in cells if x['data-stage']==name}
            expected={i:'visible' if i in visible else 'mask' for i in range(rows*cols)}
            self.assertEqual(stage('input'),expected)
            self.assertEqual(stage('restored'),expected)
            self.assertEqual(stage('encoded'),{i:'visible' for i in visible})
            self.assertEqual(stage('output'),{i:'prediction' for i in range(rows*cols)})
            self.assertEqual(len(cells),3*rows*cols+len(visible))
    def test_invalid(self):
        for args in [(3,4,[]),(3,4,[1,1]),(3,4,[12]),(3,4,[True]),(3,4,list(range(7))),(2,2,list(range(4))),(True,4,[1])]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                render(*args)
    def test_deterministic(self):
        self.assertEqual(render(3,4,[1,5,10]),render(3,4,[10,5,1]))

if __name__=='__main__':
    unittest.main()
