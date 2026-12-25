"""The verb index's twin (v380-OOP): ``RootFinder.corpusIndex`` / ``fromCorpus`` of prototype/reader.html.

``fixtures/verb_page380.json`` is the page's answer to every 400th question of tools/verb_agree380.py, to the words the page's own comments
argue about, and to the first forty of each rarer road (a cell built by rule, a verse pause, a governed passive, an expected tense, a word whose
pronoun was taken off …), with the hash of ALL its answers. The twin is built here from the shelf as tools/build_prototype.py builds it, in the
order the page's own head line names. Remake (when the stories or the rules change): the three commands at the head of
tools/verb_agree380.py, the last with ``--fixture qissa_core/tests/fixtures/verb_page380.json``; the whole set again without the page:
``python3 tools/verb_agree380.py --hash``. The small shelves below show the rules one by one.
"""
import json
import os
import sys
import unittest

from qissa_core.core_grammar.nahw.istilah import Istilah
from qissa_core.core_grammar.nahw.noun_lexicon import NounLexicon
from qissa_core.core_grammar.nahw.oracle import GivenOracle
from qissa_core.core_grammar.nahw.text import strip_ar
from qissa_core.core_grammar.sarf.corpus_index import (FAULTS_KEPT, NEVER_A_VERB, PASSES, REFUSALS, MostRecitedFirst, ShelfOrder, VerbGateOracle,
                                                       VerbIndex)
from qissa_core.core_grammar.sarf.paradigm import PERSONS, Paradigm
from qissa_core.core_grammar.sarf.written_word import RESPELLINGS, WrittenWord, built_end_clashes, sarf_agrees

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FIX = os.path.join(os.path.dirname(__file__), "fixtures", "verb_page380.json")


def past(he, stem, group=None):
    """A sound māḍī in fourteen persons from «he» and the stem before a consonant."""
    b = he[:-1]
    return [he, he + "ا", group or b + "ُوا", he + "تْ", he + "تَا", stem + "نَ", stem + "تَ", stem + "تُمَا", stem + "تُمْ", stem + "تِ", stem + "تُمَا", stem + "تُنَّ", stem + "تُ", stem + "نَا"]


def present(v):
    """A sound muḍāriʿ in fourteen persons from what follows its prefix (``v`` without the last ḍamma; the prefix wears ``v``'s first vowel)."""
    p, s = v[0], v[1:]
    return [("ي" + p + s + e) if n in (0, 1, 2, 5) else (x + p + s + e) for n, (x, e) in enumerate(
        [("", "ُ"), ("", "َانِ"), ("", "ُونَ"), ("ت", "ُ"), ("ت", "َانِ"), ("", "ْنَ"), ("ت", "ُ"), ("ت", "َانِ"), ("ت", "ُونَ"), ("ت", "ِينَ"), ("ت", "َانِ"), ("ت", "ْنَ"), ("أ", "ُ"), ("ن", "ُ")])]


def shelf(*stories):
    """``{lex: (lemma, root, morph, times written)}`` each → the shelf as the page holds it; a noun is ``{lex: (lemma, None, pos, times)}``."""
    out = []
    for st in stories:
        glossary, morph, tokens = {}, {}, []
        for lex, (lemma, root, m, n) in st.items():
            glossary[lex] = {"lemma": lemma, "root": root or "x", "gloss": {"en": lex, "tr": lex}, "pos": "verb" if root else m}
            if root:
                morph[lex] = m
            tokens += [{"lex": lex, "s": {"full": lemma, "bare": lemma}, "pos": glossary[lex]["pos"]}] * n
        out.append({"id": "s%d" % len(out), "glossary": glossary, "morph": morph, "chapters": [{"sentences": [{"tokens": tokens}]}]})
    return out


def index(*stories, order=None):
    sts = shelf(*stories)
    return VerbIndex.from_stories(sts, NounLexicon.from_stories(sts), order)


