"""Author content/samples/uyun-al-arabi-fi-al-suq — a Bedouin hears the market make mistakes and make money (v491-STA).

RECEIVED TEXT, VERBATIM: Ibn Qutayba, ʿUyūn al-akhbār 2:174 (Shamela 23790, p. 633): research/sources/uyun-al-arabi-fi-al-suq-src.txt
Run: python3 tools/authoring/author_uyun_al_arabi_fi_al_suq.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from nukat491_common import *

SLUG = "uyun-al-arabi-fi-al-suq"
AR = ("الْأَعْرَابِيِّ", "the Bedouin", "bedevî"); PP = ("أَهْلِ السُّوقِ", "the people of the market", "çarşıdakiler")
TITLES = [{"ar": "الْأَعْرَابِيُّ فِي السُّوقِ", "en": "The Bedouin in the Market", "tr": "Çarşıdaki Bedevî"}]
S1 = [
 SEN(1, "A Bedouin went into the market and heard them making mistakes in their speech,", "Bir bedevî çarşıya girdi ve oradakilerin hatalı konuştuğunu duydu;",
 [VERB("دَخَلَ", "dakhala", "m", doer_after=True), NOUN("أَعْرَابِيٌّ", "arabi-bedouin", "fail"), NOUN("السُّوقَ", "suq", "maful", note=(" — عَلَى التَّوَسُّعِ، وَالْأَصْلُ: فِي السُّوقِ", "; by a free use, where «into» is left out", " — tevessü' yoluyla; aslı «çarşının içine»dir")),
  VERB("فَسَمِعَهُمْ", "samia", "m", hid="هُوَ", ref=AR, enc="هُمْ", encref=PP, pre=("fa",)),
  LINK(VERB("يَلْحَنُونَ", "lahana-err", "u5", g=["afal-khamsa"], cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ مِنْ «هُمْ»", "; the clause is a ḥāl of «them», in the seat of nasb", "; cümle «hüm»den hâl olarak mahallen mansûb"), p="،"), "afal-khamsa")]),
 SEN(2, "and he said: «Glory be to God!", "dedi ki: «Sübhânallah!",
 [QALA_HID(AR, pre=("fa",)), NOUN("سُبْحَانَ", "subhan", "mm", mudaf=True, note=(" — لِفِعْلٍ مَحْذُوفٍ وُجُوبًا تَقْدِيرُهُ: أُسَبِّحُ", "; of a verb always left out: «I declare His glory»", " — fiili vücûben mahzûf: «tesbîh ederim»")), ALLAH_MI("!")]),
 SEN(3, "They make mistakes and they make a profit,", "Hata yapıyorlar, kâr da ediyorlar;",
 [LINK(VERB("يَلْحَنُونَ", "lahana-err", "u5", g=["afal-khamsa"]), "afal-khamsa"), LINK(VERB("وَيَرْبَحُونَ", "rabiha", "u5", g=["afal-khamsa"], pre=("wa",)), "afal-khamsa")]),
 SEN(4, "and we make no mistakes and make no profit!»", "biz ise hata da yapmıyoruz, kâr da etmiyoruz!»",
 [PART("وَنَحْنُ", "nahnu", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ" + HAL_WAW[0] + ".", "«we», a detached pronoun, built on ḍamma, in the seat of raf' as the mubtadaʾ" + HAL_WAW[1] + ".", "«biz», munfasıl zamir, damme üzere mebnî, mübtedâ olarak mahallen merfû" + HAL_WAW[2] + ".", ["mubtada-khabar", "al-mabni-wal-mudmar"], pre=("wa-hal",), pos="pron"),
  LA_NAFIYA(), VERB("نَلْحَنُ", "lahana-err", "u", hid="نَحْنُ", ref=("الْأَعْرَابِيِّ وَقَوْمِهِ", "the Bedouin and his people", "bedevî ile kavmi"), cl=KH_MUBT), LA_NAFIYA(pre=("wa",)), VERB("نَرْبَحُ", "rabiha", "u", hid="نَحْنُ", ref=("الْأَعْرَابِيِّ وَقَوْمِهِ", "the Bedouin and his people", "bedevî ile kavmi"), p="!")]),
]
NEW = {"lahana-err": NV("لَحَنَ", "ل ح ن", "I", "to make a mistake in speech, to give a word the wrong ending", "konuşurken i'râb hatası yapmak", level=4)}
V_NEW = {"lahana-err": SG.sound1("fataha", "لَحَن", "لْحَن", "اِلْحَن", "لَحْن", "لَاحِن", None, None, None, "لَحَنَ فِي كَلَامِهِ: أَخْطَأَ فِي الْإِعْرَابِ.")}
GLOSS_HERE = {"suq": ("a market", "çarşı, pazar"), "rabiha": ("to make a profit, to gain", "kâr etmek, kazanmak"), "samia": ("to hear", "duymak, işitmek")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 2, {"ar": "الْأَعْرَابِيُّ فِي السُّوقِ", "en": "The Bedouin in the Market", "tr": "Çarşıdaki Bedevî"},
    {"ar": "يَلْحَنُونَ وَيَرْبَحُونَ", "en": "They err and they gain", "tr": "Hata ediyorlar, kazanıyorlar"},
    "uyun", ("ج ٢ ص ١٧٤ (صَفْحَةُ الشَّامِلَةِ ٦٣٣)", "2:174 (Shamela p. 633)", "2:174 (Şâmile s. 633)"),
    ("خَبَرٌ وَاحِدٌ تَامٌّ مِنْ «دَخَلَ أَعْرَابِيٌّ» إِلَى «وَلَا نَرْبَحُ»", "one whole report, from «دخل أعرابي» to «ولا نربح»", "«دخل أعرابي»den «ولا نربح»a kadar tam bir haber"), vow="part",
    hoca=[("s4 the wāw of «ونحن» taken as the wāw of the ḥāl; a plain conjunction is possible", "s4 «ونحن»daki vâv hâl vâvı alındı; atıf vâvı da olabilir")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
