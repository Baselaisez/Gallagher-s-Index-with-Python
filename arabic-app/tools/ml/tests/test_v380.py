# -*- coding: utf-8 -*-
"""(v380-DIR) unit tests of the corrections of the review of 23 Dec 2026 in the data and export tools; no torch, no page, no text of an
owner's row (made-up words only). Run: python3 -m unittest discover -s tools/ml/tests"""
import argparse, collections, json, pathlib, re, shutil, subprocess, sys, tempfile, types, unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parents[3]
for d in ("tools/ml", "tools"): sys.path.insert(0, str(ROOT / d))
import ft_data as D       # noqa: E402
import ft_export as X     # noqa: E402  (torch, onnx: inside main() only)
import ft_train as F      # noqa: E402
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
        n = sum(1 for r in D.read_jsonl(ROOT / "content/eval/owner_sentences.jsonl") for x in r["expect"]["words"] if str(x.get("case") or "").startswith("text:")); self.assertEqual(n, 0)   # no dash stored as a value


class WordRefutes(unittest.TestCase):
    """the book says «مَنْ مبتدأ»; the label stood on the text's «مِنْ»"""
    def claim(self, **k): return dict({"cls": "noun", "role": "mubtada", "phrase": "«مَنْ» مبتدأ", "named": "quoted"}, **k)

    def test_both_gates(self):
        for w in ("مِنْ", "وَمِنْ", "فَمِنَ", "مِنِ", "مِّن", "وَمِّنْ", "لَمِنَ", "«مِنْ»", "مِنۡ،"):   # with the shadda of the joined nūn, the lām, a mark of the print
            for c in (self.claim(), self.claim(phrase="«مِنْ» مُبْتَدَأٌ"), self.claim(role="majrur", phrase="مجرور")):   # the print's own «مِنْ مبتدأ» too
                self.assertIsNone(IC.gate(c, w)[0], w); self.assertIsNone(IC.gate_llm(c, w, "إِلَى")[0], w)
        for w in ("هُوَ", "وَهُوَ", "فهو"):
            c = {"cls": "verb", "phrase": "وهو فعل ماض"}; self.assertIsNone(IC.gate(c, w)[0], w); self.assertIsNone(IC.gate_llm(c, w)[0], w)

    def test_what_stays(self):
        for w in ("مَنْ", "مَّنْ", "وَمَنْ", "فَمَنْ", "من"): self.assertIsNotNone(IC.gate(self.claim(), w)[0], w)
        self.assertIsNotNone(IC.gate({"cls": "particle", "phrase": "«مِنْ» حرف جر"}, "مِنْ")[0])
        for c, w in (("noun", "فَمَنِ"), ("noun", "مِنًى"), ("noun", "مِنَّةٌ"), ("noun", "هُوَ"), ("verb", "هَوَى"), ("verb", "وَهَنَ"), ("verb", "هَمَّ")): self.assertIsNone(IC.word_refutes(c, w), w)

    def test_the_loader_masks_and_the_files_are_clean(self):
        from tashkil_common import MARK
        rec = {"id": "ih:x:1", "book": "x", "text": "كِتَابٌ مِنْ زَيْدٍ", "words": [{"i": 0, "w": "كِتَابٌ", "cls": "noun", "role": "mubtada", "phrase": "مبتدأ"}, {"i": 1, "w": "مِنْ", "cls": "noun", "role": "mubtada", "phrase": "مبتدأ"}, {"i": 2, "w": "زَيْدٍ"}]}
        got = []; D.I372._rows([rec], "iarab-hadith", "train", lambda *a, **k: got.append(a) or a, D.clean, D.bare, MARK, True, lambda r: r["book"])
        self.assertEqual(got[0][6], ["mubtada", None, None])
        self.assertIn("word_refutes(", (ROOT / "tools/llm/edu_sft.py").read_text(encoding="utf-8"))   # the other reader of these files
        for f in ("iarab372_quran_train", "iarab372_quran_dev", "iarab372_quran_retired", "iarab372_hadith_train", "iarab372_hadith_dev"):
            for r in D.read_jsonl(ROOT / "content/eval" / (f + ".jsonl")):
                for w in r["words"]:
                    for c in [w] + (w.get("src") or []): self.assertFalse(c.get("cls") and IC.word_refutes(c["cls"], w["w"]), "%s #%d" % (r["id"], w["i"]))


