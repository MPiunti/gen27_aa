"""gen27_aa never touches the nov26_stream install in the same workspace (doc/decisions.md D14).

Every name Databricks sees (schemas, bundles, apps, jobs, pipelines, the Genie agent and its folder) must be in the
gen27 namespace, and none of the nov26_stream names may come back. Standard library only.
"""
import glob
import os
import re
import unittest

from helpers import ROOT, path, read_text

# The names of the nov26_stream install. None of them may appear in what gen27_aa deploys or runs.
NOV26_NAMES = (
    "test02_streaming", "test02_warehouse", "test02_metric",
    "retail_people_counter_bundle", "retail_people_stream_bundle",
    "retail_sales_dashboard_bundle", "retail_kpi_genie_bundle",
    "people-stream-${", "sales-bi-${", "people-stream-michele-piunti", "sales-bi-michele-piunti",
    "retail-simulator", "retail-metric-views", "retail-people-counter-bronze",
    "01f1e20621521f5e8bb8fb0c99384944",  # nov26's Genie agent id
)
# Pages that name nov26_stream on purpose, to explain where gen27_aa comes from.
HISTORY_PAGES = {"readme.md", os.path.join("doc", "decisions.md"), os.path.join("doc", "blueprint.md")}
BUNDLES = ("databricks.yml", "apps/people_stream/databricks.yml", "apps/sales_dashboard/databricks.yml",
           "agents/kpi_genie/databricks.yml")


def _files():
    for f in glob.glob(os.path.join(ROOT, "**", "*"), recursive=True):
        rel = os.path.relpath(f, ROOT)
        if (os.path.isfile(f) and not rel.startswith((".git" + os.sep, ".venv" + os.sep, ".databricks" + os.sep))
                and "__pycache__" not in rel and rel != "uv.lock"
                and rel != os.path.join("tests", "test_namespace_isolation.py")):
            yield rel


def _variable(bundle, name):
    match = re.search(rf"(?m)^  {name}:\n(?:    .*\n)*?    default: (.+)$", read_text(bundle))
    return match.group(1).strip() if match else None


class NamespaceIsolationTests(unittest.TestCase):
    def test_no_nov26_name_anywhere(self):
        for rel in _files():
            if rel in HISTORY_PAGES:
                continue
            try:
                text = read_text(rel)
            except UnicodeDecodeError:
                continue
            for name in NOV26_NAMES:
                self.assertNotIn(name, text, f"{rel} uses the nov26_stream name {name!r}")
            self.assertIsNone(re.search(r"(?<!gen27 )Retail KPI Assistant", text),
                              f"{rel}: the Genie agent must be 'gen27 Retail KPI Assistant'")

    def test_bundle_names(self):
        for bundle in BUNDLES:
            name = re.search(r'(?m)^  name: "([^"]+)"', read_text(bundle)).group(1)
            self.assertRegex(name, r"^gen27_[a-z_]+_bundle$", bundle)

    def test_schemas(self):
        for bundle in BUNDLES:
            self.assertIn(_variable(bundle, "catalog"), (None, "workspace"), bundle)
            for var in ("schema", "warehouse_schema", "metric_schema"):
                value = _variable(bundle, var)
                if value is not None:
                    self.assertRegex(value, r"^gen27_aa_(streaming|warehouse|metric)$", f"{bundle}: {var}")

    def test_every_qualified_table_is_in_a_gen27_schema(self):
        for rel in _files():
            if rel.startswith("doc") or rel in HISTORY_PAGES or not rel.endswith((".sql", ".py", ".yaml", ".yml", ".json", ".ipynb")):
                continue
            for schema in re.findall(r"(?i)(?<![{\w.$])workspace\.([a-z0-9_]+)\.", read_text(rel)):
                self.assertRegex(schema.lower(), r"^gen27_aa_", f"{rel}: workspace.{schema}")

    def test_app_names(self):
        for bundle, prefix in (("apps/people_stream/databricks.yml", "g27-stream-"),
                               ("apps/sales_dashboard/databricks.yml", "g27-bi-")):
            self.assertEqual(_variable(bundle, "app_name"),
                             prefix + "${workspace.current_user.domain_friendly_name}", bundle)
            self.assertLessEqual(len(prefix + "michele-piunti"), 30, "app names have at most 30 characters")

    def test_job_and_pipeline_names(self):
        for rel in glob.glob(path("resources", "*.yml")) + glob.glob(path("agents", "*", "resources", "*.yml")):
            for name in re.findall(r"(?m)^      name: (.+)$", read_text(rel)):
                self.assertTrue(name.startswith("gen27-"), f"{os.path.relpath(rel, ROOT)}: {name}")

    def test_genie_agent(self):
        definition = read_text("agents", "kpi_genie", "src", "kpi_genie.json")
        self.assertIn('"title": "gen27 Retail KPI Assistant"', definition)
        self.assertTrue(_variable("agents/kpi_genie/databricks.yml", "genie_parent_path").endswith("/genie/gen27"))
        self.assertIn("name: gen27 Retail KPI Assistant",
                      read_text("apps", "sales_dashboard", "resources", "sales_dashboard.app.yml"))
        # The id is set after the first deploy of the gen27 agent; NOV26_NAMES keeps nov26's id out.
        self.assertTrue(_variable("apps/sales_dashboard/databricks.yml", "genie_space_id"))


if __name__ == "__main__":
    unittest.main()
