"""Author content/samples/hadith-muallim-al-nakhla — a riddle: the tree whose leaves do not fall (v494-MUA).

RECEIVED TEXT, VERBATIM: al-Bukhārī, al-Ṣaḥīḥ (Shamela 1681), no. 131, 1:38: research/sources/hadith-muallim-al-nakhla-src.txt.
Run: python3 tools/authoring/author_muallim_al_nakhla.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from muallim494_common import *

SLUG = "hadith-muallim-al-nakhla"
IU = ("عَبْدِ اللَّهِ بْنِ عُمَرَ", "ʿAbd Allāh ibn ʿUmar", "Abdullah b. Ömer"); UMAR = ("عُمَرَ", "ʿUmar, his father", "babası Ömer"); TREE = ("الشَّجَرَةِ", "the tree", "ağaç"); PEOPLE = ("النَّاسِ", "the people", "insanlar")
TITLES = [{"ar": "شَجَرَةٌ لَا يَسْقُطُ وَرَقُهَا", "en": "The Tree Whose Leaves Do Not Fall", "tr": "Yaprağı Düşmeyen Ağaç"}]
HIYA = lambda pre=(), p=None, extra=("", "", ""): HUWA2("وَهِيَ" if pre else "هِيَ", pre, p, extra)
def HUWA2(full, pre, p, extra):
    return PART(full, "hiya", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، يَعُودُ عَلَى الشَّجَرَةِ" + extra[0] + ".", "A detached pronoun, built, in the seat of raf' as the mubtadaʾ (the tree)" + extra[1] + ".",
                "Munfasıl zamir, mebnî, mübtedâ olarak mahallen merfû (ağaç)" + extra[2] + ".", ["mubtada-khabar", "al-mabni-wal-mudmar"], p=p, pre=pre, pos="pron")
def ABDALLAH_F(p=":"): return [NOUN("عَبْدُ", "abd", "fail", mudaf=True), ALLAH_MI(p)]
NAFSI = lambda p=None: NOUN("نَفْسِي", "nafs", "majr", by="فِي", sign="ya", enc="ي", ref=IU, g=["ya-al-mutakallim"], p=p)
S1 = [
 SEN(1, "From ʿAbd Allāh ibn ʿUmar: God's Messenger (peace and blessings be upon him) said:", "Abdullah b. Ömer'den: Allah'ın Elçisi (sallallâhu aleyhi ve sellem) dedi ki:",
 [AN("عَنْ", YURWA), NOUN("عَبْدِ", "abd", "majr", by="عَنْ", mudaf=True), ALLAH_MI(), BN("jarr", ("عَبْدِ اللَّهِ", "ʿAbd Allāh", "Abdullah")), NAME("عُمَرَ", "umar", "mi", dipt="adl", p=":"),
  ANNA_REPORT(), RASUL("isminna-anna"), QALA_KH(NABI)]),
 SEN(2, "«Among the trees there is a tree whose leaves do not fall,", "«Ağaçlar içinde bir ağaç vardır ki yaprağı düşmez;",
 [INNA_P("إِنَّ", "inna"), PREPT("مِنَ", "min", KHM("خَبَرِ «إِنَّ» مُقَدَّمٍ", "predicate of إِنَّ, placed first", "öne alınmış inne haberine")), NOUN("الشَّجَرِ", "shajar", "majr", by="مِنْ"), NOUN("شَجَرَةً", "shajara", "isminnam"),
  LA_NAFIYA(), VERB("يَسْقُطُ", "saqata", "u", doer_after=True, cl=NAAT_NASB), NOUN("وَرَقُهَا", "waraq", "fail", enc="هَا", ref=TREE, p="،")]),
 SEN(3, "and it is the likeness of the Muslim. Tell me: what is it?»", "o, Müslümanın benzeridir. Söyleyin bana, o nedir?»",
 [HIYA(("wa",)), NOUN("مَثَلُ", "mathal", "khabar", mudaf=True), NOUN("الْمُسْلِمِ", "muslim", "mi", g=["ism-fail"], p="،"),
  VERB("حَدِّثُونِي", "haddatha", "amrw", form="form-ii-verbs", g=["imperative-amr", "mafulayn"], enc="نِي", encref=NABI, note=WIQAYA), MA_Q(("مُبْتَدَأٌ، وَالْجُمْلَةُ سَدَّتْ مَسَدَّ مَا بَقِيَ مِنْ مَفَاعِيلِ «حَدِّثُونِي»", "the mubtadaʾ; the question stands for what is left of the objects of «tell me»", "mübtedâ; soru cümlesi «haddisûnî»nin kalan mef'ûllerinin yerini tutar")),
  PART("هِيَ", "hiya", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ خَبَرٌ، يَعُودُ عَلَى الشَّجَرَةِ.", "A detached pronoun, built, in the seat of raf' as the khabar (the tree).", "Munfasıl zamir, mebnî, haber olarak mahallen merfû (ağaç).", ["mubtada-khabar", "al-mabni-wal-mudmar"], p="؟", pos="pron")]),
 SEN(4, "The people's thoughts fell on the trees of the desert,", "İnsanların aklı çöl ağaçlarına gitti,",
 [VERB("فَوَقَعَ", "waqaa", "m", g=["mithal-verbs"], doer_after=True, pre=("fa",)), NOUN("النَّاسُ", "nas", "fail"), PREPT("فِي", "fi", hg("وَقَعَ", "fell", "«vekaa»ya")), NOUN("شَجَرِ", "shajar", "majr", by="فِي", mudaf=True), NOUN("الْبَادِيَةِ", "badiya", "mi", p="،")]),
 SEN(5, "and it came into my mind that it was the palm.", "benim içime ise onun hurma ağacı olduğu doğdu.",
 [VERB("وَوَقَعَ", "waqaa", "m", g=["mithal-verbs"], doer_after=True, pre=("wa",)), PREPT("فِي", "fi", hg("وَقَعَ", "came", "«vekaa»ya")), NAFSI(),
  INNA_P("أَنَّهَا", "anna", enc="هَا", ref=TREE, cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ رَفْعٍ فَاعِلُ «وَقَعَ»", "; the maṣdar it makes is the doer of «came», in the seat of raf'", "; yaptığı masdar «vekaa»nın fâili, mahallen merfû")), NOUN("النَّخْلَةُ", "nakhla", "khinna-anna", p="،")]),
 SEN(6, "ʿAbd Allāh said: I was too shy to say it.", "Abdullah dedi ki: Ama söylemeye utandım.",
 [QALA_AFTER(), ABDALLAH_F(), VERB("فَاسْتَحْيَيْتُ", "istahya", "mtu", form="form-x-verbs", g=["naqis-verbs"], pre=("fa",), p="،")]),
 SEN(7, "They said: «Messenger of God, tell us what it is.»", "«Ey Allah'ın Elçisi, onu bize söyle» dediler.",
 [QALU(PEOPLE, pre=("fa",)), YA_RASUL("،"), VERB("أَخْبِرْنَا", "akhbara", "amr", form="form-iv-verbs", g=["imperative-amr"], enc="نَا", encref=PEOPLE), PRON_J("بِهَا", "bi", "هَا", hg("أَخْبِرْ", "tell", "«ahbir»e"), TREE, p=".")]),
 SEN(8, "God's Messenger (peace and blessings be upon him) said: «It is the palm.»", "Allah'ın Elçisi (sallallâhu aleyhi ve sellem): «O, hurma ağacıdır» dedi.",
 [QALA_AFTER(pre=("fa",)), RASUL("fail", p=":"), HIYA(extra=MAQUL_N), NOUN("النَّخْلَةُ", "nakhla", "khabar", p=".")]),
 SEN(9, "ʿAbd Allāh said: I told my father what had come into my mind,", "Abdullah dedi ki: İçime doğanı babama anlattım;",
 [QALA_AFTER(), ABDALLAH_F(), VERB("فَحَدَّثْتُ", "haddatha", "mtu", form="form-ii-verbs", pre=("fa",)), NOUN("أَبِي", "ab", "maful", sign="ya", enc="ي", ref=IU, g=["ya-al-mutakallim"]),
  PART("بِمَا", "bi", "الْبَاءُ حَرْفُ جَرٍّ، وَ«مَا» اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«حَدَّثْتُ».", "The ba is a jarr letter, and مَا «what» a relative noun, built, in the seat of jarr; the phrase hangs on «told».", "Bâ cer harfi; «mâ» ism-i mevsûl, mebnî, mahallen mecrûr; câr-mecrûr «haddestü»ye müteallik.", ["huruf-jarr", "ism-mawsul"], pos="prep"),
  VERB("وَقَعَ", "waqaa", "m", g=["mithal-verbs"], hid="هُوَ", ref=("«مَا»", "«what»", "«mâ»"), cl=SILA_), PREPT("فِي", "fi", hg("وَقَعَ", "came", "«vekaa»ya")), NAFSI()]),
 SEN(10, "and he said: «For you to have said it", "o da: «Onu söylemiş olman", 
 [QALA_HID(UMAR, pre=("fa",)),
  PART("لَأَنْ", "an-masdariyya", "اللَّامُ لَامُ الِابْتِدَاءِ، وَأَنْ حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَالْمَصْدَرُ الْمُؤَوَّلُ مِنْهُ وَمِنَ الْفِعْلِ بَعْدَهُ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ.", "The lam of beginning; أَنْ puts the verb in nasb and turns it into a maṣdar — «your having said it» — in the seat of raf' as the mubtadaʾ.", "Lâm ibtidâ lâmıdır; «en» fiili nasb edip masdara çevirir — «senin söylemiş olman» — mübtedâ olarak mahallen merfû.", ["an-masdariyya", "mubtada-khabar"]),
  KANA_US("تَكُونَ", "أَنْتَ", IU), VERB("قُلْتَهَا", "qala", "mta", g=["hollow-verbs"], enc="هَا", encref=("كَلِمَةِ «النَّخْلَةِ»", "the word «the palm»", "«hurma» sözü"), cl=KH_KANA)]),
 SEN(11, "would be dearer to me than having such and such.»", "şuna buna sahip olmamdan bana daha sevimli olurdu» dedi.",
 [NOUN("أَحَبُّ", "ahabb", "khabar", dipt="wasf", g=["ism-tafdil", "mamnu-min-sarf"]), PRON_J("إِلَيَّ", "ila", "يَّ", hg("أَحَبُّ", "dearer", "«ehabbü»ye"), UMAR), PREPT("مِنْ", "min", hg("أَحَبُّ", "dearer", "«ehabbü»ye")),
  AN_M(("فِي مَحَلِّ جَرٍّ بِـ«مِنْ»", "in the seat of jarr after مِنْ", "«min» ile mahallen mecrûr")), KANA_US("يَكُونَ"), ANA_LI("عُمَرَ", "ʿUmar", "Ömer", *KHM_FIRST),
  tok("كَذَا", "kadha", "pron", ["al-kinayat-wal-zuruf-al-mabniyya", "kana-wa-akhawatuha"], "كِنَايَةٌ مَبْنِيَّةٌ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ اسْمُ «يَكُونَ».", "«such a thing», a word that stands for something not named, built, in the seat of raf' as the noun of «be».", "«Şu şey» — adı söylenmeyen bir şeyin kinâyesi, mebnî, «yekûne»nin ismi olarak mahallen merfû."),
  tok("وَكَذَا", "kadha", "pron", ["al-kinayat-wal-zuruf-al-mabniyya", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَكَذَا كِنَايَةٌ مَبْنِيَّةٌ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مَعْطُوفَةٌ عَلَى الْأُولَى.", "The waw conjoins; «and such a thing» is joined to the first, in the seat of raf'.", "Vâv atıf; «ve bu şey» öncekine ma'tûf, mahallen merfû.", punct=".", segments=[seg("وَ", "wa", "conj"), seg("كَذَا", "kadha", "pron")])]),
]
NEW = {}
GLOSS_HERE = {"saqata": ("to fall", "düşmek"), "mathal": ("a likeness, one like it", "benzer, misal"), "waqaa": ("to fall; وَقَعَ فِي نَفْسِي: it came into my mind", "düşmek; وَقَعَ فِي نَفْسِي: içime doğdu"), "nafs": ("self, mind", "nefis, iç"),
              "istahya": ("to be shy, to be ashamed", "utanmak"), "nakhla": ("a palm tree", "hurma ağacı"), "kadha": ("such a thing (كَذَا وَكَذَا: such and such)", "şu şey (كَذَا وَكَذَا: şu ve şu)"), "haddatha": ("to tell", "anlatmak, söylemek"),
              "waraq": ("leaves", "yapraklar"), "badiya": ("the open desert", "çöl, bâdiye")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "سُؤَالٌ عَرَفَ ابْنُ عُمَرَ جَوَابَهُ فَسَكَتَ حَيَاءً", "en": "A riddle: Ibn ʿUmar knew the answer and was too shy to say it", "tr": "Bir bilmece: İbn Ömer cevabı biliyordu, söylemeye utandı"},
    "bukhari", ("رَقْمُ ١٣١، ج ١ ص ٣٨", "no. 131, 1:38", "no. 131, 1:38"),
    ("مِنْ «عَنْ عَبْدِ اللَّهِ بْنِ عُمَرَ» إِلَى «كَذَا وَكَذَا»", "from «عن عبد الله بن عمر» to «كذا وكذا»", "«عن عبد الله بن عمر»dan «كذا وكذا»ya kadar"), vow="full",
    left=("قَبْلَهُ سَائِرُ الْإِسْنَادِ إِلَى ابْنِ عُمَرَ", "before it stands the rest of the chain, down to Ibn ʿUmar", "öncesinde İbn Ömer'e kadar isnadın gerisi durur"),
    extra=ADD(SIGN_, SOUND("مُتَّفَقٌ عَلَيْهِ (مُسْلِمٌ ٢٨١١)", "agreed upon: Muslim gives it too (2811)", "müttefekun aleyh; Müslim de rivayet eder (2811)"),
              SERIES("تَحْتَ عُنْوَانِ «سُؤَالُهُ ﷺ أَصْحَابَهُ لِيَكْشِفَ ذَكَاءَهُمْ وَمَعْرِفَتَهُمْ»", "under «His asking his Companions, to bring out their cleverness and their knowledge»", "«Zekâlarını ve bilgilerini ortaya çıkarmak için ashabına soru sorması» başlığı altındadır")),
    hoca=[("in other narrations Ibn ʿUmar says that he was the youngest there and saw Abū Bakr and ʿUmar keep silent (al-Bukhārī 4698); this narration does not have it, and it is not added", "başka rivayetlerde İbn Ömer oradakilerin en küçüğü olduğunu, Ebû Bekir ile Ömer'in sustuğunu söyler (Buhârî 4698); bu rivayette yoktur, eklenmedi"),
          ("«وَقَعَ النَّاسُ فِي شَجَرِ الْبَادِيَةِ» is rendered «their thoughts fell on …», as the commentators explain it", "«وَقَعَ النَّاسُ فِي شَجَرِ الْبَادِيَةِ», şârihlerin açıkladığı gibi «akılları … gitti» diye çevrildi")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE)
