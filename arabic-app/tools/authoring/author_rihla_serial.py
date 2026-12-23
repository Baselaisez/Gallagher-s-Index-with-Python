"""Author the second serial, «ابْنُ بَطُّوطَةَ» — content/samples/rihla-01-al-tair … rihla-10-khayl-al-nahr: ten short travel episodes for Level 2 (v376-STO).

A RETELLING in our own simple words after the Riḥla of Ibn Baṭṭūṭa (d. 779), taken down by Ibn Juzayy (d. 757): Shamela 12009, Dār al-Sharq al-ʿArabī, two
volumes. The journey is the thread: from Ṭanja, his birthplace, to Fās, where it was told and written. The page of every episode stands in its
attribution; the book speaks as «I», we tell it as «he». Nothing of the edition's notes or headings is used.
Run: python3 tools/authoring/author_rihla_serial.py [slug …]
"""
import sys, pathlib, copy
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from retellings377_common import *
from fiqh376_common import LAYSA
from stories376_common import ROLE, IDHA_SHART, JAWAB_IDHA, NAAT_RAF, NAAT_JARR, IDHA_SH

SERIAL2 = tuple(RT["serial2"])
RB = ("«رِحْلَةُ ابْنِ بَطُّوطَةَ» (تُحْفَةُ النُّظَّارِ فِي غَرَائِبِ الْأَمْصَارِ) لِابْنِ بَطُّوطَةَ (ت ٧٧٩ هـ)، كَتَبَهَا عَنْهُ ابْنُ جُزَيٍّ (ت ٧٥٧ هـ) (الشَّامِلَةُ ١٢٠٠٩)",
      "the «Riḥla» (Tuḥfat al-nuẓẓār) of Ibn Baṭṭūṭa (d. 779 AH), taken down by Ibn Juzayy (d. 757 AH) (Shamela book 12009)",
      "İbn Battûta'nın (ö. 779) «er-Rihle» (Tuhfetü'n-nüzzâr) adlı eseri; yazıya geçiren İbn Cüzey (ö. 757) (Şâmile kitap 12009)")
AR_D = "٠١٢٣٤٥٦٧٨٩"
def ad(s): return re.sub(r"\d", lambda x: AR_D[int(x.group())], s)
def W2(vol, p, sh):
    pp = lambda s: ("pp. " if "–" in s else "p. ") + s
    return ("ج " + ad(vol) + "، ص " + ad(p) + " (صَفْحَةُ الشَّامِلَةِ " + ad(sh) + ")", "vol. " + vol + ", " + pp(p) + " (Shamela " + pp(sh) + ")", "c. " + vol + ", s. " + p + " (Şâmile s. " + sh + ")")
def BOOKS(*ws):
    q = "، ".join("«" + w + "»" for w in ws)
    return ("وَمِنْ لَفْظِ الْكِتَابِ: " + q + ". ", "THE BOOK'S OWN WORDS, kept: " + ", ".join("«" + w + "»" for w in ws) + ". ", "KİTABIN KENDİ SÖZLERİ, korundu: " + ", ".join("«" + w + "»" for w in ws) + ". ")

ROLE.setdefault("ismlaysa", ("اسْمُ لَيْسَ مُؤَخَّرٌ", "The noun of لَيْسَ, placed after its predicate", "Leyse'nin muahhar ismi", ["kana-wa-akhawatuha"], "raf"))
ROLE.setdefault("khsara", ("خَبَرُ صَارَ", "The predicate of صَارَ", "Sâre'nin haberi", ["kana-wa-akhawatuha"], "nasb"))
ROLE.setdefault("ismlakinna", ("اسْمُ لَكِنَّ", "The noun of لَكِنَّ", "Lâkinne'nin ismi", ["inna-wa-akhawatuha"], "nasb"))
ROLE.setdefault("khlakinna", ("خَبَرُ لَكِنَّ", "The predicate of لَكِنَّ", "Lâkinne'nin haberi", ["inna-wa-akhawatuha"], "raf"))
SEAT.setdefault("ismkana", ("فِي مَحَلِّ رَفْعٍ اسْمُ كَانَ", "in the seat of raf' as the noun of كَانَ", "kâne'nin ismi olarak mahallen merfû", "kana-wa-akhawatuha"))
SEAT.setdefault("jarr-min", ("فِي مَحَلِّ جَرٍّ بِـ«مِنْ»", "in the seat of jarr after مِنْ", "«min» ile mahallen mecrûr", "huruf-jarr"))
HE = ("ابْنِ بَطُّوطَةَ", "Ibn Baṭṭūṭa", "İbn Battûta")
HLY = ("بِمَحْذُوفٍ خَبَرِ «لَيْسَ» مُقَدَّمٍ", "an omitted predicate of لَيْسَ, placed first", "leyse'nin öne alınmış mahzûf haberine")
HKO = ("بِمَحْذُوفٍ خَبَرٍ لِمُبْتَدَإٍ مَحْذُوفٍ (أَنَا)", "an omitted predicate, its mubtadaʾ («I») omitted too", "mahzûf habere; mübtedâsı (ben) de mahzûftur")
LAYSA_IT = lambda word, pre=(): LAYSA("وَلَيْسَ" if pre else "لَيْسَ", after=word, pre=pre)
def BT(p="", **kw): return I("بَطُّوطَةَ" + p, "battuta", pos="propn", dipt="tanith", **kw)
def IB(case, role, p="", pre=(), **kw):
    """«Ibn Baṭṭūṭa» in its seat, two words"""
    return [n_({"raf": "ابْنُ", "nasb": "ابْنَ", "jarr": "ابْنِ"}[case], "ibn", role, case, pre=pre, mudaf=True, **kw), BT(p)]
def TOWN(full, lex, role="mi", case="jarr", **kw): return n_(full, lex, role, case, pos="propn", dipt="tanith", **kw)
def LANAFY(pre=()):
    return PART(("وَ" if pre else "") + "لَا", "la-nafiya", "لَا النَّافِيَةُ حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ.", "The لَا that negates; it governs nothing.", "Nefy «lâ»sı; amel etmez.", [], pre=pre)
def LAZ():
    """وَلَا after a negation: only firms it"""
    return PART("وَلَا", "la-nafiya", "زَائِدَةٌ لِتَوْكِيدِ النَّفْيِ.", "This لَا is extra: it only firms the negation before it.", "Bu «lâ» zâiddir, önceki nefyi te'kîd eder.", [], pre=("wa",))
SUBJ = (" — وَالْجُمْلَةُ مَعْطُوفَةٌ عَلَى جُمْلَةِ الْخَبَرِ", "; the clause is joined to the clause of the predicate", "; cümle haber cümlesine ma'tûftur")

def tidy(ts):
    """the stem named in a line keeps its own spelling: وَضَعُوهُ is «وَضَعُوا» and its hāʾ, لَكِنِّي is «لَكِنَّ» and its yāʾ"""
    for t in ts:
        t["irab"]["ar"] = t["irab"]["ar"].replace("وَوَضَعُو فِعْلٌ", "وَوَضَعُوا فِعْلٌ").replace("وَلَكِنِّ حَرْفُ", "وَلَكِنَّ حَرْفُ")
    return ts
