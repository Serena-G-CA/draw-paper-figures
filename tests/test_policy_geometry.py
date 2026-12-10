import unittest
import math
from xml.etree import ElementTree as ET
from paperfig.policy_geometry import energy, score, density, render

class GeometryTests(unittest.TestCase):
    def test_score_derivative(self):
        h=1e-6
        for a in [i/20 for i in range(-20,21)]:
            self.assertAlmostEqual(score(a),-(energy(a+h)-energy(a-h))/(2*h),places=6)
    def test_modes(self):
        for a in (-0.6,0.6):
            self.assertAlmostEqual(energy(a),0)
            self.assertAlmostEqual(density(a),1)
            self.assertAlmostEqual(score(a),0)
        self.assertLess(density(0),density(0.6))
    def test_svg_score_arrows(self):
        root=ET.fromstring(render())
        arrows=[e.attrib for e in root.iter() if 'data-score' in e.attrib]
        self.assertEqual(len(arrows),6)
        for arrow in arrows:
            a=float(arrow['data-a']); s=float(arrow['data-score'])
            start,_,end=arrow['d'][1:].replace('H',' ').split()
            self.assertAlmostEqual(s,score(a),places=7)
            self.assertEqual(math.copysign(1,float(end)-float(start)),math.copysign(1,s))
    def test_determinism(self):
        self.assertEqual(render(),render())

if __name__=='__main__': unittest.main()
