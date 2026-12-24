"""Author content/samples/iqd-abu-bakr-wa-bai-al-thawb — «no, may God keep you well» without its wāw (v491-STA).

RECEIVED TEXT, VERBATIM: Ibn ʿAbd Rabbih, al-ʿIqd al-farīd 2:322 (Shamela 23789, p. 681): research/sources/iqd-abu-bakr-wa-bai-al-thawb-src.txt
A report of a book of adab about Abū Bakr (may God be pleased with him), with no chain: on the hoca's sheet. No word of it is faulty in itself, so none is
marked «lahn»: what is missing is a wāw between two sentences.
Run: python3 tools/authoring/author_iqd_abu_bakr_wa_bai_al_thawb.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from nukat491_common import *

SLUG = "iqd-abu-bakr-wa-bai-al-thawb"
AB = ("أَبِي بَكْرٍ", "Abū Bakr", "Ebû Bekir"); MN = ("الرَّجُلِ", "the man", "adam"); PP = ("النَّاسِ", "the people", "insanlar")
TITLES = [{"ar": "أَبُو بَكْرٍ وَبَائِعُ الثَّوْبِ", "en": "Abū Bakr and the Garment Seller", "tr": "Ebû Bekir ve Elbise Satıcısı"}]
def AFA(full, note, pre=(), p=None): return VERB(full, "afa-heal", "ma", form="form-iii-verbs", g=["naqis-verbs"], doer_after=True, enc="كَ", encref=AB if not pre else ("الْمُخَاطَبِ", "the one spoken to", "muhâtap"), pre=pre, note=note, p=p)
S1 = [
 SEN(1, "Abū Bakr al-Ṣiddīq, may God be pleased with him, looked at a man who was selling a garment, and said to him: «Will you sell the garment?»", "Ebû Bekir es-Sıddîk (Allah ondan razı olsun) elbise satan bir adama baktı ve ona: «Bu elbiseyi satar mısın?» dedi.",
 [VERB("وَنَظَرَ", "nazara", "m", doer_after=True, pre=("wa-isti",)), NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("بَكْرٍ", "bakr", "mi"), NOUN("الصِّدِّيقُ", "siddiq", "naat", "raf", of=("أَبُو بَكْرٍ", "Abū Bakr", "Ebû Bekir")), *RADIYA(AB),
  PREPT("إِلَى", "ila", hg("نَظَرَ", "looked", "«nazara»ya")), NOUN("رَجُلٍ", "rajul", "majr", by="إِلَى"), VERB("يَبِيعُ", "baa", "u", g=["hollow-verbs"], hid="هُوَ", ref=MN, cl=NAAT_JARR), NOUN("ثَوْبًا", "thawb", "maful", p="،"),
  QALA_HID(AB, pre=("fa",), p=None), PRON_J("لَهُ", "li", "هُ", hg("قَالَ", "said", "«kâle»ye"), ref=MN, p=":"),
  VERB("أَتَبِيعُ", "baa", "u", g=["hollow-verbs", "al-istifham"], hid="أَنْتَ", ref=MN, pre=("a",)), NOUN("الثَّوْبَ", "thawb", "maful", p="؟")]),
 SEN(2, "He said: «No may God keep you well!» (with no «and» between the two)", "Adam: «Hayır Allah sana âfiyet versin!» dedi (arada «ve» olmadan).",
 [QALA_HID(MN), tok("لَا", "la-jawab", "part", ["al-fasl-wa-al-wasl", "la-nafiya"], "حَرْفُ جَوَابٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ، يَنُوبُ عَنْ جُمْلَةٍ مَحْذُوفَةٍ: لَا أَبِيعُهُ — وَكَانَ يَنْبَغِي أَنْ تُوصَلَ بِهِ الْجُمْلَةُ بَعْدَهُ بِالْوَاوِ.",
      "«no», the answer particle, with no seat; it stands for a sentence left out: «I will not sell it». The sentence after it should have been joined to it by a wāw.", "«Hayır», cevap harfi, mahalli yoktur; mahzûf bir cümlenin yerini tutar: «satmam». Ardındaki cümle ona vâv ile bağlanmalıydı."),
  LINK(AFA("عَافَاكَ", (" — وَالْجُمْلَةُ دُعَاءٌ، خَبَرِيَّةُ اللَّفْظِ إِنْشَائِيَّةُ الْمَعْنَى؛ وَلَمَّا فُصِلَتْ عَنْ «لَا» أَوْهَمَتِ الدُّعَاءَ عَلَيْهِ لَا لَهُ", "; the clause is a prayer, a statement in form and a wish in sense; left without a joining wāw after «no», it sounds like a prayer against him", "; cümle duadır, lafzı haber, mânası inşâdır; «lâ»dan vâvsız gelince ona beddua gibi anlaşılır")), "al-fasl-wa-al-wasl"), ALLAH_FAIL("!")]),
 SEN(3, "He said: «You have been taught, if only you would learn:", "Ebû Bekir dedi ki: «Size öğretildi, keşke öğrenseydiniz:",
 [QALA_HID(AB), tok("لَقَدْ", "qad", "part", ["qad-harf", "huruf-al-qasam-fil-kafiya"], "اللَّامُ وَاقِعَةٌ فِي جَوَابِ قَسَمٍ مُقَدَّرٍ، وَقَدْ حَرْفُ تَحْقِيقٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "The lam answers an oath left unsaid; قَدْ makes the past sure.", "Lâm takdîrî bir kasemin cevabındadır; «kad» tahkîk harfidir.",
      segments=[seg("لَ", "lam-qasam", "part"), seg("قَدْ", "qad", "part")]),
  VERB("عُلِّمْتُمْ", "allama", "ptum", form="form-ii-verbs", cl=(" — وَالْجُمْلَةُ جَوَابُ الْقَسَمِ لَا مَحَلَّ لَهَا مِنَ الْإِعْرَابِ", "; the clause answers the oath and has no seat", "; cümle kasemin cevabıdır, mahalli yoktur")),
  PART("لَوْ", "law", "حَرْفُ شَرْطٍ غَيْرُ جَازِمٍ، وَجَوَابُهُ مَحْذُوفٌ يَدُلُّ عَلَيْهِ مَا قَبْلَهُ — وَيَجُوزُ أَنْ يَكُونَ لِلتَّمَنِّي.", "«if», a conditional particle that governs no jazm; its answer is left out and understood from what comes before; it can also be a wish, «if only».", "«eğer», cezmetmeyen şart harfi; cevabı mahzûftur, öncesinden anlaşılır; «keşke» anlamında temennî de olabilir.", ["huruf-al-shart-fil-kafiya"]),
  VERB("تَتَعَلَّمُونَ", "taallama", "u5", form="form-v-verbs", g=["afal-khamsa"], p=":")]),
 SEN(4, "say: «No, and may God keep you well.»»", "«Hayır, ve Allah sana âfiyet versin» de.»",
 [VERB("قُلْ", "qala", "amr", g=["hollow-verbs"], p=":"), tok("لَا", "la-jawab", "part", ["al-fasl-wa-al-wasl", "la-nafiya"], "حَرْفُ جَوَابٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا مَحَلَّ لَهُ، يَنُوبُ عَنْ جُمْلَةٍ مَحْذُوفَةٍ: لَا أَبِيعُهُ.",
      "«no», the answer particle, with no seat; it stands for a sentence left out: «I will not sell it».", "«Hayır», cevap harfi, mahalli yoktur; mahzûf bir cümlenin yerini tutar: «satmam».", punct="،"),
  LINK(AFA("وَعَافَاكَ", (" — وَهِيَ الْوَاوُ الَّتِي تَرْفَعُ الْإِيهَامَ: وَصَلَتِ الدُّعَاءَ بِالْجَوَابِ، فَلَمْ يَقَعِ النَّفْيُ عَلَى الدُّعَاءِ", "; this wāw takes the doubt away: it joins the prayer to the answer, so that «no» does not fall on the prayer", "; bu vâv yanlış anlaşılmayı kaldırır: duayı cevaba bağlar, «hayır» duanın üzerine düşmez"), pre=("wa",)), "al-fasl-wa-al-wasl"), ALLAH_FAIL(".")]),
]
NEW = {}
GLOSS_HERE = {"bakr": ("Bakr — in the kunya of Abū Bakr al-Ṣiddīq, the first caliph (d. 13 AH)", "Bekir — ilk halife Ebû Bekir es-Sıddîk'ın (ö. 13) künyesinde"), "siddiq": ("ever truthful, who holds a thing true at once: the byname of Abū Bakr", "sıddîk; Ebû Bekir'in lakabı"), "thawb": ("a garment, a piece of cloth", "elbise, kumaş"),
 "baa": ("to sell", "satmak"), "afa-heal": ("to keep well, to give health (Form III)", "âfiyet vermek (müfâale)"), "allama": ("to teach (Form II)", "öğretmek (tef'îl)"), "taallama": ("to learn (Form V)", "öğrenmek (tefa''ul)"),
 "radiya": ("to be pleased (رَضِيَ عَنْهُ: he was pleased with him)", "razı olmak (رَضِيَ عَنْهُ: ondan razı oldu)"), "nazara": ("to look", "bakmak"), "la-jawab": ("no (the answer particle)", "hayır (cevap harfi)")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, {"ar": "أَبُو بَكْرٍ وَبَائِعُ الثَّوْبِ", "en": "Abū Bakr and the Garment Seller", "tr": "Ebû Bekir ve Elbise Satıcısı"},
    {"ar": "لَا، وَعَافَاكَ اللَّهُ", "en": "One small «and»", "tr": "Küçük bir «ve»"},
    "iqd", ("ج ٢ ص ٣٢٢ (صَفْحَةُ الشَّامِلَةِ ٦٨١)", "2:322 (Shamela p. 681)", "2:322 (Şâmile s. 681)"),
    ("خَبَرٌ وَاحِدٌ تَامٌّ مِنْ «وَنَظَرَ أَبُو بَكْرٍ» إِلَى «وَعَافَاكَ اللَّهُ»", "one whole report, from «ونظر أبو بكر» to «وعافاك الله»", "«ونظر أبو بكر»den «وعافاك الله»a kadar tam bir haber"), vow="none",
    kept=[("«لَا عَافَاكَ اللَّهُ» بِلَا وَاوٍ وَلَا فَاصِلَةٍ، وَهُوَ مَوْضِعُ الْخَبَرِ", "«لا عافاك الله» with no wāw and no comma: it is what the report is about", "«لا عافاك الله» vâvsız ve virgülsüz: haber bunun hakkındadır")],
    extra=("وَالْخَبَرُ مِنْ كُتُبِ الْأَدَبِ بِلَا إِسْنَادٍ، فَلَيْسَ حَدِيثًا. وَ«رَضِيَ اللَّهُ عَنْهُ» رَمْزٌ وَاحِدٌ فِي الْأَصْلِ كُتِبَ هُنَا بِأَلْفَاظِهِ. ",
           "THE REPORT: it stands in a book of adab with no chain; it is not a ḥadīth, and the book gives no grading of it. «رضي الله عنه» is one sign in the e-text and is written out here in its words. ",
           "HABER: bir edep kitabında isnadsız geçer; hadis değildir, kitap da derecesini bildirmez. «رضي الله عنه» elektronik metinde tek bir işarettir, burada açık yazıldı. "),
    hoca=[("a report about Abū Bakr with no chain: may it be told as it stands?", "Ebû Bekir hakkında isnadsız bir haber: Bu hâliyle anlatılabilir mi?"),
          ("«لقد علمتم» read in the passive, «عُلِّمْتُمْ» (you have been taught), because of «لو تتعلمون»; «عَلِمْتُمْ» is possible", "«لقد علمتم» «لو تتعلمون»den dolayı meçhul okundu: «عُلِّمْتُمْ» (size öğretildi); «عَلِمْتُمْ» de mümkündür"),
          ("the e-text's full stop after the second «قال» is read as a colon", "elektronik metnin ikinci «قال»den sonraki noktası iki nokta okundu")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE)
