"""zaman494_common — the kit of the series «قِيمَةُ الزَّمَنِ / Zamanın değeri / The worth of time» (v494-ZEM): six short reports on how scholars kept their time.

The subject and the order of the reports follow ʿAbd al-Fattāḥ Abū Ghudda (d. 1417/1997), «Qīmat al-zaman ʿinda al-ʿulamāʾ»; NO letter is copied from his book. Every
received word is from the older source named in the package and stands in research/sources/<slug>-src.txt.

  retell()    a retelling in our own easy words (the house of retellings377_common); `text` = its second chapter, the received line itself, held to its source
  received()  a received text as a package of its own (the house of stories376_common): the span guard, the printed vowels, the named corrections
"""
import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import retellings377_common as _r
import stories376_common as _k
from retellings377_common import *          # noqa: F401,F403
from retellings377_common import _w, _ns as _rns
from author_sahl_tales import HALIYA, ISTINAF, fix_, _end, NAFSIHI, NAFS_G        # noqa: F401
from uyun380_common import KH_INNA, KH_KANA, KH_MUBT, WIQAYA, ILLA_HASR          # noqa: F401
from tabaqat_common import ROLE, VK, PRE_TXT, SIGN

Z494 = json.loads((ROOT / "research/stories494-zem.json").read_text(encoding="utf-8"))
SLUGS494 = tuple(Z494["slugs"] + Z494["texts"])
_r.SLUGS377 = tuple(sorted(set(_r.SLUGS377) | set(SLUGS494))); _rns["SLUGS377"] = _r.SLUGS377
_k.SLUGS376 = tuple(sorted(set(_k.SLUGS376) | set(SLUGS494))); _k._ns["SLUGS376"] = _k.SLUGS376
_k.PUBLISHED = Z494["published"]; _r.PUBLISHED = Z494["published"]

SERIES = ("وَهِيَ مِنْ سِلْسِلَةِ «قِيمَةِ الزَّمَنِ»، تَتْبَعُ مَوْضُوعَ كِتَابِ «قِيمَةِ الزَّمَنِ عِنْدَ الْعُلَمَاءِ» لِعَبْدِ الْفَتَّاحِ أَبُو غُدَّةَ (ت ١٤١٧ هـ)، وَالْخَبَرُ فِيهِ ص %s، وَالنُّصُوصُ هُنَا مِنْ مَصَادِرِهَا الْأُولَى. ",
          "One of the series «The worth of time»: it follows the subject of ʿAbd al-Fattāḥ Abū Ghudda's (d. 1417 AH) book «Qīmat al-zaman ʿinda al-ʿulamāʾ», where this report stands on p. %s; the texts here are from their first sources, not from his book. ",
          "«Zamanın değeri» dizisindendir. Bu dizi, Abdülfettâh Ebû Gudde'nin (ö. 1417) «Kıymetü'z-zemen inde'l-ulemâ» kitabının konusunu izler (haber orada s. %s); metinler ilk kaynaklarındandır, onun kitabından alınmamıştır. ")
