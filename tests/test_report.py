"""报告：论文里的文字不能变成网页代码，没写全依据的定级不能发布。"""
import copy
import json
import html
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1]
SCRIPT = ROOT / "skills/paper-flaw-finder/scripts/make_report.py"
sys.path.insert(0, str(SCRIPT.parent))
import make_report as m  # noqa: E402

EVIL = '<script>alert(1)</script><img src=x onerror="alert(2)">'
FULL = {"grade": "important", "title": "两组数恰好差 3.10", "why": "论文说两组独立", "tried": "选错列：不成立", "open": "上传了示例表", "impact": "组间比较需要复核", "need": "原始导出文件"}


class Validate(unittest.TestCase):
    scan = {"papers": [{"id": "p01", "leads": [{"id": "p01-1"}]}], "cross": []}

    def test_grade_needs_evidence(self):
        self.assertEqual(m.problems(self.scan, {"leads": {"p01-1": FULL}}), ([], []))
        for k in ("title", "why", "tried", "open", "impact", "need"):
            r = copy.deepcopy(FULL)
            del r[k]
            self.assertTrue(m.problems(self.scan, {"leads": {"p01-1": r}})[0], k)

    def test_unknown_ids_and_grades(self):
        self.assertTrue(m.problems(self.scan, {"leads": {"p09-9": FULL}})[0])
        self.assertTrue(m.problems(self.scan, {"leads": {"p01-1": {**FULL, "grade": "fraud"}}})[0])

    def test_conclusive_wording(self):
        self.assertTrue(m.problems(self.scan, {"headline": "此人学术造假"})[1])
        self.assertTrue(m.problems(self.scan, {"headline": "2 篇的数据疑似伪造"})[1])
        self.assertTrue(m.problems(self.scan, {"papers": {"p01": "Suspected falsification"}})[1])
        self.assertEqual(m.problems(self.scan, {"headline": "两列数据存在固定差值"}), ([], []))

    def test_unreviewed(self):
        """确保原始发现仅显示待复核，避免从数值模式直接推断成因。"""
        paper = {"id": "p01", "leads": [{"id": "a", "type": "uniform_random"}]}
        for lang, label in (("zh", "待复核"), ("en", "To review")):
            report = m.Report({"papers": [paper]}, {}, ROOT, lang)
            self.assertEqual(report.state(paper), "todo")
            self.assertIn(f'>{label}</p>', report.card(report.found["p01"][0]))

    def test_demo_grades(self):
        """验证两个语言版本对同一项发现给出相同的复核等级。"""
        for lang in ("zh", "en"):
            data = json.loads((ROOT / f"examples/batch-demo/review.{lang}.json").read_text())
            self.assertEqual({k: v["grade"] for k, v in data["leads"].items()}, {
                "p03-1": "unclear", "p06-1": "important", "x1": "important",
                "p09-1": "critical", "p13-1": "error", "p02-1": "cleared", "p07-1": "cleared",
            })


class Page(unittest.TestCase):
    def test_paper_text_is_escaped(self):
        s = m.esc(EVIL) + m.text(EVIL)
        self.assertNotIn("<script", s)
        self.assertNotIn("<img", s)
        self.assertIn("alert(1)", html.unescape(s))

    def test_published_samples(self):
        """网站上的示例报告：标明虚构，不被搜索引擎收录，导航的每个目标都存在，不从外部加载东西。"""
        for f, word in (("site/demo/index.html", "全部虚构"), ("site/en/demo/index.html", "all fictional")):
            page = (ROOT / f).read_text(encoding="utf-8")
            self.assertIn(word, page)
            self.assertIn("noindex", page)
            ids = set(re.findall(r'\bid="([^"]+)"', page))
            links = set(re.findall(r'href="#([^"]+)"', page))
            self.assertGreaterEqual(len(links), 26)
            self.assertLessEqual(links, ids)
            self.assertFalse(re.findall(r'(?:src|srcset)="(?!data:)[^"]+', page))
            self.assertFalse(re.findall(r'<link[^>]+href="https?:', page))


if __name__ == "__main__":
    unittest.main()
