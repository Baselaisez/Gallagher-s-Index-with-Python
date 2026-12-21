"""The vowelling decision's twins (v372-ENG): the contract «one sentence, one decision» and kāna's gate.

``fixtures/decide_page.jsonl`` is the page's own record for a few sentences of the shelf (tools/decide_page372.js →
``python3 tools/decide_agree.py DUMP --fixture qissa_core/tests/fixtures/decide_page.jsonl --every 85``): the plain decide's readings and
what the page's ``DabtEngine.decide`` answered call by call, and ``NasikhGate.read`` row by row. The whole shelf is compared by the smoke
check «v372-ENG — the decision's twins agree».
"""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
import decide_agree  # noqa: E402

from qissa_core.core_grammar.nahw.case import Row  # noqa: E402
from qissa_core.core_grammar.nahw.decision import Decision, DecisionKeeper, DecisionRow, ReadingMiss, RecordedReading  # noqa: E402
from qissa_core.core_grammar.nahw.nasikh import NasikhGate  # noqa: E402

FIX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures", "decide_page.jsonl")
LINES = [json.loads(x) for x in open(FIX, encoding="utf8") if x.strip()]
HEAD = next(x for x in LINES if x.get("head"))
GATE = NasikhGate(frozenset(HEAD["KANA"]))


def V(w, **k):
    return dict({"w": w, "kind": "verb", "afterJarr": False, "kindNoun": False}, **k)


def N(w, **k):
    return dict({"w": w, "kind": "noun", "afterJarr": False, "kindNoun": False}, **k)


def P(w, **k):
    return dict({"w": w, "kind": "particle", "afterJarr": False, "kindNoun": False}, **k)


def gate(rows, i):
    g = GATE.read([Row(r) for r in rows], i)
    return (("nasikh" if g.nasikh else "tamm:" + g.by) if g else None)


class TestKeeper(unittest.TestCase):
    """A reading that writes a note into its rows and answers by what it finds there — the page's decide in small."""

    @staticmethod
    def reading(log):
        def read(rows):
            log.append(1)
            seen = sum(1 for r in rows if "note" in r.fields)
            for r in rows:
                r.fields["note"] = "number:1"            # the first reading leaves its notes …
            if seen and "kind" in rows[0].fields and rows[0].fields["kind"] == "string:verb":
                rows[0].fields["kind"] = "string:noun"   # … and the second, reading them, retypes a word
            return json.dumps({"out": [{"k": "raf", "rule": "fail" if seen else "mubtada"} for _ in rows]})
        return read

    def rows(self):
        return [DecisionRow({"w": "string:ملك", "kind": "string:verb"}), DecisionRow({"w": "string:كريم", "kind": "string:noun"})]

    def test_the_answer_is_the_first_reading_and_the_rows_stand_still(self):
        log = []
        k = DecisionKeeper(self.reading(log))
        rows = self.rows()
        a = k.decide(rows)
        self.assertEqual(Decision.parse(a).rule(0), "mubtada")           # the first reading's answer, not the later ones'
        self.assertEqual(len(log), 3)                                    # read, read again (a word retyped), read once more: nothing moves
        self.assertEqual(rows[0].fields["kind"], "string:noun")          # the rows end where the later readings leave them
        self.assertEqual((k.counts.fresh, k.counts.passes, k.counts.unsettled), (1, 3, 0))

    def test_asked_again_and_on_a_copy_it_says_the_same_without_reading(self):
        log = []
        k = DecisionKeeper(self.reading(log))
        rows = self.rows()
        a = k.decide(rows)
        n = len(log)
        self.assertEqual(k.decide(rows), a)
        self.assertEqual(k.decide([r.copy() for r in rows]), a)
        self.assertEqual(len(log), n)
        self.assertEqual(k.counts.kept, 2)

    def test_another_engines_note_makes_it_decide_once_more(self):
        log = []
        k = DecisionKeeper(self.reading(log))
        rows = self.rows()
        a = k.decide(rows)
        rows[1].fields["__next"] = "string:"
        b = k.decide(rows)
        self.assertNotEqual(a, b)                                        # this toy reading answers by its notes: the new answer is the first reading of the rows as they are
        self.assertEqual(k.decide(rows), b)
        self.assertEqual((k.counts.redo, k.counts.kept), (1, 1))
        self.assertEqual(k.counts.foreign, {"__next": 1})

    def test_rows_that_never_stand_still_are_not_kept(self):
        tick = []

        def restless(rows):
            tick.append(1)
            rows[0].fields["n"] = "number:" + str(len(tick))
            return "{}"
        k = DecisionKeeper(restless, max_passes=4)
        rows = self.rows()
        k.decide(rows)
        self.assertEqual((len(tick), k.counts.unsettled), (4, 1))
        k.decide(rows)
        self.assertEqual(k.counts.kept, 0)

    def test_a_state_the_page_never_read_is_an_error(self):
        with self.assertRaises(ReadingMiss):
            DecisionKeeper(RecordedReading([])).decide(self.rows())


