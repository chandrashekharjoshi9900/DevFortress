import tempfile
import unittest
from pathlib import Path

from scripts.validate_skills import validate_all_skills, validate_skill_dir


class SkillValidationTests(unittest.TestCase):
    def test_repo_skills_are_all_valid(self) -> None:
        skills_root = Path(__file__).resolve().parents[1] / ".agents" / "skills"
        count, errors = validate_all_skills(skills_root)
        self.assertEqual(count, 12)
        self.assertEqual(errors, [])

    def test_rejects_missing_required_section(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill_dir = Path(tmp) / "broken-skill"
            skill_dir.mkdir()
            (skill_dir / "SKILL.md").write_text(
                "---\nname: broken-skill\ndescription: A valid length description for testing.\n---\n\n# Broken\n",
                encoding="utf-8",
            )
            errors = validate_skill_dir(skill_dir)
            self.assertTrue(any("missing required section" in err for err in errors))

    def test_rejects_mismatched_name(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill_dir = Path(tmp) / "dir-name"
            skill_dir.mkdir()
            (skill_dir / "SKILL.md").write_text(
                "---\nname: other-name\ndescription: A valid length description for testing.\n---\n\n# Mismatch\n",
                encoding="utf-8",
            )
            errors = validate_skill_dir(skill_dir)
            self.assertTrue(any("does not match directory name" in err for err in errors))


if __name__ == "__main__":
    unittest.main()
