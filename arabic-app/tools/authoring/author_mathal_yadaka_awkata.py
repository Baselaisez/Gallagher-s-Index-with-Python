"""Author content/samples/mathal-yadaka-awkata — «يَدَاكَ أَوْكَتَا وَفُوكَ نَفَخَ», the man on the leaking skin (v376-STO).

RECEIVED TEXT, VERBATIM: Abū ʿUbayd al-Qāsim ibn Sallām, Kitāb al-Amthāl (Shamela 135), p. 331 (Shamela p. 293), who tells it from al-Mufaḍḍal:
research/sources/mathal-yadaka-awkata-src.txt.
Run: python3 tools/authoring/author_mathal_yadaka_awkata.py
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from stories376_common import *

SLUG = "mathal-yadaka-awkata"
MF = ("الْمُفَضَّلِ", "al-Mufaḍḍal", "el-Mufaddal"); MAN = ("الرَّجُلِ", "the man", "adam"); SK = ("الزِّقِّ", "the skin", "tulum"); OTH = ("الرَّجُلِ الْمُسْتَغَاثِ", "the man he cried to", "imdat istediği adam")
TITLES = [{"ar": "يَدَاكَ أَوْكَتَا", "en": "Your Own Two Hands", "tr": "Kendi Ellerinle"}]
S1 = [
 SEN(1, "Al-Mufaḍḍal used to tell, about the origin of this, that a man was on one of the islands of the sea.", "el-Mufaddal bunun aslına dair şunu anlatırdı: Bir adam denizin adalarından birindeydi.",
 [KANA("وَكَانَ", "m", ism="after", pre=("wa-isti",)), NAME("الْمُفَضَّلُ", "mufaddal-dabbi", "ismk"), VERB("يُخْبِرُ", "akhbara", "u", form="form-iv-verbs", hid="هُوَ", ref=MF, cl=KH_KANA), PREPT("عَنْ", "an", hg("يُخْبِرُ", "tell", "«yuhbiru»ya")), NOUN("أَصْلِ", "asl", "majr", by="عَنْ", mudaf=True),
  HADHA("فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "in the seat of jarr, the second term", "mahallen mecrûr muzâfun ileyh", g=["idafa-definiteness"]),
  INNA_P("أَنَّ", "anna", cl=(" — وَالْمَصْدَرُ الْمُؤَوَّلُ مَفْعُولُ «يُخْبِرُ»", "; the maṣdar it makes is the object of «tell»", "; oluşan masdar «yuhbiru»nun mef'ûlüdür")), NOUN("رَجُلًا", "rajul", "isminna-anna"),
  KANA("كَانَ", "m", ism=("هُوَ", MAN), cl=KH_ANNA), PREPT("فِي", "fi", KHM("خَبَرِ كَانَ", "predicate of كَانَ", "kâne'nin haberine")), NOUN("بَعْضِ", "bad", "majr", by="فِي", mudaf=True), NOUN("جَزَائِرِ", "jazira", "mi", mudaf=True), NOUN("الْبَحْرِ", "bahr", "mi", p=".")]),
 SEN(2, "He wanted to cross on a skin; he had blown into it, but had not tied it well.", "Bir tulum üzerinde karşıya geçmek istedi; onu üflemiş, ama ağzını iyi bağlamamıştı.",
 [VERB("فَأَرَادَ", "arada", "m", g=["hollow-verbs"], form="form-iv-verbs", hid="هُوَ", ref=MAN, pre=("fa",)), AN_M(("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«أَرَادَ»", "the object of «wanted», in the seat of nasb", "«erâde»nin mef'ûlüdür, mahallen mansûb")), VERB("يَعْبُرَ", "abara", "us", hid="هُوَ", ref=MAN),
  PREPT("عَلَى", "ala", hg("يَعْبُرَ", "cross", "«ya'bura»ya")), NOUN("زِقٍّ", "ziqq", "majr", by="عَلَى", p="،"),
  PART("وَقَدْ", "qad", "حَرْفُ تَحْقِيقٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "قَدْ, the particle of assurance: he had already …", "«Kad» tahkîk harfi: … yapmıştı.", ["qad-harf"], pre=("wa-hal",)), VERB("نَفَخَ", "nafakha", "m", hid="هُوَ", ref=MAN, cl=HALCL), PRON_J("فِيهِ", "fi", "هِ", hg("نَفَخَ", "blown", "«nefeha»ya"), ref=SK),
  LAM_J(pre=("fa",)), VERB("يُحْسِنْ", "ahsana", "uj", form="form-iv-verbs", hid="هُوَ", ref=MAN), NOUN("إِحْكَامَهُ", "ihkam", "maful", enc="هُ", ref=SK, p=".")]),
 SEN(3, "Then, when he was in the middle of the sea, the air came out of it, and he was drowning.", "Nihayet denizin ortasına varınca tulumun havası çıktı ve boğulmaya başladı.",
 [PART("حَتَّى", "hatta", "حَرْفُ ابْتِدَاءٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ.", "حَتَّى «until, then», a particle that opens a clause and governs nothing.", "«Hattâ» ibtidâ harfi, amel etmez.", ["ila-hatta-fi-wal-ba-fil-kafiya"]), IDHA_SH(), VERB("تَوَسَّطَ", "tawassata", "m", form="form-v-verbs", hid="هُوَ", ref=MAN, cl=IDHA_SHART), NOUN("الْبَحْرَ", "bahr", "maful"),
  VERB("خَرَجَتْ", "kharaja", "mt", doer_after=True, cl=JAWAB_IDHA), PRON_J("مِنْهُ", "min", "هُ", hg("خَرَجَتْ", "came out", "«haracet»e"), ref=SK), NOUN("الرِّيحُ", "rih", "fail"), VERB("فَغَرِقَ", "ghariqa", "m", hid="هُوَ", ref=MAN, pre=("fa",), p=".")]),
 SEN(4, "When death came over him he cried to a man for help,", "Ölüm onu kaplayınca bir adamdan imdat istedi;",
 [LAMMA(), VERB("غَشِيَهُ", "ghashiya", "m", g=["naqis-verbs"], enc="هُ", encref=MAN, doer_after=True, cl=LAMMA_SHART), NOUN("الْمَوْتُ", "mawt", "fail"), VERB("اسْتَغَاثَ", "istaghatha", "m", g=["hollow-verbs"], form="form-x-verbs", hid="هُوَ", ref=MAN, cl=JAWAB_LAMMA), NOUN("رَجُلًا", "rajul", "maful", p="،")]),
 SEN(5, "and the man said to him: «Your two hands tied it, and your mouth blew.»", "adam da ona: «Ellerin bağladı, ağzın üfledi» dedi.",
 [QALA_AFTER(pre=("fa",)), PRON_J("لَهُ", "li", "هُ", hg("قَالَ", "said", "«kâle»ye"), ref=MAN), NOUN("الرَّجُلُ", "rajul", "fail", p=":"),
  NOUN("يَدَاكَ", "yad", "mubt", sign="du", enc="كَ", ref=MAN, note=("، وَحُذِفَتْ نُونُ الْمُثَنَّى لِلْإِضَافَةِ", "; the nūn of the dual falls in the iḍāfa", "; tesniye nûnu izâfetle düşmüştür")), VERB("أَوْكَتَا", "awka", "mAt", g=["naqis-verbs"], form="form-iv-verbs", cl=KH_MUB_CL),
  NOUN("وَفُوكَ", "fam", "mubt", sign="5", enc="كَ", ref=MAN, pre=("wa",)), VERB("نَفَخَ", "nafakha", "m", hid="هُوَ", ref=("الْفَمِ", "the mouth", "ağız"), cl=KH_MUB_CL, p=".")]),
 SEN(6, "He means: you did this to yourself.", "Demek istiyor ki: Bunu kendine sen yaptın.",
 [VERB("يَقُولُ", "qala", "u", g=["hollow-verbs"], hid="هُوَ", ref=OTH, cl=QALA_W, p=":"), HUWA("أَنْتَ", lex="anta", ref=MAN), VERB("فَعَلْتَ", "faala", "mta", cl=KH_MUB_CL), HADHA("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ", "in the seat of nasb as the object", "mahallen mansûb mef'ûlün bih", g=["maful-bihi"]),
  NOUN("بِنَفْسِكَ", "nafs", "majr", pre=("bi",), enc="كَ", ref=MAN, note=HG(hg("فَعَلْتَ", "did", "«fealte»ye")), p=".")]),
]
NEW = {
 "mufaddal-dabbi": NP("الْمُفَضَّل", "al-Mufaḍḍal — al-Ḍabbī (d. c. 168 AH), who collected the Arabs' proverbs and poems", "el-Mufaddal — ed-Dabbî (ö. y. 168), Arap mesel ve şiirlerinin derleyicisi", level=3),
 "ziqq": NN("زِقّ", "ز ق ق", "a skin, a leather bag (for water or wine; blown up, it floats)", "tulum (su ya da şarap için; şişirilince yüzer)", level=3),
 "ihkam": NN("إِحْكَام", "ح ك م", "making firm, tying well (maṣdar of أَحْكَمَ)", "sağlamlaştırma, sıkı bağlama («ahkeme»nin masdarı)", level=4),
 "awka": NV("أَوْكَى", "و ك ي", "IV", "to tie the mouth of a skin (with its string, الْوِكَاء)", "tulumun ağzını (ipiyle, vikâ' ile) bağlamak", level=5),
}
GLOSS_HERE = {"jazira": ("an island (pl. جَزَائِر)", "ada (ç. جَزَائِر)"), "rajul": ("a man", "adam"), "ahsana": ("to do (something) well", "(bir işi) iyi yapmak"), "tawassata": ("to reach the middle of", "ortasına varmak"), "rih": ("wind, air", "rüzgâr, hava"), "asl": ("origin", "asıl, köken"), "nafakha": ("to blow (into)", "üflemek"), "nafs": ("self (بِنَفْسِكَ: to yourself)", "kendi («bi-nefsike»: kendine)")}
V_NEW = {"awka": SG.derived_naqis(SG.B4 + " — لَفِيفٌ مَفْرُوقٌ", SG.W4, "ُ", "أَوْكَ", "وك", "i", "أَوْك", "إِيكَاء", "مُوكٍ (الْمُوكِي)", "مُوكًى", "أُوكِيَ", "يُوكَى", "أَوْكَى السِّقَاءَ: شَدَّ فَمَهُ بِالْوِكَاءِ.")}
CHAPS = [S1]
MANIFEST = manifest376(SLUG, 3, {"ar": "يَدَاكَ أَوْكَتَا وَفُوكَ نَفَخَ", "en": "Your Hands Tied, Your Mouth Blew", "tr": "Ellerin Bağladı, Ağzın Üfledi"},
    {"ar": "يُقَالُ لِمَنْ جَنَى عَلَى نَفْسِهِ", "en": "Said to a person who suffers by his own doing", "tr": "Başına gelen kendi yaptığından olan kimseye söylenir"},
    "abuubayd", ("ص ٣٣١ (صَفْحَةُ الشَّامِلَةِ ٢٩٣)", "p. 331 (Shamela p. 293)", "s. 331 (Şâmile s. 293)"),
    ("مِنْ «وَكَانَ الْمُفَضَّلُ يُخْبِرُ» إِلَى «فَعَلْتَ هَذَا بِنَفْسِكَ»", "one whole tale, from «وكان المفضل يخبر عن أصل هذا» to «أنت فعلت هذا بنفسك»", "«وكان المفضل يخبر عن أصل هذا»dan «أنت فعلت هذا بنفسك»e kadar tam bir hikâye"),
    said=("to a person who suffers by his own doing.", "başına gelen kendi yaptığından olan kimseye."),
    hoca=[("«فَغَرِقَ» then «غَشِيَهُ الْمَوْتُ اسْتَغَاثَ»: «غرق» taken as «he began to drown»", "«فَغَرِقَ», ardından «غَشِيَهُ الْمَوْتُ اسْتَغَاثَ»: «غرق» «boğulmaya başladı» diye çevrildi")])
if __name__ == "__main__":
    finish(SLUG, TITLES, CHAPS, NEW, MANIFEST, GLOSS_HERE, V_NEW=V_NEW)
