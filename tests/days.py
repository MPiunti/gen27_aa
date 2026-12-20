"""The day gate of the evaluation tests (tests/test_day_N.py). Standard library only.

Each day of the build plan in doc/blueprint.md has an evaluation file, tests/test_day_N.py, with two kinds of test:
completeness (everything the day must deliver exists) and soundness (what it delivers behaves as specified).
A day's tests are enforced once the plan's Stato column says "Fatto" for that day: closing a day means
setting it to Fatto in the blueprint and seeing its tests pass. Until then they are skipped, with the reason.
The checks that need Databricks are listed in each file's LIVE_CHECKS and in the blueprint; they are run by hand.
"""
import ast
import glob
import os
import re
import unittest

from helpers import ROOT, path, read_text

STATUSES = ("Da fare", "In corso", "Fatto")
PLAN_DAYS = tuple(range(13))
STDLIB_ONLY_FORBIDDEN = ("mcp", "databricks", "anthropic", "openai", "requests", "mlflow", "pyspark")


def _plan_section():
    text = read_text("doc", "blueprint.md").replace("\\_", "_")
    return text.split("## Piano di costruzione", 1)[1].split("\n## ", 1)[0]


def plan_status():
    """{day: status} from the plan table of doc/blueprint.md."""
    status = {}
    for line in _plan_section().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 5 and re.fullmatch(r"\d+", cells[0]):
            status[int(cells[0])] = cells[-1]
    return status


def is_done(day):
    return plan_status().get(day) == "Fatto"


def day(n):
    """Class decorator: run the tests only when day n is Fatto in doc/blueprint.md."""
    return unittest.skipUnless(is_done(n), f"day {n} is not Fatto in doc/blueprint.md: its evaluation is not enforced yet")


def exists(*parts):
    return os.path.exists(path(*parts))


def files(pattern):
    """Repo-relative paths matching a glob pattern, sorted."""
    return sorted(os.path.relpath(f, ROOT) for f in glob.glob(path(pattern), recursive=True))


def functions(*parts):
    """Names of the functions defined anywhere in a Python file."""
    tree = ast.parse(read_text(*parts))
    return {n.name for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}


def imports(*parts):
    """Top-level package names a Python file imports."""
    names = set()
    for node in ast.walk(ast.parse(read_text(*parts))):
        if isinstance(node, ast.Import):
            names |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
            names.add(node.module.split(".")[0])
    return names


def sql_scripts():
    """{path: text} of every SQL file in src/."""
    return {p: read_text(p) for p in files("src/**/*.sql")}


WRITE_SQL = re.compile(r"\b(INSERT INTO|UPDATE \w|DELETE FROM|MERGE INTO|CREATE (OR REPLACE )?(TABLE|VIEW|SCHEMA)|DROP |"
                       r"ALTER |TRUNCATE )")  # SQL statements that write, in upper case as the project writes SQL
SQL_IN_FSTRING = re.compile(r"""(?is)\bf(["']{1,3})[^"']*\b(SELECT|INSERT|UPDATE|DELETE|MERGE)\b""")


def skill_sections(text):
    """Frontmatter keys and level-2 headings of a SKILL.md."""
    front = re.match(r"(?s)^---\n(.*?)\n---\n", text)
    keys = set(re.findall(r"(?m)^([a-z_]+):", front.group(1))) if front else set()
    return keys, set(re.findall(r"(?m)^## (.+?)\s*$", text))


class ArtifactChecks:
    """Checks every artifact shares (days 2-6). Set NAME, TOOLS, READ_ONLY in the subclass.

    An artifact is a folder artifacts/<NAME>/ with server.py (the MCP server: its tools are its functions),
    rules.py (the artifact's logic, standard library only, so it is tested here without MCP or Databricks)
    and SKILL.md (its manual).
    """
    NAME, TOOLS, READ_ONLY = None, (), True

    def _file(self, name):
        return f"artifacts/{self.NAME}/{name}"

    def test_server_rules_and_manual_exist(self):
        for name in ("server.py", "rules.py", "SKILL.md"):
            self.assertTrue(exists(self._file(name)), f"{self._file(name)} is missing")

    def test_server_exposes_the_tools(self):
        defined = functions(self._file("server.py"))
        for tool in self.TOOLS:
            self.assertIn(tool, defined, f"{self.NAME}: tool {tool} is missing")
        self.assertRegex(read_text(self._file("server.py")), r"@\w+\.tool", "tools are registered on the MCP server")

    def test_rules_are_standard_library_only(self):
        used = imports(self._file("rules.py"))
        for package in STDLIB_ONLY_FORBIDDEN:
            self.assertNotIn(package, used, f"{self._file('rules.py')} imports {package}")

    def test_sql_is_parameterized(self):
        for name in ("server.py", "rules.py"):
            self.assertIsNone(SQL_IN_FSTRING.search(read_text(self._file(name))),
                              f"{self._file(name)}: SQL built with an f-string; pass values as parameters")

    def test_only_gen27_schemas(self):
        for name in ("server.py", "rules.py"):
            for schema in re.findall(r"(?i)(?<![{\w.$])workspace\.([a-z0-9_]+)\.", read_text(self._file(name))):
                self.assertTrue(schema.lower().startswith("gen27_aa_"), f"{self._file(name)}: workspace.{schema}")

    def test_read_only_artifacts_never_write(self):
        if not self.READ_ONLY:
            self.skipTest(f"{self.NAME} writes by design")
        for name in ("server.py", "rules.py"):
            found = WRITE_SQL.search(read_text(self._file(name)))
            self.assertIsNone(found, f"{self._file(name)}: a read-only artifact writes ({found and found.group(0)})")


def load_rules(name):
    """artifacts/<name>/rules.py as a module (standard library only)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"{name}_rules", path("artifacts", name, "rules.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
