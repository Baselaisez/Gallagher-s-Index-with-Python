# -*- coding: utf-8 -*-
"""(v380-DIR) unit tests of the corrections of the review of 23 Dec 2026 in the data and export tools; no torch, no page, no text of an
owner's row (made-up words only). Run: python3 -m unittest discover -s tools/ml/tests"""
import collections, pathlib, sys, unittest

ROOT = pathlib.Path(__file__).resolve().parents[3]
for d in ("tools/ml", "tools"): sys.path.insert(0, str(ROOT / d))
import ft_data as D       # noqa: E402
import owner_sentences_sheet as SH   # noqa: E402
IC = D.I372.IC            # tools/eval/iarab372_common.py


class OwnerCase(unittest.TestCase):
    def test_built_with_no_seat_is_taught_as_built(self):
        g = collections.Counter()
        self.assertEqual(D.owner_case("mabni:-", "owner", g), "mabni"); self.assertEqual(sum(g.values()), 1)
        self.assertEqual([D.owner_case(v, "owner", g) for v in ("marfu", "mabni:marfu", "", None)], ["marfu", "mabni:marfu", None, None]); self.assertEqual(sum(g.values()), 1)
        self.assertTrue(set(D.OWNER_CASE.values()) <= set(D.CASES))
        self.assertFalse(SH.same_case("mabni:marfu", "mabni:-"))   # the gold's own code stays strict: it must not be rewritten to «mabni»

    def test_the_schema_names_a_dash_and_stops_on_the_unknown(self):
        g = collections.Counter()
        self.assertIsNone(D.owner_case(None, "owner", g, SH.DASH_CASE)); self.assertIsNone(D.owner_case("text:—", "owner", g, "corrected"))
        self.assertEqual(list(g.values()), [2]); self.assertIn("no agreement", list(g)[0]); self.assertEqual(D.case_stop(g), [])
        self.assertIsNone(D.owner_case("text:xyz", "owner", g, "corrected")); self.assertIsNone(D.owner_case("raf", "owner", g))
        self.assertEqual(len(D.case_stop(g)), 1); self.assertTrue(D.case_stop(g)[0].endswith(": 2")); self.assertNotIn("xyz", D.case_stop(g)[0])   # the value itself is not printed

    def test_the_gold_as_it_stands_passes(self):
        g = collections.Counter()   # read by machine, counts only
        for r in D.read_jsonl(ROOT / "content/eval/owner_sentences.jsonl"):
            for x in r["expect"]["words"]: D.owner_case(x.get("case"), "owner", g, (x.get("status") or {}).get("case"))
        self.assertEqual(D.case_stop(g), [])


class WordRefutes(unittest.TestCase):
    """the book says «مَنْ مبتدأ»; the label stood on the text's «مِنْ»"""
    def claim(self, **k): return dict({"cls": "noun", "role": "mubtada", "phrase": "«مَنْ» مبتدأ", "named": "quoted"}, **k)

    def test_both_gates(self):
        for w in ("مِنْ", "وَمِنْ", "فَمِنَ", "مِنِ"):
            for c in (self.claim(), self.claim(phrase="«مِنْ» مُبْتَدَأٌ"), self.claim(role="majrur", phrase="مجرور")):   # the print's own «مِنْ مبتدأ» too
                self.assertIsNone(IC.gate(c, w)[0], w); self.assertIsNone(IC.gate_llm(c, w, "إِلَى")[0], w)
        for w in ("هُوَ", "وَهُوَ", "فهو"):
            c = {"cls": "verb", "phrase": "وهو فعل ماض"}; self.assertIsNone(IC.gate(c, w)[0], w); self.assertIsNone(IC.gate_llm(c, w)[0], w)

    def test_what_stays(self):
        for w in ("مَنْ", "وَمَنْ", "فَمَنْ", "من"): self.assertIsNotNone(IC.gate(self.claim(), w)[0], w)
        self.assertIsNotNone(IC.gate({"cls": "particle", "phrase": "«مِنْ» حرف جر"}, "مِنْ")[0])
        for c, w in (("noun", "فَمَنِ"), ("noun", "مِنًى"), ("noun", "مِنَّةٌ"), ("noun", "هُوَ"), ("verb", "هَوَى"), ("verb", "وَهَنَ"), ("verb", "هَمَّ")): self.assertIsNone(IC.word_refutes(c, w), w)

    def test_the_loader_masks_and_the_files_are_clean(self):
        from tashkil_common import MARK
        rec = {"id": "ih:x:1", "book": "x", "text": "كِتَابٌ مِنْ زَيْدٍ", "words": [{"i": 0, "w": "كِتَابٌ", "cls": "noun", "role": "mubtada", "phrase": "مبتدأ"}, {"i": 1, "w": "مِنْ", "cls": "noun", "role": "mubtada", "phrase": "مبتدأ"}, {"i": 2, "w": "زَيْدٍ"}]}
        got = []; D.I372._rows([rec], "iarab-hadith", "train", lambda *a, **k: got.append(a) or a, D.clean, D.bare, MARK, True, lambda r: r["book"])
        self.assertEqual(got[0][6], ["mubtada", None, None])
        for f in ("iarab372_quran_train", "iarab372_quran_dev", "iarab372_quran_retired", "iarab372_hadith_train", "iarab372_hadith_dev"):
            for r in D.read_jsonl(ROOT / "content/eval" / (f + ".jsonl")):
                for w in r["words"]:
                    for c in [w] + (w.get("src") or []): self.assertFalse(c.get("cls") and IC.word_refutes(c["cls"], w["w"]), "%s #%d" % (r["id"], w["i"]))


if __name__ == "__main__": unittest.main()
