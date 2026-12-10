import base64
import copy
import io
import json
import os
import re
import shutil
import struct
import tempfile
import threading
import unittest
import urllib.request
import urllib.error
import zipfile
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree as ET

from paperfig.manuscript import extract, brief, evidence_report, make_prompt, accept_spec, plan
from paperfig.editor import svg_and_geometry, export_bundle, check_project
from paperfig.studio import demo, dispatch, make_server, DEMO_SOURCE
from paperfig.cli import main
from paperfig.publication import contrast

NS={"s":"http://www.w3.org/2000/svg"}
ROOT=Path(__file__).resolve().parents[1]
HAS_DOT=bool(shutil.which("dot"))

class PaletteTests(unittest.TestCase):
    def test_library(self):
        p=dispatch("/api/palettes",{})
        names=[n for group in p["groups"].values() for n in group]
        self.assertEqual(len(names),len(set(names)))
        self.assertEqual(set(names),set(p["families"]))
        self.assertGreaterEqual(len(names),25)
        self.assertIn("conference",p["presets"])
        for c in p["families"].values():
            self.assertGreaterEqual(contrast(c["text"],c["fill"]),4.5)
            self.assertGreaterEqual(contrast(c["stroke"],c["fill"]),3)
            self.assertGreaterEqual(contrast(c["stroke"],"#FFFFFF"),3)

class ManuscriptTests(unittest.TestCase):
    def test_local_import(self):
        self.assertEqual(extract("paper.tex",b"first\r\nsecond"),"first\nsecond")
        with self.assertRaises(ValueError):extract("paper.exe",b"hi")
        with self.assertRaises(ValueError):extract("paper.txt",b" ")
        with self.assertRaises(ValueError):extract("paper.txt",b"x"*80001)
        z=io.BytesIO()
        with zipfile.ZipFile(z,"w") as f:
            f.writestr("word/document.xml",'<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body><w:p><w:r><w:t>Evidence</w:t></w:r></w:p></w:body></w:document>')
        self.assertEqual(extract("paper.docx",z.getvalue()),"Evidence")

    def test_invalid_docx(self):
        with self.assertRaisesRegex(ValueError,"Invalid or unreadable DOCX"):
            extract("broken.docx", b"not a zip archive")

    def test_policy_and_profiles(self):
        self.assertEqual(brief("Control Systems",240,"control loop","control")["profile"],"default")
        self.assertEqual(brief("IEEE RA-L",240,"control loop","control")["profile"],"ieee")
        self.assertEqual(brief("ICML 2027",240,"method overview","architecture")["profile"],"ml")
        d=brief("Nature",89*72/25.4,"method overview","architecture")
        self.assertEqual(d["profile"],"nature")
        with self.assertRaisesRegex(ValueError,"AI planning disabled"):plan("source",d,True)
        with self.assertRaisesRegex(ValueError,"consent"):plan("source",brief("ICML",240,"method overview","architecture"),False)

    def test_anchor_and_mock_model(self):
        source="Data enters the encoder.\nEncoder returns features."
        d=brief("ICML",240,"architecture","architecture")
        s={"version":1,"title":"Encoder","caption":"An encoder maps data to features.","width_pt":240,"direction":"LR","phases":["method"],
           "nodes":[{"id":"data","label":"Data","role":"input","phase":"method","evidence":"L1: Data enters"},
                    {"id":"encoder","label":"Encoder","role":"process","phase":"method","evidence":"L1: the encoder"}],
           "edges":[{"source":"data","target":"encoder","label":"data","kind":"data","evidence":"L1: Data enters the encoder."}],"forbidden_paths":[]}
        self.assertEqual(evidence_report(s,source)["matched"],3)
        self.assertIn("L2: Encoder returns features.",make_prompt(source,d))
        bad=copy.deepcopy(s);bad["edges"][0]["evidence"]="L2: fabricated claim"
        with self.assertRaisesRegex(ValueError,"unverified"):accept_spec(bad,source,d,True)
        response=json.dumps({"choices":[{"message":{"content":json.dumps(s)}}]}).encode()
        def opener(req,timeout):
            self.assertEqual(req.full_url,"https://example.org/v1/chat/completions")
            self.assertIn("L1: Data enters",json.loads(req.data)["messages"][1]["content"])
            return io.BytesIO(response)
        with patch.dict(os.environ,{"PAPERFIG_MODEL":"mock-model","PAPERFIG_BASE_URL":"https://example.org/v1","PAPERFIG_API_KEY":"test-only"}):
            actual,meta=plan(source,d,True,opener)
        self.assertEqual(actual,s);self.assertEqual(meta["method"],"model")

