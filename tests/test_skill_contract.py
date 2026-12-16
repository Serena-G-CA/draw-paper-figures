import tempfile
import unittest
from pathlib import Path

from paperfig.skill_contract import check_skill_contract


ROOT = Path(__file__).resolve().parents[1]


class SkillContractTests(unittest.TestCase):
    def test_repository_skill_passes_contract(self):
        report = check_skill_contract(ROOT / "SKILL.md", ROOT)
        self.assertEqual(report["status"], "pass", report["errors"])
        self.assertGreater(report["checked_links"], 5)

    def test_broken_local_link_is_reported(self):
        source = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        source = source.replace("(docs/compiler.md)", "(docs/missing-guide.md)", 1)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "SKILL.md"
            path.write_text(source, encoding="utf-8")
            report = check_skill_contract(path, ROOT)
        self.assertTrue(any("broken local link" in error for error in report["errors"]))

    def test_duplicate_prose_is_reported(self):
        source = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        paragraph = ("A figure is a scientific argument, not a decorative catalog, "
                     "and every visual choice must preserve its evidence and meaning.")
        source = source.replace("# PaperFig\n", "# PaperFig\n\n" + paragraph + "\n", 1)
        source += "\n\n" + paragraph + "\n"
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "SKILL.md"
            path.write_text(source, encoding="utf-8")
            report = check_skill_contract(path, ROOT)
        self.assertTrue(any("duplicate prose paragraph" in error for error in report["errors"]))


if __name__ == "__main__":
    unittest.main()
