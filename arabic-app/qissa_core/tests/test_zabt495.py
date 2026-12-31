"""(v495-MIM) The rules of a written ending answer as the page does, and what the cheap question skips would never have been blamed."""
import json
import unittest
from collections import Counter
from pathlib import Path

from qissa_core import zabt495 as Z

FIX = json.loads((Path(__file__).parent / "fixtures/zabt495.json").read_text(encoding="utf-8"))
ALL = [dict(zip(FIX["fields"], c)) for c in FIX["cases"]]


class Zabt495(unittest.TestCase):
    def test_same_verdict_as_the_page(self):
        self.assertGreaterEqual(len(ALL), 350)
        for c in ALL:
            self.assertEqual(Z.judge(c), (c["id"], c["v"], bool(c["lowers"])), c)
            self.assertEqual(int(Z.could(c)), c["could"], c)

    def test_every_rule_and_verdict_is_in_the_record(self):
        n = Counter(c["id"] for c in ALL)
        self.assertEqual(set(n), {q.id for q in Z.QAWAID})
        self.assertEqual({c["v"] for c in ALL}, {"right", "open", "blame", "leave"})
        self.assertGreaterEqual(sum(c["v"] == "blame" for c in ALL), 50)

    def test_what_is_skipped_is_never_blamed(self):
        skipped = [c for c in ALL if not Z.could(c)]
        self.assertGreater(len(skipped), 100)
        self.assertEqual([c for c in skipped if c["v"] == "blame"], [])

    def test_each_rule_matters(self):
        """a rule switched off changes a verdict of the record. The two second locks (khabar-inna, fatha-for-jarr) do so only where Slip494.may would speak, which it does not today"""
        for q in Z.QAWAID:
            q.on = False
            try:
                mine = [c for c in ALL if c["id"] == q.id]
                loud = [{**c, "raf": "x", "nasb": "x", "jarr": "x"} for c in mine] if q.id in ("khabar-inna", "fatha-for-jarr") else mine
                self.assertTrue(any(Z.judge(c)[1] != c["v"] or Z.judge(c)[2] != bool(c["lowers"]) for c in loud), q.id)
            finally:
                q.on = True


if __name__ == "__main__":
    unittest.main()