@unittest.skipUnless(HAS_DOT,"Graphviz unavailable")
class StudioTests(unittest.TestCase):
    def setUp(self):self.p=demo()

    def test_recolor_preserves_geometry(self):
        original=copy.deepcopy(self.p)
        colors={"fill":"#DFEAF5","stroke":"#416990","text":"#213D58"}
        for scope, targets in (("node",{"dev"}),("role",{"dev","audit"})):
            p=dispatch("/api/recolor",{"project":self.p,"scope":scope,"id":"dev","colors":colors})["project"]
            self.assertEqual(p["spec"],original["spec"])
            self.assertEqual(p["layout"]["edges"],original["layout"]["edges"])
            for id,g in p["layout"]["nodes"].items():
                expected=dict(original["layout"]["nodes"][id])
                if id in targets: expected.update(colors)
                self.assertEqual(g,expected)
            self.assertIn(colors["fill"],svg_and_geometry(p)[0])
        p=dispatch("/api/recolor",{"project":self.p,"scope":"preset","palette":"conference"})["project"]
        self.assertEqual(p["design"]["palette"],"conference")
        self.assertEqual(p["design"]["publication"]["palette"],"conference")
        self.assertEqual(p["layout"]["nodes"]["candidate"]["fill"],"#F6E5CD")
        self.assertEqual(p["layout"]["edges"],original["layout"]["edges"])
        self.assertEqual(self.p,original)
        with self.assertRaises(ValueError):
            dispatch("/api/recolor",{"project":self.p,"scope":"node","id":"dev","colors":dict(colors,fill="url(x)")})

    def test_demo_and_edit(self):
        p=self.p
        self.assertEqual(evidence_report(p["spec"],p["source"])["matched"],11)
        svg,geom=svg_and_geometry(p)
        root=ET.fromstring(svg)
        self.assertTrue(root.attrib["width"].endswith("pt"))
        p["layout"]["nodes"]["dev"].update(x=12.345,y=23.4,w=65,h=30)
        p["spec"]["nodes"][0]["label"]="A & B < C"
        p["layout"]["edges"][0]["bends"]=[[25.5,30],[40,55]]
        p["layout"]["edges"][0]["label_at"]=[34.5,61]
        svg,geom=svg_and_geometry(p)
        root=ET.fromstring(svg)
        rect=root.find(".//s:g[@id='node_dev']/s:rect",NS)
        self.assertAlmostEqual(float(rect.attrib["x"]),12.345)
        self.assertIn("25.5000,30.0000",root.find(".//s:g[@id='edge_0']/s:polyline",NS).attrib["points"])
        self.assertIn("&amp;",svg);self.assertNotIn("<script",svg)
        # Structural edits remain subject to original graph constraints.
        bad=copy.deepcopy(p);bad["spec"]["edges"][0]["source"]="nonexistent"
        with self.assertRaises(ValueError):check_project(bad)

    def test_store_shape_and_manual_label(self):
        p=self.p
        p["spec"]["nodes"][0]["role"]="store"
        p["layout"]["edges"][0]["label_at"]=[77.25,55.5]
        svg,_=svg_and_geometry(p)
        root=ET.fromstring(svg)
        self.assertIsNotNone(root.find(".//s:g[@id='node_dev']/s:ellipse",NS))
        label=root.find(".//s:text[@id='edge_label_0']",NS)
        self.assertEqual(float(label.attrib["x"]),77.25)
        self.assertEqual(float(label.attrib["y"]),55.5)

    def test_redesign(self):
        new=dispatch("/api/redesign",{"project":self.p,"source":DEMO_SOURCE,"design":{"venue":"NeurIPS","width_pt":420,"figure_type":"audit protocol","palette":"monochrome"}})["project"]
        self.assertEqual(new["layout"]["width"],420)
        self.assertEqual(new["spec"]["edges"],self.p["spec"]["edges"])

    def test_redesign_retains_source_when_omitted(self):
        design={"venue":"NeurIPS","width_pt":420,"figure_type":"audit protocol","palette":"monochrome"}
        new=dispatch("/api/redesign",{"project":self.p,"design":design})["project"]
        self.assertEqual(new["source"],self.p["source"])
        self.assertEqual(evidence_report(new["spec"],new["source"])["matched"],11)

    def test_audit_export_and_reload(self):
        self.p["layout"]["nodes"]["dev"]["x"]=11.125
        preview,_=svg_and_geometry(self.p)
        payload=export_bundle(self.p,300)
        with zipfile.ZipFile(io.BytesIO(payload)) as z:
            self.assertEqual(z.read("figure.svg").decode(),preview)
            saved=json.loads(z.read("project.json"))
            self.assertEqual(saved["layout"]["nodes"]["dev"]["x"],11.125)
            self.assertEqual(svg_and_geometry(saved)[0],preview)
            audit=json.loads(z.read("audit.json"))
            self.assertEqual(audit["evidence"]["matched"],11)
            self.assertIn("typography",audit)
            if shutil.which("inkscape"):
                self.assertEqual(audit["exports"]["pdf"],"complete")
                self.assertEqual(audit["exports"]["png"],"complete")
                self.assertTrue(z.read("figure.pdf").startswith(b"%PDF"))
                png=z.read("figure.png")
                self.assertEqual(png[:8],b"\x89PNG\r\n\x1a\n")
                w,h=struct.unpack(">II",png[16:24])
                self.assertLessEqual(abs(w-self.p["layout"]["width"]*300/72),2)
            else:
                self.assertNotIn("figure.pdf",z.namelist())

    def test_cli_draft_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            d=Path(tmp);source=d/"paper.md";source.write_text(DEMO_SOURCE,encoding="utf-8")
            spec=d/"spec.json";spec.write_text(json.dumps(self.p["spec"]))
            result=d/"draft.zip"
            self.assertEqual(main(["draft",str(source),"--venue","ICML","--width-pt",str(self.p["spec"]["width_pt"]),"--spec",str(spec),"--out",str(result),"--dpi","150"]),0)
            with zipfile.ZipFile(result) as z:
                p=d/"project.json";p.write_bytes(z.read("project.json"))
            self.assertEqual(main(["export",str(p),"--out",str(d/"final.zip"),"--dpi","150"]),0)

