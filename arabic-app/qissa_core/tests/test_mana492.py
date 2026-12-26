"""(v492-FIL) what a verb means where it stands: the shared fixture, the endings by rule, and the shelf's own share."""
import json
import re
import sys
import unittest
from pathlib import Path

from qissa_core import mana492

FIX = Path(__file__).parent / "fixtures/mana492.json"


def cases():
    for c in json.loads(FIX.read_text(encoding="utf-8"))["cases"]:
        toks = [dict(t, surface=t["s"]) for t in c["tokens"]]
        yield c, mana492.of(toks[c["i"]], {"tokens": toks, "translation": c["translation"]}, c["i"], c["entry"], why=True)


class Mana492(unittest.TestCase):
    def test_fixture(self):
        n = 0
        for c, r in cases():
            n += 1
            if "silent" in c:
                self.assertEqual(c["silent"], r.get("silent"), c["at"])
            else:
                self.assertEqual((c["tr"], c["en"], c["kind"]), (r.get("tr"), r.get("en"), r.get("kind")), c["at"])
        self.assertGreater(n, 120)

    def test_turkish_endings(self):
        say = lambda s, k, p=0, neg=False, pas=False: mana492.Tr(s, pas).say(k, p, neg)
        for want, got in [("yardım etti", say("yardım et", "past")), ("yardım ediyor", say("yardım et", "yor")), ("yardım eder", say("yardım et", "aor")), ("yardım etmedi", say("yardım et", "past", 0, True)),
                          ("yardım etmeyecek", say("yardım et", "fut", 0, True)), ("yardım etsin", say("yardım et", "opt")), ("yardım et", say("yardım et", "imp", 6)), ("yardım edildi", say("yardım et", "past", 0, False, True)),
                          ("ettim", say("et", "past", 12)), ("ettin", say("et", "past", 6)), ("ettiler", say("et", "past", 2)), ("gidiyorlardı", say("git", "yordu", 2)), ("diyor", say("de", "yor")), ("yiyecek", say("ye", "fut")),
                          ("bulundu", say("bul", "past", 0, False, True)), ("açılmaz", say("aç", "aor", 0, True, True)), ("gelir", say("gel", "aor")), ("keser", say("kes", "aor")), ("anlıyorum", say("anla", "yor", 12)), ("çalışırlar", say("çalış", "aor", 2)),
                          ("kabul etmedi", say("kabul etme", "past")), ("gelmem", say("gel", "aor", 12, True)), ("gitmeyiz", say("git", "aor", 13, True)), ("okurdu", say("oku", "aordu")), ("yazılacak", say("yaz", "fut", 0, False, True))]:
            self.assertEqual(want, got)

    def test_english_endings(self):
        say = mana492.en_say
        for want, got in [("helped", say("help", "past")), ("I helped", say("help", "past", 12)), ("did not help", say("help", "past", 0, True)), ("will not help", say("help", "fut", 0, True)), ("help!", say("help", "imp", 6)),
                          ("was helped", say("help", "past", 0, False, True)), ("they went out", say("go out", "past", 2)), ("you do not know", say("know", "aor", 6, True)), ("is running", say("run", "yor")), ("exalted himself", say("exalt oneself", "past"))]:
            self.assertEqual(want, got)

    def test_silent_where_nobody_says(self):
        tok = {"s": {"full": "نَصَرَ"}, "surface": {"full": "نَصَرَ"}, "lex": "nasara", "pos": "verb"}
        e = {"lemma": "نَصَرَ", "root": "ن ص ر", "gloss": {"tr": "yardım etmek", "en": "to help"}}
        self.assertIsNone(mana492.of(tok, {"tokens": [tok], "translation": {}}, 0, e))            # no line of iʿrāb: no tense
        tok["irab"] = {"ar": "فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى الْفَتْحِ"}
        self.assertEqual("yardım etti", mana492.of(tok, {"tokens": [tok], "translation": {}}, 0, e)["tr"])
        self.assertIsNone(mana492.of(tok, {"tokens": [tok], "translation": {"tr": "Yardım edecek."}}, 0, e))   # the line speaks of another tense
        self.assertIsNone(mana492.of(dict(tok, pos="noun"), {"tokens": [tok], "translation": {}}, 0, e))

    def test_shelf_voice_and_doer(self):
        """what the line of a verb says of itself is never turned round: a passive is no active, «thou» no «he», «lan» no «yes»"""
        sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
        import mana492_fixture
        n, bad = [0, 0, 0], []
        for st, _, ch, s, i, t, e in mana492_fixture.shelf():
            r = mana492.of(t, s, i, e)
            if not r:
                continue
            a, w, f = mana492.bare(t["irab"]["ar"]), t["surface"]["full"], r["f"]
            seg = re.sub("^[وف][ًٌٍَُِّْ]*", "", w) if re.match("^(?:الواو|الفاء)", a) else w
            if re.search("فعل ماض", a) and re.search("^(?!اُ)[ء-ي]ُ[ء-ي]ّ?[َُِّْ]*[ء-ي]ِ|^[ء-ي]ّ?ُ[ء-ي]ّ?ِ", seg) and not re.match("(?:.ا|آ).$", mana492.bare(e["lemma"])):
                n[0] += 1
                f["v"] == "pas" or bad.append((st, ch, w, "voice", r["tr"]))
            if re.search("ضمير المخاطب|تاء الفاعل", a) and re.search("ت[َِ]$", seg):
                n[1] += 1
                f["p"] in (6, 9) or bad.append((st, ch, w, "doer", r["tr"]))
            if i and mana492.bare(s["tokens"][i - 1]["surface"]["full"]) in ("لن", "لم") and "لِ" not in s["tokens"][i - 1]["surface"]["full"] and re.search("مجزوم|منصوب|نون النسوة", a) and not f["cited"]:
                n[2] += 1
                r["neg"] or bad.append((st, ch, w, "not", r["tr"]))
        self.assertEqual([], bad[:8])
        self.assertTrue(n[0] > 450 and n[1] > 100 and n[2] > 220, n)

    def test_shelf_senses(self):
        """a sense the dictionary keeps for one object, one preposition or one story is not said of every verb: God is not «mentioned with blame», a man called is not «prayed»"""
        sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
        import mana492_fixture
        n, bad = 0, []
        for st, _, ch, s, i, t, e in mana492_fixture.shelf():
            r = mana492.of(t, s, i, e)
            if not r:
                continue
            tr, en = r["tr"] or "", r["en"] or ""
            n += 1
            if ("ayıplayarak" in tr and ", " in tr) or re.search("birine söyle(?:di|n)", tr) and "ilkā" in tr or "bastı" in tr and "vurdu" in tr or "tam alındı" in tr or ("çağır" in tr and re.search("pray", en) and "dua" not in tr) \
                    or ("takdir et" in tr and re.search("güç yetir|gücü", s["translation"]["tr"]) and mana492.bare(s["tokens"][min(i + 1, len(s["tokens"]) - 1)]["surface"]["full"]) in ("على", "أن")):
                bad.append((st, ch, t["surface"]["full"], tr, en))
        self.assertEqual([], bad[:8])
        self.assertGreater(n, 19000)

    def test_where_the_sentence_uses_the_verb_otherwise(self):
        """(v494-HCV) «yok» only where the line says there is none; «ibadet» of God though «tap-» stands for the idols in the same line; and no «taşıdı» of a child borne or a man driven to something"""
        sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
        import mana492_fixture
        want = {("al-usul-al-munifa", "8", "s4", 8): "değil", ("al-usul-al-munifa", "8", "s4", 17): "değil", ("al-usul-al-munifa", "24", "s8", 24): "yok"}
        got, bad, n, quiet = {}, [], 0, 0
        for st, _, ch, s, i, t, e in mana492_fixture.shelf():
            k = (st, ch, s["id"], i)
            L = mana492.bare(e["lemma"]) if e else ""
            if k not in want and L != "حمل":
                continue
            r = mana492.of(t, s, i, e)
            say = (r or {}).get("tr") or ""
            if k in want:
                got[k] = say
            if L == "حمل" and "ّ" not in e["lemma"]:
                n += 1
                tr = s["translation"]["tr"].lower()
                if re.search(r"\b(?:hamile|sevk|sürükle|zorla)", tr) and not re.search("taşı|yükle|yüklü", tr):
                    quiet += 1
                    not re.search("taşı|yükle", say) or bad.append((k, say))
        self.assertEqual(want, {k: got.get(k) for k in want})
        self.assertEqual([], bad[:8])
        self.assertTrue(n > 20 and quiet > 0, (n, quiet))


if __name__ == "__main__":
    unittest.main()
