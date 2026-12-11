"""Shared SVG helpers retain native renderer and command contracts."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from paperfig import _svg, conditioning, channel_geometry, axis_mixing, feature_flow, decoder_layout, prompt_fusion


class SharedRendererTests(unittest.TestCase):
    def test_canvas_dimensions_and_marker_order(self):
        for module, width, height in ((channel_geometry, 420, 178), (axis_mixing, 480, 144),
                                      (feature_flow, 420, 172), (decoder_layout, 480, 246),
                                      (prompt_fusion, 480, 212)):
            with self.subTest(module=module.__name__):
                root = ET.fromstring(module.render())
                self.assertEqual(root.get("width"), f"{width}pt")
                self.assertEqual(root.get("height"), f"{height}pt")
                self.assertEqual(root[0].tag, _svg_tag("rect"))

    def test_legacy_and_named_integer_options(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "out.svg"
            for module, flags, expected in ((conditioning, ["--tokens", "3"], conditioning.render(3)),
                                             (axis_mixing, ["--tokens", "2", "--channels", "5"], axis_mixing.render(2, 5)),
                                             (feature_flow, ["--layers", "3"], feature_flow.render(3))):
                with self.subTest(module=module.__name__), patch("sys.argv", ["render", str(output), *flags]):
                    module.main()
                    self.assertEqual(output.read_text(encoding="utf-8"), expected)

    def test_spec_and_audit_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            source, output = Path(tmp) / "spec.json", Path(tmp) / "out.svg"
            source.write_text('{"value": "example"}', encoding="utf-8")
            with patch("sys.argv", ["render", str(source), str(output)]):
                _svg.run_cli(lambda value: value, "test", spec=True)
            with patch("sys.argv", ["audit", str(output)]), patch("builtins.print") as printer:
                _svg.audit_cli(lambda svg: {"value": svg}, "test")
                self.assertEqual(json.loads(printer.call_args.args[0]), {"value": "example"})


def _svg_tag(name):
    return "{http://www.w3.org/2000/svg}" + name
