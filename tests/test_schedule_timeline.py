import copy
import json
from pathlib import Path
import unittest
from xml.etree import ElementTree as ET
from paperfig.schedule_timeline import render

SPEC = Path(__file__).resolve().parents[1]/"benchmark"/"real_papers"/"rounds"/"tokenrouter"/"synthetic-trace.json"


class ScheduleTimelineTests(unittest.TestCase):
    def test_shared_scale(self):
        data = json.loads(SPEC.read_text())
        root = ET.fromstring(render(**data))
        marks = [e for e in root.iter() if e.get("data-event") == "true"]
        self.assertEqual(len(marks),8)
        self.assertAlmostEqual(float(marks[0].get("width")),400*2/12)
        self.assertEqual(marks[0].get("x"),marks[4].get("x"))
        self.assertEqual(marks[0].get("width"),marks[4].get("width"))

    def test_invalid_intervals(self):
        data = json.loads(SPEC.read_text())
        for patch in ({"start":1,"end":3},{"start":-1},{"end":13},{"kind":"unknown"},{"end":float("nan")}):
            bad = copy.deepcopy(data)
            bad["panels"][0]["events"][1].update(patch)
            with self.assertRaises(ValueError):
                render(**bad)



    def test_extreme_numeric_inputs_raise_value_error(self):
        data = json.loads(SPEC.read_text())
        with self.assertRaises(ValueError):
            render(data["panels"], 10 ** 400, data["lanes"])
        with self.assertRaises(ValueError):
            render(data["panels"], data["horizon"], data["lanes"], tick_step=1e-320)

    def test_equal_interval_overlap_with_mixed_labels_is_rejected(self):
        data = json.loads(SPEC.read_text())
        lane = data["panels"][0]["events"][0]["lane"]
        event = copy.deepcopy(data["panels"][0]["events"][0])
        event["label"] = "token"
        data["panels"][0]["events"][0]["label"] = None
        data["panels"][0]["events"].append(event)
        with self.assertRaisesRegex(ValueError, "overlapping lane intervals"):
            render(**data)

    def test_labels_are_xml_escaped_and_invalid_metrics_rejected(self):
        data = json.loads(SPEC.read_text())
        data["panels"][0]["events"][0]["label"] = "A&B"
        self.assertIn("A&amp;B", render(**data))
        data["panels"][0]["metric"] = {"label": "avg latency", "value": "NaN"}
        with self.assertRaises(ValueError):
            render(**data)

    def test_barrier_and_square_intervals(self):
        data = json.loads(SPEC.read_text())
        root = ET.fromstring(render(**data))
        barriers = [e for e in root.iter() if e.get("data-barrier") == "true"]
        self.assertEqual(len(barriers),2)
        self.assertTrue(all(e.get("rx")=="0" for e in root.iter() if e.get("data-event")=="true"))
        data["panels"][0]["barriers"]=[13]
        with self.assertRaises(ValueError):
            render(**data)
