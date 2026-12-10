import unittest
from pathlib import Path
from xml.etree import ElementTree as ET


class NarrativeFixtureTests(unittest.TestCase):
    def test_matching_is_one_to_one_and_training_only(self):
        base = Path(__file__).resolve().parents[1] / "benchmark/real_papers/rounds/detr-narrative"
        initial = ET.parse(base / "baseline.svg").getroot()
        revised = ET.parse(base / "revised.svg").getroot()
        self.assertEqual(initial.get("viewBox"), revised.get("viewBox"))
        objects = {e.get("data-object"): e for e in revised.iter() if e.get("data-object")}
        assignment = objects["assignment"]
        self.assertEqual(assignment.get("data-phase"), "training")
        predictions = {e.get("data-prediction") for e in objects["prediction-set"].iter()
                       if e.get("data-prediction")}
        targets = {e.get("data-target") for e in assignment.iter() if e.get("data-target")}
        matches = [e.get("data-match").split(":") for e in assignment.iter() if e.get("data-match")]
        self.assertEqual(len({p for p,g in matches}), len(matches))
        self.assertEqual(len({g for p,g in matches}), len(matches))
        self.assertEqual({g for p,g in matches}, targets)
        unmatched = {e.get("data-unmatched") for e in assignment.iter() if e.get("data-unmatched")}
        self.assertEqual(unmatched, predictions - {p for p,g in matches})
        self.assertTrue(unmatched)
        self.assertTrue(any("Training only" in (e.text or "") for e in assignment.iter()))
        self.assertFalse(any(e.tag.endswith("}image") for e in revised.iter()))
