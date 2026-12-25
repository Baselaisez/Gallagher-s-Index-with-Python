# -*- coding: utf-8 -*-
"""(v372-FT) unit tests of the fine-tuning tools that need no torch: the per-letter diacritic labels, the plug sources, the label lists the
four tools share, the temperature scaling, the diac head's candidate scoring, and the JavaScript tokenizer of the web trial against the
Python one (Pieces) on a fixture vocabulary. Run: python3 -m unittest discover -s tools/ml/tests   (the CI step «ft tools unit tests»)."""
import json, math, os, pathlib, shutil, subprocess, sys, tempfile, unittest

ML = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ML))
import ft_data as D       # noqa: E402
import ft_train as F      # noqa: E402  (torch is imported inside main() only)
import ft_calib as K      # noqa: E402
import ft_eval as E       # noqa: E402


class Labels(unittest.TestCase):
    def test_lists_agree(self):
        self.assertEqual(D.DIAC, F.DIAC); self.assertEqual(D.DIAC, K.LAB["diac"]); self.assertEqual(D.CASES, F.CASE); self.assertEqual(D.CASES, K.LAB["case"])
        self.assertEqual(D.END_CLASSES, F.END); self.assertEqual(D.ROLES, F.ROLE); self.assertEqual(F.END, K.LAB["end"]); self.assertEqual(F.ROLE, K.LAB["role"])
        self.assertEqual(sorted(D._DMAP.values()), sorted(D.DIAC))

    def test_diac_of(self):
        self.assertEqual(D.diac_of("فُعِلَ"), ["u", "i", "a"])
        self.assertEqual(D.diac_of("فَعَلَ"), ["a", "a", "a"])
        self.assertEqual(D.diac_of("عِلْمٌ"), ["i", "o", "un"])
        self.assertEqual(D.diac_of("عَلَمٌ"), ["a", "a", "un"])
        self.assertEqual(D.diac_of("مُحَمَّدٌ"), ["u", "a", "Sa", "un"])
        self.assertEqual(D.diac_of("كِتَابًا"), ["i", "a", "-", "an", "-"])      # the tanwīn stands on the letter before the alif (canon)
        self.assertEqual(D.diac_of("هٰذَا"), ["e", "a", "-"])
        self.assertIsNone(D.diac_of("كتاب"))                                   # no mark: no label
        self.assertEqual(D.diac_of("كِتَاب"), ["i", "a", None, None])          # the ending unwritten: masked, not «no mark»
        for w in ("وَاعْلَمْ", "الْكِتَابُ", "قَالُوا", "فَاسْتَسْقَيْنَاكُمُوهُ"):
            self.assertEqual(len(D.diac_of(w)), len(D.bare(w)), w)


class Plug(unittest.TestCase):
    def write(self, lines):
        f = tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False, encoding="utf-8"); f.write("\n".join(json.dumps(x, ensure_ascii=False) for x in lines) + "\n"); f.close()
        self.addCleanup(os.unlink, f.name); return f.name

    def test_header_required(self):
        with self.assertRaises(ValueError): D.read_plug(self.write([{"id": "1", "words": []}]))
        meta = {"source": "irab-x", "license": "public domain text; own labels", "ship": True, "teach": ["end", "role"], "split": "train"}
        for bad in ({"split": "test"}, {"source": "shelf"}, {"teach": ["end", "vowels"]}):
            with self.assertRaises(ValueError): D.read_plug(self.write([{"_meta": dict(meta, **bad)}]))
        m, recs = D.read_plug(self.write([{"_meta": meta}, {"id": "a", "words": [{"w": "كَتَبَ", "role": "verb"}]}]))
        self.assertEqual(m["source"], "irab-x"); self.assertEqual(len(recs), 1)

    def test_partial_labels_masked(self):
        meta = {"source": "irab-x", "license": "t", "ship": False, "teach": ["end", "role", "case"], "split": "train"}
        import collections
        st = collections.Counter()
        rows = D.plug_rows(meta, [{"id": "a", "words": [{"w": "زَيْدٌ", "role": "mubtada", "case": "marfu"}, {"w": "قائم", "role": "khabar_x"}, {"w": "، "}]}], set(), st)
        r = rows[0]
        self.assertEqual(r["words"], ["زيد", "قائم"]); self.assertEqual(r["end"], ["un", None]); self.assertEqual(r["role"], ["mubtada", None]); self.assertEqual(r["case"], ["marfu", None])
        self.assertEqual(st["role labels outside ROLES (null)"], 1); self.assertEqual(st["words with no Arabic letter (dropped)"], 1)