BATTUTA = {"battuta": ("Baṭṭūṭa — in «Ibn Baṭṭūṭa», the traveller from Ṭanja (703–779 AH)", "Battûta — «İbn Battûta»: Tancalı seyyah (703–779)")}
SALLAMA = {"sallama": ("to greet (سَلَّمَ عَلَيْهِ: he greeted him)", "selâm vermek (سَلَّمَ عَلَيْهِ: ona selâm verdi)")}
EP = {}
# ---------------------------------------------------------------------------------------------------------------- 1
BIRD = ("الطَّائِرِ", "the bird", "kuş")
EP["rihla-01-al-tair"] = dict(
 title={"ar": "ابْنُ بَطُّوطَةَ (١): الطَّائِرُ", "en": "Ibn Baṭṭūṭa 1: The Bird", "tr": "İbn Battûta 1: Kuş"},
 sub={"ar": "تَرَكَ بَيْتَهُ كَالطَّائِرِ", "en": "He left his house as a bird leaves its nest", "tr": "Yuvasını bırakan kuş gibi evini bıraktı"},
 where=W2("1", "7", "5"), pic=(6, "a small bird flying up from its nest on a branch"),
 changed=("he tells it himself in the book, here it is told of him; the date, his age (22) and the prince of the day are left out; his wish is said aloud; the likeness of the birds that leave their nests is the book's.",
          "kitapta kendisi anlatır, burada onun hakkında anlatılıyor; tarih, yaşı (22) ve devrin hükümdarı bırakıldı; niyeti sözle söyletildi; yuvasını bırakan kuşlar benzetmesi kitabındır."),
 new={"ushsh-nest": NN("عُشّ", "ع ش ش", "a nest", "yuva (kuş yuvası)", level=2, plural="أَعْشَاش"), "khamis-day": NN("الْخَمِيس", "خ م س", "Thursday (يَوْمُ الْخَمِيسِ)", "perşembe (يَوْمُ الْخَمِيسِ)", level=2)},
 S=[
 ("This is Ibn Baṭṭūṭa; he is a young man from the city of Ṭanja.", "Bu, İbn Battûta'dır; Tanca şehrinden bir gençtir.",
  [D("mubt"), IB("raf", "khabar", "،"), P("هُوَ", "huwa", HE, pre="wa"), K("شَابٌّ", "shabb"), J("مِنْ", "مَدِينَةِ", "madina", HA("شَابٌّ"), mudaf=True), TOWN("طَنْجَةَ.", "tanja")]),
 ("In his house are his father and his mother.", "Evinde babası ve annesi var.",
  [J("فِي", "بَيْتِهِ", "bayt", HKM, enc="هِ", ref=HE), ML("أَبُوهُ", "ab", sign="5", enc="هُ", ref=HE), T("أُمُّهُ.", "umm", "raf", ("أَبُوهُ", "his father", "babası"), enc="هُ", ref=HE)]),
 ("Ibn Baṭṭūṭa said: I want the pilgrimage!", "İbn Battûta dedi ki: Haccı istiyorum!",
  [Q(), IB("raf", "fail", ":"), V("أُرِيدُ", "arada", HE, k="u", hid="أَنَا", cl=MAQUL), O("الْحَجَّ!", "hajj")]),
 ("Mecca is far, and there is no companion with him.", "Mekke uzaktır; yanında bir yoldaş da yok.",
  [TOWN("مَكَّةُ", "makka", "mubt", "raf"), K("بَعِيدَةٌ،", "baid"), LAYSA_IT("صَاحِبٌ", pre=("wa",)), Z("مَعَهُ", "maa", HLY, enc="هُ", ref=HE), n_("صَاحِبٌ.", "sahib", "ismlaysa", "raf")]),
 ("His father was sad, his mother was sad, and their son was sad.", "Babası üzüldü, annesi üzüldü, oğulları da üzüldü.",
  [V("حَزِنَ", "hazina"), F("أَبُوهُ،", "ab", sign="5", enc="هُ", ref=HE), V("حَزِنَتْ", "hazina", pre="wa"), F("أُمُّهُ،", "umm", enc="هُ", ref=HE), V("حَزِنَ", "hazina", pre="wa"), F("ابْنُهُمَا.", "ibn", enc="هُمَا", ref=("الْأَبِ وَالْأُمِّ", "the father and the mother", "baba ve anne"))]),
 ("The bird has a nest; and the bird leaves the nest and flies.", "Kuşun bir yuvası vardır; ama kuş yuvayı bırakır ve uçar.",
  [JF("li", "الطَّائِرِ", "tair", HKM), ML("عُشٌّ،", "ushsh-nest"), M("الطَّائِرُ", "tair", pre="wa"), V("يَتْرُكُ", "taraka", BIRD, k="u", cl=KH_MUB_CL), O("الْعُشَّ", "ushsh-nest"), V("يَطِيرُ.", "tara", BIRD, k="u", pre="wa", cl=SUBJ)]),
 ("Ibn Baṭṭūṭa left his house like the bird.", "İbn Battûta kuş gibi evini bıraktı.",
  [V("تَرَكَ", "taraka"), IB("raf", "fail"), O("بَيْتَهُ", "bayt", enc="هُ", ref=HE), JF("ka", "الطَّائِرِ.", "tair", H("تَرَكَ", "left"))]),
 ("He set out on Thursday, alone.", "Perşembe günü tek başına yola çıktı.",
  [V("سَافَرَ", "safara", HE), Z("يَوْمَ", "yawm", H("سَافَرَ", "set out")), I("الْخَمِيسِ", "khamis-day"), WAHDAHU(".")]),
 ("The road is long, but his heart is strong.", "Yol uzundur, fakat kalbi güçlüdür.",
  [M("الطَّرِيقُ", "tariq"), K("طَوِيلٌ،", "tawil-long"), LAN(), n_("قَلْبَهُ", "qalb", "ismlakinna", "nasb", enc="هُ", ref=HE), n_("قَوِيٌّ.", "qawi", "khlakinna", "raf")]),
 ("This is the story of his journey!", "Bu, onun yolculuğunun hikâyesidir!",
  [D("mubt", fem=True), K("قِصَّةُ", "qissa", mudaf=True), I("سَفَرِهِ!", "safar", enc="هِ", ref=HE)]),
 ])
# ---------------------------------------------------------------------------------------------------------------- 2
PIL = ("الْحَاجِّ", "the pilgrim", "hacı")
EP["rihla-02-al-salam"] = dict(
 title={"ar": "ابْنُ بَطُّوطَةَ (٢): السَّلَامُ", "en": "Ibn Baṭṭūṭa 2: The Greeting", "tr": "İbn Battûta 2: Selâm"},
 sub={"ar": "مَا سَلَّمَ عَلَيْهِ أَحَدٌ!", "en": "Nobody greeted him", "tr": "Kimse ona selâm vermedi"},
 where=W2("1", "9", "7"), pic=(2, "the gate of a white city by the sea, open, in evening light"),
 changed=("the names of those the people came out to meet, his fever on the road and the school he lodged in are left out; the pilgrim's words are ours — the book says only that he greeted him and kept him company with his talk until he entered the city.",
          "halkın karşılamaya çıktığı kişilerin adları, yoldaki humması ve kaldığı medrese bırakıldı; hacının sözleri bizimdir — kitap yalnız ona selâm verdiğini ve şehre girinceye kadar sohbetiyle gönlünü aldığını söyler."),
 new={"tunis": NP("تُونِس", "Tunis — a city by the sea, on the road from Ṭanja to Egypt", "Tunus — Tanca'dan Mısır'a giden yolda, deniz kenarında bir şehir", level=2)},
 here=dict(SALLAMA),
 S=[
 ("Ibn Baṭṭūṭa arrived with some travellers at the city of Tunis.", "İbn Battûta bir yolcu topluluğuyla Tunus şehrine ulaştı.",
  [V("وَصَلَ", "wasala"), IB("raf", "fail"), Z("مَعَ", "maa", H("وَصَلَ", "arrived")), I("قَوْمٍ", "qawm"), J("إِلَى", "مَدِينَةِ", "madina", H("وَصَلَ", "arrived"), mudaf=True), TOWN("تُونِسَ.", "tunis")]),
 ("The people came out of the city to the travellers.", "Halk şehirden yolcuların yanına çıktı.",
  [V("خَرَجَ", "kharaja"), F("النَّاسُ", "nas"), J("مِنَ", "الْمَدِينَةِ", "madina", H("خَرَجَ", "came out")), J("إِلَى", "الْقَوْمِ.", "qawm", H("خَرَجَ", "came out"))]),
 ("The people greeted the travellers, and the travellers were glad.", "Halk yolculara selâm verdi, yolcular da sevindi.",
  [V("سَلَّمَ", "sallama"), F("النَّاسُ", "nas"), J("عَلَى", "الْقَوْمِ،", "qawm", H("سَلَّمَ", "greeted")), V("فَرِحَ", "fariha", pre="fa"), F("الْقَوْمُ.", "qawm")]),
 ("But nobody greeted Ibn Baṭṭūṭa!", "Fakat İbn Battûta'ya kimse selâm vermedi!",
  [LAN(), IB("nasb", "ismlakinna"), MN(), V("سَلَّمَ", "sallama", cl=KH_LAN), JP("عَلَيْهِ", "هِ", H("سَلَّمَ", "greeted"), HE), F("أَحَدٌ!", "ahad")]),
 ("He was sad and he wept: he is alone in a far city!", "Üzüldü ve ağladı: Uzak bir şehirde yalnızdı!",
  [V("حَزِنَ", "hazina", HE), V("بَكَى:", "baka", HE, k="ma", pre="wa"), P("هُوَ", "huwa", HE), WAHDAHU(), J("فِي", "مَدِينَةٍ", "madina", HK), A("بَعِيدَةٍ!", "baid", "jarr", ("مَدِينَةٍ", "a city", "şehir"))]),
 ("A pilgrim saw his tears, and he came to him.", "Bir hacı onun gözyaşını gördü ve yanına geldi.",
  [V("رَأَى", "raa"), F("حَاجٌّ", "hajj-pilgrim"), O("دَمْعَهُ،", "dam-tear", enc="هُ", ref=HE), V("جَاءَ", "jaa", PIL, pre="fa"), JP("إِلَيْهِ.", "هِ", H("جَاءَ", "came"), HE)]),
 ("The pilgrim said: Peace be upon you!", "Hacı dedi ki: Selâm sana!",
  [Q(), F("الْحَاجُّ:", "hajj-pilgrim"), M("السَّلَامُ", "salam", note=MAQUL_N), JP("عَلَيْكَ!", "كَ", HK, HE)]),
 ("He walked with him and talked with him on the road.", "Onunla yürüdü ve yolda onunla konuştu.",
  [V("مَشَى", "masha", PIL, k="ma"), Z("مَعَهُ،", "maa", H("مَشَى", "walked"), enc="هُ", ref=HE), V("تَكَلَّمَ", "takallama", PIL, pre="wa"), Z("مَعَهُ", "maa", H("تَكَلَّمَ", "talked"), enc="هُ", ref=HE), J("فِي", "الطَّرِيقِ.", "tariq", H("تَكَلَّمَ", "talked"))]),
 ("So Ibn Baṭṭūṭa entered the city with a companion!", "Böylece İbn Battûta şehre bir yoldaşla girdi!",
  [V("دَخَلَ", "dakhala", pre="fa"), IB("raf", "fail"), O("الْمَدِينَةَ", "madina"), Z("مَعَ", "maa", H("دَخَلَ", "entered")), I("صَاحِبٍ!", "sahib")]),
 ])
