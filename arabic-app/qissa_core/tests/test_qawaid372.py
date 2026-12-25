"""The classical statements' rules' twin (v372-QWD): qissa_core/core_grammar/nahw/qawaid372 against the page's Qawaid372.

``fixtures/qawaid372_page.json`` (``node tools/istilah_page372.js``): sentences typed bare — the probes and sixty DEV verses of the classical
Qurʾān corpus — with the analyzer's rows (the fields the rules read), the vowelling engine's out before the rules and after them.
"""
import copy
import json
import os
import unittest

from qissa_core.core_grammar.nahw import qawaid372 as Q

FIXTURE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures", "qawaid372_page.json")


class TwinAgrees(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(FIXTURE, encoding="utf-8") as fh:
            cls.page = json.load(fh)["sentences"]

    def test_every_sentence_alike(self):
        n = 0
        for s in self.page:
            out = Q.apply(s["rows"], copy.deepcopy(s["before"]))
            mine = [dict({"rule": o["rule"], "k": o["k"]}, **({"q372": o["q372"]} if o.get("q372") else {})) for o in out]
            self.assertEqual(mine, s["after"], s["text"])
            n += sum(1 for o in mine if o.get("q372"))
        self.assertGreater(n, 0)

    def test_q2_alike(self):
        n = 0
        for s in self.page:
            self.assertEqual(Q.man_at(s["raw"], s["facts"]), s["q3"], s["text"])
            if s["q3"]:   # the page read the sentence again: the rows it gave carry the mark where the twin says
                self.assertEqual([i for i, x in enumerate(s["reread"]) if x == "Q2"], s["q3"], s["text"])
            n += len(s["q3"])
        self.assertGreater(n, 0)

    def test_the_rules_by_name(self):
        by = {s["text"]: s for s in self.page}
        self.assertEqual(by["ومن يغفر الذنوب إلا الله"]["after"][0].get("q372"), "Q1")
        self.assertEqual(by["من جاء بالحسنة فله عشر أمثالها"]["q3"], [0])                 # مَنْ, not مِنْ: a jarr letter never enters a verb
        self.assertEqual(by["فمن حج البيت أو اعتمر"]["q3"], [])                           # حَجّ is a noun too: مِنْ + the noun stands
        self.assertEqual(by["خرج من بيته"]["q3"], [])
        self.assertFalse(any(o.get("q372") for o in by["يسجد له من في السماوات"]["after"]))   # after its verb: the fāʿil, not this rule
        self.assertFalse(any(o.get("q372") for o in by["زيد قائم"]["after"]))

if __name__ == "__main__":
    unittest.main()
