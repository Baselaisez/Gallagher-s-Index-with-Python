"""retellings377_common — the kit of the BEGINNER SHELF (v376-STO, stage two): short tales of level 1–2, retold in OUR OWN simple words after a named
passage of a classical book. A retelling is never presented as the received text: every manifest opens with «إِعَادَةُ صِيَاغَةٍ», «A RETELLING … ORIGINAL
graded Arabic», and names the book, the page and what we changed. Nothing of the Qurʾān or the ḥadīth is retold.

  kalila-01 … kalila-10   the serial «كَلِيلَةُ وَدِمْنَةُ»: the chapter of the lion and the bull (Ibn al-Muqaffaʿ, d. 142 AH) in ten linked episodes. The same
                          four animals come back in every one — the lion, the bull, the two jackals — and each episode ends where the next begins.

The word plan (which words each story adds to the shelf, at most eight) is research/beginner-shelf-plan-2026-12-23.md; the order follows it.
The DSL below is a short hand over the house kit (stories376_common.py): the iʿrāb wordings are the shelf's own.
"""
import json, re, sys, pathlib, inspect
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import khasais_common as _kc
from stories376_common import *          # noqa: F401,F403
from stories376_common import _pf, polish, spell_all, spelling_faults, PF, N, HID_NAME

RT = json.loads((ROOT / "research/retellings377.json").read_text(encoding="utf-8"))
SLUGS377 = tuple(RT["slugs"]); SERIAL = tuple(RT["serial"])
_src = inspect.getsource(_kc.finish).replace('p.startswith("khasais-")', "p in SLUGS377").replace("Khaṣāʾiṣ reading", "beginner-shelf package")
assert _src.count("p in SLUGS377") == 3, "the finish's sibling test moved"
_ns = dict(_kc.__dict__); _ns["SLUGS377"] = SLUGS377
exec(compile(_src, __file__ + ":finish", "exec"), _ns); _hfinish = _ns["finish"]
def _nahy_ar(ch):
    for c in ch:
        for s_ in c:
            for t_ in s_["tokens"]: t_["irab"]["ar"] = t_["irab"]["ar"].replace("وَلَا لَا النَّاهِيَةُ", "وَلَا النَّاهِيَةُ")
def finish377(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE=None, V_NEW=None):
    assert SLUG in SLUGS377, SLUG
    CHAPS = [[dict(s, tokens=flat(s["tokens"])) for s in S] for S in CHAPS]
    CHAPS[:] = spell_all(CHAPS); polish(CHAPS)
    mine = [t["surface"]["full"] for S in CHAPS for s in S for t in s["tokens"]]
    bad = [(w, spelling_faults(w)) for w in mine if spelling_faults(w)]
    assert not bad, ("the owner's spelling rules", bad)
    _nahy_ar(CHAPS)
    return _hfinish(SLUG, spell_all(TITLES), CHAPS, NEW, spell_all(MANIFEST), GLOSS_HERE, None, V_NEW)
def flat(ts):
    out = []
    for t in ts: out += flat(t) if isinstance(t, list) else [t]
    return out

# ---- the short hand ------------------------------------------------------------------------------------------------------
_PX = {"wa": "وَ", "fa": "فَ", "bi": "بِ", "li": "لِ", "ka": "كَ"}
def _w(full, pre):
    """(the word with its prefixes, its closing mark)"""
    m = re.match("^(.*?)([.،:؟!؛]?)$", full); w, p = m.group(1), m.group(2) or None
    for k in reversed(pre):
        k = k.split("-")[0]
        w = "لِل" + w[2:] if k == "li" and w.startswith("ال") else _PX[k] + w
    return w, p
def FROM(slug, first, n, marks=(), sub=()):
    """n words of a RECEIVED story on the shelf, with their own lines (the words that are the book's)"""
    for f in sorted((ROOT / "content/samples" / slug / "chapters").glob("*.json")):
        for s in json.loads(f.read_text(encoding="utf-8"))["sentences"]:
            w = [x["surface"]["full"] for x in s["tokens"]]
            if first in w:
                i = w.index(first); r = json.loads(json.dumps(s["tokens"][i:i + n]))
                for k, m in dict(marks).items():
                    r[k].pop("punctAfter", None)
                    if m: r[k]["punctAfter"] = m
                for t_ in r:
                    for l_ in t_["irab"]:
                        for a_, b_ in sub: t_["irab"][l_] = t_["irab"][l_].replace(a_, b_)
                return r
    raise SystemExit("no «" + first + "» in " + slug)
