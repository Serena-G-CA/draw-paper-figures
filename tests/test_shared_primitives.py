import unittest
from paperfig._svg import arrow_marker, document, finish
from paperfig.routing import cubic_points


class SharedPrimitivesTests(unittest.TestCase):
    def test_svg_serialization(self):
        marker = arrow_marker(5)
        self.assertIn('markerWidth="5" markerHeight="5"', marker)
        parts = document(218, marker)
        self.assertEqual(parts[0], '<svg xmlns="http://www.w3.org/2000/svg" width="480pt" height="218pt" viewBox="0 0 480 218" font-family="Times New Roman, Liberation Serif, serif" font-size="9" fill="#25282B">')
        self.assertEqual(parts[1], '<rect width="480" height="218" fill="white"/>')
        self.assertEqual(parts[2], marker)
        self.assertEqual(document(218, marker, marker_first=True), [parts[0], marker, parts[1]])
        self.assertEqual(finish(parts), "\n".join(parts + ["</svg>", ""]))
        self.assertEqual(len(parts), 3)

    def test_cubic_samples_and_segment_order(self):
        points = [(0,0),(1,0),(2,0),(3,0),(4,0),(5,0),(6,0)]
        self.assertEqual(list(cubic_points(points, (0.,.5,1.))),
                         [(0,0),(1.5,0),(3,0),(3,0),(4.5,0),(6,0)])
        self.assertEqual(list(cubic_points(points, (.25,1.))),
                         [(0.75,0),(3,0),(3.75,0),(6,0)])
        for invalid in ([], points[:3], points[:5]):
            self.assertEqual(list(cubic_points(invalid, (0.,1.))), [])
