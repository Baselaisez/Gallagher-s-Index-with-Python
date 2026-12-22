"""Nahw373 (v373-RULE): the page's record sentence for sentence, and the two cited lines in Ibn ʿAqīl's file."""

import json
import unittest
from pathlib import Path

from qissa_core.core_grammar.nahw.nahw373 import CITE, Nahw373, Word

HERE = Path(__file__).parent
SRC = HERE.parents[1] / "research/sources/sharh-ibn-aqil-src.txt"


class Nahw373Test(unittest.TestCase):
    def test_as_the_page(self):
        d = json.loads((HERE / "fixtures/nahw373_page.json").read_text(encoding="utf-8"))
        self.assertEqual({k: tuple(v) for k, v in d["cite"].items()}, CITE)
        e, n = Nahw373(), 0
        for s in d["out"]:
            rows = [Word(w, bool(a), bool(b), bool(c), p or "", bool(z)) for w, a, b, c, p, z in s["rows"]]
            self.assertEqual(e.read(rows, lambda j: s["hidden"][str(j)]), s["at"], s["id"])
            n += len(s["at"])
        self.assertGreaterEqual(n, 7)
        self.assertEqual(n, d["hits"])

    def test_the_lines(self):
        lines = SRC.read_text(encoding="utf-8").split("\n")
        for ar, cite in CITE.values():
            self.assertIn(ar, lines[int(cite.split(":")[1]) - 1])


if __name__ == "__main__":
    unittest.main()