CLASS = {   # the verb's class: the grammar pages its line opens
 "hollow-verbs": "daa-lose qala nama khafa jaa sara tara mata-die saha-shout arada kana", "naqis-verbs": "raa masha daa rama nasiya baka", "mahmuz-verbs": "raa jaa akala akhadha saala",
 "mithal-verbs": "wajada wadaa waqaa", "doubled-verbs": "marra"}
FORM = {"harraka": "form-ii-verbs", "safara": "form-iii-verbs", "aata": "form-iv-verbs", "arada": "form-iv-verbs", "takallama": "form-v-verbs"}
def B(full, lex, case, of, **kw): return n_(full, lex, "badal", case, of=of, **kw)
def V(full, lex, doer=None, k=None, pre=(), g=(), **kw):
    """a verb. `doer`: None — its doer is written after it; a ref triple — hidden, naming it; "-" — attached (said by the kind itself)"""
    pre = (pre,) if isinstance(pre, str) else tuple(pre)
    bare_ = re.sub("[.،:؟!؛]$", "", full)
    if k is None:
        core = bare_[:-len(kw["enc"])] if kw.get("enc") else bare_
        k = "mt" if core.endswith(("تْ", "تِ")) else "mw" if core.endswith("وا") else "ma" if core.endswith(("ى", "ا")) and lex in CLASS["naqis-verbs"].split() and not kw.get("enc") else "m"
        if k == "mt" and lex in ("raa", "rama", "baka", "masha", "daa"): k = "mtd"
        if core.endswith("تِ"): kw["note"] = ADD(kw.get("note", ("", "", "")), ("، وَكُسِرَتِ التَّاءُ لِالْتِقَاءِ السَّاكِنَيْنِ", "; its ta takes a kasra because two quiescents meet", "; iki sâkin karşılaştığı için tâ kesrelendi"))
    w, p = _w(full, pre)
    gs = [c for c, ls in CLASS.items() if lex in ls.split()] + list(g)
    if k.startswith("amr"): gs.append("imperative-amr")
    if doer is None: kw["doer_after"] = True
    elif doer != "-": kw["hid"] = kw.get("hid") or ("هِيَ" if k in ("mt", "mtd", "ut") else "هُوَ"); kw["ref"] = doer
    return VERB(w, lex, k, g=gs, pre=pre, p=p, form=FORM.get(lex), **kw)
def Q(ref=None, fem=False, pre=(), full=None):
    """قَالَ: its doer after it (ref None: then the caller's noun carries the colon) or hidden, naming `ref`"""
    pre = (pre,) if isinstance(pre, str) else tuple(pre)
    if ref is None: return VERB(_w("قَالَتْ" if fem == 1 else "قَالَتِ" if fem else "قَالَ", pre)[0], "qala", "mt" if fem else "m", g=["hollow-verbs"], doer_after=True, pre=pre, cl=QALA_W,
                                note=("، وَكُسِرَتِ التَّاءُ لِالْتِقَاءِ السَّاكِنَيْنِ", "; its ta takes a kasra because two quiescents meet", "; iki sâkin karşılaştığı için tâ kesrelendi") if fem == 2 else ("", "", ""))
    return (QALAT_HID if fem else QALA_HID)(ref, pre=pre)
def n_(full, lex, role, case=None, pre=(), **kw):
    pre = (pre,) if isinstance(pre, str) else tuple(pre)
    w, p = _w(full, pre)
    return NOUN(w, lex, role, case, pre=pre, p=p, **kw)
