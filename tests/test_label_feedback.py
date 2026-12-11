import shutil
import tempfile
import unittest
from pathlib import Path

from paperfig.label_feedback import pair_findings, measure, no_new_overlaps


class LabelFeedbackTests(unittest.TestCase):
    def test_insertion_scale_and_near_contact(self):
        b={"a":(0,0,10,10),"b":(9,2,10,10),"c":(20,2,10,10)}
        r=pair_findings(b,1)
        self.assertEqual([(x["labels"],x["kind"]) for x in r],
                         [(["a","b"],"overlap"),(["b","c"],"near")])
        self.assertEqual(len(pair_findings(b,2)),1)

    def test_fail_closed_and_pair_identity(self):
        baseline={"status":"measured","labels":3,"findings":[
            {"labels":["a","b"],"kind":"overlap"}]}
        candidate={"status":"measured","labels":3,"findings":[
            {"labels":["b","c"],"kind":"overlap"}]}
        self.assertFalse(no_new_overlaps(baseline,candidate))
        self.assertTrue(no_new_overlaps(baseline,dict(candidate,findings=[])))
        self.assertFalse(no_new_overlaps(baseline,dict(candidate,status="partial")))
        self.assertFalse(no_new_overlaps(None,candidate))
        self.assertFalse(no_new_overlaps(baseline,dict(candidate,labels=2)))

    @unittest.skipUnless(shutil.which("inkscape"),"Inkscape required")
    def test_actual_rendered_text_and_source_unchanged(self):
        raw=('<svg xmlns="http://www.w3.org/2000/svg" width="240pt" height="80pt" '
             'viewBox="0 0 240 80" font-size="12">'
             '<g class="node" id="a"><text x="15" y="30">Example</text></g>'
             '<g class="node" id="b"><text x="15" y="30">Example</text></g>'
             '<g class="node" id="c"><text x="170" y="65">Far</text></g></svg>')
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"fixture.svg"
            p.write_text(raw)
            result=measure(p,240,shutil.which("inkscape"))
            self.assertEqual(result["status"],"measured")
            self.assertEqual(result["checked"],3)
            self.assertEqual([(r["labels"],r["kind"]) for r in result["findings"]],
                             [(["a:0","b:0"],"overlap")])
            self.assertEqual(p.read_text(),raw)
            self.assertEqual(measure(p,240,None)["status"],"unavailable")