# ---------------------------------------------------------------------------------------------------------------- 3
CITY = ("الْمَدِينَةِ", "the city", "şehir")
EP["rihla-03-al-ghanam"] = dict(
 title={"ar": "ابْنُ بَطُّوطَةَ (٣): الْغَنَمُ", "en": "Ibn Baṭṭūṭa 3: The Sheep", "tr": "İbn Battûta 3: Koyunlar"},
 sub={"ar": "أَيْنَ كِلَابُ الْمَدِينَةِ؟", "en": "In one city the sheep walk about like dogs", "tr": "Bir şehirde koyunlar köpekler gibi dolaşır"},
 where=W2("1", "22", "21"), pic=(5, "three sheep walking alone in a lane between palm and banana trees"),
 changed=("the scholars who differ on the city's name, its governor's seal and its buffaloes are left out; the comparison with other cities only explains the saying; the book's saying has a first half too: «its wall is sweets».",
          "şehrin adı üzerinde ihtilâf eden âlimler, vâlisinin mührü ve mandaları bırakıldı; öteki şehirlerle karşılaştırma yalnız sözü açıklamak içindir; kitaptaki sözün bir ilk yarısı da vardır: «sûru tatlıdır»."),
 quote=BOOKS("كِلَابُهَا غَنَمٌ"),
 new={"dimyat": NP("دِمْيَاط", "Damietta — a city of Egypt where the Nile meets the sea", "Dimyat — Mısır'da, Nil'in denize kavuştuğu yerde bir şehir", level=2), "mawz": NN("مَوْز", "م و ز", "bananas (one: مَوْزَةٌ)", "muz (tanesi: مَوْزَةٌ)", level=2)},
 here={"misr": ("Miṣr — Egypt; here its great city (the old Cairo)", "Mısır; burada büyük şehri (eski Kahire)")},
 S=[
 ("Ibn Baṭṭūṭa arrived at the city of Dimyāṭ, and it is on the Nile.", "İbn Battûta Dimyat şehrine ulaştı; şehir Nil kıyısındadır.",
  [V("وَصَلَ", "wasala"), IB("raf", "fail"), J("إِلَى", "مَدِينَةِ", "madina", H("وَصَلَ", "arrived"), mudaf=True), TOWN("دِمْيَاطَ،", "dimyat"), P("هِيَ", "hiya", CITY, pre="wa"), J("عَلَى", "النِّيلِ.", "nil", HK, pos="propn")]),
 ("In the city are many banana trees.", "Şehirde çok muz ağacı var.",
  [J("فِي", "الْمَدِينَةِ", "madina", HKM), ML("شَجَرُ", "shajar", mudaf=True), I("مَوْزٍ", "mawz"), A("كَثِيرٌ.", "kathir", "raf", ("شَجَرُ", "trees", "ağaç"))]),
 ("The people carry the bananas in the ships to Miṣr.", "Halk muzu gemilerle Mısır'a taşır.",
  [V("يَحْمِلُ", "hamala", k="u"), F("النَّاسُ", "nas"), O("الْمَوْزَ", "mawz"), J("فِي", "السُّفُنِ", "safina", H("يَحْمِلُ", "carry")), PREPT("إِلَى", "ila", H("يَحْمِلُ", "carry")), n_("مِصْرَ.", "misr", "majr", "jarr", by="إِلَى", pos="propn", dipt="tanith")]),
 ("And in the city are birds of the sea, and they are fat.", "Şehirde deniz kuşları da var; onlar semizdir.",
  [J("فِي", "الْمَدِينَةِ", "madina", HKM, pre="wa"), ML("طَيْرُ", "tayr", mudaf=True), I("الْبَحْرِ،", "bahr"), P("هُوَ", "huwa", ("الطَّيْرِ", "the birds", "kuşlar"), pre="wa"), K("سَمِينٌ.", "samin")]),
 ("And the sheep walk on the road in the night and in the day.", "Koyunlar ise gece gündüz yolda yürür.",
  [M("الْغَنَمُ", "ghanam", pre="wa"), V("تَمْشِي", "masha", ("الْغَنَمِ", "the sheep", "koyunlar"), k="uy", hid="هِيَ", cl=KH_MUB_CL), J("فِي", "الطَّرِيقِ", "tariq", H("تَمْشِي", "walk")), J("فِي", "اللَّيْلِ", "layl", H("تَمْشِي", "walk")), T("النَّهَارِ.", "nahar", "jarr", ("اللَّيْلِ", "the night", "gece"))]),
 ("There is no shepherd with them!", "Yanlarında çoban yok!",
  [LAYSA_IT("رَاعٍ"), Z("مَعَهَا", "maa", HLY, enc="هَا", ref=("الْغَنَمِ", "the sheep", "koyunlar")), n_("رَاعٍ!", "rai", "ismlaysa", "raf", sign="manq")]),
 ("In another city the dog walks alone, and in Dimyāṭ the sheep walk!", "Başka bir şehirde köpek tek başına yürür; Dimyat'ta ise koyunlar yürür!",
  [J("فِي", "مَدِينَةٍ", "madina", H("يَمْشِي", "walks")), A("أُخْرَى", "ukhra", "jarr", ("مَدِينَةٍ", "a city", "şehir"), sign="maq"), V("يَمْشِي", "masha", k="uy"), F("الْكَلْبُ", "kalb"), WAHDAHU("،"), J("فِي", "دِمْيَاطَ", "dimyat", H("يَمْشِي", "walks"), pre="wa", pos="propn", dipt="tanith"), V("تَمْشِي", "masha", k="uy"), F("الْغَنَمُ!", "ghanam")]),
 ("So the people laugh and say: «Its dogs are sheep!»", "Bunun için halk güler ve der ki: «Köpekleri koyundur!»",
  [V("يَضْحَكُ", "dahika", k="u", pre="fa"), F("النَّاسُ", "nas"), V("يَقُولُونَ:", "qala", "-", k="u5", pre="wa", cl=QALA_W), M("كِلَابُهَا", "kalb", enc="هَا", ref=CITY, note=MAQUL_N), K("غَنَمٌ!", "ghanam")]),
 ])
