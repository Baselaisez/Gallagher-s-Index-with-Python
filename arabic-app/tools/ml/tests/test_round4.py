# -*- coding: utf-8 -*-
"""ft_round4.py: what a written form is, that a record which is not TRAIN is refused, and that the notebook's audit stops on a leak."""
import gzip, json, pathlib, subprocess, sys, tempfile, unittest
HERE = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(HERE))
import ft_round3 as R3, ft_round4 as R


class Round4(unittest.TestCase):
    def test_form(self):
        self.assertEqual(R.form("الْكِتَابُ"), R.form("وَالْكِتَابِ"))          # the ending and the prefixes are not the form
        self.assertEqual(R.form("الشَّمْسُ"), R.form("شَمْسٌ"))                 # nor the doubling that the article brings
        self.assertNotEqual(R.form("عَلِمَ"), R.form("عُلِمَ")); self.assertNotEqual(R.form("قَدَرَ"), R.form("قَدَّرَ"))
        self.assertIsNone(R.form("كتاب")); self.assertIsNone(R.form("مِن"))

    def test_only_train(self):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "x.jsonl"; p.write_text(json.dumps({"id": "a", "split": "test", "arabic": "x"}) + "\n")
            with self.assertRaises(AssertionError): R.irab_rows(p)

    def bundle(self, d, leak):
        d = pathlib.Path(d); (d / "work").mkdir(parents=True); letters = "ابتثجحخدذرزسشصضطظعغفقكلمنهوي"
        word = lambda k: "".join(letters[(k // 28 ** j) % 28] for j in range(4))
        row = lambda k, s, **x: dict({"id": "%s%d" % (s, k), "source": s, "split": "train", "group": "g%d" % k, "license": R3.ALLOWED[s], "words": [word(k * 40 + i) for i in range(12)], "teach": ["diac"]}, **x)
        T = [row(k, "shelf") for k in range(120)]; T.append({"id": "sh:7:3:1", "source": "shamela", "split": "train", "group": "b7", "license": R.LICENSE, "words": [word(9000 + i) for i in range(12)], "teach": ["diac"]})
        S = [dict(row(500, "shelf"), source="sel-shelf", split="dev")]; B = [{"id": "b", "source": "bare", "split": "train", "group": "b1", "words": [word(12000 + i) for i in range(12)]}]
        if leak: T.append(dict(S[0], id="z", source="shelf", split="train", group="other"))
        for n, X in (("train", T), ("dev", S)): (d / "work" / (n + ".jsonl")).write_text("".join(json.dumps(r) + "\n" for r in X))
        with gzip.open(d / "bare.jsonl.gz", "wt") as o: o.write(json.dumps(B[0]) + "\n")
        (d / "wall.bin").write_bytes(b"".join(R3.dig("wall %d" % i) for i in range(1100)))
        man = {"tiny": True, "test_rows": 0, "made": "x"}; man["sha256"] = {str(p.relative_to(d)): R3.sha256(p) for p in d.rglob("*") if p.is_file()}
        (d / "manifest.json").write_text(json.dumps(man))
        return subprocess.run([sys.executable, str(HERE / "ft_round4.py"), "audit", "--dir", str(d)], capture_output=True, text=True)

    def test_audit(self):
        with tempfile.TemporaryDirectory() as d:
            p = self.bundle(d + "/a", False); self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            p = self.bundle(d + "/b", True); self.assertNotEqual(p.returncode, 0); self.assertIn("HATA", p.stdout)


if __name__ == "__main__": unittest.main()
