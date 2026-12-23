"""Author content/samples/mathal-atma-min-ashab — «أَطْمَعُ مِنْ أَشْعَبَ», the man who believed his own lie (v376-STO).

RECEIVED TEXT, VERBATIM: al-Maydānī, Majmaʿ al-amthāl (Shamela 12929), 1:439 § 2333 (Shamela p. 2394); two slips of the e-text corrected against
al-Mufaḍḍal ibn Salama's al-Fākhir (Shamela 9236, p. 104): research/sources/mathal-atma-min-ashab-src.txt and -witness.txt.
Run: python3 tools/authoring/author_mathal_atma_min_ashab.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "mathal-atma-min-ashab"
ASH = ("أَشْعَبَ", "Ashʿab", "Eş'ab"); AU = ("أَبِي عُبَيْدَةَ", "Abū ʿUbayda", "Ebû Ubeyde"); BOYS = ("الْغِلْمَانِ", "the boys", "çocuklar"); FEAST = ("الْعُرْسِ", "the wedding", "düğün")
TITLES = [{"ar": "أَطْمَعُ مِنْ أَشْعَبَ", "en": "Greedier than Ashʿab", "tr": "Eş'ab'dan Tamahkâr"}]
S1 = [
 SEN(1, "He is a man of the people of Medina, called Ashʿab the Greedy.", "O, Medine halkından, Tamahkâr Eş'ab denilen bir adamdır.",
 [HUWA("هُوَ", ref=ASH), NOUN("رَجُلٌ", "rajul", "khabar"), PREPT("مِنْ", "min", KHM("نَعْتٍ لِـ«رَجُلٌ»", "adjective of «a man»", "«racülün»ün na'tına")), NOUN("أَهْلِ", "ahl", "majr", by="مِنْ", mudaf=True), NOUN("الْمَدِينَةِ", "madina", "mi"),
  VERB("يُقَالُ", "qala", "pu", g=["hollow-verbs", "naib-al-fail"], doer_after=True, cl=NAAT_RAF), PRON_J("لَهُ", "li", "هُ", hg("يُقَالُ", "called", "«yukālü»ye"), ref=ASH, p=":"),
  NAME("أَشْعَبُ", "ashab", "naib", dipt="wazn", note=(" — حُكِيَ لَفْظُهُ", " — the name as it is said", " — ismin lafzı nakledilmiştir")), NOUN("الطَّمَّاعُ", "tammaa", "naat", "raf", of=("أَشْعَبُ", "Ashʿab", "Eş'ab"), p=".")]),
 SEN(2, "He is Ashʿab ibn Jubayr, the freedman of ʿAbd Allāh ibn al-Zubayr, and his kunya is Abū al-ʿAlāʾ.", "O, Abdullah b. Zübeyr'in azatlısı Eş'ab b. Cübeyr'dir; künyesi Ebü'l-Alâ'dır.",
 [HUWA("وَهُوَ", pre=("wa",), ref=ASH), NAME("أَشْعَبُ", "ashab", "khabar", dipt="wazn"), BN("raf", ASH), NAME("جُبَيْرٍ", "jubayr", "mi"), NOUN("مَوْلَى", "mawla", "naat", "raf", sign="maq", mudaf=True, of=("أَشْعَبُ", "Ashʿab", "Eş'ab")), NOUN("عَبْدِ", "abd", "mi", mudaf=True), ALLAH_MI(),
  BN("jarr", ("عَبْدِ اللَّهِ", "ʿAbd Allāh", "Abdullah")), NAME("الزُّبَيْرِ", "zubayr", "mi", p="،"), NOUN("وَكُنْيَتُهُ", "kunya", "mubt", enc="هُ", ref=ASH, pre=("wa",)), NOUN("أَبُو", "ab", "khabar", sign="5", mudaf=True), NAME("الْعَلَاءِ", "ala-name", "mi", p=".")]),
 SEN(3, "Abū al-Samrāʾ asked Abū ʿUbayda about his greed, and he said:", "Ebü's-Semrâ, Ebû Ubeyde'ye onun tamahını sordu; o da dedi ki:",
 [VERB("سَأَلَ", "saala", "m", g=["mahmuz-verbs"], doer_after=True), NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("السَّمْرَاءِ", "samra-name", "mi"), NOUN("أَبَا", "ab", "maful", sign="5", mudaf=True), NAME("عُبَيْدَةَ", "ubayda", "mi", dipt="tanith"),
  AN(hang=hg("سَأَلَ", "asked", "«seele»ye")), NOUN("طَمَعِهِ", "tama", "majr", by="عَنْ", enc="هِ", ref=ASH, p="،"), QALA_HID(AU, pre=("fa",))]),
 SEN(4, "One day some boys of Medina gathered round him, teasing him;", "Bir gün Medine çocuklarından bazıları etrafına toplanıp ona takıldılar;",
 [VERB("اجْتَمَعَ", "ijtamaa", "m", form="form-viii-verbs", doer_after=True, cl=MAQUL), PRON_J("عَلَيْهِ", "ala", "هِ", hg("اجْتَمَعَ", "gathered", "«ictemea»ya"), ref=ASH), NOUN("يَوْمًا", "yawm", "zarf", note=(" — ظَرْفُ زَمَانٍ مُتَعَلِّقٌ بِـ«اجْتَمَعَ»", " — of time; it hangs on «gathered»", " — zaman zarfı; «ictemea»ya müteallik")), NOUN("غِلْمَانٌ", "ghulam", "fail"),
  PREPT("مِنْ", "min", KHM("نَعْتٍ لِـ«غِلْمَانٌ»", "adjective of «boys»", "«ğılmânün»ün na'tına")), NOUN("غِلْمَانِ", "ghulam", "majr", by="مِنْ", mudaf=True), NOUN("الْمَدِينَةِ", "madina", "mi"),
  VERB("يُعَابِثُونَهُ", "aabatha", "u5", form="form-iii-verbs", g=["afal-khamsa"], enc="هُ", encref=ASH, cl=HALCL, p="،")]),
 SEN(5, "he was a joker, a wit and a singer; and the boys annoyed him.", "şakacı, nüktedan ve şarkıcı biriydi; çocuklar onu rahatsız etti.",
 [KANA("وَكَانَ", "m", ism=("هُوَ", ASH), pre=("wa-isti",)), NOUN("مَزَّاحًا", "mazzah", "khk"), NOUN("ظَرِيفًا", "zarif", "khk", note=(" — وَهُوَ خَبَرٌ ثَانٍ", " — a second predicate", " — ikinci haber")), NOUN("مُغَنِّيًا", "mughanni", "khk", note=(" — وَهُوَ خَبَرٌ ثَالِثٌ", " — a third predicate", " — üçüncü haber"), p="،"),
  VERB("فَآذَاهُ", "adha-verb", "ma", g=["naqis-verbs", "mahmuz-verbs"], form="form-iv-verbs", enc="هُ", encref=ASH, doer_after=True, pre=("fa",)), NOUN("الْغِلْمَةُ", "ghilma", "fail", p=".")]),
 SEN(6, "So he said to them: «There is a wedding in the house of so-and-so's family; go off there, it will do you more good.»", "O da onlara: «Falan oğullarının evinde düğün var; oraya gidin, sizin için daha faydalıdır» dedi.",
 [QALA_HID(ASH, p=None, pre=("fa",)), PRON_J("لَهُمْ", "li", "هُمْ", hg("قَالَ", "said", "«kâle»ye"), ref=BOYS, p=":"), INNA_P("إِنَّ", "inna", cl=MAQUL_N), PREPT("فِي", "fi", KHM("خَبَرِ إِنَّ مُقَدَّمٍ", "predicate of إِنَّ, placed first", "inne'nin öne alınmış haberine")), NOUN("دَارِ", "dar", "majr", by="فِي", mudaf=True),
  tok("بَنِي", "ibn", "noun", ["idafa-definiteness"], "مُضَافٌ إِلَيْهِ مَجْرُورٌ بِالْيَاءِ لِأَنَّهُ مُلْحَقٌ بِجَمْعِ الْمُذَكَّرِ السَّالِمِ، وَحُذِفَتْ نُونُهُ لِلْإِضَافَةِ، مُضَافٌ.", "The second term, in jarr by the ya: it is treated as a sound masculine plural, and its nūn falls in the iḍāfa; annexed.", "Muzâfun ileyh; cem'-i müzekker sâlime mülhak olduğundan yâ ile mecrûr, nûnu izâfetle düşmüş; muzâf."), NOUN("فُلَانٍ", "fulan", "mi"), NOUN("عُرْسًا", "urs", "isminnam", p="،"),
  VERB("فَانْطَلِقُوا", "intalaqa", "amrw", form="form-vii-verbs", g=["imperative-amr"], pre=("fa",)), PREPT("إِلَى", "ila", hg("انْطَلِقُوا", "go off", "«intalikū»ya")),
  tok("ثَمَّ", "thamma-place", "noun", ["maful-fih", "huruf-jarr"], "اسْمُ إِشَارَةٍ لِلْمَكَانِ الْبَعِيدِ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ جَرٍّ بِـ«إِلَى».", "«there», a demonstrative of the far place, built on the fatḥa, in the seat of jarr after إِلَى.", "«Orası», uzak mekân işaret ismi, fetha üzere mebnî, «ilâ» ile mahallen mecrûr."),
  HUWA("فَهُوَ", pre=("fa-isti",), ref=FEAST), NOUN("أَنْفَعُ", "anfa", "khabar", note=("، غَيْرُ مُنَوَّنٍ لِلْوَصْفِيَّةِ وَوَزْنِ الْفِعْلِ", " — no tanwin: an adjective on a verb's pattern", " — tenvinsiz: fiil vezninde vasıf")), PRON_J("لَكُمْ", "li", "كُمْ", hg("أَنْفَعُ", "more good", "«enfau»ya"), ref=BOYS, p=".")]),
 SEN(7, "They went off and left him.", "Onu bırakıp gittiler.",
 [VERB("فَانْطَلَقُوا", "intalaqa", "mw", form="form-vii-verbs", pre=("fa",)), VERB("وَتَرَكُوهُ", "taraka", "mw", enc="هُ", encref=ASH, pre=("wa",), p=".")]),
 SEN(8, "When they had gone he said: «Perhaps what I said about that is true!»", "Onlar gidince: «Belki de bu konuda söylediğim doğrudur!» dedi.",
 [LAMMA(), VERB("مَضَوْا", "mada", "mwa", g=["naqis-verbs"], cl=LAMMA_SHART), VERB("قَالَ", "qala", "m", g=["hollow-verbs"], hid="هُوَ", ref=ASH, cl=JAWAB_LAMMA, p=":"), INNA_P("لَعَلَّ", "laalla", cl=MAQUL_N),
  PART("الَّذِي", "alladhi", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ اسْمُ لَعَلَّ.", "A relative, «what», built, in the seat of nasb as the noun of لَعَلَّ.", "İsm-i mevsûl, mebnî, mahallen mansûb «lealle»nin ismi.", ["ism-mawsul", "inna-wa-akhawatuha"], pos="pron"),
  VERB("قُلْتُ", "qala", "mtu", g=["hollow-verbs"], note=("، وَالْعَائِدُ مَحْذُوفٌ (قُلْتُهُ)", "; the pronoun that returns to «what» is left out (I said it)", "; mevsûle dönen zamir mahzûftur («onu söyledim»)"), cl=SILA_), PREPT("مِنْ", "min", hg("قُلْتُ", "said", "«kultü»ye")), ISHARA_T("ذَلِكَ", "dhalika", "فِي مَحَلِّ جَرٍّ بِـ«مِنْ»، وَاللَّامُ لِلْبُعْدِ، وَالْكَافُ لِلْخِطَابِ", "in the seat of jarr after مِنْ", "«min» ile mahallen mecrûr"),
  NOUN("حَقٌّ", "haqq", "khabar", note=(" (خَبَرُ لَعَلَّ)", " (of لَعَلَّ)", " («lealle»nin haberi)"), g=["inna-wa-akhawatuha"], p=".")]),
 SEN(9, "So he went after them towards the place, and found nothing;", "Bunun üzerine arkalarından oraya doğru gitti, ama hiçbir şey bulamadı;",
 [VERB("فَمَضَى", "mada", "ma", g=["naqis-verbs"], hid="هُوَ", ref=ASH, pre=("fa",)), PREPT("فِي", "fi", hg("مَضَى", "went", "«medâ»ya")), NOUN("أَثَرِهِمْ", "athar", "majr", by="فِي", enc="هِمْ", ref=BOYS), NOUN("نَحْوَ", "nahw", "zarf", mudaf=True, note=(" — ظَرْفُ مَكَانٍ مُتَعَلِّقٌ بِـ«مَضَى»", " — of place; it hangs on «went»", " — mekân zarfı; «medâ»ya müteallik")), NOUN("الْمَوْضِعِ", "mawdi", "mi", p="،"),
  LAM_J(pre=("fa",)), VERB("يَجِدْ", "wajada", "uj", g=["mithal-verbs"], hid="هُوَ", ref=ASH), NOUN("شَيْئًا", "shay", "maful", p="،")]),
 SEN(10, "and the boys caught him there and annoyed him again.", "çocuklar onu orada yakalayıp yine rahatsız ettiler.",
 [VERB("وَظَفِرَ", "zafira", "m", doer_after=True, pre=("wa",)), PRON_J("بِهِ", "bi", "هِ", hg("ظَفِرَ", "caught", "«zafire»ye"), ref=ASH), NOUN("الْغِلْمَانُ", "ghulam", "fail"),
  tok("هُنَاكَ", "hunaka", "noun", ["maful-fih"], "اسْمُ إِشَارَةٍ لِلْمَكَانِ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ ظَرْفُ مَكَانٍ، مُتَعَلِّقٌ بِـ«ظَفِرَ».", "«there», a demonstrative of place, built, in the seat of nasb as an adverb; it hangs on «caught».", "«Orada», mekân işaret ismi, mebnî, zarf olarak mahallen mansûb; «zafire»ye müteallik."),
  VERB("فَآذَوْهُ", "adha-verb", "mwa", g=["naqis-verbs", "mahmuz-verbs"], form="form-iv-verbs", enc="هُ", encref=ASH, pre=("fa",), p=".")]),
]
NEW = {
 "ashab": NP("أَشْعَب", "Ashʿab — a wit and singer of Medina (d. 154 AH), whose greed became a proverb", "Eş'ab — tamahı darbımesel olan Medineli nüktedan ve şarkıcı (ö. 154)", level=2),
 "tammaa": NN("طَمَّاع", "ط م ع", "very greedy, always hoping for more", "çok tamahkâr", level=3),
 "samra-name": NP("السَّمْرَاء", "al-Samrāʾ — in the kunya «Abū al-Samrāʾ», the man who asks", "es-Semrâ — soruyu soranın künyesi «Ebü's-Semrâ»da", level=3),
 "aabatha": NV("عَابَثَ", "ع ب ث", "III", "to tease, to play about with", "takılmak, şakalaşıp uğraşmak", level=4),
 "mazzah": NN("مَزَّاح", "م ز ح", "a great joker", "çok şakacı", level=3),
 "mughanni": NN("مُغَنٍّ", "غ ن ي", "a singer", "şarkıcı", level=3),
 "ghilma": NN("غِلْمَة", "غ ل م", "boys (a plural of غُلَام)", "çocuklar, oğlanlar («ğulâm»ın bir çoğulu)", level=3),
 "urs": NN("عُرْس", "ع ر س", "a wedding, a wedding feast", "düğün, düğün yemeği", level=2),
 "thamma-place": NN("ثَمَّ", "ث م م", "there (the far place)", "orası, orada (uzak yer)", level=3),
}
V_NEW = {"aabatha": SG.derived(SG.B3, SG.W3, "ُ", "عَابَث", "عَابِث", "عَابِث", "مُعَابَثَة", "مُعَابِث", "مُعَابَث", "عُوبِثَ", "يُعَابَثُ", "عَابَثَهُ: لَاعَبَهُ وَهَازَلَهُ.")}
GLOSS_HERE = {"rajul": ("a man", "adam"), "jubayr": ("Jubayr — here the father of Ashʿab", "Cübeyr — burada Eş'ab'ın babası"), "mawla": ("a freedman, a client", "azatlı, mevlâ"), "zubayr": ("al-Zubayr — in «ʿAbd Allāh ibn al-Zubayr», the Companion", "Zübeyr — sahâbî «Abdullah b. Zübeyr» adında"), "ala-name": ("al-ʿAlāʾ — in the kunya «Abū al-ʿAlāʾ», Ashʿab's", "el-Alâ — Eş'ab'ın künyesi «Ebü'l-Alâ»da"),
              "ubayda": ("ʿUbayda — in «Abū ʿUbayda» Maʿmar ibn al-Muthannā (d. c. 209 AH), scholar of the Arabs' language and tales", "Ubeyde — «Ebû Ubeyde» Ma'mer b. Müsennâ (ö. y. 209), Arap dili ve haberleri âlimi"), "ghulam": ("a boy (pl. غِلْمَان)", "çocuk, oğlan (ç. غِلْمَان)"), "zarif": ("witty", "nüktedan"),
              "mada": ("to go on, to go away", "gitmek, geçip gitmek"), "zafira": ("to catch, to get hold of", "yakalamak, ele geçirmek"), "athar": ("a track (فِي أَثَرِهِمْ: after them)", "iz («fî eserihim»: arkalarından)"), "nahw": ("towards", "-e doğru"), "adha-verb": ("to annoy, to hurt", "rahatsız etmek, incitmek"), "madina": ("the city — al-Madīna, Medina", "şehir — el-Medîne, Medine"), "ahl": ("the people of", "halkı"), "dar": ("a house", "ev")}
CHAPS = [S1]
CORR = [("وكتنه", "وَكُنْيَتُهُ"), ("فهوا", "فَهُوَ")]
CHANGED = [("فآذِوْه", "فَآذَوْهُ")]
MANIFEST = manifest376(SLUG, 4, TITLES[0],
    {"ar": "يُقَالُ لِمَنْ يُصَدِّقُ كُلَّ شَيْءٍ طَمَعًا", "en": "Said of a person whose greed makes him believe anything", "tr": "Tamahı yüzünden her şeye inanan kimse için söylenir"},
    "maydani", ("١/٤٣٩، الْمَثَلُ ٢٣٣٣ (صَفْحَةُ الشَّامِلَةِ ٢٣٩٤)", "1:439, proverb 2333 (Shamela p. 2394)", "1:439, 2333. mesel (Şâmile s. 2394)"),
    ("مِنْ «هُوَ رَجُلٌ مِنْ أَهْلِ الْمَدِينَةِ» إِلَى «هُنَاكَ فَآذَوْهُ»", "the first tale of the entry, from «هو رجل من أهل المدينة» to «وظفر به الغلمان هناك فآذوه»", "maddenin ilk hikâyesi, «هو رجل من أهل المدينة»den «وظفر به الغلمان هناك فآذوه»ye kadar"),
    corrections=CORR, witness=("«الْفَاخِرُ» لِلْمُفَضَّلِ بْنِ سَلَمَةَ (الشَّامِلَةُ ٩٢٣٦، ص ١٠٤): «وكنية أشعب أبو العلاء» وَ«فهو أنفع لكم»", "al-Mufaḍḍal ibn Salama's al-Fākhir (Shamela 9236, p. 104), which tells the same tale: «وكنية أشعب أبو العلاء», «فهو أنفع لكم»", "aynı hikâyeyi anlatan el-Mufaddal b. Seleme'nin «el-Fâhir»i (Şâmile 9236, s. 104): «وكنية أشعب أبو العلاء», «فهو أنفع لكم»"),
    changed=[("فآذِوْه", "فَآذَوْهُ")], left=("بَعْدَهُ فِي الْمَادَّةِ أَخْبَارٌ أُخَرُ لِأَشْعَبَ لَمْ نَنْقُلْهَا", "more tales of Ashʿab follow in the entry and are not taken", "maddede ardından Eş'ab'ın başka hikâyeleri gelir; alınmadı"),
    said=("of a person whose greed makes him believe anything.", "tamahı yüzünden her şeye inanan kimse için."),
    hoca=[("«إِلَى ثَمَّ»: the grammarians let «ثَمَّ» follow only «مِنْ» and «إِلَى»; read so", "«إِلَى ثَمَّ»: nahivciler «ثَمَّ»nin önüne yalnız «min» ve «ilâ»nın gelmesine izin verir; böyle okundu"),
          ("«مَوْلَى» after «أَشْعَبُ بْنُ جُبَيْرٍ» read in raf' as an adjective of Ashʿab", "«أَشْعَبُ بْنُ جُبَيْرٍ»den sonraki «مَوْلَى» Eş'ab'ın na'tı olarak merfû okundu")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW, CORR=CORR, CHANGED=CHANGED)
