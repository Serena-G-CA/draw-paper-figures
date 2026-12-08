import unittest
from benchmark.score import score

class BenchmarkTests(unittest.TestCase):
    def setUp(self):
        self.tasks = [{"id":"a","required":["r"],"forbidden":["f"]}]
        self.row = {"task":"a","condition":"skill","run":"1","required":{"r":True},"forbidden":{"f":False}}
    def test_perfect(self):
        self.assertEqual(score(self.tasks,[self.row])["conditions"]["skill"]["valid"],1)
    def test_forbidden(self):
        self.row["forbidden"]["f"] = True
        self.assertEqual(score(self.tasks,[self.row])["conditions"]["skill"]["valid"],0)
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            score(self.tasks,[self.row,self.row])
    def test_missing(self):
        self.row["required"] = {}
        with self.assertRaises(ValueError):
            score(self.tasks,[self.row])
    def test_macro(self):
        tasks = self.tasks + [{"id":"b","required":["r"],"forbidden":["f"]}]
        bad = {**self.row,"task":"b","required":{"r":False}}
        second = {**self.row,"run":"2"}
        self.assertEqual(score(tasks,[self.row,second,bad])["conditions"]["skill"]["recall"],.5)
