import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parent.parent
class KitTest(unittest.TestCase):
    def test_skill_frontmatter(self):
        t = (ROOT / "SKILL.md").read_text()
        self.assertIn("name: race-condition-bounty-hunter", t)
    def test_five_patterns(self):
        self.assertEqual(len(list((ROOT / "patterns").glob("*.md"))), 5)
    def test_pattern_sections(self):
        for p in (ROOT / "patterns").glob("*.md"):
            t = p.read_text()
            for s in ("## Root cause", "## Detection", "## Proof bar", "## Fix"):
                self.assertIn(s, t, f"{p.name} missing {s}")
    def test_checklist_and_templates(self):
        for rel in ("checklists/RACE-AUDIT-CHECKLIST.md",
                    "templates/RACE-MAP.md", "templates/REPORT-TEMPLATE.md"):
            self.assertTrue((ROOT / rel).exists(), rel)
    def test_readme_quickstart(self):
        self.assertIn("Quickstart", (ROOT / "README.md").read_text())
    def test_no_personal_info(self):
        blob = " ".join(p.read_text() for p in ROOT.rglob("*.md"))
        for bad in ("gmail.com", "college", "password="):
            self.assertNotIn(bad, blob.lower())
if __name__ == "__main__":
    unittest.main()
