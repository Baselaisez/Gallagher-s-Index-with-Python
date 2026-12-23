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

if __name__ == "__main__": unittest.main()
