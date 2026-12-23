"""The diptote's twin (nahw/mamnu380.py, jam380.py, sifa380.py, vouch380.py) against prototype/reader.html's MamnuEngine.verdict.

fixtures/mamnu380_page.json is the page's record (tools/mamnu_page380.js, cut by tools/mamnu_agree380.py --fixture): a sample of the shelf's words
with every distinct verdict among them, words bare or re-voiced, book examples, tokens of SignEngine.classify; ``all.sha256`` is the hash of the
page's answers to EVERY word, and the twin's answers to the sample are held one by one. The whole shelf is compared by the tool.
The answers lean on the shelf's lexicon: when stories are added, remake — ``node tools/mamnu_page380.js F && python3 tools/mamnu_agree380.py F --fixture
qissa_core/tests/fixtures/mamnu380_page.json``.
"""
import importlib.util
import json
import os
import unittest

from qissa_core.core_grammar.nahw import mamnu380 as M
from qissa_core.core_grammar.nahw.diptote_obj import DiptoteObject
from qissa_core.core_grammar.nahw.istilah import Istilah
from qissa_core.core_grammar.nahw.jam380 import MuntahaReader
from qissa_core.core_grammar.nahw.noun_lexicon import NounLexicon
from qissa_core.core_grammar.nahw.sifa380 import DerivedShape
from qissa_core.core_grammar.nahw.sign import SignClassifier
from qissa_core.core_grammar.nahw.token_oracle import TwinTokenOracle
from qissa_core.core_grammar.nahw.vouch380 import VerbVouch
from qissa_core.core_grammar.nahw.zarf import ZarfReader
from qissa_core.core_grammar.sarf.corpus_index import VerbIndex

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.dirname(os.path.dirname(HERE))
OPT = ("propn", "pos", "root", "mudaf", "rubba", "wasf")


