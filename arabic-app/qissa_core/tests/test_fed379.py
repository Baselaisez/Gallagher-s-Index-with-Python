"""(v379-FED) the reader of al-ʿAynī's and al-Farīd's iʿrāb statements, and the rows it wrote. The wrong readings found by hand stay found."""
import json, pathlib, sys, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "eval"))
import iarab379 as M      # noqa: E402

class Reads(unittest.TestCase):
    def role(self, s, ctx=None): return (M.reads(s, ctx) or {}).get("role")
    def test_offices(self):
        for s, r in ((": مفعولها، والجملة فعل الشرط", "maful"), (" بالرفع فاعله، قوله:", "fail"), (" بالجر عطف على الضيفن", "atf"), ("؛ نصب على الظرف", "zarf"), (": نصب على التعليل", "lah"), (" رفع بالابتداء، وخبره", "mubtada")): self.assertEqual(self.role(s), r, s)
    def test_what_is_not_there(self): self.assertIsNone(self.role(" المفعول محذوف. أي: فقويناهما بثالث"))
    def test_khabar_needs_its_topic(self):
        self.assertIsNone(self.role(": خبره")); self.assertEqual(self.role(": خبره", "mub"), "khabar"); self.assertEqual(self.role(": خبره", "inna"), "khabarInna")
    def test_dual_is_not_jarr(self): self.assertNotEqual(M.shown_case("اِثْنَيْنِ"), "jarr")
    def test_subject_or_governor(self): self.assertEqual([x[2] for x in M.subjects('قوله: "زيدًا": مفعول لقوله: "ضربت"، و "عمرو": فاعله')], ["زيدًا", "عمرو"])

class Rows(unittest.TestCase):
    def rows(self, b): return [json.loads(l) for l in (ROOT / ("content/eval/iarab379_%s_train.jsonl" % b)).read_text(encoding="utf-8").splitlines()]
    def test_form(self):
        for b in ("ayni", "farid"):
            for r in self.rows(b):
                ws = r["text"].split(); self.assertEqual([w["w"] for w in r["words"]], ws); self.assertEqual(r["split"], "train")
                for w in r["words"]:
                    self.assertFalse(w.get("role") and w.get("alt"), (r["id"], w))
                    if w.get("alt"): self.assertNotIn("case", w)
                    if w.get("role") or w.get("alt"): self.assertTrue(w["src"][0]["page"] and w["src"][0]["phrase"])
                    for k in ("gov", "of"):
                        if "i" in (w.get(k) or {}): self.assertEqual(ws[w[k]["i"]], w[k]["w"])
                    if w.get("gov") and "كأ" in M.C.bare(w["gov"]["w"]) and w["role"].startswith("ism"): self.assertEqual((w["role"], w["case"]), ("ismInna", "nasb"))
    def test_quran_is_the_projects_text(self):
        V = {}
        for l in (ROOT / "content/eval/roles_train.jsonl").read_text(encoding="utf-8").splitlines():
            r = json.loads(l); V[(r["sura"], r["aya"])] = r["text"]
        for r in self.rows("farid"): self.assertEqual(r["text"].split(), V[(r["sura"], r["aya"])].split())

