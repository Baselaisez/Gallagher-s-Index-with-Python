"""(v491-EMB) the sittings of content/lessons491.json: tools/lessons491.py finds nothing in them, and it refuses each planted fault."""
import copy, importlib.util, json, pathlib, unittest
R = pathlib.Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("lessons491", R / "tools/lessons491.py"); L = importlib.util.module_from_spec(_s); _s.loader.exec_module(L)


from qissa_core.core_grammar.sarf.tasrif import Conjugator

class Lessons491(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.D = json.loads((R / "content/lessons491.json").read_text(encoding="utf-8"))

    def refused(self, plant, says):
        d = copy.deepcopy(self.D); plant(d["units"][0]["sittings"], d); bad = L.check(d)[1]
        self.assertTrue(any(says in b for b in bad), f"not refused ({says}): {bad[:3]}")

    def test_the_file_is_clean(self):
        d, bad, asked = L.check(); self.assertEqual(bad, []); self.assertGreaterEqual(asked, 14)

    # (v493-EMS) the commands, the persons, the tales of our own and the line to be found
    def of(self, d, id): return next(s for u in d["units"] for s in u["sittings"] if s["id"] == id)

    def test_a_tale_of_ours_with_a_wrong_verb(self):
        def p(s, d): next(w for w in d["tales"]["tas"]["parts"][0][4]["w"] if w.get("v"))["s"] = "جَاءُوا"
        self.refused(p, "is not the m0 of")
        def q(s, d): next(w for w in d["tales"]["tas"]["parts"][0][5]["w"] if w["s"] == "فَجَلَسُوا").pop("en")
        self.refused(q, "without a meaning")
        def n(s, d): next(w for w in d["tales"]["kapi"]["parts"][1][0]["w"] if w["s"] == "تَجْلِسُ").pop("v")
        self.refused(n, "names no cell")

    def test_a_form_of_two_persons_without_its_pronoun(self):
        def p(s, d): self.of(d, "z3")["qs"][1]["ar"].pop(0)
        self.refused(p, "said of two persons")

    def test_a_line_without_todays_form(self):
        def p(s, d): self.of(d, "e6")["find"]["want"] = ["nahy"]
        self.refused(p, "today's form does not stand")
        def v(s, d): self.of(d, "e6")["find"]["at"] = {"st": "al-amana-wa-al-khashaba", "ch": 1, "sen": "s1", "from": 0, "to": 1}
        self.refused(v, "is a verse")
        def o(s, d): self.of(d, "m1")["find"]["at"] = {"st": "@tas", "ch": 1, "sen": "s5", "from": 0, "to": 3}
        self.refused(o, "no line of the shelf")
        def g(s, d): del self.of(d, "e1")["find"]
        self.refused(g, "no find")

    def test_idhan_before_a_present_verb(self):   # it would be «إِذَنْ نَفْتَحَ»
        def p(s, d): w = d["tales"]["kapi"]["parts"][4][4]["w"]; w[next(i for i, x in enumerate(w) if x["s"] == "نَفْتَحُ") - 1]["s"] = "إِذَنْ"
        self.refused(p, "would be manṣūb")

    def test_the_meanings_in_a_line_to_be_found(self):
        def p(s, d): self.of(d, "z5")["find"]["ask"]["tr"] = "Muallim kendini anlatıyor: «ben». O kelimeye dokun."
        self.refused(p, "the question asks for «ben»")
        def g(s, d): self.of(d, "m1")["find"]["gl"]["ثَانِيَةً"]["en"] = "second (ordinal"
        self.refused(g, "is no meaning of")
        def n(s, d): self.of(d, "z2")["find"]["gl"]["رِيحٌ"] = {"tr": "rüzgâr", "en": "wind"}
        self.refused(n, "which is not in the line")
        w = {w[0]: w[1:] for w in L.line_words(self.of(self.D, "z2")["find"])}; self.assertEqual(w["الرِّيحُ"], ["rüzgâr", "the wind"])

    def test_no_meaning_on_the_page_is_cut(self):   # «second (ordinal; the second)» was cut at the sign inside the brackets
        R = L.resolved(L.take(self.D)); n = 0
        for s in (s for u in R["units"] for s in u["sittings"]):
            for w in [w for z in s["tale"]["sens"] for w in z["w"]] + s["find"]["w"]:
                for g in w[1:]: n += 1; self.assertTrue(g and g.count("(") == g.count(")"), (s["id"], w))
            t = s.get("table")
            if t: self.assertEqual(len(t["say"]), len(t["rows"])); self.assertEqual(len({tuple(x) for x in t["say"]}), len(t["rows"]), s["id"]); self.assertTrue(all(all(x) for x in t["say"]))   # beside every empty place stands what to say, no two alike
        self.assertGreater(n, 500)

    def test_the_whose_question(self):
        def p(s, d): q = next(q for q in self.of(d, "m1")["qs"] if q["k"] == "kim"); q["right"] = (q["right"] + 1) % 3
        self.refused(p, "`right` says")

    def test_the_fourteen_persons_are_the_engines(self):
        for r, b in (("ن ص ر", 1), ("ج ل س", 2), ("ف ت ح", 3), ("ش ر ب", 4)):
            c = L.cells(r, b); e = Conjugator().conjugate(r, "I", b)
            self.assertEqual([c[f"m{i}"] for i in L.PERS], [x for i, x in enumerate(e["mazi"]) if i != 10]); self.assertEqual(e["mazi"][10], e["mazi"][7])
            self.assertEqual([c[f"z{i}"] for i in L.PERS], [x for i, x in enumerate(e["mudari"]) if i != 10]); self.assertEqual(e["mudari"][10], e["mudari"][7])
            self.assertEqual((c["liya"], c["amr"], c["majzum2"]), ("لِ" + e["majzum"], e["amr"][0], e["majzum2"]))

    def test_the_stories_after_the_road(self):   # counted, free, level 1 and 2, the richest first, never İzhâr
        n = L.rich(self.D); self.assertGreater(len(n), 40); self.assertTrue(all(l in (1, 2) and c > 0 for _, l, c in n))
        for l in (1, 2): x = [c for _, m, c in n if m == l]; self.assertEqual(x, sorted(x, reverse=True))

    def test_a_wrong_form(self):
        def p(s, d): s[0]["rule"]["ar"][1]["s"] = "نَاصَرٌ"
        self.refused(p, "is not the fail of")

    def test_two_right_options(self):
        def p(s, d): s[0]["qs"][0]["opts"][0] = {"root": "ف ت ح", "bab": 3, "cell": "fail", "end": "un", "s": "فَاتِحٌ"}
        self.refused(p, "2 right options")

    def test_no_right_option(self):
        def p(s, d): s[0]["qs"][0]["opts"].pop(1)
        self.refused(p, "0 right options")

    def test_a_form_not_yet_shown(self):
        def p(s, d): s[0]["qs"][0]["opts"][2] = {"root": "ن ص ر", "bab": 1, "cell": "mansub", "s": "يَنْصُرَ"}
        self.refused(p, "يَنْصُرَ was not shown before")

    def test_a_new_root_without_its_verb(self):
        def p(s, d): del s[0]["qs"][3]["base"]
        self.refused(p, "قَاطِعٌ was not shown before")

    def test_a_verse(self):
        def p(s, d): s[0]["qs"][1]["ar"] = [{"st": "al-amana-wa-al-khashaba", "ch": 1, "sen": "s1", "from": 0, "to": 1}]
        self.refused(p, "is a verse")

    def test_a_tale_nobody_read_for_verses(self):
        def p(s, d): L.verses(); s[0]["qs"][1]["ar"] = [{"st": "no-such-tale", "ch": 1, "sen": "s1", "from": 0, "to": 1}]
        self.refused(p, "no sentence")

    def test_tokens_that_do_not_exist(self):
        def p(s, d): s[0]["qs"][1]["ar"][0]["to"] = 40
        self.refused(p, "no tokens")

    def test_a_text_too_long(self):
        def p(s, d): s[0]["rule"]["tr"] += " çok uzun" * 20
        self.refused(p, "words before the learner acts (tr)")

    def test_a_missing_language(self):
        def p(s, d): del s[0]["qs"][2]["hint"]["en"]
        self.refused(p, "a language is missing")
        def e(s, d): s[1]["hook"]["tr"] = " "
        self.refused(e, "a language is missing")

    def test_the_review_mark(self):
        def p(s, d): d["review"] = "reviewed"
        self.refused(p, "pending-scholarly-review")

    def test_the_later_proofs_need_other_words(self):   # (v492-ILK) made from `more`: every sitting has at least ten verbs that stand nowhere in it
        def p(s, d): d["more"]["verbs"] = d["more"]["verbs"][:12]
        self.refused(p, "other verbs for «fail»")
        def f(s, d): d["more"]["focus"]["e1"] = ["lan"]
        self.refused(f, "a proof on a form that was not shown")

    def test_a_verb_without_all_its_meanings(self):
        def p(s, d): d["more"]["verbs"][0]["tr"][3] = ""
        self.refused(p, "a meaning is missing")
        def q(s, d): d["more"]["verbs"][0]["tr"][3] = d["more"]["verbs"][0]["tr"][1]
        self.refused(q, "two meanings read the same")
        def n(s, d): d["more"]["verbs"] = [v for v in d["more"]["verbs"] if v["root"] != "ق ط ع"]
        self.refused(n, "without meanings")

    def test_a_line_about_a_form(self):
        def p(s, d): del d["more"]["why"]["lan"]
        self.refused(p, "a form without its line")
        def a(s, d): d["more"]["hint"]["fail"]["tr"] = "Cevap قَاطِعٌ."
        self.refused(a, "it writes an answer")

    def test_a_hint_that_answers(self):
        def p(s, d): s[0]["qs"][0]["hint"]["tr"] = "Cevap نَاصِرٌ."
        self.refused(p, "the hint writes the answer")


if __name__ == "__main__":
    unittest.main()
