"""Day 10, observability: every run traced, with tools, decisions, latency and cost.

Contract: agents/clienteling/observability.py names the fields every trace carries and computes the cost of
a request from token counts and prices read from settings.
Enforced once day 10 is Fatto in doc/blueprint.md.
"""
import unittest

from days import day, exists, imports
from helpers import read_text

FIELDS = ("signal", "tool_calls", "policy_checks", "human_decision", "latency_ms", "cost_usd")
LIVE_CHECKS = (
    "every run of the agent has a trace in MLflow, with the tools called and their parameters",
    "cost per request is visible for every run, and the total for one event is reported",
)


@day(10)
class Day10Completeness(unittest.TestCase):
    def test_tracing_is_set_up(self):
        self.assertTrue(exists("agents/clienteling/observability.py"))
        self.assertIn("mlflow", imports("agents", "clienteling", "observability.py"))

    def test_trace_fields(self):
        code = read_text("agents", "clienteling", "observability.py")
        for field in FIELDS:
            self.assertIn(f'"{field}"', code, f"traces record {field}")


@day(10)
class Day10Soundness(unittest.TestCase):
    def test_cost_follows_the_tokens(self):
        import importlib.util
        from helpers import path
        spec = importlib.util.spec_from_file_location("obs", path("agents", "clienteling", "observability.py"))
        try:
            obs = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(obs)
        except ImportError:
            self.skipTest("mlflow is not installed here")
        prices = {"input_per_mtok": 3.0, "output_per_mtok": 15.0}
        self.assertEqual(obs.request_cost(0, 0, prices), 0)
        self.assertAlmostEqual(obs.request_cost(1_000_000, 0, prices), 3.0)
        self.assertAlmostEqual(obs.request_cost(2_000_000, 1_000_000, prices), 21.0)

    def test_prices_are_settings(self):
        code = read_text("agents", "clienteling", "observability.py")
        self.assertNotRegex(code, r"(?m)^\s*\w*PRICE\w*\s*=\s*\d", "prices come from settings, not the code")


if __name__ == "__main__":
    unittest.main()
