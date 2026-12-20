"""Day 8, clienteling agent: built with the Claude Agent SDK, connected to the five artifacts only.

Contract: agents/clienteling/ with agent.py, a system prompt file, output_schema.json (candidates with a
one-line reason, a confidence) and the list of MCP servers it uses. The model is a setting, not in the code.
Enforced once day 8 is Fatto in doc/blueprint.md.
"""
import json
import unittest

from days import day, exists, files, imports
from helpers import read_text

ARTIFACTS = ("kpi", "client", "events", "outreach", "governance")
LIVE_CHECKS = (
    "from the events signal to a ranked, motivated list of candidates, end to end, on the current simulation",
    "every candidate in the list passed check_policy; the discarded ones carry their reason",
    "the same run with an OpenAI model behind the same MCP servers produces a valid output (portability, optional)",
)


@day(8)
class Day8Completeness(unittest.TestCase):
    def test_agent_files(self):
        for f in ("agents/clienteling/agent.py", "agents/clienteling/output_schema.json"):
            self.assertTrue(exists(f), f)
        self.assertTrue(files("agents/clienteling/**/*prompt*"), "the system prompt is a file")

    def test_connected_to_the_five_artifacts(self):
        agent = read_text("agents", "clienteling", "agent.py")
        for name in ARTIFACTS:
            self.assertIn(f"artifacts/{name}", agent, f"the agent does not reach the {name} artifact")


@day(8)
class Day8Soundness(unittest.TestCase):
    def test_the_agent_sees_only_mcp_servers(self):
        used = imports("agents", "clienteling", "agent.py")
        for package in ("databricks", "pyspark", "sql_warehouse", "requests"):
            self.assertNotIn(package, used, f"the agent reaches the systems directly through {package}")

    def test_the_model_is_a_setting(self):
        agent = read_text("agents", "clienteling", "agent.py")
        self.assertNotRegex(agent, r"""["'](claude|gpt)-[\w.-]+["']""", "no model id written in the code")

    def test_structured_output_with_reasons_and_confidence(self):
        """JSON the orchestrator reads without interpreting free text: candidates with a reason, a confidence."""
        schema = json.loads(read_text("agents", "clienteling", "output_schema.json"))
        self.assertTrue({"candidates", "confidence"} <= set(schema.get("required", [])), schema.get("required"))
        item = schema["properties"]["candidates"]["items"]
        self.assertIn("reason", item.get("required", []), "every candidate carries its one-line reason")

if __name__ == "__main__":
    unittest.main()