@unittest.skipIf(shutil.which("node") is None, "node is not installed")
class LockedFloor(unittest.TestCase):
    """--floor of the locked vowelling test, in a folder that holds the tool and a floor file and NO locked set: it must answer before it reads"""
    def run_with(self, floor):
        with tempfile.TemporaryDirectory() as d:
            t = pathlib.Path(d); (t / "tools").mkdir(); (t / "content/eval").mkdir(parents=True); shutil.copy(ROOT / "tools/eval_locked_vowel.js", t / "tools")
            (t / "content/eval/locked_vowel_floor.json").write_text(json.dumps(floor), encoding="utf-8")
            tool = str(t / "tools/eval_locked_vowel.js"); r = subprocess.run(["node", tool, "--floor"], capture_output=True, text=True, encoding="utf-8", timeout=60)
            js = "const L=require(process.argv[1]);const z={whole:[70,100],stem:[0,0],ending:[0,0],pEnding:[0,0],offered:[0,0],tier:{certain:[9,10]},crashes:0,empties:0};process.stdout.write(JSON.stringify(L.floors(z)))"
            f = subprocess.run(["node", "-e", js, tool], capture_output=True, text=True, encoding="utf-8", timeout=60); return r, json.loads(f.stdout)

    def test_no_floor_is_a_failure_and_a_floor_is_compared(self):
        r, f = self.run_with({"floor_v369_gpl_prior": {"whole": 77.0}, "locked8": {"whole": 71.2}})
        self.assertEqual(r.returncode, 1); self.assertIn("no floor is pinned", r.stderr); self.assertEqual(len(f), 1)
        self.assertIn("no floor is pinned", f[0])
        r, f = self.run_with({"floor": {"whole": 77.0}}); self.assertNotIn("no floor is pinned", r.stderr); self.assertEqual(len(f), 1); self.assertIn("below the pinned floor 77", f[0])
        self.assertEqual(self.run_with({"floor": {"whole": 69.0}})[1], [])

    def test_the_old_priors_figures_are_history(self):
        F = json.loads((ROOT / "content/eval/locked_vowel_floor.json").read_text(encoding="utf-8"))
        self.assertIn("floor_v369_gpl_prior", F); self.assertNotEqual(F.get("floor"), F["floor_v369_gpl_prior"]); self.assertTrue(F["locked8"] and F["devside8"])


