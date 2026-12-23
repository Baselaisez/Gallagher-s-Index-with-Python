"""Nahw374 and Kalima374 (v374-QWD): the page's record word for word, each rule's line in its book, each switch, and the books' own examples."""

import json
import re
import unittest
from pathlib import Path

from qissa_core.core_grammar.nahw.kalima374 import Kalima, Kalima374
from qissa_core.core_grammar.nahw.nahw374 import Nahw374, Sentence, Word

HERE = Path(__file__).parent
SRC = HERE.parents[1] / "research/sources"
BOOKS = {"mughni": "mughni-al-labib-src.txt", "ibn_aqil": "sharh-ibn-aqil-src.txt", "shudhur": "sharh-shudhur-al-dhahab-src.txt", "fawaid": "fawaid-diyaiyya-jami-src.txt", "kafiya": "al-kafiya-matn-shamela-src.txt",
         "radi_shafiya": "sharh-al-shafiya-radi-src.txt"}

#: the book's sentence → the offices the book gives, by the place of the word
BOOK = {
    "السَّمْنُ مَنَوَانِ بِدِرْهَمٍ": {0: "mub1", 1: "mub2", 2: "khabar2J"},
    "بحسبك درهم": {0: "mubZaid", 1: "khabar"},
    "ضَرْبِي الْعَبْدَ مُسِيئًا": {0: "mubHal", 1: "mafulMasdar", 2: "halSadda"},
    "نطقي الله حسبي": {0: "mub1ayn", 1: "mub2", 2: "khabar2"},
    "فَرْدًا أَذْهَبُ": {0: "halFront"},
    "كم عبدا ملكت": {0: "kamMaful"},
    "خاف ربه عمر": {1: "mafulFirstOff", 2: "failLateOff"},
    "خَافَ رَبَّهُ عُمَرُ": {0: "verbFail", 2: "failLate"},
    "أَقَائِمٌ أَبَوَاهُ زَيْدٌ": {0: "khabarFront", 1: "failWasf", 2: "mubLate"},
    "ليس قائم الزيدان": {2: "failSadda"},
    "زيدا ضربت غلامه": {0: "ishtighal"},
    "فَأَيَّ آيَاتِ اللهِ تُنْكِرُونَ": {0: "mafulFront"},
    "من أبوك": {0: "manMub", 1: "khabar"},
    "قفزان برا": {1: "tamyiz"},
    "كَمْ ضَرْبَةً ضَرَبْتَ": {0: "kamMutlaq"},
    "كم يوما سرت": {0: "kamZarf"},
    "ضرب زيدا غلامه": {1: "maful", 2: "failOrBadal"},
    "صمت دهرا": {1: "zarf"},
    "أفطرت اليوم": {1: "zarf"},
    "قام إلا زيدا القوم": {2: "mustathna", 3: "fail"},
    "ما جاءني من أحد إلا زيد": {2: "minZaida", 3: "failMin", 5: "badalIlla"},
    "فيها قائما رجل": {1: "halNakira", 2: "mubLateJ"},
    "ما هذا بشرا": {0: "maHijaz", 1: "ismMaMahall", 2: "khabarMa"},
    "ما زيد قائما": {0: "maHijaz", 1: "ismMa", 2: "khabarMa"},
    "جاء الزيدان أنفسهما": {2: "tawkid"},
    "أكلت الرغيف ثلثه": {1: "maful", 2: "badal"},
    "يا عبد الله": {1: "munadaMudaf", 2: "mudafIlayh"},
    "يا زيد الكريم": {2: "naatMunada"},
    "أنت أفضل الناس رجلا": {1: "khabarMudaf", 2: "mudafIlayh", 3: "tamyizAfal"},
    "لا رجل ظريف": {2: "naatOrMudaf"},
    "مررت برجل تميمي": {2: "naatOrMudaf"},
    "كل رجل وضيعته": {0: "mubMaiyya", 2: "atfMaiyya"},
    "طاب زيد نفسا": {2: "tamyizNisba"},
    "ضرب زيدا عمرو": {1: "maful", 2: "failLate"},
    "زيدا مررت به": {0: "ishtighal"},
    "امكث هنا أزمنا": {1: "huna"},
}


def plain(s):
    s = re.sub("[\u0610-\u061a\u064b-\u0652\u0670\u0640]", "", s)
    s = re.sub(r"\([٠-٩0-9]+\)", "", s)
    return re.sub(r"\s+", " ", re.sub("[^ء-ي ]", " ", s)).strip()


