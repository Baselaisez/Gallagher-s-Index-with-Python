"""Author the five easy RETELLINGS of the series «Âlimlerin sabrı» — content/samples/sabr-*-sahl (v494-SAF).

Each stands before its received text on the shelf (id = the received text's id + «-sahl»; research/stories494saf.json) and tells the same event in our own
simple words: every fact is the book's, nothing is added; the few words that ARE the book's come from the received package with their own lines (FROM) and
are named in the attribution. The kit and the short hand are the beginner shelf's (retellings377_common.py).
Run: python3 tools/authoring/author_sabr_sahl.py [slug …]      (after the received packages)
"""
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import retellings377_common as _r
from author_sahl_tales2 import *
from sabr494_common import whole
from author_sahl_tales2 import HKK, HKA, IK, KK, NAAM, fix_
SET494 = json.loads((ROOT / "research/stories494saf.json").read_text(encoding="utf-8"))
_r.SLUGS377 = _r._ns["SLUGS377"] = tuple(SET494["easy"])
from sabr494_common import FA_IDHA, IBN_BN, SERIES, HADHA, HADHIHI, PRON_J, ALLAH_FAIL, CALLED, YA, SG, NUM_TEEN, AN_M, WIQAYA, SILA_, MA_L, ISHARA_T, HATTA_IBT, X, KHM, LAM_J, KH_KANA, KH_INNA
FORM.update({"aata": "form-iv-verbs", "aajaba": "form-iv-verbs", "ajaba-please": "form-iv-verbs", "akhraja": "form-iv-verbs", "ayqaza": "form-iv-verbs", "asraja": "form-iv-verbs", "akhbara": "form-iv-verbs", "intabaha": "form-viii-verbs"})
CLASS["hollow-verbs"] += " bata tala-long nama kada qama"; CLASS["naqis-verbs"] += " aata mada"; CLASS["doubled-verbs"] += " rashsha daqqa"
ROLE.setdefault("ismkada", ("اسْمُ كَادَ", "The noun of كَادَ", "Kâde'nin ismi", ["afal-al-muqaraba"], "raf"))
ROLE.setdefault("maful1", ("مَفْعُولٌ بِهِ أَوَّلُ", "The first object", "Birinci mef'ûlün bih", ["maful-bihi", "mafulayn"], "nasb"))
E = {}
def BOOK(ar, en, tr, no): return (ar + " (الشَّامِلَةُ " + no[0] + ")", en + " (Shamela book " + no[1] + ")", tr + " (Şâmile kitap " + no[1] + ")")
SY = BOOK("«سِيَرُ أَعْلَامِ النُّبَلَاءِ» لِشَمْسِ الدِّينِ الذَّهَبِيِّ (ت ٧٤٨ هـ)", "«Siyar aʿlām al-nubalāʾ» by Shams al-Dīn al-Dhahabī (d. 748 AH)", "Şemsüddîn ez-Zehebî'nin (ö. 748) «Siyeru a'lâmi'n-nübelâ» adlı eseri", ("١٠٩٠٦", "10906"))
TB = BOOK("«تَارِيخُ بَغْدَادَ» لِلْخَطِيبِ الْبَغْدَادِيِّ (ت ٤٦٣ هـ)", "«Tārīkh Baghdād» by al-Khaṭīb al-Baghdādī (d. 463 AH)", "Hatîb el-Bağdâdî'nin (ö. 463) «Târîhu Bağdâd» adlı eseri", ("٧٣٦", "736"))
RN = BOOK("«رِيَاضُ النُّفُوسِ» لِأَبِي بَكْرٍ الْمَالِكِيِّ (ت بَعْدَ ٤٥٣ هـ)", "«Riyāḍ al-nufūs» by Abū Bakr al-Mālikī (d. after 453 AH)", "Ebû Bekr el-Mâlikî'nin (ö. 453'ten sonra) «Riyâzü'n-nüfûs» adlı eseri", ("١٤٨٨٨٣", "148883"))
SB = BOOK("«طَبَقَاتُ الشَّافِعِيَّةِ الْكُبْرَى» لِتَاجِ الدِّينِ السُّبْكِيِّ (ت ٧٧١ هـ)", "«Ṭabaqāt al-Shāfiʿiyya al-kubrā» by Tāj al-Dīn al-Subkī (d. 771 AH)", "Tâcüddîn es-Sübkî'nin (ö. 771) «Tabakâtü'ş-Şâfiiyyeti'l-kübrâ» adlı eseri", ("٦٧٣٩", "6739"))
def PAIR(slug, janib, no):
    s = SERIES(janib, no, easy=True); a = ("وَالْخَبَرُ بِلَفْظِ كِتَابِهِ عَلَى الرَّفِّ أَيْضًا: «" + slug + "». ", "The report stands on the shelf in the book's own words too: «" + slug + "». ", "Haberin kitaptaki lafzı da raftadır: «" + slug + "». ")
    return tuple(x + y for x, y in zip(a, s))
def NM(full, lex, role, case=None, **kw): return n_(full, lex, role, case, pos="propn", **kw)
def FIN(seat, noun, lex, hang, mark=".", fem=True):
    """فِي هَذِهِ …: the pointing noun and the noun it points to"""
    th = HADHIHI if fem else HADHA
    return [PREPT("فِي", "fi", hang), th("فِي مَحَلِّ جَرٍّ بِـ«فِي»", "in the seat of jarr after فِي", "«fî» ile mahallen mecrûr"), n_(noun + mark, lex, "badal", "jarr", of=("هَذِهِ", "this", "hâzihî") if fem else ("هَذَا", "this", "hâzâ"))]
def QALU_(ref, full="فَقَالُوا"): return QALU(ref, pre=("fa",))
def MANIF(slug, e):
    m = manifest377(slug, e["level"], e["title"], e["sub"], e["where"], e["changed"], book=e["book"], extra=e["extra"], quote=e.get("quote", ("", "", "")))
    m["published"] = "2026-12-25"; return m

