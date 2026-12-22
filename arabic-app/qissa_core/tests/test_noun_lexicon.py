"""The noun lexicon's twin (v373-TWIN): ``RootFinder.nounIndex`` / ``nounFromCorpus`` of prototype/reader.html.

``fixtures/noun_page.json`` is the page's answer (tools/noun_page373.js → tools/noun_agree373.py --fixture) for every 600th question of the
smoke set and the first 150 of each rarer road (a dual, a plural, a twin, an alternate, the grammarians' table); the twin is built here
from the shelf as tools/build_prototype.py builds it. Remake: ``node tools/noun_page373.js F && python3 tools/noun_agree373.py F --fixture
qissa_core/tests/fixtures/noun_page.json``. The whole set is compared by the smoke check «v373-TWIN — the noun lexicon's twin agrees».
The small glossaries below show the index's own rules one by one.
"""
import importlib.util
import json
import os
import unittest

from qissa_core.core_grammar.nahw.fused import Fused, FusedJarr
from qissa_core.core_grammar.nahw.istilah import Istilah
from qissa_core.core_grammar.nahw.lexicon_oracle import LexiconGateOracle
from qissa_core.core_grammar.nahw.noun_lexicon import NounLexicon
from qissa_core.core_grammar.nahw.oracle import GivenOracle
from qissa_core.core_grammar.nahw.token_oracle import TwinTokenOracle
from qissa_core.core_grammar.nahw.zarf import ZarfReader

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FIX = os.path.join(os.path.dirname(__file__), "fixtures", "noun_page.json")


def _shelf():
    spec = importlib.util.spec_from_file_location("build_prototype", os.path.join(APP, "tools", "build_prototype.py"))
    bp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bp)
    tr = bp.load_irab_tr()
    return [bp.build_story(p, tr) for p in bp.discover()]


def G(lemma, pos="noun", en="x", **k):
    return dict(lemma=lemma, pos=pos, gloss={"en": en, "tr": en}, **k)


def lex(*glossaries):
    return NounLexicon.from_stories([{"glossary": {str(i): e for i, e in enumerate(g)}} for g in glossaries])


