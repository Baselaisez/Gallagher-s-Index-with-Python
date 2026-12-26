"""(v494-HCV-M) What the hoca answered about texts, glosses, lines, lessons and terms stands where it should, and at every place of its kind.

Each rule below fails on the content as it was before his answers: HCV494_ROOT=<an older checkout's arabic-app> python3 -m unittest qissa_core.tests.test_hoca494
"""
import copy, json, os, re, sys, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
ROOT = Path(os.environ.get("HCV494_ROOT") or HERE)
sys.path.insert(0, str(HERE / "tools"))
import hoca492  # noqa: E402

bare = lambda s: re.sub("[\u064b-\u065f\u0670\u0640\u06d6-\u06ed]", "", s or "")
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))


def shelf():
    if not hasattr(shelf, "d"):
        shelf.G, shelf.d = {}, []
        for f in sorted((ROOT / "content/samples").glob("*/glossary.json")):
            sid = f.parent.name; g = J(f); shelf.G[sid] = g.get("entries", g)
            for c in sorted(f.parent.glob("chapters/*.json")):
                shelf.d += [(sid, c.stem, s["id"], i, t, s) for s in J(c)["sentences"] for i, t in enumerate(s["tokens"])]
    return shelf.d


def gloss(x): return ((shelf.G[x[0]].get(x[4].get("lex")) or {}).get("gloss") or {}).get("tr", "")
def at(x): return ":".join(map(str, x[:4])) + " " + x[4]["surface"]["full"]
def ar(x): return (x[4].get("irab") or {}).get("ar") or ""


class TheLedger(unittest.TestCase):
    def test_every_answer_is_in_order_and_a_change_is_seen(self):
        L = J(hoca492.CEVAP)["entries"]
        self.assertEqual([hoca492.cevap_bad(e) for e in L], [""] * 56)
        by = {e["id"]: e for e in L}
        for i, k, v in (("met-081", "read", dict(by["met-081"]["read"], ar="x")), ("ogr-001", "terms", {"marfu": "x"}), ("ogr-043", "lesson", {"id": "e4", "sha256": "x"}),
                        ("hat-001", "n", 23), ("hat-001", "date", "2999-01-01"), ("hat-001", "chose", ""), ("hat-001", "state", "not applied"), ("met-043", "places", ["qisas-al-nabiyyin-1:19:s14:99"])):
            e = copy.deepcopy(by[i]); e[k] = v; self.assertTrue(hoca492.cevap_bad(e), (i, k))
        self.assertEqual(by["hat-003"]["words"], "Böyle adâba dair şeylere azami dikkat edelim.")