class Calib(unittest.TestCase):
    def test_scale(self):
        p = [0.7, 0.2, 0.1]; self.assertEqual(K.scale(p, 1.0), p)
        q = K.scale(p, 2.0); self.assertAlmostEqual(sum(q), 1.0); self.assertLess(q[0], 0.7)

    def test_overconfident_gets_T_above_1(self):
        P = []   # says 0.95 but is right 70 % of the time
        for i in range(400): P.append(([0.95, 0.05], 0 if i % 10 < 7 else 1, "A"))
        T = K.fit_T(P); self.assertGreater(T, 1.0); self.assertLess(K.ece(P, T), K.ece(P, 1.0))

    def test_half_is_stable(self):
        self.assertEqual(K.half("x"), K.half("x")); self.assertIn(K.half("owner-1"), ("A", "B"))


class DiacRanking(unittest.TestCase):
    def one_hot(self, word):
        _, ks = E.diac_classes(word); return [[1.0 if i == k else 0.0 for i in range(len(E.DIAC))] for k in ks]

    def test_picks_the_vowelling_the_head_prefers(self):
        w = {"tier": "open", "cands": ["فَعَلَ", "فُعِلَ"], "bare": "فعل", "pd": self.one_hot("فُعِلَ")}
        self.assertEqual(E.rank_word(w, {"open": 0.0, "likely": 0.0}), 1)
        self.assertEqual(E.rank_word(w, {"open": E.NEVER, "likely": 0.0}), 0)
        self.assertEqual(E.rank_word(dict(w, tier="certain"), {"open": 0.0, "likely": 0.0}), 0)
        self.assertEqual(E.normv(E.diac_alone(w)), E.normv("فُعِلَ"))

    def test_sukun_is_no_mark_in_the_key(self):
        w = {"tier": "open", "cands": ["مِنْ", "مَنْ"], "bare": "من", "pd": self.one_hot("مِن")}
        self.assertEqual(E.rank_word(w, {"open": 0.0, "likely": 0.0}), 0)


class SupportOnly(unittest.TestCase):
    """(v373-ML) the support-only rule: the engine's first stays first; certain words are never touched; the ending / word offer is
    always one of the ENGINE's candidates; a role is offered only where the engine's role is not certain"""
    def word(self, **k):
        pe = [0.0] * len(E.END); pe[E.END.index("u")] = 0.9; pe[E.END.index("a")] = 0.1
        pr = [0.0] * len(E.ROLE); pr[E.ROLE.index("fail")] = 0.8; pr[E.ROLE.index("mubtada")] = 0.2
        w = {"tier": "open", "ce": ["a", "u"], "cands": ["زَيْدًا", "زَيْدٌ"], "pe": pe, "pd": None, "bare": "زيد", "pr": pr, "erole": "mubtada", "rtier": "likely"}
        w.update(k); return w

    def test_offers_only_the_engines_candidates(self):
        o = E.support(self.word()); self.assertEqual(o["end"], 1); self.assertEqual(o["role"], "fail")
        self.assertIsNone(E.support(self.word(ce=["a"], cands=["زَيْدًا"]))["end"])          # the model's «u» is not among the engine's offers: nothing

    def test_certain_is_never_touched(self):
        o = E.support(self.word(tier="certain", rtier="certain")); self.assertEqual(o, {"end": None, "word": None, "role": None})

    def test_silent_engine_role_is_offered(self):
        self.assertEqual(E.support(self.word(erole="", rtier="none"))["role"], "fail")

    def test_score_keeps_the_first_and_audits(self):
        w = self.word(); w.update({"gold": "u", "vow": None, "grole": "fail", "gcase": None, "ecase": "", "eralts": []})
        s = E.score([w, dict(w, tier="certain", rtier="certain")], E.NEVER, 1.0)
        self.assertEqual(s["eng"], 0); self.assertEqual(s["sup end first or offer"], 1); self.assertEqual(s["sup end offers"], 1)
        self.assertEqual(s["sup audit certain touched"], 0); self.assertEqual(s["sup audit outside the engine's offers"], 0)


