import json
import shutil
import tempfile
import unittest
from pathlib import Path
from paperfig.critic import critique, fingerprint
from paperfig.design_system import svg_context

ROOT=Path(__file__).resolve().parents[1]/"benchmark/critic_demo/"


class CriticTests(unittest.TestCase):
    def test_repair_preserves_content_and_originals(self):
        spec=json.loads((ROOT/"design.json").read_text())
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/"proof"
            result=critique(**spec,directory=ROOT,out=out)
            self.assertTrue(result["accepted_proxy_improvement"],result)
            self.assertEqual(result["after"]["status"],"clear")
            for fig in spec["figures"]:
                name=fig["svg"]
                self.assertEqual((ROOT/name).read_bytes(),(out/"original"/name).read_bytes())
                a,_=svg_context(out/"original"/name,240)
                b,_=svg_context(out/"candidate"/name,240)
                self.assertEqual(fingerprint(a),fingerprint(b))
            with self.assertRaises(FileExistsError):
                critique(**spec,directory=ROOT,out=out)

    def test_no_change_to_labels_or_indirect_content(self):
        spec=json.loads((ROOT/"design.json").read_text())
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            shutil.copy(ROOT/"forecast.svg",p/"forecast.svg")
            source=(ROOT/"skill.svg").read_text().replace("GenCast</text>","WRONG</text>")
            (p/"skill.svg").write_text(source)
            report=critique(**spec,directory=p,out=p/"one")
            self.assertIn("WRONG",(p/"one/candidate/skill.svg").read_text())
            self.assertEqual(report["after"]["status"],"fail")
            source=source.replace('stroke="#A05250"','style="stroke:#A05250" stroke="#A05250"')
            (p/"skill.svg").write_text(source)
            report=critique(**spec,directory=p,out=p/"two")
            self.assertFalse(report["accepted_proxy_improvement"])
            self.assertEqual(source,(p/"two/candidate/skill.svg").read_text())

    @unittest.skipUnless(shutil.which("inkscape"),"Inkscape not installed")
    def test_real_preview(self):
        spec=json.loads((ROOT/"design.json").read_text())
        with tempfile.TemporaryDirectory() as tmp:
            result=critique(**spec,directory=ROOT,out=Path(tmp)/"proof",previews=True)
            self.assertTrue(result["accepted_proxy_improvement"],result)
            self.assertTrue(all(v["status"]=="rendered" and v["width_px"]==480
                                for x in result["figures"] for v in x["previews"].values()))