def _ar_no(s): return s.translate(str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩"))
def series(page, more=("", "", "")):
    return (SERIES[0] % _ar_no(page) + more[0], SERIES[1] % page + more[1], SERIES[2] % page + more[2])

# ---- the sources ---------------------------------------------------------------------------------------------------------
B494 = {
 "siyar": ("«سِيَرُ أَعْلَامِ النُّبَلَاءِ» لِلذَّهَبِيِّ (ت ٧٤٨ هـ)، مُؤَسَّسَةُ الرِّسَالَةِ (الشَّامِلَةُ ٣٩٧٤)", "«Siyar aʿlām al-nubalāʾ» by al-Dhahabī (d. 748 AH), Muʾassasat al-Risāla (Shamela book 3974)", "Zehebî'nin (ö. 748) «Siyeru a'lâmi'n-nübelâ» adlı eseri, Müessesetü'r-Risâle (Şâmile kitap 3974)"),
 "jami": ("«الْجَامِعُ لِأَخْلَاقِ الرَّاوِي وَآدَابِ السَّامِعِ» لِلْخَطِيبِ الْبَغْدَادِيِّ (ت ٤٦٣ هـ) (الشَّامِلَةُ ٤٧٧٠)", "«al-Jāmiʿ li-akhlāq al-rāwī wa-ādāb al-sāmiʿ» by al-Khaṭīb al-Baghdādī (d. 463 AH) (Shamela book 4770)", "Hatîb el-Bağdâdî'nin (ö. 463) «el-Câmi' li-ahlâki'r-râvî ve âdâbi's-sâmi'» adlı eseri (Şâmile kitap 4770)"),
 "tabyin": ("«تَبْيِينُ كَذِبِ الْمُفْتَرِي» لِأَبِي الْقَاسِمِ ابْنِ عَسَاكِرَ (ت ٥٧١ هـ) (الشَّامِلَةُ ٢٢٨٦)", "«Tabyīn kadhib al-muftarī» by Abū al-Qāsim Ibn ʿAsākir (d. 571 AH) (Shamela book 2286)", "Ebü'l-Kâsım İbn Asâkir'in (ö. 571) «Tebyînü kezibi'l-müfterî» adlı eseri (Şâmile kitap 2286)"),
 "shamail": ("«الشَّمَائِلُ الْمُحَمَّدِيَّةُ» لِأَبِي عِيسَى التِّرْمِذِيِّ (ت ٢٧٩ هـ)، تَحْقِيقُ سَيِّدٍ الْجَلِيمِيِّ، مَكَّةُ ١٤١٣ هـ (الشَّامِلَةُ ٤٧٩٣)", "«al-Shamāʾil al-Muḥammadiyya» by Abū ʿĪsā al-Tirmidhī (d. 279 AH), ed. Sayyid al-Jalīmī, Mecca 1413 AH (Shamela book 4793)", "Ebû Îsâ et-Tirmizî'nin (ö. 279) «eş-Şemâilü'l-Muhammediyye» adlı eseri, thk. Seyyid el-Celîmî, Mekke 1413 (Şâmile kitap 4793)"),
 "sayd": ("«صَيْدُ الْخَاطِرِ» لِأَبِي الْفَرَجِ ابْنِ الْجَوْزِيِّ (ت ٥٩٧ هـ)، دَارُ الْقَلَمِ، دِمَشْقُ ١٤٢٥ هـ (الشَّامِلَةُ ٤٤٣٥)", "«Ṣayd al-khāṭir» by Abū al-Faraj Ibn al-Jawzī (d. 597 AH), Dār al-Qalam, Damascus 1425 AH (Shamela book 4435)", "Ebü'l-Ferec İbnü'l-Cevzî'nin (ö. 597) «Saydü'l-hâtır» adlı eseri, Dârü'l-Kalem, Dımaşk 1425 (Şâmile kitap 4435)"),
 "bustan": ("«بُسْتَانُ الْعَارِفِينَ» لِلنَّوَوِيِّ (ت ٦٧٦ هـ)، دَارُ الرَّيَّانِ (الشَّامِلَةُ ٤٦٢٠)", "«Bustān al-ʿārifīn» by al-Nawawī (d. 676 AH), Dār al-Rayyān (Shamela book 4620)", "Nevevî'nin (ö. 676) «Bustânü'l-ârifîn» adlı eseri, Dârü'r-Reyyân (Şâmile kitap 4620)"),
}
_k.BOOK.update({"z-" + k: v for k, v in B494.items()})
_k.VOW["full"] = ("الضَّبْطُ: النَّصُّ الْإِلِكْتُرُونِيُّ مَضْبُوطٌ كُلُّهُ، فَأُبْقِيَ ضَبْطُهُ عَلَى إِمْلَاءِ التَّطْبِيقِ، وَتَقْطِيعُ الْجُمَلِ مِنْ عَمَلِنَا. ",
                  "VOWELLING: the e-text is vowelled throughout; its vowels are kept, set in the app's spelling. The division into sentences is ours. ",
                  "HAREKE: elektronik metin baştan sona harekelidir; harekesi, uygulamanın imlâsıyla korunmuştur. Cümlelere bölme bize aittir. ")
_k.VOW["bare"] = ("الضَّبْطُ: النَّصُّ الْإِلِكْتُرُونِيُّ خَالٍ مِنَ الشَّكْلِ، فَكُلُّ حَرَكَةٍ هُنَا مِنْ ضَبْطِنَا نَحْنُ، وَكَذَلِكَ التَّرْقِيمُ وَتَقْطِيعُ الْجُمَلِ. ",
                  "VOWELLING: the e-text has no vowel sign and no punctuation at all, so EVERY vowel and every mark in this package is ours (editorial), as is the division into sentences. ",
                  "HAREKE: elektronik metinde hiç hareke ve noktalama yoktur; bu paketteki HER hareke ve her işaret bize aittir (editoryal), cümlelere bölme de öyle. ")
W = lambda ar, en, tr: (ar, en, tr)

# ---- the short hand: what this wave adds ---------------------------------------------------------------------------------
CLASS["naqis-verbs"] += " nada amla hafiya-pen bara-pen laqiya mada hama-protect ana-mean"; CLASS["hollow-verbs"] += " istaadda qama aqama ihtaja"; CLASS["doubled-verbs"] += " qatta-pen aadda"; CLASS["mithal-verbs"] += " istayqaza"
FORM.update({"nada": "form-iii-verbs", "inkasara": "form-vii-verbs", "alqama-feed": "form-iv-verbs", "amla": "form-iv-verbs", "akhraja": "form-iv-verbs", "aslaha": "form-iv-verbs", "aadda": "form-iv-verbs", "arsada": "form-iv-verbs",
             "istayqaza": "form-x-verbs", "istaghraqa": "form-x-verbs", "ihtaja": "form-viii-verbs", "intazara": "form-viii-verbs", "ishtaghala": "form-viii-verbs", "haddatha": "form-ii-verbs", "jawara": "form-iii-verbs", "aqama": "form-iv-verbs"})
for _a, _b in (("ismlakinna", ("اسْمُ لَكِنَّ", "The noun of lākinna", "Lâkinne'nin ismi", ["inna-wa-akhawatuha"], "nasb")), ("khlakinna", ("خَبَرُ لَكِنَّ", "The predicate of lākinna", "Lâkinne'nin haberi", ["inna-wa-akhawatuha"], "raf")),
               ("isman", ("اسْمُ أَنَّ", "The noun of anna", "Enne'nin ismi", ["inna-wa-akhawatuha"], "nasb")), ("khsara", ("خَبَرُ صَارَ", "The predicate of ṣāra", "Sâra'nın haberi", ["kana-wa-akhawatuha"], "nasb"))):
    ROLE.setdefault(_a, _b)
VK["usam"] = ("فِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَنْصُوبٌ بِـ«أَنْ» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ الْمُقَدَّرَةُ عَلَى الْأَلِفِ لِلتَّعَذُّرِ", "A present verb in the passive, in nasb after أَنْ, the fatḥa estimated on the alif", "«En» ile mansûb meçhul muzâri; fetha elif üzerinde takdîrî")
VK["usla"] = ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ", "A present verb in nasb after the أَنْ of لِئَلَّا, by the fatḥa", "«Li-ellâ»daki «en» ile mansûb muzâri, fetha ile")
VK["usalif"] = ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ الْمُقَدَّرَةُ عَلَى الْأَلِفِ لِلتَّعَذُّرِ", "A present verb in nasb after أَنْ, the fatḥa estimated on the alif", "«En» ile mansûb muzâri; fetha elif üzerinde takdîrî")
VK["us5"] = ("فِعْلٌ مُضَارِعٌ مَنْصُوبٌ بِـ«أَنْ» وَعَلَامَةُ نَصْبِهِ حَذْفُ النُّونِ لِأَنَّهُ مِنَ الْأَفْعَالِ الْخَمْسَةِ، وَالْوَاوُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ فَاعِلٌ",
             "A present verb in nasb after أَنْ, by the dropped nūn (one of the five verbs); the waw is its doer, in the seat of raf'", "«En» ile mansûb muzâri, nasbı nûnun hazfiyle (ef'âl-i hamse); vâv fâildir, mahallen merfû")
# what a word means HERE: a gloss carried over from another story may name another man, or a sense this place does not have. Read against every place of the nine.
HERE494 = {
 "": {"kitab": ("a book (pl. كُتُب)", "kitap (ç. كُتُب)"), "qama": ("to stand up, to get up", "kalkmak, ayağa kalkmak"), "shaykh": ("a teacher, a master of learning; an elder", "hoca, şeyh; yaşlı kimse"),
      "ukht": ("a sister (pl. أَخَوَات)", "kız kardeş (ç. أَخَوَات)"), "wadaa": ("to put, to place", "koymak"), "rajul": ("a man (pl. رِجَال)", "adam (ç. رِجَال)"), "maksur": ("broken (ism mafʿūl of كَسَرَ)", "kırık (كَسَرَ'nin ism-i mef'ûlü)"),
      "amila": ("to work, to act", "çalışmak, iş yapmak"), "ahad": ("anyone, one; after a negation: no one", "kimse, biri; olumsuzdan sonra: hiç kimse"), "saa-hour": ("an hour, a span of time", "saat, bir zaman parçası"),
      "marra-once": ("a time, once (dual مَرَّتَيْنِ: twice)", "kez, defa (tesniyesi مَرَّتَيْنِ: iki kez)"), "bal": ("rather, nay", "aksine, bilakis"), "qabada": ("(with عَلَى) to take hold of, to seize", "(عَلَى ile) tutmak, yakalamak"),
      "islah": ("mending, setting right (masdar of أَصْلَحَ)", "düzeltme, onarma (أَصْلَحَ'nin masdarı)"), "aslaha": ("to mend, to put right (Form IV)", "düzeltmek, onarmak (if'âl bâbı)"), "hadir": ("ready, present (ism fa'il)", "hazır, mevcut (ism-i fâil)"),
      "an-jarr": ("from; about (سَأَلَ عَنْ: he asked about)", "-den; hakkında (سَأَلَ عَنْ: … hakkında sordu)"), "manaa": ("to hinder, to keep from", "engellemek, alıkoymak"), "qalil": ("little, few", "az"),
      "yahya": ("Yaḥyā — a man's name (a diptote on the verb's pattern); here Yaḥyā ibn Maʿīn (d. 233 AH), the great critic of ḥadīth", "Yahyâ — erkek adı (fiil vezninde, gayr-i munsarif); burada büyük hadis tenkitçisi Yahyâ b. Maîn (ö. 233)"),
      "ubayd-name": ("ʿUbayd — a man's name; here ʿUbayd ibn Yaʿīsh of Kufa (d. 229 AH), a ḥadīth scholar", "Ubeyd — erkek adı; burada Kûfeli hadis âlimi Ubeyd b. Yaîş (ö. 229)"),
      "humayd": ("Ḥumayd — a man's name; here the father of ʿAbd ibn Ḥumayd", "Humeyd — erkek adı; burada Abd b. Humeyd'in babası"),
      "fadl-alam": ("al-Faḍl — a man's name; here the father of Muḥammad ibn al-Faḍl of Baṣra, the shaykh of this report", "el-Fadl — erkek adı; burada bu haberin hocası Basralı Muhammed b. el-Fadl'ın babası"),
      "hammad-name": ("Ḥammād — a man's name; here Ḥammād ibn Salama of Baṣra (d. 167 AH)", "Hammâd — erkek adı; burada Basralı Hammâd b. Seleme (ö. 167)"),
      "salama-name": ("Salama — a man's name, here the father of Ḥammād ibn Salama; a diptote, being a name with the feminine tā'", "Seleme — erkek adı, burada Hammâd b. Seleme'nin babası; te'nîs tâ'sı taşıyan özel isim olduğu için gayr-i munsarif"),
      "hasan-name": ("al-Ḥasan — a man's name; here the father of al-Muʾammal, who tells of Sulaym", "el-Hasan — erkek adı; burada Süleym'i anlatan Müemmel'in babası"),
      "ibrahim": ("Ibrāhīm — a man's name; here Ibrāhīm ibn ʿĪsā al-Murādī, al-Nawawī's shaykh, who tells this", "İbrâhim — erkek adı; burada bunu anlatan, Nevevî'nin hocası İbrâhim b. Îsâ el-Murâdî")},
 "zaman-qalam-bi-dinar": {"bi": ("with, by; here the price: for (a dinar)", "ile; burada bedel: (bir dinar) karşılığında")},
 "zaman-ubayd-wa-ukhtuhu": {"bi": ("with, by; of time: at (بِاللَّيْلِ: at night)", "ile; zamanda: -leyin (بِاللَّيْلِ: geceleyin)")},
 "zaman-amlihi-alayya": {"akhadha": ("to take (its amr is خُذْ); with بِ: to take hold of", "almak (emri خُذْ'dur); بِ ile: tutmak")},
 "zaman-ibn-al-jawzi-wa-al-zuwwar": {"ghadiba": ("to be angry, to take offence", "kızmak, gücenmek")},
 "zaman-nass-ibn-al-jawzi": {"jaala": ("to make (something into, or part of, something)", "kılmak, yapmak; (bir şeyden) saymak")},
 "zaman-al-siraj-fi-al-layl": {"bi": ("with, by; here the place: in (Cairo)", "ile; burada yer: (Kahire)'de")},
 "zaman-nass-al-siraj": {"bi": ("with, by; of a place: in", "ile; yerde: -de")},
}
def here_for(slug, chaps, new=None, here=None):
    """the glosses of HERE494 whose word stands in this package; a gloss the author script gives itself goes first"""
    used = {x for S in chaps for s in S for t in flat(s["tokens"]) for x in [t["lex"]] + [a["lex"] for a in t.get("segments", [])]}
    out = {k: v for k, v in {**HERE494[""], **HERE494.get(slug, {})}.items() if k in used and k not in (new or {})}
    return {**out, **(here or {})}
def FA_TAL(t):
    """the fāʾ that gives the reason of what went before («for …»), not one that conjoins"""
    return fix_(t, ("الْفَاءُ عَاطِفَةٌ", "الْفَاءُ تَعْلِيلِيَّةٌ"), ("The fa conjoins", "The fa gives the reason"), ("«bunun üzerine» + ", "Fâ ta'lîl içindir; "))
def NM(full, lex, role, case=None, **kw):
    """a proper name; its closing mark is written on the word"""
    w, p = _w(full, ()); return NAME(w, lex, role, case, p=p, **kw)
def BN_(case, of, p=None): return BN(case, of, p=p)
def LILA(hang, p=None, pre=()):
    """لِئَلَّا"""
    return tok("لِئَلَّا", "li", "prep", ["huruf-jarr", "an-masdariyya", "la-nafiya"], "اللَّامُ حَرْفُ جَرٍّ لِلتَّعْلِيلِ، وَ«أَنْ» حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ أُدْغِمَتْ نُونُهُ فِي لَامِ «لَا»، وَ«لَا» نَافِيَةٌ — وَالْمَصْدَرُ الْمُؤَوَّلُ مَجْرُورٌ بِاللَّامِ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ " + hang[0] + ".",
               "«so that … not»: the lam of purpose, a jarr letter; أَنْ, its nūn merged into the lām of لَا «not» — the maṣdar they make is in jarr after the lam; the phrase hangs on " + hang[1] + ".",
               "«-mesin diye»: ta'lîl lâmı (cer harfi), nûnu «lâ»nın lâmına idgam edilmiş «en» ve nefy «lâ»sı — müevvel masdar lâm ile mecrûr; câr-mecrûr " + hang[2] + " müteallik.", punct=p,
               segments=[seg("لِ", "li", "prep"), seg("ئَ", "an-masdariyya", "part"), seg("لَّا", "la-nafiya", "part")])
def HAL_(p=None): return PART("هَلْ", "hal-istifham", "حَرْفُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ.", "هَلْ, the particle of a yes-or-no question, with no seat.", "«Hel» soru harfi, mahalli yoktur.", ["al-istifham"], p=p)
def THM(p=None): return THUMMA(p)
def ALAN(hang, p=None):
    return tok("الْآنَ", "al-an", "noun", ["maful-fih"], "ظَرْفُ زَمَانٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ — مُتَعَلِّقٌ " + hang[0] + ".", "«now»: an adverb of time built on fatḥa in the seat of nasb; it hangs on " + hang[1] + ".", "«şimdi»: fetha üzere mebnî zaman zarfı, mahallen mansûb; " + hang[2] + " müteallik.", punct=p)

# ---- a paradigm made from a stored one, its radicals put in their seats; the seats a plain exchange of letters would spoil are given by hand ----------------
_CELLS = ("masdar", "ismFail", "mazi", "mudari", "amr", "mansub", "majzum", "majzum2", "ismMaful", "majhulMazi", "majhulMudari")
def PARA(model, letters, **by_hand):
    src = FROM_PARADIGM(model, {}); tr = str.maketrans(letters)
    for k in _CELLS:
        if k in src: src[k] = json.loads(json.dumps(src[k], ensure_ascii=False).translate(tr))
    for k in [k for k in src if k not in _CELLS and k not in ("bab", "wazn")]: del src[k]
    src.update(by_hand); return {k: v for k, v in src.items() if v is not None}

# ---- the two houses ------------------------------------------------------------------------------------------------------
def _span(slug, S, corr=(), changed=()):
    C = [[dict(s, tokens=flat(s["tokens"])) for s in S]]; C[:] = _k.spell_all(C)
    src, fixed, mine = _k.guard(slug, C, corr); ch = sorted(set(_k.vowels(fixed, mine)))
    assert ch == sorted(set(changed)), ("printed vowels we do not keep: name them", ch)
    print(slug, "— the received words:", len(src), "in order;", len(corr), "correction(s);", len(ch), "printed vowel(s) not kept")
def SENS(rows):
    out = [SEN(k, en, tr, flat(ts)) for k, (en, tr, ts) in enumerate(rows, 1)]
    for s in out:
        for t in s["tokens"]: t["irab"]["en"] = t["irab"]["en"].replace("djective (naʿt) «", "djective (naʿt) of «")
    return out
OURS = ("وَالنَّصُّ كُلُّهُ يَنْتَظِرُ مُرَاجَعَةَ الْعَالِمِ.", "The vowels, the translations and every iʿrāb line are ours;", "Harekeler, tercümeler ve bütün i'râb satırları bize aittir;")
def retell(slug, level, title, sub, book, where, changed, S, page, new=None, here=None, vnew=None, text=None, text_title=None, corr=(), chg=(), note=("", "", ""), more=("", "", ""), vow2=None):
    """S = [(en, tr, tokens)] our own words; `text` = the received line as a second chapter; note = (ar, en, tr) said of that chapter; vow2 = (ar, en, tr) whose vowels chapter 2 has"""
    m = manifest377(slug, level, title, sub, where, changed, book=B494[book], extra=series(page, more), quote=note)
    assert bool(text) == bool(vow2), "say whose vowels the received chapter has"
    if text:
        A = m["attribution"]
        for l, a, b in (("ar", OURS[0], vow2[0] + OURS[0] if vow2 else ""), ("en", OURS[1], "The vowels of chapter 1, the translations and every iʿrāb line are ours; " + vow2[1] + ";"), ("tr", OURS[2], "1. bölümün harekeleri, tercümeler ve bütün i'râb satırları bize aittir; " + vow2[2] + ";")):
            assert A[l].count(a) == 1, (l, a); A[l] = A[l].replace(a, b)
    T, C = [title], [SENS(S)]
    if text: T.append(text_title); C.append(SENS(text)); _span(slug, C[1], corr, chg)
    return finish377(slug, T, C, new or {}, m, here_for(slug, C, new, here), vnew)
CH2 = {"ar": "كَمَا فِي الْكِتَابِ", "en": "In the book's own words", "tr": "Kitaptaki sözle"}
def received(slug, level, title, sub, book, where, span, S, page, new=None, here=None, vnew=None, corr=(), chg=(), more=("", "", ""), **kw):
    m = _k.manifest376(slug, level, title, sub, "z-" + book, where, span, changed=chg, corrections=corr, extra=series(page, more), **kw)
    C = [[dict(s, tokens=flat(s["tokens"])) for s in SENS(S)]]
    return _k.finish(slug, [title], C, new or {}, m, here_for(slug, C, new, here), None, vnew, CORR=corr, CHANGED=chg)
SIGN["mulh"].setdefault("raf", ("بِالْأَلِفِ لِأَنَّهُ مُلْحَقٌ بِالْمُثَنَّى", " by the alif (treated as a dual)", " (elif ile; tesniyeye mülhak)"))
SIGN["mulh"].setdefault("nasb", ("بِالْيَاءِ لِأَنَّهُ مُلْحَقٌ بِالْمُثَنَّى", " by the ya (treated as a dual)", " (yâ ile; tesniyeye mülhak)"))
def LIU(full, lex, ref, enc=None, encref=None, hid="هُوَ", hang=("", "", "")):
    """لِيُخْرِجَ: the lam of purpose and its verb"""
    return VERB(full, lex, "uslam", g=["lam-taleel"], form=FORM.get(lex), hid=hid, ref=ref, enc=enc, encref=encref, pre=("li-taleel",),
                cl=(" — وَالْجَارُّ وَالْمَصْدَرُ الْمُؤَوَّلُ مُتَعَلِّقَانِ " + hang[0], "; the lam and the maṣdar it governs hang on " + hang[1], "; lâm ile müevvel masdar " + hang[2] + " müteallik"))
_N12 = ["asma-al-adad-fil-kafiya", "al-mabni-al-lazim-al-murakkab-al-adadi-wa-bayta-bayta-wa-ithna-ashar"]
def TWELVE_F(full, role, case, note=("", "", "")):
    """اثْنَتَا / اثْنَتَيْ عَشْرَةَ سَنَةً"""
    return [n_(full, "ithnan", role, case, sign="mulh", g=_N12, note=ADD((" — وَهُوَ الْجُزْءُ الْأَوَّلُ مِنَ الْعَدَدِ، وَ«عَشْرَةَ» قَامَتْ مَقَامَ نُونِهِ", "; it is the first half of the number «twelve», عَشْرَةَ standing where its nūn was", "; «on iki» sayısının ilk cüzüdür, «aşrate» nûnunun yerini tutar"), note)),
            tok("عَشْرَةَ", "ashara", "noun", _N12, "الْجُزْءُ الثَّانِي مِنَ الْعَدَدِ، مَبْنِيٌّ عَلَى الْفَتْحِ لَا مَحَلَّ لَهُ مِنَ الْإِعْرَابِ.", "The second half of the number, built on fatḥa; it has no seat.", "Sayının ikinci cüzü, fetha üzere mebnî; i'râbdan mahalli yoktur.")]
QULTU = lambda ref, pre=("fa",), p=":": VERB(_w("قُلْتُ", pre)[0], "qala", "mtu", g=["hollow-verbs"], pre=pre, cl=QALA_W, p=p)
def GAP_(t):
    """the closing mark of a word after which something of the source is left out"""
    t["punctAfter"] = ". […]"; return t