class FakeTok:
    """the three things Pieces asks of a tokenizer, from the pure-Python WordPiece"""
    def __init__(self, vocab): self.v = {t: i for i, t in enumerate(vocab)}; self.unk_token_id = self.v["[UNK]"]; self.cls_token_id = self.v["[CLS]"]; self.sep_token_id = self.v["[SEP]"]
    def tokenize(self, w): return F.wordpiece(w, self.v)
    def convert_tokens_to_ids(self, ps): return [self.v.get(p, self.unk_token_id) for p in ps]


VOCAB = ["[PAD]", "[UNK]", "[CLS]", "[SEP]", "كتب", "كتاب", "##ه", "##ها", "ال", "##كتاب", "و", "##ال", "فاست", "##س", "##قين", "##اكم", "##وه", "قال", "##وا", "في", "علم", "ب", "##سم", "الله"]
WORDS = ["كتاب", "كتابه", "الكتاب", "والكتابها", "فاستسقيناكموه", "قالوا", "في", "علم", "بسم", "الله", "زيد", "ثثثثثثثثثثثثثثثثثثثثثثثث", "ب"]


@unittest.skipIf(shutil.which("node") is None, "node is not installed")
class WebTokenizer(unittest.TestCase):
    def test_js_equals_python(self):
        tok = FakeTok(VOCAB); P = F.Pieces(tok, 16)   # a short window, so that rows are cut and the owner choice is exercised
        rows = [WORDS, WORDS[::-1] + WORDS, WORDS[:3], ["كتاب"] * 30]
        py = []
        for W in rows:
            S = F.make_samples([{"words": W, "source": "x"}], P, ["end", "diac"], train=False)
            py.append([[list(s["span"]), s["ids"], s["first"], s["last"], s["chars"], s["ctok"], s["take"]] for s in S])
        meta = {"max_len": 16, "maxp": F.MAXP, "maxc": F.MAXC, "chars": "".join(F.CHARS), "cls": tok.cls_token_id, "sep": tok.sep_token_id, "pad": 0, "unk": tok.unk_token_id}
        js = r"""
const W = require(process.argv[1]); const inp = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const P = new W.Pieces(W.loadVocab(inp.vocab.join('\n')), inp.meta);
process.stdout.write(JSON.stringify(inp.rows.map(r => P.samples(r).map(s => [s.span, s.ids, s.first, s.last, s.chars, s.ctok, s.take]))));
"""
        out = subprocess.run(["node", "-e", js, str(ML / "web" / "ft_web.js")], input=json.dumps({"vocab": VOCAB, "meta": meta, "rows": rows}, ensure_ascii=False),
                             capture_output=True, text=True, encoding="utf-8", timeout=60)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(json.loads(out.stdout), py)

    def test_wordpiece_unk_and_long(self):
        v = {t: i for i, t in enumerate(VOCAB)}
        self.assertEqual(F.wordpiece("زيد", v), ["[UNK]"]); self.assertEqual(F.wordpiece("كتابه", v), ["كتاب", "##ه"]); self.assertEqual(F.wordpiece("ب" * 101, v), ["[UNK]"])
        self.assertEqual(F.char_map(["كتاب", "##ه"], "كتابه"), [0, 0, 0, 0, 1]); self.assertEqual(F.char_map(["[UNK]"], "زيد"), [0, 0, 0])


if __name__ == "__main__": unittest.main()