# ---------------------------------------------------------------------------------------------------------------- 4
BOY = ("الْوَلَدِ", "the boy", "çocuk"); MANW = ("صَاحِبِ الْوَقْفِ", "the man of the endowment", "vakfın görevlisi")
EP["rihla-04-al-sahn"] = dict(
 title={"ar": "ابْنُ بَطُّوطَةَ (٤): الصَّحْنُ", "en": "Ibn Baṭṭūṭa 4: The Dish", "tr": "İbn Battûta 4: Tabak"},
 sub={"ar": "سَقَطَ الصَّحْنُ وَانْكَسَرَ!", "en": "A dish breaks in a street of Damascus", "tr": "Şam'da bir sokakta bir tabak kırılır"},
 where=W2("1", "79", "82"), pic=(3, "a blue and white dish in pieces on the stones of a lane"),
 changed=("the book calls the boy «a small mamlūk» (a young slave), we say «a boy» and «his master»; that he feared his master is what the book gives as the endowment's reason; the new dish he buys is ours — the book says he was given the price of a dish like it. The last line is the book's «فَكَانَ هَذَا الْوَقْفُ جَبْرًا لِلْقُلُوبِ», made shorter.",
          "kitap çocuğa «küçük bir memlûk» der, biz «çocuk» ve «efendisi» dedik; efendisinden korkması, kitabın vakfın sebebi olarak söylediği şeydir; yeni tabağı satın alması bizimdir — kitap ona benzeri bir tabağın parasının verildiğini söyler. Son satır kitabın «فَكَانَ هَذَا الْوَقْفُ جَبْرًا لِلْقُلُوبِ» sözüdür, kısaltıldı."),
 new={"sahn-dish": NN("صَحْن", "ص ح ن", "a dish, a plate", "tabak", level=2, plural="صُحُون"), "sin-china": NP("الصِّين", "China", "Çin", level=2)},
 here={"jabr": ("mending, setting what is broken (جَبْرُ الْقُلُوبِ: mending hearts)", "kırığı sarmak, onarmak (جَبْرُ الْقُلُوبِ: gönül almak)"), "waqf": ("a waqf — money given for good for ever, here to pay for broken dishes", "vakıf — hayır için ebediyen ayrılan mal; burada kırılan kaplar için")},
 S=[
 ("Ibn Baṭṭūṭa arrived at the city of Damascus.", "İbn Battûta Şam şehrine ulaştı.",
  [V("وَصَلَ", "wasala"), IB("raf", "fail"), J("إِلَى", "مَدِينَةِ", "madina", H("وَصَلَ", "arrived"), mudaf=True), TOWN("دِمَشْقَ.", "dimashq")]),
 ("On the road he saw a small boy, and in his hand a dish from China.", "Yolda küçük bir çocuk gördü; elinde Çin'den bir tabak vardı.",
  [V("رَأَى", "raa", HE), J("فِي", "الطَّرِيقِ", "tariq", H("رَأَى", "saw")), O("وَلَدًا", "walad"), A("صَغِيرًا،", "saghir", "nasb", ("وَلَدًا", "a boy", "çocuk")), J("فِي", "يَدِهِ", "yad", HKM, pre="wa-hal", enc="هِ", ref=BOY), ML("صَحْنٌ", "sahn-dish"), J("مِنَ", "الصِّينِ.", "sin-china", HA("صَحْنٌ"), pos="propn")]),
 ("The dish fell from his hand and broke!", "Tabak elinden düştü ve kırıldı!",
  [V("سَقَطَ", "saqata"), F("الصَّحْنُ", "sahn-dish"), J("مِنْ", "يَدِهِ", "yad", H("سَقَطَ", "fell"), enc="هِ", ref=BOY), V("انْكَسَرَ!", "inkasara", ("الصَّحْنِ", "the dish", "tabak"), pre="wa")]),
 ("The boy was afraid of his master.", "Çocuk efendisinden korktu.",
  [V("خَافَ", "khafa"), F("الْوَلَدُ", "walad"), J("مِنْ", "سَيِّدِهِ.", "sayyid", H("خَافَ", "was afraid"), enc="هِ", ref=BOY)]),
 ("The people came, and a man said: Gather the pieces of the dish and carry them!", "İnsanlar geldi; bir adam dedi ki: Tabağın parçalarını topla ve taşı!",
  [V("جَاءَ", "jaa"), F("النَّاسُ،", "nas"), Q(pre="wa"), F("رَجُلٌ:", "rajul"), V("اجْمَعْ", "jamaa-gather", "-", k="amr", cl=MAQUL), O("قِطَعَ", "qita", mudaf=True), I("الصَّحْنِ", "sahn-dish"), V("احْمِلْهَا!", "hamala", "-", k="amr", pre="wa", enc="هَا", encref=("الْقِطَعِ", "the pieces", "parçalar"))]),
 ("The man went with him to the man of the waqf.", "Adam onunla birlikte vakfın görevlisine gitti.",
  [V("ذَهَبَ", "dhahaba", pre="wa"), F("الرَّجُلُ", "rajul"), Z("مَعَهُ", "maa", H("ذَهَبَ", "went"), enc="هُ", ref=BOY), J("إِلَى", "صَاحِبِ", "sahib", H("ذَهَبَ", "went"), mudaf=True), I("الْوَقْفِ.", "waqf")]),
 ("He looked at the pieces, and gave the boy the price of the dish.", "O, parçalara baktı ve çocuğa tabağın parasını verdi.",
  [V("نَظَرَ", "nazara", MANW), J("إِلَى", "الْقِطَعِ،", "qita", H("نَظَرَ", "looked")), V("أَعْطَى", "aata", MANW, k="ma", pre="wa"), O("الْوَلَدَ", "walad"), n_("ثَمَنَ", "thaman", "maful2", "nasb", mudaf=True), I("الصَّحْنِ.", "sahn-dish")]),
 ("So the boy bought a new dish, and he was glad.", "Çocuk da yeni bir tabak satın aldı ve sevindi.",
  [V("اشْتَرَى", "ishtara", k="ma", pre="fa"), F("الْوَلَدُ", "walad"), O("صَحْنًا", "sahn-dish"), A("جَدِيدًا", "jadid", "nasb", ("صَحْنًا", "a dish", "tabak")), V("فَرِحَ.", "fariha", BOY, pre="wa")]),
 ("Ibn Baṭṭūṭa said: This waqf is a mending of hearts!", "İbn Battûta dedi ki: Bu vakıf gönülleri onarmaktır!",
  [Q(), IB("raf", "fail", ":"), D("mubt", note=MAQUL_N), B("الْوَقْفُ", "waqf", "raf", ("هَذَا", "this", "bu")), K("جَبْرٌ", "jabr"), JF("li", "الْقُلُوبِ!", "qalb", ("بِـ«جَبْرٌ»", "«جَبْرٌ»", "«جَبْرٌ» masdarına"))]),
 ])
# ---------------------------------------------------------------------------------------------------------------- 5
SHK = ("الشَّيْخِ", "the shaykh", "şeyh"); POOR = ("الرَّجُلِ", "the man", "adam"); COMP = ("الْأَصْحَابِ", "the companions", "yoldaşlar")
EP["rihla-05-al-dayf"] = dict(
 title={"ar": "ابْنُ بَطُّوطَةَ (٥): الضَّيْفُ", "en": "Ibn Baṭṭūṭa 5: The Guest", "tr": "İbn Battûta 5: Misafir"},
 sub={"ar": "ثَوْبُهُ قَدِيمٌ، وَبَيْتُهُ كَبِيرٌ", "en": "A man in an old robe invites him", "tr": "Eski elbiseli bir adam onu davet eder"},
 where=W2("1", "219–220", "241–242"), pic=(9, "a great room at night, many oil lamps, rugs and bowls of fruit"),
 changed=("the shaykh's name, the young men's dress and their song are left out; the man is an «akhī», a master of the leather workers, chosen by his companions; «about two hundred» is made «two hundred».",
          "şeyhin adı, gençlerin kıyafeti ve ezgileri bırakıldı; adam, arkadaşlarının seçtiği bir «ahî», deri ustalarının başıdır; «iki yüz kadar» sözü «iki yüz» yapıldı."),
 new={"turkiyya-lang": NN("التُّرْكِيَّة", "ت ر ك", "Turkish, the language of the Turks", "Türkçe", level=2)},
 here={"rum": ("al-Rūm; بِلَادُ الرُّومِ: Anatolia", "Rûm; بِلَادُ الرُّومِ: Anadolu"), "qadim": ("old", "eski"), "daa": ("to call, to invite (دَعَاهُ إِلَى بَيْتِهِ)", "çağırmak, davet etmek (دَعَاهُ إِلَى بَيْتِهِ)")},
 S=[
 ("Ibn Baṭṭūṭa travelled to the land of Rūm.", "İbn Battûta Rûm diyarına (Anadolu'ya) gitti.",
  [V("سَافَرَ", "safara"), IB("raf", "fail"), J("إِلَى", "بِلَادِ", "bilad", H("سَافَرَ", "travelled"), mudaf=True), I("الرُّومِ.", "rum", pos="propn")]),
 ("With him was a shaykh, and a man came to them; his robe was old.", "Yanında bir şeyh vardı; yanlarına elbisesi eski bir adam geldi.",
  [Z("مَعَهُ", "maa", HKM, enc="هُ", ref=HE), ML("شَيْخٌ،", "shaykh"), V("جَاءَ", "jaa", pre="fa"), F("رَجُلٌ", "rajul"), M("ثَوْبُهُ", "thawb", enc="هُ", ref=POOR, note=NAAT_RAF), K("قَدِيمٌ.", "qadim")]),
 ("The man talked in Turkish, and Ibn Baṭṭūṭa did not understand.", "Adam Türkçe konuştu, İbn Battûta anlamadı.",
  [V("تَكَلَّمَ", "takallama"), F("الرَّجُلُ", "rajul"), JF("bi", "التُّرْكِيَّةِ،", "turkiyya-lang", H("تَكَلَّمَ", "talked")), MN(pre="wa"), V("فَهِمَ", "fahima"), IB("raf", "fail", ".")]),
 ("The shaykh said: He invites you to his house; you are his guest!", "Şeyh dedi ki: Seni evine davet ediyor; sen onun misafirisin!",
  [Q(), F("الشَّيْخُ:", "shaykh"), P("هُوَ", "huwa", POOR, note=MAQUL_N), V("يَدْعُوكَ", "daa", POOR, k="uw", enc="كَ", encref=HE, cl=KH_MUB_CL), J("إِلَى", "بَيْتِهِ،", "bayt", H("يَدْعُو", "invites"), enc="هِ", ref=POOR), P("أَنْتَ", "anta", HE), K("ضَيْفُهُ!", "dayf", enc="هُ", ref=POOR)]),
 ("Ibn Baṭṭūṭa said: But he is a poor man!", "İbn Battûta dedi ki: Fakat o fakir bir adam!",
  [Q(), IB("raf", "fail", ":"), LAN_ENC("لَكِنَّهُ", "هُ", POOR, pre=()), n_("رَجُلٌ", "rajul", "khlakinna", "raf"), A("فَقِيرٌ!", "faqir", "raf", ("رَجُلٌ", "a man", "adam"))]),
 ("The shaykh laughed and said: He has two hundred companions!", "Şeyh güldü ve dedi ki: Onun iki yüz yoldaşı var!",
  [V("ضَحِكَ", "dahika"), F("الشَّيْخُ", "shaykh"), Q(SHK, pre="wa"), JP("لَهُ", "هُ", HKM, POOR), ML("مِائَتَا", "mia", sign="du", mudaf=True), I("صَاحِبٍ!", "sahib")]),
 ("They work in the day, and feed the guest in the night.", "Gündüz çalışırlar, gece misafiri yedirirler.",
  [V("يَعْمَلُونَ", "amila", "-", k="u5"), J("فِي", "النَّهَارِ،", "nahar", H("يَعْمَلُونَ", "work")), V("يُطْعِمُونَ", "atama", "-", k="u5", pre="wa"), O("الضَّيْفَ", "dayf"), J("فِي", "اللَّيْلِ.", "layl", H("يُطْعِمُونَ", "feed"))]),
 ("In the night the man came back, and Ibn Baṭṭūṭa went with him.", "Gece olunca adam geri geldi; İbn Battûta onunla gitti.",
  [J("فِي", "اللَّيْلِ", "layl", H("رَجَعَ", "came back"), pre="wa"), V("رَجَعَ", "rajaa"), F("الرَّجُلُ،", "rajul"), V("ذَهَبَ", "dhahaba", pre="fa"), IB("raf", "fail"), Z("مَعَهُ.", "maa", H("ذَهَبَ", "went"), enc="هُ", ref=POOR)]),
 ("He saw a big house, and in it light and much food.", "Büyük bir ev gördü; içinde ışık ve çok yemek vardı.",
  [V("رَأَى", "raa", HE), O("بَيْتًا", "bayt"), A("كَبِيرًا،", "kabir", "nasb", ("بَيْتًا", "a house", "ev")), JP("فِيهِ", "هِ", HKM, ("الْبَيْتِ", "the house", "ev"), pre="wa-hal"), ML("نُورٌ", "nur"), T("طَعَامٌ", "taam", "raf", ("نُورٌ", "light", "ışık")), A("كَثِيرٌ.", "kathir", "raf", ("طَعَامٌ", "food", "yemek"))]),
 ("And he marvelled at their generosity!", "Ve onların cömertliğine hayret etti!",
  [V("عَجِبَ", "ajiba", HE, pre="fa"), J("مِنْ", "كَرَمِهِمْ!", "karam", H("عَجِبَ", "marvelled"), enc="هِمْ", ref=COMP)]),
 ])
