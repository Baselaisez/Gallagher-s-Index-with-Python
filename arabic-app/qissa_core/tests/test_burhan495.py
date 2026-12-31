"""v495-MOT: ``Burhan495`` (the proofs of certainty) and ``Nahw495`` (the causes the older rules left open) say what the page says."""

import json
import re
import unittest
from pathlib import Path

from qissa_core.core_grammar.nahw import burhan495 as B
from qissa_core.core_grammar.nahw import itar495 as I
from qissa_core.core_grammar.nahw import qadim495 as Q
from qissa_core.core_grammar.nahw.nahw374 import Sentence, Word
from qissa_core.core_grammar.nahw.rul376 import asbab495

HERE = Path(__file__).resolve().parent
SOURCES = HERE.parents[1] / "research/sources"
BOOKS = {"ajurrumiyya": "al-ajurrumiyya-src.txt", "mufassal": "al-mufassal-zamakhshari-src.txt", "kafiya": "al-kafiya-matn-shamela-src.txt",
         "shudhur": "sharh-shudhur-al-dhahab-src.txt", "fawaid": "fawaid-diyaiyya-jami-src.txt"}


def plain(x: str) -> str:
    x = re.sub(r"\([٠-٩0-9]+\)", "", re.sub("[\u0610-\u061a\u064b-\u0652\u0670\u0640]", "", x))
    return " ".join(re.sub("[^ء-ي ]", " ", x).split())


