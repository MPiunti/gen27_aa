"""Day 4, Events artifact: special events, capacity, and the signal of RSVPs below the threshold.

Contract: artifacts/events/ with server.py (tools list_events, get_event, check_capacity), rules.py, SKILL.md;
the threshold and the horizon of the signal are read from policies/events.yml, not written in the code.
Enforced once day 4 is Fatto in doc/blueprint.md.
"""
import unittest

from days import ArtifactChecks, day, exists, load_rules
from helpers import read_text

LIVE_CHECKS = (
    "the signal fires on the test event below its threshold, and not on a full one",
    "check_capacity returns the free places of an event as capacity minus confirmed RSVPs",
)


@day(4)
class Day4Artifact(ArtifactChecks, unittest.TestCase):
    NAME, TOOLS, READ_ONLY = "events", ("list_events", "get_event", "check_capacity"), True


@day(4)
class Day4Soundness(unittest.TestCase):
    def test_signal_threshold_is_a_policy(self):
        self.assertTrue(exists("policies/events.yml"))
        policy = read_text("policies", "events.yml")
        for key in ("rsvp_threshold_pct", "horizon_days"):
            self.assertIn(key, policy)

    def test_signal_fires_only_below_threshold_within_the_horizon(self):
        rules = load_rules("events")
        cases = (  # capacity, rsvp, threshold %, days to event, horizon days -> signal
            (50, 20, 60, 5, 7, True),   # 40% booked, 5 days before
            (50, 40, 60, 5, 7, False),  # 80% booked
            (50, 20, 60, 20, 7, False),  # too early to worry
            (50, 20, 60, -1, 7, False),  # already happened
            (0, 0, 60, 3, 7, False),    # no capacity, nothing to fill
        )
        for capacity, rsvp, pct, days, horizon, expected in cases:
            self.assertEqual(rules.below_threshold(capacity, rsvp, pct, days, horizon), expected,
                             (capacity, rsvp, pct, days, horizon))


if __name__ == "__main__":
    unittest.main()
