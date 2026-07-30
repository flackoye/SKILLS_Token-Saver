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
        for name in (
            "reading-protocol.md",
            "four-layer-architecture.md",
            "naming-and-comments.md",
            "document-pagination.md",
        ):
            self.assertIn(name, text)
            self.assertTrue((SKILL_ROOT / "references" / name).is_file())

    def test_packaging_uses_explicit_token_saver_invocation(self) -> None:
        skill = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
        metadata = (SKILL_ROOT / "agents" / "openai.yaml").read_text(encoding="utf-8")
        self.assertIn("name: token-saver", skill)
        self.assertIn('display_name: "Token Saver"', metadata)
        self.assertIn("$token-saver", metadata)
        self.assertIn("allow_implicit_invocation: false", metadata)


if __name__ == "__main__":
    unittest.main()
