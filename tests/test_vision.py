import copy
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from paperfig.vision import proposal, judgment, eligible, redraw, provider

ROOT = Path(__file__).resolve().parents[1]
SPEC = json.loads((ROOT/"examples/independent-audit.json").read_text())
ACTION = {"direction":"LR", "spacing":[20,30], "open_context":[],
          "glyph_nodes":[], "reason":"Improve reading order"}
AUDIT = {"proxy":[0,0], "preview":{"status":"rendered"},
         "labels":{"status":"measured", "labels":2, "findings":[]}}


class VisionTests(unittest.TestCase):
    def test_restricted_actions(self):
        self.assertEqual(proposal(ACTION, [], {}), ACTION)
        for change in ({"open_context":["dev"]}, {"spacing":[True,30]},
                       {"glyph_nodes":["test"]}, {"edges":[]}, {"direction":"RL"}):
            with self.assertRaises(ValueError):
                proposal(dict(ACTION, **change), [], {})
        with self.assertRaises(ValueError):
            judgment({"prefer":"both","reason":"x"})

    def test_non_regression(self):
        self.assertTrue(eligible("same","same",AUDIT,AUDIT))
        self.assertFalse(eligible("same","changed",AUDIT,AUDIT))
        self.assertFalse(eligible("same","same",AUDIT,dict(AUDIT,proxy=[1,0])))
        self.assertFalse(eligible("same","same",AUDIT,dict(AUDIT,labels={"status":"partial"})))

    def test_loop_and_rollback(self):
        for worse in (False,True):
            calls = []
            def reviewer(prompt, images):
                calls.append(len(images))
                return ACTION if len(images)==1 else {"prefer":"candidate","reason":"clearer"}
            def renderer(spec, action, folder, *args):
                folder.mkdir()
                (folder/"figure.png").write_bytes(b"preview")
                audit = copy.deepcopy(AUDIT)
                if worse and folder.name != "baseline":
                    audit["proxy"][0] = 1
                return "same", audit
            with tempfile.TemporaryDirectory() as tmp, patch("paperfig.vision.render",renderer), patch("paperfig.vision.shutil.which",return_value="/tool"):
                out = Path(tmp)/"run"
                result = redraw(SPEC,out,reviewer,rounds=2)
                self.assertEqual(result["preferred_for_review"],"baseline" if worse else "round-1")
                self.assertEqual(result["stop"],"repeated proposal")
                self.assertIsNone(result["selected"])
                self.assertEqual(calls,[1,1] if worse else [1,2,1])
                self.assertEqual(json.loads((out/"vision.json").read_text()),result)

    def test_provider_consent(self):
        with self.assertRaises(ValueError):
            provider()
        with patch.dict(os.environ, {"PAPERFIG_MODEL":"vision","PAPERFIG_BASE_URL":"http://example.org"}):
            with self.assertRaises(ValueError):
                provider(True)

    def test_nature_disabled(self):
        with self.assertRaises(ValueError):
            redraw(SPEC,"unused",None,profile="nature")