def F(full, lex, **kw): return n_(full, lex, "fail", **kw)
def O(full, lex, **kw): return n_(full, lex, "maful", **kw)
def I(full, lex, **kw): return n_(full, lex, "mi", **kw)
def M(full, lex, **kw): return n_(full, lex, "mubt", **kw)
def ML(full, lex, **kw): return n_(full, lex, "mubtm", **kw)
def K(full, lex, **kw): return n_(full, lex, "khabar", **kw)
def A(full, lex, case, of, **kw): return n_(full, lex, "naat", case, of=of, **kw)
def T(full, lex, case, of, **kw): return n_(full, lex, "atf", case, pre=kw.pop("pre", "wa"), of=of, **kw)
PREP = {"إِلَى": "ila", "فِي": "fi", "عَلَى": "ala", "مِنْ": "min", "مِنَ": "min", "عَنْ": "an-jarr", "عَنِ": "an-jarr"}
def J(prep, full, lex, hang, pre=(), role=("", "", ""), **kw):
    """a jarr letter and its noun; `hang` = what the phrase hangs on"""
    pre = (pre,) if isinstance(pre, str) else tuple(pre)
    nm = {"مِنَ": "مِنْ", "عَنِ": "عَنْ"}.get(prep, prep)
    return [PREPT(_w(prep, pre)[0], PREP[prep], hang, role=role, pre=pre), n_(full, lex, "majr", by=nm, **kw)]
def JF(pre, full, lex, hang, **kw):
    """a jarr letter FUSED to its noun (بِـ، لِـ، كَـ)"""
    t = n_(full, lex, "majr", pre=pre, note=ADD(HG(hang), kw.pop("note", ("", "", ""))), **kw)
    if full.startswith("ال") and full[2] != "ْ" and "li" in (pre if isinstance(pre, tuple) else (pre,)):      # لِلثَّوْرِ: the stem is written «الثَّوْرِ»
        t["irab"]["ar"] = t["irab"]["ar"].replace(" " + full[2:].rstrip(".،:؟!؛") + " ", " " + full.rstrip(".،:؟!؛") + " ", 1)
        for x in t["segments"]:
            if x["lex"] == lex: x["form"] = full.rstrip(".،:؟!؛")
    return t
def JP(full, enc, hang, ref, pre=()):
    """a jarr letter with its pronoun"""
    pre = (pre,) if isinstance(pre, str) else tuple(pre)
    w, p = _w(full, pre); b = re.sub("[" + "\u064b-\u0652" + "]", "", full)
    lex = {"ل": "li", "ب": "bi", "ا": "ila", "ف": "fi", "ع": "ala", "م": "min"}[b[0].replace("إ", "ا")]
    r = PRON_J(w, lex, enc, hang, ref, p=p, pre=pre); r["irab"]["ar"] = r["irab"]["ar"].replace("وَلَ حَرْفُ", "وَاللَّامُ حَرْفُ"); return r
def Z(full, lex, hang, pre=(), **kw):
    """an adverb of place or time, annexed to the noun after it"""
    return n_(full, lex, "zarf", pre=pre, mudaf=kw.pop("mudaf", True), note=(" — مُتَعَلِّقٌ " + hang[0], " — it hangs on " + hang[1], " — " + hang[2] + " müteallik"), **kw)
def H(ar, en): return ("بِـ«" + ar + "»", "«" + en + "»", "«" + ar + "» fiiline")            # hangs on a verb
HK = ("بِمَحْذُوفٍ خَبَرٍ", "an omitted predicate", "mahzûf habere")
HKM = ("بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ", "an omitted predicate placed first", "öne alınmış mahzûf habere")
def HA(ar): return ("بِمَحْذُوفٍ نَعْتٍ لِـ«" + ar + "»", "an omitted adjective of «" + ar + "»", "«" + ar + "» kelimesinin mahzûf na'tına")
def P(full, lex, ref, pre=(), role="mub", note=("", "", "")):
    """a detached pronoun as the mubtadaʾ"""
    pre = (pre,) if isinstance(pre, str) else tuple(pre)
    w, p = _w(full, pre); b = {"ُ": "الضَّمِّ", "َ": "الْفَتْحِ"}.get(re.sub("[.،:؟!؛]$", "", full)[-1], "السُّكُونِ")
    return PART(w, lex, "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى " + b + " فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، يَعُودُ عَلَى " + ref[0] + note[0] + ".",
                "A detached pronoun, built, in the seat of raf' as the mubtadaʾ (" + ref[1] + ")" + note[1] + ".", "Munfasıl zamir, mebnî, mübtedâ olarak mahallen merfû (" + ref[2] + ")" + note[2] + ".",
                ["mubtada-khabar", "al-mabni-wal-mudmar"], p=p, pre=pre, pos="pron")
