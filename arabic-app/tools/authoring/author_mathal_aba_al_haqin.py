"""Author content/samples/mathal-aba-al-haqin — «أَبَى الْحَقِينُ الْعِذْرَةَ», the milk behind the excuse (v376-STO).

RECEIVED TEXT, VERBATIM: Abū Hilāl al-ʿAskarī, Jamharat al-amthāl (Shamela 6897), vol. 1, § 12 (Shamela p. 26): research/sources/mathal-aba-al-haqin-src.txt.
Run: python3 tools/authoring/author_mathal_aba_al_haqin.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "mathal-aba-al-haqin"
MEN = ("الْقَوْمِ", "the guests", "misafirler"); MAN = ("الرَّجُلِ", "the man", "adam"); MILK = ("اللَّبَنِ", "the milk", "süt")
TITLES = [{"ar": "أَبَى الْحَقِينُ الْعِذْرَةَ", "en": "The Skin of Milk Refuses the Excuse", "tr": "Tulumdaki Süt Özrü Kabul Etmez"}]
S1 = [
 SEN(1, "It began when some people asked a man for milk to drink.", "Aslı şudur: Bir topluluk bir adamdan içmek için süt istedi.",
 [*ASLUHU(), NOUN("قَوْمًا", "qawm", "isminna-anna"), VERB("اسْتَسْقَوْا", "istasqa", "mwa", g=["naqis-verbs"], form="form-x-verbs", cl=KH_ANNA), NOUN("رَجُلًا", "rajul", "maful"), NOUN("لَبَنًا", "laban", "maful2", p=".")]),
 SEN(2, "He kept it from them, and made his excuse to them that he had none.", "Adam vermedi; bulamadığını söyleyip onlardan özür diledi.",
 [VERB("فَمَنَعَهُمْ", "manaa", "m", g=["mafulayn"], hid="هُوَ", ref=MAN, enc="هُمْ", encref=MEN, pre=("fa",)), 
  PART("إِيَّاهُ", "iyya", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ ثَانٍ، يَعُودُ عَلَى اللَّبَنِ.", "«it» — a detached pronoun of nasb, the second object (the milk).", "«onu» — munfasıl nasb zamiri, ikinci mef'ûl (süt).", ["mafulayn", "al-mabni-wal-mudmar"], pos="pron"),
  VERB("وَاعْتَذَرَ", "itadhara", "m", form="form-viii-verbs", hid="هُوَ", ref=MAN, pre=("wa",)), PRON_J("إِلَيْهِمْ", "ila", "هِمْ", hg("اعْتَذَرَ", "made his excuse", "«i'tezera»ya"), ref=MEN), PREPT("مِنْ", "min", hg("اعْتَذَرَ", "made his excuse", "«i'tezera»ya")),
  NOUN("تَعَذُّرِهِ", "taadhdhur", "majr", by="مِنْ", enc="هِ", ref=MILK), PRON_J("عَلَيْهِ", "ala", "هِ", hg("تَعَذُّرِهِ", "its being out of reach", "«teazzürihî»ye"), ref=MAN, p=".")]),
 SEN(3, "They turned round — and there was milk that he had put up in a skin!", "Dönüp baktılar; bir de ne görsünler: Adamın tuluma koyduğu süt orada!",
 [VERB("فَالْتَفَتُوا", "iltafata", "mw", form="form-viii-verbs", note=("، يَعُودُ عَلَى الْقَوْمِ", " (the guests)", " (misafirler)"), pre=("fa",), p="،"),
  PART("فَإِذَا", "idha-fujaiyya", "حَرْفُ مُفَاجَأَةٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ.", "«and there…!» — إِذَا of surprise; it governs nothing.", "«bir de ne görsünler» — müfâcee izâ'sı, amel etmez.", ["huruf-tanbih"], pre=("fa",)),
  ANTA("هُمْ", "hum", MEN), NOUN("بِلَبَنٍ", "laban", "majr", pre=("bi",), note=HG(KHM("خَبَرِ الْمُبْتَدَأِ", "predicate", "mahzûf habere"))), QAD(),
  VERB("حَقَنَهُ", "haqana-milk", "m", hid="هُوَ", ref=MAN, enc="هُ", encref=MILK, cl=NAAT_JARR), PREPT("فِي", "fi", hg("حَقَنَ", "put up", "«hakane»ye")), NOUN("وَطْبٍ", "watb", "majr", by="فِي", p="!")]),
 SEN(4, "They said: «The milk in the skin refuses the excuse.»", "Dediler ki: «Tulumdaki süt özrü kabul etmez.»",
 [QALU(MEN, pre=("fa",)), VERB("أَبَى", "aba", "ma", g=["naqis-verbs", "mahmuz-verbs"], doer_after=True, cl=MAQUL), NOUN("الْحَقِينُ", "haqin", "fail"), NOUN("الْعِذْرَةَ", "idhra", "maful", p=".")]),
]
NEW = {
 "istasqa": NV("اِسْتَسْقَى", "س ق ي", "X", "to ask for a drink", "içecek istemek, su istemek", level=3),
 "haqana-milk": NV("حَقَنَ", "ح ق ن", "I", "to put up (milk) in a skin", "(sütü) tuluma koyup biriktirmek", level=3),
 "watb": NN("وَطْب", "و ط ب", "a skin for milk", "süt tulumu", level=3),
 "haqin": NN("حَقِين", "ح ق ن", "milk put up in the skin", "tulumda bekletilen süt", level=3),
 "idhra": NN("عِذْرَة", "ع ذ ر", "an excuse, the same as عُذْر", "özür; عُذْر ile aynı", level=3),
}
V_NEW = {
 "istasqa": SG.derived_naqis(SG.B10, SG.W10, "َ", "اِسْتَسْقَ", "سْتَسْق", "i", "اِسْتَسْق", "اِسْتِسْقَاء", "مُسْتَسْقٍ", "مُسْتَسْقًى", "اُسْتُسْقِيَ", "يُسْتَسْقَى", "اِسْتَسْقَاهُ: طَلَبَ مِنْهُ أَنْ يَسْقِيَهُ."),
 "haqana-milk": LIKE("dafana", [("د", "ح"), ("ف", "ق")], masdar="حَقْن", ismFail="حَاقِن", ismMaful="مَحْقُون", note="حَقَنَ اللَّبَنَ فِي السِّقَاءِ: صَبَّهُ فِيهِ لِيَجْتَمِعَ."),
}
GLOSS_HERE = {"asl": ("origin, how a thing began", "asıl, bir şeyin başlangıcı"), "manaa": ("to withhold, to keep (a thing) from someone", "vermemek, esirgemek"), "taadhdhur": ("being out of reach, not to be had", "elde bulunmayış, mümkün olmayış"), "aba": ("to refuse", "kabul etmemek, reddetmek"), "itadhara": ("to make one's excuse (إِلَى: to)", "özür dilemek («ilâ» ile)")}
CHAPS = [S1]
CHANGED = [("الْحَقَّيْنِ", "الْحَقِينُ")]
MANIFEST = manifest376(SLUG, 4, TITLES[0],
    {"ar": "يُقَالُ لِمَنْ يَعْتَذِرُ وَلَيْسَ لَهُ عُذْرٌ", "en": "Said to one who makes an excuse when he has none", "tr": "Özrü olmadığı hâlde özür dileyen kimseye söylenir"},
    "askari", ("الْجُزْءُ الْأَوَّلُ، الْمَثَلُ ١٢ (صَفْحَةُ الشَّامِلَةِ ٢٦)", "vol. 1, proverb 12 (Shamela p. 26)", "1. cilt, 12. mesel (Şâmile s. 26)"),
    ("مِنْ «وَأَصْلُهُ أَنَّ قَوْمًا اسْتَسْقَوْا» إِلَى «أَبَى الْحَقِينُ الْعِذْرَةَ»", "one whole tale, from «وأصله أن قوما استسقوا رجلا» to «أبى الحقين العذرة»", "«وأصله أن قوما استسقوا رجلا»den «أبى الحقين العذرة»ye kadar tam bir hikâye"),
    changed=CHANGED, left=("بَعْدَهُ كَلَامٌ فِي أَنَّ الْعُذْرَ وَالْعِذْرَةَ سَوَاءٌ", "a note that عذر and عذرة are one follows and is not taken", "ardından «عذر» ile «عذرة»nin bir olduğuna dair not gelir; alınmadı"),
    said=("to one who makes an excuse when he has none.", "özrü olmadığı hâlde özür dileyen kimseye."),
    hoca=[("the e-text vowels «الحقين» as a dual (الْحَقَّيْنِ), which the sentence cannot bear; read الْحَقِينُ, the milk in the skin", "elektronik metin «الحقين»i tesniye harekelemiş (الْحَقَّيْنِ); cümle bunu taşımaz, الْحَقِينُ (tulumdaki süt) okundu"),
          ("«العذرة» read الْعِذْرَةَ", "«العذرة» الْعِذْرَةَ okundu")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW, CHANGED=CHANGED)
