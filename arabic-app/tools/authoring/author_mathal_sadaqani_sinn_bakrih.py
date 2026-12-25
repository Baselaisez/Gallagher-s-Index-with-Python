"""Author content/samples/mathal-sadaqani-sinn-bakrih — «صَدَقَنِي سِنُّ بَكْرِهِ», the camel that told the truth (v376-STO).

RECEIVED TEXT, VERBATIM: Abū Hilāl al-ʿAskarī, Jamharat al-amthāl (Shamela 6897), vol. 1, § 1076 (Shamela p. 573): research/sources/mathal-sadaqani-sinn-bakrih-src.txt.
Run: python3 tools/authoring/author_mathal_sadaqani_sinn_bakrih.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "mathal-sadaqani-sinn-bakrih"
BUY = ("الْمُشْتَرِي", "the buyer", "alıcı"); SELL = ("الْبَائِعِ", "the seller", "satıcı"); CAM = ("الْبَعِيرِ", "the camel", "deve"); MAN = ("الرَّجُلِ", "the man", "adam"); AFF = ("الْأَمْرِ", "the matter", "iş")
TITLES = [{"ar": "صَدَقَنِي سِنُّ بَكْرِهِ", "en": "His Camel's Tooth Told Me the Truth", "tr": "Devesinin Dişi Bana Doğruyu Söyledi"}]
S1 = [
 SEN(1, "It is said of a man who lies in a matter where something about him shows the truth.", "Bu söz, bir işte yalan söyleyen, ama hâllerinden biri işin doğrusunu gösteren kimse için söylenir.",
 [*YUDRAB(), VERB("يَكْذِبُ", "kadhaba", "u", hid="هُوَ", ref=MAN, cl=HALCL), PREPT("فِي", "fi", hg("يَكْذِبُ", "lies", "«yekzibü»ye")), NOUN("الْأَمْرِ", "amr", "majr", by="فِي"),
  VERB("يَدُلُّ", "dalla", "u", g=["doubled-verbs"], doer_after=True, cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ مِنَ «الْأَمْرِ»", "; the clause is a ḥāl of «the matter», in the seat of nasb", "; cümle «el-emr»in hâli olarak mahallen mansûb")), NOUN("بَعْضُ", "bad", "fail", mudaf=True), NOUN("أَحْوَالِهِ", "hal-state", "mi", enc="هِ", ref=MAN),
  PREPT("عَلَى", "ala", hg("يَدُلُّ", "shows", "«yedüllü»ye")), NOUN("الصِّدْقِ", "sidq", "majr", by="عَلَى"), PRON_J("فِيهِ", "fi", "هِ", hg("الصِّدْقِ", "the truth", "«es-sıdk»a"), ref=AFF, p=".")]),
 SEN(2, "It began when a man bargained with another over a camel and asked how old it was.", "Aslı şudur: Bir adam başka biriyle bir deve için pazarlık etti ve yaşını sordu.",
 [*ASLUHU(), NOUN("رَجُلًا", "rajul", "isminna-anna"), VERB("سَاوَمَ", "sawama", "m", form="form-iii-verbs", hid="هُوَ", ref=BUY, cl=KH_ANNA), NOUN("رَجُلًا", "rajul", "maful"), NOUN("بِبَعِيرٍ", "bair", "majr", pre=("bi",), note=HG(hg("سَاوَمَ", "bargained", "«sâveme»ye")), p="،"),
  VERB("وَسَأَلَ", "saala", "m", g=["mahmuz-verbs"], hid="هُوَ", ref=BUY, pre=("wa",)), PREPT("عَنْ", "an", hg("سَأَلَ", "asked", "«seele»ye")), NOUN("سِنِّهِ", "sinn", "majr", by="عَنْ", enc="هِ", ref=CAM, p=".")]),
 SEN(3, "He told him that it was a young camel.", "Satıcı ona devenin genç olduğunu söyledi.",
 [VERB("فَأَخْبَرَهُ", "akhbara", "m", form="form-iv-verbs", hid="هُوَ", ref=SELL, enc="هُ", encref=BUY, pre=("fa",)), INNA_P("أَنَّهُ", "anna", enc="هُ", ref=CAM, cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ فِي مَحَلِّ جَرٍّ بِبَاءٍ مَحْذُوفَةٍ", "; the maṣdar it makes is in the seat of jarr after an omitted ba", "; masdar hazfedilmiş bâ ile mahallen mecrûr")), NOUN("بَكْرٌ", "bakr-camel", "khinna-anna", p=".")]),
 SEN(4, "The buyer opened its mouth to look at its teeth, and found it old and worn.", "Alıcı devenin ağzını açıp dişlerine baktı ve onu yaşlı buldu.",
 [VERB("فَفَرَّ", "farra-teeth", "m", g=["doubled-verbs"], hid="هُوَ", ref=BUY, pre=("fa",)), PRON_J("عَنْهُ", "an", "هُ", hg("فَرَّ", "looked into", "«ferra»ya"), ref=CAM), VERB("فَوَجَدَهُ", "wajada", "m", g=["mithal-verbs"], hid="هُوَ", ref=BUY, enc="هُ", encref=CAM, pre=("fa",)), NOUN("هَرِمًا", "harim-old", "maful2", p="،")]),
 SEN(5, "and he said: «His camel's tooth told me the truth; it was he who lied to me!»", "ve dedi ki: «Devesinin dişi bana doğruyu söyledi, bana yalan söyleyen ise kendisi!»",
 [QALA_HID(BUY, pre=("fa",)), VERB("صَدَقَنِي", "sadaqa-be-true", "m", doer_after=True, enc="نِي", encref=BUY, cl=MAQUL), NOUN("سِنُّ", "sinn", "fail", mudaf=True), NOUN("بَكْرِهِ", "bakr-camel", "mi", enc="هِ", ref=SELL),
  VERB("وَكَذَبَنِي", "kadhaba", "m", hid="هُوَ", ref=SELL, enc="نِي", encref=BUY, pre=("wa",)), PART("هُوَ", "huwa", "ضَمِيرٌ مُنْفَصِلٌ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ رَفْعٍ تَوْكِيدٌ لِلضَّمِيرِ الْمُسْتَتِرِ فِي «كَذَبَ».", "«he», a detached pronoun built on fatḥa, in the seat of raf': it stresses the hidden doer of «lied».", "«o», munfasıl zamir, fetha üzere mebnî, mahallen merfû: «kezebe»deki gizli fâili te'kîd eder.", ["tawkid", "al-mabni-wal-mudmar"], pos="pron", p="!")]),
]
NEW = {
 "bakr-camel": NN("بَكْر", "ب ك ر", "a young camel in its prime (as فَتًى among men)", "genç erkek deve (insanda فَتًى gibi)", level=3),
 "farra-teeth": NV("فَرَّ", "ف ر ر", "I", "فَرَّ عَنْهُ: to open a beast's mouth and look at its teeth, to learn its age", "فَرَّ عَنْهُ: yaşını anlamak için hayvanın ağzını açıp dişine bakmak", level=3),
 "harim-old": NN("هَرِم", "ه ر م", "very old, worn out with age", "çok yaşlı, kocamış", level=2),
}
V_NEW = {"farra-teeth": LIKE("adda-count", [("ع", "ف"), ("د", "ر")], masdar="فَرّ", ismFail="فَارّ", ismMaful="مَفْرُور", majhulMazi="فُرَّ", majhulMudari="يُفَرُّ", note="فَرَّ الدَّابَّةَ وَعَنْهَا يَفُرُّهَا: كَشَفَ عَنْ أَسْنَانِهَا لِيَنْظُرَ مَا سِنُّهَا.")}
GLOSS_HERE = {"mathal": ("a proverb", "darbımesel, atasözü"), "asl": ("origin, how a thing began", "asıl, bir şeyin başlangıcı"), "daraba": ("to strike; ضَرَبَ مَثَلًا: to cite a proverb, a likeness", "vurmak; ضَرَبَ مَثَلًا: darbımesel getirmek"), "sinn": ("a tooth; age (told by the teeth)", "diş; yaş (dişten anlaşılır)"), "sadaqa-be-true": ("to tell (someone) the truth", "(birine) doğruyu söylemek"), "kadhaba": ("to lie, to lie to", "yalan söylemek"), "bad": ("some, one of", "bazı, -den biri")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, TITLES[0],
    {"ar": "يُقَالُ لِمَنْ يَكْذِبُ وَحَالُهُ تَشْهَدُ بِالصِّدْقِ", "en": "Said when a man lies but something about him gives the truth away", "tr": "Yalan söyleyen kimseyi bir hâli ele verince söylenir"},
    "askari", ("الْجُزْءُ الْأَوَّلُ، الْمَثَلُ ١٠٧٦ (صَفْحَةُ الشَّامِلَةِ ٥٧٣)", "vol. 1, proverb 1076 (Shamela p. 573)", "1. cilt, 1076. mesel (Şâmile s. 573)"),
    ("مِنْ «يُضْرَبُ مَثَلًا لِلرَّجُلِ يَكْذِبُ» إِلَى «وَكَذَبَنِي هُوَ»", "its use and one whole tale, from «يضرب مثلا للرجل يكذب» to «وكذبني هو»", "kullanılışı ve tam bir hikâye: «يضرب مثلا للرجل يكذب»den «وكذبني هو»ye kadar"),
    left=("بَعْدَهُ شَرْحُ كَلِمَةِ «الْبَكْرِ» وَجَمْعِهَا", "a note on the word بكر and its plural follows and is not taken", "ardından «بكر» kelimesinin açıklaması ve cem'i gelir; alınmadı"),
    said=("when a man lies but something about him gives the truth away.", "yalan söyleyen kimseyi bir hâli ele verince."),
    hoca=[("«سن بكره» in raf' as the doer (the tooth told me); others read it سِنَّ بَكْرِهِ in nasb (he told me the truth about its age)", "«سن بكره» fâil olarak merfû okundu (dişi söyledi); سِنَّ بَكْرِهِ diye nasb edenler de vardır (yaşını doğru söyledi)")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