SEAT = {"mubt": ("فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ", "in the seat of raf' as the mubtadaʾ", "mübtedâ olarak mahallen merfû", "mubtada-khabar"),
        "maful": ("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ", "in the seat of nasb as the object", "mef'ûlün bih olarak mahallen mansûb", "maful-bihi"),
        "ismlaysa": ("فِي مَحَلِّ رَفْعٍ اسْمُ لَيْسَ", "in the seat of raf' as the noun of لَيْسَ", "leyse'nin ismi olarak mahallen merfû", "kana-wa-akhawatuha"),
        "khabar": ("فِي مَحَلِّ رَفْعٍ خَبَرٌ", "in the seat of raf' as the khabar", "haber olarak mahallen merfû", "mubtada-khabar"),
        "jarr-ila": ("فِي مَحَلِّ جَرٍّ بِـ«إِلَى»", "in the seat of jarr after إِلَى", "«ilâ» ile mahallen mecrûr", "huruf-jarr")}
def D(seat, fem=False, note=("", "", ""), pre=()):
    """هَذَا / هَذِهِ in its seat"""
    pre = (pre,) if isinstance(pre, str) else tuple(pre); s = SEAT[seat]
    return ISHARA_T(_w("هَذِهِ" if fem else "هَذَا", pre)[0], "hadhihi" if fem else "hadha", s[0] + note[0], s[1] + note[1], s[2] + note[2], built="الْكَسْرِ" if fem else "السُّكُونِ", g=[s[3]], pre=pre)
def MN(pre=()):
    pre = (pre,) if isinstance(pre, str) else tuple(pre)
    if pre == ("fa",): return PART("فَمَا", "ma-nafiya", "حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ.", "مَا negates; it governs nothing.", "«Mâ» nefy harfi, amel etmez.", ["anwa-ma"], pre=pre)
    return MA_NAFIYA(pre=pre)
def MAQ(what="mubt"):
    """what is said opens with a mubtadaʾ"""
    return MAQUL_N
def CALL(full, lex, pos="propn"):
    """a called proper name (a single noun, built on the ḍamma)"""
    w, p = _w(full, ())
    return tok(w, lex, pos, ["vocative-munada", "al-mabni-ghayr-al-lazim-al-maqtu-an-al-idafa-wal-munada"], "مُنَادًى مُفْرَدٌ عَلَمٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ.",
               "The called: a single proper name, built on the ḍamma, in the seat of nasb.", "Münâdâ: müfred alem, damme üzere mebnî, mahallen mansûb.", punct=p)
def ISTIF(full, lex, ar, en, tr, g=(), pre=()):
    pre = (pre,) if isinstance(pre, str) else tuple(pre); w, p = _w(full, pre)
    return PART(w, lex, ar + ".", en + ".", tr + ".", ["al-istifham"] + list(g), p=p, pre=pre, pos="pron")
def LAN(pre=("wa",)):
    """وَلَكِنَّ, its noun after it"""
    return PART(_w("لَكِنَّ", pre)[0], "lakinna", "حَرْفُ اسْتِدْرَاكٍ وَنَصْبٍ مُشَبَّهٌ بِالْفِعْلِ.", "لَكِنَّ «but» corrects what went before and puts its noun in nasb, as إِنَّ does.", "«Lâkinne» istidrâk ve nasb harfi, fiile benzer.",
                ["inna-wa-akhawatuha"], pre=pre)
ISM_LAN = lambda full, lex, **kw: n_(full, lex, "isminna", **kw)
def LAN_ENC(full, enc, ref, pre=("wa",)):
    """وَلَكِنَّكَ …: its attached pronoun is its noun"""
    a = ("، وَ" + PRON_AR.get(enc, enc) + " ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ نَصْبٍ اسْمُهَا، يَعُودُ عَلَى " + ref[0], "; the attached pronoun is its noun, in the seat of nasb (" + ref[1] + ")", "; bitişik zamir ismi, mahallen mansûb (" + ref[2] + ")")
    return PART(_w(full, pre)[0], "lakinna", "حَرْفُ اسْتِدْرَاكٍ وَنَصْبٍ مُشَبَّهٌ بِالْفِعْلِ" + a[0] + ".", "لَكِنَّ «but», a sister of إِنَّ" + a[1] + ".", "«Lâkinne» istidrâk ve nasb harfi" + a[2] + ".", ["inna-wa-akhawatuha", "al-bariz-al-muttasil"], pre=pre, enc=enc)
