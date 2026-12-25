"""The Qawāʿid checker's twin (v371-Q): qissa_core/core_grammar/nahw/qawaid against the page's QawaidEngine / Qawaid368 / Qawaid371.

``fixtures/qawaid_page.jsonl`` is the page's own record for its seeded wrong sentences (QawaidEngine.SEEDS, 52), its book controls
(Qawaid368.CONTROLS 18 + Qawaid371.CONTROLS 19) and the probe sentences of tools/qawaid_probes.json (83): the analyzer's rows, the
answers the audit consulted, the page's ledger. Made by
    node tools/qawaid_page371.js /tmp/q.jsonl --seeds-only && python3 tools/qawaid_agree.py /tmp/q.jsonl --fixture qissa_core/tests/fixtures/qawaid_page.jsonl
The whole shelf is compared by the smoke check «v371-Q — the Qawāʿid checker's twins agree» (tools/qawaid_agree.py).
The family tests below need no record: they hand the checker typed words and the answers in memory (GivenEngines).
"""
import json
import os
import unittest

from qissa_core.core_grammar.nahw.case import CaseEngine, Laws
from qissa_core.core_grammar.nahw.sign import SignClassifier
from qissa_core.core_grammar.nahw.qawaid import (CaseClaim, Check, Decision, Excuse, ExtraCheck, FeederCheck, Frame, GivenEngines, LexEntry,
                                                 NidaVerdict, OracleMiss, QawaidChecker, RecordedEngines, Registry, Sentence, SignClass, Verdict,
                                                 clause, sentence_of)
from qissa_core.core_grammar.nahw.qawaid import page_tables as T
from qissa_core.core_grammar.nahw.qawaid.checks import Jarr
from qissa_core.core_grammar.nahw.qawaid.excuses import Niswa

FIXTURE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures", "qawaid_page.jsonl")
MORE = ("by", "head", "soft", "letter", "num", "mudafIlayh", "excused", "extra368", "extra371")


def norm(c):
    o = {"rule": c.get("rule"), "i": c.get("i"), "w": c.get("w"), "ok": bool(c.get("ok")), "said": c.get("said"), "want": c.get("want")}
    o.update({k: c[k] for k in MORE if c.get(k) is not None})
    return o


def load():
    recs, laws = [], None
    with open(FIXTURE, encoding="utf-8") as fh:
        for ln in fh:
            d = json.loads(ln)
            if d.get("head"):
                laws = Laws(frozenset(d["MABNI"]), frozenset(d["JARR"]))
            else:
                recs.append(d)
    return recs, laws


RECS, LAWS = load()
CASE, SIGN = CaseEngine(LAWS), SignClassifier(LAWS.mabni)
CHECKER = QawaidChecker()


def audit(rec, checker=CHECKER):
    return checker.audit(sentence_of(rec), RecordedEngines(rec, LAWS, CASE, SIGN))


def words(*rows):
    return Sentence.from_rows(list(rows))


V = lambda w, tense="mazi", **k: dict({"w": w, "kind": "verb", "cell": {"tense": tense, "form": w, "i": k.pop("i", 0)}}, **k)   # noqa: E731
N = lambda w, **k: dict({"w": w, "kind": "noun", "root": "x y z", "seg": [w]}, **k)                                           # noqa: E731
P = lambda w, pk, **k: dict({"w": w, "kind": "particle", "pk": pk, "sure": True}, **k)                                        # noqa: E731