class FinalTest(unittest.TestCase):
    """(v373-ML) the final test's discipline, on toy files: no unseal before the freeze, a changed model refused, one read, FORCE_RERUN marked"""
    def setUp(self):
        import zipfile, hashlib
        self.d = pathlib.Path(tempfile.mkdtemp()); self.addCleanup(shutil.rmtree, self.d)
        root = self.d / "root"; run = root / "seed371"; (root / "seeds").mkdir(parents=True); run.mkdir(); (self.d / "work").mkdir()
        (root / "seeds" / "seeds.json").write_text(json.dumps({"best": str(run)}))
        (run / "model.pt").write_bytes(b"weights"); (run / "calib.json").write_text(json.dumps({"T": {}}))
        row = lambda i, sp: {"id": i, "split": sp, "source": "owner-" + sp, "group": "ibare", "words": ["زيد", "قائم"], "end": ["un", "un"], "role": ["mubtada", "khabar"], "case": ["marfu", "marfu"], "diac": [["a", "o", "un"], ["a", "-", "i", "un"]]}
        one = lambda k, L: [1.0 if x == k else 0.0 for x in L]
        pred = lambda i: {"id": i, "end": [one("un", K.LAB["end"])] * 2, "role": [one("mubtada", K.LAB["role"]), one("fail", K.LAB["role"])], "case": [one("marfu", K.LAB["case"])] * 2,
                          "diac": [[one(c, K.LAB["diac"]) for c in ["a", "o", "un"]], [one(c, K.LAB["diac"]) for c in ["a", "-", "i", "un"]]]}
        (self.d / "work" / "dev.jsonl").write_text(json.dumps(row("d1", "dev"), ensure_ascii=False) + "\n")
        (run / "pred_dev.jsonl").write_text(json.dumps(pred("d1")) + "\n")
        data = (json.dumps(row("mock-t1", "test"), ensure_ascii=False) + "\n").encode("utf-8"); self.tb = self.d / "tb.zip"
        with zipfile.ZipFile(self.tb, "w") as z:
            z.writestr("sealed/test.jsonl", data); z.writestr("test_manifest.json", json.dumps({"rows": 1, "kind": "MOCK", "mock": True, "sha256": hashlib.sha256(data).hexdigest()}))
        self.root, self.run, self.pred = root, run, pred

    def ft(self, *a):
        return subprocess.run([sys.executable, str(ML / "ft_final_test.py")] + list(a), capture_output=True, text=True)

    def test_the_discipline(self):
        R = str(self.root); S = str(self.d / "sealed")
        p = self.ft("unseal", "--root", R, "--bundle", str(self.tb), "--out", S); self.assertNotEqual(p.returncode, 0); self.assertIn("freeze", p.stdout)
        self.assertEqual(self.ft("freeze", "--root", R, "--work", str(self.d / "work"), "--bundle", str(self.tb), "--readers", "teacher=" + str(self.run)).returncode, 0)
        self.assertEqual(self.ft("unseal", "--root", R, "--bundle", str(self.tb), "--out", S).returncode, 0)
        (self.root / "final_test").mkdir(); (self.root / "final_test" / "pred_test_teacher.jsonl").write_text(json.dumps(self.pred("mock-t1")) + "\n")
        p = self.ft("score", "--root", R, "--rows", S + "/test.jsonl"); self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        res = json.loads((self.root / "final_test" / "final_test.json").read_text()); s = res["readers"]["teacher"]["parts"]["ALL"]
        self.assertTrue(res["single_read"]); self.assertEqual((s["right:end"], s["n:end"]), (2, 2)); self.assertEqual((s["right:role"], s["n:role"]), (1, 2)); self.assertEqual(s["sentence right:end"], 1)
        p = self.ft("unseal", "--root", R, "--bundle", str(self.tb), "--out", S); self.assertNotEqual(p.returncode, 0); self.assertIn("already read", p.stdout)
        self.assertEqual(self.ft("unseal", "--root", R, "--bundle", str(self.tb), "--out", S, "--force-rerun").returncode, 0)
        self.assertEqual(self.ft("score", "--root", R, "--rows", S + "/test.jsonl", "--force-rerun").returncode, 0)
        self.assertFalse(json.loads((self.root / "final_test" / "final_test.json").read_text())["single_read"])
        (self.run / "model.pt").write_bytes(b"changed")
        p = self.ft("score", "--root", R, "--rows", S + "/test.jsonl", "--force-rerun"); self.assertNotEqual(p.returncode, 0); self.assertIn("changed after the freeze", p.stdout)