KH_LAN = (" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ لَكِنَّ", "; the clause is the predicate of لَكِنَّ, in the seat of raf'", "; cümle lâkinne'nin haberi olarak mahallen merfû")
def NAHY(pre=()):
    """لَا that forbids"""
    pre = (pre,) if isinstance(pre, str) else tuple(pre)
    return PART(_w("لَا", pre)[0], "la-nahiya", "لَا النَّاهِيَةُ حَرْفُ نَهْيٍ وَجَزْمٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "The لَا «do not» that forbids; it puts the verb in jazm.", "Nehiy «lâ»sı «-ma/-me»; muzâriyi cezmeder.", ["nawasib-wa-jawazim-al-mudari", "la-nahiya"], pre=pre)
def AKHI(p=None):
    """أَخِي, called"""
    return tok("أَخِي", "akh", "noun", ["vocative-munada", "ya-al-mutakallim", "idafa-definiteness"], "مُنَادًى مُضَافٌ مَنْصُوبٌ بِفَتْحَةٍ مُقَدَّرَةٍ عَلَى مَا قَبْلَ يَاءِ الْمُتَكَلِّمِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.",
        "«my brother» — called and annexed, in nasb by a fatḥa estimated before the ya; the ya is the second term, in the seat of jarr.", "«kardeşim» — muzâf münâdâ; yâdan önce takdîrî fetha ile mansûb; yâ muzâfun ileyh, mahallen mecrûr.", punct=p,
        segments=[seg("أَخ", "akh", "noun"), seg("ي", "pron-1s", "pron")])
def MADHA(p=None, pre=()):
    pre = (pre,) if isinstance(pre, str) else tuple(pre)
    return PART(_w("مَاذَا", pre)[0], "madha", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ مُقَدَّمٌ.", "«What?» — a question noun, built, in the seat of nasb: the object, placed first.", "«Ne?» — soru ismi, mebnî, mahallen mansûb; öne alınmış mef'ûlün bih.",
                ["al-istifham", "maful-bihi"], p=p, pre=pre, pos="pron")
def LIMADHA(p=None):
    return tok("لِمَاذَا", "limadha", "pron", ["al-istifham", "huruf-jarr"], "اللَّامُ حَرْفُ جَرٍّ، وَمَاذَا اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ.", "The lam is a jarr letter; مَاذَا is a question noun in the seat of jarr — «for what? why?»", "Lâm cer harfi; mâzâ soru ismi, mahallen mecrûr — «niçin?»", punct=p)
def KANA_ENC(full, enc_ar, ref, kind="mta"):
    return tok(re.sub("[.،]$", "", full), "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs", "al-bariz-al-muttasil"], "فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى السُّكُونِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ اسْمُهُ.",
        "An incomplete past verb, built on sukūn; the ta («you») is its noun, in the seat of raf'.", "Nâkıs mâzî, sükûn üzere mebnî; tâ (sen) ismi, mahallen merfû.")
def LAYSAT():
    return VERB("لَيْسَتْ", "laysa", "mt", g=["kana-wa-akhawatuha"])
VK["uly"] = ("فِعْلٌ مُضَارِعٌ مَجْزُومٌ بِـ«لَا» النَّاهِيَةِ وَعَلَامَةُ جَزْمِهِ السُّكُونُ", "A present verb in jazm after the لَا that forbids, by the sukūn", "Nehiy «lâ»sı ile meczûm muzâri, sükûn ile")
VK["amrA1"] = VK["amrA"]
# ---- the four who come back ------------------------------------------------------------------------------------------------
LION = ("الْأَسَدِ", "the lion", "aslan"); BULL = ("الثَّوْرِ", "the bull", "öküz"); DIM = ("دِمْنَةَ", "Dimna", "Dimne"); KAL = ("كَلِيلَةَ", "Kalīla", "Kelîle")
def DM(case, role, full=None, **kw):
    return n_(full or {"raf": "دِمْنَةُ", "nasb": "دِمْنَةَ", "jarr": "دِمْنَةَ"}[case], "dimna-jackal", role, case, pos="propn", dipt="tanith", **kw)