def tool():
    spec = importlib.util.spec_from_file_location("mamnu_agree380", os.path.join(APP, "tools", "mamnu_agree380.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class TestByTheBooksExamples(unittest.TestCase):
    """The causes by the books' own examples, with an empty lexicon: what is known of the word is said by the caller."""

    E = M.MamnuEngine(NounLexicon())

    def ask(self, w, **o):
        return self.E.verdict(w, **o)

    def test_a_name_and_its_second_cause(self):
        for w, second in (("طَلْحَةُ", "tanith"), ("زَيْنَبُ", "tanith"), ("إِبْرَاهِيمُ", "ujma"), ("عِمْرَانُ", "alifNun"), ("أَحْمَدُ", "waznFil"), ("عُمَرُ", "adl"),
                          ("حَضْرَمَوْتُ", "tarkib"), ("شَمَّرُ", "waznFil")):
            v = self.ask(w, propn=True)
            self.assertEqual((v.causes, v.barred, v.sure, v.jarr), (("alamiyya", second), True, True, "fatha"), w)
            self.assertEqual(v.lifts[:2], ("al", "idafa"))
            self.assertIn(M.CAUSES[second].key, [k for r in v.rules for k in r.causes])

    def test_one_cause_standing_for_two(self):
        for w, cause in (("مَسَاجِدُ", "muntaha"), ("مَصَابِيحُ", "muntaha"), ("حُبْلَى", "alifTanith"), ("فُقَرَاءُ", "alifTanith"), ("أَشْيَاءُ", "alifTanith")):
            v = self.ask(w)
            self.assertEqual((set(v.causes), v.diptote), ({cause}, True), w)
            self.assertTrue(M.CAUSES[cause].alone)

    def test_an_adjective(self):
        self.assertEqual(self.ask("أَحْمَرُ", wasf=True).causes, ("wasfiyya", "waznFil"))
        self.assertEqual(self.ask("عَطْشَانُ", wasf=True).causes, ("wasfiyya", "alifNun"))
        self.assertEqual(self.ask("ثُلَاثُ").causes, ("wasfiyya", "adl"))
        v = self.ask("شَيْطَانُ", pos="noun")                                # «إن كانا في اسم فشرطه العلمية»
        self.assertEqual((v.sure, v.barred, v.rules), (True, False, (M.NOUN_FALAN,)))

    def test_what_lifts_it(self):
        v = self.ask("الْمَسَاجِدِ")
        self.assertEqual((v.exit, v.barred, v.jarr, v.lifts), ("al", True, "kasra", ()))
        self.assertEqual(self.ask("مَسَاجِدِ", mudaf=True).exit, "idafa")
        v = self.ask("إِبْرَاهِيمَ", propn=True, rubba=True)
        self.assertEqual((v.exit, v.barred, v.jarr), ("rubba", False, "kasra"))
        self.assertEqual(self.ask("إِبْرَاهِيمَ", propn=True).lifts, ("al", "idafa", "rubba"))
        self.assertEqual(self.ask("نُوحٌ", propn=True).exit, "tanwin")
        self.assertEqual(self.ask("نُوحُ", propn=True).as_page()["causes"], [])
        v = self.ask("هِنْدُ", propn=True)                                   # her own line of the book, not نُوح's; and never «sure»: both ways are heard
        self.assertEqual((v.exit, v.sure, [s.place for s in v.sources]), ("sakin", False, ["p. 12"]))
        self.assertEqual(self.ask("صَيَاقِلَةُ").exit, "taa")
        v = self.ask("سِيبَوَيْهِ", propn=True)
        self.assertEqual((v.mabni, v.exit, v.diptote), (True, "wayh", False))

    def test_the_rootless_name_is_sure_only_when_a_paradigm_holds_it(self):
        self.assertFalse(self.ask("يَشْكُرُ", propn=True).sure)
        v = M.MamnuEngine(NounLexicon(), lambda w: w == "يَشْكُرَ").verdict("يَشْكُرَ", propn=True)
        self.assertEqual((v.sure, v.causes), (True, ("alamiyya", "waznFil")))

    def test_explain(self):
        self.assertEqual(self.ask("أَحْمَدُ", propn=True).explain("en"),
                         {"ar": "مَمْنُوعٌ مِنَ الصَّرْفِ لِلْعَلَمِيَّةِ وَوَزْنِ الْفِعْلِ", "text": "a proper name + the pattern of a verb"})
        self.assertEqual(self.ask("رَجُلٌ").explain("tr")["text"], "munsarif — tenvinlidir: munsariftir")

    def test_the_sources_stand_in_the_books(self):
        rules = M.ALONE + M.NAMES + M.ADJECTIVES + M.DISMISSED + (M.ASHYA, M.NOUN_FALAN)
        sources = {c.source for c in M.CAUSES.values()} | {e.source for e in M.EXITS.values()} | {r.source for r in rules}
        texts = {}
        for s in sources:
            p = os.path.join(APP, "research", "sources", s.file)
            if s.file not in texts:
                with open(p, encoding="utf-8") as f:
                    texts[s.file] = f.read()
            self.assertIn(s.words, texts[s.file], str(s))
        self.assertGreaterEqual(len(sources), 25)

    def test_the_two_it_asks(self):
        self.assertEqual(MuntahaReader.shape("مساجد").key, "mafail")
        self.assertIsNone(MuntahaReader.shape("صياقلة"))
        self.assertEqual(DerivedShape.read("أَحْمَر").kinds, ("ism-tafdil", "colour"))
        self.assertEqual(DerivedShape.read("شُجَاعٌ").wazn, "فُعَال")
        self.assertEqual(DerivedShape.read("كِتَابٌ").kinds, ("unknown",))


class TestThePagesRecord(unittest.TestCase):
    """The page's own answers, with the shelf's lexicon."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(HERE, "fixtures", "mamnu380_page.json"), encoding="utf-8") as f:
            cls.fx = json.load(f)
        cls.codes = {n: k for n, k, _ in cls.fx["codes"]}
        cls.tool = tool()
        import sys
        if os.path.join(APP, "tools") not in sys.path:
            sys.path.insert(0, os.path.join(APP, "tools"))
        from noun_agree373 import stories
        st = stories()
        cls.lx = NounLexicon.from_stories(st, Istilah.load())
        cls.E = M.MamnuEngine(cls.lx, VerbVouch(VerbIndex.from_stories(st, cls.lx)))

    def page(self, n):
        return None if n == -1 else self.codes[n]

    def ask(self, w, o):
        return self.tool.code(self.E.verdict(w, **{k: v for k, v in o.items() if k in OPT}))

    def test_the_words(self):
        for w, a, b, c in self.fx["words"]:
            self.assertEqual([self.ask(w, {}), self.ask(w, {"propn": True}), self.ask(w, {"propn": False})], [self.page(x) for x in (a, b, c)], w)
        for w, o, n in self.fx["turned"] + self.fx["book"]:
            self.assertEqual(self.ask(w, o or {}), self.page(n), (w, o))

    def test_the_listed_faults_are_still_the_pages(self):
        """research/mamnu-faults-v380.json: the twin errs where the page errs; a repair on the page's side must take its entry out of the list."""
        with open(os.path.join(APP, "research", "mamnu-faults-v380.json"), encoding="utf-8") as f:
            faults = json.load(f)["faults"]
        for x in faults:
            for e in x["examples"]:
                self.assertEqual(self.ask(e["word"], e["opt"]), e["answer"], x["id"])
            for b in x["book"]:
                with open(os.path.join(APP, "research", "sources", b["file"]), encoding="utf-8") as f:
                    self.assertIn(b["words"], f.read(), x["id"])
        self.assertGreaterEqual(len(faults), 12)

    def test_the_sign_classifier_without_the_record(self):
        C = SignClassifier(frozenset(self.fx["mabni"]), diptotes=self.E)
        for w, o, page in self.fx["sign"]:
            self.assertEqual(C.classify(w, o), page, (w, o))
        self.assertGreater(sum(p["cls"] == "mamnu" for _, _, p in self.fx["sign"]), 20)

    def test_the_checker_without_the_record(self):
        """The Qawāʿid checker's sentences (fixtures/qawaid_page.jsonl), the sign classes asked with the diptote's twin: the page's classes."""
        from qissa_core.core_grammar.nahw.case import CaseEngine, Laws
        from qissa_core.core_grammar.nahw.qawaid import QawaidChecker, RecordedEngines, sentence_of
        with open(os.path.join(HERE, "fixtures", "qawaid_page.jsonl"), encoding="utf-8") as f:
            lines = [json.loads(ln) for ln in f]
        laws = Laws(frozenset(lines[0]["MABNI"]), frozenset(lines[0]["JARR"]))
        case, sign, asked = CaseEngine(laws), SignClassifier(laws.mabni, diptotes=self.E), 0
        for r in lines[1:]:
            rec = RecordedEngines(r, laws, case, sign)
            QawaidChecker().audit(sentence_of(r), rec)
            self.assertEqual(rec.sign_differs, [], r["text"])
            asked += rec.asked.get("sign", 0)
        self.assertGreater(asked, 0)

    def test_the_diptote_object_without_the_record(self):
        n = 0
        with open(os.path.join(HERE, "fixtures", "kana_page.jsonl"), encoding="utf-8") as f:
            for ln in f:
                d = json.loads(ln)
                if d.get("pass") != "dip330":
                    continue
                for w, rec in (d.get("mv") or {}).items():
                    v = self.E.verdict(w)
                    self.assertEqual([bool((rec or {}).get(k)) for k in ("sure", "barred", "mabni")], [bool(v and getattr(v, k)) for k in ("sure", "barred", "mabni")], w)
                    n += 1
        self.assertGreater(n, 0)

    def test_the_diptote_object_asks_its_twin(self):
        rows = [{"w": "ابْتَلَى", "kind": "verb", "cell": {"tense": "mazi", "i": 0}}, {"w": "إِبْرَاهِيمَ", "kind": "noun"}, {"w": "رَبُّهُ", "kind": "noun"}]
        out = [None, {"k": "raf", "rule": "fail", "head": 0}, {"k": "nasb", "rule": "maful", "head": 0}]
        DiptoteObject(diptotes=self.E).apply(rows, out)
        self.assertEqual([(o["k"], o["rule"]) for o in out[1:]], [("nasb", "maful"), ("raf", "fail")])
        with self.assertRaises(ValueError):
            DiptoteObject().apply(rows, out)

    def test_the_case_twins_oracle(self):
        o = TwinTokenOracle({"mamnu": "WRONG"}, {"w": "وَإِبْرَاهِيمَ", "kind": "noun"}, self.lx, ZarfReader(), self.E)
        self.assertEqual(o.get("mamnu"), {"sure": True, "barred": True, "mabni": False})
        self.assertEqual(TwinTokenOracle({"mamnu": "KEPT"}, {"w": "وَإِبْرَاهِيمَ", "kind": "noun"}, self.lx, ZarfReader()).get("mamnu"), "KEPT")


if __name__ == "__main__":
    unittest.main()
