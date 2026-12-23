"""Author content/samples/adhkiya-al-asad-al-marid — the sick lion, the wolf and the fox (v376-STO).

RECEIVED TEXT, VERBATIM: Ibn al-Jawzī, Kitāb al-Adhkiyāʾ (Shamela 6938), p. 241 (Shamela p. 237), told from al-Shaʿbī:
research/sources/adhkiya-al-asad-al-marid-src.txt.
Run: python3 tools/authoring/author_adhkiya_al_asad_al_marid.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "adhkiya-al-asad-al-marid"
LION = ("الْأَسَدِ", "the lion", "aslan"); FOX = ("الثَّعْلَبِ", "the fox", "tilki"); WOLF = ("الذِّئْبِ", "the wolf", "kurt")
FI = ("الْخَرَزَةِ", "the bead", "boncuk")
TITLES = [{"ar": "الْأَسَدُ الْمَرِيضُ", "en": "The Sick Lion", "tr": "Hasta Aslan"}]
def DHI(full, role, case=None, **k): return NOUN(full, "dhib", role, case, **k)
S1 = [
 SEN(1, "Al-Shaʿbī said: The lion fell ill, and the beasts came to visit him, all but the fox.", "Şa'bî dedi ki: Aslan hastalandı; tilki hariç bütün yırtıcılar onu ziyarete geldi.",
 [QALA_AFTER(), NAME("الشَّعْبِيُّ", "shabi", "fail", p=":"),
  VERB("مَرِضَ", "marida", "m", doer_after=True, cl=MAQUL), NOUN("الْأَسَدُ", "asad", "fail", p="،"),
  VERB("فَعَادَهُ", "ada-visit", "m", g=["hollow-verbs"], enc="هُ", encref=LION, doer_after=True, pre=("fa",)), NOUN("السِّبَاعُ", "sabu", "fail"),
  PART("مَا", "ma-masdariyya", "حَرْفٌ مَصْدَرِيٌّ مَبْنِيٌّ عَلَى السُّكُونِ.", "مَا of the maṣdar; it makes what follows it a verb, not a jarr letter.", "«Mâ» masdariyye; sonrasının harf değil fiil olduğunu gösterir.", ["anwa-ma"]),
  tok("خَلَا", "khala-except", "verb", ["istithna"], "فِعْلٌ مَاضٍ جَامِدٌ لِلِاسْتِثْنَاءِ مَبْنِيٌّ عَلَى الْفَتْحِ الْمُقَدَّرِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ وُجُوبًا.",
      "A frozen past verb of exception, built on a fatḥa estimated on the alif; its doer is hidden, necessarily.", "İstisnâ için câmid mâzî fiil, elif üzerinde takdîrî fetha üzere mebnî; fâili vücûben gizlidir."),
  NOUN("الثَّعْلَبَ", "thalab", "maful", note=(" — وَهُوَ الْمُسْتَثْنَى", " — the thing excepted", " — istisnâ edilen odur"), g=["istithna"], p=".")]),
 SEN(2, "The wolf said: «O King, you fell ill, and the beasts have visited you, except the fox.»", "Kurt dedi ki: «Ey kral! Hastalandın; tilki dışında bütün yırtıcılar seni ziyaret etti.»",
 [QALA_AFTER(pre=("fa",)), DHI("الذِّئْبُ", "fail", p=":"), AYYUHA(), AYY_NAAT("الْمَلِكُ", "malik-king", p="،"),
  VERB("مَرِضْتَ", "marida", "mta", cl=MAQUL), VERB("فَعَادَكَ", "ada-visit", "m", g=["hollow-verbs"], enc="كَ", encref=LION, doer_after=True, pre=("fa",)),
  NOUN("السِّبَاعُ", "sabu", "fail"),
  PART("إِلَّا", "illa", "حَرْفُ اسْتِثْنَاءٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "إِلَّا «except», the particle of exception.", "«İllâ» istisnâ harfi.", ["istithna"]),
  tok("الثَّعْلَبَ", "thalab", "noun", ["istithna"], "مُسْتَثْنًى مَنْصُوبٌ بِالْفَتْحَةِ.", "The thing excepted, in nasb by the fatḥa.", "Müstesnâ, fetha ile mansûb.", punct=".")]),
 SEN(3, "He said: «When he comes, let me know.»", "Aslan: «Gelince bana haber ver» dedi.",
 [QALA_HID(LION), IDHA_SH(pre=("fa-isti",)), VERB("حَضَرَ", "hadara", "m", hid="هُوَ", ref=FOX, cl=IDHA_SHART),
  VERB("فَأَعْلِمْنِي", "aalama", "amr", g=["imperative-amr"], form="form-iv-verbs", enc="نِي", encref=LION, pre=("fa-jaw",), cl=JAWAB_IDHA, p=".")]),
 SEN(4, "That reached the fox, and he came.", "Bu söz tilkiye ulaştı; tilki de geldi.",
 [VERB("فَبَلَغَ", "balagha", "m", doer_after=True, pre=("fa",)),
  ISHARA_T("ذَلِكَ", "dhalika", "فِي مَحَلِّ رَفْعٍ فَاعِلٌ، وَاللَّامُ لِلْبُعْدِ، وَالْكَافُ لِلْخِطَابِ", "in the seat of raf' as the doer", "mahallen merfû fâil", built="السُّكُونِ", g=["fail"]),
  NOUN("الثَّعْلَبَ", "thalab", "maful"), VERB("فَجَاءَ", "jaa", "m", g=["hollow-verbs", "mahmuz-verbs"], hid="هُوَ", ref=FOX, pre=("fa",), p=".")]),
 SEN(5, "The lion said to him: «O Abū al-Ḥuṣayn, I fell ill, and all the beasts visited me, but you did not visit me!»", "Aslan ona dedi ki: «Ey Ebü'l-Husayn! Hastalandım; yırtıcıların hepsi beni ziyaret etti, sen etmedin!»",
 [QALA_AFTER(pre=("fa",)), PRON_J("لَهُ", "li", "هُ", hg("قَالَ", "said", "«kâle»ye"), ref=FOX), NOUN("الْأَسَدُ", "asad", "fail", p=":"),
  YA(), NOUN("أَبَا", "ab", "munada", sign="5", mudaf=True), NAME("الْحُصَيْنِ", "husayn-fox", "mi", p="،"),
  VERB("مَرِضْتُ", "marida", "mtu", cl=MAQUL), VERB("فَعَادَنِي", "ada-visit", "m", g=["hollow-verbs"], enc="نِي", encref=LION, doer_after=True, pre=("fa",)),
  NOUN("السِّبَاعُ", "sabu", "fail"), NOUN("كُلُّهُمْ", "kull", "tawkid", "raf", enc="هُمْ", ref=("السِّبَاعِ", "the beasts", "yırtıcılar"), of=("السِّبَاعُ", "the beasts", "yırtıcılar")),
  LAM_J(pre=("wa",)), VERB("تَعُدْنِي", "ada-visit", "uj", g=["hollow-verbs"], hid="أَنْتَ", ref=FOX, enc="نِي", encref=LION),
  PART("أَنْتَ", "anta", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ تَوْكِيدٌ لَفْظِيٌّ لِلْفَاعِلِ الْمُسْتَتِرِ.", "«you», a detached pronoun that strengthens the hidden doer, in the seat of raf'.", "«sen», gizli fâili te'kîd eden munfasıl zamir, mahallen merfû.", ["al-tawkid-al-lafzi-wal-manawi", "al-mabni-wal-mudmar"], pos="pron", p=".")]),
 SEN(6, "He said: «The King's illness reached me, and I have been in search of the medicine for it.»", "Tilki dedi ki: «Kralın hastalığını duydum; onun ilacını arıyordum.»",
 [QALA_HID(FOX), VERB("بَلَغَنِي", "balagha", "m", enc="نِي", encref=FOX, doer_after=True, cl=MAQUL), NOUN("مَرَضُ", "marad", "fail", mudaf=True), NOUN("الْمَلِكِ", "malik-king", "mi"),
  KANA("فَكُنْتُ", "mtu", pre=("fa",)), PREPT("فِي", "fi", KHM("خَبَرِ كَانَ", "predicate of كَانَ", "kâne'nin haberine")),
  NOUN("طَلَبِ", "talab", "majr", by="فِي", mudaf=True), NOUN("الدَّوَاءِ", "dawa-medicine", "mi"),
  PRON_J("لَهُ", "li", "هُ", KHM("حَالٍ مِنَ «الدَّوَاءِ»", "ḥāl of «the medicine»", "«ed-devâ»nın hâline"), ref=("الْمَرَضِ أَوِ الْمَلِكِ", "the illness, or the King", "hastalık ya da kral"), p=".")]),
 SEN(7, "He said: «And what have you found?»", "Aslan: «Peki ne buldun?» dedi.",
 [QALA_HID(LION), NOUN("فَأَيَّ", "ayy", "maful", mudaf=True, pre=("fa-isti",), note=(" — مُقَدَّمٌ وُجُوبًا، لِأَنَّهُ اسْمُ اسْتِفْهَامٍ", " — placed first, necessarily: it is a question noun", " — soru ismi olduğu için öne alınması vâcibdir"), g=["al-istifham"]),
  NOUN("شَيْءٍ", "shay", "mi"), VERB("أَصَبْتَ", "asaba", "mta", g=["hollow-verbs"], form="form-iv-verbs", cl=MAQUL, p="؟")]),
 SEN(8, "He said: «They told me: a bead in the wolf's leg; it must be taken out.»", "Tilki: «Bana dediler ki: kurdun bacağında bir boncuk; onun çıkarılması gerek» dedi.",
 [QALA_HID(FOX), QALU(("النَّاسِ", "people", "insanlar"), p=None), PRON_J("لِي", "li", "ي", hg("قَالُوا", "they told", "«kâlû»ya"), ref=FOX, p=":"),
  NOUN("خَرَزَةٌ", "kharaza", "khmh", note=(" (أَيْ: دَوَاؤُهُ خَرَزَةٌ)", " (that is: his medicine is a bead)", " (yani: ilacı bir boncuktur)")),
  PREPT("فِي", "fi", KHM("نَعْتٍ لِـ«خَرَزَةٌ»", "adjective of «bead»", "«harazetün»ün na'tına")), NOUN("سَاقِ", "saq", "majr", by="فِي", mudaf=True), DHI("الذِّئْبِ", "mi"),
  VERB("يَنْبَغِي", "inbagha", "uy", g=["naqis-verbs"], form="form-vii-verbs", note=("، وَفَاعِلُهُ الْمَصْدَرُ الْمُؤَوَّلُ بَعْدَهُ", "; its doer is the maṣdar after it", "; fâili sonrasındaki masdardır")),
  AN_M(("فِي مَحَلِّ رَفْعٍ فَاعِلُ «يَنْبَغِي»", "the doer of «it must», in the seat of raf'", "«yenbağî»nin fâilidir, mahallen merfû")),
  tok("تُخْرَجَ", "akhraja", "verb", ["form-iv-verbs", "naib-al-fail"], "فِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَنْصُوبٌ بِـ«أَنْ» وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ، وَنَائِبُ الْفَاعِلِ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هِيَ، يَعُودُ عَلَى الْخَرَزَةِ.",
      "A present verb in the passive, in nasb after أَنْ, by the fatḥa; its deputy doer is the hidden «it» (the bead).", "«En» ile mansûb meçhul muzâri, fetha ile; nâib-i fâili gizli «hiye» (boncuk).", punct=".")]),
 SEN(9, "The lion struck the wolf's leg with his claws,", "Aslan pençeleriyle kurdun bacağına vurdu;",
 [VERB("فَضَرَبَ", "daraba", "m", doer_after=True, pre=("fa",)), NOUN("الْأَسَدُ", "asad", "fail"),
  NOUN("بِمَخَالِيبِهِ", "mikhlab", "majr", pre=("bi",), enc="هِ", ref=LION, note=HG(hg("ضَرَبَ", "struck", "«darabe»ye"))), NOUN("سَاقَ", "saq", "maful", mudaf=True), DHI("الذِّئْبِ", "mi", p="،")]),
 SEN(10, "and the fox slipped away, went out, and sat down by the road.", "tilki ise sıvışıp çıktı ve yolun üstüne oturdu.",
 [VERB("فَانْسَلَّ", "insalla", "m", g=["doubled-verbs"], form="form-vii-verbs", doer_after=True, pre=("fa",)), NOUN("الثَّعْلَبُ", "thalab", "fail"),
  VERB("وَخَرَجَ", "kharaja", "m", hid="هُوَ", ref=FOX, pre=("wa",)), VERB("فَقَعَدَ", "qaada", "m", hid="هُوَ", ref=FOX, pre=("fa",)),
  PREPT("عَلَى", "ala", hg("قَعَدَ", "sat", "«ka'ade»ye")), NOUN("الطَّرِيقِ", "tariq", "majr", by="عَلَى", p=".")]),
 SEN(11, "The wolf passed by him, with the blood running down him.", "Kurt, üzerinden kan akarken onun yanından geçti.",
 [VERB("فَمَرَّ", "marra", "m", g=["doubled-verbs"], doer_after=True, pre=("fa",)), PRON_J("بِهِ", "bi", "هِ", hg("مَرَّ", "passed", "«merra»ya"), ref=FOX), DHI("الذِّئْبُ", "fail"),
  NOUN("وَالدَّمُ", "dam", "mubt", pre=("wa-hal",), note=HAL_WAW), VERB("يَسِيلُ", "sala", "u", g=["hollow-verbs"], hid="هُوَ", ref=("الدَّمِ", "the blood", "kan"), cl=KH_MUB_CL),
  PRON_J("عَلَيْهِ", "ala", "هِ", hg("يَسِيلُ", "running", "«yesîlü»ye"), ref=WOLF, p=".")]),
 SEN(12, "The fox said to him: «O you of the red shoe!", "Tilki ona dedi ki: «Ey kırmızı mestli!",
 [QALA_AFTER(pre=("fa",)), PRON_J("لَهُ", "li", "هُ", hg("قَالَ", "said", "«kâle»ye"), ref=WOLF), NOUN("الثَّعْلَبُ", "thalab", "fail", p=":"),
  YA(), NOUN("صَاحِبَ", "sahib", "munada", mudaf=True), NOUN("الْخُفِّ", "khuff", "mi"), NOUN("الْأَحْمَرِ", "ahmar", "naat", "jarr", of=("الْخُفِّ", "the shoe", "mest"), p="،")]),
 SEN(13, "When you sit with a ruler after this, watch what comes out of your head.»", "Bundan sonra bir sultanın yanında oturduğunda, başından ne çıktığına dikkat et.»",
 [IDHA_SH(), VERB("قَعَدْتَ", "qaada", "mta", cl=IDHA_SHART), NOUN("بَعْدَ", "bada", "zarf", mudaf=True, note=(" — مُتَعَلِّقٌ بِـ«قَعَدْتَ»", " — it hangs on «sit»", " — «ka'adte»ye müteallik")),
  HADHA("فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "in the seat of jarr, the second term", "mahallen mecrûr muzâfun ileyh", g=["idafa-definiteness"]),
  NOUN("عِنْدَ", "inda", "zarf", mudaf=True, note=(" — ظَرْفُ مَكَانٍ مُتَعَلِّقٌ بِـ«قَعَدْتَ»", " — of place; it hangs on «sit»", " — mekân zarfı; «ka'adte»ye müteallik")), NOUN("سُلْطَانٍ", "sultan", "mi"),
  VERB("فَانْظُرْ", "nazara", "amr", g=["imperative-amr"], pre=("fa-jaw",), cl=JAWAB_IDHA),
  PART("مَا", "ma-mawsula", "اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ.", "«what», a relative, built on sukūn, in the seat of nasb as the object.", "«Mâ» ism-i mevsûl, sükûn üzere mebnî, mahallen mansûb mef'ûlün bih.", ["ism-mawsul"], pos="pron"),
  VERB("يَخْرُجُ", "kharaja", "u", hid="هُوَ", ref=("مَا", "what", "«mâ»"), cl=SILA_), PREPT("مِنْ", "min", hg("يَخْرُجُ", "comes out", "«yahrucü»ye")), NOUN("رَأْسِكَ", "ras", "majr", by="مِنْ", enc="كَ", ref=WOLF, p=".")]),
]
NEW = {
 "husayn-fox": NP("الْحُصَيْن", "al-Ḥuṣayn — in «Abū al-Ḥuṣayn», the Arabs' by-name for the fox", "el-Husayn — «Ebü'l-Husayn», Arapların tilkiye verdiği künye", level=3),
 "kharaza": NN("خَرَزَة", "خ ر ز", "a bead", "boncuk", level=3),
 "mikhlab": NN("مِخْلَب", "خ ل ب", "a claw (pl. مَخَالِب; here مَخَالِيب)", "pençe (ç. مَخَالِب; burada مَخَالِيب)", level=3),
 "insalla": NV("اِنْسَلَّ", "س ل ل", "VII", "to slip out unseen", "sıvışmak, gizlice sıyrılmak", level=4),
}
V_NEW = {"insalla": LIKE("ishtadda", [("ش", "ن"), ("ت(?=[َّ]*د)", "س"), ("د", "ل")], bab="الْبَابُ السَّابِعُ: اِنْفَعَلَ يَنْفَعِلُ اِنْفِعَالًا", wazn="اِنْفَعَلَ يَنْفَعِلُ", masdar="اِنْسِلَال", ismFail="مُنْسَلّ", ismMaful=None, note="مُضَاعَفٌ مِنْ بَابِ الِانْفِعَالِ، لَازِمٌ: اِنْسَلَّ مِنَ الْقَوْمِ: خَرَجَ فِي خُفْيَةٍ.")}
GLOSS_HERE = {"qaada": ("to sit, to sit down", "oturmak"), "sahib": ("the owner of, he of (صَاحِبُ الْخُفِّ: he of the shoe)", "sahibi, -li («sâhibü'l-huff»: mestli)"),
              "khuff": ("a leather sock or light boot — the wolf's bloody leg looks like a red one", "mest, hafif çizme — kurdun kanlı bacağı kırmızı bir meste benzer"),
              "asaba": ("to find, to hit upon", "bulmak, isabet etmek"), "aalama": ("to let (someone) know", "haber vermek, bildirmek"),
              "khala-except": ("«except» (مَا خَلَا: a frozen verb; what follows is in nasb)", "«hariç» («mâ halâ»: câmid fiil; sonrası mansûb)"),
              "ayy": ("which? what? (أَيَّ شَيْءٍ: what thing?)", "hangi? («eyye şey'in»: neyi?)")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "ذِئْبٌ يَشِي بِالثَّعْلَبِ، وَثَعْلَبٌ يُجِيبُ", "en": "The wolf tells on the fox; the fox has the last word", "tr": "Kurt tilkiyi ihbar eder; son sözü tilki söyler"},
    "adhkiya", ("ص ٢٤١ (صَفْحَةُ الشَّامِلَةِ ٢٣٧)", "p. 241 (Shamela p. 237)", "s. 241 (Şâmile s. 237)"),
    ("مِنْ «قَالَ الشَّعْبِيُّ: مَرِضَ الْأَسَدُ» إِلَى «مَا يَخْرُجُ مِنْ رَأْسِكَ»", "one whole tale, from «قال الشعبي مرض الأسد» to «ما يخرج من رأسك»", "«قال الشعبي مرض الأسد»den «ما يخرج من رأسك»e kadar tam bir hikâye"),
    hoca=[("«أَبَا الْحُصَيْنِ», the fox's by-name, vowelled with ḍamma (al-Ḥuṣayn)", "tilkinin künyesi «أَبَا الْحُصَيْنِ» damme ile (el-Husayn) harekelendi"),
          ("«خَرَزَةٌ» read as the predicate of a mubtadaʾ left unsaid (his medicine is a bead in the wolf's leg); a mubtadaʾ with «يَنْبَغِي …» for its predicate is also possible", "«خَرَزَةٌ» mahzûf mübtedânın haberi okundu (ilacı, kurdun bacağındaki bir boncuktur); haberi «يَنْبَغِي …» olan mübtedâ da mümkündür"),
          ("«مخاليبه» kept with its ya (the dictionaries' plural is مَخَالِب)", "«مخاليبه» yâsıyla bırakıldı (sözlüklerdeki çoğul مَخَالِب)")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
