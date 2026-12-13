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

    def test_barrier_and_square_intervals(self):
        data = json.loads(SPEC.read_text())
        root = ET.fromstring(render(**data))
        barriers = [e for e in root.iter() if e.get("stroke-dasharray") == "3 2"]
        self.assertEqual(len(barriers),2)
        self.assertTrue(all(e.get("rx")=="0" for e in root.iter() if e.get("data-event")=="true"))
        data["panels"][0]["barriers"]=[13]
        with self.assertRaises(ValueError):
            render(**data)
