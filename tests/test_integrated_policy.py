import math
import unittest
from xml.etree import ElementTree as ET
from paperfig.conditional_policy import ring_energy, ring_score, ring_curves, render_integrated


class IntegratedPolicyTests(unittest.TestCase):
    def test_ring_derivative(self):
        h = 1e-6
        for o in (-1, -.4, 0, .4, 1):
            for a in (-1, -.4, 0, .4, 1):
                self.assertAlmostEqual(ring_score(a,o), -(ring_energy(a+h,o)-ring_energy(a-h,o))/(2*h), places=6)

    def test_contour_is_closed_and_zero_energy(self):
        curve, = ring_curves()
        self.assertAlmostEqual(math.dist(curve[0],curve[-1]),0)
        for o,a in curve:
            self.assertAlmostEqual(ring_energy(a,o),0)
            self.assertAlmostEqual(ring_score(a,o),0)

    def test_integrated_arrows(self):
        root = ET.fromstring(render_integrated())
        arrows = [e.attrib for e in root.iter() if 'data-score' in e.attrib]
        self.assertGreater(len(arrows),80)
        for arrow in arrows:
            o,a,s = (float(arrow[k]) for k in ('data-o','data-a','data-score'))
            _,start,end = arrow['d'][1:].replace('V',' ').split()
            self.assertAlmostEqual(s,ring_score(a,o),places=6)
            self.assertGreater((float(start)-float(end))*s,0)
            self.assertTrue(23 <= float(end) <= 103)
        self.assertEqual(render_integrated(),render_integrated())
