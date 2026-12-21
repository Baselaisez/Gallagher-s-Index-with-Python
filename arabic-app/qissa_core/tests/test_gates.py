"""The reading gates' twins (v372-OOP): IdafaEngine's chain, ShartEngine, TaqdimEngine, NasikhGate, NidaEngine, TaalluqEngine's ẓarf reading
and LazimEngine — on the page's own record and on typed book examples.

``fixtures/gates_page.jsonl`` is the page's record (tools/gates_page372.js) for the first sentence of every branch the agreement tool's census
names, every seed and every control: the analyzer's rows, every answer of the gates and what they consulted. Remake it with
``node tools/gates_page372.js F --perturb && python3 tools/gates_agree372.py F --fixture qissa_core/tests/fixtures/gates_page.jsonl``.
The whole shelf is compared by the smoke check «v372-OOP — the reading gates' twins agree».
"""
import json
import os
import unittest

from qissa_core.core_grammar.nahw import gate_tables as GT
from qissa_core.core_grammar.nahw.idafa import IdafaReader
from qissa_core.core_grammar.nahw.lazim import TransitivityLedger, Use
from qissa_core.core_grammar.nahw.nasikh import NasikhGate
from qissa_core.core_grammar.nahw.nida import NidaReader
from qissa_core.core_grammar.nahw.oracle import GivenOracle, OracleMiss, RecordedOracle
from qissa_core.core_grammar.nahw.shart import ShartReader
from qissa_core.core_grammar.nahw.taqdim import TaqdimReader
from qissa_core.core_grammar.nahw.zarf import ZarfReader

FIX = os.path.join(os.path.dirname(__file__), "fixtures", "gates_page.jsonl")
ID, SH, TQ, NS, ND, ZR = IdafaReader(), ShartReader(), TaqdimReader(), NasikhGate(), NidaReader(), ZarfReader()


def _load():
    with open(FIX, encoding="utf-8") as fh:
        lines = [json.loads(ln) for ln in fh]
    return lines[0], [d for d in lines[1:] if not d.get("lazim")], next(d for d in lines if d.get("lazim"))


HEAD, SENTENCES, LAZIM = _load()


def j(x):
    return json.loads(json.dumps(x, ensure_ascii=False))


def N(w, kind="noun", **k):
    return dict(w=w, kind=kind, **k)


class TestOnThePagesRecord(unittest.TestCase):
    def test_the_tables_are_the_pages(self):
        for k, v in HEAD["tables"].items():
            self.assertEqual(j(getattr(GT, k)), v, k)

    def test_every_answer_of_the_record(self):
        n = 0
        for d in SENTENCES:
            rows, out, orc = d["rows"], d["out"], RecordedOracle(d.get("oracle"))
            self.assertEqual(j([c.as_page() for c in ID.chain(rows, orc)]), out["chain"]["v"], d["id"])
            self.assertEqual(j([f.as_page() for f in SH.read(rows, orc)]), out["shart"]["v"], d["id"])
            self.assertEqual(j([f.as_page() for f in SH.murib_shart(rows, orc)]), out["mshart"]["v"], d["id"])
            self.assertEqual(j([f.as_page() for f in TQ.read(rows, orc)]), out["taqdim"]["v"], d["id"])
            for s, page in out["nida"].items():
                self.assertEqual(j(ND.read(s, orc)), page["v"], (d["id"], s))
            for i, r in enumerate(rows):
                self.assertEqual(ID.not_chain(rows, i), out["notChain"][i]["v"], (d["id"], i))
                self.assertEqual(NS.family(r), out["fam"][i]["v"], (d["id"], i))
                g = NS.read(rows, i)
                self.assertEqual(j(g.as_page() if g else None), out["nasikh"][i]["v"], (d["id"], i))
                z = ZR.base(r)
                self.assertEqual(j(z.as_page() if z else None), out["zarf"][i]["v"], (d["id"], i))
                self.assertEqual(ZR.end_vowel(r), out["endV"][i]["v"], (d["id"], i))
                self.assertEqual(ND.ending(r["w"]), out["ending"][i]["v"], (d["id"], i))
                if out["tarkhim"][i] is not None:
                    self.assertEqual(j(ND.tarkhim(r["w"])), out["tarkhim"][i]["v"], (d["id"], i))
                    self.assertEqual(j(ND.nadb(r["w"])), out["nadb"][i]["v"], (d["id"], i))
            n += 1
        self.assertGreaterEqual(n, 120)

    def test_a_question_the_page_never_asked_is_a_miss(self):
        with self.assertRaises(OracleMiss):
            RecordedOracle({}).noun("زَيْدٌ")


