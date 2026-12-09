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

    def test_electrical_units(self):
        for a,b in [("12V","12A"),("3.5 kWh","3.5 kW"),("120 kPa","120 Pa"),("2 GB/s","2 MB/s"),("40 Wh","40 W")]:
            with self.subTest(a=a,b=b):
                self.assertTrue(mod.audit(a,b)["numbers"]["removed"])

    def test_comparison_direction(self):
        self.assertTrue(mod.audit("P95 <= 800ms","P95 >= 800ms")["numbers"]["removed"])

    def test_english_quote(self):
        self.assertTrue(mod.audit('"not approved"','"approved"')["quotes"]["removed"])

    def test_tilde_fence(self):
        r=mod.audit("~~~python\nx=1\n~~~","~~~python\nx=2\n~~~")
        self.assertTrue(r["fenced_code"]["removed"])
        self.assertFalse(r["numbers"]["removed"])

    def test_longer_fence_contains_shorter(self):
        b="````markdown\n```python\nx=1\n```\n````"
        self.assertTrue(mod.audit(b,b.replace("x=1","x=2"))["fenced_code"]["removed"])

    def test_inline_multiple_backticks(self):
        self.assertTrue(mod.audit("``a`b``","``a`c``")["inline_code"]["removed"])

    def test_protected_code_not_style_signal(self):
        self.assertEqual(mod.audit("", "`赋能`")["signals"]["inflation"],0)

    def test_link_balanced_parentheses(self):
        r=mod.audit("[source](https://example.org/a(b))","https://example.org/a(b).")
        self.assertFalse(r["urls"]["removed"])

    def test_url_delimited_by_chinese(self):
        r=mod.audit("见 https://example.org/a，随后更新","见 https://example.org/a。")
        self.assertFalse(r["urls"]["removed"])

    def test_bag_of_words_is_not_fact_validation(self):
        r=mod.audit("A=10，B=20","A=20，B=10")
        self.assertFalse(r["numbers"]["removed"])
        self.assertIn("cannot verify entity/value relationships",r["notice"])

    def test_unit_does_not_cross_line(self):
        self.assertEqual(mod.audit("12\nW","12")["numbers"]["removed"],{})

if __name__ == "__main__":
    unittest.main()