KATABA = {"wazn": "فَعَلَ يَفْعُلُ", "mazi": past("كَتَبَ", "كَتَبْ"), "mudari": present("َكْتُب"), "amr": ["اُكْتُبْ", "اُكْتُبَا", "اُكْتُبُوا", "اُكْتُبِي", "اُكْتُبَا", "اُكْتُبْنَ"],
          "mansub": "يَكْتُبَ", "majzum": "يَكْتُبْ", "majzum2": "تَكْتُبْ", "majhulMazi": "كُتِبَ", "majhulMudari": "يُكْتَبُ"}
RAKIBA = {"wazn": "فَعِلَ يَفْعَلُ", "mazi": past("رَكِبَ", "رَكِبْ"), "mudari": present("َرْكَب")}
RAKKABA = {"wazn": "فَعَّلَ يُفَعِّلُ", "mazi": past("رَكَّبَ", "رَكَّبْ"), "mudari": present("ُرَكِّب")}


class TestOnThePagesRecord(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, os.path.join(APP, "tools"))
        import verb_agree380 as tool
        from noun_agree373 import stories
        with open(FIX, encoding="utf-8") as fh:
            cls.fix = json.load(fh)
        cls.ix = tool.index_of(stories(), tool.order_of(cls.fix["head"]))

    def test_the_index_is_the_pages(self):
        self.assertEqual(len(self.ix), self.fix["head"]["verbs"])

    def test_every_answer_of_the_record(self):
        for w, expected, pron, page in self.fix["answers"]:
            hit = self.ix.lookup(w, expected or None, bool(pron))
            self.assertEqual(None if hit is None else [hit.entry.lex, hit.cell.as_page(), int(hit.refused_passive)], page, (w, expected, pron))
        self.assertGreater(len(self.fix["answers"]), 500)
        self.assertTrue({"also", "derived", "amrTwin", "twin", "gov", "expected", "pronoun"} <= set(self.fix["roads"]), self.fix["roads"])

    def test_words_of_the_grammar_books(self):
        """Words of the ʿIzzī, the Marāḥ, the Maqṣūd and the bāb tables, most of them on no page of the shelf, as the pages of 73a92de0 (:class:`ShelfOrder`) and
        9bf35279 (:class:`MostRecitedFirst`) both answer them: a second, small record that no question of tools/verb_agree380.py made."""
        with open(os.path.join(os.path.dirname(FIX), "verb_books380.json"), encoding="utf-8") as fh:
            rows = json.load(fh)["answers"]
        self.assertGreater(len(rows), 200)
        for w, page in rows:
            hit = self.ix.lookup(w)
            self.assertEqual(None if hit is None else [hit.lemma, hit.cell.as_page()], page, w)

    def test_what_other_records_hold_of_the_verb_index(self):
        """The answers of ``fromCorpus`` that three older records of the page carry are the twin's own: they need not be recorded again."""
        asked = {"fc": 0, "fcr": 0}

        def walk(o):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k in asked:
                        for w, page in v.items():
                            asked[k] += 1
                            hit = self.ix.lookup(w)
                            mine = None if hit is None else {"tense": hit.tense} if k == "fc" else hit.root
                            self.assertEqual(mine, page.get("v"), (k, w))
                    else:
                        walk(v)
            elif isinstance(o, list):
                for x in o:
                    walk(x)

        folder = os.path.dirname(FIX)
        for name in ("gates_page.jsonl", "qawaid_page.jsonl"):
            with open(os.path.join(folder, name), encoding="utf-8") as fh:
                for line in fh:
                    walk(json.loads(line))
        self.assertGreater(asked["fc"], 50)
        with open(os.path.join(folder, "istilah_page.json"), encoding="utf-8") as fh:
            terms = json.load(fh)
        for h in terms["heads"]:
            self.assertEqual(self.ix.lookup(strip_ar(h["cit"])) is not None, h["verbOnShelf"], h["cit"])
        for t in terms["termWords"]:
            for w, by in t["words"]:
                if by == "verb":
                    self.assertIsNotNone(self.ix.lookup(w), w)

    def test_the_faults_of_the_page_are_kept(self):
        for f in FAULTS_KEPT:
            hit = self.ix.lookup(f.word)
            self.assertEqual(None if hit is None else (hit.lemma, hit.tense, hit.cell.form), f.given, f.word)
        self.assertEqual((self.ix.lookup("تَأْتِي").cell.also, self.ix.lookup("وَتَأْتِي").cell.also), ((6,), ()))      # «she» and «you»: Marāḥ L287

    def test_the_gates_question(self):
        o = VerbGateOracle(GivenOracle(nouns={"كِتَاب": "noun"}), self.ix)
        self.assertEqual(o.corpus_tense("كَتَبَ"), (True, "mazi"))
        self.assertEqual(o.corpus_tense("قزقزقز"), (False, None))
        self.assertEqual(o.noun("كِتَاب"), {"pos": "noun"})
        self.assertEqual(o.asked, {"fc": 2})


