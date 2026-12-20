"""Day 0, new repo: gen27_aa is a working copy of nov26_stream that never touches nov26 in Databricks.

Evaluation (doc/blueprint.md, "Valutazione per giornata"). Enforced once day 0 is Fatto in the plan.
"""
import re
import unittest

from days import PLAN_DAYS, STATUSES, day, exists, plan_status
from helpers import read_text

BUNDLES = ("databricks.yml", "apps/people_stream/databricks.yml", "apps/sales_dashboard/databricks.yml",
           "agents/kpi_genie/databricks.yml")
LIVE_CHECKS = (
    "bundle validate --strict passes for the four bundles, from the gen27_aa Git folder",
    "bundle deploy of gen27_people_counter_bundle lands in .bundle/gen27_people_counter_bundle and reports "
    "0 changed, 0 deleted: no nov26 resource is touched",
)


@day(0)
class Day0Completeness(unittest.TestCase):
    def test_repo_entry_points_and_guide(self):
        for f in ("CLAUDE.md", "agents.md", "readme.md", "doc/blueprint.md", "doc/decisions.md",
                  "tests/test_namespace_isolation.py", *BUNDLES):
            self.assertTrue(exists(f), f"{f} is missing")

    def test_every_day_of_the_plan_has_its_evaluation(self):
        status = plan_status()
        self.assertEqual(sorted(status), list(PLAN_DAYS), "the plan has days 0 to 12")
        guide = read_text("doc", "blueprint.md").replace("\\_", "_")
        evaluation = guide.split("## Valutazione per giornata", 1)[1].split("\n## ", 1)[0]
        for d in PLAN_DAYS:
            self.assertTrue(exists(f"tests/test_day_{d}.py"), f"day {d} has no tests/test_day_{d}.py")
            self.assertIn(f"test_day_{d}.py", evaluation, f"the blueprint's evaluation section misses day {d}")

    def test_decision_d14_records_the_namespace(self):
        self.assertIn("## D14. gen27_aa in its own namespace, beside nov26_stream", read_text("doc", "decisions.md"))


@day(0)
class Day0Soundness(unittest.TestCase):
    def test_plan_statuses_are_known(self):
        for d, s in plan_status().items():
            self.assertIn(s, STATUSES, f"day {d}: status {s!r}")

    def test_a_day_is_done_only_after_the_ones_before(self):
        status = plan_status()
        for d in PLAN_DAYS[1:]:
            if status[d] == "Fatto":
                self.assertEqual(status[d - 1], "Fatto", f"day {d} is Fatto before day {d - 1}")

    def test_bundles_are_in_the_gen27_namespace(self):
        for bundle in BUNDLES:
            self.assertRegex(read_text(bundle), r'(?m)^  name: "gen27_[a-z_]+_bundle"$', bundle)

    def test_the_guide_mapping_is_what_the_code_uses(self):
        """Every gen27 name in the blueprint's namespace table appears in the bundles, jobs or Genie definition."""
        guide = read_text("doc", "blueprint.md").replace("\\_", "_")
        table = guide.split("Namespace Databricks", 1)[1].split("\n## ", 1)[0]
        code = "".join(read_text(f) for f in (*BUNDLES, "resources/modeling.peoplecounter.job.yml",
                                               "resources/modeling.metrics.job.yml",
                                               "resources/modeling.peoplecounter.pipeline.yml",
                                               "agents/kpi_genie/resources/kpi_genie.job.yml",
                                               "agents/kpi_genie/src/kpi_genie.json"))
        names = set()
        for row in table.splitlines():
            cells = row.strip().strip("|").split("|")
            if len(cells) == 3:
                # A name with a placeholder (<target>, <utente>) is checked by its fixed prefix.
                names |= {n.split("<", 1)[0] for n in re.findall(r"`([^`]+)`", cells[2]) if "gen27" in n or "g27" in n}
        self.assertGreaterEqual(len(names), 10, f"the namespace table lists too few names: {sorted(names)}")
        for name in sorted(names):
            self.assertIn(name, code, f"{name} is in the blueprint but not in the code")

    def test_agents_keep_the_working_rules(self):
        claude = read_text("CLAUDE.md")
        self.assertIn("**Mandatory: never commit or push.**", claude)
        self.assertIn("gen27 namespace", claude)
        self.assertIn("doc/blueprint.md", claude)
        self.assertIn("[`doc/blueprint.md`](doc/blueprint.md)", read_text("agents.md"))


if __name__ == "__main__":
    unittest.main()