# ---------------------------------------------------------------------------------------------------------------- 6
DOG = ("الْكَلْبِ", "the dog", "köpek"); LAND = ("الْأَرْضِ", "the land", "toprak"); CART = ("الْعَرَبَةِ", "the sledge", "kızak"); ROAD = ("الطَّرِيقِ", "the road", "yol")
EP["rihla-06-al-dalil"] = dict(
 title={"ar": "ابْنُ بَطُّوطَةَ (٦): الدَّلِيلُ", "en": "Ibn Baṭṭūṭa 6: The Guide", "tr": "İbn Battûta 6: Kılavuz"},
 sub={"ar": "الْكَلْبُ يَعْرِفُ الطَّرِيقَ", "en": "The guide in the Land of Darkness is a dog", "tr": "Karanlıklar Ülkesi'nin kılavuzu bir köpektir"},
 where=W2("1", "262", "298"), pic=(4, "big dogs drawing a sledge over ice, one dog in front"),
 changed=("the book tells this as he heard it, and so do we; the forty days of the road, the dog's price and the silent trade in furs are left out; he gave the journey up because it costs much and brings little.",
          "kitap bunu işittiği gibi anlatır, biz de öyle; kırk günlük yol, köpeğin fiyatı ve sessiz kürk ticareti bırakıldı; masrafı çok, faydası az olduğu için bu yolculuktan vazgeçmiştir."),
 quote=BOOKS("أَرْضُ الظُّلْمَةِ"),
 new={"araba-cart": NN("عَرَبَة", "ع ر ب", "a cart; on the ice, a sledge", "araba; buz üstünde kızak", level=2, plural="عَرَبَات"), "jalid-ice": NN("جَلِيد", "ج ل د", "ice", "buz", level=2)},
 here={"dalil-proof": ("a guide on the road (elsewhere: a proof)", "yolda kılavuz (başka yerde: delil)")},
 S=[
 ("Ibn Baṭṭūṭa heard of a far land; its name is «the Land of Darkness».", "İbn Battûta uzak bir ülke işitti; adı «Karanlıklar Ülkesi»dir.",
  [V("سَمِعَ", "samia"), IB("raf", "fail"), JF("bi", "أَرْضٍ", "ard", H("سَمِعَ", "heard")), A("بَعِيدَةٍ،", "baid", "jarr", ("أَرْضٍ", "a land", "ülke")), M("اسْمُهَا", "ism-name", enc="هَا", ref=LAND, note=NAAT_JARR), K("أَرْضُ", "ard", mudaf=True), I("الظُّلْمَةِ.", "zulma")]),
 ("Its road is ice, and in it are no trees and no stones.", "Yolu buzdur; orada ne ağaç ne taş vardır.",
  [M("طَرِيقُهَا", "tariq", enc="هَا", ref=LAND), K("جَلِيدٌ،", "jalid-ice"), LAYSA_IT("شَجَرٌ", pre=("wa",)), JP("فِيهِ", "هِ", HLY, ROAD), n_("شَجَرٌ", "shajar", "ismlaysa", "raf"), LAZ(), n_("حَجَرٌ.", "hajar", "atf", "raf", of=("شَجَرٌ", "trees", "ağaç"))]),
 ("Big dogs draw the sledge on the ice.", "Büyük köpekler buz üzerinde kızağı çeker.",
  [V("تَجُرُّ", "jarra", k="u"), F("كِلَابٌ", "kalb"), A("كَبِيرَةٌ", "kabir", "raf", ("كِلَابٌ", "dogs", "köpekler")), O("الْعَرَبَةَ", "araba-cart"), J("عَلَى", "الْجَلِيدِ.", "jalid-ice", H("تَجُرُّ", "draw"))]),
 ("And the guide is a dog: he knows the road!", "Kılavuz da bir köpektir: Yolu o bilir!",
  [M("الدَّلِيلُ", "dalil-proof", pre="wa"), K("كَلْبٌ:", "kalb"), P("هُوَ", "huwa", DOG), V("يَعْرِفُ", "arafa", DOG, k="u", cl=KH_MUB_CL), O("الطَّرِيقَ!", "tariq")]),
 ("When he stops, the dogs stop.", "O durunca köpekler de durur.",
  [IDHA_SH(), V("وَقَفَ", "waqafa", DOG, cl=IDHA_SHART), V("وَقَفَتِ", "waqafa", cl=JAWAB_IDHA), F("الْكِلَابُ.", "kalb")]),
 ("His master does not strike him, and he feeds him before the people.", "Sahibi ona vurmaz ve onu insanlardan önce yedirir.",
  [LANAFY(), V("يَضْرِبُهُ", "daraba", k="u", enc="هُ", encref=DOG), F("صَاحِبُهُ،", "sahib", enc="هُ", ref=DOG), V("يُطْعِمُهُ", "atama", ("صَاحِبِ الْكَلْبِ", "the dog's master", "köpeğin sahibi"), k="u", pre="wa", enc="هُ", encref=DOG), Z("قَبْلَ", "qabla", H("يُطْعِمُ", "feeds")), I("النَّاسِ.", "nas")]),
 ("And when the dog is angry, he flees and leaves his master!", "Köpek kızınca kaçar ve sahibini bırakır!",
  [IDHA_SH(pre=("fa",)), V("غَضِبَ", "ghadiba", cl=IDHA_SHART), F("الْكَلْبُ", "kalb"), V("هَرَبَ", "haraba-flee", DOG, cl=JAWAB_IDHA), V("تَرَكَ", "taraka", DOG, pre="wa"), O("صَاحِبَهُ!", "sahib", enc="هُ", ref=DOG)]),
 ("Ibn Baṭṭūṭa said: I wanted this land, but I did not go to it.", "İbn Battûta dedi ki: Bu ülkeyi istedim, fakat oraya gitmedim.",
  [Q(), IB("raf", "fail", ":"), V("أَرَدْتُ", "arada", "-", k="mtu", cl=MAQUL), D("maful", fem=True), B("الْأَرْضَ،", "ard", "nasb", ("هَذِهِ", "this", "bu")), LAN_ENC("لَكِنِّي", "ي", HE), MN(), V("ذَهَبْتُ", "dhahaba", "-", k="mtu", cl=KH_LAN), JP("إِلَيْهَا.", "هَا", H("ذَهَبْتُ", "went"), LAND)]),
 ("So this is news that he heard, and he did not see it.", "Demek ki bu, onun görmediği, işittiği bir haberdir.",
  [D("mubt", pre="fa"), K("خَبَرٌ", "khabar-news"), V("سَمِعَهُ،", "samia", HE, enc="هُ", encref=("الْخَبَرِ", "the news", "haber"), cl=NAAT_RAF), MN(pre="wa"), V("رَآهُ.", "raa", HE, k="ma", enc="هُ", encref=("الْخَبَرِ", "the news", "haber"))]),
 ])
