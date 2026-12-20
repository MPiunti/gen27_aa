"""Day 3, Client artifact: VIC profiles and candidates, read from the client metric view, with masked identity.

Contract: artifacts/client/ with server.py (tools get_vic_profile, find_vic_candidates), rules.py, SKILL.md.
A VIC is a client in segment VIC1 or VICSTAR of gen27_aa_metric.client_metrics, found at every request.
Enforced once day 3 is Fatto in doc/blueprint.md.
"""
import unittest

from days import ArtifactChecks, day, load_rules
from helpers import read_text

LIVE_CHECKS = (
    "find_vic_candidates returns only VIC1 or VICSTAR clients of the current simulation, each with its consent",
    "no tool response holds a client_id in clear (CL-<country>-<number>)",
)


@day(3)
class Day3Artifact(ArtifactChecks, unittest.TestCase):
    NAME, TOOLS, READ_ONLY = "client", ("get_vic_profile", "find_vic_candidates"), True


@day(3)
class Day3Soundness(unittest.TestCase):
    def test_vics_are_the_top_segments_of_the_metric_view(self):
        rules = load_rules("client")
        self.assertEqual(tuple(rules.VIC_SEGMENTS), ("VIC1", "VICSTAR"))
        server = read_text("artifacts", "client", "server.py")
        self.assertIn("gen27_aa_metric.client_metrics", server)
        self.assertNotRegex(server, r"(?i)\bvic_list\b|\bFROM\s+\S*vic\w*", "never a stored VIC list")

    def test_client_identity_is_masked(self):
        rules = load_rules("client")
        a, b = rules.mask_client_id("CL-IT-0000001"), rules.mask_client_id("CL-IT-0000002")
        self.assertEqual(a, rules.mask_client_id("CL-IT-0000001"), "the same client gets the same reference")
        self.assertNotEqual(a, b)
        for masked in (a, b):
            self.assertNotRegex(masked, r"CL-[A-Z]{2}-\d+", "no client_id in clear")
        self.assertIn("mask_client_id(", read_text("artifacts", "client", "server.py"), "every response is masked")

    def test_only_consenting_clients_are_candidates(self):
        self.assertRegex(read_text("artifacts", "client", "server.py"), r"gen27_aa_warehouse\.client_consent")


if __name__ == "__main__":
    unittest.main()