class Nahw374Test(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = json.loads((HERE / "fixtures/nahw374_page.json").read_text(encoding="utf-8"))

    def test_as_the_page(self):
        e, k, n, m = Nahw374(), Kalima374(), 0, 0
        for s in self.d["out"]:
            self.assertEqual(e.read([Word.of(w) for w in s["rows"]]), s["at"], s["id"])
            n += len(s["at"])
            for f, a in s["words"]:
                self.assertEqual(k.decide(Kalima.of(f)), a, f)
                m += a is not None
        self.assertEqual(n, sum(self.d["hits"].values()))
        self.assertEqual(m, sum(self.d["words"].values()))
        self.assertEqual(self.d["err"], "")

    def test_a_rule_left_out_would_have_said_nothing(self):
        """(v377-QWD) `word` is a necessary condition: no rule kept from a sentence by it speaks of any of its words."""
        e, out, tried = Nahw374(), 0, 0
        for d in self.d["out"]:
            s = Sentence([Word.of(w) for w in d["rows"]])
            here = e.active(s)
            tried += len(here)
            for q in e.rules:
                if q not in here:
                    out += 1
                    self.assertEqual([q.read(s, i) for i in range(len(s)) if q.read(s, i)], [], q.id)
        self.assertGreater(out, tried // 2)

    def test_the_lines(self):
        cites = {q.id: [q.cite, q.src] for q in Nahw374().rules}
        self.assertEqual(self.d["cite"], cites)
        for rid, (cite, src) in cites.items():
            book, line = src.split(":")
            text = (SRC / BOOKS[book]).read_text(encoding="utf-8").split("\n")
            self.assertIn(plain(cite), plain(text[int(line) - 1]), rid)

    def test_the_word_rules_lines(self):
        words = {"kull": "وكلهم آتيه", "niswa": "نون تسمى نون الوقاية", "jaani": "نون تسمى نون الوقاية", "wiqaya": "نون تسمى نون الوقاية", "fala": "فعلان فعلى", "kam": "كم عبدا ملكت", "alam": "زيدا ضربت غلامه",
                 "adad": "عندي عشرون درهما", "abawa": "وابواه فاعل", "sitta": "جاء أبو زيد", "tanwin": "رأيت زيدا", "rawi": "اتصل مفعوله وهو غير متصل به", "wahda": "واجتهد وحدك",
                 "hal": "فردا أذهب", "fard": "فردا أذهب", "bihasb": "بحسبك درهم", "man": "من أبوك"}
        rules = {q.id: q.src for q in Kalima374().rules}
        self.assertEqual(self.d["src"], rules)
        self.assertEqual(set(words), set(rules))
        for rid, src in rules.items():
            book, line = src.split(":")
            text = (SRC / BOOKS[book]).read_text(encoding="utf-8").split("\n")
            self.assertIn(plain(words[rid]), plain(text[int(line) - 1]), rid)

    def test_a_guessed_ending_is_no_evidence(self):
        e = Nahw374()
        n = 0
        for s in self.d["out"]:
            for i, a in s["at"]:
                if a["rule"] == "maful-sarih":
                    n += 1
                    got = [x["rule"] for j, x in e.read([Word.of({**w, "guess": True}) for w in s["rows"]]) if j == i]
                    self.assertNotIn("maful-sarih", got)
        self.assertGreater(n, 0)

    def test_the_books_examples(self):
        e = Nahw374()
        by = {" ".join(w["w"] for w in s["rows"]): s for s in self.d["out"] if s["id"] == "probe"}
        for text, want in BOOK.items():
            got = {i: a["k"] for i, a in e.read([Word.of(w) for w in by[text]["rows"]])}
            self.assertEqual({i: got.get(i) for i in want}, want, text)

    def test_the_khabar_before_kana(self):
        """«قَائِمًا كَانَ زَيْدٌ» (Iẓhār l. 33) is kāna's khabar put first, no ḥāl of it."""
        s = next(s for s in self.d["out"] if s["id"] == "probe" and " ".join(w["w"] for w in s["rows"]) == "قَائِمًا كَانَ زَيْدٌ")
        self.assertEqual(Nahw374().read([Word.of(w) for w in s["rows"]]), [])

    def test_each_switch(self):
        """A rule that is off says nothing, and no other rule is changed by it on the words it did not speak of."""
        spoke = {a["rule"] for s in self.d["out"] for _, a in s["at"]}
        self.assertEqual(spoke, {q.id for q in Nahw374().rules})
        for rid in spoke:
            e = Nahw374()
            e[rid].on = False
            for s in self.d["out"]:
                if any(a["rule"] == rid for _, a in s["at"]):
                    got = {i: a for i, a in e.read([Word.of(w) for w in s["rows"]])}
                    self.assertNotIn(rid, {a["rule"] for a in got.values()})
                    for i, a in s["at"]:
                        if a["rule"] != rid:
                            self.assertEqual(got.get(i), a)

    def test_each_word_switch(self):
        for s in self.d["out"]:
            for f, a in s["words"]:
                if a:
                    k = Kalima374()
                    k[a["rule"]].on = False
                    self.assertNotEqual((k.decide(Kalima.of(f)) or {}).get("rule"), a["rule"])


if __name__ == "__main__":
    unittest.main()