class TestTypedExamples(unittest.TestCase):
    def test_the_chain_and_its_guards(self):
        # كِتَابُ أُسْتَاذِ الْمَدْرَسَةِ: a chain of three; غُلَامٌ ذَكِيٌّ: the tanwīn refutes the head
        rows = [N("كِتَابُ"), N("أُسْتَاذِ"), N("الْمَدْرَسَةِ")]
        self.assertEqual([c.as_page()["to"] for c in ID.chain(rows, GivenOracle())], [2])
        self.assertEqual(ID.chain([N("غُلَامٌ"), N("ذَكِيٌّ")], GivenOracle()), [])
        # the chain may not close on a rafʿ: عَبْدُ اللهُ is no chain; رَجُلَانِ حَسَنَانِ — two duals agree
        self.assertEqual(ID.chain([N("عَبْدُ"), N("اللهُ")], GivenOracle()), [])
        self.assertEqual(ID.chain([N("رَجُلَانِ"), N("حَسَنَانِ")], GivenOracle()), [])
        # a name closes the chain it is annexed to and heads none (إِسْرَائِيلَ)
        self.assertEqual(ID.chain([N("إِسْرَائِيلَ"), N("كِتَابِ")], GivenOracle(nouns={"إِسْرَائِيلَ": "propn"})), [])
        self.assertTrue(ID.not_chain([N("عِشْرُونَ"), N("كِتَابًا")], 0))
        self.assertTrue(ID.not_chain([N("خَمْسَةَ"), N("عَشَرَ")], 0))

    def test_the_condition(self):
        rows = [N("إِنْ", "particle", pk="shart", seg=["إن"]), N("تَدْرُسْ", "verb", seg=["تدرس"]), N("تَنْجَحْ", "verb", seg=["تنجح"])]
        f = SH.read(rows, GivenOracle(tenses={"تَدْرُسْ": "majzum"}))
        self.assertEqual([(x.key, x.shart, x.jawab, x.mark, x.nukta) for x in f], [("in", 1, 2, "bare", None)])
        rows = [N("لَوْ", "particle", pk="shart", seg=["لو"]), N("جِئْتَ", "verb", seg=["جئت"]), N("لَأَكْرَمْتُكَ", "verb", seg=["ل", "أكرمتك"])]
        f = SH.read(rows, GivenOracle(tenses={"جِئْتَ": "mazi"}))
        self.assertEqual([(x.key, x.jawab, x.mark) for x in f], [("law", 2, "lam")])
        self.assertEqual(SH.read(rows, GivenOracle(tamanni=[0])), [])   # لَوْ of the wish

    def test_fronting(self):
        rows = [N("إِيَّاكَ", "noun"), N("نَعْبُدُ", "verb")]
        self.assertEqual([f.kind for f in TQ.read(rows, GivenOracle())], ["maful-muqaddam"])
        rows = [N("لَا", "particle"), N("رَيْبَ"), N("فِيهِ")]
        f = TQ.read(rows, GivenOracle(fused=["فيه"]))
        self.assertEqual([(x.kind, x.ism, x.get("kh")) for x in f], [("lajins", 1, 2)])

    def test_kana_and_her_sisters(self):
        V = lambda w, **k: dict(w=w, kind="verb", **k)   # noqa: E731
        self.assertEqual(NS.read([V("كَانَ", lemma="كَانَ"), N("زَيْدٌ"), N("قَائِمًا")], 0).by, "always")
        self.assertEqual(NS.read([V("كَانَ", lemma="كَانَ"), N("زَيْدٌ")], 0).by, "noKhabarAfter")   # v372-ENG: one marfūʿ and the end — complete
        self.assertEqual(NS.read([dict(w="مَا", kind="particle"), V("زَالَ", lemma="زَالَ"), N("زَيْدٌ")], 1).by, "nafy")
        self.assertEqual(NS.read([V("زَالَ", lemma="زَالَ"), N("زَيْدٌ")], 0).by, "noNafy")
        self.assertEqual(NS.read([V("كُنْ", pk="kana"), V("فَيَكُونُ", pk="kana")], 0).by, "kunFaYakun")
        self.assertIsNone(NS.family(V("كَوَّنَ", lemma="كَانَ", cell={"form": "كَوَّنَ"})))

    def test_the_vocative(self):
        g = lambda s: ND.read(s, GivenOracle(nouns={"فَاطِمَة": "propn"}))   # noqa: E731
        self.assertEqual((g("يَا زَيْدُ")["kind"], g("يَا زَيْدُ")["sign"]), ("mufrad", "damma"))
        self.assertEqual(g("يَا عَبْدَ اللهِ")["kind"], "mudaf")
        self.assertEqual(g("يَا رَجُلًا")["kind"], "nakira")
        self.assertEqual(g("يَا الرَّجُلُ")["reason"], "alAfterYa")
        self.assertEqual(g("يَا مُوسَى")["sign"], "dammaMuqaddar")
        self.assertEqual(g("يَا حَارِ")["full"], "حارث")
        self.assertEqual(ND.tarkhim("فَاطِمَةُ")["muntazir"], "فَاطِمَ")
        self.assertEqual(ND.nadb("زَيْدٌ")["call"], "وَا زَيْدَاهْ")

    def test_the_zarf(self):
        self.assertEqual(ZR.base(N("عِنْدَهُ", seg=["عند", "ه"])).as_page(), {"base": "عند", "hasPron": True, "time": "-"})
        self.assertIsNone(ZR.base(N("أَمَامُكَ", seg=["أمام", "ك"])))          # a mubtadaʾ
        self.assertTrue(ZR.base(N("يَوْمَئِذٍ")).time)
        self.assertEqual(ZR.end_vowel(N("بَيْنَهُمَا", seg=["بين", "هما"])), "nasb")


