"""Day 1, synthetic data: consents, special events and invitations; the VICs come from the metric view, never a list.

Contract: three tables in gen27_aa_warehouse, created and loaded by numbered scripts in src/sql/ (run by hand,
in order, like the others): client_consent (per client), special_event (per store), invitation (client x event).
Consents have no update process: every client has tracking and marketing consent set to true.
A VIC is a client whose Client Segment in gen27_aa_metric.client_metrics is VIC1 or VICSTAR.
Enforced once day 1 is Fatto in doc/blueprint.md.
"""
import re
import unittest

from days import day, sql_scripts

SCHEMA = "workspace.gen27_aa_warehouse"
TABLES = {"client_consent": ("client_id", "tracking_consent", "marketing_consent"),
          "special_event": ("event_id", "store_id", "capacity", "event_date"),
          "invitation": ("invitation_id", "event_id", "client_id", "status")}
LIVE_CHECKS = (
    "the validation script returns at least one VIC (VIC1 or VICSTAR) for the current simulation",
    "client_consent has one row per dim_client row, all with tracking_consent and marketing_consent true",
    "every special_event points to an existing physical store",
    "at least one special_event is below its RSVP threshold a few days before its date (the day 4 signal)",
)


def _create(table):
    """The CREATE TABLE statement of a table, from any script in src/."""
    for text in sql_scripts().values():
        m = re.search(rf"(?is)CREATE TABLE IF NOT EXISTS {re.escape(SCHEMA)}\.{table}\b(.*?)\)\s*USING DELTA", text)
        if m:
            return m.group(1)
    return None


@day(1)
class Day1Completeness(unittest.TestCase):
    def test_the_three_tables_are_created_with_their_keys(self):
        for table, columns in TABLES.items():
            body = _create(table)
            self.assertIsNotNone(body, f"no script creates {SCHEMA}.{table}")
            for column in columns:
                self.assertRegex(body, rf"(?m)^\s*{column}\s", f"{table}.{column}")
            self.assertIn("PRIMARY KEY", body.upper(), f"{table} declares its primary key")

    def test_the_tables_are_loaded_idempotently(self):
        scripts = "\n".join(sql_scripts().values())
        for table in TABLES:
            self.assertRegex(scripts, rf"(?i)MERGE INTO {re.escape(SCHEMA)}\.{table}\b", f"{table} is loaded by MERGE")

    def test_a_validation_script_reads_the_vics_from_the_metric_view(self):
        hits = [p for p, t in sql_scripts().items() if "validate" in p and "gen27_aa_metric.client_metrics" in t
                and "VIC1" in t and "VICSTAR" in t]
        self.assertTrue(hits, "a src/sql/*validate*.sql script finds the VICs in client_metrics")


@day(1)
class Day1Soundness(unittest.TestCase):
    def test_no_vic_table_or_list(self):
        for p, text in sql_scripts().items():
            self.assertIsNone(re.search(r"(?i)CREATE (OR REPLACE )?(TABLE|VIEW)[^(]*\bvic\w*", text),
                              f"{p}: VICs are a segment of client_metrics, not a table")

    def test_vics_are_the_top_segments_through_the_measure_layer(self):
        for p, text in sql_scripts().items():
            if "validate" in p and "VICSTAR" in text:
                self.assertRegex(text, r"(?is)`?Client Segment`?\s+IN\s*\(\s*'VIC1'\s*,\s*'VICSTAR'\s*\)", p)
                self.assertIn("MEASURE(", text.upper(), f"{p}: KPIs come through MEASURE()")

    def test_every_client_consents_and_nothing_updates_consents(self):
        """No consent process: every client is loaded with both consents true, and no script changes them."""
        scripts = sql_scripts()
        load = [t for t in scripts.values() if re.search(rf"(?i)MERGE INTO {re.escape(SCHEMA)}\.client_consent\b", t)]
        self.assertTrue(load)
        for text in load:
            self.assertRegex(text, rf"(?i)FROM {re.escape(SCHEMA)}\.dim_client\b", "one consent row per client")
            for column in ("tracking_consent", "marketing_consent"):
                self.assertRegex(text, rf"(?i)\bTRUE\s+AS\s+{column}\b", f"{column} is true for every client")
            self.assertNotRegex(text, r"(?i)\bFALSE\b", "no client is loaded without consent")
        for p, text in scripts.items():
            self.assertNotRegex(text, rf"(?i)UPDATE {re.escape(SCHEMA)}\.client_consent\b", f"{p}: consents are never updated")
        for column in ("tracking_consent", "marketing_consent"):
            self.assertRegex(_create("client_consent"), rf"(?im)^\s*{column}\s+BOOLEAN\s+NOT NULL", column)

    def test_keys_point_to_the_dimensions(self):
        for table, ref in (("client_consent", "dim_client"), ("invitation", "dim_client"),
                           ("special_event", "dim_store")):
            self.assertRegex(_create(table), rf"(?i)REFERENCES {re.escape(SCHEMA)}\.{ref}\b", f"{table} -> {ref}")
        self.assertRegex(_create("invitation"), rf"(?i)REFERENCES {re.escape(SCHEMA)}\.special_event\b")

    def test_synthetic_only(self):
        for p, text in sql_scripts().items():
            self.assertIsNone(re.search(r"[\w.+-]+@[\w-]+\.(com|it|fr|net|org)\b", text), f"{p}: no real e-mail addresses")


if __name__ == "__main__":
    unittest.main()