class Notes(unittest.TestCase):
    def test_the_books_words_and_the_examples_stand(self):
        import notes379
        self.assertEqual(notes379.check(), [])
    def test_every_story_example_stands_in_its_story(self):
        """Stories are rewritten and split anew, and the notes that quote them are not told: on 2026-12-23 58 quotations of 43 notes stood in no story any more."""
        import notes379 as N
        W = {"s": {(1, "s1"): N.bare("وَالْجُبْنُ فِي فَمِهِ").split(), (1, "s2"): N.bare("نَظَرَ الرَّجُلُ").split()}}; e = lambda ar, sn=None, st="s": N.astray({"ar": ar, "sentence": sn, "sourceStory": st}, W)
        self.assertIsNone(e("الْجُبْنُ فِي فَمِهِ", "s1")); self.assertIsNone(e("الْجُبْنُ — نَظَرَ «الرَّجُلُ» (أَيْ: رَأَى)", "s2")); self.assertEqual(e("نَظَرَ الرَّجُلُ", "s1"), "not in the sentence it names")
        self.assertEqual(e("الْجُبْنُ — سَقَطَ الْجُبْنُ"), "not in the story: سَقَطَ الْجُبْنُ"); self.assertEqual(e("الْجُبْنُ", None, "gone"), "no such story")
        W = N.sentences(); L = [(i, x) for i, n in N.read()[0].items() for x in n["examples"] if x.get("sourceStory")]
        self.assertGreater(len(L), 1700); self.assertEqual([(i, N.astray(x, W), x["ar"]) for i, x in L if N.astray(x, W)], [])
    def pointed(self):
        import notepoint379 as P
        for m in sorted((ROOT / "content/samples").glob("*/manifest.json")):
            for c in sorted((m.parent / "chapters").glob("*.json")):
                for s in json.loads(c.read_text(encoding="utf-8")).get("sentences", []):
                    T = s.get("tokens", [])
                    for k, t in enumerate(T):
                        if P.NOTES & set(t.get("grammar") or []): yield P, t, T[k - 1] if k else None
    def test_a_word_opens_the_note_that_answers(self):
        tok = lambda w, a, g: {"surface": {"full": w}, "irab": {"ar": a}, "grammar": [g]}
        import notepoint379 as P
        h = "وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ"; b = "al-bariz-al-muttasil"
        self.assertEqual(P.of(tok("بَيْتِهِ", "مَجْرُورٌ، مُضَافٌ، " + h, b)), ["damir-mansub-majrur"])
        self.assertEqual(P.of(tok("قُمْتُ", "فِعْلٌ مَاضٍ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ", b)), [b])
        self.assertEqual(P.of(tok("خَرَقْتُهَا", "فِعْلٌ مَاضٍ، وَالتَّاءُ ضَمِيرٌ فِي مَحَلِّ رَفْعٍ فَاعِلٌ، وَهَا ضَمِيرٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ", b)), [b, "damir-mansub-majrur"])
        self.assertEqual(P.of(tok("وَمَا", "الْوَاوُ عَاطِفَةٌ، وَمَا نَافِيَةٌ.", "la-nafiya")), ["ma-nafiya"]); self.assertEqual(P.of(tok("لَا", "نَافِيَةٌ لَا عَمَلَ لَهَا", "la-nafiya")), ["la-nafiya"])
        G = {f.stem for f in (ROOT / "content/grammar").glob("*.json")}
        for r in P.D["rules"]: self.assertTrue({r["note"], *r["to"]} <= G, r["id"])
    def test_the_page_takes_the_same_note(self):
        import shutil, subprocess, tempfile
        if not shutil.which("node"): self.skipTest("no node")
        H = (ROOT / "prototype/reader.html").read_text(encoding="utf-8"); a = H.index("class NotePoint379 {"); cls = H[a:H.index("\n}\n", a) + 3]; a = H.find("const NOTE_POINTERS379 = ")
        if a >= 0: data = H[a:H.index("\n", a)]
        else:   # git stores the page without its generated data, and GitHub runs these tests before it builds the page: the data as build_prototype.py would write it
            import build_prototype as B
            data = "const NOTE_POINTERS379 = " + json.dumps(B.load_note_pointers(), ensure_ascii=False) + ";"
        L = [(t, p, P.of(t, p)) for P, t, p in self.pointed()]; self.assertGreater(len(L), 7000); cut = lambda t: t and {k: t.get(k) for k in ("surface", "irab", "grammar")}
        with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8") as f:
            f.write(data + "\n" + cls + "const L = " + json.dumps([[cut(t), cut(p)] for t, p, _ in L], ensure_ascii=False) + ";\nconsole.log(JSON.stringify(L.map(([t, p]) => NotePoint379.of(t, p))));"); f.flush()
            out = json.loads(subprocess.run(["node", f.name], capture_output=True, text=True, check=True).stdout)
        self.assertEqual(out, [o for _, _, o in L])

class Rules(unittest.TestCase):
    """content/rules/fed379_rules.json: every rule and every example stands at its line and page; the vowels of an example are the book's where it prints them."""
    def test_the_examples_stand_in_the_book(self):
        import re, notes379 as N
        D = json.loads((ROOT / "content/rules/fed379_rules.json").read_text(encoding="utf-8")); T = {}
        fold = lambda t: re.sub("[أإآٱ]", "ا", re.sub(r"[^\u0621-\u064a\u0671 ]", "", re.sub("[\u064b-\u0652\u0670\u0640]", "", t))).replace("ى", "ي")
        at = lambda src: (T.setdefault(src.rsplit(":", 1)[0], (ROOT / src.rsplit(":", 1)[0]).read_text(encoding="utf-8").split("\n")), int(src.rsplit(":", 1)[1].split("-")[0]) - 1)
        G = {p.stem for p in (ROOT / "content/grammar").glob("*.json")}; n = 0; self.assertEqual(len({r["id"] for r in D["rules"]}), len(D["rules"]))
        for r in D["rules"]:
            self.assertTrue(set(r["notes"]) <= G, r["id"])
            for e in r["examples"]:
                L, k = at(e["source"]); line = " ".join(fold(L[k]).split()); self.assertIn(re.sub("^و(?=استوي)", "", fold(e["s"])), line, r["id"]); self.assertEqual(N.printed(L, k, e["source"]), e["page"], e["s"]); n += 1
                for w in e["words"]: self.assertEqual(e["s"].split()[w["i"]], w["w"])
        self.assertGreater(n, 90)

if __name__ == "__main__": unittest.main()
