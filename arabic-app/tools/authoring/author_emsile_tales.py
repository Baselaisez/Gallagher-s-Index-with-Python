"""Author the two tales of the first Emsile and Binâ sittings (v491-EMB): content/samples/al-ghurab-wa-jaruh and al-qird-wa-al-sunduq.

Level 1, two chapters each, written by us for the sittings of content/lessons491.json: the first carries نَصَرَ، يَنْصُرُ، نَصْرًا، نَاصِرٌ، مَنْصُورٌ side by side,
the second لَمْ، لَمَّا، مَا، لَا، لَنْ before one verb. Neither is a retelling and neither is the text of al-Amthila or al-Bināʾ; the whole is
pending-scholarly-review. The kit and the short hand are the beginners' shelf's (retellings377_common.py, author_sahl_tales.py, author_sahl_tales2.py).
Run: python3 tools/authoring/author_emsile_tales.py [slug …]
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from author_sahl_tales2 import *
from retellings377_common import _kc, _ns, _src, _nahy_ar, _w, inspect

OURS = ("al-ghurab-wa-jaruh", "al-qird-wa-al-sunduq")
_mine = dict(_ns); _mine["SLUGS377"] = OURS      # the siblings that may hold a new key: these two only
exec(compile(_src, __file__ + ":finish", "exec"), _mine)
def finish491(slug, titles, chaps, new, manifest, here):
    chaps = spell_all([[dict(s, tokens=flat(s["tokens"])) for s in S] for S in chaps]); polish(chaps); _nahy_ar(chaps)
    bad = [(w, spelling_faults(w)) for S in chaps for s in S for t in s["tokens"] for w in [t["surface"]["full"]] if spelling_faults(w)]
    assert not bad, ("the owner's spelling rules", bad)
    return _mine["finish"](slug, spell_all(titles), chaps, new, spell_all(manifest), here, None, {})

# ---- the words the shelf's kit has no short hand for -----------------------------------------------------------------------
def kind(new, old, *subs):
    """a verb's ending named with another governor: the same wording, the particle's name changed"""
    v = VK[old]
    for a, b in subs: assert any(a in x for x in v), (old, a, v); v = tuple(x.replace(a, b) for x in v)
    VK[new] = v
kind("ulamma", "uj", ("لَمْ", "لَمَّا"), ("«Lem»", "«Lemmâ»"))
kind("ulan", "us", ("أَنْ", "لَنْ"), ("«En»", "«Len»"))
GOV = ["nawasib-wa-jawazim-al-mudari"]
def LAM(pre=()): return PART(_w("لَمْ", pre)[0], "lam-jazima", "حَرْفُ نَفْيٍ وَجَزْمٍ وَقَلْبٍ.", "لَمْ: the particle of negation and jazm that turns the present to the past.", "«Lem»: nefy, cezm ve kalb harfi.", GOV + ["lam-jazim"], pre=pre)
def LAMMA(): return PART("لَمَّا", "lamma", "حَرْفُ نَفْيٍ وَجَزْمٍ وَقَلْبٍ، يَمْتَدُّ نَفْيُهُ إِلَى زَمَنِ الْكَلَامِ" + QM[0] + ".", "لَمَّا «not yet»: it negates and governs jazm, and its denial reaches the moment of speaking" + QM[1] + ".",
                         "«Lemmâ» (henüz -medi): nefy, cezm ve kalb harfi; olumsuzluğu konuşma ânına kadar uzanır" + QM[2] + ".", GOV)
def LAN_(): return PART("لَنْ", "lan", "حَرْفُ نَفْيٍ وَنَصْبٍ وَاسْتِقْبَالٍ" + QM[0] + ".", "لَنْ denies the future and puts the verb in nasb" + QM[1] + ".", "«Len» nefy, nasb ve istikbâl harfi" + QM[2] + ".", GOV)
def YA(): return PART("يَا", "ya-nida", "حَرْفُ نِدَاءٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "The vocative particle «O».", "Nidâ harfi «ey».", ["vocative-munada"])
def DHAKA(ref): return PART("وَذَاكَ", "dhaka", "اسْمُ إِشَارَةٍ مَبْنِيٌّ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، وَالْكَافُ حَرْفُ خِطَابٍ — أُشِيرَ بِهِ إِلَى " + ref[0] + ".",
                            "A demonstrative, built, in the seat of raf' as the mubtadaʾ; the kāf is a letter of address (it points to " + ref[1] + ").", "İşaret ismi, mebnî, mübtedâ olarak mahallen merfû; kâf hitap harfidir (" + ref[2] + " gösterilir).",
                            ["asma-al-ishara-wa-sighuha", "mubtada-khabar"], pre=("wa",), pos="pron")
def MASDAR(full, lex, verb):
    return n_(full, lex, "mm", note=(" — مَصْدَرُ «" + verb + "» مُؤَكِّدٌ لَهُ", " — the masdar of «" + verb + "», which it strengthens", " — «" + verb + "» fiilinin masdarı, onu te'kîd eder"))
def MAN(): return ISTIF("مَنْ", "man-istifham", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ" + QM[0], "«Who?» — a question noun, built on sukūn, in the seat of raf' as the mubtadaʾ" + QM[1], "«Kim?» — soru ismi, sükûn üzere mebnî, mübtedâ olarak mahallen merfû" + QM[2])
def HAL_J(ref):
    """وَفِي يَدِهِ: the waw of the state, and the clause is a ḥāl"""
    a, b = J("فِي", "يَدِهِ", "yad", HKM, pre="wa", enc="هِ", ref=ref); return [HALIYA(a), b]
CROW = ("الْغُرَابِ", "the crow", "karga"); BIRD = ("الْعُصْفُورِ", "the sparrow", "serçe"); CAT = ("الْقِطِّ", "the cat", "kedi"); MOUSE = ("الْفَأْرِ", "the mouse", "fare")
APE = ("الْقِرْدِ", "the monkey", "maymun"); NEI = ("الْجَارِ", "the neighbour", "komşu")
CB = lambda w: n_(w, "ghurab", "fail"); SP = lambda w: n_(w, "usfur", "fail"); QR = lambda w="الْقِرْدُ": n_(w, "qird", "fail")
FT = lambda w, doer, k, **kw: V(w, "fataha", doer, k=k, g=["mudari-marfu"] if k == "u" else GOV, **kw)

NOTE = {"ar": "نَصٌّ أَصْلِيٌّ مُبَسَّطٌ لِلْمُسْتَوَى الْأَوَّلِ، كَتَبْنَاهُ نَحْنُ لِدُرُوسِ الصَّرْفِ الْأُولَى. لَيْسَ مِنْ نَصِّ «الْأَمْثِلَةِ» وَلَا مِنْ نَصِّ «الْبِنَاءِ»، وَلَمْ يُنْقَلْ مِنْ مَصْدَرٍ. وَالنَّصُّ كُلُّهُ يَنْتَظِرُ مُرَاجَعَةَ الْعَالِمِ.",
        "en": "ORIGINAL Level-1 graded Arabic, written by us for the first sarf sittings. It is NOT the text of al-Amthila (Emsile) or al-Bināʾ (Binâ), and nothing is quoted from any source. The vowels, the translations and every iʿrāb line are ours; the whole awaits a scholar's review.",
        "tr": "ÖZGÜN 1. seviye kolaylaştırılmış Arapça; ilk sarf oturuşları için biz yazdık. Emsile'nin de Binâ'nın da metni DEĞİLDİR; hiçbir kaynaktan metin aktarılmamıştır. Harekeler, tercümeler ve bütün i'râb satırları bize aittir; metnin tamamı bir âlimin incelemesini beklemektedir.",
        "reviewStatus": REVIEW}
T491 = {}
T491["al-ghurab-wa-jaruh"] = dict(
 title={"ar": "الْغُرَابُ وَجَارُهُ", "en": "The Crow and His Neighbour", "tr": "Karga ile Komşusu"},
 sub={"ar": "مَنْ يَنْصُرُ عُصْفُورًا صَغِيرًا؟", "en": "Who helps a little sparrow?", "tr": "Küçük bir serçeye kim yardım eder?"},
 titles=[{"ar": "طِرْ يَا عُصْفُورُ!", "en": "Fly, sparrow!", "tr": "Uç, ey serçe!"}, {"ar": "الشَّبَكَةُ", "en": "The net", "tr": "Ağ"}],
 new={"usfur": NN("عُصْفُور", "ع ص ف ر", "a sparrow, a small bird", "serçe, küçük kuş", level=1, plural="عَصَافِير"), "qitt": NN("قِطّ", "ق ط ط", "a cat", "kedi", level=1, plural="قِطَط")},
 here={"tara": ("to fly (hollow-ya: طَارَ يَطِيرُ)", "uçmak (ecvef-yâî: طَارَ يَطِيرُ)"), "saqata": ("to fall", "düşmek"), "nasr": ("helping, help (the masdar of نَصَرَ)", "yardım etmek, yardım (نَصَرَ'nin masdarı)")},
 ch=[[
 ("A sparrow sat on a tree, and a crow sat above it.", "Bir serçe bir ağaca kondu, üstüne de bir karga kondu.", [V("جَلَسَ", "jalasa"), SP("عُصْفُورٌ"), J("عَلَى", "شَجَرَةٍ،", "shajara", H("جَلَسَ", "sat")), V("جَلَسَ", "jalasa", pre="wa"), CB("غُرَابٌ"), Z("فَوْقَهُ.", "fawqa", H("جَلَسَ", "sat"), mudaf=False, enc="هُ", ref=BIRD)]),
 ("A cat came and looked at the sparrow.", "Bir kedi geldi ve serçeye baktı.", [V("جَاءَ", "jaa"), F("قِطٌّ،", "qitt"), V("نَظَرَ", "nazara", CAT, pre="wa"), J("إِلَى", "الْعُصْفُورِ.", "usfur", H("نَظَرَ", "looked"))]),
 ("The crow saw the cat and cried: «Fly, sparrow!»", "Karga kediyi gördü ve bağırdı: «Uç, ey serçe!»", [V("رَأَى", "raa"), CB("الْغُرَابُ"), O("الْقِطَّ،", "qitt"), V("صَاحَ:", "saha-shout", CROW, pre="fa"),
   V("طِرْ", "tara", "-", k="amr", note=("، وَحُذِفَتْ يَاؤُهُ لِالْتِقَاءِ السَّاكِنَيْنِ", "; its yāʾ is dropped because two quiescents meet", "; iki sâkin karşılaştığı için yâsı düştü")), YA(), NAKIRA("عُصْفُورُ!", "usfur")]),
 ("So the sparrow flew.", "Serçe de uçtu.", [V("طَارَ", "tara", pre="fa"), SP("الْعُصْفُورُ.")]),
 ("The crow truly helped his neighbour.", "Karga komşusuna gerçekten yardım etti.", [V("نَصَرَ", "nasara"), CB("الْغُرَابُ"), O("جَارَهُ", "jar", enc="هُ", ref=CROW), MASDAR("نَصْرًا.", "nasr", "نَصَرَ")]),
 ("He is a helper, and that one is helped.", "O yardım eden, şu da yardım edilen.", [P("هُوَ", "huwa", CROW), K("نَاصِرٌ،", "nasir-helper", g=["ism-fail"]), DHAKA(BIRD), K("مَنْصُورٌ.", "mansur", g=["ism-maful"])]),
 ("The cat said: «Who helps a little sparrow?»", "Kedi dedi: «Küçük bir serçeye kim yardım eder?»", [Q(), F("الْقِطُّ:", "qitt"), MAN(), V("يَنْصُرُ", "nasara", ("مَنْ", "who", "kim"), k="u", g=["mudari-marfu"], cl=KH_MUB_CL), O("عُصْفُورًا", "usfur"), A("صَغِيرًا؟", "saghir", "nasb", ("عُصْفُورًا", "a sparrow", "serçe"))]),
 ("The crow said: «A neighbour helps a neighbour.»", "Karga dedi: «Komşu komşuya yardım eder.»", [Q(), CB("الْغُرَابُ:"), M("الْجَارُ", "jar", note=MAQ()), V("يَنْصُرُ", "nasara", NEI, k="u", g=["mudari-marfu"], cl=KH_MUB_CL), O("الْجَارَ.", "jar")]),
 ], [
 ("On the second day the crow fell into a net.", "İkinci gün karga bir ağa düştü.", [J("فِي", "الْيَوْمِ", "yawm", H("سَقَطَ", "fell"), pre="wa"), fix_(A("الثَّانِي", "thani", "jarr", ("الْيَوْمِ", "the day", "gün"), sign="manq"), ("الْيَاءِ الْمَحْذُوفَةِ لِلثِّقَلِ", "الْيَاءِ لِلثِّقَلِ"), ("düşen yâ", "yâ")), V("سَقَطَ", "saqata"), CB("الْغُرَابُ"), J("فِي", "شَبَكَةٍ.", "shabaka", H("سَقَطَ", "fell"))]),
 ("The sparrow heard his voice and brought a mouse.", "Serçe onun sesini duydu ve bir fare getirdi.", [V("سَمِعَ", "samia"), SP("الْعُصْفُورُ"), O("صَوْتَهُ،", "sawt", enc="هُ", ref=CROW), V("جَاءَ", "jaa", BIRD, pre="wa"), JF("bi", "فَأْرٍ.", "far-mouse", H("جَاءَ", "brought"))]),
 ("The mouse cut the net, and the crow flew.", "Fare ağı kesti, karga uçtu.", [V("قَطَعَ", "qataa"), F("الْفَأْرُ", "far-mouse"), O("الشَّبَكَةَ،", "shabaka"), V("طَارَ", "tara", pre="wa"), CB("الْغُرَابُ.")]),
 ("The crow said to the sparrow: «Today you are the helper, and I am the one helped!»", "Karga serçeye dedi: «Bugün yardım eden sensin, yardım edilen benim!»", [Q(), CB("الْغُرَابُ"), JF("li", "الْعُصْفُورِ:", "usfur", H("قَالَ", "said")),
   Z("الْيَوْمَ", "yawm", ("بِـ«نَاصِرٌ»", "«helper»", "«نَاصِرٌ» kelimesine"), mudaf=False), P("أَنْتَ", "anta", BIRD, note=MAQ()), K("نَاصِرٌ،", "nasir-helper", g=["ism-fail"]), P("أَنَا", "ana", CROW, pre="wa"), K("مَنْصُورٌ!", "mansur", g=["ism-maful"])]),
 ("The mouse laughed and said: «And I am the helper's helper!»", "Fare güldü ve dedi: «Ben de yardım edenin yardımcısıyım!»", [V("ضَحِكَ", "dahika"), F("الْفَأْرُ", "far-mouse"), Q(MOUSE, pre="wa"), P("أَنَا", "ana", MOUSE, pre="wa", note=MAQ()), K("نَاصِرُ", "nasir-helper", mudaf=True, g=["ism-fail"]), I("النَّاصِرِ!", "nasir-helper", g=["ism-fail"])]),
 ]])
T491["al-qird-wa-al-sunduq"] = dict(
 title={"ar": "الْقِرْدُ وَالصُّنْدُوقُ", "en": "The Monkey and the Chest", "tr": "Maymun ile Sandık"},
 sub={"ar": "هَلْ فَتَحَ الْقِرْدُ الصُّنْدُوقَ؟", "en": "Did the monkey open the chest?", "tr": "Maymun sandığı açtı mı?"},
 titles=[{"ar": "الْحَجَرُ", "en": "The stone", "tr": "Taş"}, {"ar": "الْمِفْتَاحُ", "en": "The key", "tr": "Anahtar"}],
 new={"mughlaq": NN("مُغْلَق", "غ ل ق", "locked, shut (the ism mafʿūl of أَغْلَقَ)", "kilitli, kapalı (أَغْلَقَ'nın ism-i mef'ûlü)", level=1)},
 here={"lamma": ("not yet (before a present verb, which it puts in jazm); when (before a past verb)", "henüz …-medi (muzâriden önce, onu cezmeder); …-ınca (mâzîden önce)")},
 ch=[[
 ("A monkey found a locked chest under a tree.", "Bir maymun bir ağacın altında kilitli bir sandık buldu.", [V("وَجَدَ", "wajada"), QR("قِرْدٌ"), O("صُنْدُوقًا", "sunduq"), A("مُغْلَقًا", "mughlaq", "nasb", ("صُنْدُوقًا", "a chest", "sandık"), g=["ism-maful"]), Z("تَحْتَ", "tahta", H("وَجَدَ", "found")), I("شَجَرَةٍ.", "shajara")]),
 ("The monkey struck the chest with a stone, and opened nothing.", "Maymun sandığa bir taşla vurdu, ama hiçbir şey açmadı.", [V("ضَرَبَ", "daraba"), QR(), O("الصُّنْدُوقَ", "sunduq"), JF("bi", "حَجَرٍ،", "hajar", H("ضَرَبَ", "struck")), LAM(("wa",)), FT("يَفْتَحْ", APE, "uj"), O("شَيْئًا.", "shay")]),
 ("A rabbit and an elephant came.", "Bir tavşanla bir fil geldi.", [V("جَاءَ", "jaa"), F("أَرْنَبٌ", "arnab"), T("فِيلٌ.", "fil-elephant", "raf", ("أَرْنَبٌ", "a rabbit", "tavşan"))]),
 ("The rabbit said: «Did the monkey open the chest?»", "Tavşan dedi: «Maymun sandığı açtı mı?»", [Q(), F("الْأَرْنَبُ:", "arnab"), HAL_Q(), V("فَتَحَ", "fataha"), QR(), O("الصُّنْدُوقَ؟", "sunduq")]),
 ("The elephant said: «He has not opened it yet.»", "Fil dedi: «Henüz açmadı.»", [Q(), F("الْفِيلُ:", "fil-elephant"), LAMMA(), FT("يَفْتَحْ.", APE, "ulamma")]),
 ("The monkey sat down on the chest.", "Maymun sandığın üstüne oturdu.", [V("جَلَسَ", "jalasa"), QR(), J("عَلَى", "الصُّنْدُوقِ.", "sunduq", H("جَلَسَ", "sat"))]),
 ], [
 ("The rabbit said: «He is sitting; he is not opening anything.»", "Tavşan dedi: «Oturuyor, bir şey açmıyor.»", [Q(), F("الْأَرْنَبُ:", "arnab"), P("هُوَ", "huwa", APE, note=MAQ()), K("جَالِسٌ،", "jalis-sitting", g=["ism-fail"]), MN(), FT("يَفْتَحُ", APE, "u"), O("شَيْئًا.", "shay")]),
 ("The elephant said: «Nor will he open it tomorrow.»", "Fil dedi: «Yarın da açmayacak.»", [Q(), F("الْفِيلُ:", "fil-elephant"), LA_NAFIYA(pre=("wa",)), FT("يَفْتَحُ", APE, "u"), Z("غَدًا.", "ghadan", H("يَفْتَحُ", "open"), mudaf=False)]),
 ("The rabbit said: «With the stone he will never open it!»", "Tavşan dedi: «Taşla kesinlikle açmayacak!»", [Q(), F("الْأَرْنَبُ:", "arnab"), LAN_(), FT("يَفْتَحَ", APE, "ulan"), JF("bi", "الْحَجَرِ!", "hajar", H("يَفْتَحَ", "open"))]),
 ("A mouse came, with a key in his hand.", "Bir fare geldi, elinde bir anahtar vardı.", [V("جَاءَ", "jaa"), F("فَأْرٌ،", "far-mouse"), HAL_J(MOUSE), ML("مِفْتَاحٌ.", "miftah")]),
 ("The mouse opened the chest with the key.", "Fare sandığı anahtarla açtı.", [V("فَتَحَ", "fataha"), F("الْفَأْرُ", "far-mouse"), O("الصُّنْدُوقَ", "sunduq"), JF("bi", "الْمِفْتَاحِ.", "miftah", H("فَتَحَ", "opened"))]),
 ("What is in the chest?", "Sandıkta ne var?", [MA_Q(), J("فِي", "الصُّنْدُوقِ؟", "sunduq", HK)]),
 ("In it is a small locked chest!", "İçinde kilitli küçük bir sandık!", [JP("فِيهِ", "هِ", HKM, ("الصُّنْدُوقِ", "the chest", "sandık")), ML("صُنْدُوقٌ", "sunduq"), A("صَغِيرٌ", "saghir", "raf", ("صُنْدُوقٌ", "a chest", "sandık")), A("مُغْلَقٌ!", "mughlaq", "raf", ("صُنْدُوقٌ", "a chest", "sandık"), g=["ism-maful"])]),
 ("The monkey took up his stone.", "Maymun taşını aldı.", [V("أَخَذَ", "akhadha"), QR(), O("حَجَرَهُ.", "hajar", enc="هُ", ref=APE)]),
 ("The elephant said: «Do not open it, monkey!»", "Fil dedi: «Açma, ey maymun!»", [Q(), F("الْفِيلُ:", "fil-elephant"), NAHY(), FT("تَفْتَحْ", APE, "uly", hid="أَنْتَ", cl=MAQUL), YA(), NAKIRA("قِرْدُ!", "qird")]),
 ]])

if __name__ == "__main__":
    for slug in OURS:
        if len(sys.argv) > 1 and slug not in sys.argv[1:]: continue
        e = T491[slug]
        m = {"id": slug, "storyGroup": slug, "title": e["title"], "subtitle": e["sub"], "level": 1, "levelName": "Beginner", "version": "0.1.0", "published": "2026-12-25", "access": "free", "attribution": NOTE}
        finish491(slug, e["titles"], [[SEN(k, en, tr, flat(ts)) for k, (en, tr, ts) in enumerate(S, 1)] for S in e["ch"]], e["new"], m, e["here"])
