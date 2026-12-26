# -*- coding: utf-8 -*-
"""(v494-SIN) the Ustadh's exam (tools/ustad_exam.js) and the intake of the owner's sentences (tools/ustad_intake.py), without a browser: made-up lists and an answer file."""
import contextlib, importlib.util, io, json, pathlib, re, shutil, subprocess, sys, tempfile, unittest

APP = pathlib.Path(__file__).resolve().parents[3]
_s = importlib.util.spec_from_file_location("ustad_intake", APP / "tools/ustad_intake.py"); IN = importlib.util.module_from_spec(_s); _s.loader.exec_module(IN)
ARABIC = re.compile("[\u0600-\u06ff\ufb50-\ufefc]")
OFF = ["fail", "maful", "majrur", "mubtada"]


def node(code): return json.loads(subprocess.run(["node", "-e", "const X=require(%s);%s" % (json.dumps(str(APP / "tools/ustad_exam.js")), code)], capture_output=True, text=True, check=True).stdout)


@unittest.skipUnless(shutil.which("node"), "node is not here")
class Exam(unittest.TestCase):
    def setUp(self):
        self.d = pathlib.Path(tempfile.mkdtemp()); (self.d / "page.html").write_text("page one")
    def tearDown(self): shutil.rmtree(self.d)
    def run_(self, *a): return subprocess.run(["node", str(APP / "tools/ustad_exam.js"), "--page", str(self.d / "page.html"), "--log", str(self.d / "RUNS.jsonl"), *map(str, a)], capture_output=True, text=True)
    def lists(self, n=200, name="made.jsonl"):
        """n sentences of four words, each word another office; the second half carry a slip on word 2. The answers know everything"""
        L = []; A = []
        for i in range(n):
            f = i >= n // 2; r = dict(id="q%d" % i, words=["قلم", "بيت", "باب", "نهر"], slip=dict(word=2, also=[], kind="x") if f else None)
            if not f: r["office"] = [OFF[(i + k) % 4] for k in range(4)]; A += [dict(id=r["id"], word=k, office=o, p=.9) for k, o in enumerate(r["office"])]
            else: A.append(dict(id=r["id"], word=2, office="slip", p=.9))
            L.append(r)
        p, q = self.d / name, self.d / "answers.jsonl"
        for f, R in ((p, L), (q, A)): f.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in R), encoding="utf-8")
        return p, q

    def test_the_interval_of_ten_sentences_worked_by_hand(self):
        """Ten sentences with one word each: a draw counts the right ones among ten throws, a binomial. 5 of 10: P(X<=1) = 11/1024 = .011, P(X<=2) = 56/1024 = .055, so the 2.5 % point is 2 (20 %), by symmetry the 97.5 % point 8 (80 %).
        7 of 10: P(X<=3) = .011, P(X<=4) = .047, so the lower end is 40 %. 0 of 10: every draw is 0; the exact bound is 1 - .025^(1/10) = 30.8 %"""
        P = lambda k: json.dumps([[1, 1]] * k + [[0, 1]] * (10 - k))
        a, b, c, e = node("console.log(JSON.stringify([X.interval(%s),X.interval(%s),X.interval(%s),X.interval(%s)]))" % (P(5), P(7), P(0), P(10)))
        self.assertEqual((a["share"], a["lo"], a["hi"]), (50, 20, 80)); self.assertEqual(b["lo"], 40); self.assertAlmostEqual(c["hi"], 30.85, 2); self.assertEqual(c["lo"], 0); self.assertAlmostEqual(e["lo"], 69.15, 2)
        # the sentence is what is drawn, not the word: ten sentences of four words, five wholly right, are no surer than ten words
        self.assertEqual(node("console.log(JSON.stringify(X.interval(%s)))" % json.dumps([[4, 4]] * 5 + [[0, 4]] * 5))["lo"], 20)

    def test_under_five_sentences_no_interval_is_given(self):
        a = node("console.log(JSON.stringify([X.interval([[1,1],[0,1],[1,1],[1,1]]),X.show(X.interval([[1,1],[0,1],[1,1],[1,1]]))]))"); self.assertEqual((a[0]["share"], a[0]["lo"]), (75, None)); self.assertIn("no interval", a[1])

    def test_the_count_of_engine_against_net(self):
        """twelve made-up stories, one open noun each: the engine right in 3, the net in 6, both wrong in 3; the written ending shuts out the net's choice in the 3 of the engine"""
        L = ["fail", "maful", "majrur"]; R = [dict(st="s%d" % i, lv=1, id="1", w=["x"], gold=["fail"], kase=["raf"], bare=[["fail" if i < 3 else "majrur", "open", "noun"]], vow=[["fail" if i < 3 else "majrur", "open", "noun"]], fit=[["raf"] if i < 3 else None], net=[[.3, .6, .1] if i < 3 or i > 8 else [.9, .05, .05]], L=L) for i in range(12)]
        f = self.d / "raw.jsonl"; f.write_text("".join(json.dumps(r) + "\n" for r in R)); r = subprocess.run(["node", str(APP / "tools/ustad_open.js"), "count", str(f), "--json", str(self.d / "o.json")], capture_output=True, text=True); self.assertEqual(r.returncode, 0, r.stderr); J = json.loads((self.d / "o.json").read_text())["raw.jsonl"]
        for m in ("bare", "vow"): self.assertEqual([J[m][k]["k"] for k in ("engine", "net", "perfect chooser of engine and net", "gain_net")], [3, 6, 9, 3], m)
        self.assertEqual((J["vow"]["net held to the written ending"]["k"], J["vow"]["held_gain"]["k"]), (9, 3)); self.assertIn("CAVEAT", r.stdout)

    def test_right_wrong_and_silent_are_told_apart(self):
        row = dict(words=["a"] * 5, office=["fail", "khabar", "maful|zarf", "majrur", None], slip=None); a = dict(office={"0": ["fail", 1], "1": ["khabarInna", 1], "2": ["zarf", 1], "4": ["hal", 1]}, blame=[])
        c = node("console.log(JSON.stringify(X.score(%s,%s)))" % (json.dumps(row), json.dumps(a))); self.assertEqual((c["on"], c["or"], c["ow"], c["os"], c["rb"]), (4, 3, 0, 1, 0))
        f = dict(words=["a"] * 4, slip=dict(word=1, also=[2], kind="x"))
        for B, k in (([2], "sw"), ([0], "so"), ([], "sm"), ([0, 1], "sw")): self.assertEqual(node("console.log(JSON.stringify(X.score(%s,%s)))" % (json.dumps(f), json.dumps(dict(blame=[dict(word=x) for x in B]))))[k], 1, B)

    def test_a_shuffled_gold_falls_to_chance(self):
        p, q = self.lists(); J = self.d / "j.json"
        self.assertEqual(self.run_("--list", p, "--with", q, "--json", J).returncode, 0); t = json.loads(J.read_text())["made"]["res"]["answers.jsonl"]; self.assertEqual((t["office_right"]["share"], t["slip_word"]["share"], t["blamed"]["k"]), (100, 100, 0))
        self.assertEqual(self.run_("--list", p, "--with", q, "--json", J, "--shuffle").returncode, 0); t = json.loads(J.read_text())["made"]["res"]["answers.jsonl"]
        self.assertAlmostEqual(t["chance"]["office"], 25, 5); self.assertAlmostEqual(t["chance"]["slip"], 25, 5)
        for k in ("office_right", "slip_word"): self.assertLess(t[k]["lo"], 25.01, k); self.assertGreater(t[k]["hi"], 24.99, k); self.assertLess(t[k]["share"], 40, k)

    def test_a_closed_list_gives_totals_only_and_is_read_once(self):
        p, q = self.lists(name="locked_made.jsonl"); r = self.run_("--list", p, "--with", q); self.assertNotEqual(r.returncode, 0); self.assertIn("closed", r.stderr)
        r = self.run_("--list", p, "--with", q, "--closed"); self.assertEqual(r.returncode, 0, r.stderr); say = r.stdout + r.stderr + (self.d / "RUNS.jsonl").read_text()
        self.assertFalse(ARABIC.search(say)); self.assertFalse(re.search(r"\bq\d+\b", say)); self.assertIn("400/400 100.0 %", r.stdout); self.assertEqual([json.loads(l)["k"] for l in (self.d / "RUNS.jsonl").read_text().splitlines()], ["START", "DONE"])
        r = self.run_("--list", p, "--with", q, "--closed"); self.assertNotEqual(r.returncode, 0); self.assertIn("REFUSED", r.stderr); self.assertNotIn("%", r.stdout)
        shutil.copy(p, self.d / "locked_other_name.jsonl"); self.assertIn("REFUSED", self.run_("--list", self.d / "locked_other_name.jsonl", "--with", q, "--closed").stderr)   # the list is known by its bytes
        (self.d / "page.html").write_text("page two"); self.assertEqual(self.run_("--list", p, "--with", q, "--closed").returncode, 0)
        for k in ("--json", "--keep", "--shuffle"): self.assertNotEqual(self.run_("--list", p, "--with", q, "--closed", k, self.d / "x").returncode, 0)

    def test_a_fault_in_a_closed_list_says_no_word_of_it(self):
        p, q = self.lists(name="locked_bad.jsonl"); p.write_text('{"id":"قلم","words":["قلم"],"slip":{"word":7}}\nقلم\n', encoding="utf-8"); r = self.run_("--list", p, "--with", q, "--closed"); self.assertNotEqual(r.returncode, 0); self.assertFalse(ARABIC.search(r.stdout + r.stderr))

    def test_our_lists_are_whole(self):
        n = node("const o={};for(const k of ['class','unseen','judge-right','judge-wrong','planted','shelf12']){const R=X.parseList(X.readList(k));o[k]=[R.length,R.filter(r=>r.slip).length]}console.log(JSON.stringify(o))")
        self.assertEqual(n, {"class": [213, 0], "unseen": [60, 0], "judge-right": [60, 0], "judge-wrong": [40, 40], "planted": [149, 149], "shelf12": [400, 0]})
        for f in (APP / "content/eval/ustad494").glob("*.jsonl"):
            if f.stem != "RUNS" and "rejects" not in f.name and not f.name.startswith("fresh"): self.assertTrue(all(json.loads(l)["seen"] for l in f.read_text(encoding="utf-8").splitlines()), f.name)


