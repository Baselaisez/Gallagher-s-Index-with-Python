"""DabtEngine.kanaGate327's twin (v373-TWIN): kāna's ism and khabar by the gate — on the page's record and on typed rows.

``fixtures/kana_page.jsonl`` is the page's record (tools/kana_page373.js → tools/kana_agree373.py --fixture): calls of the pass inside the
decision, with the rows, the decision's state (_orig24, _punctAt) and ``out`` before and after. Remake: ``STEP=8 node tools/kana_page373.js F &&
python3 tools/kana_agree373.py F --fixture qissa_core/tests/fixtures/kana_page.jsonl``. The smoke check «v373-TWIN — the decision's passes:
kanaGate327» compares every call.
"""
import json
import os
import unittest

from qissa_core.core_grammar.nahw.diptote_obj import DiptoteObject
from qissa_core.core_grammar.nahw.kana_gate import KanaGate, PassThrew

FIX = os.path.join(os.path.dirname(__file__), "fixtures", "kana_page.jsonl")
G = KanaGate()


def V(w, lemma, **k):
    return dict({"w": w, "kind": "verb", "lemma": lemma, "cell": {"tense": "mazi", "form": w, "i": 0}}, **k)


def N(w, **k):
    return dict({"w": w, "kind": "noun"}, **k)


def po(o):
    return None if o is None else {k: o.get(k) for k in ("rule", "k", "head", "gate327")}


class TestOnThePagesRecord(unittest.TestCase):
    def test_every_call_of_the_record(self):
        n = 0
        with open(FIX, encoding="utf-8") as fh:
            for ln in fh:
                d = json.loads(ln)
                if d.get("pass") == "dip330":
                    continue
                out = [dict(o) if o is not None else None for o in d["before"]]
                try:
                    G.apply(d["rows"], out, d.get("orig"), d.get("punct"))
                    threw = False
                except PassThrew:
                    threw = True
                self.assertEqual([po(o) for o in out], d["after"], [r["w"] for r in d["rows"]])
                self.assertEqual(threw, bool(d.get("threw")))
                n += sum(1 for a, b in zip(d["before"], d["after"]) if a != b)
        self.assertGreater(n, 30)


class TestTheDiptoteObject(unittest.TestCase):
    def test_every_call_of_the_record(self):
        n = 0
        with open(FIX, encoding="utf-8") as fh:
            for ln in fh:
                d = json.loads(ln)
                if d.get("pass") != "dip330":
                    continue
                out = [dict(o) if o is not None else None for o in d["before"]]
                DiptoteObject().apply(d["rows"], out, lambda w, mv=d.get("mv") or {}: mv[w], d.get("orig"), d.get("punct"))
                self.assertEqual([None if o is None else {"rule": o.get("rule"), "k": o.get("k"), "head": o.get("head"),
                                  "dip330": (bool(o["dip330"]) if o.get("dip330") is not None else None)} for o in out], d["after"])
                n += sum(1 for a, b in zip(d["before"], d["after"]) if a != b)
        self.assertGreaterEqual(n, 4)

    def test_the_books_example(self):
        rows = [dict(V("ابْتَلَى", "ابْتَلَى")), N("إِبْرَاهِيمَ"), N("رَبُّهُ", enc="ه")]
        out = [{"rule": "mazi"}, {"rule": "fail", "k": "raf"}, {"rule": "maful", "k": "nasb"}]
        DiptoteObject().apply(rows, out, lambda w: {"sure": True, "barred": True, "mabni": False})
        self.assertEqual([(o["rule"], o["k"]) for o in out[1:]], [("maful", "nasb"), ("fail", "raf")])
        out = [{"rule": "mazi"}, {"rule": "fail", "k": "raf"}, {"rule": "maful", "k": "nasb"}]
        DiptoteObject().apply(rows, out, lambda w: {"sure": False, "barred": True, "mabni": False})   # not surely a diptote: left
        self.assertEqual(out[1]["rule"], "fail")


class TestThePass(unittest.TestCase):
    def test_the_noun_in_raf_is_the_ism_and_the_nasb_its_khabar(self):
        rows = [V("كَانَ", "كَانَ"), N("الْجَوُّ"), N("جَمِيلًا")]
        out = [{"rule": "mazi", "k": "cell"}, {"rule": "fail", "k": "raf"}, {"rule": "hal", "k": "nasb"}]
        G.apply(rows, out)
        self.assertEqual((out[1]["rule"], out[1]["head"]), ("kanaIsm", 0))

    def test_an_ism_written_in_nasb_is_the_khabar(self):
        rows = [V("كَانَ", "كَانَ"), N("سَعِيدًا")]
        out = [{"rule": "mazi"}, {"rule": "kanaIsm", "k": "raf"}]
        G.apply(rows, out)
        self.assertEqual((out[1]["rule"], out[1]["k"], out[1]["gate327"]), ("kanaKhabar", "nasb", "nasbIsm"))

    def test_the_pass_throws_where_the_page_does(self):
        rows = [V("كَانَ", "كَانَ"), N("هٰذَا", pk="ishara")]
        out = [{"rule": "mazi"}]          # no entry for the built noun: the page reads o.k of undefined
        with self.assertRaises(PassThrew):
            G.apply(rows, out)


if __name__ == "__main__":
    unittest.main()
