"""(v494-CUM) «Cümleme bak»: the closed rules answer as the page does, blame no sentence that is right, and name the right word in the ones that are wrong."""
import collections
import json
import unicodedata
import unittest
from pathlib import Path

from qissa_core import slip494 as S

ROOT = Path(__file__).resolve().parents[2]
FIX = json.loads((Path(__file__).parent / "fixtures/slip494.json").read_text(encoding="utf-8"))


def rows(c):
    out = []
    for r in c["rows"]:
        d = dict(zip(FIX["fields"], r)); d["c"] = [d["t"], d["i"] or 0] if d["t"] else None; d["seg"] = d["seg"].split("+") if d["seg"] else []
        d["n"] = {"l": d["nl"], "p": d["np"], "vp": d["vp"]} if d["nl"] or d["np"] else None; out.append(d)
    return out


def facts(c): return S.line(c["w"], rows(c), [x == "1" for x in c["cut"]])


class Slip494(unittest.TestCase):
    def test_same_answer_as_the_page(self):
        for c in FIX["cases"]:
            F = facts(c)
            self.assertEqual([[m["r"], m["i"], m["j"], int(m["kind"] == "remark"), m.get("x", {}).get("to")] for m in S.find(F, bool(c["ask"]))], c["m"], c["x"])
            self.assertEqual("".join(str(int(S.defend(F, i))) for i in range(len(F))), c["d"], c["x"])
            self.assertEqual(",".join(S.state(f) for f in F), c["st"], c["x"])
            self.assertEqual([",".join(S.write(f, k) for k in ("raf", "nasb", "jarr")) if f.k == "n" else "" for f in F], c["wr"], c["x"])

    def test_no_right_sentence_is_blamed(self):
        n = 0
        for c in FIX["cases"]:
            if c["g"].startswith("right"):
                n += 1; self.assertEqual([m for m in S.find(facts(c), bool(c["ask"])) if m["kind"] == "fault"], [], c["x"])
        self.assertGreaterEqual(n, 500)

    def test_the_wrong_word_is_named(self):
        hit, all_ = collections.Counter(), collections.Counter()
        for c in FIX["cases"]:
            if c["g"].startswith("wrong"): all_[c["g"]] += 1; hit[c["g"]] += any(m["i"] in c["at"] for m in S.find(facts(c), bool(c["ask"])))
        self.assertGreaterEqual(hit["wrong judge"], 36); self.assertGreaterEqual(hit["wrong own"], 180); self.assertGreaterEqual(hit["wrong own2"], 120)

    def test_a_verb_is_mended_not_its_noun(self):
        """«ذَهَبُوا الْأَوْلَادُ» was cured into «ذَهَبُوا الْأَوْلَادَ», «خَرَجْتُ الْبَيْتَ» into «خَرَجْتُ الْبَيْتُ»: the word that is wrong is the verb."""
        for x, r in (("ذَهَبُوا الْأَوْلَادُ إِلَى الْحَدِيقَةِ", "verbMany"), ("خَرَجْتُ الْبَيْتَ", "letter")):
            c = next(c for c in FIX["cases"] if c["x"] == unicodedata.normalize("NFC", x)); m = S.find(facts(c)); self.assertEqual([(m[0]["r"], m[0]["i"])], [(r, 0)]); self.assertEqual(len(m), 1)

    def test_no_impossible_form(self):
        """No tanwīn is written beside «الـ» or a joined pronoun."""
        for c in FIX["cases"]:
            for f in facts(c):
                for k in ("raf", "nasb", "jarr"):
                    w = S.write(f, k)
                    if w and (f.al or f.e) and not S.tan(f): self.assertFalse(any(v in w[-3:] for v in "\u064B\u064C\u064D"), w)

    def test_the_lists(self):
        d = json.loads(S.FILE.read_text(encoding="utf-8")); self.assertFalse(set(d["masc"]) & set(d["thingF"])); self.assertFalse(set(d["beingM"]) & set(d["beingF"])); self.assertFalse(set(d["both"]) & (set(d["masc"]) | set(d["thingF"]) | set(d["fem"])))
        for v, q in d["need"].items(): self.assertTrue(q["n"] >= 3 and q["obj"] <= .05 * q["n"], v)   # the shelf writes the letter, and no bare object beside it


if __name__ == "__main__":
    unittest.main()
