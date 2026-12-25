"""Author content/samples/tabaqat-taam-umar — «طَعَامُ عُمَرَ», the shelf «مِنَ الطَّبَقَاتِ الْكُبْرَى» (v372-STO; the v371-A kit and guards).

RECEIVED TEXT: Ibn Saʿd, al-Ṭabaqāt al-kubrā (ed. ʿAṭā; Shamela 1686), the Companions of Badr, ʿUmar ibn al-Khaṭṭāb's entry, vol. 3 p. 212
(Shamela p. 890): Ḥumayd ibn Hilāl's khabar whole, isnād included — «قال: أخبرنا إسماعيل بن إبراهيم الأسدي» … «لشاركتكم في لين عيشكم.».
Imported verbatim in v371-I. The exact passage: research/sources/tabaqat-taam-umar-src.txt. No correction. Every vowel is ours.
Run: python3 tools/authoring/author_tabaqat_taam_umar.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from imports371_common import *

SLUG = "tabaqat-taam-umar"
AKH = H("بِـ«أَخْبَرَنَا»", "«told us»", "«ahberanâ»ya")
UMR = ("عُمَرَ", "ʿUmar", "Ömer")
HF = ("حَفْصٍ", "Ḥafṣ", "Hafs")
DQ = ("الدَّقِيقِ", "the flour", "un")
ZB = ("الصَّاعِ", "the measure of raisins", "kuru üzüm ölçeği")
THUMMA = lambda: PART("ثُمَّ", "thumma", "حَرْفُ عَطْفٍ لِلتَّرْتِيبِ وَالتَّرَاخِي مَبْنِيٌّ عَلَى الْفَتْحِ.", "ثُمَّ «then», a conjunction of order with an interval.", "«Sümme» tertip ve terâhî için atıf harfi.", ["atf-nasaq"])
PSATF = ("فِعْلٌ مُضَارِعٌ مَبْنِيٌّ لِلْمَجْهُولِ مَعْطُوفٌ عَلَى «{0}» مَنْصُوبٌ وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ", "A present verb in the passive, conjoined to «{1}» and so in nasb by the fatḥa", "«{2}»ya ma'tûf meçhul muzâri, fetha ile mansûb")
AMURA2 = ("فِعْلٌ مُضَارِعٌ مَعْطُوفٌ عَلَى «آمُرَ» الْأَوَّلِ مَنْصُوبٌ وَعَلَامَةُ نَصْبِهِ الْفَتْحَةُ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: أَنَا", "A present verb conjoined to the first «I order», in nasb by the fatḥa; its doer the hidden «I»", "İlk «âmura»ya ma'tûf muzâri, fetha ile mansûb; fâili gizli «ene»")
def AMURA(full, pre=(), p=None):
    """«آمُرَ» again, conjoined to the first (ar, en, tr from AMURA2)"""
    pa, pe, pt = {("wa",): ("الْوَاوُ عَاطِفَةٌ، وَآمُرَ ", "The waw conjoins; ", "Vâv atıf; ")}.get(tuple(pre), ("", "", ""))
    segs = ([seg("وَ", "wa", "conj")] if pre else []) + [seg("آمُرَ", "amara-command", "verb")]
    return tok(full, "amara-command", "verb", ["thulathi-mujarrad-babs", "mahmuz-verbs", "atf-nasaq"], pa + AMURA2[0] + ".", pe + AMURA2[1][:1].lower() + AMURA2[1][1:] + "." if pe else AMURA2[1] + ".",
               pt + AMURA2[2] + ".", punct=p, segments=segs if pre else None)
def PASS(full, lex, what, g=(), pre=("fa",), note=("", "", ""), p=None, hid=None, on=("آمُرَ", "I order", "Âmura")):
    P0, P1, P2 = PSATF[0].format(*on), PSATF[1].format(*on), PSATF[2].format(*on)
    """a passive present conjoined (by fa / thumma) to «آمُرَ»: its deputy doer named"""
    pa, pe, pt = {("fa",): ("الْفَاءُ عَاطِفَةٌ، وَ" + N(full)[2:] + " ", "The fa conjoins; ", "Fâ atıf; "), (): ("", "", "")}[tuple(pre)]
    a = pa + P0 + (("، وَنَائِبُ الْفَاعِلِ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى " + what[0]) if hid else "، وَنَائِبُ الْفَاعِلِ بَعْدَهُ") + note[0] + "."
    e = (pe + P1[:1].lower() + P1[1:] if pe else P1) + (("; its deputy doer the hidden «it» (" + what[1] + ")") if hid else "; its deputy doer follows") + note[1] + "."
    t = pt + P2 + (("; nâib-i fâili gizli «huve» (" + what[2] + ")") if hid else "; nâib-i fâili sonra gelir") + note[2] + "."
    segs = [seg("فَ", "fa", "conj"), seg(N(full)[2:], lex, "verb")] if pre == ("fa",) else None
    return tok(full, lex, "verb", ["thulathi-mujarrad-babs", "naib-al-fail", "atf-nasaq"] + list(g), a, e, t, punct=p, segments=segs)
DIA_STRIP = lambda s: N(s)
TITLES = [{"ar": "طَعَامُ عُمَرَ", "en": "ʿUmar's food", "tr": "Ömer'in yemeği"}]
S1 = [
 SEN(1, "He said: Ismāʿīl ibn Ibrāhīm al-Asadī told us, from Yūnus, from Ḥumayd ibn Hilāl,", "Dedi ki: Bize İsmâil b. İbrâhim el-Esedî, Yûnus'tan, o Humeyd b. Hilâl'den haber verdi:",
 [QALA_HID(IBN_SAD), ISNAD_AKHBARANA(), NAME("إِسْمَاعِيلُ", "ismail", "fail", dipt="ujma", note=NT), BN("raf", ("إِسْمَاعِيلُ", "Ismāʿīl", "İsmâil")),
  NAME("إِبْرَاهِيمَ", "ibrahim", "mi", dipt="ujma"),
  NOUN("الْأَسَدِيُّ", "asad", "naat", "raf", of=("إِسْمَاعِيلُ", "Ismāʿīl", "İsmâil"), note=(" — نِسْبَةٌ إِلَى بَنِي أَسَدٍ", " — the nisba of the Banū Asad", " — Benî Esed'e nisbet")),
  AN(hang=AKH), NAME("يُونُسَ", "yunus", "majr", by="عَنْ", dipt="ujma"),
  AN(hang=AKH), NAME("حُمَيْدِ", "humayd", "majr", by="عَنْ", note=NT), BN("jarr", ("حُمَيْدِ", "Ḥumayd", "Humeyd")), NAME("هِلَالٍ", "hilal-name", "mi", p="،")]),
 SEN(2, "that Ḥafṣ ibn Abī al-ʿĀṣ used to attend ʿUmar's meals and would not eat.", "Hafs b. Ebi'l-Âs, Ömer'in yemeğinde bulunur, fakat yemezdi.",
 [ANNA_ISNAD(), NAME("حَفْصَ", "hafs", "isminna-anna", note=NT), BN("nasb", HF), NOUN("أَبِي", "ab", "mi", sign="5", mudaf=True), NAME("الْعَاصِ", "al-as", "mi", sign="manq"),
  VERB("كَانَ", "kana", "m", form="kana-wa-akhawatuha", g=["hollow-verbs"], hid="هُوَ", ref=HF, note=(" — نَاقِصٌ، وَاسْمُهُ الضَّمِيرُ الْمُسْتَتِرُ", " — defective; its noun is the hidden pronoun", " — nâkıs; ismi gizli zamir"), cl=KH_ANNA),
  VERB("يَحْضُرُ", "hadara", "u", hid="هُوَ", ref=HF, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «كَانَ»", "; the clause is kāna's predicate, in the seat of nasb", "; cümle kâne'nin haberi, mahallen mansûb")),
  NOUN("طَعَامَ", "taam", "maful", mudaf=True), NAME("عُمَرَ", "umar", "mi", dipt="adl"),
  VERB("فَكَانَ", "kana", "m", form="kana-wa-akhawatuha", g=["hollow-verbs"], hid="هُوَ", ref=HF, pre=("fa",), note=(" — نَاقِصٌ", " — defective", " — nâkıs")),
  LA_NAFIYA(), VERB("يَأْكُلُ", "akala", "u", g=["mahmuz-verbs"], hid="هُوَ", ref=HF, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «كَانَ»", "; the clause is kāna's predicate", "; cümle kâne'nin haberi"), p=".")]),
 SEN(3, "ʿUmar said to him: What keeps you from our food?", "Ömer ona: Seni yemeğimizden alıkoyan nedir? dedi.",
 [QALA_AFTER(pre=("fa",)), PRON_J("لَهُ", "li", "هُ", H("بِـ«قَالَ»", "«said»", "«kâle»ye"), ref=HF), NAME("عُمَرُ", "umar", "fail", dipt="adl", p=":"),
  MA_Q(), VERB("يَمْنَعُكَ", "manaa", "u", hid="هُوَ", ref=("مَا", "what", "ne"), enc="كَ", encref=HF, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «مَا»", "; the clause is the khabar of «mā»", "; cümle «mâ»nın haberi")),
  PREPT("مِنْ", "min", H("بِـ«يَمْنَعُ»", "«keeps»", "«yemne'u»ya")), NOUN("طَعَامِنَا", "taam", "majr", enc="نَا", ref=UMR, by="مِنْ", p="؟")]),
 SEN(4, "He said: Your food is coarse and rough, and I am going back to soft food that has been made for me, and I shall eat of it.", "Dedi ki: Senin yemeğin kaba ve serttir; ben ise benim için yapılmış yumuşak bir yemeğe dönüyorum, ondan yiyeceğim.",
 [QALA_HID(HF),
  PART("إِنَّ", "inna", "حَرْفُ تَوْكِيدٍ وَنَصْبٍ مُشَبَّهٌ بِالْفِعْلِ — وَالْجُمْلَةُ مَقُولُ الْقَوْلِ.", "إِنَّ, the particle of emphasis that puts its noun in nasb — the sentence is what is said.", "«İnne» te'kîd ve nasb harfi — cümle mekūlü'l-kavl.", ["inna-wa-akhawatuha"]),
  NOUN("طَعَامَكَ", "taam", "isminna", enc="كَ", ref=UMR),
  NOUN("جَشِبٌ", "jashib", "khinna", note=(" — صِفَةٌ مُشَبَّهَةٌ", " — a ṣifa mushabbaha", " — sıfat-ı müşebbehe")),
  NOUN("غَلِيظٌ", "ghaliz", "khinna", note=(" — خَبَرٌ ثَانٍ", " — a second predicate", " — ikinci haber"), p="،"),
  PART("وَإِنِّي", "inna", "الْوَاوُ عَاطِفَةٌ، وَإِنَّ حَرْفُ تَوْكِيدٍ وَنَصْبٍ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ اسْمُهَا.", "The waw conjoins; إِنَّ with the ya «I», its noun in the seat of nasb.",
       "Vâv atıf; «inne» ve yâ (ben) ismi, mahallen mansûb.", ["inna-wa-akhawatuha", "ya-al-mutakallim"], pre=("wa",), enc="ي"),
  NOUN("رَاجِعٌ", "raji", "khinna", g=["ism-fail"]),
  PREPT("إِلَى", "ila", H("بِـ«رَاجِعٌ»", "«going back»", "«râci'un»a")), NOUN("طَعَامٍ", "taam", "majr", by="إِلَى"),
  NOUN("لَيِّنٍ", "layyin", "naat", "jarr", of=("طَعَامٍ", "food", "yemek")),
  QAD(), VERB("صُنِعَ", "sanaa", "p", hid="هُوَ", ref=("الطَّعَامِ", "the food", "yemek"), cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ نَعْتٌ ثَانٍ لِـ«طَعَامٍ»", "; the clause is a second description of «food», in the seat of jarr", "; cümle «taâmin»in ikinci na'tı, mahallen mecrûr")),
  PRON_J("لِي", "li", "ي", H("بِـ«صُنِعَ»", "«made»", "«suni'a»ya"), ref=HF),
  VERB("فَأُصِيبُ", "asaba", "u", form="form-iv-verbs", g=["hollow-verbs"], hid="أَنَا", ref=HF, pre=("fa",)),
  PRON_J("مِنْهُ", "min", "هُ", H("بِـ«أُصِيبُ»", "«eat of»", "«usîbu»ya"), ref=("الطَّعَامِ", "the food", "yemek"), p=".")]),
 SEN(5, "He said: Do you think me unable to order a sheep and have its hair taken off, and order flour and have it sifted in a cloth, then poured into a cloth, then order it baked into thin loaves; and order a measure of raisins and have them thrown into a skin, then water poured on them, so that by morning it is like a gazelle's blood?",
     "Dedi ki: Bir koyun getirilmesini emredip tüylerinin giderilmesini, un getirilmesini emredip bir bezde elenmesini, sonra bir beze dökülmesini, sonra onun ince ekmek olarak pişirilmesini emretmekten; bir sâ' kuru üzüm getirilmesini emredip bir tuluma atılmasını, sonra üzerine su dökülmesini, sabaha ceylan kanı gibi olmasını sağlamaktan âciz olduğumu mu sanıyorsun?",
 [QALA_HID(UMR),
  tok("أَتَرَانِي", "raa", "verb", ["al-istifham", "naqis-verbs", "mahmuz-verbs", "al-bariz-al-muttasil", "ya-al-mutakallim", "mafulayn"],
      "الْهَمْزَةُ لِلِاسْتِفْهَامِ الْإِنْكَارِيِّ، وَتَرَى فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ الْمُقَدَّرَةِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: أَنْتَ، وَالنُّونُ لِلْوِقَايَةِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ أَوَّلُ — رَأَى هُنَا بِمَعْنَى: ظَنَّ.",
      "The hamza asks in denial; «you think» — a present verb in raf', the ḍamma estimated on the alif, its doer the hidden «you»; the nūn guards it and the ya («me») is its first object — رَأَى here means «to suppose».",
      "Hemze inkârî istifham içindir; «terâ» elif üzerinde takdîrî damme ile merfû muzâri, fâili gizli «ente»; nûn vikâye, yâ (beni) birinci mef'ûl — «raâ» burada «zannetmek» anlamındadır.",
      segments=[seg("أَ", "hamza-istifham", "part"), seg("تَرَا", "raa", "verb"), seg("نِي", "pron-1s", "pron")]),
  VERB("أَعْجِزُ", "ajaza", "u", hid="أَنَا", ref=UMR, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ ثَانٍ لِـ«تَرَى»", "; the clause is the second object of «think», in the seat of nasb", "; cümle «terâ»nın ikinci mef'ûlü, mahallen mansûb")),
  PART("أَنْ", "an-masdariyya", "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ جَرٍّ بِحَرْفِ جَرٍّ مَحْذُوفٍ: أَعْجِزُ عَنْ أَنْ آمُرَ.", "أَنْ, which makes a maṣdar and puts the verb in nasb — the maṣdar is in jarr by a dropped «ʿan»: «unable (of) ordering».",
       "«En» masdar ve nasb harfi — masdar mahzûf «an» ile mahallen mecrûr: «emretmekten âciz».", ["an-masdariyya", "hadhf-wa-taqdir"]),
  VERB("آمُرَ", "amara-command", "us", g=["mahmuz-verbs"], hid="أَنَا", ref=UMR),
  NOUN("بِشَاةٍ", "shat", "majr", pre=("bi",), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«آمُرَ»: أَمَرَ بِالشَّيْءِ أَنْ يُؤْتَى بِهِ وَيُصْنَعَ", " — the phrase hangs on «order»: to order a thing (to be brought and prepared)", " — câr-mecrûr «âmura»ya müteallik: bir şeyin getirilip hazırlanmasını emretmek")),
  PASS("فَيُلْقَى", "alqa", ("", "", ""), g=["form-iv-verbs", "naqis-verbs"], note=(" — بِالْفَتْحَةِ الْمُقَدَّرَةِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ؛ أُلْقِيَ عَنْهَا: نُزِعَ", " — the fatḥa estimated on the alif; «to be taken off»", " — fetha elif üzerinde takdîrî; «giderilmek»")),
  PRON_J("عَنْهَا", "an", "هَا", H("بِـ«يُلْقَى»", "«taken off»", "«yulkā»ya"), ref=("الشَّاةِ", "the sheep", "koyun")),
  NOUN("شَعْرُهَا", "shaar", "naib", enc="هَا", ref=("الشَّاةِ", "the sheep", "koyun"), p="،"),
  AMURA("وَآمُرَ", pre=("wa",)),
  NOUN("بِدَقِيقٍ", "daqiq-flour", "majr", pre=("bi",), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«آمُرَ»", " — the phrase hangs on «order»", " — câr-mecrûr «âmura»ya müteallik")),
  PASS("فَيُنْخَلَ", "nakhala", DQ, hid=True),
  PREPT("فِي", "fi", H("بِـ«يُنْخَلَ»", "«sifted»", "«yunhale»ye")), NOUN("خِرْقَةٍ", "khirqa", "majr", by="فِي", p="،"),
  THUMMA(), PASS("يُصَبَّ", "sabba", DQ, g=["doubled-verbs"], pre=(), hid=True, on=("يُنْخَلَ", "sifted", "Yunhale")),
  PREPT("فِي", "fi", H("بِـ«يُصَبَّ»", "«poured»", "«yusabbe»ye")), NOUN("خِرْقَةٍ", "khirqa", "majr", by="فِي", p="،"),
  THUMMA(), AMURA("آمُرَ"), PRON_J("بِهِ", "bi", "هِ", H("بِـ«آمُرَ»", "«order»", "«âmura»ya"), ref=DQ),
  PASS("فَيُخْبَزَ", "khabaza", DQ, hid=True, on=("آمُرَ", "I order", "Âmura")),
  NOUN("خُبْزًا", "khubz", "hal", note=(" — حَالٌ جَامِدَةٌ مُؤَوَّلَةٌ بِالْمُشْتَقِّ: مَخْبُوزًا", " — a ḥāl of a rigid noun, read as «baked»", " — müştakla te'vîl edilen câmid hâl: «pişmiş olarak»")),
  NOUN("رِقَاقًا", "raqiq-tf", "naat", "nasb", of=("خُبْزًا", "bread", "ekmek"), note=(" — جَمْعُ رَقِيقٍ", " — the plural of raqīq", " — «rakīk»in çoğulu"), p="،"),
  AMURA("وَآمُرَ", pre=("wa",)),
  NOUN("بِصَاعٍ", "sa-measure", "majr", pre=("bi",), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«آمُرَ»", " — the phrase hangs on «order»", " — câr-mecrûr «âmura»ya müteallik")),
  PREPT("مِنْ", "min", H("بِمَحْذُوفٍ نَعْتٍ لِـ«صَاعٍ»؛ وَمِنْ لِلْبَيَانِ", "an omitted adjective of «a measure»", "«sâin»in mahzûf na'tına; «min» beyan içindir")), NOUN("زَبِيبٍ", "zabib", "majr", by="مِنْ"),
  PASS("فَيُقْذَفَ", "qadhafa", ZB, hid=True),
  PREPT("فِي", "fi", H("بِـ«يُقْذَفَ»", "«thrown»", "«yukzefe»ye")), NOUN("سُعْنٍ", "sun-skin", "majr", by="فِي", p="،"),
  THUMMA(), PASS("يُصَبَّ", "sabba", ("", "", ""), on=("يُقْذَفَ", "thrown", "Yukzefe"), g=["doubled-verbs"], pre=(), note=(" — وَنَائِبُ الْفَاعِلِ «مِنَ الْمَاءِ»: بَعْضُ الْمَاءِ", " — its deputy doer is «of the water»: some water", " — nâib-i fâili «mine'l-mâ»: biraz su")),
  PRON_J("عَلَيْهِ", "ala", "هِ", H("بِـ«يُصَبَّ»", "«poured»", "«yusabbe»ye"), ref=ZB),
  PREPT("مِنَ", "min", H("", "", ""), role=(" لِلتَّبْعِيضِ، وَالْجَارُّ وَالْمَجْرُورُ فِي مَحَلِّ رَفْعٍ نَائِبُ فَاعِلٍ", " of part («some of»); the phrase stands in the seat of raf' as the deputy doer", " teb'îz içindir; câr-mecrûr mahallen merfû nâib-i fâil")),
  NOUN("الْمَاءِ", "ma-water", "majr", by="مِنْ"),
  tok("فَيُصْبِحَ", "asbaha", "verb", ["form-iv-verbs", "kana-wa-akhawatuha", "atf-nasaq"],
      "الْفَاءُ عَاطِفَةٌ، وَيُصْبِحَ فِعْلٌ مُضَارِعٌ نَاقِصٌ مَعْطُوفٌ عَلَى «يُصَبَّ» مَنْصُوبٌ بِالْفَتْحَةِ، وَاسْمُهُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: هُوَ، يَعُودُ عَلَى النَّبِيذِ الْمَصْنُوعِ.",
      "The fa conjoins; a defective present verb conjoined to «poured», in nasb by the fatḥa; its noun the hidden «it» (the drink so made).",
      "Fâ atıf; «yusbiha» «yusabbe»ye ma'tûf nâkıs muzâri, fetha ile mansûb; ismi gizli «huve» (yapılan içecek).",
      segments=[seg("فَ", "fa", "conj"), seg("يُصْبِحَ", "asbaha", "verb")]),
  PART("كَأَنَّهُ", "kaanna", "كَأَنَّ حَرْفُ تَشْبِيهٍ وَنَصْبٍ، وَالْهَاءُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ اسْمُهَا — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ خَبَرُ «يُصْبِحَ».",
       "كَأَنَّ «as if», with «it» its noun in the seat of nasb — the clause is the predicate of «become», in the seat of nasb.", "«Keenne» teşbih harfi; hâ ismi, mahallen mansûb — cümle «yusbiha»nın haberi.", ["inna-wa-akhawatuha", "kana-wa-akhawatuha"], enc="هُ"),
  NOUN("دَمُ", "dam-blood", "khinna", mudaf=True, note=(" — خَبَرُ «كَأَنَّ»", " — the predicate of ka-anna", " — «keenne»nin haberi")), NOUN("غَزَالٍ", "ghazal", "mi", p="؟")]),
 SEN(6, "He said: I see that you know well what makes life pleasant.", "Dedi ki: Seni yaşamın güzelliğini iyi bilen biri olarak görüyorum.",
 [QALA_HID(HF, pre=("fa",)), INNI(),
  tok("لَأَرَاكَ", "raa", "verb", ["inna-wa-akhawatuha", "naqis-verbs", "mahmuz-verbs", "al-bariz-al-muttasil", "mafulayn"],
      "اللَّامُ الْمُزَحْلَقَةُ لِلتَّوْكِيدِ، وَأَرَى فِعْلٌ مُضَارِعٌ مَرْفُوعٌ بِالضَّمَّةِ الْمُقَدَّرَةِ عَلَى الْأَلِفِ لِلتَّعَذُّرِ، وَالْفَاعِلُ ضَمِيرٌ مُسْتَتِرٌ تَقْدِيرُهُ: أَنَا، وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ أَوَّلُ — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «إِنَّ».",
      "The emphatic lam (moved onto the predicate); a present verb in raf', the ḍamma estimated on the alif, its doer the hidden «I»; «you» its first object — the clause is the predicate of inna.",
      "Haberin başına kaydırılmış te'kîd lâmı; elif üzerinde takdîrî damme ile merfû muzâri, fâili gizli «ene»; kâf birinci mef'ûl — cümle inne'nin haberi.",
      segments=[seg("لَ", "la-ibtida", "part"), seg("أَرَا", "raa", "verb"), seg("كَ", "pron-2ms", "pron")]),
  NOUN("عَالِمًا", "alim-knowing", "maful2", g=["ism-fail"]),
  NOUN("بِطِيبِ", "tib-goodness", "majr", pre=("bi",), mudaf=True, note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«عَالِمًا»", " — the phrase hangs on «knowing»", " — câr-mecrûr «âliman»a müteallik")),
  NOUN("الْعَيْشِ", "aysh", "mi", p=".")]),
 SEN(7, "He said: Yes! By Him in whose hand is my soul, were it not that my good deeds would be diminished, I would share with you in the softness of your living.",
     "Dedi ki: Evet! Canım elinde olana yemin olsun ki, iyiliklerimin eksilmesi olmasaydı, yaşamınızın yumuşaklığında size ortak olurdum.",
 [QALA_HID(UMR, pre=("fa",)),
  PART("أَجَلْ", "ajal-yes", "حَرْفُ جَوَابٍ بِمَعْنَى «نَعَمْ» مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ.", "أَجَلْ «yes, indeed», a particle of answer, with no seat.", "«Ecel» «evet» anlamında cevap harfi, mahalli yoktur.", [], p="!"),
  tok("وَالَّذِي", "alladhi", "pron", ["huruf-al-qasam-fil-kafiya", "ism-mawsul"],
      "الْوَاوُ حَرْفُ قَسَمٍ وَجَرٍّ، وَالَّذِي اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ مُقْسَمٌ بِهِ — وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِفِعْلٍ مَحْذُوفٍ تَقْدِيرُهُ: أُقْسِمُ.",
      "The waw of the oath, a jarr letter; «Him who», a relative noun, built, in the seat of jarr — the one sworn by; the phrase hangs on an omitted «I swear».",
      "Kasem vâvı, cer harfi; «ellezî» ism-i mevsûl, mebnî, mahallen mecrûr, kendisiyle yemin edilen — gizli «uksimu»ya müteallik.",
      segments=[seg("وَ", "wa-qasam", "part"), seg("الَّذِي", "alladhi", "pron")]),
  NOUN("نَفْسِي", "nafs", "mubt", sign="ya", enc="ي", ref=UMR, note=(" — وَالْجُمْلَةُ صِلَةُ الْمَوْصُولِ", " — the clause is the relative's ṣila", " — cümle mevsûlün sılası")),
  NOUN("بِيَدِهِ", "yad", "majr", pre=("bi",), enc="هِ", ref=("اللهِ", "God", "Allah"), note=("، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرٍ، وَالْهَاءُ الْعَائِدُ", " — the phrase hangs on an omitted khabar; the hāʾ returns to the relative", " — câr-mecrûr mahzûf habere müteallik; hâ âid zamir"), p="،"),
  PART("لَوْلَا", "lawla", "حَرْفُ امْتِنَاعٍ لِوُجُودٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "لَوْلَا «were it not that», the particle of a thing withheld because another exists.", "«Levlâ» bir şeyin varlığı sebebiyle başkasının olmayışını bildiren harf.", ["al-huruf-al-mushabbaha-bil-fil-fil-kafiya", "hadhf-wa-taqdir"]),
  PART("أَنْ", "an-masdariyya", "حَرْفٌ مَصْدَرِيٌّ وَنَصْبٍ — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ، وَخَبَرُهُ مَحْذُوفٌ وُجُوبًا: لَوْلَا انْتِقَاضُ حَسَنَاتِي مَوْجُودٌ.",
       "أَنْ, which makes a maṣdar and puts the verb in nasb — the maṣdar is the mubtadaʾ after lawlā, its khabar necessarily left out.", "«En» masdar ve nasb harfi — masdar «levlâ»dan sonra mübtedâ, haberi vücûben mahzûf.", ["an-masdariyya"]),
  VERB("تَنْتَقِضَ", "intaqada", "us", form="form-viii-verbs", doer_after=True),
  NOUN("حَسَنَاتِي", "hasana", "fail", sign="ya", enc="ي", ref=UMR, note=(" — جَمْعُ مُؤَنَّثٍ سَالِمٌ", " — a sound feminine plural", " — cem-i müennes sâlim")),
  tok("لَشَارَكْتُكُمْ", "sharaka", "verb", ["form-iii-verbs", "al-bariz-al-muttasil", "al-huruf-al-mushabbaha-bil-fil-fil-kafiya"],
      "اللَّامُ وَاقِعَةٌ فِي جَوَابِ «لَوْلَا»، وَشَارَكْتُ فِعْلٌ مَاضٍ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِتَاءِ الْفَاعِلِ، وَالتَّاءُ فَاعِلٌ، وَكُمْ ضَمِيرٌ مُتَّصِلٌ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ — وَالْجُمْلَةُ جَوَابُ «لَوْلَا» لَا مَحَلَّ لَهَا، وَهِيَ دَالَّةٌ عَلَى جَوَابِ الْقَسَمِ الْمَحْذُوفِ.",
      "The lam stands in the answer of lawlā; a past verb built on sukūn because the doer's ta («I») is attached, «you all» its object — the clause answers lawlā, with no seat, and shows the oath's own answer, left out.",
      "Lâm «levlâ»nın cevabındadır; fâil tâsı bitiştiği için sükûn üzere mebnî mâzî, tâ fâil, «kum» mef'ûl — cümle «levlâ»nın cevabı, mahalli yoktur; mahzûf kasem cevabına delâlet eder.",
      segments=[seg("لَ", "lam-jawab", "part"), seg("شَارَكْ", "sharaka", "verb"), seg("تُ", "pron-1s", "pron"), seg("كُمْ", "pron-2mp", "pron")]),
  PREPT("فِي", "fi", H("بِـ«شَارَكْتُ»", "«share»", "«şâraktu»ya")),
  NOUN("لِينِ", "lin", "majr", by="فِي", mudaf=True), NOUN("عَيْشِكُمْ", "aysh", "mi", enc="كُمْ", ref=("الْقَوْمِ", "you all", "siz"), p=".")]),
]
CHAPS = [S1]
NEW_GLOSS = {
 "hilal-name": NP("هِلَال", "Hilāl — a man's name (here the father of Ḥumayd ibn Hilāl of Baṣra)", "Hilâl — erkek adı (burada Basralı Humeyd b. Hilâl'in babası)", level=5),
 "jashib": NN("جَشِب", "ج ش ب", "coarse, rough (of food: plain and badly made)", "kaba, sert (yemek: yavan ve kötü yapılmış)", level=6),
 "layyin": NN("لَيِّن", "ل ي ن", "soft, tender (ṣifa mushabbaha)", "yumuşak, ince (sıfat-ı müşebbehe)", level=3),
 "nakhala": NV("نَخَلَ", "ن خ ل", "I", "to sift (flour)", "(un) elemek", level=5),
 "khabaza": NV("خَبَزَ", "خ ب ز", "I", "to bake (bread)", "(ekmek) pişirmek", level=4),
 "sa-measure": NN("صَاع", "ص و ع", "a ṣāʿ — a measure of grain or dry goods (about four double handfuls)", "sâ' — tahıl ve kuru gıda ölçeği (dört avuç kadar)", level=5),
 "zabib": NN("زَبِيب", "ز ب ب", "raisins", "kuru üzüm", level=4),
 "sun-skin": NN("سُعْن", "س ع ن", "a small skin vessel for water or drink, hung up to cool", "su ya da içecek için asılan küçük deri kap, tulum", level=6),
 "tib-goodness": NN("طِيب", "ط ي ب", "goodness, pleasantness (a maṣdar of طَابَ)", "hoşluk, güzellik («tâbe»nin masdarı)", level=4),
}
V_NEW = {
 "nakhala": SG.sound1("nasara", "نَخَل", "نْخُل", "اُنْخُل", "نَخْل", "نَاخِل", "مَنْخُول", "نُخِلَ", "يُنْخَلُ", "مُتَعَدٍّ: نَخَلَ الدَّقِيقَ يَنْخُلُهُ نَخْلًا: غَرْبَلَهُ."),
 "khabaza": SG.sound1("daraba", "خَبَز", "خْبِز", "اِخْبِز", "خَبْز", "خَابِز", "مَخْبُوز", "خُبِزَ", "يُخْبَزُ", "مُتَعَدٍّ: خَبَزَ الْخُبْزَ يَخْبِزُهُ خَبْزًا."),
}
GLOSS_HERE = {"ismail": ("Ismāʿīl — here Ismāʿīl ibn Ibrāhīm al-Asadī (Ibn ʿUlayya) of Baṣra", "İsmâil — burada Basralı İsmâil b. İbrâhim el-Esedî (İbn Uleyye)"),
              "ibrahim": ("Ibrāhīm — here the father of Ismāʿīl ibn Ibrāhīm", "İbrâhim — burada İsmâil b. İbrâhim'in babası"),
              "asad": ("Asad — the tribe Banū Asad; الْأَسَدِيّ, its nisba", "Esed — Benî Esed kabilesi; «el-Esedî» nisbesi"),
              "yunus": ("Yūnus — here Yūnus ibn ʿUbayd of Baṣra", "Yûnus — burada Basralı Yûnus b. Ubeyd"),
              "humayd": ("Ḥumayd — here Ḥumayd ibn Hilāl al-ʿAdawī of Baṣra", "Humeyd — burada Basralı Humeyd b. Hilâl el-Adevî"),
              "hafs": ("Ḥafṣ — here Ḥafṣ ibn Abī al-ʿĀṣ al-Thaqafī", "Hafs — burada Hafs b. Ebi'l-Âs es-Sekafî"),
              "al-as": ("al-ʿĀṣ — in the name Ḥafṣ ibn Abī al-ʿĀṣ", "el-Âs — Hafs b. Ebi'l-Âs adında"),
              "khirqa": ("a rag, a piece of cloth", "bez parçası"),
              "alqa": ("to take off, to strip (أُلْقِيَ عَنْهَا شَعْرُهَا: its hair was taken off)", "gidermek, soymak («tüyleri giderildi»)"),
              "raqiq-tf": ("thin, fine (pl. رِقَاق: thin loaves)", "ince (çoğulu «rikāk»: ince ekmekler)"),
              "hadara": ("to attend, to be present at", "bulunmak, hazır olmak"),
              "asaba": ("to take some of, to eat of (أَصَابَ مِنَ الطَّعَامِ)", "-den almak, yemek («esâbe mine't-taâm»)"),
              "raa": ("to see; to think, to suppose (with two objects)", "görmek; sanmak (iki mef'ûlle)"),
              "lin": ("softness, ease (لِينُ الْعَيْشِ: an easy living)", "yumuşaklık, rahatlık («lînu'l-ayş»: rahat yaşam)"),
              "intaqada": ("to be diminished, to be undone", "eksilmek, bozulmak"),
              "hasana": ("a good deed (pl. حَسَنَات)", "iyilik, sevap (çoğulu «hasenât»)"),
              "sharaka": ("to share with someone in a thing (شَارَكَهُ فِي)", "biriyle bir şeye ortak olmak («şârakehû fî»)")}
HOCA = [("«أَتَرَانِي أَعْجِزُ» — written active (تَرَى «you suppose»); the passive «أَتُرَانِي» («do you suppose me») is equally read on the bare letters", "«eterânî a'cizu» — mâlûm (terâ «sanıyorsun») yazıldı; meçhul «etürânî» de harekesiz harflerle aynı ölçüde okunur"),
        ("«أَنْ آمُرَ بِشَاةٍ فَيُلْقَى …» — each passive present taken as conjoined to «آمُرَ» and so in nasb; the fa of consequence is also read", "«en âmura bi-şâtin fe-yulkā …» — her meçhul muzâri «âmura»ya ma'tûf olarak mansûb alındı; sebebiyye fâsı da okunur"),
        ("«ثُمَّ يُصَبَّ عَلَيْهِ مِنَ الْمَاءِ» — the deputy doer «مِنَ الْمَاءِ» (min of part); the vowels of «سُعْن» (a skin vessel) for the hoca", "«sümme yusabbe aleyhi mine'l-mâ» — nâib-i fâil «mine'l-mâ» (teb'îz «min»i); «su'n» (deri kap) harekeleri hocaya"),
        ("«فَيُخْبَزَ خُبْزًا رِقَاقًا» — «خُبْزًا» read as a ḥāl (= مَخْبُوزًا); an absolute object standing for the maṣdar (الْخَبْز) is also possible", "«fe-yuhbeze hubzen rikāken» — «hubzen» hâl (= mahbûzen) okundu; masdar yerine mef'ûl-i mutlak da mümkündür"),
        ("«شَعْرُهَا» — with sukūn; «شَعَرُهَا» with fatḥa is the other reading of the word", "«şa'ruhâ» — sükûnla; fethalı «şa'aruhâ» da kelimenin diğer okunuşudur"),
        ("«وَالَّذِي نَفْسِي بِيَدِهِ، لَوْلَا … لَشَارَكْتُكُمْ» — the oath's answer left out, shown by lawlā's answer", "«ve'llezî nefsî bi-yedihî, levlâ … le-şâraktukum» — kasemin cevabı mahzûf, «levlâ»nın cevabı ona delâlet eder")]
MANIFEST = manifest_tabaqat(SLUG, 6, {"ar": "طَعَامُ عُمَرَ", "en": "ʿUmar's Food", "tr": "Ömer'in Yemeği"},
  {"ar": "لَوْلَا أَنْ تَنْتَقِضَ حَسَنَاتِي", "en": "Were it not that my good deeds would be diminished", "tr": "İyiliklerimin eksilmesi olmasaydı"}, "sahaba",
  "ʿUmar ibn al-Khaṭṭāb's entry, vol. 3, printed p. 212 (Shamela p. 890)", "Ömer b. el-Hattâb maddesi, cilt 3, matbû s. 212 (Şâmile s. 890)",
  "تَرْجَمَةُ عُمَرَ بْنِ الْخَطَّابِ، الْجُزْءُ ٣، ص ٢١٢ (الشَّامِلَةُ ص ٨٩٠)",
  "Ḥumayd ibn Hilāl's khabar whole, from «قال: أخبرنا إسماعيل بن إبراهيم الأسدي» to «لشاركتكم في لين عيشكم.»", "Humeyd b. Hilâl'in haberinin tamamı, «قال: أخبرنا إسماعيل بن إبراهيم الأسدي»den «لشاركتكم في لين عيشكم.»a kadar",
  "خَبَرُ حُمَيْدِ بْنِ هِلَالٍ كُلُّهُ، مِنْ «قَالَ: أَخْبَرَنَا إِسْمَاعِيلُ بْنُ إِبْرَاهِيمَ الْأَسَدِيُّ» إِلَى «لَشَارَكْتُكُمْ فِي لِينِ عَيْشِكُمْ»", hoca=HOCA)
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
