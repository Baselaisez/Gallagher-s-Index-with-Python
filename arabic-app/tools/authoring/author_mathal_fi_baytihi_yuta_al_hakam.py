"""Author content/samples/mathal-fi-baytihi-yuta-al-hakam — «فِي بَيْتِهِ يُؤْتَى الْحَكَمُ», the hare, the fox and the lizard judge (v376-STO).

RECEIVED TEXT, VERBATIM: al-Maydānī, Majmaʿ al-amthāl (Shamela 12929), 2:72 § 2742 (Shamela p. 2818); one correction against al-Mufaḍḍal ibn Salama's
al-Fākhir (Shamela 9236, p. 76): research/sources/mathal-fi-baytihi-yuta-al-hakam-src.txt and -witness.txt.
Run: python3 tools/authoring/author_mathal_fi_baytihi_yuta_al_hakam.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "mathal-fi-baytihi-yuta-al-hakam"
HARE = ("الْأَرْنَبِ", "the hare", "tavşan"); FOX = ("الثَّعْلَبِ", "the fox", "tilki"); DB = ("الضَّبِّ", "the lizard", "keler"); FR = ("الثَّمَرَةِ", "the fruit", "meyve"); TWO = ("الْأَرْنَبِ وَالثَّعْلَبِ", "the hare and the fox", "tavşan ile tilki")
TITLES = [{"ar": "فِي بَيْتِهِ يُؤْتَى الْحَكَمُ", "en": "One Goes to the Judge's House", "tr": "Hakemin Ayağına Gidilir"}]
Q = lambda ref=DB: QALA_HID(ref)
def SHE(): return QALAT_HID(HARE)
S1 = [
 SEN(1, "This is one of the things the Arabs told from the mouths of the beasts.", "Bu, Arapların hayvanların dilinden anlattıklarındandır.",
 [HADHA("فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ", "in the seat of raf' as the mubtadaʾ", "mahallen merfû mübtedâ", g=["mubtada-khabar"]),
  tok("مِمَّا", "min", "prep", ["huruf-jarr", "ism-mawsul"], "مِنْ حَرْفُ جَرٍّ، وَمَا اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرِ الْمُبْتَدَأِ.", "«of what» — مِنْ, a jarr letter, with the relative مَا in the seat of jarr; the phrase hangs on the omitted predicate.", "«-den» — «min» cer harfi, ism-i mevsûl «mâ» mahallen mecrûr; câr-mecrûr mahzûf habere müteallik.", segments=[seg("مِنْ", "min", "prep"), seg("مَا", "ma-mawsula", "pron")]),
  VERB("زَعَمَتِ", "zaama-claim", "mt", doer_after=True, cl=SILA_), NAME("الْعَرَبُ", "arab-people", "fail"), PREPT("عَنْ", "an", hg("زَعَمَتِ", "told", "«zeamet»e")), NOUN("أَلْسُنِ", "lisan", "majr", by="عَنْ", mudaf=True), NOUN("الْبَهَائِمِ", "bahima", "mi", p=".")]),
 SEN(2, "They said: The hare picked up a fruit, and the fox snatched it and ate it.", "Dediler ki: Tavşan bir meyve buldu; tilki onu kapıp yedi.",
 [QALU(("الْعَرَبِ", "the Arabs", "Araplar")), INNA_P("إِنَّ", "inna", cl=MAQUL_N), NOUN("الْأَرْنَبَ", "arnab", "isminna"),
  VERB("الْتَقَطَتْ", "iltaqata", "mt", form="form-viii-verbs", hid="هِيَ", ref=HARE, cl=KH_INNA_CL), NOUN("ثَمَرَةً", "thamara", "maful", p="،"),
  VERB("فَاخْتَلَسَهَا", "ikhtalasa", "m", form="form-viii-verbs", enc="هَا", encref=FR, doer_after=True, pre=("fa",)), NOUN("الثَّعْلَبُ", "thalab", "fail"), VERB("فَأَكَلَهَا", "akala", "m", g=["mahmuz-verbs"], hid="هُوَ", ref=FOX, enc="هَا", encref=FR, pre=("fa",), p=".")]),
 SEN(3, "So the two set off to the lizard to be judged.", "İkisi de davalaşmak üzere kelere gittiler.",
 [VERB("فَانْطَلَقَا", "intalaqa", "mA", form="form-vii-verbs", pre=("fa",)), VERB("يَخْتَصِمَانِ", "ikhtasama", "u5A", form="form-viii-verbs", g=["afal-khamsa"], cl=HALCL), PREPT("إِلَى", "ila", hg("يَخْتَصِمَانِ", "be judged", "«yahtesımâni»ye")), NOUN("الضَّبِّ", "dabb", "majr", by="إِلَى", p=".")]),
 SEN(4, "The hare said: «O Abū al-Ḥisl!» He said: «You call one who hears.»", "Tavşan: «Ey Ebü'l-Hısl!» dedi. O: «İşiten birini çağırdın» dedi.",
 [VERB("فَقَالَتِ", "qala", "mt", g=["hollow-verbs"], doer_after=True, pre=("fa",)), NOUN("الْأَرْنَبُ", "arnab", "fail", p=":"), YA(), NOUN("أَبَا", "ab", "munada", sign="5", mudaf=True), NOUN("الْحِسْلِ", "hisl", "mi", p="!"),
  QALA_HID(DB, pre=("fa",)), NOUN("سَمِيعًا", "samii", "maful", note=(" — مُقَدَّمٌ عَلَى فِعْلِهِ", " — placed before its verb", " — fiilinden önce gelmiştir")), VERB("دَعَوْتِ", "daa", "mti", g=["naqis-verbs"], cl=MAQUL, p=".")]),
 SEN(5, "She said: «We have come to you to be judged.» He said: «You two have chosen a just judge.»", "Tavşan: «Sana davalaşmaya geldik» dedi. O: «Âdil birini hakem seçtiniz» dedi.",
 [SHE(), VERB("أَتَيْنَاكَ", "ata", "mna", g=["naqis-verbs", "mahmuz-verbs"], enc="كَ", encref=DB, cl=MAQUL), VERB("لِنَخْتَصِمَ", "ikhtasama", "uslam", form="form-viii-verbs", g=["lam-taleel"], hid="نَحْنُ", ref=TWO, pre=("li-taleel",), cl=(" — وَالْجَارُّ وَالْمَصْدَرُ الْمُؤَوَّلُ مُتَعَلِّقَانِ بِـ«أَتَيْنَاكَ»", "; the lam and the maṣdar hang on «have come to you»", "; lâm ile masdar «eteynâke»ye müteallik")),
  PRON_J("إِلَيْكَ", "ila", "كَ", hg("نَخْتَصِمَ", "be judged", "«nahtesıme»ye"), ref=DB, p="."), Q(), NOUN("عَادِلًا", "adil", "maful", note=(" — مُقَدَّمٌ عَلَى فِعْلِهِ", " — placed before its verb", " — fiilinden önce gelmiştir")), VERB("حَكَّمْتُمَا", "hakkama", "mtuma", form="form-ii-verbs", cl=MAQUL, p=".")]),
 SEN(6, "She said: «Then come out to us.» He said: «One goes to the judge in his own house.»", "Tavşan: «Öyleyse yanımıza çık» dedi. O: «Hakemin evine gidilir» dedi.",
 [SHE(), VERB("فَاخْرُجْ", "kharaja", "amr", g=["imperative-amr"], pre=("fa-fas",), cl=MAQUL), PRON_J("إِلَيْنَا", "ila", "نَا", hg("اخْرُجْ", "come out", "«uhruc»a"), ref=TWO, p="."),
  Q(), PREPT("فِي", "fi", hg("يُؤْتَى", "is gone to", "«yü'tâ»ya")), NOUN("بَيْتِهِ", "bayt", "majr", by="فِي", enc="هِ", ref=("الْحَكَمِ، وَهُوَ مُتَأَخِّرٌ لَفْظًا مُتَقَدِّمٌ رُتْبَةً", "the judge, named after it in the wording but before it in rank", "hakem; lafızda sonra, rütbede önce")),
  VERB("يُؤْتَى", "ata", "pua", g=["naqis-verbs", "mahmuz-verbs", "naib-al-fail"], doer_after=True, cl=MAQUL), NOUN("الْحَكَمُ", "hakam", "naib", p=".")]),
 SEN(7, "She said: «I found a fruit.» He said: «It is sweet, so eat it.»", "Tavşan: «Bir meyve buldum» dedi. O: «Tatlıdır, öyleyse ye» dedi.",
 [SHE(), INNI(cl=MAQUL_N), VERB("وَجَدْتُ", "wajada", "mtu", g=["mithal-verbs"], cl=KH_INNA_CL), NOUN("ثَمَرَةً", "thamara", "maful", p="."),
  Q(), NOUN("حُلْوَةٌ", "hulw", "khmh", note=(" تَقْدِيرُهُ: هِيَ", ": «it»", ": «o»")), VERB("فَكُلِيهَا", "akala", "amry", g=["mahmuz-verbs", "imperative-amr"], enc="هَا", encref=FR, pre=("fa-fas",), p=".")]),
 SEN(8, "She said: «But the fox snatched it.» He said: «He sought good for himself.»", "Tavşan: «Ama tilki onu kaptı» dedi. O: «Kendisi için iyilik istemiş» dedi.",
 [SHE(), VERB("فَاخْتَلَسَهَا", "ikhtalasa", "m", form="form-viii-verbs", enc="هَا", encref=FR, doer_after=True, pre=("fa",)), NOUN("الثَّعْلَبُ", "thalab", "fail", p="."),
  Q(), NOUN("لِنَفْسِهِ", "nafs", "majr", pre=("li",), enc="هِ", ref=FOX, note=HG(hg("بَغَى", "sought", "«beğâ»ya"))), VERB("بَغَى", "bagha", "ma", g=["naqis-verbs"], hid="هُوَ", ref=FOX, cl=MAQUL), NOUN("الْخَيْرَ", "khayr", "maful", p=".")]),
 SEN(9, "She said: «So I slapped him.» He said: «You took your right.»", "Tavşan: «Ben de ona tokat attım» dedi. O: «Hakkını almışsın» dedi.",
 [SHE(), VERB("فَلَطَمْتُهُ", "latama", "mtu", enc="هُ", encref=FOX, pre=("fa",), p="."), Q(), NOUN("بِحَقِّكِ", "haqq", "majr", pre=("bi",), enc="كِ", ref=HARE, note=HG(hg("أَخَذْتِ", "took", "«ehazti»ye"))), VERB("أَخَذْتِ", "akhadha", "mti", g=["mahmuz-verbs"], cl=MAQUL, p=".")]),
 SEN(10, "She said: «Then he slapped me.» He said: «A free man who stood up for himself.»", "Tavşan: «O da bana tokat attı» dedi. O: «Hür biri, öcünü almış» dedi.",
 [SHE(), VERB("فَلَطَمَنِي", "latama", "m", hid="هُوَ", ref=FOX, enc="نِي", encref=HARE, pre=("fa",), p="."), Q(), NOUN("حُرٌّ", "hurr", "khmh", note=(" تَقْدِيرُهُ: هُوَ", ": «he»", ": «o»")), VERB("انْتَصَرَ", "intasara", "m", form="form-viii-verbs", hid="هُوَ", ref=FOX, cl=NAAT_RAF, p=".")]),
 SEN(11, "She said: «Then judge between us.» He said: «I have judged.»", "Tavşan: «Öyleyse aramızda hüküm ver» dedi. O: «Verdim bile» dedi.",
 [SHE(), VERB("فَاقْضِ", "qada-judge", "amr-ilal", g=["naqis-verbs", "imperative-amr"], pre=("fa-fas",), cl=MAQUL), NOUN("بَيْنَنَا", "bayna", "zarf", enc="نَا", ref=TWO, note=(" — مُتَعَلِّقٌ بِـ«اقْضِ»", " — it hangs on «judge»", " — «ıkzı»ya müteallik"), p="."), Q(), QAD(), VERB("قَضَيْتُ", "qada-judge", "mtu", g=["naqis-verbs"], cl=MAQUL, p=".")]),
 SEN(12, "And all his sayings became proverbs.", "Ve onun bütün sözleri darbımesel oldu.",
 [VERB("فَذَهَبَتْ", "dhahaba", "mt", doer_after=True, pre=("fa",)), NOUN("أَقْوَالُهُ", "qawl", "fail", enc="هُ", ref=DB), NOUN("كُلُّهَا", "kull", "tawkid", "raf", enc="هَا", ref=("الْأَقْوَالِ", "the sayings", "sözler"), of=("أَقْوَالُهُ", "his sayings", "sözleri")),
  NOUN("أَمْثَالًا", "mathal", "hal", note=(" — أَيْ: صَارَتْ أَمْثَالًا", " — that is, they went about as proverbs", " — yani mesel olarak yayıldı"), p=".")]),
]
NEW = {
 "arab-people": NN("عَرَب", "ع ر ب", "the Arabs", "Araplar", level=1),
 "hisl": NN("حِسْل", "ح س ل", "a lizard's young — Abū al-Ḥisl is the lizard's by-name", "keler yavrusu — «Ebü'l-Hısl» kelerin künyesidir", level=4),
 "hulw": NN("حُلْو", "ح ل و", "sweet", "tatlı", level=1),
 "intasara": NV("اِنْتَصَرَ", "ن ص ر", "VIII", "to stand up for oneself, to take one's right from (someone)", "öcünü almak, hakkını savunmak", level=3),
}
V_NEW = {"intasara": SG.derived(SG.B8, SG.W8, "َ", "اِنْتَصَر", "نْتَصِر", "اِنْتَصِر", "اِنْتِصَار", "مُنْتَصِر", None, None, None, "لَازِمٌ: اِنْتَصَرَ مِنْهُ: أَخَذَ حَقَّهُ مِنْهُ.")}
GLOSS_HERE = {"thamara": ("a fruit", "meyve"), "samii": ("one who hears, a good hearer", "işiten, iyi işiten"), "daa": ("to call", "çağırmak, seslenmek"), "zaama-claim": ("to tell (of a tale no one vouches for)", "(doğruluğu üstlenilmeyen bir şeyi) anlatmak"), "mathal": ("a proverb (pl. أَمْثَال)", "darbımesel (ç. أَمْثَال)"),
              "ikhtalasa": ("to snatch, to steal in a moment", "kapmak, aşırmak"), "dhahaba": ("to go; (with a ḥāl) to become known as", "gitmek; (hâl ile) … olarak yayılmak"), "haqq": ("a right, what is due", "hak"), "ata": ("to come to; (passive) to be gone to", "gelmek; (meçhul) ayağına gidilmek"), "nafs": ("self (لِنَفْسِهِ: for himself)", "kendi («li-nefsihî»: kendisi için)")}
CHAPS = [S1]
CORR = [("لنقسه", "لِنَفْسِهِ")]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "يُقَالُ: إِنَّ الْحَكَمَ يُذْهَبُ إِلَيْهِ وَلَا يَجِيءُ", "en": "Said when you must go to the one who judges, not wait for him to come", "tr": "Hakemin ayağına gidilir, gelmesi beklenmez, demek için söylenir"},
    "maydani", ("٢/٧٢، الْمَثَلُ ٢٧٤٢ (صَفْحَةُ الشَّامِلَةِ ٢٨١٨)", "2:72, proverb 2742 (Shamela p. 2818)", "2:72, 2742. mesel (Şâmile s. 2818)"),
    ("مِنْ «هَذَا مِمَّا زَعَمَتِ الْعَرَبُ» إِلَى «كُلُّهَا أَمْثَالًا»", "one whole tale, from «هذا مما زعمت العرب» to «فذهبت أقواله كلها أمثالا»", "«هذا مما زعمت العرب»den «فذهبت أقواله كلها أمثالا»ya kadar tam bir hikâye"),
    corrections=CORR, witness=("«الْفَاخِرُ» لِلْمُفَضَّلِ بْنِ سَلَمَةَ (الشَّامِلَةُ ٩٢٣٦، ص ٧٦): «لنفسه بغى الخير»", "al-Mufaḍḍal ibn Salama's al-Fākhir (Shamela 9236, p. 76), which tells the same tale: «لنفسه بغى الخير»", "aynı hikâyeyi anlatan el-Mufaddal b. Seleme'nin «el-Fâhir»i (Şâmile 9236, s. 76): «لنفسه بغى الخير»"),
    kept=[("«ثَمَرَةً» بِالثَّاءِ فِي الْمَوْضِعَيْنِ", "«ثمرة» (a fruit) in both places; al-Fākhir has «تمرة» (a date)", "iki yerde de «ثمرة» (meyve); el-Fâhir'de «تمرة» (hurma) geçer")],
    said=("when you must go to the one who judges or knows, and not wait for him to come to you.", "hakemin ya da âlimin ayağına gidilir, gelmesi beklenmez, demek için."),
    hoca=[("«ثمرة» or «تمرة»: the print's word kept; the older book has a date", "«ثمرة» mi «تمرة» mi: baskıdaki kelime korundu; daha eski kitapta hurmadır"),
          ("«حُرٌّ انْتَصَرَ» read as «(he is) a free man who stood up for himself», the verb an adjective of «حُرٌّ»", "«حُرٌّ انْتَصَرَ» «(o) hakkını almış bir hürdür» diye okundu; fiil «حُرٌّ»ün na'tıdır"),
          ("s12 «أَمْثَالًا» a ḥāl after «ذَهَبَتْ»; a predicate, «became», is also read", "s12 «أَمْثَالًا» «ذَهَبَتْ»ten sonra hâl okundu; «oldu» anlamıyla haber de okunur")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW, CORR=CORR)
