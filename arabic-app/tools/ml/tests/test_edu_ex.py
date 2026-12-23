# -*- coding: utf-8 -*-
"""(v376-LLM) the fact gate on exercises and hint ladders (tools/llm/edu_ex.py): right wording passes, a fact no engine confirmed does not. No torch, no data file."""
import pathlib, sys, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "llm"))
import edu_ex as X  # noqa: E402

JAR = {"role": "majrur", "kind": "noun", "state": "jarr", "sign": "kasra", "governor": "فِي"}
FAIL = {"role": "fail", "kind": "noun", "state": "raf", "sign": "damma"}


def item(ask, lang, p=FAIL, w="الْوَلَدُ", q=JAR, v="الْبَيْتِ"):
    return {"id": "t:%s:%s" % (ask, lang), "ask": ask, "lang": lang, "word": w, "words": ["جَاءَ", w, "الْيَوْمَ"], "pack": p, "parallel": {"id": "p", "level": 1, "sentence": "جَلَسَ فِي " + v, "word": v, "pack": q}}


class FactGate(unittest.TestCase):
    def all(self):
        for L in ("tr", "en"):
            for a in ("state", "sign", "role"): yield item(a, L)
            yield item("governor", L, JAR, "الْبَيْتِ", {**JAR, "governor": "مِنْ"}, "السُّوقِ")

    def test_right_wording_passes(self):
        for x in self.all(): self.assertEqual(X.gate(x, X.template(x)), []); self.assertEqual(X.gate_ladder(x, X.ladder(x)), [])

    def test_planted_mistakes_are_refused(self):
        n = 0
        for x in self.all():
            for k in X.KINDS:
                t = X.plant(x, k)
                if t: n += 1; self.assertTrue(X.gate(x, t), (k, t))
            for k in X.LKINDS:
                t = X.plant_ladder(x, k)
                if t: n += 1; self.assertTrue(X.gate_ladder(x, t), (k, t))
        self.assertGreater(n, 150)

    def test_other_wordings(self):
        x = item("state", "tr"); T = "Soru: «الْوَلَدُ» hangi i'râbdadır?\nİpucu: Son harfe bak.\nAçıklama: %s"
        for t, ok in (("«الْوَلَدُ» fâildir, bu yüzden merfûdur.", True), ("Bu isim merfûdur çünkü fâildir.", True), ("Bu isim fâildir çünkü merfûdur.", False), ("«الْوَلَدُ» mübtedâdır, bu yüzden merfûdur.", False),
                      ("Bu kelime merfûdur ve muzâftır.", False), ("«جَاءَ» fiili onu merfû kılar.", False), ("Merfûdur, sonunda tenvin vardır.", False), ("Kelime merfûdur; çok güzel bir kelimedir.", False)):
            self.assertEqual(not X.gate(x, T % t), ok, t)

    def test_ladder_third_step_never_holds_the_answer(self):
        for x in self.all():
            a, e = x["ask"], X.ladder(x).split("\n")[2]; self.assertNotIn(x["word"], e)
            v = x["pack"][a] if a == "governor" else X.name(x["pack"], a, x["lang"]); self.assertNotIn(v, e)


if __name__ == "__main__":
    unittest.main()
