# -*- coding: utf-8 -*-
"""(v376-LLM) the second reading: silence is not a mistake, another office / state / place is"""
import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "llm"))
from edu_second import differs  # noqa: E402


class Second(unittest.TestCase):
    def test_silence(self):
        for k, g, p in (("role", "fail", None), ("case", ("mabni", "nasb"), ("mabni", "")), ("case", ("mabni", ""), ("mabni", "raf")), ("role", "particle", "majrur"), ("case", ("mabni", "jarr"), ("jarr", "")), ("sign", None, ("raf", "damma"))): self.assertFalse(differs(k, g, p), (k, g, p))

    def test_contradiction(self):
        for k, g, p in (("role", "fail", "maful"), ("case", ("raf", ""), ("nasb", "")), ("case", ("mabni", "nasb"), ("mabni", "raf")), ("case", ("mabni", "nasb"), ("jarr", "")), ("role", "majrur", "mudafIlayh"), ("sign", ("raf", "damma"), ("raf", "waw"))): self.assertTrue(differs(k, g, p), (k, g, p))


if __name__ == "__main__": unittest.main()