# ---------------------------------------------------------------------------------------------------------------- 7
FRI = ("أَصْحَابِهِ", "his companions", "yoldaşları"); BEARD = ("اللِّحْيَةِ", "the beard", "sakal"); PPL = ("النَّاسِ", "the people", "insanlar"); ICE = ("الْجَلِيدِ", "the ice", "buz")
EP["rihla-07-al-jalid"] = dict(
 title={"ar": "ابْنُ بَطُّوطَةَ (٧): الْجَلِيدُ", "en": "Ibn Baṭṭūṭa 7: The Ice", "tr": "İbn Battûta 7: Buz"},
 sub={"ar": "لِحْيَةٌ مِنْ جَلِيدٍ!", "en": "A beard of ice", "tr": "Buzdan bir sakal"},
 where=W2("1", "275–276", "313–314"), pic=(8, "a frozen river and a cooking pot on a fire beside it"),
 changed=("the towns of the steppe and the names of his hosts are left out; he washed for prayer near the fire, here he only «washed his face»; two trousers and lined boots are left out, the three furs are kept; the frozen river is the Itil (Volga).",
          "bozkırın şehirleri ve ev sahiplerinin adları bırakıldı; ateşin yanında abdest alıyordu, burada yalnız «yüzünü yıkadı»; iki şalvar ve astarlı mestler bırakıldı, üç kürk korundu; donmuş nehir İtil'dir (Volga)."),
 new={"farwa": NN("فَرْوَة", "ف ر و", "a fur coat", "kürk", level=2, plural="فِرَاء"), "thalj": NN("ثَلْج", "ث ل ج", "snow", "kar", level=2)},
 S=[
 ("Ibn Baṭṭūṭa travelled in the winter, and the cold was severe.", "İbn Battûta kışın yolculuk etti; soğuk şiddetliydi.",
  [V("سَافَرَ", "safara"), IB("raf", "fail"), J("فِي", "الشِّتَاءِ،", "shita", H("سَافَرَ", "travelled")), M("الْبَرْدُ", "bard", pre="wa-hal"), K("شَدِيدٌ.", "shadid")]),
 ("He put on a fur, over a fur, over a fur!", "Kürk üstüne kürk, onun üstüne de kürk giydi!",
  [V("لَبِسَ", "labisa", HE), O("فَرْوَةً", "farwa"), Z("فَوْقَ", "fawqa", HA("فَرْوَةً")), I("فَرْوَةٍ", "farwa"), Z("فَوْقَ", "fawqa", HA("فَرْوَةٍ")), I("فَرْوَةٍ!", "farwa")]),
 ("He wanted to mount his horse, and he was not able!", "Atına binmek istedi, binemedi!",
  [V("أَرَادَ", "arada", HE), AN_M(("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«أَرَادَ»", "the object of «wanted», in the seat of nasb", "«istedi»nin mef'ûlü, mahallen mansûb")), V("يَرْكَبَ", "rakiba", HE, k="us"), O("فَرَسَهُ،", "faras", enc="هُ", ref=HE), LAM_J(pre=("fa",)), V("يَقْدِرْ!", "qadara-able", HE, k="uj")]),
 ("So his companions carried him and put him on the horse.", "Bunun üzerine yoldaşları onu taşıdı ve atın üstüne koydu.",
  [V("حَمَلَهُ", "hamala", pre="fa", enc="هُ", encref=HE), F("أَصْحَابُهُ", "sahib", enc="هُ", ref=HE), V("وَضَعُوهُ", "wadaa", "-", k="mw", pre="wa", enc="هُ", encref=HE), Z("فَوْقَ", "fawqa", H("وَضَعُوا", "put")), I("الْفَرَسِ.", "faras")]),
 ("He washed his face with hot water near the fire.", "Ateşin yanında yüzünü sıcak suyla yıkadı.",
  [V("غَسَلَ", "ghasala", HE), O("وَجْهَهُ", "wajh", enc="هُ", ref=HE), JF("bi", "مَاءٍ", "ma-water", H("غَسَلَ", "washed")), A("حَارٍّ", "harr-hot", "jarr", ("مَاءٍ", "water", "su")), Z("عِنْدَ", "inda", H("غَسَلَ", "washed")), I("النَّارِ.", "nar")]),
 ("The water came to his beard, and it became ice!", "Su sakalına geldi ve buz oldu!",
  [V("وَصَلَ", "wasala"), F("الْمَاءُ", "ma-water"), J("إِلَى", "لِحْيَتِهِ،", "lihya", H("وَصَلَ", "came"), enc="هِ", ref=HE), KANA("فَصَارَ", ism=("هُوَ", ("الْمَاءِ", "the water", "su")), pre=("fa",), lex="sara"), n_("جَلِيدًا!", "jalid-ice", "khsara", "nasb")]),
 ("He moved his beard, and a thing like snow fell from it!", "Sakalını kımıldattı; ondan kar gibi bir şey düştü!",
  [V("حَرَّكَ", "harraka", HE), O("لِحْيَتَهُ،", "lihya", enc="هُ", ref=HE), V("سَقَطَ", "saqata", pre="fa"), JP("مِنْهَا", "هَا", H("سَقَطَ", "fell"), BEARD), F("شَيْءٌ", "shay"), JF("ka", "الثَّلْجِ!", "thalj", HA("شَيْءٌ"))]),
 ("The river is ice; so the people broke the ice and put it in the pot.", "Nehir buzdu; insanlar buzu kırdı ve tencereye koydu.",
  [M("النَّهْرُ", "nahr", pre="wa"), K("جَلِيدٌ،", "jalid-ice"), V("كَسَرَ", "kasara", pre="fa"), F("النَّاسُ", "nas"), O("الْجَلِيدَ", "jalid-ice"), V("وَضَعُوهُ", "wadaa", "-", k="mw", pre="wa", enc="هُ", encref=ICE), J("فِي", "الْقِدْرِ.", "qidr", H("وَضَعُوا", "put"))]),
 ("Then they drank from it and cooked with it.", "Sonra ondan içtiler ve onunla yemek pişirdiler.",
  [THUMMA(), V("شَرِبُوا", "shariba", "-", k="mw"), JP("مِنْهُ", "هُ", H("شَرِبُوا", "drank"), ICE), V("طَبَخُوا", "tabakha", "-", k="mw", pre="wa"), JP("بِهِ.", "هِ", H("طَبَخُوا", "cooked"), ICE)]),
 ])