class TestRegistry(unittest.TestCase):
    def test_the_registry_is_the_pages_tables_in_the_pages_order(self):
        reg = Registry.default()
        self.assertEqual(reg.problems(), [])
        self.assertEqual((len(reg.checks), len(reg.extras), len(reg.excuses), len(reg.feeders)), (20, 5, 51, 4))
        self.assertEqual([r.id for r in reg.checks] + [r.id for r in reg.feeders], list(T.RULES))
        self.assertEqual([r.id for r in reg.excuses][:43], list(T.EXCUSES)[:43])           # Qawaid368.RULES, then the v370 block's eight
        self.assertTrue(all(r.id.endswith("370") for r in reg.excuses[43:]))

    def test_every_rule_carries_the_pages_citation(self):
        reg = Registry.default()
        for r in reg.checks:                       # the base rules: the ledger's own statement and its grammar note (the page cites no book line)
            self.assertTrue(r.citation.statement and r.citation.note and r.trigger, r.id)
            self.assertEqual(r.citation.statement, T.RULES[r.id]["ar"])
        for r in reg.extras:
            self.assertEqual(list(r.citation.sources), T.EXTRA[r.id]["cite"])
            self.assertEqual(r.trigger, T.EXTRA[r.id]["gate"])
        for r in reg.excuses:
            self.assertEqual(list(r.citation.sources), T.EXCUSES[r.id]["cite"])
            self.assertTrue(r.citation.sources and r.trigger and r.clauses(), r.id)
        for r in reg.feeders:                      # (book, the quote verbatim, the printed page)
            self.assertTrue(all(len(c) == 3 and isinstance(c[2], int) for c in r.citation.sources), r.id)
        mughni = reg.get("qadFil").citation.sources[0]
        self.assertEqual((mughni[0], mughni[2]), ("mughni", 227))

    def test_the_cascade_is_sorted_by_the_pages_order(self):
        reg = Registry.default()
        jarr = [x.id for _, x in reg.cascade("jarr")]
        self.assertEqual(jarr[:9], ["waqf", "hikJoin", "khala", "hattaRaf", "mudhRaf", "hikVerb", "mamnuFatha", "hikNahw", "hikNahw"])
        self.assertEqual(jarr[9:], ["hikHarf370", "hikKaf370", "bare370"])               # the v370 block comes last
        self.assertEqual(len({c.rank for x in reg.excuses for c in x.clauses()}), 84)


class TestThePagesOwnSets(unittest.TestCase):
    def test_every_seeded_wrong_sentence_is_caught(self):
        seeds = [r for r in RECS if r["id"].startswith("seed ")]
        self.assertEqual([r["text"] for r in seeds], [s["ar"] for s in CHECKER.seeds()])
        self.assertEqual(len(seeds), 52)
        for r in seeds:
            self.assertIn(r["seed"], [c.rule for c in audit(r).alarms], r["text"])

    def test_every_book_control_is_silent(self):
        ctl = [r for r in RECS if r["id"].startswith("control")]
        self.assertEqual([r["text"] for r in ctl], CHECKER.controls())
        self.assertEqual(len(ctl), 37)   # 35 + the two of v371-K: «إِنَّا لِلَّهِ …», «لِلَّهِ لَا يُؤَخَّرُ الْأَجَلُ» (the Name behind its lām is no diptote)
        for r in ctl:
            self.assertEqual([c.rule for c in audit(r).alarms], [], r["text"])

    def test_the_ledger_is_the_pages_line_for_line(self):
        lines = 0
        for r in RECS:
            mine = [norm(c) for c in audit(r).as_page()]
            self.assertEqual(mine, [norm(c) for c in r["audit"]["checks"]], r["text"])
            lines += len(mine)
        self.assertGreaterEqual(lines, 200)

    def test_the_twins_under_the_audit_answer_as_the_page(self):
        for r in RECS:
            eng = RecordedEngines(r, LAWS, CASE, SIGN)
            for i, pc in enumerate(r["claims"]):
                self.assertEqual(eng.claim(i).k, (pc or {}).get("k"), (r["text"], i))
            s = CHECKER.reading(sentence_of(r), eng)
            self.assertEqual([s.fused(w) for w in s.words], r["fused"], r["text"])
            CHECKER.audit(sentence_of(r), eng)
            self.assertEqual(eng.sign_differs, [], r["text"])

    def test_a_question_the_page_never_asked_is_an_error_not_a_guess(self):
        rec = dict(next(r for r in RECS if r["text"] == "يَا عَبْدُ اللهِ"), log={})
        with self.assertRaises(OracleMiss):
            audit(rec)


