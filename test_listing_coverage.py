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


class FinalEvidenceTest(unittest.TestCase):
    def setUp(self):
        doc = (LISTING / "references/coverage.md").read_text(encoding="utf8")
        self.data, extra = [json.loads(part.split("```")[0]) for part in doc.split("```json")[1:]]
        self.data["plan"] = extra["plan"]
        self.review = self.data["reviews"]["K1"]
        self.review.update(proofs=extra["proofs"], revision=check(**self.data)["revision"])

    def assert_pending(self):
        result = check(**self.data)
        self.assertFalse(result["evidence_complete"])
        self.assertEqual(result["front_rate"], 0)

    def test_complete_example_and_legacy(self):
        self.assertTrue(check(**self.data)["evidence_complete"])
        del self.data["plan"]
        self.assertFalse(check(**self.data)["evidence_complete"])

    def test_no_clipping_negated_literal(self):
        for prefix in ("Non-", "NON‑", "not ", "without "):
            result = check([{"id": "K", "term": "polarized"}],
                           {"标题": prefix+"polarized lenses"}, "V",
                           reviews={"K": dict(version="V", status="连续原词",
                                              evidence={"标题": "polarized"}, reason="镜片功能")})
            self.assertEqual(result["counts"]["待核"], 1)
        self.assertEqual(check([dict(id="K", term="non-polarized")],
                               {"标题": "Non-polarized"}, "V", reviews={"K": dict(
                                   version="V", status="连续原词", reason="明确非偏光",
                                   evidence={"标题": "Non-polarized"})})["front_rate"], 1)

    def test_same_id_wrong_variant_or_draft(self):
        for k in ["sku", "market", "store", "selection", "basis", "scope"]:
            old = self.data["plan"][k]
            self.data["plan"][k] = "整页" if k == "scope" else "other"
            self.assert_pending()
            self.data["plan"][k] = old
        self.data["fields"]["长描述第1段"] += " Updated."
        self.assert_pending()

    def test_wrong_part_fact_or_missing_proof(self):
        proof = self.review["proofs"]["镜框颜色"]
        for k, bad in [("fact", "A-鼻梁01"), ("field", "标题"), ("why", ""),
                       ("quote", "gold bridge")]:
            old = proof[k]
            proof[k] = bad
            self.assert_pending()
            proof[k] = old
        self.review["proofs"] = {}
        self.assert_pending()

    def test_silent_drop_or_replace(self):
        for terms in ([], [dict(id="K1", term="gold bridge")]):
            with self.assertRaises(ValueError):
                check(**{**self.data, "terms": terms})

    def test_description_excludes_other_fields(self):
        for field in ("标题", "五点1"):
            self.data["plan"]["fields"] = [field]
            with self.assertRaises(ValueError):
                check(**{**self.data, "fields": {field: "gold frame"}})

    def test_reviewed_does_not_mean_covered(self):
        self.review.update(status="未覆盖", reason="终稿未提镜框色")
        result = check(**self.data)
        self.assertTrue(result["evidence_complete"])
        self.assertEqual(result["front_rate"], 0)

    def test_incomplete_conditions_and_generic_reasons(self):
        self.review["reason"] = "意思相同。"
        self.assert_pending()
        self.review["reason"] = "已说明金色的部位"
        self.data["plan"]["conditions"]["K1"]["镜片颜色"] = "A-片色01"
        self.review["revision"] = check(**self.data)["revision"]
        self.assert_pending()

    def test_only_backend_is_not_front_coverage(self):
        self.data.update(fields={}, backend={"搜索词": "gold frame"})
        self.data["plan"].update(fields=[], backend=["搜索词"], scope="后台")
        self.review.update(status="仅后台", evidence={"搜索词": "gold frame"},
                           revision=check(**self.data)["revision"])
        self.review["proofs"]["镜框颜色"].update(field="搜索词", quote="gold frame")
        result = check(**self.data)
        self.assertEqual(result["counts"]["仅后台"], 1)
        self.assertEqual(result["front_rate"], 0)

    def test_actual_bridge_quote_cannot_borrow_lens_fact(self):
        data = self.data
        data["terms"][0]["term"] = "gold lenses"
        data["plan"].update(terms={"K1": "gold lenses"},
                            conditions={"K1": {"镜片颜色": "A-片色01"}})
        data["fields"] = {"长描述第1段": "Gold bridge with gray lenses."}
        self.review.update(revision=check(**data)["revision"],
                           evidence={"长描述第1段": "Gold bridge"},
                           reason="金色用在鼻梁",
                           proofs={"镜片颜色": {"field": "长描述第1段", "quote": "Gold bridge",
                                            "fact": "A-鼻梁01", "why": "鼻梁为金色"}})
        self.assert_pending()

    def test_negation_not_rescued_by_another_field(self):
        self.data.update(fields={"标题": "Non-polarized sunglasses", "五点1": "TAC lenses"})
        plan = self.data["plan"]
        plan.update(scope="页面", fields=list(self.data["fields"]),
                    conditions={"K1": {"偏光": "A-偏光"}})
        for term in ("polarized", "polarized sunglasses"):
            self.data["terms"][0]["term"] = plan["terms"]["K1"] = term
            self.review.update(revision=check(**self.data)["revision"],
                               evidence={"标题": "polarized", "五点1": "TAC lenses"},
                               reason="镜片有偏光字样",
                               proofs={"偏光": dict(field="标题", quote="polarized",
                                                  fact="A-偏光", why="镜片功能")})
            self.assert_pending()
        self.data["fields"]["标题"] = "Polarized sunglasses"
        self.review["evidence"]["标题"] = self.review["proofs"]["偏光"]["quote"] = "Polarized"
        self.review["revision"] = check(**self.data)["revision"]
        self.assertEqual(check(**self.data)["front_rate"], 1)

    def test_part_color_needs_product_fact_and_supporting_phrase(self):
        field = "长描述第1段"
        self.data["terms"][0]["term"] = "gold lenses"
        plan = self.data["plan"]
        plan.update(terms={"K1": "gold lenses"}, conditions={"K1": {"镜片颜色": "F1"}})
        for fact, text, expected in [
            (None, "Gold lenses", False),
            ({"part": "镜片", "color": "gold"}, "Gold bridge", False),
            ({"part": "镜片", "color": "gold"}, "Gold bridge with gray lenses.", False),
            ({"part": "镜片", "color": "gray"}, "Gold lenses", False),
            ({"part": "镜片", "color": "gray"}, "Gray lenses", False),
            ({"part": "鼻梁", "color": "gold"}, "Gold lenses", False),
            ({"part": "镜片", "color": "gold"}, "The lenses are gold.", True),
            ({"part": "镜片", "color": "gold"}, "Gold lenses with a gray bridge", True),
        ]:
            with self.subTest(fact=fact, text=text):
                plan["facts"] = {"F1": fact} if fact else {}
                self.data["fields"][field] = text
                self.review.update(revision=check(**self.data)["revision"],
                                   evidence={field: text}, reason="核对了商品颜色",
                                   proofs={"镜片颜色": dict(field=field, quote=text,
                                                           fact="F1", why="实拍确认颜色")})
                result = check(**self.data)
                self.assertEqual(result["evidence_complete"], expected)
                self.assertEqual(result["front_rate"], int(expected))

    def test_scope_aliases_and_misplaced_fields(self):
        for scope, field in [("仅长描述", "标题"), (" 长描述 ", "五点1"),
                             ("长描述", "长描述标题"), ("后台", "搜索词"),
                             ("仅后台", "标题"), ("整页", "后台搜索词"),
                             ("未知范围", "标题")]:
            with self.subTest(scope=scope, field=field), self.assertRaises(ValueError):
                self.data["plan"].update(scope=scope, fields=[field])
                check(**{**self.data, "fields": {field: "gold frame"}})

    def test_valid_description_alias_and_fact_revision(self):
        plan = self.data["plan"]
        plan["scope"] = "仅长描述"
        self.review.update(revision=check(**self.data)["revision"])
        self.assertTrue(check(**self.data)["evidence_complete"])
        plan["facts"]["A-框色01"]["color"] = "gray"
        self.assert_pending()
