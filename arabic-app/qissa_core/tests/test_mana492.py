"""(v492-FIL) what a verb means where it stands: the shared fixture, the endings by rule, and the shelf's own share."""
import json
import unittest
from pathlib import Path

from qissa_core import mana492

FIX = Path(__file__).parent / "fixtures/mana492.json"


def cases():
    for c in json.loads(FIX.read_text(encoding="utf-8"))["cases"]:
        toks = [dict(t, surface=t["s"]) for t in c["tokens"]]
        yield c, mana492.of(toks[c["i"]], {"tokens": toks, "translation": c["translation"]}, c["i"], c["entry"], why=True)


class Mana492(unittest.TestCase):
    def test_fixture(self):
        n = 0
        for c, r in cases():
            n += 1
            if "silent" in c:
                self.assertEqual(c["silent"], r.get("silent"), c["at"])
            else:
                self.assertEqual((c["tr"], c["en"], c["kind"]), (r.get("tr"), r.get("en"), r.get("kind")), c["at"])
        self.assertGreater(n, 120)

    def test_turkish_endings(self):
        say = lambda s, k, p=0, neg=False, pas=False: mana492.Tr(s, pas).say(k, p, neg)
        for want, got in [("yardım etti", say("yardım et", "past")), ("yardım ediyor", say("yardım et", "yor")), ("yardım eder", say("yardım et", "aor")), ("yardım etmedi", say("yardım et", "past", 0, True)),
                          ("yardım etmeyecek", say("yardım et", "fut", 0, True)), ("yardım etsin", say("yardım et", "opt")), ("yardım et", say("yardım et", "imp", 6)), ("yardım edildi", say("yardım et", "past", 0, False, True)),
                          ("ettim", say("et", "past", 12)), ("ettin", say("et", "past", 6)), ("ettiler", say("et", "past", 2)), ("gidiyorlardı", say("git", "yordu", 2)), ("diyor", say("de", "yor")), ("yiyecek", say("ye", "fut")),
                          ("bulundu", say("bul", "past", 0, False, True)), ("açılmaz", say("aç", "aor", 0, True, True)), ("gelir", say("gel", "aor")), ("keser", say("kes", "aor")), ("anlıyorum", say("anla", "yor", 12)), ("çalışırlar", say("çalış", "aor", 2)),
                          ("kabul etmedi", say("kabul etme", "past")), ("gelmem", say("gel", "aor", 12, True)), ("gitmeyiz", say("git", "aor", 13, True)), ("okurdu", say("oku", "aordu")), ("yazılacak", say("yaz", "fut", 0, False, True))]:
            self.assertEqual(want, got)

    def test_english_endings(self):
        say = mana492.en_say
        for want, got in [("helped", say("help", "past")), ("I helped", say("help", "past", 12)), ("did not help", say("help", "past", 0, True)), ("will not help", say("help", "fut", 0, True)), ("help!", say("help", "imp", 6)),
                          ("was helped", say("help", "past", 0, False, True)), ("they went out", say("go out", "past", 2)), ("you do not know", say("know", "aor", 6, True)), ("is running", say("run", "yor")), ("exalted himself", say("exalt oneself", "past"))]:
            self.assertEqual(want, got)

    def test_silent_where_nobody_says(self):
        tok = {"s": {"full": "نَصَرَ"}, "surface": {"full": "نَصَرَ"}, "lex": "nasara", "pos": "verb"}
        e = {"lemma": "نَصَرَ", "root": "ن ص ر", "gloss": {"tr": "yardım etmek", "en": "to help"}}
        self.assertIsNone(mana492.of(tok, {"tokens": [tok], "translation": {}}, 0, e))            # no line of iʿrāb: no tense
        tok["irab"] = {"ar": "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ"}
        self.assertEqual("yardım etti", mana492.of(tok, {"tokens": [tok], "translation": {}}, 0, e)["tr"])
        self.assertIsNone(mana492.of(tok, {"tokens": [tok], "translation": {"tr": "Yardım edecek."}}, 0, e))   # the line speaks of another tense
        self.assertIsNone(mana492.of(dict(tok, pos="noun"), {"tokens": [tok], "translation": {}}, 0, e))


if __name__ == "__main__":
    unittest.main()