class TestBaseAudit(unittest.TestCase):
    """QawaidEngine.audit — the ledger rules read against the case claims."""

    S = words(V("ذَهَبْتُ", enc="ت"), P("إِلَى", "jarr"), N("الْمَدْرَسَةُ", afterJarr=True))

    def test_a_settled_claim_breaks_the_rule_and_silence_never_does(self):
        a = CHECKER.audit(self.S, GivenEngines(claims={2: "raf"}))
        self.assertEqual([(c.rule, c.i, c.w, c.said, c.want, c.verdict) for c in a.alarms], [("jarr", 2, "الْمَدْرَسَةُ", "raf", "jarr", Verdict.ALARM)])
        self.assertEqual(CHECKER.audit(self.S, GivenEngines(claims={2: "jarr"})).alarms, ())
        self.assertEqual(CHECKER.audit(self.S, GivenEngines()).alarms, ())                  # no claim: missing evidence is not contrary evidence
        self.assertEqual(CHECKER.audit(self.S, GivenEngines(claims={2: "mabni"})).alarms, ())
        self.assertFalse(CaseClaim("mabni").settled or CaseClaim(None).settled)
        self.assertTrue(CaseClaim("raf").settled)

    def test_a_rule_judges_a_sentence_alone(self):
        rule = Jarr()
        s = CHECKER.reading(self.S, GivenEngines(claims={2: "raf"}))
        v = rule.judge(s)
        self.assertEqual((v.verdict, [f.w for f in v.findings]), (Verdict.ALARM, ["الْمَدْرَسَةُ"]))
        self.assertEqual(rule.judge(CHECKER.reading(self.S, GivenEngines(claims={2: "jarr"}))).verdict, Verdict.KEPT)
        self.assertEqual(rule.judge(CHECKER.reading(words(V("ذَهَبَ"), N("زَيْدٌ")), GivenEngines())).verdict, Verdict.SILENT)

    def test_the_mood_under_its_governor_and_the_five_verbs(self):
        s = words(P("لَمْ", "jazm"), V("يَكْتُبُ", "mudari"), N("زَيْدٌ"))
        self.assertEqual([(c.rule, c.more["by"]) for c in CHECKER.audit(s, GivenEngines(claims={1: "raf"})).alarms], [("jazm", 0)])
        s5 = words(P("لَنْ", "nasb-verb"), V("يَذْهَبُونَ", "mudari"))
        self.assertEqual([c.rule for c in CHECKER.audit(s5, GivenEngines(claims={1: "raf"})).alarms], ["afalKhamsa"])
        past = words(P("لَمَّا", "jazm"), V("ذَهَبَ"))                                       # لَمَّا + māḍī: no iʿrāb to keep
        self.assertEqual(CHECKER.audit(past, GivenEngines(claims={1: "nasb"})).checks, ())

    def test_the_condition_frame_reads_the_frame_engine(self):
        s = words(P("إِنْ", "shart"), V("تَدْرُسُ", "mudari"), V("تَنْجَحُ", "mudari"))
        eng = GivenEngines(claims={1: "raf", 2: "raf"}, frames=[Frame("in", 1, 2)])
        self.assertEqual([(c.rule, c.i) for c in CHECKER.audit(s, eng).alarms], [("shart", 1), ("shart", 2)])
        self.assertEqual(CHECKER.audit(s, GivenEngines(claims={1: "raf", 2: "raf"})).alarms, ())   # no frame, no rule

    def test_the_ledger_keeps_the_pages_order_of_sections(self):
        s = words(P("يَا", "nida"), N("زَيْدٌ"), V("ذَهَبْتُ", enc="ت"), P("إِلَى", "jarr"), N("الْمَدْرَسَةُ", afterJarr=True))
        eng = GivenEngines(claims={1: "raf", 4: "raf"}, nida={"يَا زَيْدٌ ذَهَبْتُ": NidaVerdict(False, "tanwin")})
        self.assertEqual([c.rule for c in CHECKER.audit(s, eng).checks], ["jarr", "munada"])       # § 1 before § 10, whatever the words' order


