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
                   *NEW.glob("references/*.md"),
                   ROOT / "skills/amazon-competitor-targeting/SKILL.md",
                   *(LISTING / "references" / f"{n}.md" for n in
                     ("coverage", "description", "intake-and-materials", "stages"))]
        for caller in callers:
            for link in re.findall(r'\]\(([^)]+)\)', caller.read_text(encoding="utf8")):
                path, _, fragment = link.partition("#")
                if "://" in path or (path and not path.endswith((".md", ".py"))):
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
