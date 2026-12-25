# -*- coding: utf-8 -*-
"""(v374-ML) the form filter and the guard of the second table: the rules, each switch, and the lists' sources. python3 -m unittest"""
import json, pathlib, subprocess, sys, unittest
ML = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ML))
import asma374


def ask(calls, names):
    N, F = asma374.build(); js = (ML / "second_prior374.js").read_text(encoding="utf-8"); js = js[:js.index("/* THE SECOND TABLE")].replace('static N = ""; static F = "";', 'static N = "%s"; static F = "%s";' % ("|".join(N), "|".join(F)))
    js += "\nAsma374.NAMES = %s; const out = %s.map(([p1, o, pv, nx]) => Lafz374.legal(o) ? Asma374.refuse(p1, o, pv || '', nx || '') : 'form'); console.log(JSON.stringify(out));" % (json.dumps(names), json.dumps(calls, ensure_ascii=False))
    r = subprocess.run(["node", "-"], input=js, capture_output=True, text=True); assert not r.returncode, r.stderr; return json.loads(r.stdout)


class Guard(unittest.TestCase):
    def test_spelling_and_fixed_words(self):
        self.assertEqual(ask([["لِلَّهِ", "لِلّهِ"], ["كَانَ", "كُنّا"], ["إِلَيْهِ", "الْيْهِ"], ["كِتَابٌ", "كِتَابٍ"], ["فِي", "فِي"]], False), ["shadda", None, "form", None, None])

    def test_names_are_a_switch_of_their_own(self):
        c = [["سُفْيَانَ", "سَفْيَانٍ"], ["سُفْيَانَ", "سُفْيَانٍ"], ["سُفْيَانَ", "سُفْيَانُ"], ["عَلِيٍّ", "عَلَيَّ", "بن"], ["عَلِيٍّ", "عَلَيَّ", "هذا"]]
        self.assertEqual(ask(c, False), [None] * 5); self.assertEqual(ask(c, True), ["stem", "diptote", None, "stem", None])

    def test_the_page_carries_these_very_lines(self):   # (v377) the page's copy is the source, word for word; the list of files is the packer's
        page = (ML.parents[1] / "prototype/reader.html").read_text(encoding="utf-8"); self.assertIn((ML / "second_prior374.js").read_text(encoding="utf-8").rstrip("\n"), page)
        a, b = (ML / "second_page377.js").read_text(encoding="utf-8").rstrip("\n").split("const MODEL377 = {};"); self.assertIn(a, page); self.assertIn(b, page)
        self.assertEqual(subprocess.run([sys.executable, str(ML / "web/pack_web.py"), "--check"], capture_output=True).returncode, 0)

    def test_lists(self):
        N, F = asma374.build(); d = dict((x.split(" ") + [""])[:2] for x in N); self.assertIn("d", d["سُفيَان"]); self.assertIn("a", d["عَلِيّ"]); self.assertNotIn("d", d["مُحَمَّد"]); self.assertGreater(len(F), 100)


if __name__ == "__main__": unittest.main()
