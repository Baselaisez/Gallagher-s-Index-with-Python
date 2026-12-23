"""The grammarians' vocabulary's twin (v372-QWD): qissa_core/core_grammar/nahw/istilah against the page's Istilah372.

``fixtures/istilah_page.json`` is the page's own record (``node tools/istilah_page372.js``): every head as the page builds it, the keys the noun
index took, the peel and the answer for the probe words, and the shelf facts the twin cannot compute (which keys a glossary owns, which heads are a
verb the shelf conjugates, who owns each word of the 218 terms). The live check is «v372-QWD» in the smoke suite.
"""
import json
import os
import unittest

from qissa_core.core_grammar.nahw.istilah import Istilah, feminine, feminine_plural

FIXTURE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures", "istilah_page.json")


class TwinAgrees(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(FIXTURE, encoding="utf-8") as fh:
            cls.page = json.load(fh)
        cls.lex = Istilah.load()

    def test_heads_built_alike(self):
        mine = {h.cit: h for h in self.lex.heads}
        self.assertEqual(sorted(mine), sorted(h["cit"] for h in self.page["heads"]))
        for p in self.page["heads"]:
            h = mine[p["cit"]]
            self.assertEqual((h.lemma, h.root, h.wazn, h.wazn_by, h.computed, h.no_index, h.hold, h.verbal),
                             (p["lemma"], p["root"], p["wazn"], p["waznBy"], p["computed"], p["noIndex"], p["hold"], p["verbal"]), p["cit"])
            self.assertEqual([list(f) for f in h.forms], p["forms"], p["cit"])

    def test_index_alike(self):
        # the twin lists what it would hand in; the page hands in the same minus the keys a glossary already owns (a definite twin, a plural)
        shelf = {k for h in self.page["heads"] for k in h["shelfKeys"]}
        self.assertEqual(sorted(list(x) for x in self.lex.indexed() if x[0] not in shelf), sorted(self.page["indexed"]))
        self.assertEqual(self.page["fed"], len(self.page["indexed"]))

    def test_peel_and_answer_alike(self):
        for p in self.page["probes"]:
            self.assertEqual(self.lex.candidates(p["w"]), p["cands"], p["w"])
            h = self.lex.lookup(p["w"])
            self.assertEqual(None if h is None else {"cit": h.head.cit, "form": h.form, "key": h.key}, p["hit"], p["w"])


class TheTableIsHonest(unittest.TestCase):
    """What the table may hold: words no glossary owns, a scale the rule computes or — only where the rule is silent — the books' own."""

    @classmethod
    def setUpClass(cls):
        with open(FIXTURE, encoding="utf-8") as fh:
            cls.page = json.load(fh)
        cls.lex = Istilah.load()

    # heads a story has since taken into its own glossary, with the everyday meaning; the glossary's word answers, the head gives only the forms it lacks
    OWNED = {"مُعْتَرِض": "kitab-al-salat-al-mawaqit", "تَنَازُع": "fiqh-mukhtar-al-sulh"}

    def test_no_head_shadows_the_shelf(self):
        owned = [h for h in self.page["heads"] if h["shelfOwns"]]
        self.assertEqual(sorted(h["cit"] for h in owned), sorted(self.OWNED))
        fed = {x[0] for x in self.page["indexed"]}
        for h in owned:
            self.assertTrue(h["shelfKeys"], h["cit"])
            self.assertFalse(fed & set(h["shelfKeys"]), h["cit"])

    def test_an_owned_head_keeps_the_terms_sense_in_grammar_prose(self):
        for p in self.page["prose"]:
            self.assertEqual([list(x) for x in self.lex.prose(p["rows"], set(self.OWNED))], p["at"], p["text"])
        self.assertEqual([len(p["at"]) for p in self.page["prose"]], [1, 1, 1, 0, 0, 1])

    def test_no_index_is_exactly_the_verbs(self):
        self.assertEqual(sorted(h["cit"] for h in self.page["heads"] if h["noIndex"]),
                         sorted(h["cit"] for h in self.page["heads"] if h["verbOnShelf"]))

    def test_a_held_head_says_why(self):
        for h in self.lex.heads:
            if h.hold:
                self.assertIn("measured", h.hold, h.cit)

    def test_books_scale_only_where_the_rule_is_silent(self):
        for h in self.lex.heads:
            if h.wazn_by == "book":
                self.assertEqual(h.computed, "", h.cit)
            else:
                self.assertTrue(h.wazn, h.cit)

    def test_every_term_word_is_owned(self):
        bad = [t["term"] + ":" + w for t in self.page["termWords"] for w, by in t["words"] if not by]
        self.assertEqual(bad, [])

    def test_term_words_read_alike(self):
        mine = self.lex.term_words()
        for t in self.page["termWords"]:
            self.assertEqual(mine[t["term"]], [w for w, _ in t["words"]], t["term"])

    def test_forms_by_rule(self):
        self.assertEqual(feminine("ثَانٍ"), "ثَانِيَة")
        self.assertEqual(feminine("مُلْغًى"), "مُلْغَاة")
        self.assertEqual(feminine("مَحْذُوف"), "مَحْذُوفَة")
        self.assertEqual(feminine_plural(feminine("فِعْلِيّ")), "فِعْلِيَّات")
        self.assertEqual(Istilah.mizan("مُبْتَدَأ", "ب د أ"), "مُفْتَعَل")
        self.assertEqual(Istilah.mizan("اسْتِئْنَافِيّ", "أ ن ف"), "اسْتِفْعَالِيّ")
        self.assertEqual(Istilah.mizan("مُزَحْلَق", "ز ح ل ق"), "مُفَعْلَل")
        self.assertEqual(Istilah.mizan("ثَانٍ", "ث ن ي"), "")


if __name__ == "__main__":
    unittest.main()
