"""End-to-end Round 0 fixture; runs only its inspected arithmetic program."""

import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
TARGETS = HERE.parents[1] / "targets.json"
FIXTURE = HERE / "fixtures"


class RoundFixture(unittest.TestCase):
    def setUp(self):
        self.scratch = tempfile.TemporaryDirectory()
        self.addCleanup(self.scratch.cleanup)
        self.round = Path(self.scratch.name) / "R00"
        self.slot = self.round / "S1-A-D-CRIT"
        shutil.copytree(FIXTURE, self.slot)
        self.review = json.loads((FIXTURE / "review.json").read_text())

    def cli(self, *args, expected=0):
        result = subprocess.run(
            [sys.executable, "-I", str(HERE / "round_tools.py"), *map(str, args)],
            capture_output=True, text=True, timeout=55,
        )
        self.assertEqual(expected, result.returncode, result.stdout + result.stderr)
        return result

    def integrate(self, expected=0):
        review_path = Path(self.scratch.name) / "review.json"
        review_path.write_text(json.dumps(self.review))
        self.cli("slot", self.slot, FIXTURE / "metadata.json", TARGETS, review_path,
                 expected=expected)
        card = json.loads((self.slot / "card.json").read_text())
        events = [json.loads(line) for line in (self.slot / "replay.log").read_text().splitlines()]
        return card, events

    def test_replay_and_seal(self):
        card, events = self.integrate()
        self.assertEqual("SELF_CHECK", card["verification"], events)
        self.assertEqual("REPRODUCED", events[0]["event"])
        self.assertEqual("10\n", events[0]["stdout"])
        self.cli("seal", self.round)
        self.cli("verify-seal", self.round)
        subprocess.run(["sha256sum", "--strict", "-c", "SHA256SUMS"],
                       cwd=self.round, check=True, capture_output=True)
        (self.slot / "new.txt").touch()
        self.cli("verify-seal", self.round, expected=2)

    def test_unregistered_and_off_assignment(self):
        path = self.slot / "card.md"
        path.write_text(path.read_text().replace("D-CRIT", "UNREGISTERED"))
        self.review["replays"] = [None]
        card, events = self.integrate(expected=1)
        self.assertEqual("UNREGISTERED", card["target_id"])
        self.assertEqual("DRIFT", card["ledger"]["status"])
        self.assertEqual(["DRIFT", "BLOCKED"], [event["event"] for event in events])
        self.assertEqual(2, len(events[0]["reasons"]))
        self.assertEqual("NONE", card["verification"])

    def test_independent_checker(self):
        checker = "code/independent.py"
        approval = self.review["replays"][0]
        approval.update(mode="INDEPENDENT_REPLAY", checker_command="python3 -I " + checker,
                        files={checker: hashlib.sha256((self.slot / checker).read_bytes()).hexdigest()})
        card, events = self.integrate()
        self.assertEqual("INDEPENDENT_REPLAY", card["verification"], events)
        self.assertEqual(approval["checker_command"], events[0]["executed"])

    def test_changed_input(self):
        (self.slot / "code/check.py").write_text("raise RuntimeError('unreviewed')\n")
        card, events = self.integrate(expected=1)
        self.assertEqual("NONE", card["verification"])
        self.assertEqual("BLOCKED", events[0]["event"])
        self.assertIn("reviewed hash changed", events[0]["reason"])

    def test_numerical_mismatch(self):
        self.review["replays"][0]["stdout"] = "11\n"
        card, events = self.integrate(expected=1)
        self.assertEqual("NONE", card["verification"])
        self.assertEqual("FAILED", events[0]["event"])

    def test_off_topic_review_for_registered_target(self):
        self.review["drift_reason"] = "Fixture reviewer marked content off-task."
        self.review["replays"] = [None]
        card, events = self.integrate(expected=1)
        self.assertEqual("DRIFT", card["ledger"]["status"])
        self.assertEqual("D-CRIT", card["target_id"])
        self.assertEqual("DRIFT", events[0]["event"])

    def test_wrong_review_command(self):
        self.review["replays"][0]["command"] = "python3 -I code/other.py"
        card, events = self.integrate(expected=1)
        self.assertEqual("NONE", card["verification"])
        self.assertEqual("BLOCKED", events[0]["event"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
