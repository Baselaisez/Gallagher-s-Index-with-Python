"""Author content/samples/adhkiya-al-dabu-wa-al-zabya — the hyena and the gazelle on one donkey (v376-STO).

RECEIVED TEXT, VERBATIM: Ibn al-Jawzī, Kitāb al-Adhkiyāʾ (Shamela 6938), p. 243 (Shamela p. 239): research/sources/adhkiya-al-dabu-wa-al-zabya-src.txt.
Run: python3 tools/authoring/author_adhkiya_al_dabu_wa_al_zabya.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "adhkiya-al-dabu-wa-al-zabya"
HY = ("الضَّبُعِ", "the hyena", "sırtlan"); GZ = ("الظَّبْيَةِ", "the gazelle", "ceylan"); TELL = ("الرُّوَاةِ", "those who tell it", "anlatanlar"); MA_ = ("«مَا»", "مَا", "«mâ»")
TITLES = [{"ar": "الضَّبُعُ وَالظَّبْيَةُ", "en": "The Hyena and the Gazelle", "tr": "Sırtlan ile Ceylan"}]
def HOW(noun, enc, ref, sign=None, p=".", cl=MAQUL_N):
    return [tok("مَا", "ma-taajjubiyya", "pron", ["fil-al-taajjub-fil-kafiya", "mubtada-khabar"], "مَا التَّعَجُّبِيَّةُ نَكِرَةٌ تَامَّةٌ بِمَعْنَى «شَيْءٌ»، مَبْنِيَّةٌ عَلَى السُّكُونِ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ" + cl[0] + ".",
                "The مَا of wonder — an indefinite «something», built on sukūn in the seat of raf' as the mubtadaʾ" + cl[1] + ".", "Taaccüb «mâ»sı — «bir şey» anlamında tam nekre; sükûn üzere mebnî, mübtedâ olarak mahallen merfû" + cl[2] + "."),
            VERB("أَفْرَهَ", "afraha-wonder", "m", form="form-iv-verbs", g=["fil-al-taajjub-fil-kafiya"], hid="هُوَ", ref=MA_, note=("، وَهُوَ فِعْلُ تَعَجُّبٍ جَامِدٌ", "; a frozen verb of wonder", "; câmid taaccüb fiili"), cl=KH_MUB_CL),
            NOUN(noun, "himar", "maful", sign=sign, enc=enc, ref=ref, note=(" — وَهُوَ الْمُتَعَجَّبُ مِنْهُ", " — the thing wondered at", " — taaccüb edilen şey"), p=p)]
S1 = [
 SEN(1, "They said: The hyena saw a gazelle on a donkey.", "Dediler ki: Sırtlan, eşeğe binmiş bir ceylan gördü.",
 [QALU(TELL), VERB("وَرَأَتِ", "raa", "mtd", g=["naqis-verbs", "mahmuz-verbs"], doer_after=True, note=("، وَكُسِرَتِ التَّاءُ لِالْتِقَاءِ السَّاكِنَيْنِ", "; its ta takes a kasra because two quiescents meet", "; iki sâkin karşılaştığı için tâ kesrelendi"), pre=("wa-isti",)),
  NOUN("الضَّبُعُ", "dabu-hyena", "fail"), NOUN("ظَبْيَةً", "zabya", "maful"), PREPT("عَلَى", "ala", KHM("نَعْتٍ لِـ«ظَبْيَةً»", "adjective of «a gazelle»", "«zabyeten»in na'tına")), NOUN("حِمَارٍ", "himar", "majr", by="عَلَى", p=".")]),
 SEN(2, "She said: «Take me up behind you», and the gazelle took her up.", "«Beni arkana al» dedi; ceylan da onu arkasına aldı.",
 [QALAT_HID(HY, pre=("fa",)), VERB("أَرْدِفِينِي", "ardafa", "amry", g=["imperative-amr"], form="form-iv-verbs", enc="نِي", encref=HY, cl=MAQUL, p="،"),
  VERB("فَأَرْدَفَتْهَا", "ardafa", "mt", form="form-iv-verbs", hid="هِيَ", ref=GZ, enc="هَا", encref=HY, pre=("fa",), p=".")]),
 SEN(3, "She said: «How brisk your donkey is!»", "Sırtlan: «Eşeğin ne kadar da canlı!» dedi.", [QALAT_HID(HY, pre=("fa",)), *HOW("حِمَارَكِ", "كِ", GZ, p="!")]),
 SEN(4, "Then she rode on a little, and said: «How brisk your donkey is!»", "Biraz yol aldı, yine: «Eşeğin ne kadar da canlı!» dedi.",
 [THUMMA(), VERB("سَارَتْ", "sara-travel", "mt", g=["hollow-verbs"], hid="هِيَ", ref=HY),
  NOUN("يَسِيرًا", "yasir", "nmm", "nasb", note=(" — نَعْتٌ لِمَصْدَرٍ مَحْذُوفٍ: سَيْرًا يَسِيرًا", " — it describes an omitted maṣdar: «a little going»", " — mahzûf masdarın na'tı: «seyran yesîran»"), p="،"),
  QALAT_HID(HY, pre=("fa",)), *HOW("حِمَارَكِ", "كِ", GZ, p="!")]),
 SEN(5, "The gazelle said: «Get down, before you say: How brisk my donkey is!»", "Ceylan dedi ki: «“Eşeğim ne kadar da canlı!” demeden önce in aşağı!»",
 [QALA_AFTER(pre=("fa",), fem=True), NOUN("الظَّبْيَةُ", "zabya", "fail", p=":"), VERB("انْزِلِي", "nazala", "amry", g=["imperative-amr"], cl=MAQUL),
  NOUN("قَبْلَ", "qabla", "zarf", mudaf=True, note=(" — مُتَعَلِّقٌ بِـ«انْزِلِي»", " — it hangs on «get down»", " — «inzilî»ye müteallik")),
  AN_M(("فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "the second term of the iḍāfa, in the seat of jarr", "muzâfun ileyh, mahallen mecrûr")),
  VERB("تَقُولِي", "qala", "u5n", g=["hollow-verbs", "afal-khamsa"], cl=QALA_W, p=":"), *HOW("حِمَارِي", "ي", HY, sign="ya", p="!")]),
]
NEW = {
 "dabu-hyena": NN("ضَبُع", "ض ب ع", "a hyena (the word is feminine)", "sırtlan (müennes sayılır)", level=2),
 "afraha-wonder": NV("أَفْرَهَ", "ف ر ه", "IV", "how brisk (it is)! — the verb of wonder from فَرُهَ «to be brisk, lively» (of a mount)", "ne kadar da canlı! — فَرُهَ «(binek) canlı, yürüyüşlü olmak»tan taaccüb fiili", level=3),
}
V_NEW = {
 "afraha-wonder": SG.derived(SG.B4, SG.W4, "ُ", "أَفْرَه", "فْرِه", "أَفْرِه", "إِفْرَاه", "مُفْرِه", None, None, None, "«مَا أَفْرَهَهُ!»: فِعْلُ تَعَجُّبٍ مِنْ فَرُهَ، جَامِدٌ لَا يَتَصَرَّفُ؛ وَالتَّصْرِيفُ هُنَا لِأَفْرَهَ: صَارَ لَهُ دَابَّةٌ فَارِهَةٌ."),
}
GLOSS_HERE = {"sara-travel": ("to go along, to travel (سَارَ يَسِيرُ)", "yürümek, yol almak (سَارَ يَسِيرُ)"), "yasir": ("a little", "az, biraz"), "ardafa": ("to take (someone) up behind one on a mount (Form IV)", "(birini) bineğin arkasına almak (if'âl)")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "حِمَارُكِ … ثُمَّ حِمَارِي!", "en": "First «your donkey» — and soon «my donkey»", "tr": "Önce «eşeğin», az sonra «eşeğim»"},
    "adhkiya", ("ص ٢٤٣ (صَفْحَةُ الشَّامِلَةِ ٢٣٩)", "p. 243 (Shamela p. 239)", "s. 243 (Şâmile s. 239)"),
    ("مِنْ «قَالُوا: وَرَأَتِ الضَّبُعُ» إِلَى «مَا أَفْرَهَ حِمَارِي»", "one whole tale, from «قالوا ورأت الضبع» to «ما أفره حماري»", "«قالوا ورأت الضبع»den «ما أفره حماري»ye kadar tam bir hikâye"),
    changed=[("وَرَأَتْ", "وَرَأَتِ")], kept=[("«حِمَارَكِ» فِي الْمَرَّتَيْنِ", "«حمارك» both times", "«حمارك» iki yerde de")],
    hoca=[("the second «ما أفره حمارك» stands as printed; the point of the tale would be sharper with «حمارنا» («our donkey»), but no witness was at hand", "ikinci «ما أفره حمارك» baskıdaki gibi bırakıldı; «حمارنا» (eşeğimiz) nükteyi keskinleştirirdi, fakat elde şâhit yoktu"),
          ("«ورأت» takes a kasra before the sākin of «الضبع», where the e-text prints a sukūn", "elektronik metinde sükûnlu olan «ورأت»in tâsı, «الضبع»den önce kesrelendi")])
CHANGED = [("وَرَأَتْ", "وَرَأَتِ")]
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW, CHANGED=CHANGED)
