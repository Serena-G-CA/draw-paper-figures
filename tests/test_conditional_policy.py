import math
import unittest
from xml.etree import ElementTree as ET
from paperfig.policy_geometry import energy, score, density, mode_squared
from paperfig.conditional_policy import render


class ConditionalPolicyTests(unittest.TestCase):
    def test_conditional_derivative(self):
        h = 1e-6
        for o in (-1, -.5, 0, .5, 1):
            for a in (-.9, -.3, 0, .3, .9):
                self.assertAlmostEqual(score(a,o), -(energy(a+h,o)-energy(a-h,o))/(2*h), places=6)
            for sign in (-1, 1):
                a = sign*math.sqrt(mode_squared(o))
                self.assertAlmostEqual(energy(a,o), 0)
                self.assertAlmostEqual(density(a,o), 1)
                self.assertAlmostEqual(score(a,o), 0)

    def test_field_arrow_directions(self):
        root = ET.fromstring(render())
        arrows = [e.attrib for e in root.iter() if 'data-score' in e.attrib]
        self.assertGreater(len(arrows), 80)
        for arrow in arrows:
            o,a,s = (float(arrow[k]) for k in ('data-o','data-a','data-score'))
            _,start,end = arrow['d'][1:].replace('V',' ').split()
            self.assertAlmostEqual(s, score(a,o), places=6)
            self.assertGreater((float(start)-float(end))*s, 0)
            self.assertTrue(22 <= float(end) <= 134)

    def test_deterministic(self):
        self.assertEqual(render(), render())
