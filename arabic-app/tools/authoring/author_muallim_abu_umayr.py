"""Author content/samples/hadith-muallim-abu-umayr — «Abū ʿUmayr, what did the little sparrow do?» (v494-MUA).

RECEIVED TEXT, VERBATIM: Abū Dāwūd, al-Sunan (Shamela 117359), no. 4969, 7:325: research/sources/hadith-muallim-abu-umayr-src.txt.
Run: python3 tools/authoring/author_muallim_abu_umayr.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from muallim494_common import *

SLUG = "hadith-muallim-abu-umayr"
ANAS = ("أَنَسٍ", "Anas", "Enes"); BOY = ("أَبِي عُمَيْرٍ", "Abū ʿUmayr", "Ebû Umeyr"); BIRD = ("النُّغَرِ", "the bird", "kuş"); HH = ("أَهْلِ الْبَيْتِ", "the people of the house", "ev halkı")
TITLES = [{"ar": "يَا أَبَا عُمَيْرٍ", "en": "O Abū ʿUmayr", "tr": "Ey Ebû Umeyr"}]
UMAYR = lambda role, p=None: NAME("عُمَيْرٍ", "abu-umayr-boy", role, p=p)
S1 = [
 SEN(1, "God's Messenger (peace and blessings be upon him) used to visit us.", "Allah'ın Elçisi (sallallâhu aleyhi ve sellem) bize uğrardı.",
 [KANA("كَانَ", "m", "after"), RASUL("ismk"), VERB("يَدْخُلُ", "dakhala", "u", hid="هُوَ", ref=("رَسُولِ اللَّهِ", "God's Messenger", "Allah'ın Elçisi"), cl=KH_KANA),
  PRON_J("عَلَيْنَا", "ala", "نَا", hg("يَدْخُلُ", "come in", "«yedhulü»ye"), ("أَنَسٍ وَأَهْلِهِ", "Anas and his family", "Enes ve ailesi"), p="،")]),
 SEN(2, "I had a little brother who was called Abū ʿUmayr.", "Küçük bir kardeşim vardı; künyesi Ebû Umeyr'di.",
 [tok("وَلِي", "li", "prep", ["huruf-jarr", "al-bariz-al-muttasil", "ya-al-mutakallim"], "الْوَاوُ وَاوُ الْحَالِ، وَاللَّامُ حَرْفُ جَرٍّ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، يَعُودُ عَلَى أَنَسٍ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ.",
      "The waw of the ḥāl; the lam is a jarr letter and the ya («me», Anas) is in the seat of jarr; the phrase hangs on an omitted predicate, placed first.", "Hâl vâvı; lâm cer harfi; yâ (Enes) bitişik zamir, mahallen mecrûr; câr-mecrûr öne alınmış mahzûf habere müteallik.",
      segments=[seg("وَ", "wa", "conj"), seg("لِ", "li", "prep"), seg("ي", "pron-1s", "pron")]),
  NOUN("أَخٌ", "akh", "mubtm", note=(" — وَجُمْلَةُ الْمُبْتَدَأِ وَالْخَبَرِ فِي مَحَلِّ نَصْبٍ حَالٌ", "; the sentence is a ḥāl, in the seat of nasb", "; isim cümlesi hâl olarak mahallen mansûb")),
  NOUN("صَغِيرٌ", "saghir", "naat", "raf", of=("أَخٌ", "brother", "ahun"), p="،"),
  VERB("يُكْنَى", "kana-kunya", "pua", g=["naqis-verbs", "naib-al-fail", "mafulayn"], hid="هُوَ", ref=("الْأَخِ", "the brother", "kardeş"), note=("، وَهُوَ مَفْعُولُهُ الْأَوَّلُ فِي الْأَصْلِ", " — it was its first object", " — aslında birinci mef'ûlüdür"), cl=NAAT_RAF),
  NOUN("أَبَا", "ab", "maful2", sign="5", mudaf=True, g=["five-nouns"]), UMAYR("mi", "،")]),
 SEN(3, "He had a nughar, a little bird he played with, and it died.", "Oynadığı bir nugarı, küçük bir kuşu vardı; o da öldü.",
 [KANA("وَكَانَ", "m", "after", pre=("wa",)), PRON_J("لَهُ", "li", "هُ", KHM_FIRST, BOY), NOUN("نُغَرٌ", "nughar", "ismk", note=(" — تَأَخَّرَ عَنِ الْخَبَرِ", "; it comes after the predicate", "; haberden sonra gelmiştir")),
  VERB("يَلْعَبُ", "laiba", "u", hid="هُوَ", ref=BOY, cl=NAAT_RAF), PRON_J("بِهِ", "bi", "هِ", hg("يَلْعَبُ", "plays", "«yel'abü»ye"), BIRD, p="،"),
  VERB("فَمَاتَ", "mata-die", "m", g=["hollow-verbs"], hid="هُوَ", ref=BIRD, pre=("fa",), p=".")]),
 SEN(4, "One day the Prophet (peace and blessings be upon him) came in and saw that he was sad.", "Bir gün Peygamber (sallallâhu aleyhi ve sellem) onun yanına girdi, onu üzgün gördü.",
 [VERB("فَدَخَلَ", "dakhala", "m", doer_after=True, pre=("fa",)), PRON_J("عَلَيْهِ", "ala", "هِ", hg("دَخَلَ", "came in", "«dehale»ye"), BOY), NABI_N("fail"),
  NOUN("ذَاتَ", "dhat", "zarf", mudaf=True, note=(" — نَائِبٌ عَنْ ظَرْفِ الزَّمَانِ لِإِضَافَتِهِ إِلَيْهِ، مُتَعَلِّقٌ بِـ«دَخَلَ»", " — it stands for an adverb of time, being annexed to one; it hangs on «came in»", " — zamana muzâf olduğu için zaman zarfının yerini tutar; «dehale»ye müteallik")),
  NOUN("يَوْمٍ", "yawm", "mi"), VERB("فَرَآهُ", "raa", "ma", g=["naqis-verbs", "mahmuz-verbs"], enc="هُ", encref=BOY, hid="هُوَ", ref=NABI, pre=("fa",)),
  NOUN("حَزِينًا", "hazin", "hal", note=(" — مِنَ الْهَاءِ فِي «رَآهُ»", " — of «him»", " — «onu» zamirinden"), p="،")]),
 SEN(5, "He asked: «What is the matter with him?»", "«Nesi var?» diye sordu.",
 [QALA_HID(NABI, pre=("fa",)), MA_WHAT(), NOUN("شَأْنُهُ", "shan", "khabar", enc="هُ", ref=BOY, p="؟")]),
 SEN(6, "They said: «His nughar has died.»", "«Kuşu öldü» dediler.",
 [QALU(HH), VERB("مَاتَ", "mata-die", "m", g=["hollow-verbs"], doer_after=True, cl=MAQUL), NOUN("نُغَرُهُ", "nughar", "fail", enc="هُ", ref=BOY, p="،")]),
 SEN(7, "So he said: «O Abū ʿUmayr, what did the nughayr do?»", "Bunun üzerine ona: «Ey Ebû Umeyr, nugayr ne yaptı?» dedi.",
 [QALA_HID(NABI, pre=("fa",)), YA(), NOUN("أَبَا", "ab", "munada", sign="5", mudaf=True, g=["five-nouns"]), UMAYR("mi", "،"),
  MA_WHAT("maful"), VERB("فَعَلَ", "faala", "m", doer_after=True), NOUN("النُّغَيْرُ", "nughayr", "fail", g=["emsile-09-tasghir-nisba"], note=(" — تَصْغِيرُ «نُغَرٍ»", " — the diminutive of «nughar»", " — «nugar»ın ism-i tasgîri"), p="؟")]),
]
NEW = {
 "abu-umayr-boy": NP("عُمَيْر", "ʿUmayr — in «Abū ʿUmayr», the by-name of Anas's little brother", "Umeyr — Enes'in küçük kardeşinin künyesi olan «Ebû Umeyr»de geçer", level=2),
 "nughar": NN("نُغَر", "ن غ ر", "a nughar: a small bird like a sparrow", "nugar: serçeye benzer küçük bir kuş", level=4),
 "nughayr": NN("نُغَيْر", "ن غ ر", "a little nughar (diminutive of نُغَر)", "nugarcık, minik kuş (نُغَر'ın tasgîri)", level=4),
}
GLOSS_HERE = {"dakhala": ("to go in; دَخَلَ عَلَيْهِ: he came in to him, visited him", "girmek; دَخَلَ عَلَيْهِ: yanına girdi, ona uğradı"), "kana-kunya": ("to give a by-name with «abū»; يُكْنَى: he is called by it", "künye vermek; يُكْنَى: künyesi …dir"),
              "saghir": ("small, little", "küçük"), "shan": ("matter, state; مَا شَأْنُهُ؟: what is the matter with him?", "iş, hâl; مَا شَأْنُهُ؟: nesi var?"), "faala": ("to do", "yapmak"),
              "dhat": ("ذَاتَ يَوْمٍ: one day", "ذَاتَ يَوْمٍ: bir gün"), "raa": ("to see", "görmek")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "رَوَى أَنَسٌ: مَاتَ طَائِرُ أَخِيهِ، فَكَلَّمَهُ النَّبِيُّ ﷺ", "en": "Told by Anas: his little brother's bird died, and the Prophet ﷺ spoke to him", "tr": "Enes anlatıyor: Küçük kardeşinin kuşu öldü, Peygamber ﷺ onunla konuştu"},
    "abudawud", ("رَقْمُ ٤٩٦٩، ج ٧ ص ٣٢٥", "no. 4969, 7:325", "no. 4969, 7:325"),
    ("مِنْ «كَانَ رَسُولُ اللَّهِ» إِلَى «مَا فَعَلَ النُّغَيْرُ»", "from «كان رسول الله» to «ما فعل النغير»", "«كان رسول الله»dan «ما فعل النغير»e kadar"), vow="part",
    left=("قَبْلَهُ إِسْنَادُهُ إِلَى أَنَسِ بْنِ مَالِكٍ، وَهُوَ الْمُتَكَلِّمُ", "before it stands its chain, down to Anas ibn Mālik, who speaks here", "öncesinde, burada konuşan Enes b. Mâlik'e kadar isnadı durur"),
    extra=ADD(SIGN_, SOUND("إِسْنَادُهُ صَحِيحٌ عِنْدَ مُحَقِّقِ السُّنَنِ شُعَيْبٍ الْأَرْنَاؤُوطِ، وَأَصْلُهُ فِي صَحِيحِ الْبُخَارِيِّ (٦٢٠٣) وَصَحِيحِ مُسْلِمٍ (٢١٥٠)", "its chain is sound, says Shuʿayb al-Arnaʾūṭ, the editor of the Sunan; the core of it is in al-Bukhārī (6203) and Muslim (2150)", "isnadı sahihtir (Sünen'in muhakkiki Şuayb el-Arnaût); aslı Buhârî'de (6203) ve Müslim'de (2150) vardır"),
              SERIES("فِي بَابِ التَّعْلِيمِ بِالْمُمَازَحَةِ وَالْمُدَاعَبَةِ", "under teaching by light and playful words", "şakalaşarak ve gönül alarak öğretme başlığı altındadır")),
    hoca=[("the report says that he spoke to the child when he saw him sad; it does not say that the child laughed or was comforted, and we add nothing", "haber, çocuğu üzgün görünce onunla konuştuğunu söyler; çocuğun güldüğünü yahut teselli bulduğunu söylemez, biz de bir şey eklemedik"),
          ("«nughar» is glossed «a small bird like a sparrow», as the commentators explain it", "«nugar», şârihlerin açıkladığı gibi «serçeye benzer küçük kuş» diye karşılandı"),
          ("«وَلِي أَخٌ» is taken as a ḥāl; the waw could also open a new sentence", "«وَلِي أَخٌ» hâl cümlesi sayıldı; vâv isti'nâf da olabilir")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE)