class TestTheWrittenWord(unittest.TestCase):
    def test_the_respellings(self):
        for w, cell, step in (("آخُذُ", "أَأْخُذُ", "madda"), ("جَاؤُوا", "جَاءُوا", "hamza-seat"), ("يَطَّيَّرُ", "يَتَطَيَّرُ", "swallowed-ta"), ("يَكْتُبُوا", "يَكْتُبُونَ", "group-nun"),
                              ("تَعْبُدِي", "تَعْبُدِينَ", "feminine-nun"), ("تَخْشَوُا", "تَخْشَوْنَ", "naqis-group"), ("تُتْعِبَا", "تُتْعِبَانِ", "dual-nun"), ("سَلْ", "اِسْأَلْ", "light-command"),
                              ("فَلْيَدْعُ", "يَدْعُ", "lam-of-command"), ("لْيَضْرِبْ", "يَضْرِبْ", "lam-of-command"), ("أَتَاكَا", "أَتَاكَ", "rhyme-alif"), ("وَأْمُرْ", "مُرْ", "command-behind-joiner"),
                              ("وَارْفِقْ", "اُرْفِقْ", "command-behind-joiner"), ("سَيَكْتُبُ", "يَكْتُبُ", "proclitics"), ("لَيَقُولُنَّ", "يَقُولُونَ", "heavy-nun"), ("ضَرَبْتُمُوهُ", "ضَرَبْتُمْ", "pronoun-off"),
                              ("رَوَاهُ", "رَوَى", "pronoun-off"), ("قالتِ", "قالتْ", "sakin-before-sakin"), ("فَلْيَضْحَكُوا", "يَضْحَكُونَ", "group-nun-peeled"), ("خُذُو", "خُذُوا", "group-alif-back"),
                              ("وَجَاؤُوا", "جَاءُوا", "hamza-seat-again")):
            word = WrittenWord(w)
            self.assertIn(cell, word.spelling_set, w)
            self.assertIn(step, [r.name for r in word.why(cell)], w)
        self.assertNotIn("أَخُونَ", WrittenWord("أَخُوكَ").spelling_set)       # the wāw of the five nouns is no group's
        self.assertNotIn("لَانٌ", WrittenWord("فُلَانٌ").spelling_set)          # a ḍamma proves the fāʾ a radical
        for r in RESPELLINGS:
            self.assertTrue(r.rule and r.cite, r.name)

    def test_what_belongs_to_sarf_and_what_to_irab(self):
        self.assertTrue(sarf_agrees("يَعْلَمَ", "يَعْلَمُ"))
        self.assertFalse(sarf_agrees("حُكْمُ", "حَكَمَ"))
        self.assertFalse(sarf_agrees("كُلُّ", "كُلْ"))
        self.assertFalse(sarf_agrees("نَقِيُّ", "نَقِي"))
        self.assertTrue(sarf_agrees("علم", "عَلِمَ"))
        self.assertTrue(built_end_clashes("طَلَبُ", "طَلَبَ"))
        self.assertFalse(built_end_clashes("يَطْلُبَ", "يَطْلُبُ"))


