"""Check the new-product handoffs in the repository, independent of installed skills."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parent
NEW = ROOT / "skills/amazon-new-product-listing"
LISTING = ROOT / "skills/listing-material-workflow"


class NewProductRoutes(unittest.TestCase):
    def test_cross_skill_targets(self):
        callers = [ROOT / "AGENTS.md", NEW / "SKILL.md", LISTING / "SKILL.md",
                   *NEW.glob("references/*.md"), *NEW.glob("examples/*/README.md"),
                   ROOT / "skills/amazon-competitor-targeting/SKILL.md",
                   *(LISTING / "references" / f"{n}.md" for n in
                     ("coverage", "description", "intake-and-materials", "stages"))]
        for caller in callers:
            for link in re.findall(r'\]\(([^)]+)\)', caller.read_text(encoding="utf8")):
                path, _, fragment = link.partition("#")
                if "://" in path or (path and not path.endswith((".md", ".py", ".xlsx"))):
                    continue
                target = (caller.parent / path).resolve() if path else caller
                with self.subTest(caller=caller.name, link=link):
                    self.assertTrue(target.is_file())
                    if fragment:
                        titles = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf8"), re.M)
                        self.assertIn(fragment, {
                            re.sub(r"[^\w -]", "", t.lower()).replace(" ", "-") for t in titles
                        })

    def test_orchestrator_keeps_sequence_and_shared_owners(self):
        entry = (NEW / "SKILL.md").read_text(encoding="utf8")
        steps = re.split(r"^## 第[一二三四五]步", entry, flags=re.M)
        self.assertEqual(len(steps), 6)
        for step, ref in enumerate(["acceptance.md", "product-and-copy.md", "keyword-to-ads.md",
                                    "references/description.md", "references/coverage.md",
                                    "amazon-ads-word-sea/SKILL.md"]):
            self.assertIn(ref, steps[step])
        self.assertIn("coverage.md#写前定词", steps[2])
        self.assertNotIn("4–5 段", entry)
        self.assertIn("amazon-new-product-listing/references/keyword-to-ads.md",
                      (ROOT / "skills/amazon-competitor-targeting/SKILL.md").read_text(encoding="utf8"))

    def test_new_product_templates_are_separate_from_word_sea(self):
        entry = (NEW / "SKILL.md").read_text(encoding="utf8")
        guide = (NEW / "references/delivery-templates.md").read_text(encoding="utf8")
        self.assertIn("references/delivery-templates.md", entry)
        for path in [NEW / "SKILL.md", *NEW.glob("references/*.md")]:
            body = path.read_text(encoding="utf8")
            for old in ("targeting-workbook.md", "/references/templates.md", "描述素材空模板.xlsx"):
                self.assertNotIn(old, body)
        self.assertIn("examples/87247E_US/README.md", guide)
        doc = (NEW / "assets/新品_长描述与关键词覆盖_模板.md").read_text(encoding="utf8")
        self.assertIn("| 候选原词 | 段落 | 英文片段 | 覆盖方式 | 使用依据或边界 |", doc)
        for heading in ["英文正文", "精准候选与实际表达", "补充核对"]:
            self.assertIn("## " + heading, doc)
        self.assertNotRegex(doc, "87247E|147 mm|152 mm")

    def test_keyword_template_does_not_inherit_example_data(self):
        from xml.etree import ElementTree
        from zipfile import ZipFile
        with ZipFile(NEW / "assets/新品_精准候选与缺失词_模板.xlsx") as file:
            xml = ElementTree.fromstring(file.read("xl/workbook.xml"))
            tabs = [s.get("name") for s in xml.findall(".//{*}sheet")]
            self.assertEqual(tabs[0], "调查说明")
            for name in ["精准候选", "精准候选储备", "场景待核", "缺失词库", "研究种子词",
                         "竞品反查进度", "同比超50%", "其他关键词", "投放安排"]:
                self.assertIn(name, tabs)
            for path in file.namelist():
                if path.endswith(".xml"):
                    self.assertNotRegex(file.read(path).decode("utf8"), "87247E|已安排上传8词|B08G7Y437B")
