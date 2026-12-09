import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
p = Path(__file__).resolve().parents[1] / "skills/writeclean/scripts/audit.py"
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

    def test_english_time_scale_and_rate_units(self):
        for a, b in [
            ("P95 <= 800ms", "P95 <= 800s"),
            ("45 minutes", "45 seconds"),
            ("10h", "10min"),
            ("5 million", "5 billion"),
            ("100 Mbps", "100 kbps"),
            ("10µm", "10mm"),
        ]:
            with self.subTest(a=a, b=b):
                self.assertTrue(mod.audit(a, b)["numbers"]["removed"])

    def test_currency_prefixes_and_codes(self):
        for a, b in [("$50", "¥50"), ("USD 100", "CNY 100"), ("$5M", "$5K")]:
            with self.subTest(a=a, b=b):
                self.assertTrue(mod.audit(a, b)["numbers"]["removed"])

    def test_iso_date_swap(self):
        r = mod.audit("Deadline: 2026-01-05", "Deadline: 2026-05-01")
        self.assertEqual(r["numbers"]["removed"], {"2026-01-05": 1})
        self.assertEqual(r["numbers"]["added"], {"2026-05-01": 1})

    def test_operators_adjacent_digits_and_arrows(self):
        self.assertTrue(mod.audit("P95<=800ms", "P95>=800ms")["numbers"]["removed"])
        self.assertTrue(mod.audit("误差 ±5%", "误差 5%")["numbers"]["removed"])
        self.assertTrue(mod.audit("x != 0", "x = 0")["numbers"]["removed"])
        self.assertTrue(mod.audit("> -5°C", "> 5°C")["numbers"]["removed"])
        self.assertEqual(mod.audit("3.4% -> 2.9%", "3.4% 降至 2.9%")["numbers"], {"removed": {}, "added": {}})

    def test_markdown_bullet_and_hyphenated_identifiers(self):
        self.assertEqual(mod.audit("- 20 并发", "20 并发")["numbers"], {"removed": {}, "added": {}})
        self.assertEqual(mod.audit("UTF-8 编码", "8 位")["numbers"], {"removed": {}, "added": {}})
        self.assertTrue(mod.audit("-10°C", "10°C")["numbers"]["removed"])

    def test_inline_triple_backticks_not_unclosed_fence(self):
        before = "```foo``` is a token\n价格 100 元"
        after = "```foo``` is a token\n价格 200 元"
        r = mod.audit(before, after)
        self.assertEqual(r["fenced_code"], {"removed": {}, "added": {}})
        self.assertEqual(r["numbers"]["removed"], {"100元": 1})
        self.assertEqual(r["numbers"]["added"], {"200元": 1})

    def test_crlf_fenced_code(self):
        before = "```python\r\nx=1\r\n```\r\n价格 100 元"
        after = "```python\r\nx=1\r\n```\r\n价格 200 元"
        r = mod.audit(before, after)
        self.assertEqual(r["fenced_code"], {"removed": {}, "added": {}})
        self.assertEqual(r["numbers"]["removed"], {"100元": 1})

    def test_smart_single_quote_with_contraction(self):
        r = mod.audit("He said ‘don’t ship’.", "He said ‘ship now’.")
        self.assertEqual(r["quotes"]["removed"], {"‘don’t ship’": 1})
        self.assertEqual(r["quotes"]["added"], {"‘ship now’": 1})

    def test_url_brackets_and_nested_punctuation(self):
        r1 = mod.audit("见「https://example.org/a」", "见 https://example.org/a")
        self.assertEqual(r1["urls"], {"removed": {}, "added": {}})
        r2 = mod.audit("(see https://example.org/a(b).)", "https://example.org/a(b)?")
        self.assertEqual(r2["urls"], {"removed": {}, "added": {}})
        r3 = mod.audit("[https://example.org/a]:", "https://example.org/a")
        self.assertEqual(r3["urls"], {"removed": {}, "added": {}})

    def test_quoted_text_excluded_from_style_signals(self):
        r = mod.audit("", "负责人称“这是革命性的突破”。")
        self.assertEqual(r["signals"]["inflation"], 0)

    def test_english_style_signals(self):
        text = "In today's fast-paced world, this groundbreaking tool shines. It's not just fast, it's transformative. In conclusion, we agree."
        r = mod.audit("", text)
        self.assertEqual(r["signals"]["generic_opening"], 1)
        self.assertEqual(r["signals"]["inflation"], 2)
        self.assertEqual(r["signals"]["formulaic_contrast"], 1)
        self.assertEqual(r["signals"]["generic_closing"], 1)

    def test_compact_hyphen_ranges_not_negative(self):
        pairs = [
            ("2.0%-3.0%", "2.0% 至 3.0%"),
            ("2.0%-3.0%", "2.0%–3.0%"),
            ("30分钟-45分钟", "30 分钟至 45 分钟"),
            ("10℃-40℃", "10℃ 至 40℃"),
            ("100元-200元", "100 元至 200 元"),
            ("2024年-2026年", "2024 年至 2026 年"),
            ("5‰-10‰", "5‰ 至 10‰"),
            ("10°-20°", "10° 至 20°"),
            ("50人-100人", "50 人至 100 人"),
            ("10€-20€", "10€ 至 20€"),
        ]
        for a, b in pairs:
            with self.subTest(a=a, b=b):
                self.assertEqual(mod.audit(a, b)["numbers"], {"removed": {}, "added": {}})

    def test_compact_range_vs_true_negative_detected(self):
        r = mod.audit("margin 10%-15%", "margin 10%, down -15%")
        self.assertEqual(r["numbers"]["removed"], {"15%": 1})
        self.assertEqual(r["numbers"]["added"], {"-15%": 1})
        for a, b, removed in [
            ("-10°C", "10°C", "-10°C"),
            ("> -5°C", "> 5°C", ">-5°C"),
            ("(-5%)", "(5%)", "-5%"),
            ("气温-10℃", "气温 10℃", "-10℃"),
            ("今日-5%", "今日 5%", "-5%"),
            ("-10℃--5℃", "-10℃-5℃", "-5℃"),
        ]:
            with self.subTest(a=a, b=b):
                self.assertEqual(mod.audit(a, b)["numbers"]["removed"], {removed: 1})

    def test_percentage_point_units(self):
        for a, b, removed, added in [
            ("up 1.0 percentage point", "up 1.0%", "1.0percentagepoint", "1.0%"),
            ("up 2.5 percentage points", "up 2.5 percent", "2.5percentagepoints", "2.5percent"),
            ("提升 10 个百分点", "提升 10%", "10个百分点", "10%"),
            ("提升 10 百分点", "提升 10%", "10百分点", "10%"),
            ("up 1.5 pp", "up 1.5%", "1.5pp", "1.5%"),
            ("100 ppm", "100 pp", "100ppm", "100pp"),
        ]:
            with self.subTest(a=a, b=b):
                r = mod.audit(a, b)
                self.assertEqual(r["numbers"]["removed"], {removed: 1})
                self.assertEqual(r["numbers"]["added"], {added: 1})
        self.assertEqual(mod.audit("10 个百分点", "10个百分点")["numbers"], {"removed": {}, "added": {}})
        self.assertEqual(mod.audit("1.5 pp", "1.5pp")["numbers"], {"removed": {}, "added": {}})
        self.assertEqual(mod.audit("100 ppi", "100")["numbers"], {"removed": {}, "added": {}})

    def test_quote_with_url_punctuation_diff(self):
        r = mod.audit('He said "Visit https://example.org/a."', 'He said "Visit https://example.org/a!"')
        self.assertEqual(r["urls"], {"removed": {}, "added": {}})
        self.assertEqual(r["quotes"]["removed"], {'"Visit https://example.org/a."': 1})
        self.assertEqual(r["quotes"]["added"], {'"Visit https://example.org/a!"': 1})

    def test_quote_preserves_inline_code_and_ignores_code_quotes(self):
        r1 = mod.audit('He said "Run `pytest -q` first."', 'He said "Run `pytest -v` first."')
        self.assertEqual(r1["quotes"]["removed"], {'"Run `pytest -q` first."': 1})
        self.assertEqual(r1["quotes"]["added"], {'"Run `pytest -v` first."': 1})
        self.assertEqual(r1["inline_code"]["removed"], {"`pytest -q`": 1})

        r2 = mod.audit('Use `"` and say "hello".', 'Use `"` and say "world".')
        self.assertEqual(r2["quotes"]["removed"], {'"hello"': 1})
        self.assertEqual(r2["quotes"]["added"], {'"world"': 1})

        r3 = mod.audit('Run `echo "hello"` now.', 'Run `echo "world"` now.')
        self.assertEqual(r3["quotes"], {"removed": {}, "added": {}})
        self.assertEqual(r3["inline_code"]["removed"], {'`echo "hello"`': 1})

        r4 = mod.audit('He said "See https://example.org/v2/100."', 'He said "See https://example.org/v2/200."')
        self.assertEqual(r4["numbers"], {"removed": {}, "added": {}})
        self.assertEqual(r4["urls"]["removed"], {"https://example.org/v2/100": 1})
        self.assertEqual(r4["quotes"]["removed"], {'"See https://example.org/v2/100."': 1})

    def test_fenced_code_excluded_from_style_signals(self):
        r = mod.audit("", "```md\n在当今时代，这是颠覆性的突破。\n```")
        self.assertEqual(r["signals"]["generic_opening"], 0)
        self.assertEqual(r["signals"]["inflation"], 0)

    def test_cli_main_bom_json_and_missing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            orig = Path(tmp) / "orig.md"
            rev = Path(tmp) / "rev.md"
            orig.write_text("提升 10 个百分点", encoding="utf-8-sig")
            rev.write_text("提升 10%", encoding="utf-8-sig")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                mod.main([str(orig), str(rev)])
            data = json.loads(out.getvalue())
            self.assertEqual(data["numbers"]["removed"], {"10个百分点": 1})
            self.assertEqual(data["numbers"]["added"], {"10%": 1})
            with contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as ctx:
                    mod.main([str(Path(tmp) / "missing.md"), str(rev)])
            self.assertEqual(ctx.exception.code, 2)

if __name__ == "__main__":
    unittest.main()
