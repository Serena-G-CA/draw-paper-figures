import hashlib
import json
from pathlib import Path
import struct
import tempfile
import unittest
import zlib

from benchmark.blind import seal
from benchmark.pack_review import build


def png(w,h):
    def chunk(name,data):
        return struct.pack(">I",len(data))+name+data+struct.pack(">I",zlib.crc32(name+data))
    return (b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",w,h,8,0,0,0,0))
            +chunk(b"IDAT",zlib.compress((b"\x00"+b"\xff"*w)*h))+chunk(b"IEND",b""))


class ReviewPacketTests(unittest.TestCase):
    def test_verified_files_and_failures(self):
        m={"salt":"private-test-salt","model":"test","skill_commit":"test","budget":"test",
           "repetitions":1,"raters":["r1","r2"],"cases":[{"paper_id":"fixture",
           "aliases":["fixture"],"figure":"1","width_pt":72,"input_sha256":"a"*64}]}
        b="b"*24
        raw=png(144,10)
        runs=[{"blind_id":b,"paper_id":"fixture","condition":"control","repeat":0,
               "outcome":"rendered","artifact_sha256":hashlib.sha256(raw).hexdigest()},
              {"blind_id":"c"*24,"paper_id":"fixture","condition":"skill","repeat":0,
               "outcome":"failed","reason":"test fixture"}]
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/(b+".png")).write_bytes(raw)
            result=build(m,seal(m),[],runs,root,root/"review")
            self.assertEqual(result["rendered_artifacts"],1)
            self.assertEqual(result["missing_from_rendered_set"],1)
            self.assertEqual((root/"review"/(b+".png")).read_bytes(),raw)
            self.assertNotIn("fixture",(root/"review/index.json").read_text())
            blank=json.loads((root/"review/ratings-blank.json").read_text())
            self.assertIsNone(blank[0]["hard_failure"])
            (root/(b+".png")).write_bytes(raw+b"tampered")
            with self.assertRaises(ValueError):
                build(m,seal(m),[],runs,root,root/"invalid")
            self.assertFalse((root/"invalid").exists())
            other=png(100,10)
            (root/(b+".png")).write_bytes(other)
            runs[0]["artifact_sha256"]=hashlib.sha256(other).hexdigest()
            with self.assertRaises(ValueError):
                build(m,seal(m),[],runs,root,root/"wrong-width")
