import shutil
import tempfile
import unittest
from pathlib import Path
from paperfig.renderproof import check_rendered

class RenderProofTests(unittest.TestCase):
    def check(self, label, width=80):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)/"sample.svg"
            p.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="200pt" height="100pt" viewBox="0 0 200 100" font-family="Liberation Serif" font-size="10"><rect id="box" x="20" y="20" width="%s" height="26" fill="white" stroke="black"/>%s</svg>' % (width,label))
            return check_rendered(p, 200)

    def test_unannotated_is_unavailable(self):
        self.assertEqual(self.check('<text x="40" y="36">test</text>')["status"],"unavailable")

    @unittest.skipUnless(shutil.which("inkscape"),"Inkscape unavailable")
    def test_rendered_padding_and_center(self):
        good = self.check('<text id="label" data-label-for="box" x="60" y="36" text-anchor="middle">test</text>')
        self.assertEqual(good["status"],"measured")
        self.assertEqual(good["checked"],1)
        self.assertFalse(good["issues"])
        bad = self.check('<text id="label" data-label-for="box" x="23" y="24">very long label</text>',25)
        self.assertIn("overflow",bad["issues"][0]["flags"])
        self.assertIn("off_center",bad["issues"][0]["flags"])

    def test_unknown_container(self):
        with self.assertRaises(ValueError):
            self.check('<text id="label" data-label-for="missing">test</text>')
