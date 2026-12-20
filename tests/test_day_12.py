"""Day 12, demo and story: "How this was built", the architecture picture, a ten-minute script in five moments.

Contract: a "How this was built" section in readme.md and doc/demo.md with the script: five moments whose
minutes add up to 10, from the business problem to the 2009 thread.
Enforced once day 12 is Fatto in doc/blueprint.md.
"""
import re
import unittest

from days import day, exists
from helpers import read_text

LIVE_CHECKS = (
    "the ten-minute demo runs twice in a row without a hitch, on a fresh simulation",
    "the panel's expected questions (doc/blueprint.md) each have a prepared answer in doc/demo.md",
)


@day(12)
class Day12Completeness(unittest.TestCase):
    def test_story_files(self):
        self.assertIn("## How this was built", read_text("readme.md"))
        self.assertTrue(exists("doc/demo.md"))

    def test_expected_questions_are_answered(self):
        demo = read_text("doc", "demo.md").lower()
        for topic in ("mcp", "unauthori", "cost", "production"):
            self.assertIn(topic, demo, f"no prepared answer about {topic}")


@day(12)
class Day12Soundness(unittest.TestCase):
    def test_five_moments_in_ten_minutes(self):
        demo = read_text("doc", "demo.md")
        spans = [(int(a), int(b)) for a, b in re.findall(r"(?m)^\|\s*(\d+)\s*[–-]\s*(\d+)\s*\|", demo)]
        self.assertEqual(len(spans), 5, "five moments")
        self.assertEqual(spans[0][0], 0)
        self.assertEqual(spans[-1][1], 10, "ten minutes")
        for (_, end), (start, _) in zip(spans, spans[1:]):
            self.assertEqual(end, start, "the moments follow one another without gaps")


if __name__ == "__main__":
    unittest.main()