# ---------------------------------------------------------------------------------------------------------------- 8
SHIP = ("السَّفِينَةِ", "the ship", "gemi"); SAIL = ("الْبَحَّارِ", "the sailor", "gemici")
EP["rihla-08-al-safina"] = dict(
 title={"ar": "ابْنُ بَطُّوطَةَ (٨): السَّفِينَةُ", "en": "Ibn Baṭṭūṭa 8: The Ship", "tr": "İbn Battûta 8: Gemi"},
 sub={"ar": "بُسْتَانٌ فِي الْبَحْرِ", "en": "A garden on the sea", "tr": "Denizde bir bahçe"},
 where=W2("2", "438", "476"), pic=(6, "a great ship with woven sails and a wooden trough of green plants on its deck"),
 changed=("the names of the three kinds of ship, their sails, oars and soldiers are left out; «like a city», his wonder and the sailor who eats from his garden are ours; the thousand men, the rooms with keys, the children and the green things grown in wooden troughs are the book's.",
          "üç gemi türünün adları, yelkenleri, kürekleri ve askerleri bırakıldı; «şehir gibi» sözü, hayreti ve bahçesinden yiyen gemici bizimdir; bin adam, anahtarlı odalar, çocuklar ve tahta teknelerde yetiştirilen yeşillikler kitabındır."),
 new={"hind-land": NP("الْهِنْد", "India", "Hindistan", level=2), "bahhar": NN("بَحَّار", "ب ح ر", "a sailor", "gemici, denizci", level=2, plural="بَحَّارَة"), "zanjabil": NN("زَنْجَبِيل", "ز ن ج ب ل", "ginger", "zencefil", level=2)},
 here={"hawd": ("a trough, a basin", "tekne, havuz")},
 S=[
 ("Ibn Baṭṭūṭa arrived in India, and he saw a ship from China.", "İbn Battûta Hindistan'a ulaştı ve Çin'den bir gemi gördü.",
  [V("وَصَلَ", "wasala"), IB("raf", "fail"), J("إِلَى", "الْهِنْدِ،", "hind-land", H("وَصَلَ", "arrived"), pos="propn"), V("رَأَى", "raa", HE, pre="fa"), O("سَفِينَةً", "safina"), J("مِنَ", "الصِّينِ.", "sin-china", HA("سَفِينَةً"), pos="propn")]),
 ("The ship is like a city: in it are a thousand men!", "Gemi şehir gibidir: İçinde bin adam var!",
  [M("السَّفِينَةُ", "safina"), JF("ka", "الْمَدِينَةِ:", "madina", HK), JP("فِيهَا", "هَا", HKM, SHIP), ML("أَلْفُ", "alf", mudaf=True), I("رَجُلٍ!", "rajul")]),
 ("In it are many houses, and every house has a key.", "İçinde çok ev (oda) var; her evin bir anahtarı var.",
  [JP("فِيهَا", "هَا", HKM, SHIP), ML("بُيُوتٌ", "bayt"), A("كَثِيرَةٌ،", "kathir", "raf", ("بُيُوتٌ", "houses", "evler")), JF(("wa", "li"), "كُلِّ", "kull", HKM, mudaf=True), I("بَيْتٍ", "bayt"), ML("مِفْتَاحٌ.", "miftah")]),
 ("The sailor lives in it with his children.", "Gemici orada çocuklarıyla birlikte oturur.",
  [V("يَسْكُنُ", "sakana", k="u"), F("الْبَحَّارُ", "bahhar"), JP("فِيهَا", "هَا", H("يَسْكُنُ", "lives"), SHIP), Z("مَعَ", "maa", H("يَسْكُنُ", "lives")), I("أَوْلَادِهِ.", "walad", enc="هِ", ref=SAIL)]),
 ("And in the ship is a garden!", "Gemide bir de bahçe var!",
  [J("فِي", "السَّفِينَةِ", "safina", HKM, pre="wa"), ML("بُسْتَانٌ!", "bustan")]),
 ("The sailor plants ginger in a trough of wood.", "Gemici tahtadan bir teknede zencefil yetiştirir.",
  [V("يَزْرَعُ", "zaraa", k="u"), F("الْبَحَّارُ", "bahhar"), O("الزَّنْجَبِيلَ", "zanjabil"), J("فِي", "حَوْضٍ", "hawd", H("يَزْرَعُ", "plants")), J("مِنْ", "خَشَبٍ.", "khashab", HA("حَوْضٍ"))]),
 ("The sea is around him, and his garden is green.", "Çevresi denizdir; bahçesi ise yemyeşildir.",
  [M("الْبَحْرُ", "bahr"), Z("حَوْلَهُ،", "hawla", HK, enc="هُ", ref=SAIL), M("بُسْتَانُهُ", "bustan", pre="wa", enc="هُ", ref=SAIL), K("أَخْضَرُ.", "akhdar", dipt="wasf")]),
 ("He eats from it, and he is on the sea!", "Denizin üstündeyken ondan yer!",
  [V("يَأْكُلُ", "akala", SAIL, k="u"), JP("مِنْهُ", "هُ", H("يَأْكُلُ", "eats"), ("الْبُسْتَانِ", "the garden", "bahçe")), P("هُوَ", "huwa", SAIL, pre="wa-hal"), J("فِي", "الْبَحْرِ!", "bahr", HK)]),
 ("Ibn Baṭṭūṭa marvelled at this ship.", "İbn Battûta bu gemiye hayret etti.",
  [V("عَجِبَ", "ajiba", pre="fa"), IB("raf", "fail"), PREPT("مِنْ", "min", H("عَجِبَ", "marvelled")), D("jarr-min", fem=True), B("السَّفِينَةِ.", "safina", "jarr", ("هَذِهِ", "this", "bu"))]),
 ])
# ---------------------------------------------------------------------------------------------------------------- 9
MAN = ("الرَّجُلِ", "the man", "adam")
EP["rihla-09-rajul-min-sabta"] = dict(
 title={"ar": "ابْنُ بَطُّوطَةَ (٩): الرَّجُلُ", "en": "Ibn Baṭṭūṭa 9: The Man", "tr": "İbn Battûta 9: Adam"},
 sub={"ar": "مِنْ أَيِّ الْبِلَادِ أَنْتَ؟", "en": "In China he meets a man from home", "tr": "Çin'de memleketinden bir adamla karşılaşır"},
 where=W2("2", "493–494", "531–532"), pic=(1, "a river boat under willows before the walls of a city in China"),
 changed=("the man's name (Qiwām al-Dīn), his rank and that they had met before in India are left out, and so is that he was announced as «al-Sabtī», the man of Sabta; the memory of Tunis in the last line is ours, from episode 2.",
          "adamın adı (Kıvâmüddin), mevkii ve daha önce Hindistan'da görüşmüş oldukları bırakıldı; içeri «es-Sebtî» (Septeli) diye haber verilerek girdiği de söylenmedi; son satırdaki Tunus hâtırası bizimdir, 2. bölümden gelir."),
 quote=BOOKS("مِنْ أَيِّ الْبِلَادِ أَنْتَ", "وَأَنَا مِنْ طَنْجَةَ"),
 new={"sabta": NP("سَبْتَة", "Ceuta — a city by the sea, near Ṭanja", "Septe — deniz kenarında, Tanca'ya yakın bir şehir", level=2)},
 here=dict(SALLAMA),
 S=[
 ("Ibn Baṭṭūṭa travelled to China, and it is far.", "İbn Battûta Çin'e gitti; orası uzaktır.",
  [V("سَافَرَ", "safara"), IB("raf", "fail"), J("إِلَى", "الصِّينِ،", "sin-china", H("سَافَرَ", "travelled"), pos="propn"), P("هِيَ", "hiya", ("الصِّينِ", "China", "Çin"), pre="wa"), K("بَعِيدَةٌ.", "baid")]),
 ("A man came in to him and greeted him.", "Yanına bir adam girdi ve ona selâm verdi.",
  [V("دَخَلَ", "dakhala"), JP("عَلَيْهِ", "هِ", H("دَخَلَ", "entered"), HE), F("رَجُلٌ", "rajul"), V("سَلَّمَ", "sallama", MAN, pre="wa"), JP("عَلَيْهِ.", "هِ", H("سَلَّمَ", "greeted"), HE)]),
 ("Ibn Baṭṭūṭa looked at his face for a long time.", "İbn Battûta onun yüzüne uzun uzun baktı.",
  [V("نَظَرَ", "nazara"), IB("raf", "fail"), J("إِلَى", "وَجْهِهِ", "wajh", H("نَظَرَ", "looked"), enc="هِ", ref=MAN), Z("زَمَانًا", "zaman", H("نَظَرَ", "looked"), mudaf=False), A("طَوِيلًا.", "tawil-long", "nasb", ("زَمَانًا", "a time", "zaman"))]),
 ("Then he said: From which land are you?", "Sonra dedi ki: Sen hangi memlekettensin?",
  [THUMMA(), Q(HE), PREPT("مِنْ", "min", HKM), n_("أَيِّ", "ayy", "majr", "jarr", by="مِنْ", mudaf=True, note=("، وَهُوَ اسْمُ اسْتِفْهَامٍ" + MAQUL_N[0], "; it asks «which?»" + MAQUL_N[1], "; «hangi?» soru ismidir" + MAQUL_N[2]), g=["al-istifham"]), I("الْبِلَادِ", "bilad"), P("أَنْتَ؟", "anta", MAN)]),
 ("The man said: From Sabta!", "Adam dedi ki: Septe'den!",
  [Q(), F("الرَّجُلُ:", "rajul"), J("مِنْ", "سَبْتَةَ!", "sabta", HKO, pos="propn", dipt="tanith")]),
 ("He said: And I am from Ṭanja!", "O dedi ki: Ben de Tanca'danım!",
  [Q(HE), P("أَنَا", "ana", HE, pre="wa", note=MAQUL_N), J("مِنْ", "طَنْجَةَ!", "tanja", HK, pos="propn", dipt="tanith")]),
 ("Sabta is near Ṭanja!", "Septe, Tanca'ya yakındır!",
  [TOWN("سَبْتَةُ", "sabta", "mubt", "raf"), K("قَرِيبَةٌ", "qarib"), J("مِنْ", "طَنْجَةَ!", "tanja", ("بِـ«قَرِيبَةٌ»", "«قَرِيبَةٌ»", "«قَرِيبَةٌ» sıfatına"), pos="propn", dipt="tanith")]),
 ("The man greeted him again and wept, and Ibn Baṭṭūṭa wept.", "Adam ona yeniden selâm verdi ve ağladı; İbn Battûta da ağladı.",
  [V("سَلَّمَ", "sallama", pre="fa"), F("الرَّجُلُ", "rajul"), JP("عَلَيْهِ", "هِ", H("سَلَّمَ", "greeted"), HE), n_("مَرَّةً", "marra-once", "nmm", "nasb"), A("أُخْرَى", "ukhra", "nasb", ("مَرَّةً", "a time", "kere"), sign="maq"), V("بَكَى،", "baka", MAN, k="ma", pre="wa"), V("بَكَى", "baka", k="ma", pre="fa"), IB("raf", "fail", ".")]),
 ("In Tunis he wept alone, and in China he wept with a companion.", "Tunus'ta tek başına ağlamıştı; Çin'de bir yoldaşla ağladı.",
  [J("فِي", "تُونِسَ", "tunis", H("بَكَى", "wept"), pos="propn", dipt="tanith"), V("بَكَى", "baka", HE, k="ma"), WAHDAHU("،"), J("فِي", "الصِّينِ", "sin-china", H("بَكَى", "wept"), pre="wa", pos="propn"), V("بَكَى", "baka", HE, k="ma"), Z("مَعَ", "maa", H("بَكَى", "wept")), I("صَاحِبٍ.", "sahib")]),
 ])
