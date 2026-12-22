import re
import unittest

from commitizen.config import BaseConfig

from cz_conventional_commits_ronmckay import RonMcKayConventionalCommits, parse_subject


class SchemaPatternTest(unittest.TestCase):
    def setUp(self):
        self.pattern = RonMcKayConventionalCommits(BaseConfig()).schema_pattern()

    def test_accepts_either_case(self):
        for message in (
            "docs(claude-code): require Conventional Commits",
            "docs(claude-code): Require Conventional Commits",
            "feat!: drop the old config\n\nBREAKING CHANGE: new format",
            "bump: Version 0.3.3 → 0.4.0",
        ):
            with self.subTest(message=message):
                self.assertIsNotNone(re.match(self.pattern, message))

    def test_rejects_malformed_messages(self):
        for message in (
            "Update README",
            "docs:missing space",
            "docs: ",
            "unknown: add a thing",
            "docs: add a thing\nbody without a blank line",
        ):
            with self.subTest(message=message):
                self.assertIsNone(re.match(self.pattern, message))


class ParseSubjectTest(unittest.TestCase):
    def test_keeps_case_and_strips_period(self):
        self.assertEqual(parse_subject(" add tests."), "add tests")
        self.assertEqual(parse_subject("Add tests"), "Add tests")


if __name__ == "__main__":
    unittest.main()
