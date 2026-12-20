"""Day 2, KPI artifact: a read-only MCP server on the metric views, with its manual.

Contract: artifacts/kpi/ with server.py (tools get_kpi, compare_stores, explain_variance), rules.py and SKILL.md.
Enforced once day 2 is Fatto in doc/blueprint.md.
"""
import unittest

from days import ArtifactChecks, day, load_rules
from helpers import read_text

LIVE_CHECKS = (
    "an MCP client lists the three tools and reads the KPIs of one store",
    "get_kpi for a store and week returns the same value as a direct MEASURE() query on store_metrics",
    "compare_stores on two stores returns both, with the same KPIs",
)


@day(2)
class Day2Artifact(ArtifactChecks, unittest.TestCase):
    NAME, TOOLS, READ_ONLY = "kpi", ("get_kpi", "compare_stores", "explain_variance"), True


@day(2)
class Day2Soundness(unittest.TestCase):
    def test_kpis_come_from_the_metric_views(self):
        server = read_text("artifacts", "kpi", "server.py")
        self.assertIn("gen27_aa_metric.store_metrics", server)
        self.assertIn("MEASURE(", server.upper(), "KPIs come through MEASURE(), never recomputed")

    def test_variance_never_fails_on_zero(self):
        rules = load_rules("kpi")
        self.assertEqual(rules.relative_change(110, 100), 0.1)
        self.assertEqual(rules.relative_change(90, 100), -0.1)
        self.assertIsNone(rules.relative_change(5, 0), "no previous value: no relative change")


if __name__ == "__main__":
    unittest.main()
