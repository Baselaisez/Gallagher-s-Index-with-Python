# -*- coding: utf-8 -*-
"""(v374-ML) round 3's audit must stop on every planted fault, and pass a clean bundle. No real data: every row here is made up."""
import gzip, hashlib, json, os, pathlib, subprocess, sys, tempfile, unittest

ML = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ML))
import ft_round3 as R   # noqa: E402

W = "كتب زيد في بيت عمرو ثم خرج الى السوق مع بكر".split()
S = "قرا خالد على باب دار سعيد قبل صلاة الفجر وحده".split()
B = "نظر شيخ من وراء ستر رقيق نحو جبل بعيد هناك".split()
SECRET = "هذه جملة محفوظة لا يجوز ان تدخل في تدريب ابدا".split()


def lab(i, src, words, group, split="train", **k):
    return dict({"id": i, "source": src, "split": split, "group": group, "license": R.ALLOWED[{v: a for a, v in R.SEL.items()}.get(src, src)], "ship": True, "teach": ["end"], "words": words}, **k)


class Audit(unittest.TestCase):
    def run_audit(self, train=(), sel=(), bare=(), extra=None, spoil=None):
        with tempfile.TemporaryDirectory() as t:
            d = pathlib.Path(t); (d / "work").mkdir()
            dump = lambda rows: "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
            (d / "work/train.jsonl").write_text(dump([lab("a:1", "shelf", W, "a")] + list(train)), encoding="utf-8")
            (d / "work/dev.jsonl").write_text(dump([lab("b:1", "sel-shelf", S, "b", "dev")] + list(sel)), encoding="utf-8")
            with gzip.open(d / "bare.jsonl.gz", "wt", encoding="utf-8") as o: o.write(dump([{"id": "bare:1", "source": "bare", "split": "train", "group": "b1", "words": B}] + list(bare)))
            G = {R.dig(x) for x in R.items(SECRET)} | {hashlib.blake2b(str(i).encode(), digest_size=8).digest() for i in range(1200)}
            (d / "wall.bin").write_bytes(b"".join(sorted(G)))
            if extra: (d / extra).write_text("{}\n")
            man = {"made": "x", "test_rows": 0, "sha256": {str(p.relative_to(d)): R.sha256(p) for p in d.rglob("*") if p.is_file()}}
            (d / "manifest.json").write_text(json.dumps(man))
            if spoil: (d / spoil).write_bytes((d / spoil).read_bytes() + b"\n")
            return subprocess.run([sys.executable, str(ML / "ft_round3.py"), "audit", "--dir", t], capture_output=True, text=True, env=dict(os.environ, PYTHONIOENCODING="utf-8"))

    def stops(self, words, **k):
        p = self.run_audit(**k); self.assertNotEqual(p.returncode, 0, p.stdout); self.assertTrue(any("HATA" in l and words in l for l in p.stdout.splitlines()), p.stdout)

    def test_clean(self): p = self.run_audit(); self.assertEqual(p.returncode, 0, p.stdout + p.stderr); self.assertNotIn("HATA", p.stdout)
    def test_changed_file(self): self.stops("sha256", spoil="wall.bin")
    def test_test_file(self): self.stops("test dosyası", extra="work/test.jsonl")
    def test_test_row(self): self.stops("TEST satırı", train=[lab("k:1", "owner", B[:3], "k", "test")])
    def test_gpl_row(self): self.stops("GPL", train=[dict(lab("g:1", "shelf", B[:3], "g"), license="Tashkeela GPL-2.0")])
    def test_unlisted_source(self): self.stops("izin listesinde", train=[dict(lab("g:1", "shelf", B[:3], "g"), source="shamela373")])
    def test_book_labels(self): self.stops("görev etiketi", train=[lab("86:1", "quran-roles", B[:3], "sura 1", role=["verb", None, None])])
    def test_vowelled_classical(self): self.stops("yalnız harf", bare=[{"id": "x", "source": "bare", "split": "train", "group": "b1", "words": ["كَتَبَ", "زيد"]}])
    def test_locked_sentence(self): self.stops("kilitli", bare=[{"id": "x", "source": "bare", "split": "train", "group": "b1", "words": ["و"] + SECRET}])
    def test_selection_leak(self): self.stops("seçim kümesi", bare=[{"id": "x", "source": "bare", "split": "train", "group": "b1", "words": S}])
    def test_split_unit(self): self.stops("seçim kümesi", train=[lab("b:2", "shelf", B[:3], "b")])


class ExtraWall(unittest.TestCase):
    def test_digests_catch_a_four_word_run_and_print_no_word(self):
        with tempfile.TemporaryDirectory() as t:
            f = pathlib.Path(t) / "x.csv"; f.write_text("id,harekesiz\n1," + " ".join(SECRET) + "\n", encoding="utf-8"); o = pathlib.Path(t) / "d.bin"
            p = subprocess.run([sys.executable, str(ML / "ft_round3.py"), "digests", "--csv", str(f), "--column", "harekesiz", "--out", str(o)], capture_output=True, text=True)
            self.assertEqual(p.returncode, 0, p.stderr); self.assertFalse(any(w in p.stdout for w in SECRET))
            raw = o.read_bytes(); G = {raw[i:i + 8] for i in range(0, len(raw), 8)}
            self.assertTrue(R.hit(["قال"] + SECRET[2:6] + ["نعم"], G)); self.assertFalse(R.hit(W, G))


if __name__ == "__main__": unittest.main()
