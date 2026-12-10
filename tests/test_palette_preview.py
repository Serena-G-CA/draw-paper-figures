"""Offline color proof registry and JavaScript smoke tests."""
import json
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
HTML=ROOT/"assets/palette-preview.html"

class PalettePreviewTests(unittest.TestCase):
    def test_registry(self):
        content=HTML.read_text(encoding="utf-8")
        embedded=re.search(r'<script type="application/json" id="registry">(.*?)</script>',content,re.S)
        self.assertEqual(json.loads(embedded[1]),json.loads((ROOT/"paperfig/palettes.json").read_text()))
        self.assertIn("default-src 'none'",content)
        self.assertNotIn("<script src=",content)

    @unittest.skipUnless(shutil.which("node"),"Node unavailable")
    def test_script_syntax(self):
        script=re.search(r'<script id="app">(.*?)</script>',HTML.read_text(),re.S)[1]
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"preview.js"
            path.write_text(script)
            subprocess.run(["node","--check",str(path)],check=True,capture_output=True)

    @unittest.skipUnless(shutil.which("google-chrome") or shutil.which("chromium"),"Chrome unavailable")
    def test_browser(self):
        chrome=shutil.which("google-chrome") or shutil.which("chromium")
        with tempfile.TemporaryDirectory() as tmp:
            result=subprocess.run([chrome,"--headless","--no-sandbox","--disable-gpu","--disable-dev-shm-usage","--user-data-dir="+tmp,"--dump-dom",HTML.as_uri()+"?selftest=1"],capture_output=True,text=True,timeout=30,check=True)
            self.assertIn('data-selftest="pass"',result.stdout)
