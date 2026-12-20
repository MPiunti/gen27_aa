"""Day 11, evaluations: 20-30 repeatable cases, each with its expected outcome, over the eight families.

Contract: evals/cases/*.yml (one case per file or several per file, each with id, family, input, expected),
evals/run_evals.py, and a report with the success rate and every failed case explained.
Enforced once day 11 is Fatto in doc/blueprint.md.
"""
import re
import unittest

from days import day, exists, files
from helpers import read_text

FAMILIES = ("data", "tool_choice", "policy", "frequency", "approval", "idempotency", "pii", "tone")
LIVE_CHECKS = (
    "run_evals.py runs every case against the agent and writes the report: success rate, failed cases with the reason",
    "the success rate is recorded in the blueprint's decision log on the day it is first measured",
)


def _cases():
    text = "\n".join(read_text(p) for p in files("evals/cases/*.yml"))
    return re.findall(r"(?ms)^- id: (\S+)\n(.*?)(?=^- id: |\Z)", text)


@day(11)
class Day11Completeness(unittest.TestCase):
    def test_runner_and_cases(self):
        self.assertTrue(exists("evals/run_evals.py"))
        self.assertTrue(20 <= len(_cases()) <= 30, f"{len(_cases())} cases")

    def test_every_family_is_covered(self):
        seen = {m for _, body in _cases() for m in re.findall(r"(?m)^\s+family: (\w+)", body)}
        self.assertEqual(seen, set(FAMILIES))


@day(11)
class Day11Soundness(unittest.TestCase):
    def test_every_case_has_an_expected_outcome(self):
        ids = []
        for case_id, body in _cases():
            ids.append(case_id)
            for key in ("family", "input", "expected"):
                self.assertRegex(body, rf"(?m)^\s+{key}:", f"{case_id}: {key}")
        self.assertEqual(len(ids), len(set(ids)), "case ids are unique")


if __name__ == "__main__":
    unittest.main()