class TestTheCheckersDoor(unittest.TestCase):
    def test_gate_engines_answer_the_checkers_questions_from_the_twins(self):
        from qissa_core.core_grammar.nahw.qawaid import GateEngines, GivenEngines
        rows = [N("لَا", "particle"), N("رَيْبَ"), N("فِيهِ", fusedJarr=True), N("كِتَابُ"), N("اللهِ")]
        E = GateEngines(GivenEngines(claims={1: "nasb"}), rows, GivenOracle(fused=["فيه"]))
        self.assertEqual([(f.kind, f.ism) for f in E.taqdim()], [("lajins", 1)])
        self.assertEqual(E.idafa_chains(), [(3, 4)])
        self.assertEqual(E.claim(1).k, "nasb")             # not a gate: the base answers
        self.assertFalse(E.nasikh(0))
        self.assertEqual(E.nida("يَا زَيْدُ").ruling, "mabni")


class TestTransitivity(unittest.TestCase):
    def test_the_verdicts_on_a_small_ledger(self):
        T = TransitivityLedger({"ضرب": [Use("a", 1, 0, 0, 0), Use("b", 1, 1, 0, 1)], "جلس": [Use("c", 0, 1, 0, 0)] * 3})
        self.assertTrue(T.transitive("ضَرَبَ"))
        self.assertTrue(T.lazim("جَلَسَ"))
        self.assertEqual(T.lazim_why("جَلَسَ")["by"], "ledger")
        self.assertEqual(T.of("ضَرَبَ", "a").n, 1)
        self.assertEqual(T.lazim_why("كَرُمَ")["bab"], "karuma")          # by the pattern, whatever the ledger
        self.assertEqual(T.lazim_why("اِنْكَسَرَ", None, "ك س ر")["bab"], "VII")
        self.assertIsNone(T.lazim_why("اِنْتَقَلَ", None, "ن ق ل"))           # an اِفْتَعَلَ, not an اِنْفَعَلَ

    def test_the_pages_verdicts_from_the_shelf(self):
        import importlib.util
        app = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        spec = importlib.util.spec_from_file_location("gates_agree372", os.path.join(app, "tools", "gates_agree372.py"))
        ga = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(ga)
        fcr = LAZIM["oracle"]["fcr"]
        T = TransitivityLedger.from_stories(ga.stories(), lambda f: fcr[f]["v"])
        for lemma, page in LAZIM["verdicts"].items():
            self.assertEqual(T.of(lemma).as_page(), page["of"], lemma)
            self.assertEqual(T.transitive(lemma), page["transitive"], lemma)
            self.assertEqual(T.seats_object(lemma), page["seatsObject"], lemma)
        for k, page in LAZIM["why"].items():
            lemma, root = k.split("\u0001")
            self.assertEqual(j({"v": T.lazim_why(lemma, None, root)}), page, k)
        for k, page in LAZIM["held"].items():
            lemma, text = k.split("\u0001")
            self.assertEqual(T.of(lemma, text).as_page(), page, k)


if __name__ == "__main__":
    unittest.main()
