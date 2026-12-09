import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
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


    def test_duplicate_key_alias(self):
        _, key=ev.prepare(self.cases,self.outputs,42)
        with self.assertRaises(ValueError):
            ev.report(key+[key[0]],[])

    def test_empty_cases(self):
        with self.assertRaises(ValueError):
            ev.prepare([],[],42)

    def test_duplicate_case_system(self):
        _, key=ev.prepare(self.cases,self.outputs,42)
        with self.assertRaises(ValueError):
            ev.report(key+[dict(key[0],alias="extra")],[])

    def test_fact_failure_is_visible(self):
        _, key=ev.prepare(self.cases,self.outputs,42)
        ratings=[dict(alias=r["alias"],reviewer="R",facts_pass=r["system"]=="B",
                       naturalness=5,purpose_fit=5,structure=5,restraint=5) for r in key]
        report=ev.report(key,ratings)
        self.assertEqual(report["A"]["fact_pass_rate"],0)
        self.assertIsNone(report["A"]["mean_dimensions_fact_pass_only"]["naturalness"])
        self.assertEqual(report["B"]["fact_pass_rate"],1)

    def test_missing_keys_and_non_dict_raise_value_error(self):
        with self.assertRaises(ValueError):
            ev.prepare([{}], self.outputs, 42)
        with self.assertRaises(ValueError):
            ev.prepare(["bad"], self.outputs, 42)
        with self.assertRaises(ValueError):
            ev.prepare(self.cases, [{"id": "H1", "system": "A"}], 42)
        _, key = ev.prepare(self.cases, self.outputs, 42)
        with self.assertRaises(ValueError):
            ev.report(key, [{"alias": key[0]["alias"], "reviewer": "R"}])

    def test_padded_identifiers_rejected(self):
        with self.assertRaises(ValueError):
            ev.prepare([{"id": " H1"}], self.outputs, 42)
        _, key = ev.prepare(self.cases, self.outputs, 42)
        bad = [{"alias": r["alias"], "reviewer": " R ", "facts_pass": True,
                "naturalness": 3, "purpose_fit": 3, "structure": 3, "restraint": 3} for r in key]
        with self.assertRaises(ValueError):
            ev.report(key, bad)

    def test_prepare_independent_of_case_order(self):
        self.assertEqual(
            ev.prepare(self.cases, self.outputs, 42),
            ev.prepare(list(reversed(self.cases)), list(reversed(self.outputs)), 42),
        )

    def test_common_fact_pass_prevents_subset_distortion(self):
        _, key = ev.prepare(self.cases, self.outputs, 42)
        ratings = []
        for r in key:
            if r["id"] == "H1":
                score = 4 if r["system"] == "A" else 3
                fp = True
            else:
                score = 2 if r["system"] == "A" else 5
                fp = r["system"] == "A"
            ratings.append({
                "alias": r["alias"], "reviewer": "R", "facts_pass": fp,
                "naturalness": score, "purpose_fit": score, "structure": score, "restraint": score,
            })
        rep = ev.report(key, ratings)
        self.assertEqual(rep["A"]["mean_dimensions_fact_pass_only"]["naturalness"], 3.0)
        self.assertEqual(rep["B"]["mean_dimensions_fact_pass_only"]["naturalness"], 3.0)
        self.assertEqual(rep["A"]["common_fact_pass_ratings"], 1)
        self.assertEqual(rep["B"]["common_fact_pass_ratings"], 1)
        self.assertEqual(rep["A"]["mean_dimensions_common_fact_pass"]["naturalness"], 4.0)
        self.assertEqual(rep["B"]["mean_dimensions_common_fact_pass"]["naturalness"], 3.0)
        self.assertEqual(rep["A"]["fact_failed_cases"], [])
        self.assertEqual(rep["B"]["fact_failed_cases"], ["H2"])

    def test_agreement_single_and_multi_reviewer(self):
        _, key = ev.prepare(self.cases, self.outputs, 42)
        r1 = [{"alias": r["alias"], "reviewer": "R1", "facts_pass": True,
               "naturalness": 4, "purpose_fit": 4, "structure": 4, "restraint": 4} for r in key]
        single = ev.agreement(key, r1)
        self.assertEqual(single["reviewers"], ["R1"])
        self.assertIsNone(single["facts_pass_unanimous_rate"])
        self.assertIsNone(single["dimension_mean_abs_diff"]["naturalness"])
        r2 = [{"alias": r["alias"], "reviewer": "R2", "facts_pass": idx != 0,
               "naturalness": 3, "purpose_fit": 4, "structure": 2, "restraint": 4} for idx, r in enumerate(key)]
        multi = ev.agreement(key, r1 + r2)
        self.assertEqual(multi["reviewers"], ["R1", "R2"])
        self.assertEqual(multi["items"], 4)
        self.assertEqual(multi["facts_pass_unanimous_rate"], 0.75)
        self.assertEqual(multi["dimension_mean_abs_diff"], {
            "naturalness": 1.0, "purpose_fit": 0.0, "structure": 2.0, "restraint": 0.0,
        })

    def test_cli_rejects_identical_blind_and_key_paths(self):
        with contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as ctx:
                ev.main(["prepare", "c.jsonl", "o.jsonl", "same.jsonl", "same.jsonl"])
        self.assertEqual(ctx.exception.code, 2)

    def test_cli_rejects_overwriting_input_paths(self):
        bad_invocations = [
            ["prepare", "c.jsonl", "o.jsonl", "c.jsonl", "k.jsonl"],
            ["prepare", "c.jsonl", "o.jsonl", "o.jsonl", "k.jsonl"],
            ["prepare", "c.jsonl", "o.jsonl", "b.jsonl", "c.jsonl"],
            ["prepare", "c.jsonl", "o.jsonl", "b.jsonl", "o.jsonl"],
        ]
        for argv in bad_invocations:
            with self.subTest(argv=argv):
                with contextlib.redirect_stderr(io.StringIO()):
                    with self.assertRaises(SystemExit) as ctx:
                        ev.main(argv)
                self.assertEqual(ctx.exception.code, 2)

    def test_cli_roundtrip_bom_and_error_handling(self):
        with tempfile.TemporaryDirectory() as tmp:
            td = Path(tmp)
            cases_p = td / "cases.jsonl"
            outputs_p = td / "outputs.jsonl"
            blind_p = td / "blind.jsonl"
            key_p = td / "key.jsonl"
            ratings_p = td / "ratings.jsonl"
            cases_p.write_text("".join(json.dumps(r) + "\n" for r in self.cases), encoding="utf-8-sig")
            outputs_p.write_text("".join(json.dumps(r) + "\n" for r in self.outputs), encoding="utf-8-sig")
            ev.main(["prepare", str(cases_p), str(outputs_p), str(blind_p), str(key_p), "--seed", "7"])
            key_rows = ev.read(key_p)
            self.assertEqual(len(key_rows), 4)
            ratings = [
                {
                    "alias": r["alias"], "reviewer": rev, "facts_pass": True,
                    "naturalness": 4, "purpose_fit": 4, "structure": 4, "restraint": 4,
                }
                for rev in ("R1", "R2") for r in key_rows
            ]
            ratings_p.write_text("".join(json.dumps(r) + "\n" for r in ratings), encoding="utf-8-sig")
            rep_out = io.StringIO()
            with contextlib.redirect_stdout(rep_out):
                ev.main(["report", str(key_p), str(ratings_p)])
            rep = json.loads(rep_out.getvalue())
            self.assertEqual(rep["A"]["fact_pass_rate"], 1.0)
            agr_out = io.StringIO()
            with contextlib.redirect_stdout(agr_out):
                ev.main(["agreement", str(key_p), str(ratings_p)])
            agr = json.loads(agr_out.getvalue())
            self.assertEqual(agr["facts_pass_unanimous_rate"], 1.0)
            bad_p = td / "bad.jsonl"
            bad_p.write_text("{not json\n", encoding="utf-8")
            for argv in (
                ["report", str(td / "missing.jsonl"), str(ratings_p)],
                ["report", str(bad_p), str(ratings_p)],
            ):
                with self.subTest(argv=argv):
                    with contextlib.redirect_stderr(io.StringIO()):
                        with self.assertRaises(SystemExit) as ctx:
                            ev.main(argv)
                    self.assertEqual(ctx.exception.code, 2)

    def test_rejects_bool_and_out_of_range_scores(self):
        _, key = ev.prepare(self.cases, self.outputs, 42)
        base = [
            {"alias": r["alias"], "reviewer": "R", "facts_pass": True,
             "naturalness": 3, "purpose_fit": 3, "structure": 3, "restraint": 3}
            for r in key
        ]
        for field, bad_val in [
            ("naturalness", True),
            ("naturalness", False),
            ("naturalness", 0),
            ("naturalness", 6),
            ("naturalness", 3.5),
            ("facts_pass", 1),
        ]:
            with self.subTest(field=field, bad_val=bad_val):
                mutated = [dict(row) for row in base]
                mutated[0][field] = bad_val
                with self.assertRaises(ValueError):
                    ev.report(key, mutated)

    def test_agreement_three_reviewers(self):
        _, key = ev.prepare(self.cases, self.outputs, 42)
        r1 = [{"alias": r["alias"], "reviewer": "R1", "facts_pass": True,
               "naturalness": 4, "purpose_fit": 4, "structure": 4, "restraint": 4} for r in key]
        r2 = [{"alias": r["alias"], "reviewer": "R2", "facts_pass": idx != 0,
               "naturalness": 3, "purpose_fit": 4, "structure": 2, "restraint": 5} for idx, r in enumerate(key)]
        r3 = [{"alias": r["alias"], "reviewer": "R3", "facts_pass": idx not in (0, 1),
               "naturalness": 5, "purpose_fit": 4, "structure": 2, "restraint": 3} for idx, r in enumerate(key)]
        agr = ev.agreement(key, r1 + r2 + r3)
        self.assertEqual(agr["reviewers"], ["R1", "R2", "R3"])
        self.assertEqual(agr["items"], 4)
        self.assertEqual(agr["facts_pass_unanimous_rate"], 0.5)
        self.assertEqual(agr["dimension_mean_abs_diff"], {
            "naturalness": 1.333, "purpose_fit": 0.0, "structure": 1.333, "restraint": 1.333,
        })
