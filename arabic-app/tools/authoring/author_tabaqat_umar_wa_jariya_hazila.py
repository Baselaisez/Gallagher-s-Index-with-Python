"""Author content/samples/tabaqat-umar-wa-jariya-hazila — «جَارِيَةٌ تَطِيشُ هُزَالًا», the shelf «مِنَ الطَّبَقَاتِ الْكُبْرَى» (v371-A).

RECEIVED TEXT: Ibn Saʿd, al-Ṭabaqāt al-kubrā (ed. ʿAṭā; Shamela 1686), the Companions, ʿUmar's entry, vol. 3 p. 210 (Shamela p. 888): al-Ḥasan's
khabar whole, isnād included — «قال: أخبرنا عارم بن الفضل» … «فأوسع على ولدك أيها الرجل.». Imported verbatim in v371-I.
The exact passage: research/sources/tabaqat-umar-wa-jariya-hazila-src.txt. No correction. Every vowel is ours.
Run: python3 tools/authoring/author_tabaqat_umar_wa_jariya_hazila.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from imports371_common import *

SLUG = "tabaqat-umar-wa-jariya-hazila"
ISNAD_V = H("بِـ«أَخْبَرَنَا»", "«told us»", "«ahberanâ»ya")
UM = ("عُمَرَ", "ʿUmar", "Ömer")
AA = ("عَبْدِ اللهِ بْنِ عُمَرَ", "ʿAbd Allāh ibn ʿUmar", "Abdullah b. Ömer")
JR = ("الْجَارِيَةِ", "the girl", "kız")
TITLES = [{"ar": "جَارِيَةٌ تَطِيشُ هُزَالًا", "en": "A girl staggering from thinness", "tr": "Zayıflıktan sendeleyen kız"}]
S1 = [
 SEN(1, "He said: ʿĀrim ibn al-Faḍl told us.",
     "Dedi ki: Bize Ârim b. el-Fadl haber verdi.",
 [QALA_HID(IBN_SAD), ISNAD_AKHBARANA(), NAME("عَارِمُ", "arim", "fail", note=NT), BN("raf", ("عَارِمُ", "ʿĀrim", "Ârim")), NAME("الْفَضْلِ", "fadl-alam", "mi", p=".")]),
 SEN(2, "Ḥammād ibn Salama told us, from Ḥumayd, from al-Ḥasan, that ʿUmar ibn al-Khaṭṭāb saw a girl staggering from thinness.",
     "Bize Hammâd b. Seleme, Humeyd'den, o da Hasan'dan haber verdi ki: Ömer b. el-Hattâb zayıflıktan sendeleyen bir kız gördü.",
 [ISNAD_AKHBARANA(note=(" — وَالْقَائِلُ عَارِمٌ", " — the speaker is ʿĀrim", " — söyleyen Ârim")),
  NAME("حَمَّادُ", "hammad-name", "fail", note=NT), BN("raf", ("حَمَّادُ", "Ḥammād", "Hammâd")), NAME("سَلَمَةَ", "salama-name", "mi", dipt="tanith"),
  AN(hang=ISNAD_V), NAME("حُمَيْدٍ", "humayd", "majr", by="عَنْ"), AN("عَنِ", ISNAD_V), NAME("الْحَسَنِ", "hasan-name", "majr", by="عَنْ"),
  ANNA_ISNAD(), NAME("عُمَرَ", "umar", "isminna-anna", dipt="adl"), BN("nasb", ("عُمَرَ", "ʿUmar", "Ömer")), NAME("الْخَطَّابِ", "khattab", "mi"),
  VERB("رَأَى", "raa", "ma", g=["mahmuz-verbs", "naqis-verbs"], hid="هُوَ", ref=UM, cl=KH_ANNA),
  NOUN("جَارِيَةً", "jariya-girl", "maful"),
  VERB("تَطِيشُ", "lb-tasha", "u", g=["hollow-verbs"], hid="هِيَ", ref=JR,
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ نَعْتٌ لِـ«جَارِيَةً»", "; the clause describes «a girl», in the seat of nasb", "; cümle «câriyeten»in na'tı, mahallen mansûb")),
  NOUN("هُزَالًا", "hazal", "tamyiz", note=(" — تَمْيِيزُ نِسْبَةٍ مُحَوَّلٌ عَنِ الْفَاعِلِ، أَيْ: يَطِيشُ هُزَالُهَا", " — a specifier of the relation, turned from the doer: «her thinness makes her stagger»",
                                             " — fâilden çevrilmiş nisbet temyîzi: «zayıflığı onu sendeletir»"), p=".")]),
 SEN(3, "ʿUmar said: Who is this girl?",
     "Ömer: Bu kız kim? dedi.",
 [QALA_AFTER(pre=("fa",)), NAME("عُمَرُ", "umar", "fail", dipt="adl", p=":"),
  MAN_Q(), HADHIHI("فِي مَحَلِّ رَفْعٍ خَبَرٌ", "in the seat of raf' as the khabar", "mahallen merfû haber"),
  NOUN("الْجَارِيَةُ", "jariya-girl", "badal", "raf", of=("هٰذِهِ", "this", "bu"), p="؟")]),
 SEN(4, "ʿAbd Allāh said: This is one of your daughters.",
     "Abdullah: Bu, kızlarından biridir, dedi.",
 [QALA_AFTER(pre=("fa",)), NOUN("عَبْدُ", "abd", "fail", mudaf=True), ALLAH_MI(p=":"),
  HADHIHI("فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ", "in the seat of raf' as the mubtadaʾ", "mahallen merfû mübtedâ"),
  NOUN("إِحْدَى", "ihda", "khabar", sign="maq", mudaf=True),
  NOUN("بَنَاتِكَ", "bint", "mi", enc="كَ", ref=UM, note=(" — جَمْعُ بِنْتٍ", " — plural of بِنْت", " — bint'in çoğulu"), p=".")]),
 SEN(5, "He said: And which of my daughters is this?",
     "Dedi ki: Bu, kızlarımdan hangisi?",
 [QALA_HID(UM),
  PART("وَأَيُّ", "ayy", "الْوَاوُ اسْتِئْنَافِيَّةٌ، وَأَيُّ اسْمُ اسْتِفْهَامٍ مُعْرَبٌ، مُبْتَدَأٌ مَرْفُوعٌ بِالضَّمَّةِ، مُضَافٌ — أَيٌّ وَحْدَهَا بَيْنَ أَسْمَاءِ الِاسْتِفْهَامِ تُعْرَبُ، لِلُزُومِهَا الْإِضَافَةَ.",
       "The waw resumes; «which» — the one declinable interrogative noun (it never leaves the iḍāfa) — the mubtadaʾ, in raf' and annexed.",
       "Vâv isti'nâf içindir; «eyyu» — i'râb alan tek soru ismi (izâfetten ayrılmaz) — mübtedâ, merfû, muzâf.", ["al-istifham", "mubtada-khabar", "idafa-definiteness"], pre=("wa",), pos="pron"),
  NOUN("بَنَاتِي", "bint", "mi", sign="ya", enc="ي"),
  HADHIHI("فِي مَحَلِّ رَفْعٍ خَبَرٌ", "in the seat of raf' as the khabar", "mahallen merfû haber", p="؟")]),
 SEN(6, "He said: My daughter.",
     "Dedi ki: Benim kızım.",
 [QALA_HID(AA), NOUN("ابْنَتِي", "ibna-ant", "khmh", sign="ya", enc="ي", note=(" — تَقْدِيرُهُ: هِيَ ابْنَتِي", " — understood: «she is my daughter»", " — takdiri: «o benim kızımdır»"), p=".")]),
 SEN(7, "He said: What has brought her to what I see?",
     "Dedi ki: Onu gördüğüm bu hâle getiren ne?",
 [QALA_HID(UM), MA_Q(),
  VERB("بَلَغَ", "balagha", "m", hid="هُوَ", ref=("«مَا» الِاسْتِفْهَامِيَّةِ", "the «what»", "soru «mâ»sı"), cl=KH_MUB_CL),
  PRON_J("بِهَا", "bi", "هَا", H("بِـ«بَلَغَ»", "«brought»", "«belağa»ya"), ref=JR, role=(" لِلتَّعْدِيَةِ", " that makes the verb pass on", " (ta'diye için)")),
  PART("مَا", "ma-mawsula", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«بَلَغَ».", "A relative noun «what», built on sukūn, in the seat of nasb as the object of «brought».",
       "İsm-i mevsûl «mâ», sükûn üzere mebnî, «belağa»nın mef'ûlü olarak mahallen mansûb.", ["ism-mawsul", "maful-bihi"], pos="pron"),
  VERB("أَرَى", "raa", "ua", g=["mahmuz-verbs", "naqis-verbs"], hid="أَنَا", ref=UM, cl=(SILA_[0] + "، وَالْعَائِدُ مَحْذُوفٌ: أَرَاهُ", SILA_[1] + "; the pronoun returning to it is left out («I see it»)", SILA_[2] + "; âid mahzûf: «onu görüyorum»"), p="؟")]),
 SEN(8, "He said: Your doing.",
     "Dedi ki: Senin yaptığın.",
 [QALA_HID(AA), NOUN("عَمَلُكَ", "amal-work", "fail", enc="كَ", ref=UM, g=["hadhf-wa-taqdir"],
       note=(" — لِفِعْلٍ مَحْذُوفٍ دَلَّ عَلَيْهِ السُّؤَالُ، تَقْدِيرُهُ: بَلَغَ بِهَا عَمَلُكَ", " — of a verb left out that the question shows: «your doing brought her to it»", " — sorunun gösterdiği mahzûf fiilin: «onu buna senin işin getirdi»"), p=".")]),
 SEN(9, "You do not spend on her.",
     "Ona harcamıyorsun.",
 [LA_NAFIYA(), VERB("تُنْفِقُ", "anfaqa", "u", form="form-iv-verbs", hid="أَنْتَ", ref=UM,
       cl=(" — وَالْجُمْلَةُ مُسْتَأْنَفَةٌ تُبَيِّنُ «عَمَلُكَ»", "; the sentence starts afresh, explaining «your doing»", "; cümle «amelüke»yi açıklayan müste'nefe")),
  PRON_J("عَلَيْهَا", "ala", "هَا", H("بِـ«تُنْفِقُ»", "«spend»", "«tünfiku»ya"), ref=JR, p=".")]),
 SEN(10, "He said: I — by God — will not deceive you about your children,",
     "Dedi ki: Vallahi ben seni çocukların konusunda aldatmam;",
 [QALA_HID(UM, pre=("fa",)), INNI(),
  NOTE(WALLAHI(), " — وَالْقَسَمُ مُعْتَرِضٌ بَيْنَ اسْمِ إِنَّ وَخَبَرِهَا لَا مَحَلَّ لَهُ، وَجَوَابُهُ مَحْذُوفٌ دَلَّ عَلَيْهِ الْخَبَرُ",
       "; the oath is set between inna's noun and its predicate, with no seat; its answer is left out, the predicate showing it",
       "; kasem inne'nin ismiyle haberi arasına girmiştir, mahalli yoktur; cevabı mahzûf, haber ona delâlet eder"),
  MA_NAFIYA(),
  VERB("أَغُرُّكَ", "gharra", "u", g=["doubled-verbs"], hid="أَنَا", ref=UM, enc="كَ", encref=AA, cl=KH_INNA_CL),
  PREPT("مِنْ", "min", H("بِـ«أَغُرُّ»", "«deceive»", "«eğurru»ya")),
  NOUN("وَلَدِكَ", "walad", "majr", enc="كَ", ref=AA, p="؛")]),
 SEN(11, "so spend amply on your children, O man!",
     "o hâlde çocuklarına bol harca, ey adam!",
 [VERB("فَأَوْسِعْ", "awsaa", "amr", form="form-iv-verbs", g=["mithal-verbs"], pre=("fa-isti",)),
  PREPT("عَلَى", "ala", H("بِـ«أَوْسِعْ»", "«spend amply»", "«evsi'»e")), NOUN("وَلَدِكَ", "walad", "majr", enc="كَ", ref=AA),
  AYYUHA(), AYY_NAAT("الرَّجُلُ", "rajul", p=".")]),
]
CHAPS = [S1]
NEW_GLOSS = {
 "humayd": NP("حُمَيْد", "Ḥumayd — a man's name (here Ḥumayd al-Ṭawīl, the Baṣran Successor)", "Humeyd — erkek adı (burada Basralı tâbiî Humeyd et-Tavîl)"),
 "jariya-girl": NN("جَارِيَة", "ج ر ي", "a girl, a young woman (pl. جَوَارٍ)", "kız, genç kız (çoğ. cevârî)", level=3),
 "hazal": NN("هُزَال", "ه ز ل", "thinness, emaciation", "zayıflık, cılızlık"),
 "awsaa": NV("أَوْسَعَ", "و س ع", "IV", "to be generous, to spend amply (أَوْسَعَ عَلَى عِيَالِهِ)", "bol harcamak, (ailesine) genişlik vermek"),
}
V_NEW = {"awsaa": SG.derived(SG.B4, SG.W4, "ُ", "أَوْسَع", "وسِع", "أَوْسِع", "إِيسَاع", "مُوسِع", "مُوسَع", "أُوسِعَ", "يُوسَعُ",
                             "مِثَالٌ وَاوِيٌّ مِنْ بَابِ الْإِفْعَالِ: أَوْسَعَ عَلَى عِيَالِهِ يُوسِعُ إِيسَاعًا: كَثَّرَ نَفَقَتَهُمْ.")}
GLOSS_HERE = {"fadl-alam": ("al-Faḍl — here ʿĀrim's father (Muḥammad ibn al-Faḍl al-Sadūsī, called ʿĀrim)", "el-Fadl — burada Ârim'in babası (Ârim lakaplı Muhammed b. el-Fadl es-Sedûsî)"),
              "hammad-name": ("Ḥammād (ibn Salama, the Baṣran master of ḥadīth)", "Hammâd (b. Seleme, Basralı hadis imamı)"),
              "hasan-name": ("al-Ḥasan (al-Baṣrī, the Successor)", "Hasan (el-Basrî, tâbiî)"),
              "lb-tasha": ("to be light-headed, to stagger (طَاشَ يَطِيشُ طَيْشًا)", "hafiflemek, sendelemek (طَاشَ يَطِيشُ طَيْشًا)")}
HOCA = [("«هُزَالًا» parsed as a tamyīz of the relation (her thinness made her stagger); a mafʿūl li-ajlih («from thinness») is also said",
         "«hüzâlen» nisbet temyîzi olarak i'râb edildi (zayıflığı onu sendeletti); mef'ûlün leh («zayıflıktan») de denir"),
        ("«عَمَلُكَ» parsed as the doer of a verb the question shows («بَلَغَ بِهَا عَمَلُكَ»); a mubtadaʾ with its khabar left out is the other reading",
         "«amelüke» sorunun gösterdiği mahzûf fiilin fâili olarak i'râb edildi; haberi mahzûf mübtedâ da olabilir"),
        ("«أَغُرُّكَ مِنْ وَلَدِكَ» — read from غَرَّ «to deceive» («I will not let you be deceived about your children», i.e. the treasury will not keep them); the sense wants checking",
         "«eğurruke min veledike» — غَرَّ «aldatmak»tan okundu («çocukların konusunda seni aldatmam», yani beytülmâl onları geçindirmez); mânâ kontrol edilmeli"),
        ("the second «أخبرنا» has no «قال» before it in the e-text: read as ʿĀrim's words, as printed", "ikinci «أخبرنا»dan önce e-metinde «قال» yok: baskıdaki gibi Ârim'in sözü olarak okundu")]
MANIFEST = manifest_tabaqat(SLUG, 2, {"ar": "جَارِيَةٌ تَطِيشُ هُزَالًا", "en": "The Thin Girl", "tr": "Zayıf Kız"},
  {"ar": "عُمَرُ يَرَى حَفِيدَتَهُ ضَعِيفَةً", "en": "ʿUmar sees his granddaughter weak with hunger", "tr": "Ömer torununu açlıktan zayıf düşmüş görür"}, "sahaba",
  "ʿUmar ibn al-Khaṭṭāb's entry, vol. 3, printed p. 210 (Shamela p. 888)", "Ömer b. el-Hattâb maddesi, cilt 3, matbû s. 210 (Şâmile s. 888)", "تَرْجَمَةُ عُمَرَ بْنِ الْخَطَّابِ، الْجُزْءُ ٣، ص ٢١٠ (الشَّامِلَةُ ص ٨٨٨)",
  "al-Ḥasan's khabar whole, from «قال: أخبرنا عارم بن الفضل» to «فأوسع على ولدك أيها الرجل.»", "Hasan'ın haberinin tamamı, «قال: أخبرنا عارم بن الفضل»den «فأوسع على ولدك أيها الرجل.»a kadar",
  "خَبَرُ الْحَسَنِ كُلُّهُ، مِنْ «قَالَ: أَخْبَرَنَا عَارِمُ بْنُ الْفَضْلِ» إِلَى «فَأَوْسِعْ عَلَى وَلَدِكَ أَيُّهَا الرَّجُلُ»", hoca=HOCA)
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