class TestExtraChecks(unittest.TestCase):
    """Qawaid368.EXTRA — the wrong sentences the audit let pass."""

    def test_the_five_nouns_by_seat(self):
        a = CHECKER.audit(words(V("رَأَيْتُ", enc="ت"), N("أَبُوكَ", enc="ك")), GivenEngines())
        self.assertEqual([(c.rule, c.source, c.family, c.said, c.want) for c in a.alarms], [("khamsa", "khamsaSeat", "extra368", "raf", "nasb")])
        self.assertEqual(CHECKER.audit(words(V("رَأَيْتُ", enc="ت"), N("أَبَاكَ", enc="ك")), GivenEngines()).alarms, ())

    def test_lam_before_a_kept_weak_letter(self):
        bad = words(P("لَمْ", "jazm"), V("يَدْعُو", "mudari", root="د ع و"), N("زَيْدٌ"))
        self.assertEqual([c.source for c in CHECKER.audit(bad, GivenEngines()).alarms], ["jazmNaqis"])
        good = words(P("لَمْ", "jazm"), V("يَدْعُ", "mudari", root="د ع و"), N("زَيْدٌ"))
        self.assertEqual(CHECKER.audit(good, GivenEngines()).alarms, ())

    def test_an_extra_alarm_is_not_reviewed_and_not_doubled(self):
        s = words(P("لَا", "nafy"), N("رَجُلٍ"), P("فِي", "jarr"), N("الدَّارِ", afterJarr=True))
        a = CHECKER.audit(s, GivenEngines(claims={3: "jarr"}))
        self.assertEqual([(c.rule, c.source, c.excused) for c in a.alarms], [("laJins", "laJarr", None)])


class TestExcuses(unittest.TestCase):
    """Qawaid368.review — a cited rule of the books withdraws an alarm."""

    def by_text(self, text):
        return audit(next(r for r in RECS if r["text"] == text))

    def test_the_review_on_the_pages_record(self):
        for text, excuse in (("لَمْ وَزَيْدٌ يَذْهَبُ", "hikJoin"), ("أَشْهَدُ أَنْ يَقُومُ زَيْدٌ لَكُمْ", "mukhaffafa"),
                             ("إِنْ زَيْدٌ قَائِمٌ يَقُومُ عَمْرٌو", "shartFrame"), ("فَإِنَّ زَيْدًا إِنْ يَقُومُ يَنْجَحْ", "jawabInna"),
                             ("إِنْ يُقَالُ يَجُوزُ", "maqul"), ("كَانَ رِيحًا شَدِيدَةً", "kanaNaat")):
            a = self.by_text(text)
            self.assertIn(excuse, [c.excused for c in a.excused], text)
            self.assertTrue(all(c.ok and c.verdict is Verdict.EXCUSED for c in a.excused))

    def test_a_joined_word_after_a_jarr_letter_is_a_word_named(self):
        s = words(P("مِنْ", "jarr"), N("وَإِلَى", afterJarr=True, seg=["و", "إلى"]))
        a = CHECKER.audit(s, GivenEngines(claims={1: "raf"}))
        self.assertEqual([(c.rule, c.excused, c.verdict) for c in a.checks], [("jarr", "hikJoin", Verdict.EXCUSED)])
        self.assertEqual(a.alarms, ())
        cite = CHECKER.registry.get("hikJoin").citation
        self.assertIn("Kāfiya 29:s6", cite.sources[0])

    def test_the_learners_error_stays_an_alarm(self):
        s = words(N("زَيْدٌ"), N("كَالْأَسَدُ", seg=["ك", "الأسد"]))
        a = CHECKER.audit(s, GivenEngines(claims={0: "raf", 1: "raf"}))
        self.assertEqual([(c.rule, c.excused) for c in a.alarms], [("jarr", None)])

    def test_an_excuse_is_added_by_writing_a_class(self):
        class AlwaysOnFriday(Excuse):
            id = "alwaysOnFriday"

            @property
            def citation(self):
                from qissa_core.core_grammar.nahw.qawaid import Citation
                return Citation(sources=("a test",), gate="every jarr alarm")

            @clause(1005, "jarr")              # before «waqf» (1010): the first to be asked
            def any_jarr_alarm(self, a):
                return a.off

        reg = Registry.default().register(AlwaysOnFriday())
        self.assertEqual(reg.cascade("jarr")[0][1].id, "alwaysOnFriday")
        s = words(N("زَيْدٌ"), N("كَالْأَسَدُ", seg=["ك", "الأسد"]))
        a = QawaidChecker(reg).audit(s, GivenEngines(claims={0: "raf", 1: "raf"}))
        self.assertEqual([c.excused for c in a.excused], ["alwaysOnFriday"])
        self.assertEqual(len(Registry.default().excuses), 51)                              # the default registry is not touched
        self.assertTrue(reg.problems())                                                     # …and the page's tables do not know it

    def test_the_named_page_behaviour_behind_the_switch(self):
        """«niswa»: the page tests the heavy nūn «ـنَّ» on a reading from which the shadda is already gone — the arm never holds.
        page_compat (default) reproduces it; page_compat=False reads what the excuse's own gate says."""
        self.assertEqual([c.compat for c in Niswa().clauses()], ["shadda-stripped"])
        s = words(P("لَنْ", "nasb-verb"), V("يَضْرِبُنَّ", "mudari"))
        eng = lambda: GivenEngines(claims={1: "raf"}, decision=Decision(("", ""), (frozenset(), frozenset())))   # noqa: E731
        self.assertEqual([c.rule for c in QawaidChecker().audit(s, eng()).alarms], ["nasbVerb"])
        off = QawaidChecker(page_compat=False).audit(s, eng())
        self.assertEqual([(c.rule, c.excused) for c in off.checks], [("nasbVerb", "niswa")])


