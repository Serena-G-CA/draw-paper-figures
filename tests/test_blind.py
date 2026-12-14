import copy
import unittest
from benchmark.blind import seal, packet, score, WEIGHTS


class BlindTests(unittest.TestCase):
    def setUp(self):
        self.m={"salt":"private-test-salt-not-for-production","model":"test-model",
                "skill_commit":"test-commit","budget":"equal fixture budget",
                "repetitions":1,"raters":["A","B"],
                "cases":[{"paper_id":"synthetic-paper","aliases":["https://arxiv.org/abs/9999.12345"],
                          "figure":"1","width_pt":240,"input_sha256":"a"*64}]}
        self.dev=[]
        self.runs=[{"blind_id":str(i)*24,"paper_id":"synthetic-paper","condition":c,
                    "repeat":0,"outcome":"rendered","artifact_sha256":"b"*64}
                   for i,c in enumerate(("control","skill"),1)]
        self.rows=[{"blind_id":run["blind_id"],"rater":r,"ratings":{k:3+i for k in WEIGHTS},
                    "hard_failure":False,"evidence":"synthetic test annotation"}
                   for i,run in enumerate(self.runs) for r in ("A","B")]

    def args(self):
        return self.m,seal(self.m),self.dev,self.runs

    def test_packet_and_pair(self):
        p=packet(*self.args())
        self.assertEqual(set(p[0]),{"blind_id","width_pt","artifact_sha256"})
        result=score(*self.args(),self.rows)
        self.assertEqual(result["mean_delta"],20)
        self.assertEqual(result["paired_eligible"],1)

    def test_failure_missing_and_hard_failure(self):
        result=score(*self.args(),self.rows[:-1])
        self.assertIsNone(result["mean_delta"])
        self.rows[0]["ratings"]["accuracy"]=None
        self.assertIsNone(score(*self.args(),self.rows)["mean_delta"])
        self.rows[0]["hard_failure"]=True
        self.assertEqual(score(*self.args(),self.rows)["conditions"]["control"]["hard_failures"],1)
        self.runs[1].pop("artifact_sha256")
        self.runs[1].update(outcome="failed",reason="render failed")
        result=score(*self.args(),self.rows[:2])
        self.assertEqual(result["conditions"]["skill"]["render_failures"],1)
        self.assertIsNone(result["mean_delta"])

    def test_reject_leakage_and_unbalanced(self):
        with self.assertRaises(ValueError):
            packet(self.m,"wrong",self.dev,self.runs)
        with self.assertRaises(ValueError):
            packet(*self.args()[:-1],self.runs[:-1])
        self.dev=[{"paper":"Different title","url":"https://arxiv.org/pdf/9999.12345v2#page=1"}]
        with self.assertRaises(ValueError):
            packet(*self.args())
        self.dev=[]
        with self.assertRaises(ValueError):
            score(*self.args(),self.rows+self.rows[:1])

    def test_multiple_papers_and_repeats(self):
        second = copy.deepcopy(self.m["cases"][0])
        second.update(paper_id="second", aliases=["https://arxiv.org/abs/9999.54321"])
        self.m["cases"].append(second)
        self.m["repetitions"] = 2
        self.runs = []
        self.rows = []
        for paper in self.m["cases"]:
            for condition in ("control", "skill"):
                for repeat in range(2):
                    blind = f"{len(self.runs)+1:024x}"
                    self.runs.append(dict(blind_id=blind, paper_id=paper["paper_id"],
                                          condition=condition, repeat=repeat,
                                          outcome="rendered", artifact_sha256="b"*64))
                    for rater in ("A", "B"):
                        self.rows.append(dict(blind_id=blind, rater=rater,
                                              ratings=dict.fromkeys(WEIGHTS, 4 if condition=="skill" else 3),
                                              hard_failure=False, evidence="fixture"))
        result = score(*self.args(), list(reversed(self.rows)))
        self.assertEqual(result["paired_eligible"], 2)
        self.assertEqual(result["mean_delta"], 20)
        self.assertEqual(result["conditions"]["skill"]["runs"], 4)
        self.assertEqual(result["conditions"]["control"]["runs"], 4)
        self.assertEqual([row["blind_id"] for row in result["runs"]], sorted(row["blind_id"] for row in self.runs))

    def test_reliability_and_paper_level_interval(self):
        result = score(*self.args(), self.rows)
        self.assertEqual(result["criterion_means"]["control"]["accuracy"], {"n": 2, "mean": 3.0})
        self.assertEqual(result["criterion_means"]["skill"]["accuracy"], {"n": 2, "mean": 4.0})
        agreement = result["rater_agreement"]["ordinal_criteria"]["accuracy"]
        self.assertEqual(agreement["pairwise"][0]["n"], 2)
        self.assertEqual(agreement["mean_defined_kappa"], 1.0)
        self.assertIsNone(result["paired_summary"]["bootstrap_95_ci"])

    def test_paper_bootstrap_and_missing_agreement(self):
        second = copy.deepcopy(self.m["cases"][0])
        second.update(paper_id="second", aliases=["https://arxiv.org/abs/9999.54321"])
        self.m["cases"].append(second)
        self.runs = []
        self.rows = []
        for condition in ("control", "skill"):
            for paper in self.m["cases"]:
                blind = f"{len(self.runs)+1:024x}"
                self.runs.append(dict(blind_id=blind, paper_id=paper["paper_id"], condition=condition,
                                      repeat=0, outcome="rendered", artifact_sha256="c"*64))
                for rater in ("A", "B"):
                    value = 3 if condition == "control" else 4
                    self.rows.append(dict(blind_id=blind, rater=rater, ratings=dict.fromkeys(WEIGHTS, value),
                                          hard_failure=False, evidence="fixture"))
        result = score(*self.args(), self.rows)
        self.assertEqual(result["paired_eligible"], 2)
        ci = result["paired_summary"]["bootstrap_95_ci"]
        self.assertEqual(ci["unit"], "paper")
        self.assertEqual((ci["lower"], ci["upper"]), (20.0, 20.0))
        incomplete = copy.deepcopy(self.rows)
        incomplete[0]["ratings"]["accuracy"] = None
        partial = score(*self.args(), incomplete)
        accuracy = partial["rater_agreement"]["ordinal_criteria"]["accuracy"]
        self.assertEqual(accuracy["pairwise"][0]["n"], 3)
        self.assertEqual(accuracy["mean_defined_kappa"], 1.0)

    def test_manifest_and_repeat_validation(self):
        malformed = copy.deepcopy(self.m)
        malformed["extra"] = True
        with self.assertRaises(ValueError):
            packet(malformed, seal(malformed), self.dev, self.runs)
        malformed = copy.deepcopy(self.m)
        malformed["raters"] = [{"not": "hashable"}, "B"]
        with self.assertRaises(ValueError):
            packet(malformed, seal(malformed), self.dev, self.runs)
        malformed_runs = copy.deepcopy(self.runs)
        malformed_runs[0]["repeat"] = False
        with self.assertRaises(ValueError):
            packet(*self.args()[:-1], malformed_runs)
        malformed_runs = copy.deepcopy(self.runs)
        malformed_runs[0]["paper_id"] = []
        with self.assertRaises(ValueError):
            packet(*self.args()[:-1], malformed_runs)
        malformed_ratings = copy.deepcopy(self.rows)
        malformed_ratings[0]["blind_id"] = []
        with self.assertRaises(ValueError):
            score(*self.args(), malformed_ratings)

    def test_kappa_undefined_for_constant_marginals(self):
        constant = copy.deepcopy(self.rows)
        for row in constant:
            row["ratings"] = dict.fromkeys(WEIGHTS, 3)
        result = score(*self.args(), constant)
        self.assertIsNone(result["rater_agreement"]["ordinal_criteria"]["accuracy"]["mean_defined_kappa"])

