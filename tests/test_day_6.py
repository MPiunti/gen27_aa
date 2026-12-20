"""Day 6, Outreach artifact: draft, request approval, simulated and idempotent send.

Contract: artifacts/outreach/ with server.py (tools draft_invitation, request_approval, send_invitation),
rules.py, SKILL.md. Sending is simulated: no mail library, no external system. Invitations are in English for
now (rules.INVITATION_LANGUAGE = "en"); the client's own language is a future development.
Enforced once day 6 is Fatto in doc/blueprint.md.
"""
import unittest

from days import ArtifactChecks, day, imports, load_rules

LIVE_CHECKS = (
    "send_invitation without an approved request is refused and logged by Governance",
    "sending the same invitation twice writes it once",
)


@day(6)
class Day6Artifact(ArtifactChecks, unittest.TestCase):
    NAME, TOOLS, READ_ONLY = "outreach", ("draft_invitation", "request_approval", "send_invitation"), False


@day(6)
class Day6Soundness(unittest.TestCase):
    def setUp(self):
        self.rules = load_rules("outreach")

    def test_only_approved_invitations_are_sent(self):
        for status, allowed in (("DRAFT", False), ("PENDING_APPROVAL", False), ("REJECTED", False),
                                ("APPROVED", True)):
            self.assertEqual(self.rules.can_send({"status": status}), allowed, status)

    def test_send_is_idempotent(self):
        key = self.rules.invitation_key("EV-1", "c-1")
        self.assertEqual(key, self.rules.invitation_key("EV-1", "c-1"))
        self.assertNotEqual(key, self.rules.invitation_key("EV-1", "c-2"))
        sent = set()
        invitation = {"event_id": "EV-1", "client_ref": "c-1", "status": "APPROVED"}
        self.assertTrue(self.rules.send(invitation, sent))
        self.assertFalse(self.rules.send(invitation, sent), "a second send of the same invitation is refused")
        self.assertEqual(len(sent), 1)

    def test_invitations_are_in_english(self):
        self.assertEqual(self.rules.INVITATION_LANGUAGE, "en")

    def test_sending_is_simulated(self):
        for name in ("server.py", "rules.py"):
            used = imports("artifacts", "outreach", name)
            for package in ("smtplib", "email", "requests", "twilio", "sendgrid"):
                self.assertNotIn(package, used, f"{name}: sending is simulated")


if __name__ == "__main__":
    unittest.main()
