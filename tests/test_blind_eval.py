import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("blind_eval", Path(__file__).resolve().parents[1]/"evals/blind_eval.py")
ev = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ev)

class BlindEvalTests(unittest.TestCase):
    def setUp(self):
        self.cases = [{"id": "H1"}, {"id": "H2"}]
        self.outputs = [{"id": c["id"], "system": s, "text": "test"} for c in self.cases for s in ["A","B"]]

    def test_blind_complete(self):
        blind, key = ev.prepare(self.cases, self.outputs, 42)
        self.assertEqual(len(blind), 4)
        self.assertTrue(all("system" not in r for r in blind))
        self.assertEqual((blind,key), ev.prepare(self.cases, self.outputs, 42))

    def test_incomplete_matrix(self):
        with self.assertRaises(ValueError):
            ev.prepare(self.cases, self.outputs[:-1], 42)

    def test_incomplete_ratings(self):
        _, key = ev.prepare(self.cases, self.outputs, 42)
        ratings = [{"alias": r["alias"], "reviewer": "R", "facts_pass": True,
                    "naturalness": 3, "purpose_fit": 3, "structure": 3, "restraint": 3} for r in key]
        self.assertEqual(ev.report(key, ratings)["A"]["fact_passes"], 2)
        with self.assertRaises(ValueError):
            ev.report(key, ratings[:-1])