class TestTheParadigm(unittest.TestCase):
    P = Paradigm(KATABA)

    def cell(self, w, **k):
        return self.P.find(WrittenWord(w), **k)

    def test_tense_person_voice(self):
        for w, tense, person, voice, mood in (("كَتَبْتُ", "mazi", "I", "active", "past"), ("كتبوا", "mazi", "they (m)", "active", "past"), ("اكتبي", "amr", "you (f)", "active", "command"),
                                              ("يَكْتُبَ", "mansub", "he", "active", "subjunctive"), ("تَكْتُبْ", "majzum2", "you", "active", "jussive"), ("أَكْتُبْ", "majzum", "I", "active", "jussive"),
                                              ("كُتِبَتْ", "majhulMazi", "she", "passive", "past"), ("تُكْتَبُ", "majhulMudari", "she", "passive", "indicative"), ("يُكْتَبُونَ", "majhulMudari", "they (m)", "passive", "indicative")):
            c = self.cell(w)
            self.assertEqual((c.tense, PERSONS[c.person_index], c.voice, c.mood), (tense, person, voice, mood), w)

    def test_one_spelling_two_cells(self):
        self.assertEqual(self.cell("تَكْتُبُ").also, (6,))

    def test_the_faults_of_the_page_are_kept(self):
        """The twin answers as the page does where the page is wrong; when the page is mended these lines change with it."""
        c = self.cell("نَكْتُبْ")                                              # «we» of the jussive is built with two fatḥas, so its sukūn is never read
        self.assertEqual((c.tense, c.i, c.mood), ("mudari", 13, "indicative"))
        self.assertEqual(self.cell("وَتَكْتُبُ").also, ())                    # behind a joiner the other cell of one spelling is not named
        self.assertNotIn("كَتَبَتْ", WrittenWord("كَتَبَتِ").spelling_set)       # the tāʾ's borrowed kasra is undone only after an unmarked letter

    def test_a_passive_the_shelf_does_not_store(self):
        P = Paradigm({k: v for k, v in KATABA.items() if not k.startswith("majhul")})
        c = P.find(WrittenWord("كُتِبَ"))
        self.assertEqual((c.tense, c.person_index, c.derived), ("majhulMazi", 0, True))
        self.assertEqual(P.find(WrittenWord("كُتِبَتْ")).person, 3)
        self.assertEqual(P.find(WrittenWord("يُكْتَبَ")).gov, "nasb")
        self.assertEqual(P.find(WrittenWord("يُكْتَبَ")).mood, "subjunctive")
        self.assertIsNone(P.find(WrittenWord("كُتَبَ")))

    def test_the_skeletons_name_every_cell(self):
        bones = set(self.P.skeletons())
        for w in ("كتبت", "نكتب", "كتبوا", "يكتبون"):
            self.assertIn(w, bones)


