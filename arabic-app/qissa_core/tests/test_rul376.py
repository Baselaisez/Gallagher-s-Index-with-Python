"""The v376-RUL twins against the page's record: every class at its own door, every line in its book, and the switches."""

import json
import re
import unittest
from pathlib import Path
from types import SimpleNamespace

from qissa_core.core_grammar.nahw.nahw374 import Sentence, Word
from qissa_core.core_grammar.nahw.rul376.asl import Asl
from qissa_core.core_grammar.nahw.rul376.dabt import Dabt
from qissa_core.core_grammar.nahw.rul376.harf import Harf
from qissa_core.core_grammar.nahw.rul376.isnad import Isnad
from qissa_core.core_grammar.nahw.rul376.kalima import Kalima376
from qissa_core.core_grammar.nahw.rul376.nahw376 import Nahw376
from qissa_core.core_grammar.nahw.rul376.oracle import Oracle
from qissa_core.core_grammar.nahw.rul376.rasm import Rasm, Shakl

HERE = Path(__file__).parent


def shown(words):
    return [[x.get("out"), x.get("k"), x.get("rule")] for x in words]


class TestRul376(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = json.loads((HERE / "fixtures/rul376_page.json").read_text(encoding="utf-8"))
        cls.q = Oracle(cls.d["oracle"])

    def test_the_record_is_whole(self):
        self.assertEqual(self.d["err"], "")
        for k, floor in {"rasm": 150, "harf": 100, "kalima": 250, "nahw": 150, "word": 120, "asl": 25}.items():
            self.assertGreaterEqual(len(self.d["out"][k]), floor, k)

    def test_rasm_and_harf(self):
        for a, b in self.d["out"]["rasm"]:
            self.assertEqual(Rasm.text(a), b)
        for a, b, c in self.d["out"]["harf"]:
            self.assertEqual(Harf.pre(a, b, self.q), c, a)

    def test_the_three_passes_over_the_vowelled_words(self):
        def words(w, state=None):
            return [dict(x, **(dict(zip(("out", "k", "rule"), s)) if s else {})) for x, s in zip(w["words"], state or [None] * len(w["words"]))]

        for w in self.d["out"]["word"]:
            a, b, c = words(w), words(w, w["isnad"]), words(w, w["dabt"])
            Isnad.apply(a, self.q)
            self.assertEqual(shown(a), w["isnad"], w["text"])
            Dabt.apply(b, w["rows"], self.q, w["text"])
            self.assertEqual(shown(b), w["dabt"], w["text"])
            Shakl.apply(c)
            self.assertEqual(shown(c), w["shakl"], w["text"])

    def test_the_endings_alone(self):
        moved = 0
        for w in self.d["out"]["ends"]:
            a = [dict(x) for x in w["words"]]
            Dabt.endings(a, w["rows"], self.q)
            self.assertEqual(shown(a), w["out"], " ".join(x["w"] for x in w["words"]))
            moved += any([x["out"], x["k"], x["rule"]] != o for x, o in zip(w["words"], w["out"]))
        self.assertGreaterEqual(moved, 8)

    def test_verb_or_noun(self):
        e, said = Kalima376(self.q), set()
        for r in self.d["out"]["kalima"]:
            out = [[x.get("kind"), x.get("cell"), x.get("enc"), x.get("by"), ("naat" if x.get("naat") else "own") if x.get("own") else None] if x.get("w") else None for x in e.run(r["rows"])]
            self.assertEqual(out, r["out"], " ".join(x["w"] for x in r["rows"]))
            said |= {x[3] for x in out if x and x[3]}
        self.assertEqual([q.id for q in e.rules], self.d["on"]["kalima"])
        self.assertEqual({q.id: q.src for q in e.rules}, {k: v for k, v in self.d["src"].items() if k in self.d["on"]["kalima"]})
        self.assertGreaterEqual(len(said), 14, sorted(said))
        self.assertLessEqual({"zarf-jumla", "fail-wazn"}, said)

    def test_the_words_own_last_letters(self):
        moved = 0
        for a in self.d["out"]["asl"]:
            row, k, b, bare, w = a["at"]
            r, was = dict(row), (row["enc"], row["root"], len(row["notes"]))
            own = Asl.at(r, SimpleNamespace(k=k, b=b, bare=bare, w=w), self.q)
            self.assertEqual([own, r.get("enc"), r.get("root"), r.get("lemma"), len(r.get("seg") or []), r["notes"]], a["out"], w)
            moved += was != (r.get("enc"), r.get("root"), len(r["notes"]))
        self.assertGreaterEqual(moved, 8)

    def test_the_offices(self):
        e, hits = Nahw376(), {}
        mine = {q.id for q in Nahw376.OWN}
        for r in self.d["out"]["nahw"]:
            s = Sentence([Word(**w) for w in r["rows"]])
            got = [[i, a] for i in range(len(s)) for a in [e.decide(s, i)] if a]
            self.assertEqual([[i, a["rule"], a["k"], list(a.get("o") or [])] for i, a in got], [[i, a["rule"], a["k"], list(a.get("o") or [])] for i, a in r["at"]], r["id"])
            for _, a in got:
                if a["rule"] in mine:
                    hits[a["rule"]] = hits.get(a["rule"], 0) + 1
        self.assertEqual(hits, self.d["hits"])
        self.assertEqual(set(hits), mine)   # no rule without its example

    def test_the_cited_lines(self):
        cites = {q.id: [q.cite, q.src] for q in Nahw376.OWN}
        self.assertEqual({k: self.d["cite"][k] for k in cites}, cites)
        for rid, (_, src) in cites.items():
            self.assertTrue(re.fullmatch(r"[a-z]+:\d+", src), rid)


if __name__ == "__main__":
    unittest.main()
