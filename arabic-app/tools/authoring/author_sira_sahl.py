"""Author the four easy retellings after al-Nadwī's Sīra — content/samples/hadith-sira-sahl-* (v495-NDW), level 2.

The narrator's sentences are OURS, in simple words; what is said in them is RECEIVED, letter for letter and vowel for vowel: al-Bukhārī 2262 and 4971
(research/sources/hadith-sira-sahl-src.txt) and the saying of the pact as al-Nadwī quotes it (taken token by token out of his ch. 125). SAID below holds
each saying as it must stand; the script stops when a letter or a vowel of the story differs from it, or when it is not in the source.
No scene, feeling or speech is added. Each tale leads on to ITS chapter of the Sīra (ASLB495 in the reader; research/stories495-ndw.json).
Run AFTER author_al_sira_al_nabawiyya_nadwi.py: python3 tools/authoring/author_sira_sahl.py [slug …]
"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import muallim494_common as U
from author_sahl_tales import *
import retellings377_common as _r

LIST495 = json.loads((U.ROOT / "research/stories495-ndw.json").read_text(encoding="utf-8"))
SAHL495, ASL495 = tuple(LIST495["slugs"]), LIST495["asl"]
_r.SLUGS377 = tuple(_r.SLUGS377) + SAHL495; _r._ns["SLUGS377"] = _r.SLUGS377; _r.PUBLISHED = "2026-12-30"
SIRA = "al-sira-al-nabawiyya-nadwi"
FORM.update({"ittajaha": "form-viii-verbs", "ikhtasama": "form-viii-verbs", "istaadda": "form-x-verbs", "ishtara": "form-viii-verbs", "ijtamaa": "form-viii-verbs", "taahada-pact": "form-vi-verbs",
             "akhfa": "form-iv-verbs", "azhara": "form-iv-verbs", "nada": "form-iii-verbs", "arsala": "form-iv-verbs", "akhbara": "form-iv-verbs", "jarraba": "form-ii-verbs"})
CLASS["naqis-verbs"] += " raa-graze qawiya bana qada-judge ishtara aata akhfa nada rawa radiya"; CLASS["doubled-verbs"] += " shamma istaadda radda"; CLASS["mithal-verbs"] += " ittajaha"; CLASS["mahmuz-verbs"] += " amara-command"
W = lambda full, pre: _r._w(full, (pre,) if pre else ())
def KN(full, kind, ism=None, pre="", cl=("", "", "")): return U.KANA(W(full, pre)[0], kind, ism, pre=(pre,) if pre else (), cl=cl)
def N(role, end=None): return U.NABI_N(role, p=end, by="إِلَى" if role == "majr" else None)      # «النَّبِيُّ صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ»
NABI = U.NABI; KHB = U.KH_MUBT; KH_KANA = U.KH_KANA
SHEP = ("الرَّاعِي", "the shepherd", "çoban"); SHEEP = ("الْغَنَمِ", "the sheep", "koyunlar"); PROPHET = ("«نَبِيًّا»", "that prophet", "o peygamber")
STONE = ("الْحَجَرِ", "the stone", "taş"); PPL = ("النَّاسِ", "the people", "insanlar"); TRIBE = ("الْقَبِيلَةِ", "the tribe", "kabile"); CLOTH = ("الثَّوْبِ", "the cloth", "kumaş"); MANR = ("«رَجُلٍ»", "that man", "o adam")
BUYER = ("الْمُشْتَرِي", "the buyer", "satın alan"); STR = ("الْغَرِيبِ", "the stranger", "yabancı"); GOODS = ("الْمَتَاعِ", "the goods", "mal"); GOOD = ("الرِّجَالِ الْكِرَامِ", "the noble men", "o iyi adamlar"); IJ = ("ابْنِ جُدْعَانَ", "Ibn Judʿān", "İbn Cüd'ân")
CALL_ = ("الدَّعْوَةِ", "his call", "daveti"); MANW = ("«مَنْ»", "«whoever»", "«men»: kim")
def HA_(ar, en, tr): return ("بِمَحْذُوفٍ حَالٍ مِنْ «" + ar + "»", "an omitted ḥāl of «" + en + "»", "«" + tr + "» kelimesinin mahzûf hâline")
def SEATP(full, lex, ref, note, pre=()): return P(full, lex, ref, pre=pre, note=note)
def AN(seat): return U.AN_M(seat)
ANH = ("الْهَمْزَةُ لِلِاسْتِفْهَامِ، وَ", "The hamza asks; ", "Hemze soru içindir; ")
def YAKUNU():
    return tok("يَكُونُوا", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs", "an-masdariyya", "afal-khamsa"],
        "فِعْلٌ مُضَارِعٌ نَاقِصٌ مَنْصُوبٌ بِـ«أَنْ» وَعَلَامَةُ نَصْبِهِ حَذْفُ النُّونِ لِأَنَّهُ مِنَ الْأَفْعَالِ الْخَمْسَةِ، وَالْوَاوُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ رَفْعٍ اسْمُهُ.",
        "An incomplete present verb in nasb after أَنْ, by dropping its nūn (one of the five verbs); the waw («they») is its noun, in the seat of raf'.",
        "«En» ile mansûb nâkıs muzâri, nûnun hazfiyle (ef'âl-i hamse); vâv (onlar) ismi, mahallen merfû.")
def QABLU():
    return tok("قَبْلُ", "qablu", "noun", ["al-kinayat-wal-zuruf-al-mabniyya", "huruf-jarr"], "ظَرْفٌ مَبْنِيٌّ عَلَى الضَّمِّ لِأَنَّهُ قُطِعَ عَنِ الْإِضَافَةِ، فِي مَحَلِّ جَرٍّ بِـ«مِنْ».",
        "An adverb «before», built on ḍamma because what it was annexed to is left unsaid, in the seat of jarr after مِنْ.", "«Önce» zarfı; muzâfun ileyhi söylenmediği için damme üzere mebnî, «min» ile mahallen mecrûr.")
def TAKUN():
    return tok("تَكُنْ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs", "lam-jazim"], "فِعْلٌ مُضَارِعٌ تَامٌّ (بِمَعْنَى: تَحْدُثْ) مَجْزُومٌ بِـ«لَمْ» وَعَلَامَةُ جَزْمِهِ السُّكُونُ، وَالْفَاعِلُ بَعْدَهُ.",
        "A complete present verb («came about»), in jazm after لَمْ, by the sukūn; its doer follows — here كَانَ needs no predicate.", "Tam fiil («meydana gelmedi»), «lem» ile meczûm muzâri, sükûn ile; fâili sonra gelir — burada kâne haber istemez.")
def IN_SH():
    return PART("إِنْ", "in-shartiyya", "حَرْفُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ.", "«If»: the particle of condition; it puts the verb in jazm.", "«Eğer»: cezmeden şart harfi.", ["in-shartiyya", "nawasib-wa-jawazim-al-mudari"])
def A_KUNTUM():
    return tok("أَكُنْتُمْ", "kana", "verb", ["kana-wa-akhawatuha", "hollow-verbs", "al-istifham", "al-bariz-al-muttasil"], ANH[0] + "كَانَ فِعْلٌ مَاضٍ نَاقِصٌ مَبْنِيٌّ عَلَى السُّكُونِ، وَتُمْ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ رَفْعٍ اسْمُهُ — وَجَوَابُ الشَّرْطِ مَحْذُوفٌ يَدُلُّ عَلَيْهِ هَذَا السُّؤَالُ.",
        ANH[1] + "an incomplete past verb, built on sukūn; تُمْ («you all») is its noun, in the seat of raf' — the answer of the condition is left unsaid: this question shows it.",
        ANH[2] + "nâkıs mâzî, sükûn üzere mebnî; «tüm» (siz) ismi, mahallen merfû — şartın cevabı mahzûftur, bu soru onu gösterir.", segments=[seg("أَ", "hamza-istifham", "part"), seg("كُنْ", "kana", "verb"), seg("تُمْ", "pron-2mp", "pron")])
def MUSADDIQIYYA():
    return tok("مُصَدِّقِيَّ", "musaddiq", "noun", ["kana-wa-akhawatuha", "ya-al-mutakallim", "idafa-definiteness"], "خَبَرُ «كَانَ» مَنْصُوبٌ بِالْيَاءِ لِأَنَّهُ جَمْعُ مُذَكَّرٍ سَالِمٌ، وَحُذِفَتِ النُّونُ لِلْإِضَافَةِ وَأُدْغِمَتِ الْيَاءُ فِي يَاءِ الْمُتَكَلِّمِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.",
        "The predicate of كَانَ, in nasb by the ya (a sound masculine plural); its nūn fell for the iḍāfa and its ya ran into the ya «me», which is the second term, in the seat of jarr — «those who believe me».",
        "Kâne'nin haberi, yâ ile mansûb (cem-i müzekker sâlim); nûnu izâfet için düştü, yâsı mütekellim yâsına idgâm edildi; yâ (beni) muzâfun ileyh, mahallen mecrûr — «bana inananlar».", punct="؟",
        segments=[seg("مُصَدِّقِي", "musaddiq", "noun"), seg("ي", "pron-1s", "pron")])
def MAN_SH():
    return tok("وَمَنْ", "man", "pron", ["mubtada-khabar", "nawasib-wa-jawazim-al-mudari"], "الْوَاوُ عَاطِفَةٌ، وَمَنْ اسْمُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.",
        "The waw conjoins; مَنْ «whoever», a conditional noun, built, in the seat of raf' as the mubtadaʾ.", "Vâv atıf; «men» (kim) cezmeden şart ismi, mebnî, mübtedâ olarak mahallen merfû.", segments=[seg("وَ", "wa", "conj"), seg("مَنْ", "man", "pron")])
SHART = (" — وَهُوَ فِعْلُ الشَّرْطِ فِي مَحَلِّ جَزْمٍ", " — it is the verb of the condition, in the seat of jazm", " — şart fiilidir, mahallen meczûm")
JAWAB = (" — وَهُوَ جَوَابُ الشَّرْطِ فِي مَحَلِّ جَزْمٍ", " — it is the answer of the condition, in the seat of jazm", " — şartın cevabıdır, mahallen meczûm")
def FROMC(ch, sid, a, b, end=None):
    """the words a … b of one sentence of the Sīra, with their own lines"""
    s = next(x for x in json.loads((U.ROOT / f"content/samples/{SIRA}/chapters/{ch}.json").read_text(encoding="utf-8"))["sentences"] if x["id"] == sid)
    r = json.loads(json.dumps(s["tokens"][a:b]))
    for t in r: t["grammar"] = [g for g in t["grammar"] if g != "al-iqtibas-wal-tadmin"]        # here the saying is quoted with its speaker named: no iqtibās
    if end is not None: r[-1]["punctAfter"] = end
    return r
SAHIH = lambda no, pg, art: (f"وَكَلَامُ النَّبِيِّ ﷺ {art}", f"The words of the Prophet ﷺ in it are al-Bukhārī's, letter for letter: no. {no}, {pg}. ", f"İçindeki Peygamber ﷺ sözleri Buhârî'nin lafzıyla, harfi harfinedir: no. {no}, {pg}. ")
BOOK_N = ("«السِّيرَةِ النَّبَوِيَّةِ» لِأَبِي الْحَسَنِ عَلِيٍّ الْحَسَنِيِّ النَّدْوِيِّ (ت ١٤٢٠ هـ)، دَارُ ابْنِ كَثِيرٍ، ط ١٢، ٢٠٠٤ م (الشَّامِلَةُ ٩٩١٤)",
          "«al-Sīra al-nabawiyya» by Abū al-Ḥasan ʿAlī al-Ḥasanī al-Nadwī (d. 1420 AH), Dār Ibn Kathīr, 12th ed., 2004 (Shamela book 9914)",
          "Ebü'l-Hasen Alî el-Hasenî en-Nedvî'nin (ö. 1420) «es-Sîretü'n-nebeviyye»si, Dâru İbn Kesîr, 12. bs., 2004 (Şâmile kitap 9914)")
AR = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")
E = {}

E["hadith-sira-sahl-al-ghanam"] = dict(
 snd=("كَلَامُ النَّبِيِّ ﷺ فِي صَحِيحِ الْبُخَارِيِّ (٢٢٦٢)", "the saying is in al-Bukhārī's Ṣaḥīḥ (2262)", "hadis Buhârî'nin Sahîh'indedir (2262)"),
 here={"nabi": ("a prophet", "peygamber"), "amal-work": ("work", "iş"), "ittajaha": ("to turn to, to set out for", "yönelmek"), "raa-graze": ("to tend, to graze (sheep)", "(koyun) gütmek, otlatmak"), "sahib": ("a companion; pl. أَصْحَاب", "arkadaş, sahâbî; ç. أَصْحَاب"),
       "ghanam": ("sheep", "koyunlar, davar"), "shamma": ("to smell, to breathe in (شَمَّ يَشَمُّ; also يَشُمُّ)", "koklamak, içine çekmek (شَمَّ يَشَمُّ; يَشُمُّ da denir)"), "jism": ("the body", "beden"), "qablu": ("before that, earlier", "daha önce"), "atafa": ("(with عَلَى) to feel compassion for", "(عَلَى ile) şefkat göstermek"), "ahl": ("the people of (a place)", "(bir yerin) halkı"),
       "sad-name": ("Saʿd — in «Banū Saʿd», the tribe of Ḥalīma, the Prophet's nurse", "Sa'd — «Benî Sa'd»da: Peygamber'in süt annesi Halîme'nin kabilesi"), "banu": ("the sons of, the tribe of", "oğulları; (bir) kabile"),
       "qirat": ("a qīrāṭ, a very small coin (pl. قَرَارِيط); some say: a place in Mecca", "kırat, çok küçük bir para (ç. قَرَارِيط); bazılarına göre Mekke'de bir yer"), "baatha": ("to send (as a prophet)", "(peygamber olarak) göndermek"), "muhammad": ("Muḥammad — the Prophet, peace and blessings be upon him", "Muhammed — Peygamberimiz, sallallâhu aleyhi ve sellem")},
 where=("ص ١٧٢ (الْفَصْلُ ١٩ فِي هَذَا التَّطْبِيقِ)", "p. 172 (ch. 19 in this app)", "s. 172 (bu uygulamada 19. bölüm)"),
 title={"ar": "يَرْعَى الْغَنَمَ", "en": "Tending the Sheep", "tr": "Koyun Güderdi"}, sub={"ar": "عَمَلُ النَّبِيِّ ﷺ قَبْلَ النُّبُوَّةِ", "en": "The work of the Prophet ﷺ before he was a prophet", "tr": "Peygamber ﷺ'in, peygamberlikten önceki işi"},
 quote=("وَكَلَامُ النَّبِيِّ ﷺ وَأَصْحَابِهِ فِيهَا مَنْقُولٌ بِلَفْظِهِ مِنْ صَحِيحِ الْبُخَارِيِّ (٢٢٦٢، ج ٣ ص ٨٨)، وَلَفْظُ الْكِتَابِ غَيْرُهُ. ", "The words of the Prophet ﷺ and of his Companions are RECEIVED, letter for letter, from al-Bukhārī 2262 (3:88); the Sīra quotes the report in another wording. ", "Peygamber ﷺ'in ve ashabının sözleri Buhârî 2262'den (3:88) LAFZIYLA alınmıştır; Sîre'de aynı hadis başka bir lafızla geçer. "),
 changed=("the long words of the book («a training of the soul», «breaking in the strays») are left out; that the shepherd is kind to the weak, breathes clean air and grows strong is said in easy words; that he was with his brothers by nursing among Banū Saʿd, and the battle of al-Fijār, with which the chapter opens, are not told.",
          "kitabın ağır ifadeleri («nefis terbiyesi», «yabanileri uysallaştırma») alınmadı; çobanın zayıfa şefkat ettiği, temiz hava aldığı ve güçlendiği kolay kelimelerle söylendi; Benî Sa'd yurdunda süt kardeşleriyle beraber olduğu ve bölümün başındaki Ficâr savaşı anlatılmadı."),
 S=[
 ("The Prophet (peace and blessings be upon him) grew up and turned to work.", "Peygamber (sallallâhu aleyhi ve sellem) büyüdü ve işe yöneldi.", [V("كَبِرَ", "kabira-grow"), N("fail", "،"), V("اتَّجَهَ", "ittajaha", NABI, pre="wa"), J("إِلَى", "الْعَمَلِ.", "amal-work", H("اتَّجَهَ", "turned"))]),
 ("He tended sheep in Mecca.", "Mekke'de koyun güttü.", [V("رَعَى", "raa-graze", NABI, pre="fa"), O("الْغَنَمَ", "ghanam"), J("فِي", "مَكَّةَ.", "makka", H("رَعَى", "tended"), pos="propn", dipt="tanith")]),
 ("He knew this work.", "Bu işi biliyordu.", [KN("كَانَ", "m", ("هُوَ", NABI), "wa"), V("يَعْرِفُ", "arafa", NABI, k="u", cl=KH_KANA), D("maful"), B("الْعَمَلَ.", "amal-work", "nasb", ("هَذَا", "this", "hâzâ"))]),
 ("He had tended sheep before that among Banū Saʿd.", "Daha önce Benî Sa'd yurdunda koyun gütmüştü.", [V("رَعَى", "raa-graze", NABI), O("الْغَنَمَ", "ghanam"), PREPT("مِنْ", "min", H("رَعَى", "tended")), QABLU(), J("فِي", "بَنِي", "banu", H("رَعَى", "tended"), sign="bn", mudaf=True, note=(" — وَحُذِفَتِ النُّونُ لِلْإِضَافَةِ", "; its nūn dropped for the iḍāfa", "; nûnu izâfet için düştü")), I("سَعْدٍ.", "sad-name", pos="propn")]),
 ("What a shepherd earns is an honourable earning.", "Çobanın kazancı şerefli bir kazançtır.", [M("كَسْبُ", "kasb", mudaf=True), I("الرَّاعِي", "rai", sign="manqy"), K("كَسْبٌ", "kasb"), A("شَرِيفٌ.", "sharif", "raf", ("كَسْبٌ", "earning", "kesbün"))]),
 ("The shepherd is kind to the weak, breathes the clean air, and his body grows strong.", "Çoban zayıfa şefkat eder, temiz havayı içine çeker, bedeni de kuvvetlenir.", [M("الرَّاعِي", "rai", pre="wa", sign="manqy"), V("يَعْطِفُ", "atafa", SHEP, k="u", cl=KHB), J("عَلَى", "الضَّعِيفِ،", "daif", H("يَعْطِفُ", "is kind")), V("يَشَمُّ", "shamma", SHEP, k="u", pre="wa", cl=U.ATF_CL), O("الْهَوَاءَ", "hawa"), A("النَّقِيَّ،", "naqiyy", "nasb", ("الْهَوَاءَ", "the air", "el-hevâe")),
   V("يَقْوَى", "qawiya", None, k="ua", pre="wa", cl=U.ATF_CL), F("جِسْمُهُ.", "jism", enc="هُ", ref=SHEP)]),
 ("Then Allah sent Muḥammad (peace and blessings be upon him) as a prophet.", "Sonra Allah, Muhammed'i (sallallâhu aleyhi ve sellem) peygamber olarak gönderdi.", [U.THUMMA(), V("بَعَثَ", "baatha"), U.ALLAH_FAIL(), O("مُحَمَّدًا", "muhammad", pos="propn"), U.SALLA(), n_("نَبِيًّا.", "nabi", "hal")]),
 ("The Prophet (peace and blessings be upon him) said:", "Peygamber (sallallâhu aleyhi ve sellem) buyurdu ki:", [Q(pre="wa"), N("fail", ":")]),
 ("«Allah sent no prophet who did not tend sheep.»", "«Allah'ın gönderdiği her peygamber koyun gütmüştür.»", [MN(), V("بَعَثَ", "baatha", cl=U.MAQUL), U.ALLAH_FAIL(), O("نَبِيًّا", "nabi"), U.ILLA(), V("رَعَى", "raa-graze", PROPHET, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ مِنْ «نَبِيًّا»", "; the clause is a ḥāl of «a prophet», in the seat of nasb", "; cümle «nebiyyen»in hâlidir, mahallen mansûb")), O("الْغَنَمَ.", "ghanam")]),
 ("His Companions said: «And you?»", "Ashabı: «Sen de mi?» dediler.", [Q(pre="fa"), F("أَصْحَابُهُ:", "sahib", enc="هُ", ref=NABI, g=["jam-taksir"]), P("أَنْتَ؟", "anta", NABI, pre="wa", note=("، وَالْخَبَرُ مَحْذُوفٌ تَقْدِيرُهُ: رَعَيْتَهَا، وَهُوَ سُؤَالٌ", "; its khabar is left unsaid: «did you too tend them?»", "; haberi mahzûftur: «sen de güttün mü?»"))]),
 ("He said: «Yes; I used to tend them for the people of Mecca for a few qīrāṭs.»", "«Evet; Mekke halkı için birkaç kırat karşılığında koyun güderdim» buyurdu.", [Q(NABI, pre="fa"), tok("نَعَمْ", "naam", "part", ["al-istifham"], "حَرْفُ جَوَابٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "«Yes»: a particle that answers.", "«Evet»: cevap harfi.", punct="،"),
   KN("كُنْتُ", "mtu", cl=U.MAQUL), V("أَرْعَاهَا", "raa-graze", NABI, k="ua", hid="أَنَا", enc="هَا", encref=SHEEP, cl=KH_KANA), J("عَلَى", "قَرَارِيطَ", "qirat", H("أَرْعَاهَا", "tend"), dipt="muntaha", g=["jam-taksir"]), JF("li", "أَهْلِ", "ahl", H("أَرْعَاهَا", "tend"), mudaf=True), I("مَكَّةَ.", "makka", pos="propn", dipt="tanith")]),
 ])

E["hadith-sira-sahl-al-hajar"] = dict(
 snd=("رَوَاهُ أَحْمَدُ (١٥٥٠٤، ج ٢٤ ص ٢٦٢) بِإِسْنَادٍ صَحَّحَهُ الْأَرْنَاؤُوطُ وَحَسَّنَهُ الْأَلْبَانِيُّ", "the event is reported by Aḥmad (15504, 24:262); al-Arnaʾūṭ calls its chain sound, al-Albānī good (ḥasan)", "olayı Ahmed rivayet eder (15504, 24:262); Arnaût senedine sahîh, Elbânî hasen der"),
 here={"nabi": ("a prophet", "peygamber"), "rajul": ("a man", "adam"), "umr": ("age, a lifetime", "yaş, ömür"), "jadid": ("new; مِنْ جَدِيدٍ: anew", "yeni; مِنْ جَدِيدٍ: yeniden"), "bina": ("the building, the walls", "bina, yapı"), "mawdi": ("a place", "yer"), "hajar": ("a stone; الْحَجَرُ الْأَسْوَدُ: the Black Stone in the wall of the Kaʿba", "taş; الْحَجَرُ الْأَسْوَدُ: Kâbe duvarındaki Hacerülesved"),
       "ikhtasama": ("to quarrel with one another", "birbiriyle çekişmek"), "istaadda": ("to get ready", "hazırlanmak"), "marra": ("to pass", "geçmek"), "qada-judge": ("to judge, to give a ruling", "hükmetmek, karar vermek"), "amin": ("the trustworthy one", "güvenilir kimse"), "radiya": ("to be content, to accept", "razı olmak"),
       "thawb": ("a cloth, a garment", "kumaş, elbise"), "nahiya": ("a side, an edge", "kenar, taraf"), "jamian": ("all together", "hep birlikte"), "wadaa": ("to put", "koymak"), "yad": ("a hand", "el"), "kana": ("to be; here once: to come about", "olmak; burada bir yerde: meydana gelmek")},
 where=("ص ١٧٤–١٧٥ (الْفَصْلُ ٢١ وَمَا بَعْدَهُ فِي هَذَا التَّطْبِيقِ)", "pp. 174–175 (ch. 21 and the next, in this app)", "s. 174–175 (bu uygulamada 21. bölüm ve devamı)"),
 title={"ar": "الْأَمِينُ وَالْحَجَرُ", "en": "The Trustworthy One and the Stone", "tr": "Emîn ve Taş"}, sub={"ar": "اخْتَصَمَتِ الْقَبَائِلُ، فَأَصْلَحَ النَّبِيُّ ﷺ بَيْنَهَا", "en": "The tribes quarrelled, and the Prophet ﷺ made peace between them", "tr": "Kabileler çekişti, Peygamber ﷺ aralarını düzeltti"},
 quote=("لَيْسَ فِيهَا لَفْظٌ مِنْ كَلَامِ النَّبِيِّ ﷺ، وَأَقْوَالُ الْقَوْمِ مُخْتَصَرَةٌ بِالْمَعْنَى. ", "It quotes no words of the Prophet ﷺ; what the people say is shortened, by its sense. ", "İçinde Peygamber ﷺ'in bir sözü aktarılmaz; kavmin sözleri mânâsıyla kısaltılmıştır. "),
 changed=("the bowl of blood in which some of them swore to fight is left out (it is Ibn Isḥāq's, not in Aḥmad's report); so are the words «let every tribe take a side of the cloth», which are Ibn Isḥāq's: here the deed is told and no saying is quoted.",
          "bazılarının savaş için yemin ettiği kan dolu çanak anlatılmadı (İbn İshâk'ın rivayetidir, Ahmed'in haberinde yoktur); «her kabile kumaşın bir ucundan tutsun» sözü de İbn İshâk'ındır: burada iş anlatıldı, söz aktarılmadı."),
 S=[
 ("The Prophet (peace and blessings be upon him) was thirty-five years old.", "Peygamber (sallallâhu aleyhi ve sellem) otuz beş yaşındaydı.", [KN("كَانَ", "m", "after"), n_("عُمْرُ", "umr", "ismk", mudaf=True), N("mi"), n_("خَمْسًا", "khams", "khk"), n_("ثَلَاثِينَ", "thalathun", "atf", "nasb", pre="wa", sign="bn", of=("خَمْسًا", "five", "hamsen")), n_("سَنَةً.", "sana", "tamyiz")]),
 ("Quraysh built the Kaʿba anew.", "Kureyş Kâbe'yi yeniden inşa etti.", [V("بَنَتْ", "bana", k="mtd", pre="wa"), F("قُرَيْشٌ", "quraysh", pos="propn"), O("الْكَعْبَةَ", "kaaba", pos="propn"), J("مِنْ", "جَدِيدٍ.", "jadid", H("بَنَتْ", "built"))]),
 ("The walls reached the place of the Black Stone.", "Yapı, Hacerülesved'in yerine kadar yükseldi.", [V("بَلَغَ", "balagha", pre="wa"), F("الْبِنَاءُ", "bina"), O("مَوْضِعَ", "mawdi", mudaf=True), I("الْحَجَرِ", "hajar"), A("الْأَسْوَدِ.", "aswad", "jarr", ("الْحَجَرِ", "the stone", "el-haceri"))]),
 ("Every tribe said: «We shall put it there.»", "Her kabile: «Onu biz koyacağız» dedi.", [Q(fem=1, pre="fa"), F("كُلُّ", "kull", mudaf=True), I("قَبِيلَةٍ:", "qabila-tribe"), P("نَحْنُ", "nahnu", TRIBE, note=U.MAQUL_N), V("نَضَعُهُ.", "wadaa", TRIBE, k="u", hid="نَحْنُ", enc="هُ", encref=STONE, cl=KHB)]),
 ("They quarrelled and got ready to fight.", "Çekiştiler ve savaşa hazırlandılar.", [V("اخْتَصَمُوا،", "ikhtasama", "-", k="mw", pre="wa"), V("اسْتَعَدُّوا", "istaadda", "-", k="mw", pre="wa"), JF("li", "الْقِتَالِ.", "qital", H("اسْتَعَدُّوا", "got ready"))]),
 ("Days went by.", "Günler geçti.", [V("مَرَّتْ", "marra", k="mt", pre="wa"), F("أَيَّامٌ.", "yawm", g=["jam-taksir"])]),
 ("Then they said: «The first man to come in shall judge between us.»", "Sonra: «Aramızda, ilk giren adam hüküm versin» dediler.", [U.THUMMA(), V("قَالُوا:", "qala", "-", k="mw", cl=U.QALA_W), V("يَقْضِي", "qada-judge", k="uy", cl=U.MAQUL), Z("بَيْنَنَا", "bayna", H("يَقْضِي", "judge"), mudaf=False, enc="نَا", ref=PPL), F("أَوَّلُ", "awwal", mudaf=True), I("رَجُلٍ", "rajul"), V("يَدْخُلُ.", "dakhala", MANR, k="u", cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ نَعْتٌ", "; the clause is an adjective in the seat of jarr", "; cümle na't olarak mahallen mecrûr"))]),
 ("And the Prophet (peace and blessings be upon him) came in.", "Derken Peygamber (sallallâhu aleyhi ve sellem) girdi.", [V("دَخَلَ", "dakhala", pre="fa"), N("fail", ".")]),
 ("When they saw him they said: «This is the trustworthy one; we are content.»", "Onu görünce: «Bu, Emîn; razıyız» dediler.", [U.LAMMA(), V("رَأَوْهُ", "raa", "-", k="mwa", enc="هُ", encref=NABI, cl=U.JARR_LAMMA), V("قَالُوا:", "qala", "-", k="mw", cl=U.JAWAB_LAMMA), D("mubt", note=U.MAQUL_N), K("الْأَمِينُ،", "amin"), V("رَضِينَا.", "radiya", "-", k="mna")]),
 ("He asked for a cloth and put the stone in it with his hand.", "Bir kumaş istedi ve taşı eliyle onun içine koydu.", [V("طَلَبَ", "talaba", NABI, pre="fa"), O("ثَوْبًا،", "thawb"), V("وَضَعَ", "wadaa", NABI, pre="wa"), O("الْحَجَرَ", "hajar"), JP("فِيهِ", "هِ", H("وَضَعَ", "put"), CLOTH), JF("bi", "يَدِهِ.", "yad", H("وَضَعَ", "put"), enc="هِ", ref=NABI)]),
 ("Every tribe took hold of a side of the cloth.", "Her kabile kumaşın bir kenarından tuttu.", [V("أَخَذَتْ", "akhadha", k="mt", pre="wa"), F("كُلُّ", "kull", mudaf=True), I("قَبِيلَةٍ", "qabila-tribe"), O("نَاحِيَةً", "nahiya"), J("مِنَ", "الثَّوْبِ.", "thawb", HA("نَاحِيَةً"))]),
 ("They lifted the cloth all together.", "Kumaşı hep birlikte kaldırdılar.", [V("رَفَعُوا", "rafaa", "-", k="mw", pre="wa"), O("الثَّوْبَ", "thawb"), n_("جَمِيعًا.", "jamian", "hal")]),
 ("Then the Prophet (peace and blessings be upon him) put the stone in its place with his hand.", "Sonra Peygamber (sallallâhu aleyhi ve sellem) taşı eliyle yerine koydu.", [U.THUMMA(), V("وَضَعَ", "wadaa"), N("fail"), O("الْحَجَرَ", "hajar"), J("فِي", "مَوْضِعِهِ", "mawdi", H("وَضَعَ", "put"), enc="هِ", ref=STONE), JF("bi", "يَدِهِ.", "yad", H("وَضَعَ", "put"), enc="هِ", ref=NABI)]),
 ("And there was no war.", "Savaş da çıkmadı.", [U.LAM_J(("wa",)), TAKUN(), F("حَرْبٌ.", "harb")]),
 ])

E["hadith-sira-sahl-hilf-al-fudul"] = dict(
 snd=("كَلَامُ النَّبِيِّ ﷺ رَوَاهُ ابْنُ إِسْحَاقَ بِسَنَدٍ صَحِيحٍ لَكِنَّهُ مُرْسَلٌ، وَلَهُ شَوَاهِدُ تُقَوِّيهِ (الْأَلْبَانِيُّ)؛ وَعِنْدَ أَحْمَدَ (١٦٥٥) نَحْوُهُ. وَأَمَّا سَبَبُ الْحِلْفِ فَلَا سَنَدَ لَهُ فِي هَذِهِ الْكُتُبِ، وَلِذَلِكَ بُدِئَ بِـ«يُرْوَى»",
      "the saying is Ibn Isḥāq's, by a sound chain that lacks its Companion (mursal) and is strengthened by witnesses (al-Albānī); Aḥmad 1655 has one close to it. What brought the pact about has no chain in these books, so the tale opens with «it is related»",
      "hadisi İbn İshâk, sahâbîsi düşmüş (mürsel) sahîh bir senedle rivayet eder, şâhidleri onu kuvvetlendirir (Elbânî); Ahmed 1655'te benzeri vardır. Antlaşmanın sebebinin bu kitaplarda senedi yoktur; onun için hikâye «rivayet edilir ki» diye başlar"),
 here={"nabi": ("a prophet", "peygamber"), "rawa": ("to relate; يُرْوَى: it is related", "rivayet etmek; يُرْوَى: rivayet edilir"), "gharib": ("a stranger, far from home", "yabancı, garip"), "mata-goods": ("goods", "mal, eşya"), "sharif": ("a noble, a leading man; pl. أَشْرَاف", "soylu, ileri gelen; ç. أَشْرَاف"), "haqq": ("what is due to him", "hak"), "awn": ("help", "yardım"),
       "nasara": ("to help", "yardım etmek"), "rajul": ("a man; pl. رِجَال", "adam; ç. رِجَال"), "ijtamaa": ("to gather", "toplanmak, bir araya gelmek"), "sanaa": ("to make, to prepare", "yapmak, hazırlamak"), "ahabba": ("to like, to wish; to love", "istemek; sevmek"), "shahida": ("to be present at", "(bir işte) bulunmak, hazır olmak"), "karim": ("noble, generous; pl. كِرَام", "soylu, cömert; ç. كِرَام"), "judan": ("Judʿān — in «ʿAbd Allāh ibn Judʿān», a generous man of Quraysh", "Cüd'ân — «Abdullah b. Cüd'ân»da: Kureyş'in cömertlerinden biri"), "abd": ("ʿAbd — in the name ʿAbd Allāh, «the servant of Allah»", "Abd — Abdullah adında, «Allah'ın kulu»"), "taahada-pact": ("to pledge one another", "birbirine söz vermek"), "mazlum": ("one who is wronged", "haksızlığa uğrayan"), "zalim": ("one who does wrong", "haksızlık eden"),
       "ahd": ("a pledge, a promise", "söz, ahit"), "bitha": ("the sending: when Muḥammad (peace and blessings be upon him) was sent as a prophet", "bi'set: Muhammed'in (sallallâhu aleyhi ve sellem) peygamber olarak gönderilmesi"), "radda": ("to give back", "geri vermek"), "naam-camels": ("camels; حُمْرُ النَّعَمِ: red camels, the dearest wealth of the Arabs", "develer; حُمْرُ النَّعَمِ: kızıl develer, Arapların en değerli malı"), "hilf-hr": ("a sworn pact", "yeminli antlaşma")},
 where=("ص ١٧٦–١٧٧ (الْفَصْلَانِ ٢٤ وَ٢٥ فِي هَذَا التَّطْبِيقِ)", "pp. 176–177 (chs. 24 and 25 in this app)", "s. 176–177 (bu uygulamada 24. ve 25. bölümler)"),
 title={"ar": "مَعَ الْمَظْلُومِ", "en": "On the Side of the Wronged", "tr": "Mazlumun Yanında"}, sub={"ar": "حِلْفُ الْفُضُولِ فِي مَكَّةَ", "en": "The pact of al-Fuḍūl in Mecca", "tr": "Mekke'de Hilfü'l-fudûl antlaşması"},
 quote=("وَكَلَامُ النَّبِيِّ ﷺ مَنْقُولٌ بِلَفْظِهِ مِنَ الْكِتَابِ نَفْسِهِ (الْفَصْلُ ٢٥). ", "The words of the Prophet ﷺ are RECEIVED, letter for letter, as the book itself quotes them (ch. 25). ", "Peygamber ﷺ'in sözü, kitabın aktardığı LAFIZLA, harfi harfinedir (25. bölüm). "),
 changed=("the buyer is not named (in the book he is al-ʿĀṣ ibn Wāʾil, and the stranger is a man of Zubayd); the end of the saying, «and if I were called to it in Islam I would answer», is left out, because the soundest report does not have it.",
          "malı satın alanın adı verilmedi (kitapta Âs b. Vâil'dir, yabancı da Zübeyd kabilesindendir); hadisin sonundaki «İslâm'da da ona çağrılsam icabet ederdim» kısmı, en sağlam rivayette bulunmadığı için alınmadı."),
 S=[
 ("It is related that a stranger came to Mecca with goods.", "Rivayet edilir ki yabancı bir adam Mekke'ye mal getirdi.", [V("يُرْوَى", "rawa", None, k="pua"), U.INNA_P("أَنَّ", "anna", cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْهَا وَمِنْ جُمْلَتِهَا نَائِبُ فَاعِلِ «يُرْوَى»", "; the maṣdar it makes with its sentence is what «is related»", "; cümlesiyle yaptığı masdar «yurvâ»nın nâib-i fâilidir")), n_("رَجُلًا", "rajul", "isminna-anna"), A("غَرِيبًا", "gharib", "nasb", ("رَجُلًا", "a man", "raculen")), V("جَاءَ", "jaa", MANR, cl=U.KH_ANNA), J("إِلَى", "مَكَّةَ", "makka", H("جَاءَ", "came"), pos="propn", dipt="tanith"), JF("bi", "مَتَاعٍ.", "mata-goods", H("جَاءَ", "came"))]),
 ("One of the nobles of Quraysh bought them from him.", "Kureyş'in ileri gelenlerinden bir adam onu kendisinden satın aldı.", [V("اشْتَرَاهُ", "ishtara", None, k="ma", pre="fa", enc="هُ", encref=GOODS), JP("مِنْهُ", "هُ", H("اشْتَرَى", "bought"), STR), F("رَجُلٌ", "rajul"), J("مِنْ", "أَشْرَافِ", "sharif", HA("رَجُلٌ"), mudaf=True, g=["jam-taksir"]), I("قُرَيْشٍ.", "quraysh", pos="propn")]),
 ("He did not give him what was his due.", "Ama ona hakkını vermedi.", [U.LAM_J(("wa",)), V("يُعْطِهِ", "aata", BUYER, k="uj-ilal", enc="هِ", encref=STR), n_("حَقَّهُ.", "haqq", "maful2", enc="هُ", ref=STR)]),
 ("The stranger asked for help, but the nobles did not help him.", "Yabancı yardım istedi, fakat ileri gelenler ona yardım etmedi.", [V("طَلَبَ", "talaba"), F("الْغَرِيبُ", "gharib"), O("الْعَوْنَ،", "awn"), U.LAM_J(("fa",)), V("يَنْصُرْهُ", "nasara", None, k="uj", enc="هُ", encref=STR), F("الْأَشْرَافُ.", "sharif", g=["jam-taksir"])]),
 ("Then noble men gathered in the house of ʿAbd Allāh ibn Judʿān.", "Bunun üzerine iyi adamlar Abdullah b. Cüd'ân'ın evinde toplandı.", [V("اجْتَمَعَ", "ijtamaa", pre="fa"), F("رِجَالٌ", "rajul", g=["jam-taksir"]), A("كِرَامٌ", "karim", "raf", ("رِجَالٌ", "men", "ricâlün"), g=["jam-taksir"]), J("فِي", "دَارِ", "dar", H("اجْتَمَعَ", "gathered"), mudaf=True), I("عَبْدِ", "abd", mudaf=True), U.ALLAH_MI(), U.BN("jarr", ("عَبْدِ اللَّهِ", "ʿAbd Allāh", "Abdullah")), I("جُدْعَانَ.", "judan", pos="propn", dipt="nun")]),
 ("He made food for them.", "O da onlara yemek hazırladı.", [V("صَنَعَ", "sanaa", IJ, pre="wa"), JP("لَهُمْ", "هُمْ", H("صَنَعَ", "made"), GOOD), O("طَعَامًا.", "taam")]),
 ("They pledged one another to stand with the wronged against the wrongdoer.", "Zalime karşı mazlumun yanında olmaya söz verdiler.", [V("تَعَاهَدُوا", "taahada-pact", "-", k="mw", pre="wa"), AN(("فِي مَحَلِّ نَصْبٍ بِنَزْعِ الْخَافِضِ (أَيْ: عَلَى أَنْ)", "in the seat of nasb, a jarr letter being left out («on this: that …»)", "cer harfinin düşmesiyle mahallen mansûbdur («şunun üzerine: …»)")), YAKUNU(), Z("مَعَ", "maa", ("بِمَحْذُوفٍ خَبَرِ «يَكُونُوا»", "an omitted predicate of «be»", "«yekûnû»nun mahzûf haberine")), I("الْمَظْلُومِ", "mazlum"), J("عَلَى", "الظَّالِمِ.", "zalim", ("بِخَبَرِ «يَكُونُوا»", "the predicate of «be»", "«yekûnû»nun haberine"))]),
 ("Then they walked to the man and took the goods from him.", "Sonra o adama yürüdüler ve malı ondan aldılar.", [U.THUMMA(), V("مَشَوْا", "masha", "-", k="mwa"), J("إِلَى", "الرَّجُلِ،", "rajul", H("مَشَوْا", "walked")), V("أَخَذُوا", "akhadha", "-", k="mw", pre="wa"), JP("مِنْهُ", "هُ", H("أَخَذُوا", "took"), BUYER), O("الْمَتَاعَ.", "mata-goods")]),
 ("They gave them back to the stranger.", "Onu yabancıya geri verdiler.", [V("رَدُّوهُ", "radda", "-", k="mw", pre="wa", enc="هُ", encref=GOODS), J("إِلَى", "الْغَرِيبِ.", "gharib", H("رَدُّوا", "gave back"))]),
 ("The Prophet (peace and blessings be upon him) was with them in that pledge.", "Peygamber (sallallâhu aleyhi ve sellem) o antlaşmada onlarla beraberdi.", [KN("كَانَ", "m", "after", "wa"), N("ismk"), Z("مَعَهُمْ", "maa", ("بِمَحْذُوفٍ خَبَرِ «كَانَ»", "an omitted predicate of كَانَ", "kâne'nin mahzûf haberine"), mudaf=False, enc="هُمْ", ref=GOOD), PREPT("فِي", "fi", ("بِخَبَرِ «كَانَ»", "the predicate of كَانَ", "kâne'nin haberine")), U.ISHARA_T("ذَلِكَ", "dhalika", "فِي مَحَلِّ جَرٍّ بِـ«فِي»", "in the seat of jarr after فِي", "«fî» ile mahallen mecrûr", built="الْفَتْحِ", g=["huruf-jarr"]), B("الْعَهْدِ.", "ahd", "jarr", ("ذَلِكَ", "that", "zâlike"))]),
 ("After he was sent as a prophet he said:", "Peygamber olduktan sonra şöyle buyurdu:", [VERB("وَقَالَ", "qala", "m", g=["hollow-verbs"], hid="هُوَ", ref=NABI, cl=U.QALA_W, pre=("wa",)), Z("بَعْدَ", "bada", H("قَالَ", "said")), I("الْبِعْثَةِ:", "bitha")]),
 ("«In the house of ʿAbd Allāh ibn Judʿān I was present at a pact; I would not take red camels in its place.»", "«Abdullah b. Cüd'ân'ın evinde bir antlaşmada bulundum; ona karşılık kızıl develerim olsun istemem.»", [FROMC(125, "s2", 0, 16, ".")]),
 ])

E["hadith-sira-sahl-al-safa"] = dict(
 snd=("الْخَبَرُ فِي صَحِيحِ الْبُخَارِيِّ (٤٩٧١، ٤٧٧٠) وَصَحِيحِ مُسْلِمٍ (٢٠٨)", "the report is in al-Bukhārī's Ṣaḥīḥ (4971, 4770) and in Muslim's (208)", "haber Buhârî'nin (4971, 4770) ve Müslim'in (208) Sahîh'lerindedir"),
 here={"nabi": ("a prophet", "peygamber"), "rajul": ("a man", "adam"), "akhfa": ("to keep hidden", "gizlemek"), "dawa": ("the call to Islam", "(İslâm'a) davet"), "sana": ("a year; pl. سَنَوَات", "yıl; ç. سَنَوَات"), "amara-command": ("to command", "emretmek"), "azhara": ("to make known openly", "açığa vurmak"), "safa-q": ("al-Ṣafā, a low hill beside the Kaʿba", "Safâ, Kâbe'nin yanındaki tepe"), "nada": ("to call out", "seslenmek"), "jabal": ("a mountain, a hill", "dağ, tepe"),
       "aduww": ("an enemy", "düşman"), "arsala": ("to send", "göndermek"), "qawm": ("the people, those present", "topluluk, oradakiler"), "khayl": ("horses; here: horsemen", "atlar; burada: atlılar"), "raa": ("to see; أَرَأَيْتُمْ: «tell me»", "görmek; أَرَأَيْتُمْ: «söyleyin bana»"), "musaddiq": ("one who believes (what is said)", "(söyleneni) doğru sayan, inanan"), "jarraba": ("to find by trial; to try", "denemede görmek; denemek"), "ijtamaa": ("to gather", "toplanmak, bir araya gelmek"), "nadhir": ("one who warns", "uyarıcı"), "bayna": ("between; بَيْنَ يَدَيْ: before, ahead of", "arasında; بَيْنَ يَدَيْ: önünde, -den önce"), "yad": ("a hand; بَيْنَ يَدَيْ: before, ahead of", "el; بَيْنَ يَدَيْ: önünde, -den önce")},
 where=("ص ١٨٤–١٨٥ (الْفُصُولُ ٤٣–٤٥ فِي هَذَا التَّطْبِيقِ)", "pp. 184–185 (chs. 43–45 in this app)", "s. 184–185 (bu uygulamada 43–45. bölümler)"),
 title={"ar": "عَلَى جَبَلِ الصَّفَا", "en": "On the Hill of al-Ṣafā", "tr": "Safâ Tepesinde"}, sub={"ar": "أَوَّلُ دَعْوَةٍ أَمَامَ النَّاسِ", "en": "The first call before all the people", "tr": "İnsanların önünde ilk davet"},
 quote=("وَكَلَامُ النَّبِيِّ ﷺ وَجَوَابُ الْقَوْمِ مَنْقُولَانِ بِلَفْظِهِمَا مِنْ صَحِيحِ الْبُخَارِيِّ (٤٩٧١، ج ٦ ص ١٧٩)، وَلَفْظُ الْكِتَابِ يَجْمَعُ الرِّوَايَاتِ. ", "The words of the Prophet ﷺ and the people's answer are RECEIVED, letter for letter, from al-Bukhārī 4971 (6:179); the Sīra's wording joins several versions. ", "Peygamber ﷺ'in sözleri ve kavmin cevabı Buhârî 4971'den (6:179) LAFZIYLA alınmıştır; Sîre'deki lafız birkaç rivayeti birleştirir. "),
 changed=("the verses that commanded it are not quoted; the rude answer of his uncle Abū Lahab is left out of this easy text: it stands in ch. 46 of the Sīra, and its answer in the Qurʾan (sura 111).",
          "bunu emreden âyetler burada aktarılmadı; amcası Ebû Leheb'in kaba cevabı bu kolay metne alınmadı: Sîre'nin 46. bölümündedir, cevabı da Kur'an'dadır (111. sûre)."),
 S=[
 ("The Prophet (peace and blessings be upon him) kept his call hidden for three years.", "Peygamber (sallallâhu aleyhi ve sellem) davetini üç yıl gizledi.", [V("أَخْفَى", "akhfa", k="ma"), N("fail"), O("دَعْوَتَهُ", "dawa", enc="هُ", ref=NABI), Z("ثَلَاثَ", "thalath", H("أَخْفَى", "kept hidden")), I("سَنَوَاتٍ.", "sana")]),
 ("Then Allah commanded him to make it known.", "Sonra Allah ona, daveti açığa vurmasını emretti.", [U.THUMMA(), V("أَمَرَهُ", "amara-command", enc="هُ", encref=NABI), U.ALLAH_FAIL(), AN(("فِي مَحَلِّ نَصْبٍ بِنَزْعِ الْخَافِضِ (أَيْ: بِأَنْ)", "in the seat of nasb, the ba being left out («commanded him to …»)", "bâ harfinin düşmesiyle mahallen mansûbdur")), V("يُظْهِرَهَا.", "azhara", NABI, k="us", enc="هَا", encref=CALL_)]),
 ("He climbed the hill of al-Ṣafā and called out: «Yā ṣabāḥāh!»", "Safâ tepesine çıktı ve: «Yâ sabâhâh!» diye seslendi.", [V("صَعِدَ", "saada-climb", NABI, pre="fa"), O("جَبَلَ", "jabal", mudaf=True), I("الصَّفَا،", "safa-q", sign="maq", pos="propn"), V("نَادَى:", "nada", NABI, k="ma", pre="wa"), FROMC(144, "s1", 14, 16, "!")]),
 ("This is the call of one who sees the enemy.", "Bu, düşmanı gören kimsenin seslenişidir.", [D("mubt", pre="wa"), n_("نِدَاءُ", "nida", "khabar", mudaf=True), tok("مَنْ", "man-mawsula", "pron", ["ism-mawsul", "idafa-definiteness"], "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.", "A relative noun «one who», built, in the seat of jarr, the second term of the iḍāfa.", "«-en kimse» ism-i mevsûl, mebnî, muzâfun ileyh olarak mahallen mecrûr."),
   V("يَرَى", "raa", MANW, k="ua", cl=(" — وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ", "; the clause completes the relative noun and has no seat", "; cümle sıladır, i'râbdan mahalli yoktur")), O("الْعَدُوَّ.", "aduww")]),
 ("The people gathered round him.", "İnsanlar onun yanında toplandı.", [V("اجْتَمَعَ", "ijtamaa", pre="fa"), F("النَّاسُ", "nas"), JP("إِلَيْهِ.", "هِ", H("اجْتَمَعَ", "gathered"), NABI)]),
 ("Whoever did not come sent a man.", "Gelmeyen de bir adam gönderdi.", [MAN_SH(), U.LAM_J(), V("يَجِئْ", "jaa", MANW, k="uj", cl=SHART), V("أَرْسَلَ", "arsala", MANW, cl=JAWAB), O("رَجُلًا.", "rajul")]),
 ("He said: «Tell me: if I told you that horsemen are coming out from the foot of this hill, would you believe me?»", "Dedi ki: «Söyleyin bana: Size şu dağın eteğinden atlılar çıkıyor diye haber versem, bana inanır mıydınız?»", [Q(NABI, pre="fa"), FROMC(144, "s7", 0, 1), IN_SH(), V("أَخْبَرْتُكُمْ", "akhbara", "-", k="mtu", enc="كُمْ", encref=PPL, cl=SHART), U.INNA_P("أَنَّ", "anna", cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْهَا وَمِنْ جُمْلَتِهَا سَدَّ مَسَدَّ الْمَفْعُولَيْنِ الثَّانِي وَالثَّالِثِ لِـ«أَخْبَرْتُ»", "; the maṣdar it makes stands for the second and third objects of «told»", "; yaptığı masdar «ahbertü»nün ikinci ve üçüncü mef'ûlünün yerini tutar")),
   n_("خَيْلًا", "khayl", "isminna-anna"), V("تَخْرُجُ", "kharaja", ("الْخَيْلِ", "the horsemen", "atlılar"), k="u", hid="هِيَ", cl=U.KH_ANNA), J("مِنْ", "سَفْحِ", "safh", H("تَخْرُجُ", "come out"), mudaf=True), U.ISHARA_T("هَذَا", "hadha", "فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "in the seat of jarr, the second term of the iḍāfa", "muzâfun ileyh olarak mahallen mecrûr", g=["idafa-definiteness"]), B("الْجَبَلِ،", "jabal", "jarr", ("هَذَا", "this", "hâzâ")), A_KUNTUM(), MUSADDIQIYYA()]),
 ("They said: «We have never found a lie in you.»", "«Senin hiç yalanını görmedik» dediler.", [V("قَالُوا:", "qala", "-", k="mw", cl=U.QALA_W), MN(), V("جَرَّبْنَا", "jarraba", "-", k="mna", cl=U.MAQUL), JP("عَلَيْكَ", "كَ", H("جَرَّبْنَا", "found"), NABI), O("كَذِبًا.", "kadhib")]),
 ("He said: «Then I am one who warns you, before a severe punishment.»", "«Öyleyse ben, şiddetli bir azap gelmeden önce size bir uyarıcıyım» buyurdu.", [Q(NABI), FROMC(145, "s6", 16, 23, ".")]),
 ("And the people were silent.", "Oradakiler sustu.", [V("سَكَتَ", "sakata", pre="fa"), F("الْقَوْمُ.", "qawm")]),
 ])

# the received words, as they must stand (the shelf's own spelling apart) — each is looked for in the source file or in the Sīra, and in the retelling
SAID = {"hadith-sira-sahl-al-ghanam": [("src", "مَا بَعَثَ اللهُ نَبِيًّا إِلَّا رَعَى الْغَنَمَ"), ("src", "فَقَالَ أَصْحَابُهُ وَأَنْتَ"), ("src", "فَقَالَ نَعَمْ كُنْتُ أَرْعَاهَا عَلَى قَرَارِيطَ لِأَهْلِ مَكَّةَ")],
        "hadith-sira-sahl-al-hajar": [],
        "hadith-sira-sahl-hilf-al-fudul": [("sira", "لَقَدْ شَهِدْتُ فِي دَارِ عَبْدِ اللهِ بْنِ جُدْعَانَ حِلْفًا مَا أُحِبُّ أَنَّ لِي بِهِ حُمْرَ النَّعَمِ")],
        "hadith-sira-sahl-al-safa": [("src", "يَا صَبَاحَاهْ"), ("src", "أَرَأَيْتُمْ إِنْ أَخْبَرْتُكُمْ أَنَّ خَيْلًا تَخْرُجُ مِنْ سَفْحِ هَذَا الْجَبَلِ أَكُنْتُمْ مُصَدِّقِيَّ"), ("src", "قَالُوا مَا جَرَّبْنَا عَلَيْكَ كَذِبًا"), ("src", "قَالَ فَإِنِّي نَذِيرٌ لَكُمْ بَيْنَ يَدَيْ عَذَابٍ شَدِيدٍ")]}
SP = lambda s: re.sub(r"\s+", " ", re.sub("[«».،:؟!؛]", " ", s)).strip().replace("اللَّهُ", "اللهُ").replace("اللَّهِ", "اللهِ").replace("هٰذَا", "هَذَا")
def words(slug): return SP(" ".join(t["surface"]["full"] for f in sorted((U.ROOT / "content/samples" / slug / "chapters").glob("*.json")) for x in json.loads(f.read_text(encoding="utf-8"))["sentences"] for t in x["tokens"]))
NOTE495 = {"ijtamaa": "اِجْتَمَعَ الْقَوْمُ يَجْتَمِعُونَ: انْضَمَّ بَعْضُهُمْ إِلَى بَعْضٍ — لَازِمٌ مِنَ الِافْتِعَالِ.", "bana": "نَاقِصٌ يَائِيٌّ: تُحْذَفُ الْيَاءُ فِي الْجَزْمِ — لَمْ يَبْنِ.",
           "saada-climb": "مِنْ بَابِ سَمِعَ: صَعِدَ عَلَى الْجَبَلِ يَصْعَدُ صُعُودًا: عَلَاهُ."}
if __name__ == "__main__":
    from qissa_core.rule_extractor.shawahid import locked_hit      # the wall of the locked ḥadīth test: asked by hash, the file is never opened
    SRC = SP(" ".join(l for l in (U.ROOT / "research/sources/hadith-sira-sahl-src.txt").read_text(encoding="utf-8").split("\n") if not l.startswith("#")))
    for slug in SAHL495:
        if len(sys.argv) > 1 and slug not in sys.argv[1:]: continue
        for q in SAID[slug]: assert not locked_hit(U.DIA_.sub("", SP(q[1])).split()), ("the wall of the locked hadith test", slug, q)
        e = E[slug]; ch = ASL495[slug] - 100                       # the reader shows the Sīra's chapters from 1 (chOrd362); the packages number them from 101
        S = U.word494([SEN(k, en, tr, flat(ts)) for k, (en, tr, ts) in enumerate(e["S"], 1)])
        for x in S:                                                                     # the verb is named as it is written without its pronoun
            for t in x["tokens"]: t["irab"]["ar"] = t["irab"]["ar"].replace("وَاشْتَرَا فِعْلٌ", "وَاشْتَرَى فِعْلٌ").replace("وَرَدُّو فِعْلٌ", "وَرَدُّوا فِعْلٌ")
        w = [U.DIA_.sub("", t["surface"]["full"]) for x in S for t in x["tokens"]]
        assert not locked_hit(w), ("the wall of the locked hadith test", slug)
        m = manifest377(slug, 2, e["title"], e["sub"], e["where"], e["changed"], book=BOOK_N, quote=e["quote"], extra=U.ADD(U.SOUND(*e["snd"]),
            (f"وَالنَّصُّ الْأَصْلِيُّ عَلَى الرَّفِّ نَفْسِهِ: «السِّيرَةُ النَّبَوِيَّةُ»، الْفَصْلُ {str(ch).translate(AR)}. ", f"The RECEIVED text stands on the same shelf: «al-Sīra al-nabawiyya», ch. {ch}. ", f"Aslı aynı raftadır: «es-Sîretü'n-nebeviyye», {ch}. bölüm. ")))
        finish377(slug, [e["title"]], [S], {}, m, e["here"])
        p = U.ROOT / "content/samples" / slug / "morphology.json"; raw = p.read_text(encoding="utf-8"); M = json.loads(raw)
        for k, n in NOTE495.items():                                                    # a paradigm comes with its note from the first story that stores it: these three spoke of that story's own words
            if k in M["verbs"]: M["verbs"][k]["note"] = n
        p.write_text(json.dumps(M, ensure_ascii=False, indent=1) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
        for src, q in SAID[slug]:
            q = SP(q); assert q in (SRC if src == "src" else words(SIRA)), ("not the source's words", slug, q); assert q in words(slug), ("the received words", slug, q)
