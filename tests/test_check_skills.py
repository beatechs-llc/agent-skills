import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from check_skills import check  # noqa: E402

GOOD = """---
name: demo
description: "Does a thing. Use when someone asks for it. Do not use for other things."
---

# Demo
"""


class CheckTest(unittest.TestCase):
    def problems(self, text, name="SKILL.md", empty=None):
        with tempfile.TemporaryDirectory() as root:
            folder = Path(root) / "demo"
            folder.mkdir()
            (folder / name).write_text(text, encoding="utf-8")
            if empty:
                (folder / empty).touch()
            return " | ".join(check(folder))

    def test_a_good_skill_passes(self):
        self.assertEqual(self.problems(GOOD), "")

    def test_each_mistake_is_named(self):
        for text, expected in [
            (GOOD.replace("name: demo", "name: Demo"), "lowercase"),
            (GOOD.replace("name: demo", "name: other"), "differs from the folder"),
            (GOOD.replace("Use when", "For when"), '"use when"'),
            (GOOD.replace("Do not use for", "Not for"), '"do not use"'),
            (GOOD.replace("# Demo", ""), "no instructions"),
            (GOOD.replace("---", "\\---"), "escaped"),
            (GOOD.replace('"', "").replace("Does a thing.", "Does: a thing."), "valid YAML"),
        ]:
            with self.subTest(expected):
                self.assertIn(expected, self.problems(text))

    def test_the_file_name_must_match_exactly(self):
        self.assertIn("missing", self.problems(GOOD, name="skill.md"))

    def test_empty_files_are_reported(self):
        self.assertIn("run.py is empty", self.problems(GOOD, empty="run.py"))

    def test_the_skills_in_this_repository_pass(self):
        for folder in (ROOT / "skills").iterdir():
            with self.subTest(folder.name):
                self.assertEqual(check(folder), [])


if __name__ == "__main__":
    unittest.main()