class TestFeederChecks(unittest.TestCase):
    """Qawaid371 — Mughnī's and the Lāmiyya's rulings; never excused."""

    def test_the_mudari_only_letters(self):
        for governor, pk in (("لَمْ", "jazm"), ("لَنْ", "nasb-verb"), ("سَوْفَ", "tanfis")):
            a = CHECKER.audit(words(P(governor, pk), V("ذَهَبَ"), N("زَيْدٌ")), GivenEngines())
            self.assertEqual([(c.rule, c.i, c.family, c.want) for c in a.alarms], [("mudariOnly", 1, "feeders371", "mudari")], governor)
        ok = CHECKER.audit(words(P("لَمْ", "jazm"), V("يَذْهَبْ", "majzum")), GivenEngines(claims={1: "jazm"}))
        self.assertEqual(ok.alarms, ())

    def test_qad_before_what_it_does_not_enter(self):
        a = CHECKER.audit(words(P("قَدْ", "qad"), P("لَمْ", "jazm"), V("يَذْهَبْ", "majzum")), GivenEngines(claims={2: "jazm"}))
        self.assertEqual([(c.rule, c.w) for c in a.alarms], [("qadFil", "لَمْ")])
        self.assertEqual(CHECKER.audit(words(P("قَدْ", "qad"), V("قَامَتِ"), N("الصَّلَاةُ")), GivenEngines()).alarms, ())

    def test_the_passive_with_a_moved_alif_names_the_books_form(self):
        a = CHECKER.audit(words(V("بِاعَ", "majhulMazi"), N("الثَّوْبُ")), GivenEngines())
        self.assertEqual([(c.rule, c.want) for c in a.alarms], [("majhulAlif", "بِيعَ")])
        cite = CHECKER.registry.get("majhulAlif").citation.sources
        self.assertEqual((cite[0][0], cite[0][2]), ("lamiyya", 131))

    def test_no_feeder_check_speaks_in_a_sentence_about_grammar(self):
        s = words(N("حَرْفُ"), P("لَمْ", "jazm"), V("ذَهَبَ"))
        self.assertEqual(CHECKER.audit(s, GivenEngines()).alarms, ())


class TestNoState(unittest.TestCase):
    def test_two_audits_of_one_sentence_are_one_ledger(self):
        r = next(x for x in RECS if x["id"] == "seed 0")
        self.assertEqual(audit(r).as_page(), audit(r).as_page())
        self.assertEqual(audit(r, QawaidChecker()).as_page(), audit(r).as_page())

    def test_the_kinds_of_rule(self):
        reg = Registry.default()
        self.assertTrue(all(isinstance(r, Check) and not isinstance(r, ExtraCheck) for r in reg.checks))
        self.assertTrue(all(isinstance(r, ExtraCheck) and not isinstance(r, FeederCheck) for r in reg.extras))
        self.assertTrue(all(isinstance(r, FeederCheck) for r in reg.feeders))
        self.assertTrue(all(isinstance(r, Excuse) for r in reg.excuses))
        self.assertEqual(SignClass("mamnu", "afʿal").cls, "mamnu")
        self.assertEqual(LexEntry("propn", "زَيْد").pos, "propn")


if __name__ == "__main__":
    unittest.main()
