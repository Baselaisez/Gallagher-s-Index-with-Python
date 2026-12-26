"""Author content/samples/hadith-muallim-abu-rifaa-wa-al-kursi — he left his sermon to teach one stranger (v494-MUA).

RECEIVED TEXT, VERBATIM: Muslim, al-Ṣaḥīḥ (Shamela 1727), no. 876, 2:597: research/sources/hadith-muallim-abu-rifaa-wa-al-kursi-src.txt.
Run: python3 tools/authoring/author_muallim_abu_rifaa_wa_al_kursi.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from muallim494_common import *

SLUG = "hadith-muallim-abu-rifaa-wa-al-kursi"
AR = ("أَبِي رِفَاعَةَ", "Abū Rifāʿa", "Ebû Rifâa"); STR = ("الرَّجُلِ الْغَرِيبِ", "the stranger", "yabancı adam"); CHAIR = ("الْكُرْسِيِّ", "the chair", "kürsü")
TITLES = [{"ar": "رَجُلٌ غَرِيبٌ وَكُرْسِيٌّ", "en": "A Stranger and a Chair", "tr": "Bir Yabancı ve Bir Kürsü"}]
S1 = [
 SEN(1, "Abū Rifāʿa said: I came up to the Prophet (peace and blessings be upon him) while he was giving the sermon.", "Ebû Rifâa dedi ki: Peygamber'e (sallallâhu aleyhi ve sellem) vardım; hutbe okuyordu.",
 [QALA_AFTER(), NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True, g=["five-nouns"]), NAME("رِفَاعَةَ", "abu-rifaa", "mi", dipt="tanith", p=":"),
  VERB("انْتَهَيْتُ", "intaha", "mtu", form="form-viii-verbs", g=["naqis-verbs"], cl=MAQUL), PREPT("إِلَى", "ila", hg("انْتَهَيْتُ", "came up", "«intehaytü»ye")), NABI_N("majr", by="إِلَى"),
  HUWA("وَهُوَ", pre=("wa-hal",), ref=NABI, extra=HAL_WAW), VERB("يَخْطُبُ", "khataba-sermon", "u", hid="هُوَ", ref=NABI, cl=KH_MUBT, p=".")]),
 SEN(2, "He said: I said: «Messenger of God, here is a stranger.", "Dedi ki: «Ey Allah'ın Elçisi!» dedim, «yabancı bir adam;",
 [QALA_HID(AR, p=None), VERB("فَقُلْتُ", "qala", "mtu", g=["hollow-verbs"], pre=("fa",), cl=QALA_W, p=":"), YA_RASUL("!"),
  NOUN("رَجُلٌ", "rajul", "khmh", note=(" — تَقْدِيرُهُ: أَنَا، أَوْ: هَذَا", " — understood: «I am», or «here is»", " — takdiri: «ben» yahut «bu»"), g=["hadhf-wa-taqdir"]), NOUN("غَرِيبٌ", "gharib-stranger", "naat", "raf", of=("رَجُلٌ", "a man", "racülün"), p=".")]),
 SEN(3, "He has come to ask about his religion; he does not know what his religion is.»", "dinini sormaya geldi, dininin ne olduğunu bilmiyor.»",
 [VERB("جَاءَ", "jaa", "m", g=["hollow-verbs", "mahmuz-verbs"], hid="هُوَ", ref=STR, cl=NAAT_RAF), VERB("يَسْأَلُ", "saala", "u", g=["mahmuz-verbs"], hid="هُوَ", ref=STR, cl=HALCL),
  AN("عَنْ", hg("يَسْأَلُ", "ask", "«yes'elü»ye")), NOUN("دِينِهِ", "din", "majr", by="عَنْ", enc="هِ", ref=STR, p="."),
  LA_NAFIYA(), VERB("يَدْرِي", "dara", "uy", g=["naqis-verbs"], hid="هُوَ", ref=STR, note=(" — وَالْجُمْلَةُ بَعْدَهُ سَدَّتْ مَسَدَّ مَفْعُولَيْهِ", "; the question after it stands for its two objects", "; sonrasındaki soru cümlesi iki mef'ûlünün yerini tutar")),
  MA_WHAT(), NOUN("دِينُهُ", "din", "khabar", enc="هُ", ref=STR, p=".")]),
 SEN(4, "He said: Then God's Messenger (peace and blessings be upon him) turned to me", "Dedi ki: Allah'ın Elçisi (sallallâhu aleyhi ve sellem) bana yöneldi",
 [QALA_HID(AR, p=None), VERB("فَأَقْبَلَ", "aqbala", "m", form="form-iv-verbs", doer_after=True, pre=("fa",)), PRON_J("عَلَيَّ", "ala", "يَّ", hg("أَقْبَلَ", "turned", "«akbele»ye"), AR), RASUL("fail", p=".")]),
 SEN(5, "and left his sermon until he had come up to me.", "ve hutbesini bırakıp yanıma kadar geldi.",
 [VERB("وَتَرَكَ", "taraka", "m", hid="هُوَ", ref=NABI, pre=("wa",)), NOUN("خُطْبَتَهُ", "khutba", "maful", enc="هُ", ref=NABI),
  PART("حَتَّى", "hatta", "حَرْفُ غَايَةٍ وَابْتِدَاءٍ مَبْنِيٌّ عَلَى السُّكُونِ، وَمَا بَعْدَهُ جُمْلَةٌ مُسْتَأْنَفَةٌ لَا مَحَلَّ لَهَا.", "حَتَّى «until», here before a past verb: it marks the limit and opens a new clause, which has no seat.", "«Hattâ» — burada mâzî fiilden önce: gâyet ve ibtidâ harfi; sonrası isti'nâf cümlesidir, mahalli yoktur.", ["huruf-jarr"]),
  VERB("انْتَهَى", "intaha", "ma", form="form-viii-verbs", g=["naqis-verbs"], hid="هُوَ", ref=NABI), PRON_J("إِلَيَّ", "ila", "يَّ", hg("انْتَهَى", "came up", "«intehâ»ya"), AR)]),
 SEN(6, "A chair was brought; I thought its legs were of iron.", "Bir kürsü getirildi; ayaklarını demir sandım.",
 [VERB("فَأُتِيَ", "ata", "p", g=["naqis-verbs", "mahmuz-verbs", "naib-al-fail"], pre=("fa",)),
  NOUN("بِكُرْسِيٍّ", "kursi", "majr", pre=("bi",), note=(" — وَالْجَارُّ وَالْمَجْرُورُ فِي مَحَلِّ رَفْعٍ نَائِبُ فَاعِلٍ", "; the phrase stands as the deputy doer, in the seat of raf'", "; câr-mecrûr nâib-i fâil olarak mahallen merfû"), g=["naib-al-fail"], p="،"),
  VERB("حَسِبْتُ", "hasiba", "mtu", g=["mafulayn"], cl=NAAT_JARR), NOUN("قَوَائِمَهُ", "qaima-leg", "maful", enc="هُ", ref=CHAIR, g=["jam-taksir"], note=(" — وَهُوَ الْمَفْعُولُ الْأَوَّلُ", "; this is the first object", "; birinci mef'ûldür")), NOUN("حَدِيدًا", "hadid", "maful2", p=".")]),
 SEN(7, "He said: God's Messenger (peace and blessings be upon him) sat down on it", "Dedi ki: Allah'ın Elçisi (sallallâhu aleyhi ve sellem) onun üzerine oturdu",
 [QALA_HID(AR, p=None), VERB("فَقَعَدَ", "qaada", "m", doer_after=True, pre=("fa",)), PRON_J("عَلَيْهِ", "ala", "هِ", hg("قَعَدَ", "sat down", "«kaade»ye"), CHAIR), RASUL("fail", p=".")]),
 SEN(8, "and began to teach me of what God had taught him.", "ve Allah'ın ona öğrettiklerinden bana öğretmeye başladı.",
 [VERB("وَجَعَلَ", "jaala", "m", g=["afal-al-muqaraba"], hid="هُوَ", ref=NABI, note=("، مِنْ أَفْعَالِ الشُّرُوعِ", "; here a verb of beginning", "; burada başlama fiillerindendir"), pre=("wa",)),
  VERB("يُعَلِّمُنِي", "allama", "u", form="form-ii-verbs", enc="نِي", encref=AR, hid="هُوَ", ref=NABI, note=WIQAYA, cl=KH_FIL), MIMMA_OF(hg("يُعَلِّمُ", "teach", "«yuallimü»ye")),
  VERB("عَلَّمَهُ", "allama", "m", form="form-ii-verbs", enc="هُ", encref=NABI, doer_after=True, note=("، وَالْمَفْعُولُ الثَّانِي عَائِدٌ مَحْذُوفٌ: عَلَّمَهُ إِيَّاهُ", "; its second object, the pronoun that goes back to «what», is left out", "; ikinci mef'ûlü olan âid zamiri mahzûftur"), cl=SILA_), ALLAH_FAIL(".")]),
 SEN(9, "Then he went back to his sermon and completed the end of it.", "Sonra hutbesine döndü ve sonunu tamamladı.",
 [THUMMA(), VERB("أَتَى", "ata", "ma", g=["naqis-verbs", "mahmuz-verbs"], hid="هُوَ", ref=NABI), NOUN("خُطْبَتَهُ", "khutba", "maful", enc="هُ", ref=NABI),
  VERB("فَأَتَمَّ", "atamma", "m", form="form-iv-verbs", g=["doubled-verbs"], hid="هُوَ", ref=NABI, pre=("fa",)), NOUN("آخِرَهَا", "akhir", "maful", enc="هَا", ref=("الْخُطْبَةِ", "the sermon", "hutbe"), p=".")]),
]
NEW = {
 "abu-rifaa": NP("رِفَاعَة", "Rifāʿa — in «Abū Rifāʿa» al-ʿAdawī, the Companion who tells this", "Rifâa — olayı anlatan sahâbî «Ebû Rifâa» el-Adevî'nin künyesinde geçer", level=3),
 "qaima-leg": NN("قَائِمَة", "ق و م", "a leg (of a chair, a table, an animal); pl. قَوَائِم", "(kürsünün, masanın, hayvanın) ayağı; ç. قَوَائِم", level=4, plural="قَوَائِم"),
}
GLOSS_HERE = {"intaha": ("انْتَهَى إِلَيْهِ: to come up to, to reach", "انْتَهَى إِلَيْهِ: yanına varmak, ulaşmak"), "khataba-sermon": ("to give a sermon", "hutbe okumak"), "kursi": ("a chair, a seat", "kürsü, sandalye"),
              "qaada": ("to sit, to sit down", "oturmak"), "aqbala": ("أَقْبَلَ عَلَيْهِ: to turn to someone", "أَقْبَلَ عَلَيْهِ: birine yönelmek"), "rajul": ("a man", "adam"), "gharib-stranger": ("a stranger, one from another land", "yabancı, garip"),
              "jaala": ("(with a present verb) to begin", "(muzâri ile) başlamak"), "ata": ("to come, to go to; أُتِيَ بِهِ: it was brought", "gelmek, varmak; أُتِيَ بِهِ: getirildi"), "atamma": ("to complete", "tamamlamak"), "akhir": ("the end, the last part", "son, son kısım"), "jaa": ("to come", "gelmek"), "dara": ("to know", "bilmek")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "تَرَكَ النَّبِيُّ ﷺ خُطْبَتَهُ لِيُعَلِّمَ رَجُلًا وَاحِدًا", "en": "The Prophet ﷺ left his sermon to teach one man", "tr": "Peygamber ﷺ tek bir adama öğretmek için hutbesini bıraktı"},
    "muslim", ("رَقْمُ ٨٧٦، ج ٢ ص ٥٩٧", "no. 876, 2:597", "no. 876, 2:597"),
    ("مِنْ «قَالَ أَبُو رِفَاعَةَ» إِلَى «فَأَتَمَّ آخِرَهَا»", "from «قال أبو رفاعة» to «فأتم آخرها»", "«قال أبو رفاعة»dan «فأتم آخرها»ya kadar"), vow="full",
    left=("قَبْلَهُ إِسْنَادُهُ إِلَى حُمَيْدِ بْنِ هِلَالٍ، وَهُوَ الرَّاوِي عَنْ أَبِي رِفَاعَةَ", "before it stands its chain, down to Ḥumayd ibn Hilāl, who tells it from Abū Rifāʿa", "öncesinde, onu Ebû Rifâa'dan nakleden Humeyd b. Hilâl'e kadar isnadı durur"),
    extra=ADD(SIGN_, SOUND("رَوَاهُ مُسْلِمٌ فِي صَحِيحِهِ، فِي بَابِ حَدِيثِ التَّعْلِيمِ فِي الْخُطْبَةِ", "in Muslim's Ṣaḥīḥ, in the chapter on teaching during the sermon", "Müslim'in Sahîh'indedir; hutbede öğretme bâbında"),
              SERIES("فِي كَلَامِهِ عَلَى تَوَاضُعِ النَّبِيِّ ﷺ لِلْمُتَعَلِّمِ وَالسَّائِلِ", "where he speaks of the humility of the Prophet ﷺ towards the learner and the asker", "Peygamber ﷺ'in öğrenene ve sorana karşı tevazuunu anlattığı yerdedir")),
    hoca=[("the report does not say what was taught, and we do not say it either", "haber ne öğretildiğini söylemez; biz de söylemedik"),
          ("«رَجُلٌ غَرِيبٌ» is taken as the khabar of an omitted mubtadaʾ: Abū Rifāʿa speaks of himself as «a man»", "«رَجُلٌ غَرِيبٌ» mahzûf mübtedânın haberi sayıldı: Ebû Rifâa kendinden «bir adam» diye söz eder"),
          ("«حَسِبْتُ» may also mean «I reckoned», the narrator being unsure what the legs were made of", "«حَسِبْتُ», râvinin ayakların neden yapıldığından emin olmadığını da gösterebilir")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE)
