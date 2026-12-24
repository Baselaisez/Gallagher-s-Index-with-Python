"""A mistake quoted on purpose (v491-STA): the twin's two questions, the validator's rule, and the words marked on the shelf.

The page's own walk over every drawer of questions, with a planted story that turns it red, is the smoke check «v491-STA guard»."""
import collections
import copy
import json
import pathlib
import re
import sys
import unittest

from qissa_core.lahn491 import any_in, quoted

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import validate_content as V  # noqa: E402

BUTCHER = ROOT / "content/samples/hamqa-al-qassab-wa-al-nahwi"
class STATS(collections.defaultdict):
    def __init__(self):
        super().__init__(int, used_lex=set(), used_grammar=set())


READERS = ("tools/ml/ft_data.py", "tools/llm/iarab_sft.py", "tools/ml/asma374.py", "tools/ml/bab_attest.py", "tools/llm/iarab_read.js", "tools/llm/edu_facts.js",
           "tools/case_page371.js", "tools/old_readings378.js", "qissa_core/memory_store/store.py", "qissa_core/core_grammar/nahw/noun_lexicon.py")


class Lahn491(unittest.TestCase):
    def setUp(self):
        self.sentences = json.loads((BUTCHER / "chapters/1.json").read_text(encoding="utf-8"))["sentences"]
        self.glossary = json.loads((BUTCHER / "glossary.json").read_text(encoding="utf-8"))["entries"]
        self.tok = next(t for s in self.sentences for t in s["tokens"] if quoted(t))

    def errors(self, tok):
        rep = V.Report()
        V.check_token(tok, "planted", self.glossary, set(tok.get("grammar", [])), rep, STATS())
        return [e for e in rep.errors if "mistake" in e or "lahn" in e]

    def test_the_two_questions(self):
        self.assertEqual(self.tok["surface"]["full"], "بِدِرْهَمَانِ")
        self.assertEqual([any_in(s) for s in self.sentences], [False, False, True])
        self.assertTrue(any_in(self.sentences[2]["tokens"]))
        for x in (None, {}, "بِدِرْهَمَانِ", {"lahn": False}, {"tokens": []}):
            self.assertFalse(quoted(x))
        self.assertFalse(any_in(None))

    def test_the_validator(self):
        self.assertEqual(self.errors(self.tok), [])
        for change in ({"lahn": "yes"}, {"lahn": None}, {"lahnNote": None}, {"lahnNote": {"ar": "س", "en": "x"}}, {"lahnNote": dict(self.tok["lahnNote"], tr="x" * 161)},
                       {"irab": dict(self.tok["irab"], ar="اسْمٌ مَجْرُورٌ بِالْبَاءِ وَعَلَامَةُ جَرِّهِ الْيَاءُ.")}):   # the line may not teach the faulty form as a case
            self.assertTrue(self.errors({**copy.deepcopy(self.tok), **change}), change)
        plain = {k: v for k, v in self.tok.items() if not k.startswith("lahn")}
        self.assertTrue(self.errors(plain))   # the line says «quoted mistake», the mark is gone

    def test_the_shelf(self):
        """each marked word names a right form that differs from it in its ending alone, or says that it is no word"""
        bare, n = (lambda w: re.sub("[ً-ْ]", "", w)), 0
        for f in sorted((ROOT / "content/samples").glob("*/chapters/*.json")):
            for s in json.loads(f.read_text(encoding="utf-8")).get("sentences", []):
                for t in s.get("tokens", []):
                    if not quoted(t):
                        continue
                    n += 1
                    w, m = t["surface"]["full"], re.search("«([^»]+)»", t["lahnNote"]["ar"])
                    if t["irab"]["ar"].startswith("لَحْنٌ"):
                        self.assertNotEqual(m.group(1), w)
                        self.assertEqual(re.sub("[اويءؤ]", "", bare(m.group(1))), re.sub("[اويءؤ]", "", bare(w)), (f.parent.parent.name, w))
                    else:
                        self.assertIsNone(m)
        self.assertEqual(n, 11)

    def test_what_learns_from_the_shelf_asks_first(self):
        for f in READERS:
            self.assertTrue(re.search(r"\b[Ll]ahn(?:491)?\b", (ROOT / f).read_text(encoding="utf-8")), f)


if __name__ == "__main__":
    unittest.main()