class HTTPTests(unittest.TestCase):
    def test_local_session(self):
        server=make_server(0)
        t=threading.Thread(target=server.serve_forever,daemon=True);t.start()
        url="http://127.0.0.1:%d"%server.server_port
        try:
            html=urllib.request.urlopen(url,timeout=5).read().decode()
            token=re.search(r'name="paperfig-token" content="([^"]+)"',html)[1]
            self.assertIn("PaperFig Studio",html)
            self.assertIn("pointermove",urllib.request.urlopen(url+"/studio.js",timeout=5).read().decode())
            data=json.dumps({"filename":"paper.md","base64":base64.b64encode(b"method text").decode()}).encode()
            req=urllib.request.Request(url+"/api/import",data=data,headers={"Content-Type":"application/json","Origin":url,"X-PaperFig-Token":token})
            self.assertEqual(json.load(urllib.request.urlopen(req,timeout=5))["source"],"method text")
            req=urllib.request.Request(url+"/api/import",data=data,headers={"Content-Type":"application/json","Origin":"https://example.org","X-PaperFig-Token":token})
            with self.assertRaises(urllib.error.HTTPError) as ctx:urllib.request.urlopen(req,timeout=5)
            self.assertEqual(ctx.exception.code,403)
        finally:
            server.shutdown();server.server_close();t.join(3)