class TheShelf(unittest.TestCase):
    k = 0

    def none(self, L):          # each rule of a test speaks for itself
        self.k += 1
        with self.subTest(rule=self.k): self.assertEqual([at(x) for x in L][:8], [])

    def test_glosses(self):
        S = shelf()
        self.none([x for x in S if re.fullmatch("[وف]?هل", bare(x[4]["surface"]["full"])) and gloss(x).startswith("hâl")])                                      # hat-001
        self.none([x for x in S if bare(x[4]["surface"]["full"]) in ("قل", "يخلق", "فسره") and not x[4]["surface"]["full"].startswith("يُ") and re.search("az olmak|caymak|sevindirmek", gloss(x))])               # hat-002
        self.none([x for x in S if x[4]["surface"]["full"] == "آدَمُ" and "yokluk" in gloss(x)])                                                                 # hat-003
        self.none([x for x in S if re.search("(?:يُوسُف|يَعْقُوب)[َُِ]?$", x[4]["surface"]["full"]) and not re.search("Y[uû]suf|Ya'?k", gloss(x))])
        self.none([x for x in S if x[0] in ("qisas-al-nabiyyin-1", "qisas-al-nabiyyin-4") and re.search("(?:يُوسُف|يَعْقُوب)[َُِ]?$", x[4]["surface"]["full"]) and "aleyhisselâm" not in gloss(x)])
        # the names a person bears are not another person, nor a thing (hat-003, second reading): the companions, the prophet Yahya, and the grammarian and the reader who are no prophets
        say = {("al-usul-al-munifa", "28", "s3", 15): "Berâ b", ("al-usul-al-munifa", "12", "s3", 3): "Sevbân", ("al-usul-al-munifa", "35", "s2", 8): "Sâbit", ("al-usul-al-munifa", "14", "s24", 19): "Ensârî",
               ("al-usul-al-munifa", "34", "s2", 7): "Muâviye b. İshâk", ("al-kafiya", "45", "s4", 17): "Yûnus b. Habîb", ("marah-al-arwah", "30", "s2", 1): "Yûnus b. Habîb", ("shudhur-al-dhahab", "64", "s4", 12): "Kālûn"}
        got = {x[:4]: gloss(x) for x in S if x[:4] in say}; self.k += 1
        with self.subTest(rule=self.k): self.assertEqual({q: got.get(q) for q in say if say[q] not in (got.get(q) or "")}, {})
        yahya = [x for x in S if x[0] in ("qisas-al-nabiyyin-4", "zakariyya-wa-yahya") and re.search("يَحْيَى$", x[4]["surface"]["full"]) and x[4].get("pos") != "verb"]
        self.assertGreaterEqual(len(yahya), 8); self.none([x for x in yahya if "aleyhisselâm" not in gloss(x)])
        self.none([x for x in S if x[0] != "talkhis-al-miftah" and "Ebû Temmâm'ın memdûhu" in gloss(x)])
        want = {"hamala": ("حَمَلَ", "^taşımak"), "qama": ("قَامَ", "kalkmak|ayakta durmak"), "salla": ("صَلَّى", "^namaz kılmak|salât etmek"), "sallama": ("سَلَّمَ", "sel[âa]m")}   # hat-009, hat-010
        E = [(s, k, e["gloss"]["tr"]) for s, g in shelf.G.items() for k, e in g.items() if k in want and e["lemma"] == want[k][0]]
        self.assertGreater(len(E), 100); self.k += 1
        with self.subTest(rule=self.k): self.assertEqual([x for x in E if not re.search(want[x[1]][1], x[2])][:6], [])
        self.assertGreaterEqual(sum("yerine göre: idi, -dır, vardı" in ((g.get("kana") or {}).get("gloss") or {}).get("tr", "") for g in shelf.G.values()), 167)    # hat-018, his note

    def test_there_was(self):
        L = {f"{x[0]}:{x[1]}:{x[2]}:{x[3]}": x for x in shelf()}
        P = next(e for e in J(hoca492.CEVAP)["entries"] if e["id"] == "hat-018")["places"]
        V = [q for q in P if "/" not in q]; self.assertEqual(len(V), 54); self.assertEqual([q for q in V if "«vardı»" not in (L[q][4]["irab"].get("tr") or "")], [])

    def test_lines(self):
        S = shelf()
        self.none([x for x in S if re.search("فِعْلُ أَمْرٍ", ar(x)) and "عَلَى السُّكُونِ، وَوَاوُ الْجَمَاعَةِ" in ar(x)])                                          # hat-019
        self.none([x for x in S if re.match(r"\s*بِال(?:فَتْحَةِ|ْفَتْحَةِ|ْكَسْرَةِ|كَسْرَةِ|ضَّمَّةِ|ْأَلِفِ|ْيَاءِ)", ar(x))])                                                             # hat-022
        self.none([x for x in S if re.search("(?:دينكم|دون|حين)$", bare(x[4]["surface"]["full"])) and re.match("[وفبل]?(?:دين|دون|حين)", bare(x[4]["surface"]["full"])) and "جَمْعُ مُذَكَّرٍ سَالِمٌ" in ar(x)])   # met-047
        self.none([x for x in S if re.search("زكات(?:ه|ها|هم|ك|كم)?$", bare(x[4]["surface"]["full"])) and "جَمْعُ مُؤَنَّثٍ سَالِمٌ" in ar(x)])                     # met-048
        self.none([x for x in S if x[4]["surface"]["full"] == "أَلَّا" and "اسْتِثْنَاء" in ar(x)])                                                               # met-049
        self.none([x for x in S if x[4]["surface"]["full"] == "يَرَهُ" and "مَنْصُوبٌ" in ar(x)])                                                                 # met-050
        self.none([x for x in S if re.search("مَنْصُوبٌ بِـ«لَمْ»", ar(x))])                                                                                      # met-051
        self.none([x for x in S if bare(x[4]["surface"]["full"]) == "جحا" and "مَمْنُوعٌ مِنَ الصَّرْفِ لِلْعَلَمِيَّةِ وَالْعَدْلِ" not in ar(x)])                    # met-081

    def test_the_letter_of_the_verb_and_the_one_spoken_to(self):
        L = {x[:4]: x[4] for x in shelf()}
        for i in (121, 127):                                                                                                                                     # hat-002: the fāʾ of فَسَّرَ is no conjunction
            t = L["al-usul-al-munifa", "24", "s21", i]; self.assertTrue(t["irab"]["ar"].startswith("فِعْلٌ مَاضٍ"), t["irab"]["ar"]); self.assertEqual([g["form"] for g in t["segments"]], ["فَسَّرَ", "هُ"])
        for i in (26, 31): self.assertIn("seni", L["al-usul-al-munifa", "3", "s14", i]["irab"]["tr"])                                                       # met-051: the kāf is «you»

    def test_the_words_of_two_verses(self):
        L = {f"{x[0]}:{x[1]}:{x[2]}": x[5] for x in shelf()}; w = lambda q: " ".join(t["surface"]["full"] for t in L[q]["tokens"])
        self.assertNotIn("ءَأَنَّكَ", w("qisas-al-nabiyyin-1:21:s23")); self.assertIn("ءِنَّكَ لَأَنْتَ يُوسُفُ", w("qisas-al-nabiyyin-1:21:s23"))                 # met-041
        self.assertIn("أَنَّهُ", w("qisas-al-nabiyyin-2:10:s10")); self.assertNotIn(" إِنَّهُ", " " + w("qisas-al-nabiyyin-2:10:s10"))                               # met-042
        t = L["qisas-al-nabiyyin-1:19:s14"]["tokens"][3]; self.assertEqual((bare(t["surface"]["full"]), t.get("quoteBefore", "")[-1:], t.get("quoteAfter", "")[:1]), ("إناء", "(", ")"))   # met-043

    def test_lan_is_firm_and_not_for_ever(self):                                                                                                                    # ogr-031
        S = shelf(); has = lambda x: re.fullmatch("[وف]?أ?لن", bare(x[4]["surface"]["full"]))
        self.none([x for x in S if has(x) and (re.search(r"\basla\b", (x[4]["irab"].get("tr") or "")) or "asla" in gloss(x))])
        self.none([x for x in S if has(x) and re.search(r"\b[Aa]sla\b", x[5]["translation"]["tr"] or "") and not any(bare(t["surface"]["full"]) == "أبدا" for t in x[5]["tokens"])])
        self.assertNotRegex((ROOT / "content/lessons491.json").read_text(encoding="utf-8"), r"\b[Aa]sla (?:\S+ )?\S*m[ae]y[ae]cek")
        for f in ("emsile-00-amthila", "emsile-06-nafy"): self.assertNotIn("asla yardım", (ROOT / f"content/grammar/{f}.json").read_text(encoding="utf-8"))


