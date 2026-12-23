"""Author content/samples/hamqa-abu-yusuf-wa-al-samit — Abū Yūsuf and the man who never spoke (v376-STO).

RECEIVED TEXT, VERBATIM: Ibn al-Jawzī, Akhbār al-Ḥamqā wa-l-Mughaffalīn (Shamela 11068), p. 158 (Shamela p. 146): research/sources/hamqa-abu-yusuf-wa-al-samit-src.txt.
Run: python3 tools/authoring/author_hamqa_abu_yusuf_wa_al_samit.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "hamqa-abu-yusuf-wa-al-samit"
AY_ = ("أَبِي يُوسُفَ", "Abū Yūsuf", "Ebû Yûsuf"); MAN = ("الرَّجُلِ", "the man", "adam"); SUN_ = ("الشَّمْسِ", "the sun", "güneş")
TITLES = [{"ar": "أَبُو يُوسُفَ وَالرَّجُلُ الصَّامِتُ", "en": "Abū Yūsuf and the Silent Man", "tr": "Ebû Yûsuf ile Suskun Adam"}]
S1 = [
 SEN(1, "A man used to sit in Abū Yūsuf's circle and keep silent for long.", "Bir adam Ebû Yûsuf'un meclisinde oturur, uzun uzun susardı.",
 [KANA("كَانَ", "m", ism="after"), NOUN("رَجُلٌ", "rajul", "ismk"), VERB("يَجْلِسُ", "jalasa", "u", hid="هُوَ", ref=MAN, cl=KH_KANA_CL), PREPT("إِلَى", "ila", hg("يَجْلِسُ", "sit", "«yeclisü»ye")), NOUN("أَبِي", "ab", "majr", by="إِلَى", sign="5", mudaf=True), NAME("يُوسُفَ", "yusuf", "mi", dipt="ujma"),
  VERB("فَيُطِيلُ", "atala", "u", g=["hollow-verbs"], form="form-iv-verbs", hid="هُوَ", ref=MAN, pre=("fa",)), NOUN("الصَّمْتَ", "samt", "maful", p="،")]),
 SEN(2, "Abū Yūsuf said to him: «Will you not speak?»", "Ebû Yûsuf ona: «Konuşmaz mısın?» dedi.",
 [QALA_AFTER(pre=("fa",)), PRON_J("لَهُ", "li", "هُ", hg("قَالَ", "said", "«kâle»ye"), ref=MAN), NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("يُوسُفَ", "yusuf", "mi", dipt="ujma", p=":"),
  HAMZA_Q("أَلَا", "la-nafiya", "لَا حَرْفُ نَفْيٍ مَبْنِيٌّ عَلَى السُّكُونِ — وَمَجْمُوعُهُمَا لِلْعَرْضِ: طَلَبٌ بِرِفْقٍ.", "لَا negates; together they ask gently: «will you not…?»", "«lâ» nefiy harfi; ikisi birlikte nazikçe istemeyi (arz) bildirir: «…-mez misin?»", ["la-nafiya"]),
  VERB("تَتَكَلَّمُ", "takallama", "u", form="form-v-verbs", hid="أَنْتَ", ref=MAN, cl=MAQUL, p="؟")]),
 SEN(3, "He said: «Yes indeed. When does the one fasting break his fast?»", "Adam: «Konuşurum. Oruçlu ne zaman iftar eder?» dedi.",
 [QALA_HID(MAN), PART("بَلَى", "bala-yes", "حَرْفُ جَوَابٍ يُبْطِلُ النَّفْيَ قَبْلَهُ مَبْنِيٌّ عَلَى السُّكُونِ.", "«yes indeed», the answer that undoes the negation before it.", "«evet, bilâkis» — kendinden önceki nefyi bozan cevap harfi.", [], p="،"),
  PART("مَتَى", "mata-istifham", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ نَصْبٍ ظَرْفُ زَمَانٍ، مُتَعَلِّقٌ بِـ«يُفْطِرُ».", "«when?», a question noun built on sukūn, an adverb of time in the seat of nasb; it hangs on «break the fast».", "«ne zaman?» — soru ismi, sükûn üzere mebnî, zaman zarfı olarak mahallen mansûb; «yuftıru»ya müteallik.", ["al-istifham", "maful-fih"], pos="noun"),
  VERB("يُفْطِرُ", "aftara", "u", form="form-iv-verbs", doer_after=True, cl=MAQUL), NOUN("الصَّائِمُ", "saim", "fail", p="؟")]),
 SEN(4, "He said: «When the sun has set.»", "Ebû Yûsuf: «Güneş batınca» dedi.",
 [QALA_HID(AY_), IDHA_SH(), VERB("غَابَتِ", "ghaba", "mt", g=["hollow-verbs"], doer_after=True, note=("، وَكُسِرَتِ التَّاءُ لِالْتِقَاءِ السَّاكِنَيْنِ", "; its ta takes a kasra because two quiescents meet", "; iki sâkin karşılaştığı için tâ kesrelendi"), cl=IDHA_SHART), NOUN("الشَّمْسُ", "shams", "fail", note=(" — وَجَوَابُ إِذَا مَحْذُوفٌ لِدَلَالَةِ السُّؤَالِ عَلَيْهِ: أَفْطَرَ", " — the answer of إِذَا is left out, for the question shows it: «he breaks it»", " — izâ'nın cevabı, soru gösterdiği için mahzûftur: «iftar eder»"), p=".")]),
 SEN(5, "He said: «And if it does not set until midnight?»", "Adam: «Ya gece yarısına kadar batmazsa?» dedi.",
 [QALA_HID(MAN), PART("فَإِنْ", "in-shartiyya", "حَرْفُ شَرْطٍ جَازِمٌ مَبْنِيٌّ عَلَى السُّكُونِ، وَجَوَابُهُ مَحْذُوفٌ تَقْدِيرُهُ: فَمَتَى يُفْطِرُ؟", "إِنْ «if», a particle of condition that gives jazm; its answer is left out: «then when does he break it?»", "«İn» şart ve cezm harfi; cevabı mahzûftur: «o hâlde ne zaman iftar eder?»", ["in-shartiyya", "hadhf-wa-taqdir"], pre=("fa",)), LAM_J(),
  VERB("تَغِبْ", "ghaba", "uj", g=["hollow-verbs"], hid="هِيَ", ref=SUN_, cl=SHART_JAZM), PREPT("إِلَى", "ila", hg("تَغِبْ", "set", "«teğıb»e")), NOUN("نِصْفِ", "nisf", "majr", by="إِلَى", mudaf=True), NOUN("اللَّيْلِ", "layl", "mi", p="؟")]),
 SEN(6, "Abū Yūsuf laughed, and said: «You were right to be silent, and I was wrong to call you to speak.»", "Ebû Yûsuf güldü ve dedi ki: «Susmakta isabet etmişsin; seni konuşmaya çağırmakla ben hata ettim.»",
 [VERB("فَضَحِكَ", "dahika", "m", doer_after=True, pre=("fa",)), NOUN("أَبُو", "ab", "fail", sign="5", mudaf=True), NAME("يُوسُفَ", "yusuf", "mi", dipt="ujma"), QALA_HID(AY_, pre=("wa",)),
  VERB("أَصَبْتَ", "asaba", "mta", g=["hollow-verbs"], form="form-iv-verbs", cl=MAQUL), PREPT("فِي", "fi", hg("أَصَبْتَ", "were right", "«esabte»ye")), NOUN("صَمْتِكَ", "samt", "majr", by="فِي", enc="كَ", ref=MAN),
  VERB("وَأَخْطَأْتُ", "akhtaa", "mtu", g=["mahmuz-verbs"], form="form-iv-verbs", pre=("wa",)), PREPT("فِي", "fi", hg("أَخْطَأْتُ", "was wrong", "«ahta'tü»ye")), NOUN("اسْتِدْعَائِي", "istida", "majr", by="فِي", sign="ya", enc="ي", ref=AY_),
  NOUN("لِنُطْقِكَ", "nutq", "majr", pre=("li",), enc="كَ", ref=MAN, note=HG(hg("اسْتِدْعَائِي", "my calling", "«istid'âî»ye")), p=".")]),
]
NEW = {"aftara": NV("أَفْطَرَ", "ف ط ر", "IV", "to break the fast", "iftar etmek, orucu açmak", level=2)}
V_NEW = {"aftara": SG.derived(SG.B4, SG.W4, "ُ", "أَفْطَر", "فْطِر", "أَفْطِر", "إِفْطَار", "مُفْطِر", None, None, None, "لَازِمٌ: أَفْطَرَ الصَّائِمُ: تَرَكَ صَوْمَهُ أَوْ فَرَغَ مِنْهُ.")}
GLOSS_HERE = {"yusuf": ("Yūsuf — in «Abū Yūsuf» Yaʿqūb ibn Ibrāhīm (d. 182 AH), the companion of Abū Ḥanīfa and chief judge", "Yûsuf — «Ebû Yûsuf» Ya'kūb b. İbrâhîm (ö. 182); Ebû Hanîfe'nin talebesi, kâdılkudât"),
              "ghaba": ("(of the sun) to set; to be absent", "(güneş) batmak; görünmemek"), "asaba": ("to be right, to hit the mark", "isabet etmek, doğru yapmak"), "istida": ("calling for, asking for (masdar of اِسْتَدْعَى)", "çağırma, isteme (اِسْتَدْعَى'nın masdarı)")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "سَكَتَ طَوِيلًا ثُمَّ سَأَلَ", "en": "He was silent for long — then he asked a question", "tr": "Uzun süre sustu, sonra bir soru sordu"},
    "hamqa", ("ص ١٥٨ (صَفْحَةُ الشَّامِلَةِ ١٤٦)", "p. 158 (Shamela p. 146)", "s. 158 (Şâmile s. 146)"),
    ("مِنْ «كَانَ رَجُلٌ يَجْلِسُ إِلَى أَبِي يُوسُفَ» إِلَى «اسْتِدْعَائِي لِنُطْقِكَ»", "one whole tale, from «كان رجل يجلس إلى أبي يوسف» to «في استدعائي لنطقك»", "«كان رجل يجلس إلى أبي يوسف»den «في استدعائي لنطقك»e kadar tam bir hikâye"),
    vow="none", left=("قَبْلَهُ «وَعَنْ طَاهِرٍ الزُّهْرِيِّ قَالَ»، وَبَعْدَهُ بَيْتَانِ فِي الصَّمْتِ", "«وعن طاهر الزهري قال» stands before it, and two verses on silence after it", "önünde «وعن طاهر الزهري قال», ardında susmak üzerine iki beyit vardır"),
    hoca=[("a light tale told of Abū Yūsuf: is it welcome on the shelf?", "Ebû Yûsuf hakkında anlatılan hafif bir hikâye: rafta yer alması uygun mudur?")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
