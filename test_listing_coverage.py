import json
from pathlib import Path
import sys
import unittest

SKILLS = Path(__file__).resolve().parent / "skills"
LISTING = SKILLS / "listing-material-workflow"
sys.path.insert(0, str(LISTING / "scripts"))
from check_listing_coverage import check


class CoverageTest(unittest.TestCase):
    fields = {"标题": "Non-polarized sunglasses for women", "五点1": "Gold bridge",
              "长描述1": "A pair with a gold finish on its frame."}
    terms = [{"id": key, "term": term} for key, term in [
        ("A", "polarized"), ("B", "men"), ("C", "gold frame"),
        ("D", "women gold"), ("E", "SUNGLASSES  for women"), ("F", "aviator")]]

    def run_check(self, reviews):
        return check(self.terms, self.fields, "v1", {"搜索词": "aviator"}, reviews)

    def test_candidates_never_count_as_reviews(self):
        result = self.run_check({})
        self.assertEqual(result["counts"]["待核"], 6)
        self.assertEqual([row["id"] for row in result["rows"] if row["front_candidates"]],
                         ["A", "E"])
        self.assertEqual(result["rows"][-1]["backend_candidates"], ["搜索词"])
        self.assertEqual(result["front_rate"], 0)

    def test_evidence_and_denominator(self):
        def review(status, reason, **quotes):
            return dict(status=status, version="v1", evidence=quotes, reason=reason)
        result = self.run_check({
            "A": review("未覆盖", "实际为非偏光"),
            "B": review("连续原词", "不能取 women 的片段", 标题="men"),
            "C": review("自然表达", "镜框实物金色，finish 描述框色",
                        长描述1="gold finish on its frame"),
            "D": review("自然表达", "证据不存在", 标题="women gold"),
            "E": review("连续原词", "品类和人群一致", 标题="sunglasses for women"),
            "F": review("仅后台", "前台无此框型", 搜索词="aviator")})
        self.assertEqual([r["status"] for r in result["rows"]],
                         ["未覆盖", "待核", "自然表达", "待核", "连续原词", "仅后台"])
        self.assertEqual(result["review_rate"], 4 / 6)
        self.assertEqual(result["front_rate"], 2 / 6)

    def test_missing_evidence_and_old_version(self):
        valid = dict(status="自然表达", reason="镜框金色", version="v1",
                     evidence={"长描述1": "gold finish on its frame"})
        for change in (dict(reason=""), dict(evidence={}), dict(version="old"),
                       dict(status="仅后台"), dict(status="连续原词")):
            self.assertEqual(self.run_check({"C": {**valid, **change}})["counts"]["待核"], 6)

    def test_empty_duplicate_and_unknown_ids(self):
        self.assertIsNone(check([], {}, "v1")["front_rate"])
        with self.assertRaises(ValueError):
            check(self.terms * 2, {}, "v1")
        with self.assertRaises(ValueError):
            self.run_check({"unknown": {}})

    def test_documented_example(self):
        doc = (LISTING / "references/coverage.md").read_text(encoding="utf8")
        example = json.loads(doc.split("```json")[1].split("```")[0])
        self.assertEqual(check(**example)["counts"]["自然表达"], 1)
