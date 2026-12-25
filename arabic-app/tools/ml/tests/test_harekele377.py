# -*- coding: utf-8 -*-
"""(v377-ML) the model beside the page: sinav.listed (the page's list for an open word) and its twin in web/ft_web.js, on made-up words and probabilities."""
import json, pathlib, random, shutil, subprocess, sys, unittest

ML = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ML))
import ft_final_test as FT, sinav as X, tashkil_silver as TS   # noqa: E402

D = FT.LAB["diac"]


def probs(form, p=.9, second=None, q=.05):
    """letters' probabilities that write `form`; `second`'s mark gets q where it differs"""
    b, c = X.stem(form + "ا"); s = X.stem(second + "ا")[1] if second else c; out = []
    for x, y in zip(c, s):
        v = [(1 - p - (q if x != y else 0)) / len(D)] * len(D); v[D.index(x)] = p
        if x != y: v[D.index(y)] = q
        out.append(v)
    return out


class Listed(unittest.TestCase):
    def one(self, p, of, t=X.CLOSE): return X.listed(["يطالب"], [p], [of], t)[0]
    def test_a_close_reading_of_the_page_is_taken_and_the_ending_stays_the_models(self):
        p = probs("يَطَالِبُ", .6, "يُطَالِبُ", .3); self.assertEqual(self.one(p, None), "يَطَالِبُ"); self.assertEqual(self.one(p, ["يُطَالِبِ"]), "يُطَالِبُ")
    def test_a_far_reading_leaves_the_model_free(self):
        p = probs("يَطَالِبُ", .97, "يُطَالِبُ", .005); self.assertEqual(self.one(p, ["يُطَالِبُ"]), "يَطَالِبُ"); self.assertEqual(self.one(p, ["يُطَالِبُ"], 99), "يُطَالِبُ")
    def test_a_list_of_other_letters_or_without_vowels_says_nothing(self):
        p = probs("يُطَالِبُ"); self.assertEqual(self.one(p, ["يطالب", "مُطَالِبٌ"]), "يُطَالِبُ")
    @unittest.skipUnless(shutil.which("node"), "node is not here")
    def test_the_page_does_the_same(self):
        R = random.Random(377); W = ["يُطَالِبُ", "قَاضِيًا", "الشَّمْسِ", "بَيْنَ", "مُدًى", "عَلِمَ", "كَتَّبَ", "وَ"]; words, pr, of = [], [], []
        for _ in range(300):
            w = R.choice(W); b = X.bare(w); q = [[R.random() ** 6 for _ in D] for _ in b]; words.append(b); pr.append([[x / sum(v) for x in v] for v in q])
            of.append(R.choice([None, [w], [w, "".join(c + R.choice(["َ", "ُ", "ِ", "ْ", ""]) for c in b)]]))
        js = "const F=require(%s),r=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(F.forms(r.w,r.p,r.d,1,r.o,3.5).map(x=>[x.f,F.dress(x.f)])))" % json.dumps(str(ML / "web/ft_web.js"))
        o = subprocess.run(["node", "-e", js], input=json.dumps(dict(w=words, p=pr, d=D, o=of)), capture_output=True, text=True, check=True); got = json.loads(o.stdout); want = X.listed(words, pr, of, 3.5)
        self.assertEqual([g[0] for g in got], want); self.assertEqual([g[1] for g in got], [TS.dress(w) for w in want]); self.assertNotEqual(want, X.listed(words, pr, [None] * 300))


FR = "-auiAUI="