# ------------------------------------------------------------------------------------------------ the fish
IAH = ("ابْنِ أَبِي حَاتِمٍ", "Ibn Abī Ḥātim", "İbn Ebî Hâtim"); FISH = ("السَّمَكَةِ", "the fish", "balık"); SH = ("الشَّيْخِ", "the teacher", "hoca"); MO = ("الْأَشْهُرِ", "the months", "aylar")
E["sabr-al-samaka-sahl"] = dict(level=2, book=SY, where=("ج ١٣، ص ٢٦٦ (صَفْحَةُ الشَّامِلَةِ ٨٣٨٥)", "vol. 13, p. 266 (Shamela p. 8385)", "c. 13, s. 266 (Şâmile s. 8385)"), extra=PAIR("sabr-al-samaka", 2, ("٤٨", "48")),
 title={"ar": "السَّمَكَةُ النِّيئَةُ", "en": "The Raw Fish", "tr": "Çiğ Balık"}, sub={"ar": "ثَلَاثَةُ أَيَّامٍ بِلَا طَبْخٍ", "en": "Three Days and No Time to Cook", "tr": "Pişirmeye Vakit Bulunamayan Balık"},
 changed=("Ibn Abī Ḥātim tells it himself in the book; we tell it of him, and speak mostly of him alone where he says «we» of himself and his friend. The copying and checking of the night became «he wrote»; that they had no time to give the fish to someone to grill became «he found no time to cook».",
          "kitapta olayı İbn Ebî Hâtim kendisi anlatır; biz onu dışarıdan anlattık, arkadaşıyla kendisi için «biz» dediği yerde çoğunlukla yalnız ondan söz ettik. Geceleri kitap çoğaltıp karşılaştırmaları «yazardı» oldu; balığı pişirecek birine vermeye vakit bulamadıkları «pişirmeye vakit bulamadı» oldu."),
 quote=BOOKS("لَا يُسْتَطَاعُ الْعِلْمُ بِرَاحَةِ الْجَسَدِ"),
 here={"abu-hatim-razi": ("Ḥātim — Ibn Abī Ḥātim (d. 327 AH) was the son of the ḥadīth scholar Abū Ḥātim al-Rāzī", "Hâtim — İbn Ebî Hâtim (ö. 327), hadis âlimi Ebû Hâtim er-Râzî'nin oğludur"), "maraqa-broth": ("broth, a cooked dish", "et suyu, sulu yemek"), "ajaba-please": ("to please; أَعْجَبَتْهُ: he liked it", "hoşuna gitmek; أَعْجَبَتْهُ: onu beğendi"), "dars": ("a lesson", "ders"), "shaykh": ("a teacher, an old scholar", "hoca, şeyh"), "tabkh": ("cooking", "pişirme"), "jasad": ("body", "beden"), "fasada": ("to go bad", "bozulmak"), "tariq": ("way, road", "yol"),
       "istataa": ("to be able; لَا يُسْتَطَاعُ: it cannot be reached", "gücü yetmek; لَا يُسْتَطَاعُ: elde edilemez"), "raha-rest": ("rest, comfort", "rahat, dinlenme")},
 S=[
 ("Ibn Abī Ḥātim was in Egypt for seven months, and a friend was with him.", "İbn Ebî Hâtim yedi ay Mısır'da kaldı; yanında bir arkadaşı da vardı.",
  [KANA("كَانَ", ism="after"), IK("ابْنُ", "ibn", mudaf=True), I("أَبِي", "ab", sign="5", mudaf=True), NM("حَاتِمٍ", "abu-hatim-razi", "mi"), J("فِي", "مِصْرَ", "misr", HKA, pos="propn", dipt="tanith"), Z("سَبْعَةَ", "saba-seven", HKA), I("أَشْهُرٍ،", "shahr"), Z("مَعَهُ", "maa", HKM, pre="wa", mudaf=False, enc="هُ", ref=IAH), ML("صَدِيقٌ.", "sadiq-friend")]),
 ("By day he goes to the teachers, and at night he writes.", "Gündüzleri hocalara gider, geceleri yazar.",
  [J("فِي", "النَّهَارِ", "nahar", H("يَذْهَبُ", "goes")), V("يَذْهَبُ", "dhahaba", IAH, k="u"), J("إِلَى", "الشُّيُوخِ،", "shaykh", H("يَذْهَبُ", "goes")), J("فِي", "اللَّيْلِ", "layl", H("يَكْتُبُ", "writes"), pre="wa"), V("يَكْتُبُ.", "kataba", IAH, k="u")]),
 ("In those months he did not eat broth.", "O aylarda hiç sulu yemek yemedi.",
  [MN(pre="wa"), V("أَكَلَ", "akala", IAH), O("مَرَقَةً", "maraqa-broth"), FIN("", "الْأَشْهُرِ", "shahr", H("أَكَلَ", "ate"))]),
 ("One day he went with his friend to a teacher. They said: The teacher is ill.", "Bir gün arkadaşıyla bir hocaya gitti. «Hoca hasta» dediler.",
  [V("ذَهَبَ", "dhahaba", IAH, pre="wa"), Z("يَوْمًا", "yawm", H("ذَهَبَ", "went"), mudaf=False), Z("مَعَ", "maa", H("ذَهَبَ", "went")), I("صَدِيقِهِ", "sadiq-friend", enc="هِ", ref=IAH), J("إِلَى", "شَيْخٍ،", "shaykh", H("ذَهَبَ", "went")), QALU(("أَهْلِ الشَّيْخِ", "the teacher's people", "hocanın evindekiler"), pre=("fa",)), M("الشَّيْخُ", "shaykh", note=MAQ()), K("مَرِيضٌ.", "marid")]),
 ("On the way he saw a fish.", "Yolda bir balık gördü.",
  [J("فِي", "الطَّرِيقِ", "tariq", H("رَأَى", "saw"), pre="wa"), V("رَأَى", "raa", IAH), O("سَمَكَةً.", "samaka")]),
 ("He liked it, so he bought it.", "Onu beğendi ve satın aldı.",
  [V("أَعْجَبَتْهُ", "ajaba-please", FISH, pre="fa", k="mt", enc="هُ", encref=IAH), V("اشْتَرَاهَا.", "ishtara", IAH, k="ma", pre="fa", enc="هَا", encref=FISH)]),
 ("Then he went back to the house, and the time of the lesson came.", "Sonra eve döndü; dersin vakti geldi.",
  [THUMMA(), V("رَجَعَ", "rajaa", IAH), J("إِلَى", "الْبَيْتِ،", "bayt", H("رَجَعَ", "went back")), V("جَاءَ", "jaa", pre="wa"), F("وَقْتُ", "waqt", mudaf=True), I("الدَّرْسِ.", "dars")]),
 ("So he left the fish and went to the lesson.", "Bunun üzerine balığı bıraktı ve derse gitti.",
  [V("تَرَكَ", "taraka", IAH, pre="fa"), O("السَّمَكَةَ،", "samaka"), V("ذَهَبَ", "dhahaba", IAH, pre="wa"), J("إِلَى", "الدَّرْسِ.", "dars", H("ذَهَبَ", "went"))]),
 ("Three days passed, and he found no time to cook.", "Üç gün geçti; pişirmeye vakit bulamadı.",
  [V("مَضَتْ", "mada", pre="wa", k="mtd"), F("ثَلَاثَةُ", "thalatha", mudaf=True), I("أَيَّامٍ،", "yawm"), MN(pre="wa"), V("وَجَدَ", "wajada", IAH, g=["mithal-verbs"]), O("وَقْتًا", "waqt"), JF("li", "الطَّبْخِ.", "tabkh", HA("وَقْتًا"))]),
 ("The fish was about to go bad, so he ate it raw!", "Balık neredeyse bozuluyordu; onu çiğ yedi!",
  [X("وَكَادَتِ", "kada", "verb", ["afal-al-muqaraba", "kana-wa-akhawatuha", "hollow-verbs"], "الْوَاوُ عَاطِفَةٌ، وَكَادَ فِعْلٌ مَاضٍ نَاقِصٌ مِنْ أَفْعَالِ الْمُقَارَبَةِ مَبْنِيٌّ عَلَى الْفَتْحِ، وَالتَّاءُ تَاءُ التَّأْنِيثِ، وَاسْمُهُ بَعْدَهُ.", "The waw joins; an incomplete past verb of nearness, «was about to», built on fatḥa; the ta is the mark of the feminine; its noun follows.", "Vâv atıf harfi; mukârebe fiillerinden nâkıs mâzî («neredeyse»), fetha üzere mebnî; tâ te'nîs alâmetidir; ismi sonra gelir.", pre=("wa",)),
   n_("السَّمَكَةُ", "samaka", "ismkada", "raf"), V("تَفْسُدُ،", "fasada", FISH, k="u", hid="هِيَ", cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «كَادَ»", "; the clause is the predicate of كَادَ, in the seat of nasb", "; cümle kâde'nin haberi olarak mahallen mansûb")), V("أَكَلَهَا", "akala", IAH, pre="fa", enc="هَا", encref=FISH), n_("نِيئَةً!", "ni-raw", "hal", note=(" — مِنْ «هَا»", " — of «it»", " — «hâ» zamirinden"))]),
 ("Then he said: Knowledge cannot be had with the body at rest.", "Sonra dedi ki: İlim, beden rahatlığıyla elde edilmez.",
  [THUMMA(), Q(IAH), FROM("sabr-al-samaka", "لَا", 5, {4: "."})]),
 ])

# ------------------------------------------------------------------------------------------------ the lamp
BU = ("الْبُخَارِيِّ", "al-Bukhārī", "Buhârî"); WR = ("مُحَمَّدٍ الْوَرَّاقِ", "Muḥammad the copyist", "Verrâk Muhammed"); LMP = ("السِّرَاجِ", "the lamp", "kandil"); HDS = ("الْأَحَادِيثِ", "the ḥadīths", "hadisler")
E["sabr-al-bukhari-wa-al-siraj-sahl"] = dict(level=2, book=TB, where=("ج ٢، ص ٣٣٢ (صَفْحَةُ الشَّامِلَةِ ٦١٩)", "vol. 2, p. 332 (Shamela p. 619)", "c. 2, s. 332 (Şâmile s. 619)"), extra=PAIR("sabr-al-bukhari-wa-al-siraj", 2, ("٤٣ وَ٤٤", "43–44")),
 title={"ar": "السِّرَاجُ فِي اللَّيْلِ", "en": "The Lamp at Night", "tr": "Gece Yanan Kandil"}, sub={"ar": "قَامَ خَمْسَ عَشْرَةَ مَرَّةً، وَمَا أَيْقَظَهُ!", "en": "He Got Up Fifteen Times and Did Not Wake Him", "tr": "On Beş Kere Kalktı, Onu Uyandırmadı"},
 changed=("Muḥammad the copyist tells it himself in the book; we tell it of him. We tell one night of the many, and one getting up of the many in it; that they shared a room save at times in the great heat is left out, and so is the count of the prayer before dawn.",
          "kitapta olayı Verrâk Muhammed kendisi anlatır; biz onu dışarıdan anlattık. Pek çok geceden bir geceyi, o gecedeki pek çok kalkıştan birini anlattık; çok sıcak günlerde bazen ayrı kaldıkları ile seherdeki namazın rekât sayısı çıkarıldı."),
 quote=BOOKS("أَنْتَ شَابٌّ", "فَلَا أُحِبُّ أَنْ أُفْسِدَ عَلَيْكَ نَوْمَكَ"),
 here={"muhammad": ("Muḥammad — Muḥammad ibn Abī Ḥātim, al-Bukhārī's copyist", "Muhammed — Buhârî'nin kâtibi (verrâkı) Muhammed b. Ebî Hâtim"), "bukhari": ("al-Bukhārī — the great ḥadīth scholar (194–256 AH)", "Buhârî — büyük hadis âlimi (194–256)"), "ayqaza": ("to wake (someone)", "uyandırmak"), "wahda": ("alone", "tek başına"), "qama": ("to get up", "kalkmak"), "bayt": ("a room, a house", "oda, ev"), "alama": ("a mark, a sign", "işaret"), "wadaa": ("to put", "koymak"), "amila": ("to do", "yapmak"), "marra-once": ("a time", "kere, defa"), "salla": ("to pray", "namaz kılmak"), "akhir": ("end, the last of", "son"), "afsada": ("to spoil", "bozmak"), "ahabba": ("to like", "sevmek, istemek"), "wahid": ("one", "bir, tek")},
 S=[
 ("Al-Bukhārī was on a journey.", "Buhârî bir yolculuktaydı.", [KANA("كَانَ", ism="after"), NM("الْبُخَارِيُّ", "bukhari", "ismk"), J("فِي", "سَفَرٍ.", "safar", HKA)]),
 ("With him in one room was Muḥammad the copyist.", "Verrâk Muhammed de onunla aynı odadaydı.",
  [Z("مَعَهُ", "maa", HKM, pre="wa", mudaf=False, enc="هُ", ref=BU), J("فِي", "بَيْتٍ", "bayt", HKM), A("وَاحِدٍ", "wahid", "jarr", ("بَيْتٍ", "a room", "oda")), NM("مُحَمَّدٌ", "muhammad", "mubtm"), A("الْوَرَّاقُ.", "warraq", "raf", ("مُحَمَّدٌ", "Muḥammad", "Muhammed"))]),
 ("In the night al-Bukhārī got up from his sleep.", "Gece Buhârî uykusundan kalktı.",
  [J("فِي", "اللَّيْلِ", "layl", H("قَامَ", "got up"), pre="wa"), V("قَامَ", "qama"), NM("الْبُخَارِيُّ", "bukhari", "fail"), J("مِنْ", "نَوْمِهِ.", "nawm", H("قَامَ", "got up"), enc="هِ", ref=BU)]),
 ("He lit the lamp with his own hand.", "Kandili kendi eliyle yaktı.",
  [V("أَسْرَجَ", "asraja", BU, pre="wa"), O("السِّرَاجَ", "siraj"), JF("bi", "يَدِهِ.", "yad", H("أَسْرَجَ", "lit"), enc="هِ", ref=BU)]),
 ("He took out some ḥadīths and put a mark on them.", "Hadisler çıkarıp üzerlerine bir işaret koydu.",
  [V("أَخْرَجَ", "akhraja", BU, pre="wa"), O("أَحَادِيثَ،", "hadith", dipt="muntaha"), V("وَضَعَ", "wadaa", BU, pre="wa"), JP("عَلَيْهَا", "هَا", H("وَضَعَ", "put"), HDS), O("عَلَامَةً.", "alama")]),
 ("Then he laid down his head.", "Sonra başını koyup yattı.", [THUMMA(), V("وَضَعَ", "wadaa", BU), O("رَأْسَهُ.", "ras", enc="هُ", ref=BU)]),
 ("Then he got up again!", "Sonra tekrar kalktı!", [THUMMA(), V("قَامَ", "qama", BU), n_("مَرَّةً", "marra-once", "nmm"), A("ثَانِيَةً!", "thani", "nasb", ("مَرَّةً", "a time", "kere"))]),
 ("In one night he got up fifteen times, or up to twenty!", "Bir gecede on beş kere, hatta yirmi kereye kadar kalktı!",
  [V("قَامَ", "qama", BU, pre="wa"), J("فِي", "لَيْلَةٍ", "layla", H("قَامَ", "got up")), A("وَاحِدَةٍ", "wahid", "jarr", ("لَيْلَةٍ", "a night", "gece")), NUM_TEEN("خَمْسَ", "khams", "خَمْسَ عَشْرَةَ", ("فِي مَحَلِّ نَصْبٍ نَائِبٌ عَنِ الْمَفْعُولِ الْمُطْلَقِ لِـ«قَامَ»", "in the seat of nasb, standing for the absolute object of «got up»", "«kāme»nin mef'ûl-i mutlakının nâibi, mahallen mansûb"), "fifteen", "on beş"), n_("مَرَّةً،", "marra-once", "tamyiz"), J("إِلَى", "عِشْرِينَ", "ishrun", H("قَامَ", "got up"), sign="bn"), n_("مَرَّةً!", "marra-once", "tamyiz")]),
 ("At the end of the night he prayed, and he did not wake Muḥammad.", "Gecenin sonunda namaz kıldı; Muhammed'i de uyandırmadı.",
  [J("فِي", "آخِرِ", "akhir", H("صَلَّى", "prayed"), pre="wa", mudaf=True), I("اللَّيْلِ", "layl"), V("صَلَّى،", "salla", BU, k="ma", g=["naqis-verbs"]), MN(pre="wa"), V("أَيْقَظَ", "ayqaza", BU), NM("مُحَمَّدًا.", "muhammad", "maful")]),
 ("Muḥammad said to him: You do all this alone, and you do not wake me!", "Muhammed ona dedi ki: Bütün bunları tek başına yapıyorsun, beni uyandırmıyorsun!",
  [Q(), PRON_J("لَهُ", "li", "هُ", H("قَالَ", "said"), BU), NM("مُحَمَّدٌ:", "muhammad", "fail"), V("تَعْمَلُ", "amila", BU, k="u", hid="أَنْتَ", cl=MAQUL), O("كُلَّ", "kull", mudaf=True), HADHA("فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "in the seat of jarr, the second term", "mahallen mecrûr muzâfun ileyh"), n_("وَحْدَكَ،", "wahda", "hal", enc="كَ", ref=BU), LA_NAFIYA(pre=("wa",)), V("تُوقِظُنِي!", "ayqaza", BU, k="u", hid="أَنْتَ", enc="نِي", encref=WR, note=WIQAYA)]),
 ("Al-Bukhārī said: You are young; I do not like to spoil your sleep.", "Buhârî dedi ki: Sen gençsin; uykunu bozmayı istemem.",
  [Q(), NM("الْبُخَارِيُّ:", "bukhari", "fail"), FROM("sabr-al-bukhari-wa-al-siraj", "أَنْتَ", 8, {1: "،", 7: "."})]),
 ])

# ------------------------------------------------------------------------------------------------ al-Ghazālī
GZ = ("الْغَزَّالِيِّ", "al-Ghazālī", "Gazzâlî"); LS = ("اللُّصُوصِ", "the thieves", "hırsızlar"); CH = ("كَبِيرِهِمْ", "their chief", "reisleri"); BK = ("الْكُتُبِ", "the writings", "yazılar"); BAG = ("الْمِخْلَاةِ", "the bag", "torba")
GH_ = "sabr-al-ghazali-wa-al-lusus"
E["sabr-al-ghazali-wa-al-lusus-sahl"] = dict(level=2, book=SB, where=("ج ٦، ص ١٩٥ (صَفْحَةُ الشَّامِلَةِ ٢١١٨)", "vol. 6, p. 195 (Shamela p. 2118)", "c. 6, s. 195 (Şâmile s. 2118)"), extra=PAIR(GH_, 6, ("١٢٤", "124")),
 title={"ar": "مِخْلَاةُ الْغَزَّالِيِّ", "en": "al-Ghazālī's Bag", "tr": "Gazzâlî'nin Torbası"}, sub={"ar": "أَيْنَ الْعِلْمُ: فِي الْكُتُبِ أَمْ فِي الْقَلْبِ؟", "en": "Where Is Knowledge: in the Books or in the Heart?", "tr": "İlim Nerede: Kitaplarda mı, Kalpte mi?"},
 changed=("al-Ghazālī tells it himself in the book; we tell it of him. His oath to the chief («by Him from whom you hope for safety») is left out, and so is his word that the notes are of no use to the robbers; his answers are shorter. The last sentence is OURS: in the book he says that, even if he were robbed on the road again, he would not be stripped of his knowledge.",
          "kitapta olayı Gazzâlî kendisi anlatır; biz onu dışarıdan anlattık. Reise «kendisinden selâmet umduğun Allah aşkına» diye yalvarışı ile notların haydutların işine yaramayacağını söylemesi çıkarıldı, cevapları kısaltıldı. Son cümle BİZİMDİR: kitapta kendisi, yolu yine kesilse bile ilminden sıyrılmayacağını söyler."),
 quote=BOOKS("وَإِلَّا هَلَكْتَ", "وَبَقِيتَ بِلَا عِلْمٍ", "أَنْطَقَهُ اللَّهُ لِيُرْشِدَنِي"),
 here={"kitab": ("a writing, a book", "yazı, kitap"), "kabir": ("big; here: the chief", "büyük; burada: reis"), "halaka": ("to perish, to die", "ölmek, helâk olmak"), "antaqa": ("to make (someone) speak", "konuşturmak"), "hafiza": ("to learn by heart", "ezberlemek"), "ghazali": ("al-Ghazālī — Abū Ḥāmid al-Ghazālī (450–505 AH)", "Gazzâlî — Ebû Hâmid el-Gazzâlî (450–505)"), "qaraa": ("to read, to study", "okumak"), "bada": ("after", "sonra"), "in-shartiyya": ("if (وَإِلَّا: or else)", "eğer (وَإِلَّا: yoksa)"), "rajul": ("man", "adam"), "tariq": ("way, road", "yol")},
 S=[
 ("Al-Ghazālī was on the road.", "Gazzâlî yoldaydı.", [KANA("كَانَ", ism="after"), NM("الْغَزَّالِيُّ", "ghazali", "ismk"), J("فِي", "الطَّرِيقِ.", "tariq", HKA)]),
 ("Thieves came out to him.", "Karşısına hırsızlar çıktı.", [V("خَرَجَ", "kharaja", pre="fa"), JP("إِلَيْهِ", "هِ", H("خَرَجَ", "came out"), GZ), F("لُصُوصٌ.", "liss", g=["jam-taksir"])]),
 ("They took all that was with him and went.", "Yanında ne varsa aldılar ve gittiler.",
  [V("أَخَذُوا", "akhadha", "-", k="mw"), O("كُلَّ", "kull", mudaf=True), MA_L("فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "mahallen mecrûr muzâfun ileyh", "in the seat of jarr, the second term"), Z("مَعَهُ،", "maa", ("بِمَحْذُوفٍ صِلَةِ «مَا»", "the omitted relative clause", "mahzûf sılaya"), mudaf=False, enc="هُ", ref=GZ), V("ذَهَبُوا.", "dhahaba", "-", k="mw", pre="wa")]),
 ("Al-Ghazālī walked behind them.", "Gazzâlî arkalarından yürüdü.",
  [V("مَشَى", "masha", pre="fa"), NM("الْغَزَّالِيُّ", "ghazali", "fail"), Z("وَرَاءَهُمْ.", "wara", H("مَشَى", "walked"), mudaf=False, enc="هُمْ", ref=LS)]),
 ("Their chief said: Go back, or you will die!", "Reisleri dedi ki: Geri dön, yoksa ölürsün!",
  [Q(), F("كَبِيرُهُمْ:", "kabir", enc="هُمْ", ref=LS), V("ارْجِعْ،", "rajaa", "-", k="amr", cl=MAQUL), FROM(GH_, "وَإِلَّا", 2, {1: "!"})]),
 ("Al-Ghazālī said: I want my notes only!", "Gazzâlî dedi ki: Ben yalnız notlarımı istiyorum!",
  [Q(), NM("الْغَزَّالِيُّ:", "ghazali", "fail"), V("أُرِيدُ", "arada", GZ, k="u", hid="أَنَا", cl=MAQUL), O("تَعْلِيقَتِي", "taliqa-notes", enc="ي", ref=GZ, sign="ya"), FROM(GH_, "فَقَطْ", 1, {0: "!"})]),
 ("The chief said: What are your notes?", "Reis dedi ki: Notların nedir?",
  [Q(), F("الْكَبِيرُ:", "kabir"), MA_Q(seat=("خَبَرٌ مُقَدَّمٌ" + QM[0], "the khabar, placed first" + QM[1], "öne alınmış haber" + QM[2])), ML("تَعْلِيقَتُكَ؟", "taliqa-notes", enc="كَ", ref=GZ)]),
 ("He said: Writings in that bag.", "Dedi ki: Şu torbadaki yazılar.",
  [Q(GZ), HADDUR("كُتُبٌ", "kitab", g=["jam-taksir"]), PREPT("فِي", "fi", HA("كُتُبٌ")), ISHARA_T("تِلْكَ", "tilka", "فِي مَحَلِّ جَرٍّ بِـ«فِي»", "in the seat of jarr after فِي", "«fî» ile mahallen mecrûr", built="الْفَتْحِ"), B("الْمِخْلَاةِ.", "mikhlat", "jarr", ("تِلْكَ", "that", "tilke"))]),
 ("I travelled, I heard them and I wrote them.", "Yolculuk ettim, onları dinledim ve yazdım.",
  [V("سَافَرْتُ", "safara", "-", k="mtu"), V("سَمِعْتُهَا", "samia", "-", k="mtu", pre="wa", enc="هَا", encref=BK), V("كَتَبْتُهَا.", "kataba", "-", k="mtu", pre="wa", enc="هَا", encref=BK)]),
 ("The chief laughed.", "Reis güldü.", [V("ضَحِكَ", "dahika", pre="fa"), F("الْكَبِيرُ.", "kabir")]),
 ("He said: We took the writings from you, and you are left with no knowledge!", "Dedi ki: Yazıları senden aldık, sen de ilimsiz kaldın!",
  [Q(CH), V("أَخَذْنَا", "akhadha", "-", k="mna", cl=MAQUL), O("الْكُتُبَ", "kitab", g=["jam-taksir"]), JP("مِنْكَ،", "كَ", H("أَخَذَ", "took"), GZ), FROM(GH_, "وَبَقِيتَ", 3, {2: "!"})]),
 ("Then he gave a man an order, and the man gave al-Ghazālī the bag.", "Sonra bir adama emretti; adam da Gazzâlî'ye torbayı verdi.",
  [THUMMA(), V("أَمَرَ", "amara-command", CH), O("رَجُلًا،", "rajul"), V("أَعْطَى", "aata", ("«رَجُلًا»", "the man", "adam"), k="ma", pre="fa", g=["mafulayn"]), NM("الْغَزَّالِيَّ", "ghazali", "maful1"), n_("الْمِخْلَاةَ.", "mikhlat", "maful2")]),
 ("Al-Ghazālī said: This is a man God made to speak, to guide me.", "Gazzâlî dedi ki: Bu, Allah'ın bana yol göstermek için konuşturduğu bir adamdır.",
  [Q(), NM("الْغَزَّالِيُّ:", "ghazali", "fail"), D("mubt", note=MAQ()), K("رَجُلٌ", "rajul"), FROM(GH_, "أَنْطَقَهُ", 3, {2: "."})]),
 ("In his town, Ṭūs, he studied for three years.", "Memleketi Tûs'ta üç yıl okudu.",
  [J("فِي", "بَلَدِهِ", "balad", H("قَرَأَ", "studied"), pre="wa", enc="هِ", ref=GZ), NM("طُوسَ", "tus", "badal", "jarr", dipt="tanith", of=("بَلَدِهِ", "his town", "memleketi")), V("قَرَأَ", "qaraa", GZ), n_("ثَلَاثَ", "thalath", "zarf", "nasb", mudaf=True, note=(" — نَائِبٌ عَنْ ظَرْفِ الزَّمَانِ", " — a number standing for the adverb of time", " — zaman zarfının yerini tutan sayı")), I("سِنِينَ.", "sana", sign="bn")]),
 ("He learned by heart all that he had written.", "Yazdıklarının hepsini ezberledi.",
  [V("حَفِظَ", "hafiza", GZ, pre="wa"), O("كُلَّ", "kull", mudaf=True), MA_L("فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "mahallen mecrûr muzâfun ileyh", "in the seat of jarr, the second term"), V("كَتَبَهُ.", "kataba", GZ, enc="هُ", encref=("«مَا»", "«what»", "«mâ»"), cl=SILA_)]),
 ("After that no thief can take his knowledge from him!", "Bundan sonra hiçbir hırsız ilmini ondan alamaz!",
  [Z("بَعْدَ", "bada", H("يَأْخُذُ", "take"), pre="wa"), ISHARA_T("ذٰلِكَ", "dhalika", "فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "in the seat of jarr, the second term", "mahallen mecrûr muzâfun ileyh", built="الْفَتْحِ"), LA_NAFIYA(), V("يَأْخُذُ", "akhadha", k="u"), F("لِصٌّ", "liss"), O("عِلْمَهُ", "ilm", enc="هُ", ref=GZ), JP("مِنْهُ!", "هُ", H("يَأْخُذُ", "take"), GZ)]),
 ])

# ------------------------------------------------------------------------------------------------ Asad
AS = ("أَسَدٍ", "Asad", "Esed"); MU = ("مُحَمَّدِ بْنِ الْحَسَنِ", "Muḥammad ibn al-Ḥasan", "Muhammed b. el-Hasan"); WA = ("الْمَاءِ", "the water", "su"); PUR = ("الصُّرَّةِ", "the purse", "kese"); AS_ = "sabr-asad-wa-al-maa"
T1 = {"ar": "الْقِرَاءَةُ فِي اللَّيْلِ", "en": "Reading at Night", "tr": "Gece Okuması"}; T2 = {"ar": "ابْنُ سَبِيلٍ", "en": "A Traveller", "tr": "Yolcu"}
E["sabr-asad-wa-al-maa-sahl"] = dict(level=2, book=RN, where=("ج ١، ص ٢٥٨ (صَفْحَةُ الشَّامِلَةِ ٢٩٠)", "vol. 1, p. 258 (Shamela p. 290)", "c. 1, s. 258 (Şâmile s. 290)"), extra=PAIR(AS_, 2, ("٤٥", "45")),
 title={"ar": "أَسَدٌ فِي اللَّيْلِ", "en": "Asad's Nights", "tr": "Esed'in Geceleri"}, sub={"ar": "مَاءٌ عَلَى وَجْهِ النَّائِمِ", "en": "Water on a Sleeper's Face", "tr": "Uyuyanın Yüzüne Su"},
 changed=("in the first part of the book's account Asad tells it himself; we tell it of him, and make the talk shorter. We tell one night of the many. Where he slept in the house, and that the teacher lived on the upper storey, became «he came down to him». In the second part Asad's prayer for his teacher, the teacher's greeting and Asad's gladness at the purse are left out, and the message is shorter.",
          "kitapta olayı Esed kendisi anlatır; biz onu dışarıdan anlattık, konuşmaları kısalttık. Pek çok geceden birini anlattık. Evde nerede yattığı ve hocanın üst katta oturduğu «yanına inerdi» sözüyle geçildi. İkinci bölümde Esed'in hocasına duası, hocanın selâmı ve Esed'in keseye sevinmesi çıkarıldı, haber kısaltıldı."),
 here={"asad-furat": ("Asad — Asad ibn al-Furāt (d. 213 AH), who came from Qayrawān to learn", "Esed — ilim için Kayrevan'dan gelen Esed b. el-Furât (ö. 213)"), "muhammad": ("Muḥammad — Muḥammad ibn al-Ḥasan al-Shaybānī (d. 189 AH), the teacher", "Muhammed — hoca Muhammed b. el-Hasan eş-Şeybânî (ö. 189)"), "hasan-name": ("al-Ḥasan — a man's name", "el-Hasan — erkek adı"), "gharib": ("a stranger, far from home", "garip, gurbette olan"), "mal": ("money, goods", "mal, para"),
       "bata": ("to spend the night", "gecelemek"), "qadah": ("a cup", "tas, bardak"), "qaraa": ("to read", "okumak"), "tala-long": ("to be long", "uzamak"), "intabaha": ("to wake up", "uyanmak"), "sabil": ("way; water set out for anyone; ابْنُ سَبِيلٍ: a traveller", "yol; herkese verilen sebil suyu; ابْنُ سَبِيلٍ: yolcu"), "daqqa": ("to knock", "(kapıyı) çalmak"), "thaqil": ("heavy", "ağır"), "nafs": ("self (فِي نَفْسِهِ: to himself)", "kendi, nefis (فِي نَفْسِهِ: içinden)"), "dars": ("a lesson", "ders"), "qama": ("to get up", "kalkmak"), "wahda": ("alone", "tek başına"), "shaykh": ("a teacher", "hoca"), "rajul": ("man", "adam"), "faala": ("to do", "yapmak"), "bab": ("a door", "kapı"), "idha": ("(here) and there! — of surprise", "(burada) ansızın, bir de bakmış ki")},
 new={"rashsha": NV("رَشَّ", "ر ش ش", "I", "to sprinkle (water)", "(su) serpmek", 2)},
 verbs={"rashsha": SG.idgham(SG.entry(SG.BABS["nasara"][0] + " — مُضَاعَفٌ", SG.BABS["nasara"][1], "رَشّ", "رَاشّ", SG.mazi14("رَشّ", "رَشَش"), SG.mudari14("َ", "رُشّ", "رْشُش"),
        ["رُشَّ", "رُشَّا", "رُشُّوا", "رُشِّي", "رُشَّا", "اُرْشُشْنَ"], "يَرُشَّ", "يَرُشَّ", "تَرُشَّ", "مَرْشُوش", "رُشَّ", "يُرَشُّ",
        note="مُضَاعَفٌ: يَجِبُ فَكُّ الْإِدْغَامِ عِنْدَ اتِّصَالِ ضَمِيرِ الرَّفْعِ الْمُتَحَرِّكِ — رَشَشْتُ، يَرْشُشْنَ."))},
 C=[(T1, [
 ("Asad came to a teacher; his name was Muḥammad ibn al-Ḥasan.", "Esed bir hocaya geldi; hocanın adı Muhammed b. el-Hasan'dı.",
  [V("جَاءَ", "jaa"), NM("أَسَدٌ", "asad-furat", "fail"), J("إِلَى", "شَيْخٍ", "shaykh", H("جَاءَ", "came")), M("اسْمُهُ", "ism-name", enc="هُ", ref=("«شَيْخٍ»", "the teacher", "hoca")), NM("مُحَمَّدُ", "muhammad", "khabar", note=(" — وَحُذِفَ تَنْوِينُهُ لِوَصْفِهِ بِـ«ابْنٍ»، وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ نَعْتٌ لِـ«شَيْخٍ»", " — it loses its tanwin because «son of» describes it; the clause is an adjective of «a teacher», in the seat of jarr", " — «oğlu» ile vasıflandığı için tenvini düşer; cümle «hoca»nın na'tı, mahallen mecrûr")), *IBN_BN("raf", "الْحَسَنِ", "hasan-name", ("مُحَمَّدُ", "Muḥammad", "Muhammed"), pos="propn", p=".")]),
 ("He said: I am a stranger, and my money is little.", "Dedi ki: Ben garibim, param da az.",
  [Q(AS), P("أَنَا", "ana", AS, note=MAQ()), K("غَرِيبٌ،", "gharib"), M("مَالِي", "mal", pre="wa", enc="ي", ref=AS, sign="ya"), K("قَلِيلٌ.", "qalil")]),
 ("Your students are many. What shall I do?", "Talebelerin çok. Ne yapayım?",
  [M("طُلَّابُكَ", "talib", pre="wa", enc="كَ", ref=MU, g=["jam-taksir"]), K("كَثِيرٌ.", "kathir"), MADHA(), V("أَفْعَلُ؟", "faala", AS, k="u", hid="أَنَا")]),
 ("Muḥammad said: Hear with the people by day, and the night is for you alone.", "Muhammed dedi ki: Gündüz insanlarla birlikte dinle; gece ise yalnız senin.",
  [Q(), NM("مُحَمَّدٌ:", "muhammad", "fail"), V("اسْمَعْ", "samia", "-", k="amr", cl=MAQUL), Z("مَعَ", "maa", H("اسْمَعْ", "hear")), I("النَّاسِ", "nas"), J("فِي", "النَّهَارِ،", "nahar", H("اسْمَعْ", "hear")), M("اللَّيْلُ", "layl", pre="wa"), JP("لَكَ", "كَ", HK, AS), n_("وَحْدَكَ.", "wahda", "hal", enc="كَ", ref=AS)]),
 ("So Asad spent the night in Muḥammad's house.", "Esed de geceyi Muhammed'in evinde geçirdi.",
  [V("بَاتَ", "bata", pre="fa"), NM("أَسَدٌ", "asad-furat", "fail"), J("فِي", "بَيْتِ", "bayt", H("بَاتَ", "spent the night"), mudaf=True), NM("مُحَمَّدٍ.", "muhammad", "mi")]),
 ("In the night Muḥammad came down to him, and with him was a cup with water in it.", "Gece Muhammed onun yanına indi; yanında, içinde su olan bir tas vardı.",
  [J("فِي", "اللَّيْلِ", "layl", H("نَزَلَ", "came down"), pre="wa"), V("نَزَلَ", "nazala"), NM("مُحَمَّدٌ", "muhammad", "fail"), JP("إِلَيْهِ،", "هِ", H("نَزَلَ", "came down"), AS), Z("مَعَهُ", "maa", HKM, pre="wa", mudaf=False, enc="هُ", ref=MU), ML("قَدَحٌ", "qadah"), JP("فِيهِ", "هِ", HKM, ("الْقَدَحِ", "the cup", "tas")), ML("مَاءٌ.", "ma-water", note=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ نَعْتٌ لِـ«قَدَحٌ»", "; the clause is an adjective of «a cup», in the seat of raf'", "; cümle «tas»in na'tı, mahallen merfû"))]),
 ("He read to him, and the night grew long.", "Ona okudu; gece de uzadıkça uzadı.",
  [V("قَرَأَ", "qaraa", MU, pre="fa"), JP("لَهُ،", "هُ", H("قَرَأَ", "read"), AS), V("طَالَ", "tala-long", pre="wa"), F("اللَّيْلُ.", "layl")]),
 ("And Asad slept!", "Esed ise uyuyakaldı!", [V("نَامَ", "nama", pre="wa"), NM("أَسَدٌ!", "asad-furat", "fail")]),
 ("So Muḥammad took some of the water with his hand and sprinkled it on Asad's face.", "Bunun üzerine Muhammed eliyle sudan aldı ve onu Esed'in yüzüne serpti.",
  [V("أَخَذَ", "akhadha", pre="fa"), NM("مُحَمَّدٌ", "muhammad", "fail"), J("مِنَ", "الْمَاءِ", "ma-water", H("أَخَذَ", "took")), JF("bi", "يَدِهِ،", "yad", H("أَخَذَ", "took"), enc="هِ", ref=MU), V("رَشَّهُ", "rashsha", MU, pre="wa", enc="هُ", encref=WA), J("عَلَى", "وَجْهِ", "wajh", H("رَشَّ", "sprinkled"), mudaf=True), NM("أَسَدٍ.", "asad-furat", "mi")]),
 ("And Asad woke up!", "Esed de uyandı!", [V("انْتَبَهَ", "intabaha", pre="fa"), NM("أَسَدٌ!", "asad-furat", "fail")]),
 ("This was their way until Asad had heard all that he wanted.", "Esed istediği her şeyi dinleyinceye kadar hâlleri hep böyleydi.",
  [KANA("وَكَانَ", ism="after", pre=("wa",)), HADHA("فِي مَحَلِّ رَفْعٍ اسْمُ كَانَ", "in the seat of raf', the noun of kāna", "mahallen merfû, kâne'nin ismi"), KK("حَالَهُمَا", "hal-state", enc="هُمَا", ref=("أَسَدٍ وَمُحَمَّدٍ", "Asad and Muḥammad", "Esed ile Muhammed")), HATTA_IBT(), V("سَمِعَ", "samia"), NM("أَسَدٌ", "asad-furat", "fail"), O("كُلَّ", "kull", mudaf=True), MA_L("فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "mahallen mecrûr muzâfun ileyh", "in the seat of jarr, the second term"), V("أَرَادَ.", "arada", AS, cl=SILA_)]),
 ]), (T2, [
 ("One day Asad sat at the lesson, and a man shouted: Water, free for all!", "Bir gün Esed derste oturuyordu; bir adam «Sebil suyu!» diye seslendi.",
  [Z("يَوْمًا", "yawm", H("جَلَسَ", "sat"), pre="wa", mudaf=False), V("جَلَسَ", "jalasa"), NM("أَسَدٌ", "asad-furat", "fail"), J("فِي", "الدَّرْسِ،", "dars", H("جَلَسَ", "sat")), V("صَاحَ", "saha-shout", pre="fa"), F("رَجُلٌ:", "rajul"), M("الْمَاءُ", "ma-water", note=(" — وَالْجُمْلَةُ مَحْكِيَّةٌ بِـ«صَاحَ»", "; the clause is what the man shouted", "; cümle, adamın seslendiği sözdür")), JF("li", "السَّبِيلِ!", "sabil", HK)]),
 ("Asad got up and drank, then came back.", "Esed kalktı, içti, sonra geri döndü.", [V("قَامَ", "qama", pre="fa"), NM("أَسَدٌ", "asad-furat", "fail"), V("شَرِبَ،", "shariba", AS, pre="wa"), THUMMA(), V("رَجَعَ.", "rajaa", AS)]),
 ("Muḥammad said to him: You drank the wayfarers' water?", "Muhammed ona «Sebil suyunu mu içtin?» dedi.",
  [Q(), JP("لَهُ", "هُ", H("قَالَ", "said"), AS), NM("مُحَمَّدٌ:", "muhammad", "fail"), V("شَرِبْتَ", "shariba", "-", k="mta", cl=MAQUL), O("مَاءَ", "ma-water", mudaf=True), I("السَّبِيلِ؟", "sabil")]),
 ("Asad said: I am a traveller.", "Esed «Ben yolcuyum» dedi.", [Q(), NM("أَسَدٌ:", "asad-furat", "fail"), P("أَنَا", "ana", AS, note=MAQ()), K("ابْنُ", "ibn", mudaf=True), I("سَبِيلٍ.", "sabil")]),
 ("In the night Muḥammad's servant knocked at Asad's door.", "Gece Muhammed'in hizmetçisi Esed'in kapısını çaldı.",
  [J("فِي", "اللَّيْلِ", "layl", H("دَقَّ", "knocked"), pre="wa"), V("دَقَّ", "daqqa"), F("خَادِمُ", "khadim", mudaf=True), NM("مُحَمَّدٍ", "muhammad", "mi"), O("بَابَ", "bab", mudaf=True), NM("أَسَدٍ.", "asad-furat", "mi")]),
 ("The servant said: Muḥammad says: I did not know that you are a traveller.", "Hizmetçi dedi ki: Muhammed diyor ki: Yolcu olduğunu bilmiyordum.",
  [Q(), F("الْخَادِمُ:", "khadim"), V("يَقُولُ", "qala", k="u", cl=MAQUL), NM("مُحَمَّدٌ:", "muhammad", "fail"), MN(), V("عَرَفْتُ", "arafa", "-", k="mtu", cl=MAQUL), INNA_P("أَنَّكَ", "anna", enc="كَ", ref=AS, cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«عَرَفْتُ»", "; the maṣdar it makes is the object of «knew»", "; oluşan masdar «araftü»nün mef'ûlüdür")), n_("ابْنُ", "ibn", "khinna-anna", mudaf=True), I("سَبِيلٍ.", "sabil")]),
 ("Take this money!", "Bu parayı al!",
  [V("خُذْ", "akhadha", "-", k="amr", pre="fa-fas"), HADHA("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ", "in the seat of nasb, the object", "mahallen mansûb mef'ûlün bih"), B("الْمَالَ!", "mal", "nasb", ("هَذَا", "this", "hâzâ"))]),
 ("Then he gave him a heavy purse.", "Sonra ona ağır bir kese verdi.", [THUMMA(), V("أَعْطَاهُ", "aata", ("الْخَادِمِ", "the servant", "hizmetçi"), k="ma", enc="هُ", encref=AS, g=["mafulayn"]), n_("صُرَّةً", "surra", "maful2"), A("ثَقِيلَةً.", "thaqil", "nasb", ("صُرَّةً", "a purse", "kese"))]),
 ("Asad said to himself: These are dirhams.", "Esed içinden «Bunlar dirhemdir» dedi.", [Q(), NM("أَسَدٌ", "asad-furat", "fail"), NAFSIHI(AS), D("mubt", fem=True, note=MAQ()), K("دَرَاهِمُ.", "dirham", dipt="muntaha", g=["jam-taksir"])]),
 ("In his house he opened the purse, and in it were eighty dinars!", "Evinde keseyi açtı; içinde seksen dinar vardı!", [J("فِي", "بَيْتِهِ", "bayt", H("فَتَحَ", "opened"), pre="wa", enc="هِ", ref=AS), V("فَتَحَ", "fataha", AS), O("الصُّرَّةَ،", "surra"), FA_IDHA(), JP("فِيهَا", "هَا", HKM, PUR), ML("ثَمَانُونَ", "thamanun", sign="bn", g=["asma-al-adad-fil-kafiya"]), n_("دِينَارًا!", "dinar", "tamyiz")]),
 ])])

# ------------------------------------------------------------------------------------------------ Ibn Ṭāhir
IT = ("ابْنِ طَاهِرٍ", "Ibn Ṭāhir", "İbn Tâhir"); FR = ("الصَّدِيقِ", "the friend", "arkadaş"); AG = ("الْوَكِيلِ", "the agent", "vekil"); COIN = ("الدِّرْهَمِ", "the dirham", "dirhem"); AM = ("الْأَمِيرِ", "the governor", "vali")
def IBT(case, role, mark="", pre=()):
    """ابن طاهر in its case"""
    w = {"raf": "ابْنُ", "jarr": "ابْنِ", "nasb": "ابْنَ"}[case]
    return [n_(w, "ibn", role, case, mudaf=True, pre=pre), NM("طَاهِرٍ" + mark, "tahir-name", "mi")]
E["sabr-ibn-tahir-wa-al-dirham-sahl"] = dict(level=2, book=SY, where=("ج ١٩، ص ٣٦٧ (صَفْحَةُ الشَّامِلَةِ ١٢٠٦٣)", "vol. 19, p. 367 (Shamela p. 12063)", "c. 19, s. 367 (Şâmile s. 12063)"), extra=PAIR("sabr-ibn-tahir-wa-al-dirham", 6, ("١٣٩", "139")),
 title={"ar": "بَلَعَ الدِّرْهَمَ!", "en": "He Swallowed the Dirham!", "tr": "Yutulan Dirhem"}, sub={"ar": "حِبْرٌ أَمْ وَرَقٌ أَمْ خُبْزٌ؟", "en": "Ink, Paper or Bread?", "tr": "Mürekkep mi, Kâğıt mı, Ekmek mi?"},
 changed=("Ibn Ṭāhir tells it himself in the book; we tell it of him. The names of his teacher and of the governor are left out, and so is the oath the friend swore to make him speak; «one of the governor's agents» became «the governor's agent»; what the ten dirhams were worth is left out.",
          "kitapta olayı İbn Tâhir kendisi anlatır; biz onu dışarıdan anlattık. Hocasının ve valinin adları ile arkadaşının onu konuşturmak için ettiği yemin çıkarıldı; «valinin vekillerinden biri» «valinin vekili» oldu; on dirhemin kaç dinar ettiği de çıkarıldı."),
 new={"tahir-name": NP("طَاهِر", "Ṭāhir — Ibn Ṭāhir al-Maqdisī (d. 507 AH), a ḥadīth scholar", "Tâhir — hadis âlimi İbn Tâhir el-Makdisî (ö. 507)", 2)},
 here={"waraq": ("sheets, paper; leaves", "kâğıt; yaprak"), "tinnis": ("Tinnīs — a town on an island in Egypt", "Tinnîs — Mısır'da bir ada şehri"), "khayr": ("good; «nothing bad»", "hayır, iyilik; «hayırdır»"), "wakil": ("an agent, one who does a man's business", "vekil"), "amir": ("the governor of the town", "şehrin valisi, emîr"), "mia": ("a hundred", "yüz"), "akhbara": ("to tell", "haber vermek, anlatmak"), "mada": ("to pass", "geçmek"), "talaba": ("to seek", "istemek, peşinde olmak"), "salat": ("the prayer", "namaz"), "wadaa": ("to put", "koymak"), "wahid": ("one", "bir, tek"), "fam": ("mouth", "ağız"), "sanaa": ("to make", "yapmak"), "taam": ("food", "yemek")},
 S=[
 ("Ibn Ṭāhir was in Tinnīs, seeking knowledge.", "İbn Tâhir Tinnîs şehrindeydi, ilim öğreniyordu.",
  [KANA("كَانَ", ism="after"), IBT("raf", "ismk"), J("فِي", "تِنِّيسَ", "tinnis", H("يَطْلُبُ", "seeking"), pos="propn", dipt="tanith"), V("يَطْلُبُ", "talaba", IT, k="u", cl=KH_KANA), O("الْعِلْمَ.", "ilm")]),
 ("He had one dirham.", "Bir tek dirhemi vardı.",
  [KANA("وَكَانَ", ism="after", pre=("wa",)), Z("عِنْدَهُ", "inda", HKK, mudaf=False, enc="هُ", ref=IT), IK("دِرْهَمٌ", "dirham"), A("وَاحِدٌ.", "wahid", "raf", ("دِرْهَمٌ", "a dirham", "dirhem"))]),
 ("He wanted ink, paper and bread!", "Mürekkep, kâğıt ve ekmek istiyordu!",
  [V("أَرَادَ", "arada", IT, pre="wa"), O("حِبْرًا", "hibr"), T("وَرَقًا", "waraq", "nasb", ("حِبْرًا", "ink", "mürekkep")), T("خُبْزًا!", "khubz", "nasb", ("حِبْرًا", "ink", "mürekkep"))]),
 ("Three days passed, and he ate nothing.", "Üç gün geçti, hiçbir şey yemedi.", [V("مَضَتْ", "mada", pre="wa", k="mtd"), F("ثَلَاثَةُ", "thalatha", mudaf=True), I("أَيَّامٍ،", "yawm", g=["jam-taksir"]), MN(pre="wa"), V("أَكَلَ", "akala", IT), O("شَيْئًا.", "shay")]),
 ("On the fourth day he put the dirham in his mouth and went out to buy bread.", "Dördüncü gün dirhemi ağzına koydu ve ekmek almaya çıktı.",
  [J("فِي", "الْيَوْمِ", "yawm", H("وَضَعَ", "put"), pre="wa"), A("الرَّابِعِ", "rabi-fourth", "jarr", ("الْيَوْمِ", "the day", "gün")), V("وَضَعَ", "wadaa", IT), O("الدِّرْهَمَ", "dirham"), J("فِي", "فَمِهِ،", "fam", H("وَضَعَ", "put"), enc="هِ", ref=IT), V("خَرَجَ", "kharaja", IT, pre="wa"), VERB("لِيَشْتَرِيَ", "ishtara", "uslam", form="form-viii-verbs", g=["lam-taleel", "naqis-verbs"], hid="هُوَ", ref=IT, pre=("li-taleel",), cl=(" — وَاللَّامُ وَالْمَصْدَرُ الْمُؤَوَّلُ مُتَعَلِّقَانِ بِـ«خَرَجَ»", "; the lam and the maṣdar hang on «went out»", "; lâm ile masdar «harace»ye müteallik")), O("خُبْزًا.", "khubz")]),
 ("And he swallowed the dirham!", "Ve dirhemi yutuverdi!", [V("بَلَعَ", "balaa", IT, pre="fa"), O("الدِّرْهَمَ!", "dirham")]),
 ("And he laughed.", "Ve güldü.", [V("ضَحِكَ.", "dahika", IT, pre="fa")]),
 ("A friend saw him and said: Why are you laughing?", "Bir arkadaşı onu gördü ve «Niçin gülüyorsun?» dedi.",
  [V("رَآهُ", "raa", pre="wa", enc="هُ", encref=IT, k="ma"), F("صَدِيقٌ", "sadiq-friend"), Q(FR, pre="wa"), LIMADHA(), V("تَضْحَكُ؟", "dahika", IT, k="u", hid="أَنْتَ", cl=MAQUL)]),
 ("He said: Nothing bad. And he did not tell him, but in the end he told him.", "«Hayırdır» dedi, ona anlatmadı; ama sonunda anlattı.",
  [Q(IT), HADDUR("خَيْرٌ،", "khayr"), MN(pre="wa"), V("أَخْبَرَهُ،", "akhbara", IT, enc="هُ", encref=FR), THUMMA(), V("أَخْبَرَهُ.", "akhbara", IT, enc="هُ", encref=FR)]),
 ("So his friend took him to his house and made food for him.", "Bunun üzerine arkadaşı onu evine götürdü ve ona yemek yaptı.",
  [V("ذَهَبَ", "dhahaba", pre="fa"), JP("بِهِ", "هِ", H("ذَهَبَ", "took"), IT), F("صَدِيقُهُ", "sadiq-friend", enc="هُ", ref=IT), J("إِلَى", "بَيْتِهِ،", "bayt", H("ذَهَبَ", "took"), enc="هِ", ref=FR), V("صَنَعَ", "sanaa", FR, pre="wa"), JP("لَهُ", "هُ", H("صَنَعَ", "made"), IT), O("طَعَامًا.", "taam")]),
 ("Then they went out to the prayer, and the governor's agent met them.", "Sonra namaza çıktılar; valinin vekili onlara rastladı.",
  [THUMMA(), V("خَرَجَا", "kharaja", "-", k="mA"), J("إِلَى", "الصَّلَاةِ،", "salat", H("خَرَجَ", "went out")), V("لَقِيَهُمَا", "laqiya", pre="fa", enc="هُمَا", encref=("ابْنِ طَاهِرٍ وَصَدِيقِهِ", "Ibn Ṭāhir and his friend", "İbn Tâhir ile arkadaşı")), F("وَكِيلُ", "wakil", mudaf=True), I("الْأَمِيرِ.", "amir")]),
 ("The agent said: Where is Ibn Ṭāhir?", "Vekil «İbn Tâhir nerede?» dedi.", [Q(), F("الْوَكِيلُ:", "wakil"), AYNA(cl=MAQUL_N), IBT("raf", "mubtm", "؟")]),
 ("His friend said: This is he.", "Arkadaşı «İşte bu» dedi.",
  [Q(), F("صَدِيقُهُ:", "sadiq-friend", enc="هُ", ref=IT), P("هُوَ", "huwa", IT, note=MAQ()), HADHA("فِي مَحَلِّ رَفْعٍ خَبَرٌ", "in the seat of raf' as the khabar", "mahallen merfû haber", p=".")]),
 ("The agent said: The governor gives him ten dirhams every day, and I have forgotten for a month!", "Vekil dedi ki: Vali ona her gün on dirhem veriyor; ben ise bir aydır unuttum!",
  [Q(), F("الْوَكِيلُ:", "wakil"), M("الْأَمِيرُ", "amir", note=MAQ()), V("يُعْطِيهِ", "aata", AM, k="uy", enc="هِ", encref=IT, cl=KH_MUB_CL, g=["mafulayn"]), n_("كُلَّ", "kull", "zarf", mudaf=True, note=EVERY), I("يَوْمٍ", "yawm"), n_("عَشَرَةَ", "ashara", "maful2", mudaf=True, g=["asma-al-adad-fil-kafiya"]), I("دَرَاهِمَ،", "dirham", dipt="muntaha", g=["jam-taksir"]), V("نَسِيتُ", "nasiya", "-", k="mtu", pre="wa"), Z("شَهْرًا!", "shahr", H("نَسِيتُ", "forgot"), mudaf=False)]),
 ("So his friend took three hundred dirhams for him.", "Böylece arkadaşı onun için üç yüz dirhem aldı.",
  [V("أَخَذَ", "akhadha", pre="fa"), JP("لَهُ", "هُ", H("أَخَذَ", "took"), IT), F("صَدِيقُهُ", "sadiq-friend", enc="هُ", ref=IT), n_("ثَلَاثَ", "thalath", "maful", mudaf=True, g=["asma-al-adad-fil-kafiya"]), I("مِائَةِ", "mia", mudaf=True), I("دِرْهَمٍ.", "dirham")]),
 ])

if __name__ == "__main__":
    for slug in SET494["easy"]:
        if slug not in E or (len(sys.argv) > 1 and slug not in sys.argv[1:]): continue
        e = E[slug]; ch = e.get("C") or [(e["title"], e["S"])]; CH_ = [[SEN(k, en, tr, flat(ts)) for k, (en, tr, ts) in enumerate(S, 1)] for _, S in ch]; whole(CH_)
        finish377(slug, [t for t, _ in ch], CH_, e.get("new", {}), MANIF(slug, e), e.get("here"), e.get("verbs"))