# ---------------------------------------------------------------------------------------------------------------- 10
BEAST = ("الْحَيَوَانِ", "the animal", "hayvan"); HORSES = ("خَيْلِ الْبَحْرِ", "the horses of the sea", "deniz atları")
EP["rihla-10-khayl-al-bahr"] = dict(
 title={"ar": "ابْنُ بَطُّوطَةَ (١٠): الْخَيْلُ", "en": "Ibn Baṭṭūṭa 10: The Horses", "tr": "İbn Battûta 10: Atlar"},
 sub={"ar": "خَيْلٌ فِي النَّهْرِ", "en": "Horses that live in the river — and the way home", "tr": "Nehirde yaşayan atlar — ve eve dönüş"},
 where=W2("2", "536–544", "574–582"), pic=(3, "a hippopotamus on a river bank in moonlight"),
 changed=("he was coming from Mālī, and the book takes the river there for the Nile; the sixteen beasts are one here, and his thought «elephants» is said to himself; between the river and Fās lie some months and pp. 575–581, left out; the writer is Ibn Juzayy. «Horses of the sea» are hippopotamuses.",
          "Mâlî'den geliyordu; kitap oradaki nehri Nil sayar; on altı hayvan burada birdir ve «filler» zannı içinden söyletildi; nehirle Fas arasında birkaç ay ve s. 575–581 vardır, bırakıldı; yazan kişi İbn Cüzey'dir. «Deniz atları» su aygırlarıdır."),
 quote=BOOKS("خَيْلُ الْبَحْرِ"),
 new={"fas-city": NP("فَاس", "Fez — the city where his journey was told and written down", "Fas — yolculuğunun anlatılıp yazıldığı şehir", level=2)},
 here={"nafs": ("self (فِي نَفْسِهِ: to himself)", "kendi, nefis (فِي نَفْسِهِ: içinden)")},
 S=[
 ("Ibn Baṭṭūṭa travelled on a camel to a far river.", "İbn Battûta bir devenin üstünde uzak bir nehre gitti.",
  [V("سَافَرَ", "safara"), IB("raf", "fail"), J("عَلَى", "جَمَلٍ", "jamal-camel", H("سَافَرَ", "travelled")), J("إِلَى", "نَهْرٍ", "nahr", H("سَافَرَ", "travelled")), A("بَعِيدٍ.", "baid", "jarr", ("نَهْرٍ", "a river", "nehir"))]),
 ("He arrived in the night, and the light of the moon was on the water.", "Geceleyin ulaştı; ay ışığı suyun üstündeydi.",
  [V("وَصَلَ", "wasala", HE), J("فِي", "اللَّيْلِ،", "layl", H("وَصَلَ", "arrived")), M("نُورُ", "nur", pre="wa-hal", mudaf=True), I("الْقَمَرِ", "qamar"), J("عَلَى", "الْمَاءِ.", "ma-water", HK)]),
 ("He saw a big animal and said to himself: This is an elephant!", "Büyük bir hayvan gördü ve içinden dedi ki: Bu bir fil!",
  [V("رَأَى", "raa", HE), O("حَيَوَانًا", "hayawan"), A("كَبِيرًا", "kabir", "nasb", ("حَيَوَانًا", "an animal", "hayvan")), V("قَالَ", "qala", HE, pre="wa", cl=QALA_W), J("فِي", "نَفْسِهِ:", "nafs", H("قَالَ", "said"), enc="هِ", ref=HE), D("mubt", note=MAQUL_N), K("فِيلٌ!", "fil-elephant")]),
 ("But it entered the river!", "Fakat o, nehre girdi!",
  [LAN_ENC("لَكِنَّهُ", "هُ", BEAST), V("دَخَلَ", "dakhala", BEAST, cl=KH_LAN), O("النَّهْرَ!", "nahr")]),
 ("He asked his companion: What is this animal?", "Yoldaşına sordu: Bu hayvan nedir?",
  [V("سَأَلَ", "saala", HE), O("صَاحِبَهُ:", "sahib", enc="هُ", ref=HE), MA_Q(), D("khabar"), B("الْحَيَوَانُ؟", "hayawan", "raf", ("هَذَا", "this", "bu"))]),
 ("He said: These are the horses of the sea!", "Dedi ki: Bunlar deniz atlarıdır!",
  [Q(("صَاحِبِهِ", "his companion", "yoldaşı")), D("mubt", fem=True, note=MAQUL_N), K("خَيْلُ", "khayl", mudaf=True), I("الْبَحْرِ!", "bahr")]),
 ("Their head is like the head of the horse, and their leg is like the leg of the elephant.", "Başları at başı gibi, bacakları fil bacağı gibidir.",
  [M("رَأْسُهَا", "ras", enc="هَا", ref=HORSES), JF("ka", "رَأْسِ", "ras", HK, mudaf=True), I("الْفَرَسِ،", "faras"), M("رِجْلُهَا", "rijl", pre="wa", enc="هَا", ref=HORSES), JF("ka", "رِجْلِ", "rijl", HK, mudaf=True), I("الْفِيلِ.", "fil-elephant")]),
 ("Then Ibn Baṭṭūṭa came back to his land, and entered the city of Fās.", "Sonra İbn Battûta memleketine döndü ve Fas şehrine girdi.",
  [THUMMA(), V("رَجَعَ", "rajaa"), IB("raf", "fail"), J("إِلَى", "بِلَادِهِ،", "bilad", H("رَجَعَ", "came back"), enc="هِ", ref=HE), V("دَخَلَ", "dakhala", HE, pre="wa"), O("مَدِينَةَ", "madina", mudaf=True), TOWN("فَاسَ.", "fas-city")]),
 ("He told his journey, and a writer wrote it.", "Yolculuğunu anlattı, bir kâtip de onu yazdı.",
  [V("حَكَى", "haka", HE, k="ma"), O("رِحْلَتَهُ،", "rihla", enc="هُ", ref=HE), V("كَتَبَهَا", "kataba", pre="wa", enc="هَا", encref=("الرِّحْلَةِ", "the journey", "yolculuk")), F("كَاتِبٌ.", "katib")]),
 ("These stories are from his book!", "Bu hikâyeler onun kitabındandır!",
  [D("mubt", fem=True), B("الْقِصَصُ", "qissa", "raf", ("هَذِهِ", "these", "bu")), J("مِنْ", "كِتَابِهِ!", "kitab", HK, enc="هِ", ref=HE)]),
 ])

if __name__ == "__main__":
    for i, slug in enumerate(SERIAL2, 1):
        if len(sys.argv) > 1 and slug not in sys.argv[1:]: continue
        e = EP[slug]
        m = manifest377(slug, 2, e["title"], e["sub"], e["where"], e["changed"], book=RB, no=i, quote=e.get("quote", ("", "", "")))
        m["attribution"]["ar"] = ad(m["attribution"]["ar"])
        finish377(slug, [{l: e["title"][l].split(": ", 1)[1] for l in ("ar", "en", "tr")}],
                  [[SEN(k, en, tr, tidy(flat(ts))) for k, (en, tr, ts) in enumerate(e["S"], 1)]], e.get("new", {}), m, dict(BATTUTA, **e.get("here", {})), e.get("verbs"))