class TestOnThePagesRecord(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(FIX, encoding="utf-8") as fh:
            cls.fix = json.load(fh)
        cls.lx = NounLexicon.from_stories(_shelf(), Istilah.load())

    def test_the_index_is_the_pages(self):
        self.assertEqual(len(self.lx.index), self.fix["index"])

    def test_every_answer_of_the_record(self):
        for q, page in self.fix["answers"]:
            hit = self.lx.lookup(q)
            self.assertEqual(hit.as_page() if hit else None, page, q)
        self.assertGreater(len(self.fix["answers"]), 1500)
        roads = {r for _, p in self.fix["answers"] if p for r in (("dual",) if p.get("viaDual") else ()) + (("plural",) if p.get("viaPlural") else ())
                 + (("istilah",) if p.get("via") == "istilah372" else ()) + (("twin",) if p.get("twin") else ()) + (("alts",) if p.get("alts") else ())}
        self.assertEqual(roads, {"dual", "plural", "istilah", "twin", "alts"})

    def test_the_gates_oracle(self):
        o = LexiconGateOracle(GivenOracle(tenses={"كَتَبَ": "mazi"}), self.lx)
        self.assertEqual(o.corpus_tense("كَتَبَ"), (True, "mazi"))
        self.assertIsNone(o.noun("قزقزقز"))
        self.assertEqual(o.asked, {"nn": 1})

    def test_the_case_twins_token_oracle(self):
        row = {"w": "عِنْدَهُ", "kind": "noun", "seg": ["عِنْدَ", "هُ"]}
        rec = {"zarf": {"base": "WRONG"}, "endV": "WRONG", "office": "raf", "nn": {"عِنْدَهُ": None, "قزقز": None}}
        o = TwinTokenOracle(rec, row, self.lx, ZarfReader())
        z = ZarfReader().base(row)
        self.assertEqual(o.get("zarf"), {"base": z.base, "hasPron": z.has_pron, **({} if z.time is None else {"time": z.time})})
        self.assertTrue(o.get("zarf")["hasPron"])
        self.assertEqual(o.get("endV"), ZarfReader().end_vowel(row))
        self.assertEqual(o.get("office"), "raf")                      # not twinned: the record's
        self.assertIsNone(o.get("nn").get("قزقز"))
        self.assertEqual(o.get("nn").get("عِنْدَهُ"), {"pos": self.lx.lookup("عِنْدَهُ").pos, "lemma": self.lx.lookup("عِنْدَهُ").lemma,
                                                        "gloss": {"en": self.lx.lookup("عِنْدَهُ").gloss["en"], "tr": self.lx.lookup("عِنْدَهُ").gloss["tr"]},
                                                        "plural": ""} if self.lx.lookup("عِنْدَهُ") else None)
        self.assertEqual(sorted(o.compare()), sorted(["endV", "zarf"] + (["nn"] if self.lx.lookup("عِنْدَهُ") else [])))
        self.assertNotIn("zarf", TwinTokenOracle({"office": "raf"}, row, self.lx, ZarfReader()))   # a particle's record holds no ẓarf: none is asked

    def test_the_checker_on_the_gates_and_the_lexicons_twins(self):
        """The Qawāʿid checker's record (fixtures/qawaid_page.jsonl) audited with qawaid.GateEngines: the reading gates and the lexicon answered
        by their twins — the ledger is the page's, and the record's gate and lexicon answers are never read."""
        from qissa_core.core_grammar.nahw.case import CaseEngine, Laws
        from qissa_core.core_grammar.nahw.oracle import RecordedOracle
        from qissa_core.core_grammar.nahw.qawaid import GateEngines, QawaidChecker, RecordedEngines, sentence_of
        from qissa_core.core_grammar.nahw.sign import SignClassifier
        with open(os.path.join(os.path.dirname(__file__), "fixtures", "qawaid_page.jsonl"), encoding="utf-8") as fh:
            lines = [json.loads(ln) for ln in fh]
        laws = Laws(frozenset(lines[0]["MABNI"]), frozenset(lines[0]["JARR"]))
        case, sign, checker, asked, n = CaseEngine(laws), SignClassifier(laws.mabni), QawaidChecker(), {}, 0
        for r in lines[1:]:
            rec = RecordedEngines(r, laws, case, sign)
            eng = GateEngines(rec, r["rows"], LexiconGateOracle(RecordedOracle((r.get("log") or {}).get("gate")), self.lx), lexicon=self.lx)
            mine = checker.audit(sentence_of(r), eng).as_page()
            self.assertEqual([(c.get("rule"), c.get("i"), bool(c.get("ok")), c.get("excused")) for c in mine],
                             [(c.get("rule"), c.get("i"), bool(c.get("ok")), c.get("excused")) for c in r["audit"]["checks"]], r["text"])
            for k, v in rec.asked.items():
                asked[k] = asked.get(k, 0) + v
            n += len(mine)
        self.assertGreaterEqual(n, 200)
        self.assertFalse({"chain", "notChain", "zarf", "shart", "mshart", "taqdim", "nida", "nasikh", "nn", "nidx"} & set(asked), asked)


class TestTheFusedJarrLetter(unittest.TestCase):
    def test_the_heads_and_the_pronouns(self):
        F = FusedJarr()
        self.assertEqual(F.read("فيه"), Fused("فِي", "ه", False))
        self.assertEqual(F.read("عليهم"), Fused("عَلَى", "هم", False))       # the yāʾ read as the maqṣūra
        self.assertEqual(F.read("معه"), Fused("مَعَ", "ه", True))           # a ẓarf head, not a ḥarf
        self.assertEqual(F.read("لكما").pron, "كما")
        self.assertIsNone(F.read("كي"))                                      # a closed-class spelling is one word
        self.assertIsNone(F.read("كتابه"))
        o = LexiconGateOracle(GivenOracle(), NounLexicon(), F)
        self.assertTrue(o.fused_jarr("بها"))
        self.assertEqual(o.asked, {"fj": 1})


class TestTheIndexRules(unittest.TestCase):
    def test_a_verb_answers_from_its_paradigm(self):
        self.assertIsNone(lex([G("كَتَبَ", pos="verb")]).lookup("كتب"))

    def test_the_bracketed_twin_is_weak_and_a_later_plain_lemma_takes_it(self):
        L = lex([G("خَالٍ (الْخَالِي)", pos="adj")], [G("الْخَالِي", pos="adj", en="plain")])
        self.assertEqual(L.lookup("الخالي").gloss["en"], "plain")
        self.assertEqual(L.lookup("خال").lemma, "خَالٍ (الْخَالِي)")

    def test_a_plural_is_a_weak_key(self):
        L = lex([G("أَسَد", plural="أُسُود")], [G("أُسُود", en="lions-as-a-lemma")])
        self.assertEqual(L.lookup("اسود"), None)   # the hamza is a letter: أسود is not اسود
        h = L.lookup("أسود")
        self.assertEqual((h.lemma, h.via_plural), ("أُسُود", False))
        self.assertEqual(lex([G("أَسَد", plural="أُسُود")]).lookup("أسود").as_page()["viaPlural"], True)

    def test_a_refused_homograph_stays_reachable_and_the_written_marks_choose(self):
        L = lex([G("جَار", en="neighbour"), G("جَارٍ (الْجَارِي)", pos="adj", en="flowing")])
        self.assertEqual(L.lookup("جار").gloss["en"], "neighbour")
        self.assertEqual(L.lookup("جَارٍ").gloss["en"], "flowing")   # wave 20r: the kasratān is the manqūṣ lemma's
        self.assertEqual(L.lookup("جار").alts, ("جَارٍ (الْجَارِي)",))

    def test_a_name_and_a_common_noun_of_one_spelling(self):
        L = lex([G("قَتَادَة", pos="propn", en="the name"), G("قَتَادَة", en="thorn tree")])
        self.assertEqual(L.lookup("قَتَادَةَ").gloss["en"], "the name")     # v337: a bare fatḥa is the diptote name's
        self.assertEqual(L.lookup("قَتَادَةٍ").gloss["en"], "thorn tree")   # the tanwīn is the common noun's

    def test_the_peels(self):
        L = lex([G("كِتَاب"), G("مَعْنًى"), G("عَادَة"), G("مِنْ", pos="prep")])
        self.assertEqual(L.lookup("كتابه").lemma, "كِتَاب")
        self.assertIsNone(L.lookup("وبالكتاب"))                          # bare, two clitics and the article are not peeled…
        self.assertEqual(L.lookup("وَبِالْكِتَابِ").lemma, "كِتَاب")      # …but written, the article quiescent (v333 · A58)
        self.assertEqual(L.lookup("معناه").lemma, "مَعْنًى")          # the maqṣūra's alif before a pronoun
        self.assertEqual(L.lookup("كعادتهم").lemma, "عَادَة")          # the tāʾ opened before the pronoun
        self.assertTrue(L.lookup("الكتابان").via_dual)
        self.assertIsNone(L.lookup("بمن"))                              # no jarr letter lands on a particle

    def test_a_shadda_on_the_last_letter_is_sarf(self):
        L = lex([G("وَجَل", en="fear"), G("جُدّ", en="luck")])
        self.assertEqual(L.lookup("وجل").gloss["en"], "fear")
        self.assertIsNone(L.lookup("وَجَلَّ"))                           # wave 174: عَزَّ وَجَلَّ
        self.assertEqual(L.lookup("وَجُدٍّ").gloss["en"], "luck")       # …the joiner's reading owed its look-up

    def test_the_grammarians_words_fill_only_empty_keys(self):
        I = Istilah.load()
        L = NounLexicon.from_stories([], I)
        held = {h.cit for h in I.heads if h.hold or h.no_index}
        fed = [h for h in I.heads if not (h.hold or h.no_index)]
        self.assertTrue(fed and held)
        self.assertEqual(L.lookup(fed[0].cit).via, "istilah372")
        mine = lex([G(fed[0].cit, en="the shelf's own")])
        mine.feed_istilah(I)
        self.assertEqual(mine.lookup(fed[0].cit).gloss["en"], "the shelf's own")


if __name__ == "__main__":
    unittest.main()
