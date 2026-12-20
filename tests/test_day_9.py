"""Day 9, approval app: a queue of proposals that a person approves, edits or rejects; sending follows approval.

Contract: a separate bundle in apps/approval/ (name gen27_approval_bundle, app g27-approval-<user>), on the
Outreach and Governance artifacts' tables only.
Enforced once day 9 is Fatto in doc/blueprint.md.
"""
import re
import unittest

from days import day, exists, files
from helpers import read_text

LIVE_CHECKS = (
    "the complete flow works with one human click: signal, proposal, approval, simulated send, audit",
    "a rejected proposal is never sent; an edited one is sent as edited",
)


@day(9)
class Day9Completeness(unittest.TestCase):
    def test_bundle_and_app(self):
        self.assertTrue(exists("apps/approval/databricks.yml"))
        self.assertTrue(files("apps/approval/app/*.py"), "the app's code")
        self.assertTrue(files("apps/approval/resources/*.yml"), "the app's resource")

    def test_three_decisions(self):
        code = "".join(read_text(p) for p in files("apps/approval/app/*.py")).lower()
        for action in ("approve", "edit", "reject"):
            self.assertIn(action, code, f"the app offers {action}")


@day(9)
class Day9Soundness(unittest.TestCase):
    def test_in_the_gen27_namespace(self):
        bundle = read_text("apps", "approval", "databricks.yml")
        self.assertIn('name: "gen27_approval_bundle"', bundle)
        self.assertIn("default: g27-approval-${workspace.current_user.domain_friendly_name}", bundle)

    def test_least_privilege(self):
        resources = "".join(read_text(p) for p in files("apps/approval/resources/*.yml"))
        for table in re.findall(r"securable_full_name: \$\{var\.catalog\}\.\$\{var\.\w+\}\.(\w+)", resources):
            self.assertIn(table, ("invitation", "decision_log", "special_event"), f"the app needs no access to {table}")

    def test_sending_goes_through_the_outreach_rules(self):
        code = "".join(read_text(p) for p in files("apps/approval/app/*.py"))
        self.assertIn("can_send(", code, "the app sends only what the Outreach rules allow")


if __name__ == "__main__":
    unittest.main()
