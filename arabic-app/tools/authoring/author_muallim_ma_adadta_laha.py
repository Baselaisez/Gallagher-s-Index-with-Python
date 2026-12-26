"""Author content/samples/hadith-muallim-ma-adadta-laha — «What have you prepared for it?» (v494-MUA).

RECEIVED TEXT, VERBATIM: al-Bukhārī, al-Ṣaḥīḥ (Shamela 1681), no. 6171, 8:40: research/sources/hadith-muallim-ma-adadta-laha-src.txt.
Run: python3 tools/authoring/author_muallim_ma_adadta_laha.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from muallim494_common import *

SLUG = "hadith-muallim-ma-adadta-laha"
MAN = ("الرَّجُلِ", "the man", "adam"); HOUR = ("السَّاعَةِ", "the Hour", "Kıyamet saati")
TITLES = [{"ar": "مَتَى السَّاعَةُ؟", "en": "When Is the Hour?", "tr": "Kıyamet Ne Zaman?"}]
def ATF_J(full, lex, p=None): return NOUN(full, lex, "atf", "jarr", of=("صَلَاةٍ", "prayer", "salâtin"), p=p)
S1 = [
 SEN(1, "From Anas ibn Mālik: a man asked the Prophet (peace and blessings be upon him):", "Enes b. Mâlik'ten: Bir adam Peygamber'e (sallallâhu aleyhi ve sellem) sordu:",
 [AN("عَنْ", YURWA), NAME("أَنَسِ", "anas", "majr", by="عَنْ"), BN("jarr", ("أَنَسٍ", "Anas", "Enes")), NAME("مَالِكٍ", "malik-name", "mi"), ANNA_REPORT(), NOUN("رَجُلًا", "rajul", "isminna-anna"),
  VERB("سَأَلَ", "saala", "m", g=["mahmuz-verbs", "mafulayn"], hid="هُوَ", ref=MAN, cl=ADD(KH_ANNA, ("، وَمَا بَعْدَ مَفْعُولِهِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ ثَانٍ", "; the question after its object is its second object, in the seat of nasb", "; mef'ûlünden sonraki soru ikinci mef'ûlü olarak mahallen mansûb"))), NABI_N("maful", p=":")]),
 SEN(2, "«When is the Hour, Messenger of God?»", "«Kıyamet ne zaman, ey Allah'ın Elçisi?»",
 [PART("مَتَى", "mata-istifham", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ ظَرْفُ زَمَانٍ، مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ.", "«When?», a question noun, built, in the seat of nasb as an adverb of time; it hangs on an omitted predicate, placed first.",
       "«Ne zaman?» soru ismi, mebnî, zaman zarfı olarak mahallen mansûb; öne alınmış mahzûf habere müteallik.", ["al-istifham", "maful-fih"], pos="pron"),
  NOUN("السَّاعَةُ", "saa-hour", "mubtm"), YA_RASUL("؟")]),
 SEN(3, "He said: «What have you prepared for it?»", "O da: «Onun için ne hazırladın?» dedi.",
 [QALA_HID(NABI), MA_WHAT("maful"), VERB("أَعْدَدْتَ", "aadda", "mta", form="form-iv-verbs", g=["doubled-verbs"]), PRON_J("لَهَا", "li", "هَا", hg("أَعْدَدْتَ", "prepared", "«a'dedte»ye"), HOUR, p="؟")]),
 SEN(4, "He said: «I have not prepared much prayer for it, nor fasting, nor alms,", "Adam: «Onun için çok namaz, oruç ve sadaka hazırlamadım;",
 [QALA_HID(MAN), MA_NAFIYA(), VERB("أَعْدَدْتُ", "aadda", "mtu", form="form-iv-verbs", g=["doubled-verbs"], cl=MAQUL), PRON_J("لَهَا", "li", "هَا", hg("أَعْدَدْتُ", "prepared", "«a'dedtü»ye"), HOUR),
  PART("مِنْ", "min", "حَرْفُ جَرٍّ زَائِدٌ لِتَأْكِيدِ النَّفْيِ مَبْنِيٌّ عَلَى السُّكُونِ.", "A jarr letter added to press the denial home; it hangs on nothing.", "Nefyi pekiştiren zâid cer harfi; bir şeye müteallik değildir.", ["huruf-jarr"], pos="prep"),
  tok("كَثِيرِ", "kathir", "noun", ["huruf-jarr", "maful-bihi", "idafa-definiteness"], "اسْمٌ مَجْرُورٌ لَفْظًا بِـ«مِنْ» الزَّائِدَةِ، مَنْصُوبٌ مَحَلًّا مَفْعُولٌ بِهِ لِـ«أَعْدَدْتُ»، مُضَافٌ.", "In jarr in its letters after the added مِنْ, but in the seat of nasb as the object of «prepared»; annexed.", "Zâid «min» ile lafzan mecrûr, «a'dedtü»nün mef'ûlün bihi olarak mahallen mansûb, muzâf."),
  NOUN("صَلَاةٍ", "salat", "mi"), WALA(), ATF_J("صَوْمٍ", "sawm"), WALA(), ATF_J("صَدَقَةٍ", "sadaqa", p="،")]),
 SEN(5, "but I love God and His Messenger.»", "ama ben Allah'ı ve Elçisi'ni seviyorum» dedi.",
 [LAKINNI(), VERB("أُحِبُّ", "ahabba", "u", form="form-iv-verbs", g=["doubled-verbs"], hid="أَنَا", ref=MAN, cl=KH_LAKIN),
  tok("اللَّهَ", "allah", "propn", ["maful-bihi"], "لَفْظُ الْجَلَالَةِ مَفْعُولٌ بِهِ مَنْصُوبٌ بِالْفَتْحَةِ.", "The name of God, the object, in nasb.", "Lafza-i celâl, mef'ûlün bih, mansûb."),
  NOUN("وَرَسُولَهُ", "rasul", "atf", "nasb", pre=("wa",), of=("اللَّهَ", "God", "Allah"), enc="هُ", ref=ALLAH_, p="،")]),
 SEN(6, "He said: «You are with those you love.»", "Peygamber: «Sen sevdiklerinle berabersin» dedi.",
 [QALA_HID(NABI), ANTA("أَنْتَ", "anta", MAN, extra=MAQUL_N), NOUN("مَعَ", "maa", "zarf", mudaf=True, note=(" — مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرٍ", " — it hangs on an omitted predicate", " — mahzûf habere müteallik")),
  PART("مَنْ", "man-mawsula", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ.", "مَنْ «the one whom», a relative noun, built, in the seat of jarr as the second term.", "«Men» — «kimse ki»: ism-i mevsûl, mebnî, muzâfun ileyh olarak mahallen mecrûr.", ["ism-mawsul", "idafa-definiteness"], pos="pron"),
  VERB("أَحْبَبْتَ", "ahabba", "mta", form="form-iv-verbs", g=["doubled-verbs"], note=("، وَالْعَائِدُ مَحْذُوفٌ تَقْدِيرُهُ: أَحْبَبْتَهُ", "; the pronoun that goes back to «whom» is left out", "; âid zamiri mahzûftur: «sevdiğin (onu)»"), cl=SILA_, p=".")]),
]
NEW = {}
GLOSS_HERE = {"rajul": ("a man", "adam"), "saa-hour": ("the Hour: the Day of Resurrection", "Kıyamet saati, kıyamet günü"), "aadda": ("to prepare, to make ready", "hazırlamak"), "sadaqa": ("alms, giving to the poor", "sadaka"),
              "salat": ("prayer (the ritual prayer)", "namaz"), "malik-name": ("Mālik — here the father of Anas", "Mâlik — burada Enes'in babası"), "kathir": ("much, many", "çok")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "سَأَلَ عَنِ الْوَقْتِ، فَجَاءَهُ سُؤَالٌ أَنْفَعُ لَهُ", "en": "He asked for the hour, and was given a question of more use to him", "tr": "Vaktini sordu; karşılığında daha faydalı bir soru aldı"},
    "bukhari", ("رَقْمُ ٦١٧١، ج ٨ ص ٤٠", "no. 6171, 8:40", "no. 6171, 8:40"),
    ("مِنْ «عَنْ أَنَسِ بْنِ مَالِكٍ» إِلَى «أَنْتَ مَعَ مَنْ أَحْبَبْتَ»", "from «عن أنس بن مالك» to «أنت مع من أحببت»", "«عن أنس بن مالك»dan «أنت مع من أحببت»e kadar"), vow="full",
    left=("قَبْلَهُ سَائِرُ الْإِسْنَادِ إِلَى أَنَسٍ", "before it stands the rest of the chain, down to Anas", "öncesinde Enes'e kadar isnadın gerisi durur"),
    extra=ADD(SIGN_, SOUND("مُتَّفَقٌ عَلَيْهِ (مُسْلِمٌ ٢٦٣٩)", "agreed upon: Muslim gives it too (2639)", "müttefekun aleyh; Müslim de rivayet eder (2639)"),
              SERIES("تَحْتَ عُنْوَانِ «لَفْتُهُ ﷺ السَّائِلَ إِلَى غَيْرِ مَا سَأَلَ عَنْهُ»", "under «His turning the asker to something other than what he asked about»", "«Soranı, sorduğundan başka bir şeye yöneltmesi» başlığı altındadır")),
    hoca=[("«مِنْ كَثِيرِ صَلَاةٍ» is taken with an added مِنْ after a denial, so «كثير» is the object in its seat", "«مِنْ كَثِيرِ صَلَاةٍ»deki «min», nefiyden sonra zâid sayıldı; «كثير» mahallen mef'ûldür"),
          ("«ساعة» is glossed as the Hour (the Resurrection); the man's name is not given in this narration, and we do not give one", "«ساعة» «kıyamet saati» diye karşılandı; bu rivayette adamın adı verilmez, biz de vermedik")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE)
