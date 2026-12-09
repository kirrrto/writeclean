import hashlib
import importlib.util
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("blind_eval", ROOT / "evals/blind_eval.py")
ev = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ev)


class V041RegressionSetTests(unittest.TestCase):
    def test_frozen_sha256_manifests(self):
        manifests = [
            "evals/heldout-candidates.sha256",
            "evals/review-v03-candidates.sha256",
            "evals/review-v04-candidates.sha256",
            "evals/review-v041-candidates.sha256",
        ]
        for rel_manifest in manifests:
            with self.subTest(manifest=rel_manifest):
                line = (ROOT / rel_manifest).read_text(encoding="utf-8").strip()
                expected_hex, rel_target = line.split("  ", 1)
                actual_hex = hashlib.sha256((ROOT / rel_target).read_bytes()).hexdigest()
                self.assertEqual(expected_hex, actual_hex)

    def test_v041_schema_diversity_and_mode_expectations(self):
        path = ROOT / "evals/review-v041-candidates.jsonl"
        raw = path.read_bytes()
        self.assertTrue(raw.endswith(bytes([10])))
        rows = [json.loads(ln) for ln in raw.decode("utf-8").splitlines() if ln.strip()]
        self.assertGreaterEqual(len(rows), 12)

        expected_keys = ["id", "genre", "instruction", "source", "must_preserve", "must_not"]
        seen_ids = set()
        has_zh = False
        has_en = False
        for row in rows:
            self.assertEqual(list(row.keys()), expected_keys)
            cid = row["id"]
            self.assertRegex(cid, r"^V041-\d{2}$")
            self.assertNotIn(cid, seen_ids)
            seen_ids.add(cid)
            for field in ("genre", "instruction", "source"):
                self.assertIsInstance(row[field], str)
                self.assertTrue(row[field].strip())
            for field in ("must_preserve", "must_not"):
                self.assertIsInstance(row[field], list)
                self.assertTrue(row[field])
                self.assertTrue(all(isinstance(item, str) and item.strip() for item in row[field]))
            self.assertTrue(
                any(item.startswith("mode:") for item in row["must_preserve"]),
                f"{cid} must declare explicit mode expectation in must_preserve",
            )
            if re.search(r"[\u4e00-\u9fff]", row["source"]):
                has_zh = True
            if re.fullmatch(r"[^\u4e00-\u9fff]+", row["source"]):
                has_en = True

        self.assertTrue(has_zh and has_en)

    def test_v041_no_overlap_with_original_datasets(self):
        prior_paths = [
            "evals/development-cases.jsonl",
            "evals/heldout-candidates.jsonl",
            "evals/review-v03-candidates.jsonl",
            "evals/review-v04-candidates.jsonl",
        ]
        prior_ids, prior_sources, prior_instructions = set(), set(), set()
        for rel in prior_paths:
            for row in ev.read(ROOT / rel):
                prior_ids.add(row["id"])
                prior_sources.add(row["source"].strip())
                prior_instructions.add(row["instruction"].strip())

        v041_rows = ev.read(ROOT / "evals/review-v041-candidates.jsonl")
        for row in v041_rows:
            self.assertNotIn(row["id"], prior_ids)
            self.assertNotIn(row["source"].strip(), prior_sources)
            self.assertNotIn(row["instruction"].strip(), prior_instructions)

    def test_v041_blind_eval_prepare_roundtrip(self):
        cases = ev.read(ROOT / "evals/review-v041-candidates.jsonl")
        outputs = [
            {"id": c["id"], "system": sys_name, "text": f"sample {sys_name} for {c['id']}"}
            for c in cases
            for sys_name in ("baseline", "0.4.1")
        ]
        blind, key = ev.prepare(cases, outputs, seed=20261211)
        self.assertEqual(len(blind), len(cases) * 2)
        self.assertEqual(len(key), len(cases) * 2)
        self.assertTrue(all("system" not in item for item in blind))

    def test_skill_frontmatter_and_reference_links(self):
        skill_dir = ROOT / "skills/writeclean"
        skill_text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
        lines = skill_text.splitlines()
        self.assertEqual(lines[0], "---")
        end_idx = lines.index("---", 1)
        frontmatter = " ".join(lines[1:end_idx])
        self.assertIn("name: writeclean", frontmatter)
        for token in ("translate", "翻译", "not chat persona or AI-detector evasion", "不用于规避 AI 检测"):
            self.assertIn(token, frontmatter)
        refs = re.findall(r"\((references/[a-zA-Z0-9_.-]+\.md)\)", skill_text)
        self.assertEqual(
            set(refs),
            {"references/editorial-contract.md", "references/genres.md", "references/examples.md"},
        )
        for rel in refs:
            content = (skill_dir / rel).read_text(encoding="utf-8")
            self.assertTrue(content.strip())

    def test_modality_invariants_and_counterexample_contract(self):
        skill_dir = ROOT / "skills/writeclean"
        skill_text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
        contract_text = (skill_dir / "references/editorial-contract.md").read_text(encoding="utf-8")
        examples_text = (skill_dir / "references/examples.md").read_text(encoding="utf-8")

        # Normative, conditional, permission, and prohibition force as compression-proof invariants
        for token in (
            "规范强制、条件、许可与禁止语气",
            "语义不变量",
            "描述性速记",
            "must/shall/may/must not",
            "确实不可调和",
        ):
            self.assertIn(token, skill_text)

        for token in (
            "normative, conditional, permission, and prohibition force",
            "semantic invariants",
            "descriptive shorthand",
            "irreconcilable",
        ):
            self.assertIn(token, contract_text)

        # Keep prior 0.4.1 improvements intact
        for token in (
            "按底层主张或问题合并去重",
            "仅对交付必需的缺失事实",
            "不自行插入括号差值或派生计算",
            "小标题须准确匹配所含条目",
            "无意近距重复用词",
            "按用户指定的字面单位计算",
        ):
            self.assertIn(token, skill_text)

        # Illustrative counterexample exists and does not copy frozen V041-10 / V041-11 cases
        self.assertIn("描述性速记", examples_text)
        self.assertIn("descriptive shorthand", examples_text)
        for frozen_term in ("冷链主柜", "开门告警延迟", "逆变器输入电压", "输出频差"):
            self.assertNotIn(frozen_term, examples_text)
            self.assertNotIn(frozen_term, contract_text)


if __name__ == "__main__":
    unittest.main()
