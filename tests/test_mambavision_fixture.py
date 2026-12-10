import hashlib
from pathlib import Path
import unittest
from xml.etree import ElementTree as ET

FIXTURE = Path(__file__).resolve().parents[1] / 'benchmark/real_papers/rounds/mambavision'


class MambaVisionFixtureTests(unittest.TestCase):
    def test_frozen_source(self):
        self.assertEqual(hashlib.sha256((FIXTURE / 'baseline.svg').read_bytes()).hexdigest(),
                         '4d6b732256c833923e34f1509a90583cc581e53f03bf4ac5350710e3ac9a5988')

    def test_exact_branch_paths(self):
        root = ET.parse(FIXTURE / 'revised.svg').getroot()
        paths = [('input', 'linear1', 'conv1', 'act1', 'scan', 'concat', 'outproj', 'output'),
                 ('input', 'linear2', 'conv2', 'act2', 'concat', 'outproj', 'output')]
        expected = {(a, b) for path in paths for a, b in zip(path, path[1:])}
        edges = [(e.get('data-from'), e.get('data-to')) for e in root.iter() if 'data-from' in e.attrib]
        self.assertEqual(len(edges), len(expected))
        self.assertEqual(set(edges), expected)

    def test_matched_geometry(self):
        root = ET.parse(FIXTURE / 'revised.svg').getroot()
        ops = {e.get('data-op'): e for e in root.iter() if 'data-op' in e.attrib}
        for a, b, keys in [('conv1', 'conv2', ('x', 'width', 'height', 'rx')),
                           ('act1', 'act2', ('cx', 'r'))]:
            self.assertEqual(ops[a].tag, ops[b].tag)
            for key in keys:
                self.assertEqual(ops[a].get(key), ops[b].get(key))
        self.assertEqual(float(ops['conv2'].get('y')) - float(ops['conv1'].get('y')), 60)
        self.assertEqual(float(ops['act2'].get('cy')) - float(ops['act1'].get('cy')), 60)
        self.assertEqual(ops['linear1'].get('d'), 'M64 16L111 20V38L64 42Z')
        self.assertEqual(ops['linear2'].get('d'), 'M64 76L111 80V98L64 102Z')