class Counted(unittest.TestCase):
    """idea W: the books' count beside the student (sinav.counted), its list (books377) and their twins on the page"""
    def one(self, p, E, w="يطالب"): return X.listed([w], [p], [None], counts=[E])[0]
    def test_the_books_decide_where_the_model_doubts(self):
        p = probs("يَطَالِبُ", .6, "يُطَالِبُ", .3); self.assertEqual(self.one(p, [("ua-i-", 0, 400), ("aa-i-", 0, 2)]), "يُطَالِبُ"); self.assertEqual(self.one(p, None), "يَطَالِبُ")
    def test_a_sure_model_is_not_overruled(self):
        p = probs("يَطَالِبُ", .9999, "يُطَالِبُ", .00001); self.assertEqual(self.one(p, [("ua-i-", 0, 40), ("aa-i-", 0, 2)]), "يَطَالِبُ")
    def test_the_slot_speaks_before_the_whole(self):
        p = probs("يَطَالِبُ", .5, "يُطَالِبُ", .45); E = [("aa-i-", 0, 300), ("ua-i-", 60, 100)]; self.assertEqual(self.one(p, E), "يُطَالِبُ"); self.assertEqual(self.one(p, [(f, 0, n) for f, _, n in E]), "يَطَالِبُ")
    def test_the_endings_stay_the_models(self):
        self.assertEqual(self.one(probs("قَوْلِهِ", .5), [("a--u", 0, 900), ("a---", 0, 900)], "قوله"), "قَولِهِ"); self.assertEqual(self.one(probs("كَتَابًا", .5, "كِتَابًا", .4), [("ia---", 0, 900)], "كتابا"), "كِتَابًا")
    def test_a_frame_of_another_length_says_nothing(self):
        p = probs("يَطَالِبُ", .6, "يُطَالِبُ", .3); self.assertEqual(self.one(p, [("ua-i", 0, 400)]), "يَطَالِبُ")
    @unittest.skipUnless(shutil.which("node"), "node is not here")
    def test_the_page_does_the_same(self):
        R = random.Random(378); W = ["يطالب", "قاضيا", "قوله", "بينهما", "مدى", "علم", "كتابها", "كانا", "به"]; words, pr, ct, of = [], [], [], []
        for _ in range(600):
            b = R.choice(W); q = [[.001 + R.random() ** 6 for _ in D] for _ in b]; words.append(b); pr.append([[x / sum(v) for x in v] for v in q]); of.append(None)
            ct.append(R.choice([None] + [[["".join(R.choice(FR) for _ in b), R.choice([0, 0, 1.4, 90]), R.choice([1, 2.8, 64, 1000])] for _ in range(R.randint(1, 4))]] * 5))
        js = "const F=require(%s),r=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(F.forms(r.w,r.p,r.d,1,r.o,3.5,r.c).map(x=>x.f)))" % json.dumps(str(ML / "web/ft_web.js"))
        o = subprocess.run(["node", "-e", js], input=json.dumps(dict(w=words, p=pr, d=D, o=of, c=ct)), capture_output=True, text=True, check=True); want = X.listed(words, pr, of, counts=ct)
        self.assertEqual(json.loads(o.stdout), want); self.assertNotEqual(want, X.listed(words, pr, of))


class List(unittest.TestCase):
    def table(self):
        R = random.Random(379); L = {}
        for _ in range(900):
            w = "".join(R.choice("ابتجدلمنويىآة") for _ in range(R.randint(2, 7))); L[w] = " ".join("%s.%s%s" % (f, R.choice("8adk"), "".join(R.choice("abcdBC") + R.choice("69e") for _ in range(R.randint(0, 3)))) for f in {"".join(R.choice(FR + "-----") for _ in w) for _ in range(R.randint(1, 3))})
        for w in list(L)[:300]: L["و" + w] = " ".join("a" + x for x in L[w].split(" "))
        return "\n".join(w + "\t" + L[w] for w in sorted(L))
    def test_the_file_unpacks_to_what_was_kept_on_both_sides(self):
        import books377 as B
        S = B.select(self.table()); t = B.squeeze(S); self.assertEqual(B.unsqueeze(t), B.text(S)); self.assertGreater(len(S), 500)
        if not shutil.which("node"): return
        p = (ML.parents[1] / "prototype/reader.html").read_text(encoding="utf-8"); i = p.index("const Kutub377 = {"); js = p[i:p.index("\n};\n", i) + 4] + "const z=require('zlib');Kutub377.take(z.gzipSync(require('fs').readFileSync(0))).then(()=>process.stdout.write(Kutub377.t))"
        self.assertEqual(subprocess.run(["node", "-e", js], input=t, capture_output=True, text=True, check=True).stdout, B.text(S))
    def test_a_word_with_waw_is_kept_only_when_it_differs(self):
        import books377 as B
        S = B.select("علم\tai-.k i--.k\nوعلم\taai-.h\nوقال\ta---.k\nوكتب\taaa-.k\nكتب\tuu-.k"); self.assertEqual(sorted(S), ["علم", "كتب", "وقال", "وكتب"])


if __name__ == "__main__": unittest.main()
