"""Day 7, manuals: a complete skill for each of the five artifacts; the agent learns the tools from them.

Contract: artifacts/<name>/SKILL.md with frontmatter (name, description) and the sections When to use, Rules,
Limits, Examples; every tool of the server is in its manual and every tool the manual names exists.
Enforced once day 7 is Fatto in doc/blueprint.md.
"""
import re
import unittest

from days import day, exists, files, functions, skill_sections
from helpers import read_text

ARTIFACTS = ("kpi", "client", "events", "outreach", "governance")
SECTIONS = {"When to use", "Rules", "Limits", "Examples"}
LIVE_CHECKS = (
    "with the manuals loaded and no tool instructions in the prompt, the agent picks the right tool "
    "for each evals case of the tool-choice family",
)


def _tools(name):
    server = read_text("artifacts", name, "server.py")
    return {m for m in re.findall(r"@\w+\.tool[^\n]*\n(?:\s*@[^\n]*\n)*\s*(?:async\s+)?def (\w+)", server)}


@day(7)
class Day7Completeness(unittest.TestCase):
    def test_five_complete_manuals(self):
        for name in ARTIFACTS:
            keys, headings = skill_sections(read_text("artifacts", name, "SKILL.md"))
            self.assertTrue({"name", "description"} <= keys, f"{name}: frontmatter name and description")
            self.assertTrue(SECTIONS <= headings, f"{name}: missing {sorted(SECTIONS - headings)}")


@day(7)
class Day7Soundness(unittest.TestCase):
    def test_manual_and_server_name_the_same_tools(self):
        for name in ARTIFACTS:
            manual, tools = read_text("artifacts", name, "SKILL.md"), _tools(name)
            self.assertTrue(tools, f"{name}: no tools found")
            for tool in tools:
                self.assertIn(f"`{tool}`", manual, f"{name}: {tool} is not in its manual")
            for named in set(re.findall(r"`(\w+)\(?\)?`", manual)) & {t for t in functions(
                    f"artifacts/{name}/server.py")}:
                self.assertIn(named, tools, f"{name}: the manual names {named}, which is not a tool")

    def test_no_tool_instructions_in_the_agent_prompt(self):
        prompts = files("agents/clienteling/**/*prompt*")
        self.assertTrue(prompts or not exists("agents/clienteling"), "the agent's prompt is a file")
        every_tool = set().union(*(_tools(n) for n in ARTIFACTS))
        for p in prompts:
            text = read_text(p)
            for tool in every_tool:
                self.assertNotIn(tool, text, f"{p} names the tool {tool}: the manuals teach the tools")


if __name__ == "__main__":
    unittest.main()
