import copy
import json
import io
import shutil
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from paperfig.vision import proposal, judgment, eligible, redraw, provider, valid_png
from paperfig._model import client

ROOT = Path(__file__).resolve().parents[1]
SPEC = json.loads((ROOT/"examples/independent-audit.json").read_text())
ACTION = {"direction":"LR", "spacing":[20,30], "open_context":[],
          "glyph_nodes":[], "reason":"Improve reading order"}
AUDIT = {"proxy":[0,0], "preview":{"status":"rendered"},
         "labels":{"status":"measured", "labels":2, "findings":[]}}


def png_bytes(width=1, height=1):
    import struct
    import zlib
    def chunk(kind, payload):
        return (struct.pack(">I",len(payload)) + kind + payload
                + struct.pack(">I",zlib.crc32(kind+payload) & 0xffffffff))
    header = struct.pack(">IIBBBBB",width,height,8,6,0,0,0)
    pixels = b"".join(b"\x00" + b"\x00\x00\x00\xff"*width for _ in range(height))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR",header)
            + chunk(b"IDAT",zlib.compress(pixels)) + chunk(b"IEND",b""))


class VisionTests(unittest.TestCase):
    def test_restricted_actions(self):
        self.assertEqual(proposal(ACTION, [], {}), ACTION)
        for change in ({"open_context":["dev"]}, {"spacing":[True,30]},
                       {"glyph_nodes":["test"]}, {"edges":[]}, {"direction":"RL"}):
            with self.assertRaises(ValueError):
                proposal(dict(ACTION, **change), [], {})
        with self.assertRaises(ValueError):
            proposal(ACTION, [], {}, ("TB",))
        with self.assertRaises(ValueError):
            judgment({"prefer":"both","reason":"x"})

    def test_non_regression(self):
        self.assertTrue(eligible("same","same",AUDIT,AUDIT))
        self.assertFalse(eligible("same","changed",AUDIT,AUDIT))
        self.assertFalse(eligible("same","same",AUDIT,dict(AUDIT,proxy=[1,0])))
        self.assertFalse(eligible("same","same",AUDIT,dict(AUDIT,labels={"status":"partial"})))

    def test_loop_and_rollback(self):
        for worse, biased in ((False,False), (True,False), (False,True)):
            calls = []
            def reviewer(prompt, images):
                calls.append(len(images))
                if len(images) == 1:
                    return ACTION
                prefer = "second" if biased or images[1].parent.name == "round-1" else "first"
                return {"prefer":prefer,"reason":"clearer"}
            def renderer(spec, action, folder, *args):
                folder.mkdir()
                (folder/"figure.png").write_bytes(b"preview")
                audit = copy.deepcopy(AUDIT)
                if worse and folder.name != "baseline":
                    audit["proxy"][0] = 1
                return "same", audit
            with tempfile.TemporaryDirectory() as tmp, patch("paperfig.vision.render",renderer), patch("paperfig.vision.shutil.which",return_value="/tool"):
                out = Path(tmp)/"run"
                result = redraw(SPEC,out,reviewer,rounds=2,allow_direction_change=True)
                self.assertEqual(result["preferred_for_review"],"baseline" if worse or biased else "round-1")
                self.assertEqual(result["stop"],"repeated proposal")
                self.assertIsNone(result["selected"])
                self.assertEqual(calls,[1,1] if worse else [1,2,2,1])
                self.assertEqual(result["model_calls"], len(calls))
                self.assertEqual(result["max_model_calls"], 6)
                if not worse:
                    row = result["candidates"][1]
                    self.assertEqual(row["order_consistent"], not biased)
                    self.assertEqual(row["accepted"], not biased)
                    self.assertEqual(set(row["judgments"]), {"forward", "reverse"})
                self.assertEqual(json.loads((out/"vision.json").read_text()),result)

    def test_reverse_tie_or_invalid_judgment_does_not_promote(self):
        def renderer(spec, action, folder, *args):
            folder.mkdir()
            (folder/"figure.png").write_bytes(b"preview")
            return "same", copy.deepcopy(AUDIT)
        for prefer in ("tie", "both"):
            answers = iter([ACTION, {"prefer":"second","reason":"clearer"},
                            {"prefer":prefer,"reason":"uncertain"}])
            with tempfile.TemporaryDirectory() as tmp, patch("paperfig.vision.render", renderer), patch("paperfig.vision.shutil.which", return_value="/tool"):
                result = redraw(SPEC, Path(tmp)/"run", lambda *args: next(answers),
                                rounds=1, allow_direction_change=True)
                self.assertEqual(result["preferred_for_review"], "baseline")
                self.assertEqual(result["model_calls"], 3)
                row = result["candidates"][1]
                self.assertFalse(row["accepted"])
                self.assertEqual(row["status"], "reviewed" if prefer == "tie" else "failed")
                self.assertEqual(set(row["judgments"]), {"forward", "reverse"} if prefer == "tie" else {"forward"})

    def test_provider_consent(self):
        with self.assertRaises(ValueError):
            provider()
        with patch.dict(os.environ, {"PAPERFIG_MODEL":"vision","PAPERFIG_BASE_URL":"http://example.org"}):
            with self.assertRaises(ValueError):
                provider(True)

    def test_nature_disabled(self):
        with self.assertRaises(ValueError):
            redraw(SPEC,"unused",None,profile="nature")

    @unittest.skipUnless(shutil.which("dot") and shutil.which("inkscape"), "render tools required")
    def test_real_render_with_offline_reviewer(self):
        def reviewer(prompt, images):
            for path in images:
                self.assertTrue(valid_png(path.read_bytes()))
            return dict(ACTION,direction="TB") if len(images)==1 else {"prefer":"first","reason":"Prefer first image"}
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)/"run"
            result = redraw(SPEC,out,reviewer,rounds=1)
            self.assertEqual(result["preferred_for_review"],"baseline")
            self.assertIn(result["candidates"][1]["status"], ("reviewed","quality gate rejected"))
            self.assertTrue((out/"round-1"/"figure.pdf").is_file())

    def test_image_payload(self):
        sent = []
        def opener(request, timeout):
            sent.append(json.loads(request.data))
            return io.BytesIO(json.dumps({"choices":[{"message":{"content":json.dumps(ACTION)}}]}).encode())
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {"PAPERFIG_MODEL":"vision","PAPERFIG_BASE_URL":"http://localhost:1234/v1"}):
            path = Path(tmp)/"preview.png"
            path.write_bytes(png_bytes())
            self.assertEqual(provider(True, opener)("inspect", [path]), ACTION)
            image = sent[0]["messages"][1]["content"][1]
            self.assertEqual(image["type"],"image_url")
            self.assertTrue(image["image_url"]["url"].startswith("data:image/png;base64,"))

    def test_shared_transport_rejects_untrusted_endpoint(self):
        for url in ("http://example.org/v1", "https://user:pass@example.org/v1",
                    "https://example.org/v1?token=x", "https://example.org/v1#fragment"):
            with patch.dict(os.environ, {"PAPERFIG_MODEL":"mock","PAPERFIG_BASE_URL":url}):
                with self.assertRaises(ValueError):
                    client(True)

    def test_shared_transport_rejects_invalid_response(self):
        with patch.dict(os.environ, {"PAPERFIG_MODEL":"mock","PAPERFIG_BASE_URL":"https://example.org/v1"}):
            for raw in (b"not json", b"{}", b"x" * 1_000_001):
                _, request = client(True, lambda *args, **kwargs: io.BytesIO(raw))
                with self.assertRaises(ValueError):
                    request("system", "content")

    def test_invalid_png_and_image_count_are_rejected(self):
        sent = []
        def opener(request, timeout):
            sent.append(request)
            return io.BytesIO(json.dumps({"choices":[{"message":{"content":json.dumps(ACTION)}}]}).encode())
        with patch.dict(os.environ, {"PAPERFIG_MODEL":"vision","PAPERFIG_BASE_URL":"http://localhost:1234/v1"}):
            review = provider(True, opener)
            with tempfile.TemporaryDirectory() as tmp:
                bad = Path(tmp)/"bad.png"
                bad.write_bytes(b"\x89PNG\r\n\x1a\n")
                with self.assertRaises(ValueError):
                    review("inspect", [bad])
                good = Path(tmp)/"good.png"
                good.write_bytes(png_bytes())
                with self.assertRaises(ValueError):
                    review("inspect", [good, good, good])
            self.assertEqual(sent, [])

    def test_baseline_failure_is_recorded(self):
        with tempfile.TemporaryDirectory() as tmp, patch("paperfig.vision.shutil.which", return_value="/tool"), patch("paperfig.vision.render", side_effect=ValueError("invalid graph")):
            out = Path(tmp)/"run"
            result = redraw(SPEC, out, lambda *args: None, rounds=1)
            self.assertEqual(result["stop"], "baseline render failed")
            self.assertEqual(result["preferred_for_review"], None)
            self.assertEqual(result["candidates"][0]["status"], "failed")
            self.assertTrue((out/"vision.json").is_file())

    def test_invalid_redraw_controls_fail_before_output(self):
        for approved, allow in (("dev", False), (["dev"], "yes"), ([None], False)):
            with tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp)/"run"
                with self.assertRaises(ValueError):
                    redraw(SPEC, out, lambda *args: None, approved=approved,
                           allow_direction_change=allow)
                self.assertFalse(out.exists())

    def test_png_crc_and_deflate_stream_are_checked(self):
        import struct
        import zlib
        def chunk(kind, payload):
            return (struct.pack(">I",len(payload)) + kind + payload
                    + struct.pack(">I",zlib.crc32(kind+payload) & 0xffffffff))
        signature = b"\x89PNG\r\n\x1a\n"
        header = struct.pack(">IIBBBBB",1,1,8,6,0,0,0)
        self.assertTrue(valid_png(png_bytes()))
        corrupt_crc = bytearray(png_bytes())
        corrupt_crc[29] ^= 1
        self.assertFalse(valid_png(bytes(corrupt_crc)))
        invalid_deflate = signature + chunk(b"IHDR",header) + chunk(b"IDAT",b"not-a-zlib-stream") + chunk(b"IEND",b"")
        self.assertFalse(valid_png(invalid_deflate))
        wrong_scanline = signature + chunk(b"IHDR",header) + chunk(b"IDAT",zlib.compress(b"\x05\x00\x00\x00\xff")) + chunk(b"IEND",b"")
        self.assertFalse(valid_png(wrong_scanline))