class Intake(unittest.TestCase):
    N = ["قلم", "كتاب", "باب", "بيت", "نهر", "جبل", "حجر", "فرس", "سيف", "ثوب"]
    def setUp(self):
        self.d = pathlib.Path(tempfile.mkdtemp()); V = [("هٰذَا %sٌ %sٌ" % (a, b)) for a in self.N for b in self.N if a != b]; self.L = []
        for i, s in enumerate(V):   # every third sentence comes twice: once with a wrong last word, once as it should be
            self.L.append(s + " | doğru")
            if i % 3 == 0: w = s.split()[-1]; self.L.append("%s | yanlış | %s | %s" % (s[:-1] + "ٍ", w[:-1] + "ٍ", w))
    def tearDown(self): shutil.rmtree(self.d)
    def take(self, L, *a):
        f = self.d / "in.txt"; f.write_text("\n".join(L), encoding="utf-8"); o = io.StringIO()
        with contextlib.redirect_stdout(o): IN.main([str(f), "--root", str(self.d), *a])
        self.assertFalse(ARABIC.search(o.getvalue())); return o.getvalue()
    def halves(self, tag=""): return [[json.loads(l) for l in (self.d / "content/eval" / f).read_text(encoding="utf-8").splitlines()] for f in ("ustad494/owner-open%s.jsonl" % tag, "locked_ustad494%s.jsonl" % tag)]

    def test_split_in_halves_a_pair_never_parted_and_the_order_of_the_file_without_weight(self):
        self.take(self.L); O, C = self.halves(); self.assertEqual(len(O) + len(C), len(self.L)); self.assertLessEqual(abs(len(O) - len(C)), 4); self.assertLessEqual(abs(sum(bool(r["slip"]) for r in O) - sum(bool(r["slip"]) for r in C)), 1)
        k = lambda R: {IN.key(r.get("mended") or r["sentence"]) for r in R}; self.assertFalse(k(O) & k(C)); self.assertTrue(all(r["seen"] for r in O) and not any(r["seen"] for r in C))
        first = (self.d / "content/eval/locked_ustad494.jsonl").read_bytes(); shutil.rmtree(self.d / "content"); self.take(self.L[::-1]); self.assertEqual(first, (self.d / "content/eval/locked_ustad494.jsonl").read_bytes())
    def test_a_batch_is_written_once_and_a_later_one_keeps_the_sides(self):
        self.take(self.L[:60]); O, C = self.halves(); before = {IN.key(r["sentence"]) for r in C}
        with self.assertRaises(SystemExit) as e: self.take(self.L)
        self.assertIn("REFUSED", str(e.exception)); self.take(self.L, "--batch", "2"); O2, C2 = self.halves("-2"); self.assertFalse({IN.key(r["sentence"]) for r in O2} & before); self.assertTrue(before <= {IN.key(r["sentence"]) for r in C2})
    def test_lines_of_a_wrong_form_follow_the_split(self):
        self.take(self.L + ["%s | belki" % l.split(" |")[0].replace("هٰذَا", "ذٰلِكَ") for l in self.L[::4]]); a, b = (self.d / "content/eval" / f for f in ("ustad494/owner-open_rejects.jsonl", "locked_ustad494_rejects.jsonl")); self.assertTrue(a.exists() and b.exists()); self.assertEqual(json.loads(b.read_text(encoding="utf-8").splitlines()[0])["why"], "no mark «doğru» or «yanlış»")
    def test_check_writes_nothing(self): self.assertIn("nothing was written", self.take(self.L, "--check")); self.assertFalse((self.d / "content").exists())
    def test_the_form_of_a_line(self):
        ok = lambda l: IN.line(l)[0]; why = lambda l: IN.line(l)[1]
        r = ok("12. دخل الضيف البيتِ. | YANLIŞ | البيتِ | إلى البيتِ | الضيف: fâil؛ البيت: mecrûr"); self.assertEqual((r["slip"]["word"], r["mended"], r["office"]), (2, "دخل الضيف إلى البيتِ", [None, "fail", "majrur"]))
        self.assertIsNone(ok("القلم جديد | Doğru")["slip"]); self.assertEqual(ok("كان الجو باردا | doğru | كان: فعل ناقص؛ الجو: اسم كان؛ باردا: خبر كان")["office"], [None, "ismKana", "khabarKana"]); self.assertNotIn("office", ok("القلم جديد | doğru | الباب: مبتدأ"))
        for l in ("القلم جديد", "القلم جديد | belki", "القلم جديد | yanlış", "القلم جديد | yanlış | الباب | باب", "القلم جديد | yanlış | جديد | جديد", "kalem yeni | doğru", "قلم | doğru", "باب بعد باب | yanlış | باب | بابا"): self.assertTrue(why(l), l)
        self.assertNotIn("noShow", ok("جلس الولد على الكرسيُ | yanlış | الكرسيُ | الكرسيِ")); self.assertTrue(ok("جاءت زيد | yanlış | جاءت | جاء")["noShow"])
    def test_both_halves_stand_in_the_wall_by_hash(self):
        self.take(self.L); O, C = self.halves(); d = json.loads((self.d / "content/eval/ustad494/split.json").read_text(encoding="utf-8")); self.assertFalse(ARABIC.search(json.dumps(d, ensure_ascii=False).replace("iʿrāb", "")))
        sys.path.insert(0, str(APP / "tools/ml")); import ft_data as FD
        W = FD.Wall(); W.hashed = (IN.wall_hash, set(d["wall"]), d["lens"]); [self.assertTrue(W.hit(r["words"])) for r in O + C]; self.assertIsNone(W.hit(["ذهب", "الولد", "مسرعا"]))
    def test_only_the_runner_and_the_intake_know_the_closed_half(self):
        L = {p.name for p in (APP / "tools").rglob("*") if p.suffix in (".py", ".js") and "node_modules" not in p.parts and p.stat().st_size < 3e6 and "locked_ustad494" in p.read_text(encoding="utf-8", errors="ignore")}
        self.assertEqual(L, {"ustad_intake.py", "test_ustad494.py"})


if __name__ == "__main__": unittest.main()