class TheFirstLessons(unittest.TestCase):
    def test_both_names_of_a_vowel(self):                                                                                                                           # ogr-030
        NM, n = {"ötre": "damme", "üstün": "fetha", "esre": "kesre"}, 0

        def go(o):
            if isinstance(o, dict):
                if isinstance(o.get("tr"), str): yield o["tr"]
                for v in o.values(): yield from go(v)
            elif isinstance(o, list):
                for v in o: yield from go(v)
        for f in ("lessons491", "first_steps"):
            for s in go(J(ROOT / f"content/{f}.json")):
                for a, b in NM.items():
                    for m in re.finditer(r"(?<![A-Za-zçğıöşü])(?:%s|%s)(?:l[iıüu](?:d[iıüu]r)?)?(?![a-zçğıöşü])" % (a, a[0].upper().replace("I", "İ") + a[1:]), s):       # every one, not the first of a sentence
                        n += 1; self.assertRegex(s[m.end():], r"^ \(%s" % b, s)
        self.assertGreater(n, 40)
        self.assertEqual([t["id"] for t in J(ROOT / "content/i18n/plain_terms.json")["terms"] if re.search(r"\b(?:ötre|esre)", t["plain_tr"])], [])          # elsewhere only damme, fetha, kesre

    def test_only_the_short_names_elsewhere(self):                                                                                                                 # ogr-030, the other half
        # the lines, their shared translations, the grammar notes, the glossaries, the rules; the sources' own words (coverage_*) are quotations
        V = re.compile("(?<![A-Za-zçğıöşüâîû])(?:[öÖ]tre|[eEİ]sre)(?:n[iı]n|si|s[iı]yle|yle|ye|yi|den|li|dir|ler)*(?![a-zçğıöşüâîû])|(?<![A-Za-zçğıöşüâîû])[üÜ]stün (?:ile|harekeli|üzere)|[üÜ]stün(?:le|lü) (?:mebn|mans|mecr)")
        T = [ROOT / "content/i18n/irab-tr.json", *sorted((ROOT / "content/grammar").glob("*.json")), *(f for f in sorted((ROOT / "content/rules").glob("*.json")) if not f.name.startswith("coverage")),
             *sorted((ROOT / "content/samples").glob("*/glossary.json")), *sorted((ROOT / "content/samples").glob("*/chapters/*.json"))]
        self.assertGreater(len(T), 1000); bad = [(f.name, m[0]) for f in T for m in [V.search(f.read_text(encoding="utf-8"))] if m]; self.assertEqual(bad[:8], [])
        for w in ("ötreyle", "Esre", "üstün ile mansûb"): self.assertRegex(w, V)
        for w in ("kesre", "Kesre ile", "üstünlük", "daha üstün", "damme"): self.assertNotRegex(w, V)
        page = (ROOT / "prototype/reader.html").read_text(encoding="utf-8")
        m = re.search(r'damma: \{[^\n]{0,120}?tr: "([^"]+)"', page); self.assertTrue(m); self.assertEqual(m[1], "damme")

    def test_three_terms(self):                                                                                                                                      # ogr-001
        T = {t["id"]: t["plain_tr"] for t in J(ROOT / "content/i18n/plain_terms.json")["terms"]}
        self.assertEqual([T["marfu"], T["mansub"], T["majrur"]], ["Fâilin, mübtedânın ve haberin bulunduğu hâl. Asıl işareti dammedir.",
                         "Nesnenin, zarfın ve hâlin bulunduğu hâl. Asıl işareti fethadır.", "İsmin, harf-i cerden veya muzâftan sonraki hâli. Asıl işareti kesredir."])


if __name__ == "__main__":
    unittest.main()
