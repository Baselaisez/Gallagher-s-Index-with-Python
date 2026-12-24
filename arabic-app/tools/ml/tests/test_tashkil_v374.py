# -*- coding: utf-8 -*-
"""(v374) the two faults of v373's clean prior, held shut: the silver's words keep their written sukūn (tashkil_silver.dress), and a
calibration key just under the certain bar is not rounded up to it (calib_tashkil --write)."""
import collections, json, pathlib, subprocess, sys, tempfile, unittest

ML = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ML))
import tashkil_silver as S   # noqa: E402
import tk369 as T            # noqa: E402


class Sukun(unittest.TestCase):
    def test_dress_restores_the_sukun(self):
        for w in ("عَبْدِ", "عَنْ", "مِنْ", "قُلْتُ"):
            k = S.keyfold(w)
            self.assertNotIn("\u0652", k); self.assertEqual(S.dress(k), w); self.assertEqual(T.wcode(S.dress(k)), 2)

    def test_a_first_letters_sukun_comes_from_the_shelfs_own_form(self):
        known = S.known_forms({"بن": collections.Counter({"بْنُ": 3})})
        self.assertEqual(S.dress(S.keyfold("بْنُ"), known), "بْنُ"); self.assertEqual(S.dress(S.keyfold("بْنُ")), "بنُ")   # by rule alone the first letter is left as it is

    def test_dress_leaves_long_vowels(self):
        for w in ("يَقُولُ", "كَبِيرٌ", "كِتَابُ"): self.assertEqual(S.dress(S.keyfold(w)), w)


class CertainBar(unittest.TestCase):
    def test_a_rate_below_the_bar_is_not_certain(self):
        # 586 of 589 = 0.99491: v373 wrote it as 995
        self.assertFalse(self.engine(586, 589)); self.assertTrue(self.engine(588, 589)); self.assertFalse(self.engine(299, 299))

    def engine(self, right, n):
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d); rows = d / "obs.json"; model = d / "m.json"; model.write_text("{}")
            rows.write_text(json.dumps([{"w": [{"c": 2, "ok": i < right, "cok": int(i < right), "cx": {"rel": "same", "keys": ["same|x|y|11|-f"]}}]} for i in range(n)]))
            subprocess.run([sys.executable, str(ML / "calib_tashkil.py"), str(rows), "--model", str(model), "--write"], check=True, capture_output=True)
            m = json.loads(model.read_text())["calib"]; return m["full"]["same|x|y|11|-f"][1] / 1000 >= m["tiers"][0]


if __name__ == "__main__": unittest.main()
