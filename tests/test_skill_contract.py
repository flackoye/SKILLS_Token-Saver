import unittest
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]


class SkillContractTests(unittest.TestCase):
    def test_skill_is_concise_and_complete(self) -> None:
        text = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertLessEqual(len(text.splitlines()), 200)
        self.assertNotIn("TODO", text)
        self.assertIn("description: Use when", text)

    def test_core_references_are_routed_from_skill(self) -> None:
        text = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
        # Only reading-protocol.md is in the active exploration path.
        self.assertIn("reading-protocol.md", text)
        self.assertTrue((SKILL_ROOT / "references" / "reading-protocol.md").is_file())
        # Archived references still exist on disk but are not routed from SKILL.md.
        for name in (
            "four-layer-architecture.md",
            "naming-and-comments.md",
            "document-pagination.md",
        ):
            self.assertTrue((SKILL_ROOT / "archived" / name).is_file())
            self.assertNotIn(name, text)

    def test_packaging_uses_explicit_token_saver_invocation(self) -> None:
        skill = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
        metadata = (SKILL_ROOT / "agents" / "openai.yaml").read_text(encoding="utf-8")
        self.assertIn("name: token-saver", skill)
        self.assertIn('display_name: "Token Saver"', metadata)
        self.assertIn("$token-saver", metadata)
        self.assertIn("allow_implicit_invocation: false", metadata)

    def test_readme_explains_installation_and_invocation_concisely(self) -> None:
        readme_path = SKILL_ROOT / "README.md"
        self.assertTrue(readme_path.is_file())
        text = readme_path.read_text(encoding="utf-8")
        self.assertLessEqual(len(text.splitlines()), 150)
        self.assertIn("$token-saver", text)
        self.assertIn("安装", text)
        self.assertIn("## 为什么", text)
        self.assertIn("git clone", text)
        self.assertIn("evidence.md", text)
        self.assertNotIn("在本仓库根目录打开 PowerShell", text)


if __name__ == "__main__":
    unittest.main()
