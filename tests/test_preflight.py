import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/writeclean/scripts"
sys.path.insert(0, str(SCRIPTS))
try:
    import audit
    import preflight
finally:
    sys.path.pop(0)


def ppt(parts, first="", second="", hide_page=False):
    """Reverse slide order. Mix absolute and relative internal targets."""
    parts["ppt/presentation.xml"] = (
        '<presentation xmlns:r="urn:rel"><sldIdLst><sldId id="61" r:id="s2"/>'
        '<sldId id="83" r:id="s1"/></sldIdLst></presentation>')
    parts["ppt/_rels/presentation.xml.rels"] = (
        '<Relationships><Relationship Id="s1" Target="slides/slide1.xml" Type="urn:test/slide"/>'
        '<Relationship Id="s2" Target="/ppt/slides/slide2.xml" Type="urn:test/slide"/></Relationships>')
    for file_no, content in [(2, first), (1, second)]:
        show = "0" if file_no == 2 and hide_page else "1"
        parts[f"ppt/slides/slide{file_no}.xml"] = (
            f'<sld show="{show}"><cSld><spTree>{content}</spTree></cSld></sld>')


def shape(text, hidden=False):
    return (f'<sp><nvSpPr><cNvPr hidden="{int(hidden)}"/></nvSpPr>'
            f'<txBody><p><r><t>{text}</t></r></p></txBody></sp>')


class MarkerTests(unittest.TestCase):
    def test_bracketed_markers(self):
        for value in ["[待核：日期]", "【编辑备注：确认】", "[TBD: name]", "[Editor's note: check]",
                      "[Editor: unclear]", "口播提示：换页", "<!-- unresolved -->"]:
            with self.subTest(value=value):
                self.assertEqual(audit.audit("", value)["signals"]["editorial_marker"], 1)

    def test_uncertainty_labels_and_protected_spans(self):
        for value in ["交付日期尚未确定。", "采购申请仍待审批。", "单价待核", "[普通标签]",
                      "“[待核：日期]”", chr(96) + "[TBD: name]" + chr(96),
                      "~~~\n[TBD]\n~~~", "https://example.com/[TBD]"]:
            with self.subTest(value=value):
                self.assertEqual(preflight.markers(value), 0)

    def test_count_units(self):
        diff = audit.audit("10件", "10套")["numbers"]
        self.assertEqual(diff, {"removed": {"10件": 1}, "added": {"10套": 1}})

    def test_regression_manifest_and_pairs(self):
        expected, target = (ROOT / "evals/review-v05-candidates.sha256").read_text().strip().split("  ")
        data = (ROOT / target).read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), expected)
        records = [json.loads(row) for row in data.decode().splitlines()]
        ids = [r["id"] for r in records]
        self.assertEqual(ids, [f"W05-{i:02}" for i in range(1, 13)])
        self.assertTrue(all(r["must_preserve"] and r["must_not"] for r in records))
        paired = (ROOT / "evals/results/v05/outputs.jsonl").read_text(encoding="utf8")
        results = [json.loads(line) for line in paired.splitlines()]
        self.assertEqual(len(results), 2 * len(ids))
        self.assertEqual({(r["id"], r["system"]) for r in results if r["text"].strip()},
                         {(cid, version) for cid in ids for version in ("0.4.1", "0.5.0")})


class OfficeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.parts = {}
        self.path = Path(self.tmp.name) / "private-name.pptx"

    def save(self):
        with ZipFile(self.path, "w") as pkg:
            for name, xml in self.parts.items():
                pkg.writestr(name, xml.encode())

    def findings(self, *required):
        self.save()
        return preflight.inspect(self.path, required)["findings"]

    def cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPTS / "preflight.py"), str(self.path), *args],
                              capture_output=True, text=True)

    def test_visible_order_split_runs_case_and_multiple_requirements(self):
        ppt(self.parts, '<sp><p><r><t>Mo</t></r><r><t>del B</t></r></p></sp>', shape("Control"))
        self.assertEqual(self.findings((1, "MODEL b"), (2, "Control")), [])
        self.assertEqual(self.findings((1, "model B"), (2, "Model B")),
                         [{"kind": "missing_required", "location": "slide 2",
                           "count": 1, "requirement": 2}])

    def test_table_cell_boundaries(self):
        ppt(self.parts, "<tbl><tc><p><t>Part</t></p><p><t>B</t></p></tc>"
                        "<tc><p><t>Plus</t></p></tc></tbl>")
        self.assertEqual(self.findings((1, "Part B")), [])
        self.assertEqual(self.findings((1, "B Plus"))[0]["kind"], "missing_required")

    def test_no_match_across_objects(self):
        ppt(self.parts, shape("One") + shape("Two"))
        self.assertEqual(self.findings((1, "One Two"))[0]["kind"], "missing_required")

    def test_hidden_shapes_and_groups(self):
        ppt(self.parts, shape("Private", True) +
            '<grpSp><nvGrpSpPr><cNvPr hidden="true"/></nvGrpSpPr>' + shape("Private") + "</grpSp>")
        issues = self.findings((1, "Private"))
        self.assertEqual([(x["kind"], x["count"]) for x in issues],
                         [("hidden_shape", 2), ("missing_required", 1)])

    def test_hidden_slide_cannot_satisfy_requirement(self):
        ppt(self.parts, shape("Draft"), hide_page=True)
        self.assertEqual([x["kind"] for x in self.findings((1, "Draft"))],
                         ["hidden_slide", "missing_required"])

    def test_speaker_notes_comments_and_boilerplate(self):
        ppt(self.parts)
        notes = ('<notes><sp><nvSpPr><nvPr><ph type="sldNum"/></nvPr></nvSpPr>'
                 '<txBody><p><fld><t>1</t></fld></p></txBody></sp>')
        path = "ppt/notesSlides/notesSlide2.xml"
        self.parts[path] = notes + shape("  ") + "</notes>"
        self.assertFalse(self.findings())
        self.parts[path] = notes + shape("Secret") + "</notes>"
        self.parts["ppt/comments/comment2.xml"] = "<cmLst><cm><text>Secret</text></cm></cmLst>"
        self.parts["ppt/comments/modernComment1.xml"] = "<cmLst><cm/></cmLst>"
        self.assertEqual([x["kind"] for x in self.findings((1, "Secret"))],
                         ["missing_required", "speaker_notes", "comments", "comments"])

    def test_cli_is_read_only_and_does_not_echo_text(self):
        ppt(self.parts, shape("[TBD: secret-source]"))
        self.save()
        before = self.path.read_bytes()
        for strict, expected in [([], 0), (["--strict"], 1)]:
            result = self.cli(*strict, "--require-on", "1", "secret-term")
            self.assertEqual(result.returncode, expected)
            self.assertNotIn("secret", result.stdout + result.stderr)
            self.assertNotIn("private-name", result.stdout + result.stderr)
            self.assertEqual([r["kind"] for r in json.loads(result.stdout)["findings"]],
                             ["editorial_marker", "missing_required"])
        self.assertEqual(before, self.path.read_bytes())

    def test_word_layers_and_hidden_flag(self):
        self.path = self.path.with_suffix(".docx")
        self.parts["word/document.xml"] = (
            '<document xmlns:w="urn:word"><body><p><ins><r><rPr><vanish/></rPr>'
            '<t>Hidden</t></r></ins><r><rPr><vanish w:val="off"/></rPr><t>Public</t></r>'
            '</p><p><r><t>[待</t></r><r><t>核：日期]</t></r></p></body></document>')
        self.parts["word/comments.xml"] = "<comments><comment/></comments>"
        for part in ["header1", "footer1", "footnotes", "endnotes"]:
            self.parts[f"word/{part}.xml"] = "<root><p><r><t>[TBD]</t></r></p></root>"
        issues = self.findings()
        self.assertEqual(sum(r["count"] for r in issues if r["kind"] == "hidden_text"), 1)
        self.assertEqual(sum(r["kind"] == "editorial_marker" for r in issues), 5)
        self.assertTrue(any(r["location"].endswith("paragraph 2") for r in issues))
        self.assertIn("tracked_revision", {r["kind"] for r in issues})
        self.assertIn("comments", {r["kind"] for r in issues})
        self.assertEqual(self.cli("--require-on", "1", "Public").returncode, 2)

    def test_reject_bad_slide_and_relationship(self):
        ppt(self.parts)
        self.save()
        for args in [("0", "A"), ("3", "A"), ("no", "A"), ("1", " ")]:
            self.assertEqual(self.cli("--require-on", *args).returncode, 2)
        rels = "ppt/_rels/presentation.xml.rels"
        self.parts[rels] = self.parts[rels].replace('Id="s1"', 'Id="s1" TargetMode="External"')
        self.save()
        self.assertEqual(self.cli().returncode, 2)

    def test_xml_budget_and_unrelated_media(self):
        ppt(self.parts)
        self.parts["ppt/media/example.bin"] = "[TBD: ignored attachment]" * 500
        self.assertEqual(self.findings(), [])
        original = preflight.MAX_TOTAL
        self.addCleanup(setattr, preflight, "MAX_TOTAL", original)
        preflight.MAX_TOTAL = 32
        with self.assertRaises(ValueError):
            preflight.inspect(self.path)

    def test_comment_container_without_text(self):
        ppt(self.parts)
        self.parts["ppt/comments/comment1.xml"] = "<cmLst/>"
        self.assertEqual(self.findings()[0]["kind"], "comment_part")

    def test_bad_xml_and_package_return_generic_error(self):
        for xml in ["<invalid>", '<!DOCTYPE doc [<!ENTITY x "secret">]><document/>']:
            ppt(self.parts)
            self.parts["ppt/presentation.xml"] = xml
            self.save()
            result = self.cli()
            self.assertEqual(result.returncode, 2)
            self.assertNotIn("secret", result.stderr)
        self.path.write_bytes(b"invalid")
        self.assertEqual(self.cli().returncode, 2)
        self.path = self.path.with_suffix(".xlsx")
        self.assertEqual(self.cli().returncode, 2)


if __name__ == "__main__":
    unittest.main()
