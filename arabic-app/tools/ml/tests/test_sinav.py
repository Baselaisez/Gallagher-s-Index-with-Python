# -*- coding: utf-8 -*-
"""(v374-ML) the exam's scorer, on made-up sentences only: the second accepted forms, the certain count, one read, and nothing readable printed."""
import contextlib, io, json, pathlib, subprocess, sys, tempfile, unittest

ML = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ML))
import sinav as X   # noqa: E402

ROWS = [("m1", "fıkıh", "الْوَلَدُ يَشْرَبُ الْمَاءَ."), ("m2", "günlük", "ذَهَبَ زَيْدٌ إِلَى الْبَيْتِ.")]


def write(t, alt):
    c = pathlib.Path(t) / "x.csv"; c.write_text("id,alan,harekeli,harekesiz\n" + "".join("%s,%s,%s,%s\n" % (i, a, v, X.bare(v)) for i, a, v in ROWS), encoding="utf-8")
    a = pathlib.Path(t) / "a.json"; a.write_text(json.dumps(alt, ensure_ascii=False), encoding="utf-8"); return str(c), str(a)


class Exam(unittest.TestCase):
    def totals(self, alt, out, base=0):
        with tempfile.TemporaryDirectory() as t, contextlib.redirect_stdout(io.StringIO()) as o:
            c, a = write(t, alt); R = X.load(c, a, base); res = X.tables(R, out)
        self.text = o.getvalue(); self.strict = res["strict"]; return res["with_second_readings"]
    GOLD = {i: [(w, True) for w in X.words(v)] for i, _, v in ROWS}
    def off(self, **k): d = {i: list(v) for i, v in self.GOLD.items()}; d["m1"][2] = ("الْمَاءُ", True); return {"first": self.GOLD, "second": d}

    def test_totals(self):
        r = self.totals({}, self.off()); self.assertEqual(r["all"]["first"]["word"], 100.0); self.assertEqual(r["all"]["second"]["certain_wrong"], 1)
        self.assertEqual((r["fiqh"]["second"]["word"], r["everyday"]["second"]["word"]), (66.67, 100.0))
    def test_a_second_form_counts_by_form_and_by_place(self):
        for alt, base in (({"m1": {"الماء": ["الْمَاءُ"]}}, 0), ({"m1": {"الْمَاءَ": "الْمَاءُ"}}, 0), ({"m1": {"2": ["الْمَاءُ"]}}, 0), ({"m1": {"3": ["الْمَاءُ"]}}, 1)):
            r = self.totals(alt, self.off(), base); self.assertEqual((r["all"]["second"]["word"], r["all"]["second"]["ending"], r["all"]["second"]["certain_wrong"]), (100.0, 100.0, 0))
            s = self.strict["all"]["second"]; self.assertEqual((s["word"], s["certain_wrong"]), (round(100 * (s["words"] - 1) / s["words"], 2), 1))
            self.assertLess(self.text.index("STRICT"), self.text.index("WITH ACCEPTED"))
    def test_without_second_forms_the_two_tables_agree(self): self.assertEqual(self.totals({}, self.off()), self.strict)
    def test_an_alternate_without_a_word_stops_it(self):
        for alt in ({"m1": {"9": ["x"]}}, {"zz": {"0": ["x"]}}):
            with self.assertRaises(SystemExit): self.totals(alt, self.off())
    def test_nothing_readable_is_printed(self):
        self.totals({"m1": {"2": ["الْمَاءُ"]}}, self.off()); self.assertNotRegex(self.text, "[ء-ي]|m1|m2")
    def test_an_error_prints_no_sentence(self):
        with tempfile.TemporaryDirectory() as t:
            c = pathlib.Path(t) / "x.csv"; c.write_text("id,alan,wrong\nm1,a,سر\n", encoding="utf-8")
            p = subprocess.run([sys.executable, str(ML / "sinav.py"), "models", "--csv", str(c), "--root", t + "/r"], capture_output=True, text=True)
            self.assertNotEqual(p.returncode, 0); self.assertIn("stopped: KeyError", p.stdout); self.assertNotRegex(p.stdout + p.stderr, "[ء-ي]|Traceback")
    def test_one_read(self):
        with tempfile.TemporaryDirectory() as t:
            c, a = write(t, {}); log = pathlib.Path(t) / "RUNS.log"; cmd = [sys.executable, str(ML / "sinav.py"), "all", "--csv", c, "--root", t + "/r", "--log", str(log)]
            self.assertIn("--go", subprocess.run(cmd, capture_output=True, text=True).stderr); log.write_text("DONE " + X.sha(c))
            self.assertIn("read once", subprocess.run(cmd + ["--go"], capture_output=True, text=True).stderr)
            (pathlib.Path(t) / "r").mkdir(exist_ok=True); (pathlib.Path(t) / "r/final_test_DONE").write_text("x")
            self.assertIn("already read", subprocess.run([sys.executable, str(ML / "sinav.py"), "models", "--csv", c, "--root", t + "/r"], capture_output=True, text=True).stderr)


if __name__ == "__main__": unittest.main()
