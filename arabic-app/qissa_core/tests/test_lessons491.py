"""(v491-EMB) the sittings of content/lessons491.json: tools/lessons491.py finds nothing in them, and it refuses each planted fault."""
import copy, importlib.util, json, pathlib, unittest
R = pathlib.Path(__file__).resolve().parents[2]
_s = importlib.util.spec_from_file_location("lessons491", R / "tools/lessons491.py"); L = importlib.util.module_from_spec(_s); _s.loader.exec_module(L)


class Lessons491(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.D = json.loads((R / "content/lessons491.json").read_text(encoding="utf-8"))

    def refused(self, plant, says):
        d = copy.deepcopy(self.D); plant(d["units"][0]["sittings"], d); bad = L.check(d)[1]
        self.assertTrue(any(says in b for b in bad), f"not refused ({says}): {bad[:3]}")

    def test_the_file_is_clean(self):
        d, bad, asked = L.check(); self.assertEqual(bad, []); self.assertGreaterEqual(asked, 14)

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