def KL(case, role, full=None, **kw):
    return n_(full or {"raf": "كَلِيلَةُ", "nasb": "كَلِيلَةَ", "jarr": "كَلِيلَةَ"}[case], "kalila-jackal", role, case, pos="propn", dipt="tanith", **kw)
NAMES = {"kalila-jackal": NP("كَلِيلَة", "Kalīla — one of the two jackal brothers at the lion's door; the wise one", "Kelîle — aslanın kapısındaki iki çakal kardeşten biri; akıllı olanı", level=1),
         "dimna-jackal": NP("دِمْنَة", "Dimna — Kalīla's brother, the clever one who wants more", "Dimne — Kelîle'nin kardeşi; daha fazlasını isteyen kurnaz", level=1)}

# ---- the attribution -------------------------------------------------------------------------------------------------------
KALILA = ("«كَلِيلَةُ وَدِمْنَةُ» لِعَبْدِ اللَّهِ بْنِ الْمُقَفَّعِ (ت ١٤٢ هـ)، بَابِ الْأَسَدِ وَالثَّوْرِ (الشَّامِلَةُ ٢٦٥٣٧)",
          "«Kalīla wa-Dimna» by ʿAbd Allāh ibn al-Muqaffaʿ (d. 142 AH), the chapter of the Lion and the Bull and what follows it (Shamela book 26537)",
          "Abdullah b. el-Mukaffa'nın (ö. 142) «Kelîle ve Dimne» adlı eseri, Aslan ile Öküz bâbı ve devamı (Şâmile kitap 26537)")
def manifest377(SLUG, level, title, subtitle, where, changed, book=KALILA, no=None, extra=("", "", ""), quote=("", "", "")):
    """where = (ar, en, tr) the page; changed = (en, tr) what our retelling changed or left out; quote = the words that ARE the book's, if any"""
    ser = ("", "", "")
    if no: ser = (f"وَهِيَ الْحَلْقَةُ {no} مِنْ عَشْرِ حَلَقَاتٍ مُتَّصِلَةٍ. ", f"Episode {no} of ten; the links between the tales are partly ours. ", f"On bölümlük dizinin {no}. bölümü; hikâyeler arasındaki bağlar kısmen bize aittir. ")
    lv = str(level)
    return {
     "id": SLUG, "storyGroup": SLUG, "title": title, "subtitle": subtitle, "level": level, "levelName": {1: "Beginner", 2: "Elementary"}.get(level, LEVEL_NAME.get(level, "")), "version": "0.1.0",
     "published": PUBLISHED, "access": "free",
     "attribution": {
      "ar": "إِعَادَةُ صِيَاغَةٍ أَصْلِيَّةٌ مُبَسَّطَةٌ بِأَلْفَاظِنَا نَحْنُ لِلْمُبْتَدِئِينَ، وَلَيْسَتْ نَصَّ الْكِتَابِ. أَصْلُ الْحِكَايَةِ فِي " + book[0] + "، " + where[0] + ". " + ser[0] + quote[0] + extra[0]
            + "وَالنَّصُّ كُلُّهُ يَنْتَظِرُ مُرَاجَعَةَ الْعَالِمِ.",
      "en": "A RETELLING in our own simple words — ORIGINAL Level-" + lv + " graded Arabic, NOT the text of the book" + (" (but for the words named below)" if quote[1] else "") + ". The tale is told in " + book[1] + ", " + where[1] + ". " + ser[1] + quote[1]
            + "WHAT WE CHANGED: " + changed[0] + " " + extra[1] + "The vowels, the translations and every iʿrāb line are ours; the whole awaits a scholar's review.",
      "tr": "YENİDEN ANLATIM — bizim sade kelimelerimizle, " + lv + ". seviye için ÖZGÜN Arapça; kitabın metni DEĞİLDİR" + (" (aşağıda belirtilen sözler dışında)" if quote[2] else "") + ". Hikâyenin aslı: " + book[2] + ", " + where[2] + ". " + ser[2] + quote[2]
            + "DEĞİŞTİRDİKLERİMİZ: " + changed[1] + " " + extra[2] + "Harekeler, tercümeler ve bütün i'râb satırları bize aittir; metnin tamamı bir âlimin incelemesini beklemektedir.",
      "reviewStatus": REVIEW,
     },
    }
