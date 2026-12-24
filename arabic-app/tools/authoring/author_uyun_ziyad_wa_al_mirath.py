"""Author content/samples/uyun-ziyad-wa-al-mirath — «our father is dead», said wrongly three times (v491-STA).

RECEIVED TEXT, VERBATIM: Ibn Qutayba, ʿUyūn al-akhbār 2:174 (Shamela 23790, p. 633): research/sources/uyun-ziyad-wa-al-mirath-src.txt
«أبينا», «أخينا» and «أبانا» are quoted mistakes; the tokens carry «lahn».
Run: python3 tools/authoring/author_uyun_ziyad_wa_al_mirath.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from nukat491_common import *

SLUG = "uyun-ziyad-wa-al-mirath"
MN = ("الرَّجُلِ", "the man", "adam"); ZY = ("زِيَادٍ", "Ziyād", "Ziyâd")
TITLES = [{"ar": "زِيَادٌ وَالْمِيرَاثُ", "en": "Ziyād and the Inheritance", "tr": "Ziyâd ve Miras"}]
WA_SENT = ("حَرْفُ تَوْكِيدٍ وَنَصْبٍ مَبْنِيٌّ عَلَى الْفَتْحِ، وَاسْمُهُ مَا بَعْدَهُ، وَقَدْ لَحَنَ فِيهِ الْمُتَكَلِّمُ.", "إِنَّ, the particle of emphasis; the word after it is its noun, and the speaker gives that word the wrong ending.", "«İnne» te'kîd ve nasb harfi; sonrasındaki kelime ismidir, konuşan onu yanlış söyler.")
def INNA_L(full, pre=()): return LINK(PART(full, "inna", *WA_SENT, ["inna-wa-akhawatuha"], pre=pre), "inna-wa-akhawatuha")
S1 = [
 SEN(1, "A man came in to Ziyād and said to him: «Our father is dead,", "Bir adam Ziyâd'ın yanına girip ona dedi ki: «Babamız öldü,",
 [VERB("دَخَلَ", "dakhala", "m", doer_after=True), NOUN("رَجُلٌ", "rajul", "fail"), PREPT("عَلَى", "ala", hg("دَخَلَ", "came in", "«dehale»ye")), NAME("زِيَادٍ", "ziyad-name", "majr", by="عَلَى"),
  QALA_HID(MN, pre=("fa",), p=None), PRON_J("لَهُ", "li", "هُ", hg("قَالَ", "said", "«kâle»ye"), ref=ZY, p=":"), INNA_L("إِنَّ"),
  LAHN(NOUN("أَبِينَا", "ab", "isminna", sign="5", enc="نَا"), "أَبَانَا", "the man says «our father» with a ya after إِنَّ", "adam, inne'den sonra «babamız»ı yâ ile söyler", ("، بِالْأَلِفِ بَعْدَ «إِنَّ»", ", with the alif after إِنَّ", ", inne'den sonra elif ile"), g=["five-nouns", "inna-wa-akhawatuha"]),
  VERB("هَلَكَ", "halaka", "m", hid="هُوَ", ref=("الْأَبِ", "the father", "baba"), cl=KH_INNA, p="،")]),
 SEN(2, "and our brother has seized what we inherit from our father.» (three wrong endings in two lines)", "kardeşimiz de babamızdan kalan mirasımızı elimizden zorla aldı.» (İki sözde üç yanlış.)",
 [INNA_L("وَإِنَّ", pre=("wa",)), LAHN(NOUN("أَخِينَا", "akh", "isminna", sign="5", enc="نَا"), "أَخَانَا", "the same mistake in «our brother»", "«kardeşimiz»de aynı hata", ("، بِالْأَلِفِ بَعْدَ «إِنَّ»", ", with the alif after إِنَّ", ", inne'den sonra elif ile"), g=["five-nouns", "inna-wa-akhawatuha"]),
  VERB("غَصَبَنَا", "ghasaba", "m", hid="هُوَ", ref=("الْأَخِ", "the brother", "kardeş"), enc="نَا", encref=("الرَّجُلِ وَمَنْ مَعَهُ", "the man and those with him", "adam ve yanındakiler"), cl=KH_INNA), PREPT("عَلَى", "ala", hg("غَصَبَ", "seized", "«gasabe»ye")),
  NOUN("مِيرَاثِنَا", "mirath", "majr", by="عَلَى", enc="نَا", ref=("الْوَرَثَةِ", "the heirs", "mirasçılar")), PREPT("مِنْ", "min", hg("مِيرَاثِ", "inheritance", "«mîrâs»a")),
  LAHN(NOUN("أَبَانَا", "ab", "majr", by="مِنْ", sign="5", enc="نَا", p="."), "أَبِينَا", "and here, after «from», he puts the alif he missed before", "burada ise «min»den sonra, az önce atladığı elifi getirir", ("، بِالْيَاءِ بَعْدَ «مِنْ»", ", with the ya after مِنْ", ", «min»den sonra yâ ile"), g=["five-nouns", "huruf-jarr"])]),
 SEN(3, "Ziyād said: «What you have lost of yourself is more than what was lost of your property.»", "Ziyâd dedi ki: «Kendinden kaybettiğin, malından kaybolandan daha çoktur.»",
 [VERB("فَقَالَ", "qala", "m", g=["hollow-verbs"], doer_after=True, pre=("fa",)), NAME("زِيَادٌ", "ziyad-name", "fail", p=":"), MA_L("فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ", "mübtedâ olarak mahallen merfû", "in the seat of raf' as the mubtadaʾ"),
  VERB("ضَيَّعْتَ", "dayyaa", "mta", form="form-ii-verbs", g=["hollow-verbs"], cl=SILA_, note=("، وَالْعَائِدُ مَحْذُوفٌ: ضَيَّعْتَهُ", "; the pronoun that goes back to «what» is left out", "; âid mahzûftur")), PREPT("مِنْ", "min", hg("ضَيَّعْتَ", "lost", "«dayya'te»ye")),
  NOUN("نَفْسِكَ", "nafs", "majr", by="مِنْ", enc="كَ", ref=MN), NOUN("أَكْثَرُ", "akthar", "khabar", g=["ism-tafdil", "mamnu-min-sarf"], dipt="wasf"), MIMMA(hg("أَكْثَرُ", "more", "«ekseru»ya")),
  VERB("ضَاعَ", "daa-lose", "m", g=["hollow-verbs"], hid="هُوَ", ref=("«مَا»", "«what»", "«mâ»"), cl=SILA_), PREPT("مِنْ", "min", hg("ضَاعَ", "was lost", "«dâa»ya")), NOUN("مَالِكَ", "mal", "majr", by="مِنْ", enc="كَ", ref=MN, p=".")]),
]
NEW = {"mirath": NN("مِيرَاث", "و ر ث", "an inheritance", "miras", level=3)}
GLOSS_HERE = {"ziyad-name": ("Ziyād — Ziyād ibn Abīhi, governor of al-Baṣra and al-Kūfa (d. 53 AH)", "Ziyâd — Basra ve Kûfe valisi Ziyâd b. Ebîh (ö. 53)"), "halaka": ("to perish, to die", "helâk olmak, ölmek"), "ghasaba": ("to seize by force", "zorla almak, gasbetmek"),
 "dayyaa": ("to lose, to waste (Form II)", "kaybetmek, zâyi etmek (tef'îl)"), "daa-lose": ("to be lost", "kaybolmak, zâyi olmak"), "nafs": ("self, soul", "kendi, nefis"), "akthar": ("more, most", "daha çok, en çok"), "mal": ("money, property", "mal, para"),
 "akh": ("a brother (one of the five nouns: أَخُو، أَخَا، أَخِي)", "kardeş (beş isimden: أَخُو، أَخَا، أَخِي)"), "ab": ("a father (one of the five nouns: أَبُو، أَبَا، أَبِي)", "baba (beş isimden: أَبُو، أَبَا، أَبِي)")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 4, {"ar": "زِيَادٌ وَالْمِيرَاثُ", "en": "Ziyād and the Inheritance", "tr": "Ziyâd ve Miras"},
    {"ar": "إِنَّ أَبَانَا، لَا إِنَّ أَبِينَا", "en": "What he lost of himself was more", "tr": "Kendinden kaybettiği daha çoktu"},
    "uyun", ("ج ٢ ص ١٧٤ (صَفْحَةُ الشَّامِلَةِ ٦٣٣)", "2:174 (Shamela p. 633)", "2:174 (Şâmile s. 633)"),
    ("خَبَرٌ وَاحِدٌ تَامٌّ مِنْ «دَخَلَ رَجُلٌ عَلَى زِيَادٍ» إِلَى «مِنْ مَالِكَ»", "one whole report, from «دخل رجل على زياد» to «من مالك»", "«دخل رجل على زياد»dan «من مالك»e kadar tam bir haber"),
    vow="part", kept=[("لَحْنُ الرَّجُلِ «أَبِينَا» وَ«أَخِينَا» وَ«أَبَانَا»، وَقَدْ أُعْلِمَ عَلَيْهِ", "the man's mistakes «أبينا», «أخينا» and «أبانا», each marked as a quoted one", "adamın hataları «أبينا», «أخينا» ve «أبانا»; her biri aktarılan hata olarak işaretlendi")],
    hoca=[("«غصبنا على ميراثنا»: غصب with على, as printed", "«غصبنا على ميراثنا»: «gasabe» «alâ» ile, basıldığı gibi"),
          ("s2 «من أبانا» is taken with «our inheritance»", "s2 «من أبانا» «mirasımız»a bağlandı")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE)
