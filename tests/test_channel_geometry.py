import hashlib
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET
from paperfig.channel_geometry import COLORS, render


class ChannelGeometryTests(unittest.TestCase):
    def test_identity(self):
        for n in range(2, 6):
            root = ET.fromstring(render(n))
            cells = [e for e in root.iter() if 'data-channel' in e.attrib]
            self.assertEqual(len(cells), 4*n)
            for stage in ('feature', 'descriptor', 'weight', 'output'):
                rows = [e for e in cells if e.get('data-stage') == stage]
                self.assertEqual([int(e.get('data-channel')) for e in rows], list(range(1, n+1)))
                self.assertEqual([(e.get('fill'), e.get('stroke')) for e in rows], list(COLORS[:n]))

    def test_flow_roles(self):
        for n in range(2, 6):
            root = ET.fromstring(render(n))
            self.assertEqual([e.get('data-flow') for e in root.iter() if e.get('data-flow')],
                             ['transform', 'squeeze', 'excite', 'feature_to_scale', 'weight_to_scale', 'scaled_output'])
            self.assertEqual(len([e for e in root.iter() if e.get('data-op') == 'channel_multiply']), 1)

    def test_determinism(self):
        for n in range(2, 6):
            self.assertEqual(render(n), render(n))

    def test_invalid_counts(self):
        for n in (True, 0, 1, 6, 2.5, '4', None):
            with self.subTest(n=n), self.assertRaises(ValueError):
                render(n)

    def test_frozen_source(self):
        p = Path(__file__).resolve().parents[1] / 'benchmark/real_papers/rounds/senet/baseline.svg'
        self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),
                         '49e0da9b1f2532475013f8b9938147867730423a66913e6567d119872c70688e')


if __name__ == '__main__':
    unittest.main()