class TestTheTies(unittest.TestCase):
    def test_the_plain_past_before_the_doubled(self):
        ix = index({"rakkaba": ("رَكَّبَ", "ر ك ب", RAKKABA, 1), "rakiba": ("رَكِبَ", "ر ك ب", RAKIBA, 1)})
        self.assertEqual(ix.lookup("ركب").lemma, "رَكِبَ")
        self.assertEqual(ix.lookup("رَكَّبَ").lemma, "رَكَّبَ")

    def test_the_past_before_the_command(self):
        wada = {"mazi": past("وَدَعَ", "وَدَعْ"), "amr": ["دَعْ", "دَعَا", "دَعُوا", "دَعِي", "دَعَا", "دَعْنَ"]}
        daa = {"mazi": ["دَعَا", "دَعَوَا", "دَعَوْا", "دَعَتْ"] + past("دَعَا", "دَعَوْ")[4:]}
        ix = index({"wadaa": ("وَدَعَ", "و د ع", wada, 1), "daa": ("دَعَا", "د ع و", daa, 1)})
        self.assertEqual(ix.lookup("دَعَا").lemma, "دَعَا")
        self.assertEqual(ix.lookup("دَعَا", "amr").lemma, "وَدَعَ")            # the sentence asks for a command
        self.assertEqual(ix.lookup("وَدَعَا").lemma, "دَعَا")                  # and he called — not «they two left»
        self.assertEqual(ix.lookup("وَدَعُوا").lemma, "وَدَعَ")

    def test_the_shelfs_weight(self):
        rare = {"mazi": past("أَكْتَبَ", "أَكْتَبْ")}
        lam = {"mazi": past("كَتَبَ", "كَتَبْ")}
        a, b = ("كَتَبَ", "ك ت ب", lam, 2), ("كَتَبَ", "ك ت ب", KATABA, 20)
        self.assertEqual(index({"a": a, "b": b}).lookup("كَتَبَ").entry.lex, "b")
        self.assertEqual(index({"a": a[:3] + (3,), "b": b}).lookup("كَتَبَ").entry.lex, "a")      # three times is not rare
        self.assertEqual(index({"a": a, "b": b[:3] + (19,)}).lookup("كَتَبَ").entry.lex, "a")
        self.assertIsNone(index({"r": ("أَكْتَبَ", "ك ت ب", rare, 1)}).lookup("كَتَبَ"))
        w = index({"a": a, "b": b}).weight
        self.assertTrue(w.keeps_its_meaning("كَتَبَ", "قَرَأَ"))
        self.assertFalse(w.keeps_its_meaning("قَرَأَ", "كَتَبَ"))

    def test_the_order_is_one_replaceable_object(self):
        ask = ("عَادَ", "ع و د", {"mazi": past("عَادَ", "عُدْ")}, 3)
        one, two, three = {"ada-visit": ask, "ada": ask}, {"ada": ask}, {"ada": ask}
        self.assertEqual(index(one, two, three).lookup("عاد").entry.lex, "ada-visit")
        self.assertEqual(index(one, two, three, order=MostRecitedFirst()).lookup("عاد").entry.lex, "ada")
        self.assertEqual(index(one, order=MostRecitedFirst()).lookup("عاد").entry.lex, "ada")      # of equals the plain name
        wadaa = {"mudari": ["يَدَعُ", "يَدَعَانِ", "يَدَعُونَ"]}
        daa = {"mudari": ["يَدْعُو", "يَدْعُوَانِ", "يَدْعُونَ"]}
        s1, s2 = {"wadaa": ("وَدَعَ", "و د ع", wadaa, 3), "daa": ("دَعَا", "د ع و", daa, 3)}, {"daa": ("دَعَا", "د ع و", daa, 3)}
        self.assertEqual(index(s1, s2, order=ShelfOrder()).lookup("يدعون").lemma, "وَدَعَ")
        self.assertEqual(index(s1, s2, order=MostRecitedFirst()).lookup("يدعون").lemma, "دَعَا")
        self.assertEqual(index(s1, s2, order=MostRecitedFirst()).lookup("يَدَعُونَ").lemma, "وَدَعَ")   # a written mark chooses

    def test_the_passes_no_word_of_the_record_decides(self):
        """Three passes and a refusal without which the shelf's record would still hold; the page of 9bf35279 was asked these words on these very shelves."""
        raa = {"wazn": "فَعَلَ يَفْعَلُ", "mazi": past("رَأَى", "رَأَيْ"), "majzum": "يَرَ", "majzum2": "تَرَ"}
        taraka = {"wazn": "فَعَلَ يَفْعُلُ", "mazi": past("تَرَكَ", "تَرَكْ"), "mudari": present("َتْرُك")}
        waada = {"wazn": "فَعَلَ يَفْعِلُ", "mazi": past("وَعَدَ", "وَعَدْ"), "mudari": present("َعِد")}
        adda = {"wazn": "فَعَلَ يَفْعُلُ", "mazi": past("عَدَّ", "عَدَدْ"), "mudari": present("َعُدّ")}
        ajadda = {"wazn": "أَفْعَلَ يُفْعِلُ", "mazi": past("أَجَدَّ", "أَجْدَدْ"), "mudari": present("ُجِدّ")}
        ix = index({"raa": ("رَأَى", "ر أ ي", raa, 1), "taraka": ("تَرَكَ", "ت ر ك", taraka, 1)})
        for w in ("وَتَرَكَ", "فَتَرَكَ"):
            self.assertEqual(ix.lookup(w).lemma, "تَرَكَ", w)                       # behind-joiner: no تَرَ + كَ
        ix = index({"adda": ("عَدَّ", "ع د د", adda, 1), "waada": ("وَعَدَ", "و ع د", waada, 1)})
        for w in ("وَعَد", "فَوَعَد", "فَوَعَدهُمْ"):
            self.assertEqual(ix.lookup(w).lemma, "وَعَدَ", w)                       # whole-but-ending, joiner-but-ending: no عَدَّ
        ix = index({"ajadda": ("أَجَدَّ", "ج د د", ajadda, 1)})
        self.assertIsNone(ix.lookup("نُجِد"))                                     # doubled-without-shadda
        self.assertEqual(ix.lookup("نُجِدُّ").lemma, "أَجَدَّ")

    def test_the_gloss_most_stories_write(self):
        a, b, m = {"en": "to begin"}, {"en": "to make"}, {"en": "making (masdar)"}
        most, first = MostRecitedFirst().gloss, ShelfOrder().gloss
        self.assertIs(most(a, [a, b, b]), b)
        self.assertIs(most(a, [a, b]), a)
        self.assertIs(most(a, [a, m, m]), a)                                   # a maṣdar note does not come in by its use
        self.assertIs(most(m, [m, b, b]), m)
        self.assertIs(first(a, [a, b, b]), a)


