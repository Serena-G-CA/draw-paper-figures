import unittest
from xml.etree import ElementTree as ET
from paperfig.axis_mixing import render


class AxisMixingTests(unittest.TestCase):
    def test_all_shapes(self):
        for s in range(2, 6):
            for c in range(2, 6):
                root = ET.fromstring(render(s, c))
                cells = [e.attrib for e in root.iter() if 'data-stage' in e.attrib]
                for stage, count in [('X', s), ('U', c), ('Y', 0)]:
                    group = [e for e in cells if e['data-stage'] == stage]
                    self.assertEqual(len(group), s*c)
                    self.assertEqual({(int(e['data-token']), int(e['data-channel'])) for e in group}, {(i,j) for i in range(s) for j in range(c)})
                    selected = {(int(e['data-token']), int(e['data-channel'])) for e in group if e['data-selected']=='true'}
                    expected = {(i,0) for i in range(s)} if stage=='X' else {(0,j) for j in range(c)} if stage=='U' else set()
                    self.assertEqual(selected, expected)
                    self.assertEqual(len(selected), count)

    def test_residual_and_operators(self):
        root = ET.fromstring(render())
        self.assertEqual({e.get('data-axis') for e in root.iter() if 'data-axis' in e.attrib}, {'token','channel'})
        self.assertEqual({e.get('data-merge') for e in root.iter() if 'data-merge' in e.attrib}, {'token','channel'})
        self.assertEqual({e.get('data-flow') for e in root.iter() if 'data-flow' in e.attrib}, {f'{axis}_{role}' for axis in ('token','channel') for role in ('input','update','output','skip')})

    def test_invalid_and_deterministic(self):
        for value in (True, 1, 6, 2.5, '3', None):
            with self.assertRaises(ValueError): render(value, 3)
            with self.assertRaises(ValueError): render(3, value)
        self.assertEqual(render(), render())

if __name__ == '__main__': unittest.main()
