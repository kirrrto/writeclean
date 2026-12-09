import importlib.util
from pathlib import Path
import unittest
p = Path(__file__).resolve().parents[1] / "skills/plaincraft/scripts/audit.py"
spec = importlib.util.spec_from_file_location("audit", p)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class AuditTests(unittest.TestCase):
    def test_number_change(self):
        r = mod.audit("续航 45 分钟", "续航 60 分钟")
        self.assertTrue(r["numbers"]["removed"])
        self.assertTrue(r["numbers"]["added"])
    def test_number_preserved(self):
        self.assertEqual(mod.audit("时间 45 分钟", "耗时 45分钟")["numbers"], {"removed": {}, "added": {}})
    def test_quote_change(self):
        self.assertTrue(mod.audit("称“预计交付”", "称“已交付”")["quotes"]["removed"])
    def test_link_and_code(self):
        r = mod.audit("https://example.org/a `foo`", "https://example.org/b `bar`")
        self.assertTrue(r["urls"]["added"])
        self.assertTrue(r["inline_code"]["removed"])
    def test_chinese_adjacent_numbers(self):
        r = mod.audit("去年31万，今年64万", "去年31万，今年46万")
        self.assertEqual(r["numbers"]["removed"], {"64万": 1})
        self.assertEqual(r["numbers"]["added"], {"46万": 1})
    def test_code_whitespace_is_meaningful(self):
        r = mod.audit("`a b`", "`ab`")
        self.assertTrue(r["inline_code"]["removed"])
    def test_quoted_whitespace_is_meaningful(self):
        r = mod.audit("“a b”", "“ab”")
        self.assertTrue(r["quotes"]["removed"])
    def test_fenced_code(self):
        self.assertTrue(mod.audit("```python\nx=1\n```", "```python\nx=2\n```")["fenced_code"]["removed"])
    def test_signal_not_score(self):
        r = mod.audit("", "这是一项颠覆性设计。")
        self.assertEqual(r["signals"]["inflation"], 1)
        self.assertNotIn("score", r)
    def test_repeated_value(self):
        self.assertEqual(mod.audit(" 45 分钟， 45 分钟", " 45 分钟")["numbers"]["removed"].get("45分钟"), 1)

if __name__ == "__main__":
    unittest.main()