class TestRowsGuard(unittest.TestCase):
    """.rgignore and .gitattributes keep the files with TEST rows out of a careless search; tried in a throwaway repository with made-up rows"""
    HELD = ("arabic-app/content/eval/locked_new.jsonl", "arabic-app/content/eval/owner_sentences.jsonl", "arabic-app/content/eval/hadith372_wall.json", "arabic-app/research/owner-sentences/x.csv", "arabic-app/research/owner-sentences/sub/y.txt")
    OPEN = ("arabic-app/content/eval/roles_dev.jsonl", "arabic-app/content/eval/locked_vowel_floor.json", "arabic-app/research/sources/a.txt")

    def test_one_list(self):
        rd = lambda n: [l.split()[0] for l in (ROOT.parent / n).read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith(("#", "* ")) and "filter=" not in l]   # (v489) the page's own filter line (v380-SIZE) holds no rows
        last = lambda x: x.replace("/**", "/").rstrip("/").split("/")[-1]
        self.assertEqual([last(x) for x in rd(".rgignore")], [last(x) for x in rd(".gitattributes")]); self.assertEqual(len(rd(".rgignore")), 4)

    @unittest.skipIf(shutil.which("git") is None, "git is not installed")
    def test_searches_print_no_row(self):
        with tempfile.TemporaryDirectory() as d:
            t = pathlib.Path(d); run = lambda *a, **k: subprocess.run(a, cwd=k.get("cwd", d), capture_output=True, text=True, encoding="utf-8", timeout=60)
            for n in (".rgignore", ".gitattributes"): shutil.copy(ROOT.parent / n, t / n)
            for f in self.HELD + self.OPEN: (t / f).parent.mkdir(parents=True, exist_ok=True); (t / f).write_text("zaydun ROW\n", encoding="utf-8")
            run("git", "init", "-q"); run("git", "add", "-A"); run("git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "x")
            for f in self.HELD + self.OPEN: (t / f).write_text("zaydun ROW2\n", encoding="utf-8")
            for out in (run("git", "grep", "zaydun").stdout, run("git", "diff").stdout, run("git", "log", "-p").stdout):
                self.assertIn("zaydun ROW", out)      # the open files are printed as before
                for block in re.split("(?m)^diff --git ", out):
                    for f in self.HELD: self.assertNotRegex(block if block.startswith("a/" + f) else "\n".join(l for l in out.splitlines() if l.startswith(f)), "ROW")
            if shutil.which("rg"):
                for cwd in (d, str(t / "arabic-app")):      # our commands run in arabic-app/
                    out = run("rg", "zaydun", ".", cwd=cwd).stdout; self.assertEqual(len(out.splitlines()), len(self.OPEN), out)
                self.assertIn("ROW2", run("rg", "zaydun", self.HELD[1]).stdout)      # a file named by its path is read: nothing of ours is blinded

    def test_no_tool_searches_with_rg(self):
        bad = [p.name for e in ("py", "js", "sh") for p in (ROOT / "tools").rglob("*." + e) if p.name != "test_v380.py" and p.stat().st_size < 3e6 and re.search(r"""["'`]rg["'` ]|^\s*rg -|\bripgrep\b""", p.read_text(encoding="utf-8", errors="replace"), re.M)]
        self.assertEqual(bad, [])


class Export(unittest.TestCase):
    TOK = types.SimpleNamespace(unk_token_id=1, cls_token_id=2, sep_token_id=3)

    def web(self, m, P):
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(sys.modules, {"onnxruntime": types.SimpleNamespace(__version__="0")}), mock.patch("builtins.print"):
            t = pathlib.Path(d); (t / "vocab.txt").write_text("[PAD]\n"); (t / "m.onnx").write_bytes(b"x")
            X.web_files(argparse.Namespace(web=str(t / "w"), base=d, run=d, web_variant="w4", web_n=5), str(t / "m.onnx"), None, [], P, 0, None, ["end"], None, self.TOK, m)
            return json.loads((t / "w/meta.json").read_text(encoding="utf-8"))

    def test_the_window_is_the_runs(self):
        self.assertEqual([X.run_max_len(m) for m in ({"max_len": 96}, {"max_len": None}, {})], [96, 128, 128])
        self.assertEqual(self.web({"max_len": 96}, F.Pieces(self.TOK, 96))["max_len"], 96); self.assertEqual(self.web({}, F.Pieces(self.TOK, 128))["max_len"], 128)
        with self.assertRaises(AssertionError): self.web({"max_len": 96}, F.Pieces(self.TOK, 128))
        self.assertIsNone(re.search(r"Pieces\(tok, *\d", (ROOT / "tools/ml/ft_export.py").read_text(encoding="utf-8")))

    def test_reduced_range_variants(self):
        self.assertEqual([v for v in X.INT8 if v.endswith("_rr")], ["int8_rr", "int8pc_rr", "int8head_rr", "int8pchead_rr"])
        self.assertTrue(set(v for v in X.ALL if v.startswith("int8")) < set(X.INT8)); self.assertFalse(any(v.endswith("_rr") for v in X.ALL))   # asked for by name
        self.assertIn('reduce_range=v.endswith("_rr")', (ROOT / "tools/ml/ft_export.py").read_text(encoding="utf-8"))
        old = X.cpu_kind("model name\t: Xeon A\nflags\t\t: fpu avx2 avx512f avx512bw\n"); new = X.cpu_kind("model name\t: Xeon B\nflags\t\t: fpu avx2 avx_vnni avx512_vnni\n")
        self.assertEqual((old["name"], old["vnni"], new["vnni"], old["flags"]), ("Xeon A", False, True, ["avx2", "avx512bw", "avx512f"])); self.assertFalse(X.cpu_kind("")["vnni"])


if __name__ == "__main__": unittest.main()