class TestTheDoorAndTheRefusals(unittest.TestCase):
    def test_no_verb(self):
        for w, why in (("فِيهِ", "the jarr letter fī"), ("حَيًّا", "tanwin"), ("هذين", "the dual demonstrative")):
            self.assertEqual(VerbIndex.never_a_verb(w).name, why)
        self.assertIsNone(VerbIndex.never_a_verb("كَتَبَ"))

    def test_the_noun_and_its_pronoun(self):
        rbk = ("رَبَكَ", "ر ب ك", {"mazi": past("رَبَكَ", "رَبَكْ")}, 1)
        ix = index({"rabaka": rbk, "rabb": ("رَبّ", None, "noun", 25)})
        self.assertIsNone(ix.lookup("ربك"))
        self.assertEqual(ix.lookup("رَبَكَ").lemma, "رَبَكَ")
        self.assertIsNone(index({"rabaka": rbk, "rabb": ("رَبّ", None, "noun", 19)}).lookup("ربك"))      # (v489) a verb met once: three tellings of the noun are enough
        self.assertEqual(index({"rabaka": rbk, "rabb": ("رَبّ", None, "noun", 2)}).lookup("ربك").lemma, "رَبَكَ")

    def test_a_rare_verb_leaves_an_unfinished_word_to_the_noun(self):
        shr = ("شَرَّ", "ش ر ر", {"mazi": past("شَرَّ", "شَرَرْ")}, 1)
        ix = index({"sharra": shr, "sharr": ("شَرّ", None, "noun", 5)})
        for w in ("شر", "شرها", "شَرّهَا"):
            self.assertIsNone(ix.lookup(w), w)
        self.assertEqual(ix.lookup("شَرَّ").lemma, "شَرَّ")                      # the word says its last vowel: it is not asked
        self.assertEqual(index({"allafa": ("أَلَّفَ", "ء ل ف", {"mazi": past("أَلَّفَ", "أَلَّفْ")}, 1), "alf": ("أَلْف", None, "noun", 50)}).lookup("أَلَّف").lemma, "أَلَّفَ")   # a written doubling speaks

    def test_a_new_story_stands_behind_the_older_ones(self):
        from qissa_core.core_grammar.sarf.shelf_age import by_arrival
        old, new = {"id": "b", "published": "2026-07-10"}, {"id": "a", "published": "2026-12-24"}
        self.assertEqual([s["id"] for s in by_arrival([new, old])], ["b", "a"])
        same = [{"id": "a"}, old]
        self.assertIs(by_arrival(same), same)

    def test_a_later_story_does_not_outvote_the_older_ones(self):
        def story(i, day, lex, lemma, root, mudari):
            return {"id": i, "published": day, "glossary": {lex: {"lemma": lemma, "root": root, "pos": "verb", "form": "II"}}, "morph": {lex: {"mudari": [mudari]}},
                    "chapters": [{"sentences": [{"tokens": [{"lex": lex}]}]}]}
        lose, waste = ("adaa", "أَضَاعَ", "ض ي ع", "يُضِيعُ"), ("dayyaa", "ضَيَّعَ", "ض ي ع", "يُضَيِّعُ")
        old = [story("a", "2026-07-10", *lose), story("b", "2026-07-10", *waste)]
        for day, lemma in (("2026-12-24", "ضَيَّعَ"), ("2026-12-25", "أَضَاعَ")):              # one story more, counted and not counted
            ix = VerbIndex.from_stories(old + [story("c", day, *waste)], NounLexicon.from_stories(old, Istilah.load()), MostRecitedFirst())
            self.assertEqual(ix.lookup("يضيع").lemma, lemma, day)
        alone = VerbIndex.from_stories([story("c", "2026-12-25", *waste)], NounLexicon.from_stories(old, Istilah.load()), MostRecitedFirst())
        self.assertEqual(alone.lookup("يضيع").lemma, "ضَيَّعَ")                              # a word no older story has is the later one's
        self.assertLess(alone.weight.lexemes["dayyaa"], 1)

    def test_the_passive_and_its_object(self):
        ix = index({"kataba": ("كَتَبَ", "ك ت ب", {"mazi": ["كَتَبَ"], "majhulMudari": "يُكْتَبُ"}, 1), "ata": ("أَعْطَى", "ع ط و", {"mazi": ["أَعْطَى"], "majhulMudari": "يُعْطَى"}, 1)})
        self.assertEqual(ix.lookup("يكتب").voice, "passive")
        self.assertIsNone(ix.lookup("يكتب", None, True))                      # one object: it has become the deputy
        self.assertEqual(ix.lookup("يعطى", None, True).voice, "passive")      # of two objects the second stays

    def test_the_built_past_names_the_cell_it_refused(self):
        ix = index({"talaba": ("طَلَبَ", "ط ل ب", {"mazi": past("طَلَبَ", "طَلَبْ")}, 1)})
        self.assertIsNone(ix.lookup("طَلَبُ"))
        self.assertEqual(ix.refused_past("طَلَبُ").tense, "mazi")
        self.assertIsNone(ix.refused_past("طَلَبَ"))

    def test_every_rule_names_its_ground(self):
        for r in NEVER_A_VERB + REFUSALS:
            self.assertTrue(r.rule and r.cite, r.name)
        self.assertEqual([p.name for p in PASSES], ["whole", "behind-joiner", "exact", "whole-but-ending", "joiner-but-ending", "letters"])


if __name__ == "__main__":
    unittest.main()