class Burhan495Test(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = json.loads((HERE / "fixtures/burhan495_page.json").read_text(encoding="utf-8"))
        cls.causes = [c() for c in asbab495.OWN]

    @staticmethod
    def low(x):
        return Sentence([Word.of(r) for r in x["rows"]])

    @staticmethod
    def high(x):
        """The words as the proofs see them: their finished lines."""
        rows = [dict(r) for r in x["rows"]]
        for i, d in x["L"]:
            for f, v in d.items():
                if v is None:
                    rows[i].pop(f, None)
                else:
                    rows[i][f] = v
        return Sentence([Word.of(r) for r in rows])

    def say(self, s, i):
        for q in self.causes:
            a = q.read(s, i) if q.may(s) else None
            if a:
                return {"rule": q.id, **a}
        return None

    def by(self, kind, name):
        """The recorded sentence of an object; one sentence may serve several."""
        ex = {"ex": dict((k, e) for k, e in self.d["order"]["causes"]), "proof": {p[0]: p[6][0] for p in self.d["order"]["proofs"]},
              "hold": {k: e[0] for k, e in self.d["order"]["holds"].items()}, "frame": {k: e[0] for k, e in self.d["order"]["clause"] + self.d["order"]["phrase"]},
              "qadim": {k: e[0] for k, e in self.d["order"]["qadim"]}}[kind][name]
        return next(x for x in self.d["out"] if x["x"] == ex and x["id"] != "bare")

    def test_the_registry(self):
        e = B.Burhan495()
        self.assertEqual([[q.id, q.office, q.tier, q.bare, q.needs, list(q.silent), list(q.ex)] for q in e.rules], self.d["order"]["proofs"])
        self.assertEqual([[q.id, q.ex] for q in self.causes], self.d["order"]["causes"])
        self.assertEqual({k: list(h.ex) for k, h in B.HOLD.items()}, self.d["order"]["holds"])
        self.assertEqual(list(e.BRAKES), self.d["order"]["brakes"])
        self.assertEqual([[[q.id, list(q.ex)] for q in L] for L in (I.CLAUSE, I.PHRASE)], [self.d["order"]["clause"], self.d["order"]["phrase"]])
        self.assertEqual([q.id for q in [*I.CLAUSE, *I.PHRASE] if not q.on], self.d["order"]["shut"])
        self.assertEqual([[q.id, list(q.ex)] for q in Q.RULES], self.d["order"]["qadim"])
        self.assertEqual({q.id: [q.cite, q.src] for q in [*e.rules, *self.causes]}, self.d["cite"])
        self.assertEqual(B.NEED, self.d["need"])
        self.assertEqual(self.d["err"], "")

    def test_the_causes_word_by_word(self):
        bad = []
        for x in self.d["out"]:
            s = self.low(x)
            got = [[i, a] for i in range(len(s)) for a in [self.say(s, i)] if a]
            if got != x["at"]:
                bad.append((x["id"], x["x"][:120], got, x["at"]))
        self.assertEqual(bad[:3], [], len(bad))

    def test_the_proofs_word_by_word(self):
        bad, n, e = [], 0, B.Burhan495()
        for x in self.d["out"]:
            s = self.high(x)
            told = {i: rest for i, *rest in x["proof"]}
            if [i for i in range(len(s)) if e.letter(s, i)] != x["letters"]:
                bad.append((x["id"], "letters", x["letters"], x["x"][:120]))
            for i in range(len(s)):
                if not s[i].noun:
                    continue
                role, proof, rule, cases = told.get(i, [None, None, None, None])
                a = e.of(s, i, role) if role else None
                got = [e.decide(s, i), a[0].id if a else None, B.cases(s[i])]
                n += 1
                if got != [proof, rule, cases]:
                    bad.append((x["id"], s[i].w, got, [proof, rule, cases], x["x"][:120]))
        self.assertEqual(bad[:3], [], len(bad))
        self.assertGreater(n, 2000)

    def test_the_frames_word_by_word(self):
        bad, n = [], 0
        for x in self.d["out"]:
            got = {str(i): [list(z) for z in v] for i, v in I.read(self.high(x)).items()}
            n += len(got)
            if got != x["frames"]:
                bad.append((x["id"], x["x"][:120], got, x["frames"]))
        self.assertEqual(bad[:3], [], len(bad))
        self.assertGreater(n, 500)

    def test_each_frame_has_its_switch(self):
        for q in [*I.CLAUSE, *I.PHRASE]:
            s, (_, i, office) = self.high(self.by("frame", q.id)), q.ex
            if not q.on:                                                        # silenced: it says nothing, though its plan still finds its own word
                self.assertNotIn(q.id, [f for v in I.read(s).values() for _, _, f in v])
                self.assertIn(office, [w[1] for k in range(len(s)) for x in [q.at(s, k)] if x for w in x[1] if w[0] == i])
                continue
            self.assertIn((office, q.id), [(o, f) for o, _, f in I.read(s).get(i, [])], q.id)
            self.assertNotIn(q.id, [f for v in I.read(s, (q.id,)).values() for _, _, f in v], q.id)

    def test_the_older_gauge_word_by_word(self):
        bad = []
        for x in self.d["out"]:
            s = self.high(x)
            got = [[i, q.id, Q.tier(s, i, k, "certain")] for i, k in enumerate(x["kinds"]) for q in [Q.of(s, i, k)] if q]
            if got != x["qadim"]:
                bad.append((x["id"], x["x"][:120], got, x["qadim"]))
        self.assertEqual(bad[:3], [], len(bad))

    def test_each_rule_of_the_older_gauge_has_its_switch(self):
        for q in Q.RULES:
            s, (_, i, kind) = self.high(self.by("qadim", q.id)), q.ex
            self.assertEqual(Q.of(s, i, kind).id, q.id)
            self.assertIn(Q.tier(s, i, kind, "certain"), ("likely", "open"))
            self.assertEqual(Q.tier(s, i, kind, "open"), "open")                # it only lowers
            self.assertEqual(Q.tier(s, i, kind, "certain", (q.id,)), "certain", q.id)

    def test_a_word_is_asked_with_its_vowels(self):
        w = lambda x, b: Word.of({"w": x, "b": b, "noun": True, "v": "nasb"})
        for x, b, ok in (("قِدْرَ", "قدر", True), ("قَدْرَ", "قدر", False), ("عِقْدًا", "عقدا", True), ("عَقْدًا", "عقدا", False), ("طَبَقًا", "طبقا", True), ("طِبْقَ", "طبق", False), ("حَيَّةً", "حيه", False), ("الشَّمْسَ", "الشمس", True), ("كِتابَ", "كتاب", True)):
            r = w(x, b)
            if b.startswith("ال"):
                r = Word.of({"w": x, "b": b, "noun": True, "v": "nasb", "al": True})
            self.assertEqual(I.SHAY.has(r), ok, x)

    def test_no_frame_no_certainty(self):
        """A proof that holds is «likely» where no frame accounts for the clause."""
        e = B.Burhan495()
        s = self.high(self.by("proof", "maful"))
        i = e["maful"].ex[1]
        self.assertEqual(e.tier(s, i, "maful", "open"), "certain")
        e.shut = [q.id for q in I.CLAUSE]
        self.assertEqual(e.tier(s, i, "maful", "open"), "likely")

    def test_each_cause_has_its_switch(self):
        for q in self.causes:
            x = self.by("ex", q.id)
            s = self.low(x)
            says = lambda: any((self.say(s, i) or {}).get("rule") == q.id for i in range(len(s)))
            self.assertTrue(says(), q.id)
            q.on = False
            try:
                self.assertFalse(says(), q.id)
            finally:
                q.on = True

    def test_each_proof_has_its_switch(self):
        e = B.Burhan495()
        for q in e.rules:
            s, i = self.high(self.by("proof", q.id)), q.ex[1]
            self.assertEqual((e.decide(s, i) or {}).get("rule"), q.id)
            self.assertEqual(e.tier(s, i, q.office, "open"), q.tier)
            self.assertEqual(e.tier(s, i, q.office, "open", bare=True), "likely" if q.bare else "open")   # a bare word is never certain
            q.on = False
            try:
                self.assertNotEqual((e.decide(s, i) or {}).get("rule"), q.id)
                self.assertEqual(e.tier(s, i, q.office, "open"), "open")
            finally:
                q.on = True

    def test_the_letter_of_a_proved_noun(self):
        e = B.Burhan495()
        s = self.high(self.by("proof", "jarr"))
        self.assertEqual(e.tier(s, 2, "", "likely"), "certain")
        self.assertEqual(e.tier(s, 2, "", "likely", bare=True), "likely")
        e["jarr"].on = False
        self.assertEqual(e.tier(s, 2, "", "likely"), "likely")
        self.assertFalse(B.Burhan495().letter(self.high(self.by("hold", "minZaid")), 2))

    def test_each_hold_silences_a_proof(self):
        e = B.Burhan495()
        for h, (ex, i) in ((k, v.ex) for k, v in B.HOLD.items()):
            s = self.high(self.by("hold", h))
            users = [q for q in e.rules if h in q.silent]
            self.assertTrue(users, h)
            self.assertFalse(any(q.read(s, i) for q in users), h)
            self.assertTrue(any(q.read(s, i, (h,)) for q in users), h + " holds nothing back in " + ex)

    def test_what_is_offered(self):
        w = Word.of({"w": "رَجُلٌ", "b": "رجل", "noun": True, "v": "raf"})
        self.assertFalse(B.offered(w, "verb"))
        self.assertFalse(B.offered(w, "maful"))
        self.assertTrue(B.offered(w, "khabar"))
        self.assertTrue(B.offered(Word.of({"w": "رجل", "b": "رجل", "noun": True}), "maful"))

    def test_the_lines_stand_in_their_books(self):
        text = {k: (SOURCES / f).read_text(encoding="utf-8").split("\n") for k, f in BOOKS.items()}
        for rid, (cite, src) in self.d["cite"].items():
            book, n = src.split(":")
            self.assertIn(plain(cite), plain(" ".join(text[book][int(n) - 1:int(n) + 1])), rid)


if __name__ == "__main__":
    unittest.main()
