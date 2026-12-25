"""Author content/samples/siyar-mafawiz-al-isnad — «مَفَاوِزُ تَنْقَطِعُ فِيهَا أَعْنَاقُ الْإِبِلِ», on the shelf «الْأَخْبَار وَالتَّرَاجِم» (v371-A, batch 2).

RECEIVED TEXT, VERBATIM: al-Dhahabī, Siyar aʿlām al-nubalāʾ (the Risāla edition as Shamela 10906 carries it), the entry on ʿAbd Allāh ibn
al-Mubārak (no. 112), vol. 8 p. 400: ONE contiguous run — al-Dhahabī's own isnād to Abū Isḥāq al-Ṭālaqānī and the exchange on the man who prays
for his parents, «أَخْبَرَنَا أَحْمَدُ بنُ سَلاَمَةَ إِجَازَةً» … «أَعْنَاقُ الإِبِلِ». Imported verbatim in v371-I. The print's vowels are kept; the
footnote mark «(١)» is dropped and the hyphens round the taṣliya set as dashes. Ibn al-Mubārak's closing words are an athar: marked with the
manifest's reference exactly (QH), put on the hoca list «to be checked».
Run: python3 tools/authoring/author_siyar_mafawiz_al_isnad.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from imports371_common import *

SLUG = "siyar-mafawiz-al-isnad"
QH_NOTE, QH_EXTRA, QH_HOCA = QH(SLUG)
AKH = H("بِـ«أَخْبَرَنَا»", "«told us»", "«ahberanâ»ya")
IM = ("ابْنِ الْمُبَارَكِ", "Ibn al-Mubārak", "İbnü'l-Mübârek")
AI = ("أَبِي إِسْحَاقَ الطَّالْقَانِيِّ", "Abū Isḥāq al-Ṭālaqānī", "Ebû İshâk et-Tâlakānî")
RJ = ("الرَّجُلِ", "the man", "adam")
HJ = ("الْحَجَّاجِ بْنِ دِينَارٍ", "al-Ḥajjāj ibn Dīnār", "Haccâc b. Dînâr")
HD = H("بِـ«حَدَّثَنَا»", "«told us»", "«haddesenâ»ya")
def SAYER(ar, en, tr): return (" — وَالْقَائِلُ " + ar, " — " + en + " speaking", " — söyleyen " + tr)
def AMMAN(p="؟"):
    return tok("عَمَّنْ", "an", "prep", ["huruf-jarr", "al-istifham"],
        "عَنْ حَرْفُ جَرٍّ أُدْغِمَتْ نُونُهُ فِي مِيمِ «مَنْ»، وَمَنْ اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِفِعْلٍ مَحْذُوفٍ: عَمَّنْ يَرْوِيهِ؟",
        "عَنْ «from», its nūn merged into the mīm of مَنْ «whom?», a question noun built on sukūn in the seat of jarr; the phrase hangs on an omitted «does he relate it».",
        "«An» cer harfi, nûnu «men»in mîmine idgâm edilmiş; «men» soru ismi, sükûn üzere mebnî, mahallen mecrûr; câr-mecrûr mahzûf «rivayet eder»e müteallik.",
        segments=[seg("عَ", "an", "prep"), seg("مَّنْ", "man", "pron")], punct=p)
def THIQA():
    return NOUN("ثِقَةٌ", "thiqa", "khabar", note=(" — لِمُبْتَدَإٍ مَحْذُوفٍ: هُوَ ثِقَةٌ؛ مَصْدَرٌ وُصِفَ بِهِ فَيَلْزَمُ الْإِفْرَادَ", " — of an omitted mubtadaʾ, «he is …»; a maṣdar used as a description, so it stays singular",
                                                  " — mahzûf mübtedânın: «o güvenilirdir»; vasıf olarak kullanılan masdar, bu yüzden tekil kalır"), p="،")
TITLES = [{"ar": "مَفَاوِزُ تَنْقَطِعُ فِيهَا أَعْنَاقُ الْإِبِلِ", "en": "Deserts where camels' necks give out", "tr": "Develerin boyunlarının kesildiği çöller"}]
S1 = [
 SEN(1, "Aḥmad ibn Salāma told us by licence, from ʿAbd al-Raḥīm ibn Muḥammad al-Kāghidī: Abū ʿAlī al-Ḥaddād told us; Abū Nuʿaym al-Ḥāfiẓ told us; Ibrāhīm ibn ʿAbd Allāh related to us; Muḥammad ibn Isḥāq related to us; Aḥmad ibn Saʿīd al-Dārimī related to us; Abū Isḥāq al-Ṭālaqānī related to us; he said:",
     "Bize Ahmed b. Selâme icâzetle, Abdurrahîm b. Muhammed el-Kâğıdî'den haber verdi: Bize Ebû Ali el-Haddâd haber verdi; bize Ebû Nuaym el-Hâfız haber verdi; bize İbrâhîm b. Abdullah anlattı; bize Muhammed b. İshâk anlattı; bize Ahmed b. Saîd ed-Dârimî anlattı; bize Ebû İshâk et-Tâlakānî anlattı; dedi ki:",
 [ISNAD_AKHBARANA(note=SAYER("الذَّهَبِيُّ", "al-Dhahabī", "Zehebî")),
  NAME("أَحْمَدُ", "ahmad", "fail", note=NT), BN("raf", ("أَحْمَدُ", "Aḥmad", "Ahmed")), NAME("سَلَامَةَ", "salama-alam", "mi", dipt="tanith"),
  NOUN("إِجَازَةً", "ijaza", "hal", note=(" — مَصْدَرٌ فِي مَوْضِعِ الْحَالِ: مُجِيزًا، أَيْ: أَخْبَرَنَا بِالْإِجَازَةِ لَا بِالسَّمَاعِ", " — a maṣdar standing as a ḥāl: «by licence», not by hearing", " — hâl yerinde masdar: semâ' ile değil «icâzetle»"), p="،"),
  AN(hang=AKH), NOUN("عَبْدِ", "abd", "majr", by="عَنْ", mudaf=True), NAME("الرَّحِيمِ", "rahim", "mi"),
  BN("jarr", ("عَبْدِ الرَّحِيمِ", "ʿAbd al-Raḥīm", "Abdurrahîm")), NAME("مُحَمَّدٍ", "muhammad", "mi"),
  NOUN("الْكَاغِدِيِّ", "kaghidi", "naat", "jarr", of=("عَبْدِ الرَّحِيمِ", "ʿAbd al-Raḥīm", "Abdurrahîm"), note=(" — نِسْبَةٌ إِلَى الْكَاغِدِ (الْوَرَقِ): صَانِعِهِ أَوْ بَائِعِهِ", " — a nisba to kāghid, paper: its maker or seller", " — kâğıda (kâğıt yapan ya da satan) nisbet"), p="،"),
  ISNAD_AKHBARANA(note=SAYER("عَبْدُ الرَّحِيمِ الْكَاغِدِيُّ", "ʿAbd al-Raḥīm al-Kāghidī", "Abdurrahîm el-Kâğıdî")),
  NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("عَلِيٍّ", "ali", "mi"),
  NOUN("الْحَدَّادُ", "haddad", "naat", "raf", of=("أَبُو عَلِيٍّ", "Abū ʿAlī", "Ebû Ali"), note=(" — لَقَبٌ بِالصَّنْعَةِ", " — a by-name from the trade", " — meslek lakabı"), p="،"),
  ISNAD_AKHBARANA(note=SAYER("أَبُو عَلِيٍّ الْحَدَّادُ", "Abū ʿAlī al-Ḥaddād", "Ebû Ali el-Haddâd")),
  NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("نُعَيْمٍ", "nuaym", "mi"),
  NOUN("الْحَافِظُ", "hafiz", "naat", "raf", of=("أَبُو نُعَيْمٍ", "Abū Nuʿaym", "Ebû Nuaym"), note=(" — لَقَبٌ لِأَئِمَّةِ الْحَدِيثِ", " — a title of the masters of ḥadīth", " — hadis imamlarının unvanı"), p="،"),
  ISNAD_HADDATHANA(), NAME("إِبْرَاهِيمُ", "ibrahim", "fail", dipt="ujma"), BN("raf", ("إِبْرَاهِيمُ", "Ibrāhīm", "İbrâhîm")),
  NOUN("عَبْدِ", "abd", "mi", mudaf=True), ALLAH_MI(p="،"),
  ISNAD_HADDATHANA(), NAME("مُحَمَّدُ", "muhammad", "fail", note=NT), BN("raf", ("مُحَمَّدُ", "Muḥammad", "Muhammed")), NAME("إِسْحَاقَ", "ishaq", "mi", dipt="ujma", p="،"),
  ISNAD_HADDATHANA(), NAME("أَحْمَدُ", "ahmad", "fail", note=NT), BN("raf", ("أَحْمَدُ", "Aḥmad", "Ahmed")), NAME("سَعِيدٍ", "said-name", "mi"),
  NOUN("الدَّارِمِيُّ", "darimi", "naat", "raf", of=("أَحْمَدُ", "Aḥmad", "Ahmed"), note=(" — نِسْبَةٌ إِلَى بَنِي دَارِمٍ", " — a nisba to the Banū Dārim", " — Benî Dârim'e nisbet"), p="،"),
  ISNAD_HADDATHANA(), NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("إِسْحَاقَ", "ishaq", "mi", dipt="ujma"),
  NOUN("الطَّالْقَانِيُّ", "talaqani", "naat", "raf", of=("أَبُو إِسْحَاقَ", "Abū Isḥāq", "Ebû İshâk"), note=(" — نِسْبَةٌ إِلَى الطَّالْقَانِ، كَذَا ضَبَطَتْهُ الطَّبْعَةُ بِسُكُونِ اللَّامِ", " — a nisba to al-Ṭālqān, so vowelled in the print, with sukūn on the lām", " — Tâlakān'a nisbet; baskı lâmı sükûnla harekeler"), p="،"),
  QALA_HID(AI)]),
 SEN(2, "I asked Ibn al-Mubārak about a man praying on behalf of his parents, and he said: Who relates it?",
     "İbnü'l-Mübârek'e anne babası adına namaz kılan adamı sordum; dedi ki: Bunu kim rivayet ediyor?",
 [VERB("سَأَلْتُ", "saala", "mtu", g=["mahmuz-verbs"], cl=(" — وَالْجُمْلَةُ مَقُولُ الْقَوْلِ", "; the clause is what is said", "; cümle mekūlü'l-kavl")),
  NOUN("ابْنَ", "ibn", "maful", mudaf=True), NAME("الْمُبَارَكِ", "mubarak-name", "mi"),
  AN("عَنِ", H("بِـ«سَأَلْتُ»", "«I asked»", "«seeltu»ya")), NOUN("الرَّجُلِ", "rajul", "majr", by="عَنْ"),
  VERB("يُصَلِّي", "salla", "uy", form="form-ii-verbs", g=["naqis-verbs"], hid="هُوَ", ref=RJ,
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ مِنَ «الرَّجُلِ»، وَيَجُوزُ كَوْنُهَا نَعْتًا لَهُ لِأَنَّ «أَلْ» فِيهِ لِلْجِنْسِ", "; the clause is a ḥāl of «the man», in the seat of nasb — or, «al-» naming the kind, a description of him",
           "; cümle «er-racül»den hâl, mahallen mansûb — «el» cins için olduğundan ona na't da olabilir")),
  AN(hang=H("بِـ«يُصَلِّي»", "«praying»", "«yusallî»ye")),
  NOUN("أَبَوَيْهِ", "ab", "majr", by="عَنْ", sign="du", enc="هِ", ref=RJ,
       note=(" — وَحُذِفَتْ نُونُهُ لِلْإِضَافَةِ؛ وَالْأَبَوَانِ: الْأَبُ وَالْأُمُّ تَغْلِيبًا", " — its nūn dropped in the iḍāfa; «the two fathers» are father and mother, by taghlīb", " — nûnu izâfetten düştü; «ebeveyn»: tağlîb yoluyla baba ve anne"), p="،"),
  QALA_HID(IM, pre=("fa",)), MAN_Q(),
  VERB("يَرْوِيهِ", "rawa", "uy", g=["naqis-verbs"], enc="هِ", encref=("الْخَبَرِ الْمَسْئُولِ عَنْهُ", "the report asked about", "sorulan rivayet"), hid="هُوَ", ref=("مَنْ", "«who»", "«men»"),
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «مَنْ»", "; the clause is the predicate of «who», in the seat of raf'", "; cümle «men»in haberi, mahallen merfû"), p="؟")]),
 SEN(3, "I said: Shihāb ibn Khirāsh.", "Dedim ki: Şihâb b. Hırâş.",
 [VERB("قُلْتُ", "qala", "mtu", g=["hollow-verbs"], cl=QALA_W, p=":"),
  NAME("شِهَابُ", "shihab-alam", "fail", note=(" — لِفِعْلٍ مَحْذُوفٍ دَلَّ عَلَيْهِ السُّؤَالُ: يَرْوِيهِ شِهَابٌ" + NT[0], " — of a verb left out, the question showing it: «Shihāb relates it»" + NT[1], " — sorunun gösterdiği mahzûf fiilin: «onu Şihâb rivayet eder»" + NT[2])),
  BN("raf", ("شِهَابُ", "Shihāb", "Şihâb")), NAME("خِرَاشٍ", "hirash", "mi", p=".")]),
 SEN(4, "He said: Trustworthy. From whom?", "Dedi ki: Güvenilirdir. Kimden?",
 [QALA_HID(IM), THIQA(), AMMAN()]),
 SEN(5, "I said: From al-Ḥajjāj ibn Dīnār.", "Dedim ki: Haccâc b. Dînâr'dan.",
 [VERB("قُلْتُ", "qala", "mtu", g=["hollow-verbs"], cl=QALA_W, p=":"),
  AN("عَنِ", H("بِفِعْلٍ مَحْذُوفٍ: يَرْوِيهِ عَنِ الْحَجَّاجِ", "an omitted «he relates it»", "mahzûf «onu rivayet eder»e")),
  NAME("الْحَجَّاجِ", "hajjaj-alam", "majr", by="عَنْ"), BN("jarr", ("الْحَجَّاجِ", "al-Ḥajjāj", "Haccâc")), NAME("دِينَارٍ", "dinar-name", "mi", p=".")]),
 SEN(6, "He said: Trustworthy. From whom?", "Dedi ki: Güvenilirdir. Kimden?",
 [QALA_HID(IM), THIQA(), AMMAN()]),
 SEN(7, "I said: From the Prophet — God bless him and grant him peace.", "Dedim ki: Peygamber'den — Allah ona salât ve selâm etsin.",
 [VERB("قُلْتُ", "qala", "mtu", g=["hollow-verbs"], cl=QALA_W, p=":"),
  AN("عَنِ", H("بِفِعْلٍ مَحْذُوفٍ: يَرْوِيهِ عَنِ النَّبِيِّ", "an omitted «he relates it»", "mahzûf «onu rivayet eder»e")),
  NOUN("النَّبِيِّ", "nabi", "majr", by="عَنْ"), *SALLA(p=".")]),
 SEN(8, "He said: Between him and the Prophet — God bless him and grant him peace — lie deserts in which the camels' necks give out.",
     "Dedi ki: Onunla Peygamber — Allah ona salât ve selâm etsin — arasında, develerin boyunlarının koptuğu çöller var.",
 [QALA_HID(IM),
  NOUN("بَيْنَهُ", "bayna", "zarf", enc="هُ", ref=HJ,
       note=(" — ظَرْفُ مَكَانٍ مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ" + QH_NOTE[0], " — an adverb of place hanging on the omitted predicate, put first" + QH_NOTE[1], " — öne alınmış mahzûf habere müteallik mekân zarfı" + QH_NOTE[2])),
  NOUN("وَبَيْنَ", "bayna", "atf", "nasb", mudaf=True, pre=("wa",)), NOUN("النَّبِيِّ", "nabi", "mi"), *SALLA(),
  NOUN("مَفَاوِزُ", "mafaza", "mubtm", dipt="muntaha", note=(" — جَمْعُ مَفَازَةٍ", " — plural of mafāza", " — mefâze'nin çoğulu")),
  VERB("تَنْقَطِعُ", "inqataa", "u", form="form-vii-verbs", doer_after=True,
       cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ نَعْتٌ لِـ«مَفَاوِزُ»", "; the clause describes «deserts», in the seat of raf'", "; cümle «mefâvizu»nun na'tı, mahallen merfû")),
  PRON_J("فِيهَا", "fi", "هَا", H("بِـ«تَنْقَطِعُ»", "«give out»", "«tenkatıu»ya"), ref=("الْمَفَاوِزِ", "the deserts", "çöller")),
  NOUN("أَعْنَاقُ", "unuq", "fail", mudaf=True, note=(" — جَمْعُ عُنُقٍ", " — plural of ʿunuq", " — unuk'un çoğulu")), NOUN("الْإِبِلِ", "ibil", "mi", p=".")]),
]
CHAPS = [S1]
NEW_GLOSS = {
 "salama-alam": NP("سَلَامَة", "Salāma — a man's name (here the father of Aḥmad ibn Salāma, al-Dhahabī's licensing master)", "Selâme — erkek adı (burada Zehebî'ye icâzet veren Ahmed b. Selâme'nin babası)"),
 "kaghidi": NN("كَاغِدِيّ", "ك غ د", "al-Kāghidī — a nisba to paper (kāghid): one who makes or sells it", "el-Kâğıdî — kâğıda nisbet: kâğıt yapan ya da satan", level=5),
 "darimi": NN("دَارِمِيّ", "د ر م", "al-Dārimī — a nisba to the Banū Dārim (of Tamīm)", "ed-Dârimî — (Temîm'den) Benî Dârim'e nisbet", level=5),
 "talaqani": NN("طَالْقَانِيّ", "ط ل ق", "al-Ṭālaqānī — a nisba to al-Ṭālqān (a town of Khurāsān)", "et-Tâlakānî — Tâlakān'a (Horasan'da bir şehir) nisbet", level=5),
 "dinar-name": NP("دِينَار", "Dīnār — a man's name (here the father of al-Ḥajjāj ibn Dīnār)", "Dînâr — erkek adı (burada Haccâc b. Dînâr'ın babası)"),
}
GLOSS_HERE = {"ahmad": ("Aḥmad — here Aḥmad ibn Salāma (al-Dhahabī's master) and Aḥmad ibn Saʿīd al-Dārimī", "Ahmed — burada Ahmed b. Selâme (Zehebî'nin hocası) ve Ahmed b. Saîd ed-Dârimî"),
              "rahim": ("al-Raḥīm — «the Mercy-Giving»; here in the name ʿAbd al-Raḥīm", "er-Rahîm — burada «Abdurrahîm» adında"),
              "muhammad": ("Muḥammad — here the father of ʿAbd al-Raḥīm al-Kāghidī, and Muḥammad ibn Isḥāq", "Muhammed — burada Abdurrahîm el-Kâğıdî'nin babası ve Muhammed b. İshâk"),
              "ali": ("ʿAlī — here in the kunya «Abū ʿAlī» (al-Ḥaddād)", "Ali — burada «Ebû Ali» künyesinde (el-Haddâd)"),
              "nuaym": ("Nuʿaym — here in the kunya «Abū Nuʿaym» (al-Iṣbahānī, the ḥāfiẓ)", "Nuaym — burada «Ebû Nuaym» künyesinde (el-İsfahânî, hâfız)"),
              "hafiz": ("al-Ḥāfiẓ — a title of the masters of ḥadīth", "el-Hâfız — hadis imamlarının unvanı"),
              "haddad": ("al-Ḥaddād — «the smith», a by-name from the trade", "el-Haddâd — «demirci», meslek lakabı"),
              "ishaq": ("Isḥāq — here Muḥammad ibn Isḥāq's father, and in the kunya «Abū Isḥāq» (al-Ṭālaqānī)", "İshâk — burada Muhammed b. İshâk'ın babası ve «Ebû İshâk» künyesinde (et-Tâlakānî)"),
              "said-name": ("Saʿīd — here the father of Aḥmad ibn Saʿīd al-Dārimī", "Saîd — burada Ahmed b. Saîd ed-Dârimî'nin babası"),
              "shihab-alam": ("Shihāb — here Shihāb ibn Khirāsh", "Şihâb — burada Şihâb b. Hırâş"),
              "hirash": ("Khirāsh — here the father of Shihāb ibn Khirāsh", "Hırâş — burada Şihâb b. Hırâş'ın babası"),
              "hajjaj-alam": ("al-Ḥajjāj — here al-Ḥajjāj ibn Dīnār", "Haccâc — burada Haccâc b. Dînâr"),
              "salla": ("to pray (a prayer); of God, to bless (صَلَّى اللهُ عَلَيْهِ)", "namaz kılmak; Allah için: salât etmek (sallallâhu aleyhi)"),
              "thiqa": ("trustworthy — said of a reliable transmitter (the maṣdar used as a description)", "güvenilir — sağlam râvi için (vasıf olarak kullanılan masdar)"),
              "ijaza": ("licence — the master's permission to transmit what he relates, without hearing it read", "icâzet — hocanın, okunduğunu dinletmeden rivayetine verdiği izin")}
_bad, OURS = siyar_layers(SLUG, CHAPS)
assert not _bad, ("a printed vowel changed", _bad)
WDIFF = witness_diff(SLUG)
HOCA = [QH_HOCA,
        ("«يُصَلِّي عَنْ أَبَوَيْهِ» — taken as a ḥāl of «الرَّجُلِ»; a description (the article naming the kind) is the other reading", "«yusallî an ebeveyhi» — «er-racül»den hâl alındı; (cins için «el») na't okuması da mümkündür"),
        ("«شِهَابُ بْنُ خِرَاشٍ» — the doer of «يَرْوِيهِ» left out; the predicate of an omitted «هُوَ» is the other reading", "«Şihâbu bnu Hırâş» — mahzûf «yervîhi»nin fâili; mahzûf «hüve»nin haberi de olabilir"),
        ("«إِجَازَةً» — a maṣdar standing as a ḥāl («by licence»)", "«icâzeten» — hâl yerinde masdar («icâzetle»)")]
MANIFEST = manifest_siyar(SLUG, 3, {"ar": "مَفَاوِزُ تَنْقَطِعُ فِيهَا أَعْنَاقُ الْإِبِلِ", "en": "Deserts Where Camels' Necks Give Out", "tr": "Develerin Boyunlarının Koptuğu Çöller"},
  {"ar": "ابْنُ الْمُبَارَكِ وَالْإِسْنَادُ", "en": "Ibn al-Mubārak and the isnād", "tr": "İbnü'l-Mübârek ve isnad"},
  "the entry on ʿAbd Allāh ibn al-Mubārak (no. 112)", "Abdullah b. el-Mübârek maddesi (no. 112)", "تَرْجَمَةُ عَبْدِ اللهِ بْنِ الْمُبَارَكِ (رَقْمُ ١١٢)", 8, "400", "vol. 7, p. 378",
  "from «أَخْبَرَنَا أَحْمَدُ بنُ سَلاَمَةَ إِجَازَةً» to «أَعْنَاقُ الإِبِلِ» — al-Dhahabī's own isnād to Abū Isḥāq al-Ṭālaqānī and the exchange with Ibn al-Mubārak",
  "«أَخْبَرَنَا أَحْمَدُ بنُ سَلاَمَةَ إِجَازَةً»den «أَعْنَاقُ الإِبِلِ»e kadar — Zehebî'nin Ebû İshâk et-Tâlakānî'ye uzanan kendi isnadı ve İbnü'l-Mübârek'le konuşma",
  "مِنْ «أَخْبَرَنَا أَحْمَدُ بْنُ سَلَامَةَ إِجَازَةً» إِلَى «أَعْنَاقُ الْإِبِلِ»", OURS, WDIFF, hoca=HOCA,
  dropped_en="the witness writes the taṣliya as the single sign «ﷺ», read here as its four words", dropped_tr="şâhit baskı salvele'yi tek «ﷺ» işaretiyle yazar; burada dört kelimesi olarak okundu",
  extra_en=QH_EXTRA[0], extra_tr=QH_EXTRA[1], extra_ar=QH_EXTRA[2])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW_GLOSS, MANIFEST, GLOSS_HERE)