class TestAgainstThePage(unittest.TestCase):
    def test_the_recorded_sentences_replay_call_by_call(self):
        ds = [d for d in LINES if d.get("d")]
        self.assertGreaterEqual(len(ds), 8)
        for d in ds:
            ans, final, counts = decide_agree.replay(d)
            self.assertEqual(ans, d["calls"], d["id"])
            self.assertEqual(final, [d["tbl"][k] for k in d["final"]], d["id"])
            self.assertEqual(counts, d["stat"], d["id"])
            self.assertEqual(ans[0], ans[1])
            self.assertEqual(ans[0], ans[2])
            self.assertEqual(ans[3], ans[4])

    def test_one_reading_fewer_does_not_agree(self):
        # the contract is tight: a keeper that reads at most once leaves the rows unsettled and keeps nothing
        d = next(d for d in LINES if d.get("d"))
        tbl = d["tbl"]
        k = DecisionKeeper(RecordedReading([([tbl[x] for x in b], a, [tbl[x] for x in n]) for b, a, n in d["passes"]]), max_passes=1)
        rows = [DecisionRow(tbl[x]) for x in d["rows0"]]
        k.decide(rows)
        k.decide(rows)
        self.assertEqual(k.counts.kept, 0)
        self.assertNotEqual([k.counts.kept, k.counts.fresh, k.counts.redo, k.counts.passes, k.counts.unsettled], d["stat"])

    def test_the_gate_on_the_recorded_rows(self):
        n = 0
        for d in LINES:
            if not d.get("g"):
                continue
            rows = [Row(r) for r in d["rows"]]
            for i, pg in enumerate(d["gate"]):
                mine = GATE.read(rows, i)
                self.assertEqual(mine.as_page() if mine else None, pg, d["id"] + " #" + str(i))
                n += 1 if pg else 0
        self.assertGreaterEqual(n, 10)


class TestNasikhGate(unittest.TestCase):
    def test_deficient_with_its_khabar_in_sight(self):
        self.assertEqual(gate([V("كَانَ", pk="kana"), N("زَيْدٌ"), N("قَائِمًا")], 0), "nasikh")
        self.assertEqual(gate([V("فَكَانَ", pk="kana"), N("الزَّوَاجُ"), N("سَعِيدًا")], 0), "nasikh")
        self.assertEqual(gate([V("صَارَ", pk="kana"), N("الطِّينُ"), N("خَزَفًا")], 0), "nasikh")
        self.assertEqual(gate([N("أَيْنَ"), V("كَانَ", pk="kana"), N("الزَّوَاجُ")], 1), "nasikh")   # a fronted khabar may stand before it

    def test_complete_by_what_stands_after_it(self):
        self.assertEqual(gate([V("فَكَانَ", pk="kana"), N("الزَّوَاجُ")], 0), "tamm:noKhabarAfter")
        self.assertEqual(gate([V("فَكَانَ", pk="kana"), N("زَوَاجُ"), N("النَّبِيِّ")], 0), "tamm:noKhabarAfter")
        self.assertEqual(gate([P("فَلَمَّا"), V("أَصْبَحَ", pk="kana"), V("قَالَ", cell={"tense": "mazi", "form": "قَالَ"}, lemma="قَالَ")], 1), "tamm:lammaJawab")
        self.assertEqual(gate([P("فَلَمَّا"), V("أَصْبَحَ", pk="kana"), N("الرَّجُلُ"), N("مَرِيضًا")], 1), "nasikh")
        self.assertEqual(gate([V("صَارَ", pk="kana"), N("هٰذَا", pk="ishara"), P("إِلَيْكِ")], 0), "tamm:saraIla")
        self.assertEqual(gate([V("صَارَ", pk="kana"), P("إِلَى"), N("مَكَّةَ")], 0), "tamm:saraIla")

    def test_the_older_rules(self):
        self.assertEqual(gate([V("كَانَ", pk="kana")], 0), "tamm:noKhabar")
        self.assertEqual(gate([V("كُنْ", pk="kana"), V("فَيَكُونُ", pk="kana")], 0), "tamm:kunFaYakun")
        self.assertEqual(gate([P("مَا"), V("زَالَ", pk="kana"), N("زَيْدٌ"), N("قَائِمًا")], 1), "nasikh")
        self.assertEqual(gate([V("زَالَ", pk="kana"), N("الشَّمْسُ"), N("x")], 0), "tamm:noNafy")
        self.assertIsNone(gate([V("كَادَ"), N("زَيْدٌ"), V("يَقُومُ")], 0))
        self.assertIsNone(gate([V("كَوَّنَ", lemma="كَانَ", cell={"tense": "mazi", "form": "كَوَّنَ"}), N("x")], 0))

    def test_the_switch(self):
        off = NasikhGate(frozenset(HEAD["KANA"]), tamm=False)
        g = off.read([Row(V("فَكَانَ", pk="kana")), Row(N("الزَّوَاجُ"))], 0)
        self.assertTrue(g.nasikh)


if __name__ == "__main__":
    unittest.main()
