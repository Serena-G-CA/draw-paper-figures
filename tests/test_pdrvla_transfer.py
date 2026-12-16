from __future__ import annotations

import hashlib
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CASE = ROOT / "benchmark" / "real_papers" / "rounds" / "pdrvla"


class PDRVLAArchitectureTransferTests(unittest.TestCase):
    def setUp(self) -> None:
        self.baseline = CASE / "first-pass.svg"
        self.revised = CASE / "revised.svg"
        self.root = ET.parse(self.revised).getroot()
        self.text = " ".join(" ".join(self.root.itertext()).split())

    def test_pre_reveal_baseline_remains_frozen(self) -> None:
        payload = self.baseline.read_bytes()
        git_blob = b"blob " + str(len(payload)).encode("ascii") + b"\0" + payload
        self.assertEqual(
            hashlib.sha1(git_blob).hexdigest(),
            "faa3ea55d13fcc4ff224b1339e544ae84296508b",
        )
        self.assertNotEqual(self.baseline.read_bytes(), self.revised.read_bytes())

    def test_same_width_and_editable_vector_only_assets(self) -> None:
        self.assertEqual(self.root.attrib.get("width"), "480pt")
        self.assertEqual(self.root.attrib.get("viewBox"), "0 0 1200 690")
        self.assertEqual(self.root.tag, "{http://www.w3.org/2000/svg}svg")
        self.assertFalse(
            any(element.tag.endswith("image") for element in self.root.iter())
        )
        self.assertFalse(
            any(
                key.endswith("href")
                for element in self.root.iter()
                for key in element.attrib
            )
        )
        self.assertIn('font-family:"Times New Roman"', self.revised.read_text())

    def test_backbone_feature_taps_and_physical_tokens_are_explicit(self) -> None:
        for label in (
            "Qwen3.5-4B",
            "Layers 1–8",
            "Layers 9–32",
            "H_t^(l)",
            "H_t^last",
            "Physical Dynamics",
            "Query-based Transformer",
            "50 learnable queries",
            "Physical tokens Cₜ",
            "50 tokens",
        ):
            with self.subTest(label=label):
                self.assertIn(label, self.text)

    def test_physical_module_operator_order_and_repetition(self) -> None:
        labels = (
            "Shared K,V",
            "Learnable Q",
            "Cross-attn",
            "Self-attn",
            "FFN",
            "Transformer block ×4",
            "Projection",
            "50 × 2560",
        )
        for label in labels:
            with self.subTest(label=label):
                self.assertIn(label, self.text)
        positions = [self.text.index(label) for label in labels]
        self.assertEqual(positions, sorted(positions))

    def test_action_flow_integration_and_chunk_cardinality_are_preserved(self) -> None:
        for label in (
            "Action expert",
            "DiT",
            "Robot state qₜ",
            "Flow time τ",
            "Gaussian noise X_T",
            "Velocity v̂",
            "Euler",
            "4 Euler steps",
            "τ = 0",
            "τ = 1",
            "aₜ,₀ … aₜ,₇",
        ):
            with self.subTest(label=label):
                self.assertIn(label, self.text)

    def test_inference_architecture_does_not_import_training_only_video_branch(self) -> None:
        self.assertNotIn("Training-only", self.text)
        self.assertNotIn("Frozen video world model", self.text)
        self.assertIn("(a)", self.text)
        self.assertIn("(b)", self.text)


if __name__ == "__main__":
    unittest.main()
