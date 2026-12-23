"""Author content/samples/bayan-jurh-al-lisan — the wound of the tongue (v379-STO).

RECEIVED TEXT, VERBATIM but for ONE printed slip: Kalīla wa-Dimna, bāb al-būm wa-l-ghirbān (Shamela 26537), p. 212: «ونلر» → «ونار», witness Ibn Qutayba,
ʿUyūn al-akhbār: research/sources/bayan-jurh-al-lisan-src.txt.
Run: python3 tools/authoring/author_bayan_jurh_al_lisan.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories379_common import *

SLUG = "bayan-jurh-al-lisan"
TREES = ("الشَّجَرِ", "the trees", "ağaçlar"); SWORD = ("السَّيْفِ", "the sword", "kılıç"); FLESH = ("اللَّحْمِ", "the flesh", "et"); TONGUE = ("اللِّسَانِ", "the tongue", "dil"); BLADE = ("النَّصْلِ", "the arrowhead", "temren"); LIKES = ("أَشْبَاهِ النَّصْلِ", "what is like the arrowhead", "temren gibi olanlar")
TITLES = [{"ar": "جُرْحُ اللِّسَانِ", "en": "The Wound of the Tongue", "tr": "Dilin Yarası"}]
def LAM_N(full, lex, h, **k): return NOUN(full, lex, "majr", pre=tuple(k.pop("before", ())) + ("li",), note=HG(h), **k)
KH_AN = KHABAR_ANNA("أَنَّ")
S1 = [
 SEN(1, "Now then: know that trees are cut with the axe, and then they sprout again;", "İmdi bil ki ağaç balta ile kesilir, sonra yeniden biter;",
 [PART("وَبَعْدُ", "badu-after", "ظَرْفٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ نَصْبٍ، لِقَطْعِهِ عَنِ الْإِضَافَةِ لَفْظًا لَا مَعْنًى، وَالتَّقْدِيرُ: وَبَعْدَ مَا تَقَدَّمَ.", "«after that, now then» — an adverb built on ḍamma, in the seat of nasb, because the word it was annexed to is left out but meant.", "«imdi, bundan sonra» — muzâfun ileyhi lafzen düşüp mânâda kaldığı için damme üzere mebnî zarf, mahallen mansûb.", ["al-ghayat-wa-baqiyyat-al-zuruf-al-mabniyya", "maful-fih"], pre=("wa-isti",), pos="noun"),
  VERB("فَاعْلَمْ", "alima", "amr", g=["imperative-amr"], pre=("fa-fas",)), INNA_P("أَنَّ", "anna", cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ سَدَّ مَسَدَّ مَفْعُولَيْ «اعْلَمْ»", "; the maṣdar it makes stands for the two objects of «know»", "; yaptığı masdar «i'lem»in iki mef'ûlünün yerini tutar")), NOUN("الْفَأْسَ", "fas", "isminna-anna"),
  VERB("يُقْطَعُ", "qataa", "pu", g=["naib-al-fail"], cl=KH_AN, doer_after=False, note=("، وَنَائِبُ الْفَاعِلِ بَعْدَهُ", "; its deputy doer follows", "; nâib-i fâili sonra gelir")), PRON_J("بِهِ", "bi", "هِ", hg("يُقْطَعُ", "are cut", "«yuktau»ya"), ref=("الْفَأْسِ", "the axe", "balta")), NOUN("الشَّجَرُ", "shajar", "naib"),
  VERB("فَيَعُودُ", "ada-return", "u", g=["hollow-verbs"], hid="هُوَ", ref=TREES, pre=("fa",)), VERB("يَنْبُتُ", "nabata", "u", hid="هُوَ", ref=TREES, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ (وَقِيلَ: خَبَرُ «يَعُودُ» بِمَعْنَى يَصِيرُ)", "; the clause is a ḥāl, in the seat of nasb (some take «return» as a sister of كَانَ, and this as its predicate)", "; cümle hâl olarak mahallen mansûb («yeûdü»yü «olur» anlamında alıp haberi sayan da vardır)"), p="،")]),
 SEN(2, "the sword cuts the flesh, and then it comes round and heals;", "kılıç eti keser, sonra et yine iyileşir;",
 [NOUN("السَّيْفُ", "sayf", "mubt"), VERB("يَقْطَعُ", "qataa", "u", hid="هُوَ", ref=SWORD, cl=KH_MUB_CL), NOUN("اللَّحْمَ", "lahm", "maful"), THUMMA(), VERB("يَعُودُ", "ada-return", "u", g=["hollow-verbs"], hid="هُوَ", ref=FLESH), VERB("فَيَنْدَمِلُ", "indamala", "u", form="form-vii-verbs", hid="هُوَ", ref=FLESH, pre=("fa",), p="،")]),
 SEN(3, "but the tongue, its wound does not heal and the places it cuts are not cured.", "dilin ise yarası kapanmaz, kestiği yerler tedavi olmaz.",
 [NOUN("وَاللِّسَانُ", "lisan", "mubt", pre=("wa",)), LA_NAFIYA(), VERB("يَنْدَمِلُ", "indamala", "u", form="form-vii-verbs", doer_after=True, cl=KH_MUB_CL), NOUN("جُرْحُهُ", "jurh", "fail", enc="هُ", ref=TONGUE),
  LA_NAFIYA(pre=("wa",)), VERB("تُؤْسَى", "asa-heal", "pua", g=["naqis-verbs", "naib-al-fail"], note=("، وَنَائِبُ الْفَاعِلِ بَعْدَهُ", "; its deputy doer follows", "; nâib-i fâili sonra gelir")), NOUN("مَقَاطِعُهُ", "maqta-cut", "naib", enc="هُ", ref=TONGUE, p=".")]),
 SEN(4, "The head of an arrow goes out of sight in the flesh, then it is pulled and comes out;", "Okun temreni ete gömülür, sonra çekilir ve çıkar;",
 [NOUN("وَالنَّصْلُ", "nasl", "mubt", pre=("wa-isti",)), PREPT("مِنَ", "min", KHM("حَالٍ مِنَ «النَّصْلِ»", "ḥāl of «the head»", "«en-nasl»ın hâline")), NOUN("السَّهْمِ", "sahm", "majr", by="مِنْ"), VERB("يَغِيبُ", "ghaba", "u", g=["hollow-verbs"], hid="هُوَ", ref=BLADE, cl=KH_MUB_CL), PREPT("فِي", "fi", hg("يَغِيبُ", "goes out of sight", "«yagîbü»ye")), NOUN("اللَّحْمِ", "lahm", "majr", by="فِي"),
  THUMMA(), VERB("يُنْزَعُ", "nazaa", "pu", g=["naib-al-fail"], hid="هُوَ", ref=BLADE), VERB("فَيَخْرُجُ", "kharaja", "u", hid="هُوَ", ref=BLADE, pre=("fa",), p="،")]),
 SEN(5, "but the arrowheads of speech, once they reach the heart, are not pulled out and are not drawn forth.", "sözün temrenleri ise kalbe ulaştı mı ne çekilir ne çıkarılır.",
 [NOUN("وَأَشْبَاهُ", "shibh", "mubt", mudaf=True, pre=("wa",)), NOUN("النَّصْلِ", "nasl", "mi"), PREPT("مِنَ", "min", KHM("حَالٍ مِنَ «أَشْبَاهُ»", "ḥāl of «what is like»", "«eşbâh»ın hâline")), NOUN("الْكَلَامِ", "kalam", "majr", by="مِنْ"),
  IDHA_SH(), VERB("وَصَلَتْ", "wasala", "mt", g=["mithal-verbs"], hid="هِيَ", ref=LIKES, cl=IDHA_SHART), PREPT("إِلَى", "ila", hg("وَصَلَتْ", "reach", "«vasalet»e")), NOUN("الْقَلْبِ", "qalb", "majr", by="إِلَى"),
  LAM_J(), VERB("تُنْزَعْ", "nazaa", "puj", g=["naib-al-fail"], hid="هِيَ", ref=LIKES, cl=(" — وَالْجُمْلَةُ جَوَابُ «إِذَا»، وَإِذَا وَجَوَابُهَا خَبَرُ «أَشْبَاهُ»", "; the clause answers «once», and the whole is the predicate of «the arrowheads»", "; cümle «izâ»nın cevabıdır; tamamı «eşbâh»ın haberidir")),
  LAM_J(pre=("wa",)), VERB("تُسْتَخْرَجْ", "istakhraja", "puj", g=["naib-al-fail"], form="form-x-verbs", hid="هِيَ", ref=LIKES, p=".")]),
 SEN(6, "Every blaze has something that puts it out:", "Her yangının bir söndüreni vardır:",
 [NOUN("وَلِكُلِّ", "kull", "majr", pre=("wa-isti", "li"), mudaf=True, note=HG(FIRST)), NOUN("حَرِيقٍ", "hariq", "mi"), NOUN("مُطْفِئٌ", "mutfi", "mubtm", p=":")]),
 SEN(7, "for fire, water; for poison, medicine; for grief, patience;", "ateşin suyu, zehrin ilacı, üzüntünün sabrı vardır;",
 [NOUN("فَلِلنَّارِ", "nar", "majr", pre=("fa", "li"), note=HG(FIRST)), NOUN("الْمَاءُ", "ma-water", "mubtm", p="،"), NOUN("وَلِلسُّمِّ", "summ-poison", "majr", pre=("wa", "li"), note=HG(FIRST)), NOUN("الدَّوَاءُ", "dawa-medicine", "mubtm", p="،"), NOUN("وَلِلْحُزْنِ", "huzn", "majr", pre=("wa", "li"), note=HG(FIRST)), NOUN("الصَّبْرُ", "sabr", "mubtm", p="،")]),
 SEN(8, "but the fire of a grudge never dies down.", "kin ateşi ise asla sönmez.",
 [NOUN("وَنَارُ", "nar", "mubt", mudaf=True, pre=("wa",)), NOUN("الْحِقْدِ", "hiqd", "mi"), LA_NAFIYA(), VERB("تَخْبُو", "khaba-dying", "uw", g=["naqis-verbs"], hid="هِيَ", ref=("نَارِ الْحِقْدِ", "the fire of a grudge", "kin ateşi"), cl=KH_MUB_CL), NOUN("أَبَدًا", "abad-eternity", "zarf", p=".")]),
 SEN(9, "And you, company of crows, have planted between us and you the trees of grudge, enmity and hatred.", "Siz, ey kargalar topluluğu, bizimle aranıza kin, düşmanlık ve nefret ağaçları diktiniz.",
 [QAD_W(), VERB("غَرَسْتُمْ", "gharasa", "mtum"), NOUN("مَعَاشِرَ", "mashar", "munada", mudaf=True, dipt="muntaha", note=(" — وَحَرْفُ النِّدَاءِ مَحْذُوفٌ، وَالتَّقْدِيرُ: يَا مَعَاشِرَ (وَقِيلَ: مَنْصُوبٌ عَلَى الِاخْتِصَاصِ)", "; the calling particle is left out: «O company» (some take it as the noun of specification)", "; nidâ harfi mahzûftur: «ey topluluk» (ihtisâs üzere mansûb olduğu da söylenir)")), NOUN("الْغِرْبَانِ", "ghurab", "mi"),
  NOUN("بَيْنَنَا", "bayna", "zarf", enc="نَا", ref=("الْبُومِ", "the owls", "baykuşlar"), note=(" — مُتَعَلِّقٌ بِـ«غَرَسْتُمْ»", "; it hangs on «have planted»", "; «garastüm»e müteallik")), NOUN("وَبَيْنَكُمْ", "bayna", "zarf", enc="كُمْ", ref=("الْغِرْبَانِ", "the crows", "kargalar"), pre=("wa",), note=(" — مَعْطُوفٌ عَلَى «بَيْنَنَا»", " — conjoined to «between us»", " — «beynenâ»ya ma'tûf")),
  NOUN("شَجَرَ", "shajar", "maful", mudaf=True), NOUN("الْحِقْدِ", "hiqd", "mi"), NOUN("وَالْعَدَاوَةِ", "adawa", "atf", "jarr", of=("الْحِقْدِ", "grudge", "el-hıkd"), pre=("wa",)), NOUN("وَالْبَغْضَاءِ", "baghda", "atf", "jarr", of=("الْحِقْدِ", "grudge", "el-hıkd"), pre=("wa",), p=".")]),
]
NEW = {
 "indamala": NV("اِنْدَمَلَ", "د م ل", "VII", "(of a wound) to heal, to close", "(yara) iyileşmek, kapanmak", level=5),
 "maqta-cut": NN("مَقْطَع", "ق ط ع", "a place of cutting, a cut (pl. مَقَاطِع)", "kesik yeri, kesik (ç. مَقَاطِع)", level=4),
 "mutfi": NN("مُطْفِئ", "ط ف أ", "one who or that which puts out a fire (ism fāʿil of أَطْفَأَ)", "söndüren (أَطْفَأَ'nin ism-i fâili)", level=4),
 "hiqd": NN("حِقْد", "ح ق د", "a grudge, hidden hatred", "kin", level=4),
 "khaba-dying": NV("خَبَا", "خ ب و", "I", "(of a fire) to die down, to go out", "(ateş) sönmek, küllenmek", level=5),
 "baghda": NN("بَغْضَاء", "ب غ ض", "strong hatred", "şiddetli nefret", level=4),
}
if "summ-poison" not in KNOWN379: NEW["summ-poison"] = NN("سُمّ", "س م م", "poison (also سَمّ, سِمّ)", "zehir (سَمّ, سِمّ da denir)", level=3)
V_NEW = {
 "indamala": LIKE("inkasara", [("ك", "د"), ("س", "م"), ("ر", "ل")], masdar="اِنْدِمَال", ismFail="مُنْدَمِل", ismMaful=None, majhulMazi=None, majhulMudari=None, note="مِنْ بَابِ الِانْفِعَالِ، لَازِمٌ: اِنْدَمَلَ الْجُرْحُ: بَرِئَ وَالْتَحَمَ."),
 "khaba-dying": LIKE("naja-escape", [("ن(?=[َْ]*ج)", "خ"), ("ج", "ب")], masdar="خُبُوّ", ismFail="خَابٍ (الْخَابِي)", ismMaful=None, note="نَاقِصٌ وَاوِيٌّ مِنْ بَابِ نَصَرَ، لَازِمٌ: خَبَتِ النَّارُ تَخْبُو: سَكَنَ لَهَبُهَا."),
}
GLOSS_HERE = {"abad-eternity": ("eternity; أَبَدًا with a negation: never", "ebediyet; أَبَدًا nefiyle: asla"), "nasl": ("the iron head of an arrow", "ok temreni"), "ghaba": ("to go out of sight, to sink in", "görünmez olmak, gömülmek"), "mashar": ("a company, a people (pl. مَعَاشِر)", "topluluk, cemaat (ç. مَعَاشِر)"),
              "shibh": ("a like, what is like (pl. أَشْبَاه)", "benzer, gibi olan (ç. أَشْبَاه)"), "asa-heal": ("to treat, to cure (a wound)", "(yarayı) tedavi etmek")}
CHAPS = [S1]
CORR = [("ونلر", "وَنَارُ")]
MANIFEST = manifest376(SLUG, 4, TITLES[0],
    {"ar": "نَارُ الْحِقْدِ لَا تَخْبُو", "en": "The fire of a grudge does not die", "tr": "Kin ateşi sönmez"},
    "kalila", ("ص ٢١٢، بَابُ الْبُومِ وَالْغِرْبَانِ (صَفْحَةُ الشَّامِلَةِ ٢٠٤)", "p. 212, the bāb of the owls and the crows (Shamela p. 204)", "s. 212, baykuşlar ile kargalar bâbı (Şâmile s. 204)"),
    ("مِنْ «وَبَعْدُ فَاعْلَمْ» إِلَى «وَالْبَغْضَاءِ»، كَلَامُ الْبُومِ لِلْغُرَابِ", "from «وبعد فاعلم» to «والبغضاء»: the owl's words to the crow, nothing left out inside", "«وبعد فاعلم»den «والبغضاء»ya: baykuşun kargaya sözleri, içinden bir şey çıkarılmadı"),
    corrections=[("ونلر", "وَنَارُ")], witness=("ابْنِ قُتَيْبَةَ فِي «عُيُونِ الْأَخْبَارِ» عَنْ كِتَابٍ لِلْهِنْدِ: «وَنَارُ الْحِقْدِ لَا تَخْبُو»", "Ibn Qutayba, ʿUyūn al-akhbār (Dār al-Kutub al-ʿIlmiyya, 1418 AH; Shamela book 23790), quoting the same words: «ونار الحقد لا تخبو»", "İbn Kuteybe, Uyûnü'l-ahbâr (Dârü'l-Kütübi'l-İlmiyye, 1418; Şâmile kitap 23790), aynı sözleri nakleder: «ونار الحقد لا تخبو»"),
    hoca=[("«السَّيْفُ يَقْطَعُ» stands with no wāw before it, as printed", "«السَّيْفُ يَقْطَعُ» baskıdaki gibi vâvsızdır"),
          ("«يُقْطَعُ بِهِ» takes الفأس as masculine, as printed; the word is mostly feminine", "«يُقْطَعُ بِهِ» الفأس kelimesini baskıdaki gibi müzekker kullanır; kelime çoğunlukla müennestir"),
          ("the print has no stop between «ينبت» and «السيف», nor after «الدواء» and «الصبر»; the stops there are ours", "baskıda «ينبت» ile «السيف» arasında, «الدواء» ve «الصبر»den sonra işaret yoktur; oradaki işaretler bizimdir")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW, CORR=CORR)
