"""Day 5, Governance artifact: plain-text policies, check_policy with reasons, and the audit trail.

Contract: artifacts/governance/ with server.py (tools check_policy, log_decision, get_audit_trail), rules.py,
SKILL.md; the policies are versioned files policies/consent.yml, frequency.yml, budget.yml, autonomy.yml.
rules.check_policy(candidate, policies, today) returns (allowed, reasons): every rejection says why.
Enforced once day 5 is Fatto in doc/blueprint.md.
"""
import unittest
from datetime import date

from days import ArtifactChecks, day, exists, load_rules
from helpers import read_text

LIVE_CHECKS = (
    "a candidate without consent is discarded with its reason, and the decision is in the audit trail",
    "get_audit_trail shows who proposed, who approved and which policy was checked, for every action",
)
TODAY = date(2026, 12, 20)


@day(5)
class Day5Artifact(ArtifactChecks, unittest.TestCase):
    NAME, TOOLS, READ_ONLY = "governance", ("check_policy", "log_decision", "get_audit_trail"), False


@day(5)
class Day5Soundness(unittest.TestCase):
    def setUp(self):
        self.rules = load_rules("governance")
        self.policies = self.rules.load_policies("policies")

    def test_policies_are_files(self):
        for name in ("consent", "frequency", "budget", "autonomy"):
            self.assertTrue(exists(f"policies/{name}.yml"), f"policies/{name}.yml")
        server = read_text("artifacts", "governance", "server.py")
        self.assertIn("load_policies(", server, "the server reads the policies; none is written in the code")

    def _candidate(self, **kw):
        return {"client_ref": "c-1", "consent": True, "last_contact": None, "cost_eur": 0, **kw}

    def test_a_good_candidate_passes(self):
        self.assertEqual(self.rules.check_policy(self._candidate(), self.policies, TODAY), (True, []))

    def test_no_consent_is_rejected_with_its_reason(self):
        allowed, reasons = self.rules.check_policy(self._candidate(consent=False), self.policies, TODAY)
        self.assertFalse(allowed)
        self.assertTrue(any("consent" in r.lower() for r in reasons), reasons)

    def test_too_recent_a_contact_is_rejected(self):
        allowed, reasons = self.rules.check_policy(self._candidate(last_contact=date(2026, 12, 15)), self.policies,
                                                   TODAY)
        self.assertFalse(allowed, "contacted 5 days ago")
        self.assertTrue(any("frequency" in r.lower() for r in reasons), reasons)

    def test_every_failed_rule_is_reported(self):
        _, reasons = self.rules.check_policy(self._candidate(consent=False, last_contact=date(2026, 12, 15)),
                                             self.policies, TODAY)
        self.assertGreaterEqual(len(reasons), 2, "all the reasons, not the first one only")

    def test_autonomy_is_set_by_the_organization(self):
        self.assertEqual(self.rules.autonomy_level("send_invitation", self.policies), 2,
                         "inviting a VIC to an event is level 2: prepare, execute after approval")


if __name__ == "__main__":
    unittest.main()
