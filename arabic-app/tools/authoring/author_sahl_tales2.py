"""Author the second shelf of single tales — content/samples/sahl-*: twelve more RETELLINGS in our own simple words (v376-STO, round 379).

Level 1: the partridge's walk, Juḥā's shirt, the monkey and the lentils, the thief's shirt, who is the strongest, the ram and the dog.
Level 2: the hare and the elephant, the monkey and the turtle, the jar of honey, the mouse and the cat, the weasel, one day's work.
After Ibn al-Muqaffaʿ's Kalīla wa-Dimna (26537) and Ibn al-Jawzī's Akhbār al-Ḥamqā (11068); the page of every tale stands in its attribution, with what
we changed. The kit and the short hand are author_sahl_tales.py's. Run: python3 tools/authoring/author_sahl_tales2.py [slug …]
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from author_sahl_tales import *
from author_sahl_tales import _end
from stories376_common import NAQ, MA_Q, SIGN

FORM.update({"inkasara": "form-vii-verbs", "ishtara": "form-viii-verbs", "allama": "form-ii-verbs", "taharraka": "form-v-verbs", "ahabba": "form-iv-verbs"})
CLASS["naqis-verbs"] += " ishtara"; CLASS["hollow-verbs"] += " baa"; CLASS["doubled-verbs"] += " ahabba"
NAQ["u"] = ("فِعْلٌ مُضَارِعٌ نَاقِصٌ مَرْفُوعٌ وَعَلَامَةُ رَفْعِهِ الضَّمَّةُ", "An incomplete present verb «will be», in raf' by the ḍamma", "Nâkıs muzâri, damme ile merfû")
from stories376_common import ROLE
ROLE.setdefault("khsara", ("خَبَرُ صَارَ", "The predicate of صَارَ", "Sâre'nin haberi", ["kana-wa-akhawatuha"], "nasb"))
E = {}
HKK = ("بِمَحْذُوفٍ خَبَرِ كَانَ مُقَدَّمٍ", "an omitted predicate of كَانَ placed first", "öne alınmış mahzûf kâne haberine")
HKA = ("بِمَحْذُوفٍ خَبَرِ كَانَ", "an omitted predicate of كَانَ", "mahzûf kâne haberine")
IK = lambda full, lex, **kw: n_(full, lex, "ismk", **kw)
KK = lambda full, lex, **kw: n_(full, lex, "khk", **kw)
def THANI(full="الثَّانِي", pre=(), role="fail"):
    return fix_(n_(full, "thani", role, "raf", sign="manq", pre=pre), ("الْيَاءِ الْمَحْذُوفَةِ لِلثِّقَلِ", "الْيَاءِ لِلثِّقَلِ"), ("the dropped ya", "the ya"), ("düşen yâ", "yâ"))
def NAKIRA(full, lex):
    """a called common noun, meant by the caller (built on the ḍamma)"""
    return fix_(CALL(full, lex, pos="noun"), ("مُنَادًى مُفْرَدٌ عَلَمٌ مَبْنِيٌّ", "مُنَادًى نَكِرَةٌ مَقْصُودَةٌ مَبْنِيٌّ"), ("a single proper name", "a common noun that is meant"), ("müfred alem", "nekre-i maksûde"))
QM = (MAQUL_N[0], MAQUL_N[1], MAQUL_N[2])
MAH = lambda: MA_Q(seat=("مُبْتَدَأٌ" + QM[0], "the mubtadaʾ" + QM[1], "mübtedâ" + QM[2]))
def NAAM(p="!"):
    return PART("نَعَمْ", "naam", "حَرْفُ جَوَابٍ مَبْنِيٌّ عَلَى السُّكُونِ.", "نَعَمْ, the answering particle «yes».", "«Neam» cevap harfi «evet».", ["al-istifham"], p=p)
def HAL_Q():
    return PART("هَلْ", "hal-istifham", "حَرْفُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى السُّكُونِ لَا عَمَلَ لَهُ" + QM[0] + ".", "The question particle; it governs nothing" + QM[1] + ".", "Soru harfi, amel etmez" + QM[2] + ".", ["al-istifham"])
def YA_FRIEND():
    """صَدِيقِي, called and annexed (as أَخِي is in the kit)"""
    return tok("صَدِيقِي", "sadiq-friend", "noun", ["vocative-munada", "ya-al-mutakallim", "idafa-definiteness"], AKHI()["irab"]["ar"], AKHI()["irab"]["en"].replace("my brother", "my friend"), AKHI()["irab"]["tr"].replace("kardeşim", "dostum"), punct="،",
               segments=[seg("صَدِيق", "sadiq-friend", "noun"), seg("ي", "pron-1s", "pron")])
def fix_LAFZ():
    """مِنَ اللَّهِ: the phrase is the predicate"""
    return [PREPT("مِنَ", "min", HK), fix_(n_("اللَّهِ.", "allah", "majr", pos="propn", by="مِنْ"), ("اسْمٌ", "لَفْظُ الْجَلَالَةِ اسْمٌ"), ("A noun", "The Name of Majesty, a noun"))]
EVERY = (" — نَائِبٌ عَنِ الظَّرْفِ لِإِضَافَتِهِ إِلَيْهِ", " — it stands for the adverb because it is annexed to it", " — zarfa muzâf olduğu için onun yerini tutar")
MAN2 = ("الرَّجُلِ", "the man", "adam")

# ---- Level 1 -------------------------------------------------------------------------------------------------------------
CROW = ("الْغُرَابِ", "the raven", "karga"); HAJ = ("الْحَجَلَةِ", "the partridge", "keklik")
E["sahl-al-hajala"] = dict(level=1, book=KD, where=W("٣٠٠", "300", "300", "292"),
 title={"ar": "الْغُرَابُ وَالْحَجَلَةُ", "en": "The Raven and the Partridge", "tr": "Karga ile Keklik"},
 sub={"en": "He wanted another's walk, and lost his own", "tr": "Başkasının yürüyüşünü istedi, kendininkini unuttu"},
 changed=("the book tells this in three sentences, as a likeness for a guest who leaves his own tongue for a language that does not suit him; we give the raven his thoughts as speech, and leave out the guest and the book's lesson. The book says he became «the ugliest of birds in walk»; we say only that his walk is ugly today.",
          "kitap bunu, kendi dilini bırakıp kendisine uymayan bir dile özenen misafire misal olarak üç cümlede anlatır; karganın düşüncelerini söz olarak verdik, misafiri ve kitabın dersini çıkardık. Kitapta karga «kuşların en çirkin yürüyüşlüsü» olur; biz yalnızca bugün yürüyüşünün çirkin olduğunu söyledik."),
 new={"hajala": NN("حَجَلَة", "ح ج ل", "a partridge", "keklik", level=1, plural="حَجَل")},
 S=[
 ("A raven saw a partridge.", "Bir karga bir keklik gördü.", [V("رَأَى", "raa"), F("غُرَابٌ", "ghurab"), O("حَجَلَةً.", "hajala")]),
 ("The raven said to himself: The partridge's walk is beautiful!", "Karga içinden dedi ki: Kekliğin yürüyüşü güzel!", [Q(), F("الْغُرَابُ", "ghurab"), NAFSIHI(CROW), M("مَشْيُ", "mashy", mudaf=True, note=MAQ()), I("الْحَجَلَةِ", "hajala"), K("جَمِيلٌ!", "jamil")]),
 ("I want the partridge's walk!", "Kekliğin yürüyüşünü istiyorum!", [P("أَنَا", "ana", CROW), V("أُرِيدُ", "arada", CROW, k="u", hid="أَنَا", cl=KH_MUB_CL), O("مَشْيَ", "mashy", mudaf=True), I("الْحَجَلَةِ!", "hajala")]),
 ("The raven walked like the partridge, day after day.", "Karga günlerce keklik gibi yürüdü.", [V("مَشَى", "masha"), F("الْغُرَابُ", "ghurab"), JF("ka", "الْحَجَلَةِ", "hajala", H("مَشَى", "walked")), Z("يَوْمًا", "yawm", H("مَشَى", "walked"), mudaf=False), T("يَوْمًا.", "yawm", "nasb", ("يَوْمًا", "a day", "gün"))]),
 ("But he did not learn her walk.", "Ama onun yürüyüşünü öğrenemedi.", [MN(pre="wa"), V("عَرَفَ", "arafa", CROW), O("مَشْيَهَا.", "mashy", enc="هَا", ref=HAJ)]),
 ("He said: I want my own walk!", "Dedi ki: Ben kendi yürüyüşümü istiyorum!", [Q(CROW), V("أُرِيدُ", "arada", CROW, k="u", hid="أَنَا", cl=MAQUL), O("مَشْيِي!", "mashy", enc="ي", ref=CROW, sign="ya")]),
 ("And the raven had forgotten his walk!", "Karga da kendi yürüyüşünü unutmuştu!", [V("نَسِيَ", "nasiya", pre="wa", k="m"), F("الْغُرَابُ", "ghurab"), O("مَشْيَهُ!", "mashy", enc="هُ", ref=CROW)]),
 ("He did not walk like the partridge, and he did not walk like the raven.", "Ne keklik gibi yürüdü ne de karga gibi.", [MN(pre="fa"), V("مَشَى", "masha", CROW), JF("ka", "الْحَجَلَةِ،", "hajala", H("مَشَى", "walked")), MN(pre="wa"), V("مَشَى", "masha", CROW), JF("ka", "الْغُرَابِ.", "ghurab", H("مَشَى", "walked"))]),
 ("The raven's walk today is ugly.", "Karganın yürüyüşü bugün çirkindir.", [M("مَشْيُ", "mashy", mudaf=True), I("الْغُرَابِ", "ghurab"), Z("الْيَوْمَ", "yawm", ("بِـ«قَبِيحٌ»", "«ugly»", "«قَبِيحٌ» kelimesine"), mudaf=False), K("قَبِيحٌ.", "qabih")]),
 ])

E["sahl-qamis-juha"] = dict(level=1, book=HQ, where=W("٤٧", "47", "47", "35"),
 title={"ar": "قَمِيصُ جُحَا", "en": "Juḥā's Shirt", "tr": "Cuha'nın Gömleği"},
 sub={"en": "The shirt fell — and he was not in it!", "tr": "Gömlek düştü; iyi ki içinde değildi!"},
 changed=("in the book this is one exchange: a man asks about a cry from Juḥā's house, and Juḥā answers that his shirt fell from above, and that had he been in it he would have fallen with it. We say the cry was Juḥā's own, give the talk more turns, and turn the «if» into plain sentences.",
          "kitapta bu tek bir konuşmadır: bir adam Cuha'nın evinden gelen feryadı sorar; Cuha gömleğinin yukarıdan düştüğünü, içinde olsaydı onunla birlikte düşeceğini söyler. Biz bağıranın Cuha olduğunu söyledik, konuşmayı uzattık ve «eğer» cümlesini sade cümlelere çevirdik."),
 here={"fawqa": ("above, on top of (مِنْ فَوْقِ الْبَيْتِ: from the top of the house)", "üst, üstünde (مِنْ فَوْقِ الْبَيْتِ: evin üstünden)")},
 S=[
 ("Juḥā shouted in his house.", "Cuha evinde bağırdı.", [V("صَاحَ", "saha-shout"), JUH(), J("فِي", "بَيْتِهِ.", "bayt", H("صَاحَ", "shouted"), enc="هِ", ref=JU)]),
 ("A man heard the voice and came.", "Bir adam sesi duydu ve geldi.", [V("سَمِعَ", "samia"), F("رَجُلٌ", "rajul"), O("الصَّوْتَ", "sawt"), V("جَاءَ.", "jaa", MAN, pre="wa")]),
 ("The man said: Why are you shouting?", "Adam dedi ki: Niçin bağırıyorsun?", [Q(), F("الرَّجُلُ:", "rajul"), LIMADHA(), V("تَصِيحُ؟", "saha-shout", JU, k="u", hid="أَنْتَ", cl=MAQUL)]),
 ("Juḥā said: My shirt fell from the top of the house!", "Cuha dedi ki: Gömleğim evin üstünden düştü!", [Q(), JUH("جُحَا:"), V("سَقَطَ", "saqata", cl=MAQUL), F("قَمِيصِي", "qamis", enc="ي", ref=JU, sign="ya"), J("مِنْ", "فَوْقِ", "fawqa", H("سَقَطَ", "fell"), mudaf=True), I("الْبَيْتِ!", "bayt")]),
 ("The man laughed and said: This is a shirt!", "Adam güldü ve dedi ki: Bu bir gömlek!", [V("ضَحِكَ", "dahika"), F("الرَّجُلُ", "rajul"), Q(MAN, pre="wa"), D("mubt", note=MAQ()), K("قَمِيصٌ!", "qamis")]),
 ("Juḥā said: I am in the shirt every day!", "Cuha dedi ki: Ben her gün gömleğin içindeyim!", [Q(), JUH("جُحَا:"), P("أَنَا", "ana", JU, note=MAQ()), J("فِي", "الْقَمِيصِ", "qamis", HK), n_("كُلَّ", "kull", "zarf", mudaf=True, note=EVERY), I("يَوْمٍ!", "yawm")]),
 ("The man said: And where were you today?", "Adam dedi ki: Peki bugün neredeydin?", [Q(), F("الرَّجُلُ:", "rajul"), ISTINAF(ISTIF("أَيْنَ", "ayna", "الْوَاوُ عَاطِفَةٌ، وَأَيْنَ اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ ظَرْفُ مَكَانٍ، مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرِ كَانَ مُقَدَّمٍ" + QM[0], "The waw conjoins; «Where?» — a question noun, built on fatḥa, an adverb of place; it hangs on an omitted predicate of كَانَ placed first" + QM[1], "«ve» + «Nerede?» — soru ismi, fetha üzere mebnî, mekân zarfı; öne alınmış mahzûf kâne haberine müteallik" + QM[2], g=["maful-fih"], pre="wa")), KANA_ENC("كُنْتَ", "", JU), Z("الْيَوْمَ؟", "yawm", H("كَانَ", "were"), mudaf=False)]),
 ("Juḥā said: I was in the house, and I was not in the shirt!", "Cuha dedi ki: Evdeydim, gömleğin içinde değildim!", [Q(), JUH("جُحَا:"), KANA("كُنْتُ", "mtu", cl=MAQUL), J("فِي", "الْبَيْتِ،", "bayt", HKA), MN(pre="wa"), KANA("كُنْتُ", "mtu"), J("فِي", "الْقَمِيصِ!", "qamis", HKA)]),
 ("The shirt fell, and I did not fall with it!", "Gömlek düştü, ben onunla düşmedim!", [V("سَقَطَ", "saqata"), F("الْقَمِيصُ،", "qamis"), MN(pre="wa"), V("سَقَطْتُ", "saqata", "-", k="mtu"), Z("مَعَهُ!", "maa", H("سَقَطَ", "fell"), mudaf=False, enc="هُ", ref=("الْقَمِيصِ", "the shirt", "gömlek"))]),
 ])

APE = ("الْقِرْدِ", "the monkey", "maymun"); GRAIN = ("الْحَبَّةِ", "the grain", "tane")
E["sahl-al-qird-wa-al-adas"] = dict(level=1, book=KD, where=W("٢٨٩", "289", "289", "281"),
 title={"ar": "الْقِرْدُ وَالْعَدَسُ", "en": "The Monkey and the Lentils", "tr": "Maymun ile Mercimek"},
 sub={"en": "For one grain he lost them all", "tr": "Bir tane için hepsini kaybetti"},
 changed=("the book tells this in four sentences, inside a long talk between a king and his wise man (left out here); there the monkey does not speak. We give him one line, and let him open his hand on the ground.",
          "kitap bunu bir hükümdarla bilgesinin uzun konuşması içinde (burada çıkarıldı) dört cümlede anlatır; orada maymun konuşmaz. Ona bir söz verdik ve elini yerde açtırdık."),
 new={"adas": NN("عَدَس", "ع د س", "lentils (a collective noun)", "mercimek (cins ismi)", level=1)},
 S=[
 ("A man walked in the mountain, and on his head were lentils.", "Bir adam dağda yürüyordu; başının üstünde mercimek vardı.", [V("مَشَى", "masha"), F("رَجُلٌ", "rajul"), J("فِي", "الْجَبَلِ،", "jabal", H("مَشَى", "walked")), J("عَلَى", "رَأْسِهِ", "ras", HKM, pre="wa", enc="هِ", ref=MAN), ML("عَدَسٌ.", "adas")]),
 ("He put the lentils on the ground and sat down.", "Mercimeği yere koydu ve oturdu.", [V("وَضَعَ", "wadaa", MAN), O("الْعَدَسَ", "adas"), J("عَلَى", "الْأَرْضِ", "ard", H("وَضَعَ", "put")), V("جَلَسَ.", "jalasa", MAN, pre="wa")]),
 ("In the tree was a monkey.", "Ağaçta bir maymun vardı.", [J("فِي", "الشَّجَرَةِ", "shajara", HKM, pre="wa"), ML("قِرْدٌ.", "qird")]),
 ("The monkey came down and took some of the lentils.", "Maymun indi ve mercimekten aldı.", [V("نَزَلَ", "nazala"), F("الْقِرْدُ", "qird"), V("أَخَذَ", "akhadha", APE, pre="wa"), J("مِنَ", "الْعَدَسِ.", "adas", H("أَخَذَ", "took"))]),
 ("He climbed the tree, and the lentils were in his hand.", "Ağaca çıktı; mercimek elindeydi.", [V("صَعِدَ", "saada-climb", APE), J("إِلَى", "الشَّجَرَةِ،", "shajara", H("صَعِدَ", "climbed")), HALIYA(M("الْعَدَسُ", "adas", pre="wa")), J("فِي", "يَدِهِ.", "yad", HK, enc="هِ", ref=APE)]),
 ("One grain fell from his hand!", "Elinden bir tane düştü!", [V("سَقَطَتْ", "saqata"), F("حَبَّةٌ", "habba"), J("مِنْ", "يَدِهِ!", "yad", H("سَقَطَ", "fell"), enc="هِ", ref=APE)]),
 ("The monkey said: Where is the grain? I want the grain!", "Maymun dedi ki: Tane nerede? Taneyi istiyorum!", [Q(), F("الْقِرْدُ:", "qird"), AYNA(cl=MAQUL_N), ML("الْحَبَّةُ؟", "habba"), V("أُرِيدُ", "arada", APE, k="u", hid="أَنَا"), O("الْحَبَّةَ!", "habba")]),
 ("He came down and opened his hand, and all the lentils fell!", "İndi, elini açtı; mercimeğin hepsi düştü!", [V("نَزَلَ", "nazala", APE), V("فَتَحَ", "fataha", APE, pre="wa"), O("يَدَهُ،", "yad", enc="هُ", ref=APE), V("سَقَطَ", "saqata", pre="fa"), F("كُلُّ", "kull", mudaf=True), I("الْعَدَسِ!", "adas")]),
 ("He did not find the grain, and there was nothing in his hand.", "Taneyi bulamadı; elinde de bir şey kalmadı.", [MN(), V("وَجَدَ", "wajada", APE), O("الْحَبَّةَ،", "habba"), MN(pre="wa"), J("فِي", "يَدِهِ", "yad", HKM, enc="هِ", ref=APE), ML("شَيْءٌ.", "shay")]),
 ])

THIEF = ("السَّارِقِ", "the thief", "hırsız")
E["sahl-qamis-al-sariq"] = dict(level=1, book=KD, where=W("٦٤–٦٥", "64–65", "64–65", "56–57"),
 title={"ar": "قَمِيصُ السَّارِقِ", "en": "The Thief's Shirt", "tr": "Hırsızın Gömleği"},
 sub={"en": "He came to take, and he left something", "tr": "Almaya geldi, bir şey bıraktı"},
 changed=("in the book this comes from the book's own preface; there the man has asked his friends for help, lies and watches the thief, and speaks to himself. We leave that out, with the book's warning that one must not wait for luck like this but work for one's living.",
          "kitapta bu, kitabın kendi önsözündendir; orada adam dostlarından yardım istemiştir, yatıp hırsızı seyreder ve kendi kendine konuşur. Bunları ve kitabın «böyle bir talihe güvenilmez, geçim için çalışılır» uyarısını çıkardık."),
 new={"hinta": NN("حِنْطَة", "ح ن ط", "wheat", "buğday", level=1)},
 S=[
 ("A poor man had a jar, and in the jar was wheat.", "Fakir bir adamın bir küpü vardı; küpte buğday vardı.", [Z("عِنْدَ", "inda", HKM), I("رَجُلٍ", "rajul"), A("فَقِيرٍ", "faqir", "jarr", ("رَجُلٍ", "a man", "adam")), ML("جَرَّةٌ،", "jarra-jar"), J("فِي", "الْجَرَّةِ", "jarra-jar", HKM, pre="wa"), ML("حِنْطَةٌ.", "hinta")]),
 ("And the man had no shirt!", "Adamın gömleği ise yoktu!", [MN(pre="wa"), Z("عِنْدَ", "inda", HKM), I("الرَّجُلِ", "rajul"), ML("قَمِيصٌ!", "qamis")]),
 ("A thief went into the house in the night.", "Gece eve bir hırsız girdi.", [V("دَخَلَ", "dakhala"), F("سَارِقٌ", "sariq"), J("إِلَى", "الْبَيْتِ", "bayt", H("دَخَلَ", "went in")), J("فِي", "اللَّيْلِ.", "layl", H("دَخَلَ", "went in"))]),
 ("The thief found the wheat and was glad.", "Hırsız buğdayı buldu ve sevindi.", [V("وَجَدَ", "wajada"), F("السَّارِقُ", "sariq"), O("الْحِنْطَةَ", "hinta"), V("فَرِحَ.", "fariha", THIEF, pre="wa")]),
 ("He put his shirt on the ground, and put the wheat on it.", "Gömleğini yere serdi, buğdayı üstüne koydu.", [V("وَضَعَ", "wadaa", THIEF), O("قَمِيصَهُ", "qamis", enc="هُ", ref=THIEF), J("عَلَى", "الْأَرْضِ،", "ard", H("وَضَعَ", "put")), V("وَضَعَ", "wadaa", THIEF, pre="wa"), O("الْحِنْطَةَ", "hinta"), JP("عَلَيْهِ.", "هِ", H("وَضَعَ", "put"), ("الْقَمِيصِ", "the shirt", "gömlek"))]),
 ("The man saw the thief and shouted!", "Adam hırsızı gördü ve bağırdı!", [V("رَأَى", "raa"), F("الرَّجُلُ", "rajul"), O("السَّارِقَ", "sariq"), V("صَاحَ!", "saha-shout", MAN, pre="wa")]),
 ("The man took his stick, and the thief fled.", "Adam sopasını aldı, hırsız kaçtı.", [V("أَخَذَ", "akhadha"), F("الرَّجُلُ", "rajul"), O("عَصَاهُ،", "asa-staff", enc="هُ", ref=MAN, sign="maq"), V("هَرَبَ", "haraba-flee", pre="fa"), F("السَّارِقُ.", "sariq")]),
 ("He fled and left his shirt!", "Kaçtı ve gömleğini bıraktı!", [V("هَرَبَ", "haraba-flee", THIEF), V("تَرَكَ", "taraka", THIEF, pre="wa"), O("قَمِيصَهُ!", "qamis", enc="هُ", ref=THIEF)]),
 ("And in the morning there was a shirt on the man!", "Sabahleyin adamın üzerinde bir gömlek vardı!", [J("فِي", "الصَّبَاحِ", "sabah", H("كَانَ", "was"), pre="wa"), KANA("كَانَ", ism="after"), J("عَلَى", "الرَّجُلِ", "rajul", HKK), IK("قَمِيصٌ!", "qamis")]),
 ])

SUN_ = ("الشَّمْسِ", "the sun", "güneş"); CLOUD = ("السَّحَابِ", "the cloud", "bulut"); WIND = ("الرِّيحِ", "the wind", "rüzgâr"); MOUNT = ("الْجَبَلِ", "the mountain", "dağ"); MOUSE = ("الْفَأْرِ", "the mouse", "fare")
def AQWA(ref, p="،"):
    """أَقْوَى مِنِّي"""
    return [fix_(K("أَقْوَى", "aqwa", sign="maq", g=["ism-tafdil", "ism-maqsur-manqus"]), ("لِلتَّعَذُّرِ", "لِلتَّعَذُّرِ — اسْمُ تَفْضِيلٍ")), JP("مِنِّي" + p, "ي", ("بِـ«أَقْوَى»", "«stronger»", "«أَقْوَى» kelimesine"), ref)]
def SAYS(lex, name, ref, to, fem):
    return [Q(), F("الرَّجُلُ", "rajul"), JF("li", to, lex, H("قَالَ", "said")), P("أَنْتِ" if fem else "أَنْتَ", "anta", ref, note=MAQ()), K("قَوِيَّةٌ!" if fem else "قَوِيٌّ!", "qawi")]
def ANTI(ts):
    for t in ts:
        if t["surface"]["full"] == "أَنْتِ": fix_(t, ("مَبْنِيٌّ عَلَى السُّكُونِ", "مَبْنِيٌّ عَلَى الْكَسْرِ"))
    return ts
E["sahl-al-aqwa"] = dict(level=1, book=KD, where=W("٢٢٢–٢٢٣", "222–223", "222–223", "214–215"),
 title={"ar": "مَنِ الْقَوِيُّ؟", "en": "Who Is Strong?", "tr": "Kim Güçlü?"},
 sub={"en": "The sun, the cloud, the wind, the mountain — and then?", "tr": "Güneş, bulut, rüzgâr, dağ… Ya sonra?"},
 changed=("in the book a hermit asks these four, one after the other, for the strongest husband for a girl who was once a mouse; the girl, the marriage and the wonder at its end are left out, and our man only asks who is strong. What each one says of the next is the book's, in our words; the last two sentences are ours.",
          "kitapta bir zâhid, aslı fare olan bir kız için en güçlü kocayı bu dördünden sırayla sorar; kızı, evliliği ve sondaki olağanüstü hâli çıkardık, bizim adamımız yalnızca kimin güçlü olduğunu sorar. Her birinin sonraki hakkında dediği kitabındır, sözler bizimdir; son iki cümle bizimdir."),
 S=[
 ("The man said to the sun: You are strong!", "Adam güneşe dedi ki: Sen güçlüsün!", ANTI(SAYS("shams", "", SUN_, "الشَّمْسِ:", True))),
 ("The sun said: The cloud is stronger than I, and it covers me.", "Güneş dedi ki: Bulut benden güçlüdür, beni örter.", [Q(fem=2), F("الشَّمْسُ:", "shams"), M("السَّحَابُ", "sahab", note=MAQ()), AQWA(SUN_), P("هُوَ", "huwa", CLOUD, pre="wa"), V("يَسْتُرُنِي.", "satara", CLOUD, k="u", enc="نِي", encref=SUN_, cl=KH_MUB_CL)]),
 ("The man said to the cloud: You are strong!", "Adam buluta dedi ki: Sen güçlüsün!", SAYS("sahab", "", CLOUD, "السَّحَابِ:", False)),
 ("The cloud said: The wind is stronger than I, and it carries me.", "Bulut dedi ki: Rüzgâr benden güçlüdür, beni taşır.", [Q(), F("السَّحَابُ:", "sahab"), M("الرِّيحُ", "rih", note=MAQ()), AQWA(CLOUD), P("هِيَ", "hiya", WIND, pre="wa"), V("تَحْمِلُنِي.", "hamala", WIND, k="u", hid="هِيَ", enc="نِي", encref=CLOUD, cl=KH_MUB_CL)]),
 ("The man said to the wind: You are strong!", "Adam rüzgâra dedi ki: Sen güçlüsün!", ANTI(SAYS("rih", "", WIND, "الرِّيحِ:", True))),
 ("The wind said: The mountain is stronger than I, and it does not move.", "Rüzgâr dedi ki: Dağ benden güçlüdür, yerinden kımıldamaz.", [Q(fem=2), F("الرِّيحُ:", "rih"), M("الْجَبَلُ", "jabal", note=MAQ()), AQWA(WIND), P("هُوَ", "huwa", MOUNT, pre="wa"), LA_NAFIYA(), V("يَتَحَرَّكُ.", "taharraka", MOUNT, k="u", cl=KH_MUB_CL)]),
 ("The man said to the mountain: You are strong!", "Adam dağa dedi ki: Sen güçlüsün!", SAYS("jabal", "", MOUNT, "الْجَبَلِ:", False)),
 ("The mountain said: The mouse is stronger than I, and it digs in my belly!", "Dağ dedi ki: Fare benden güçlüdür, karnımı kazar!", [Q(), F("الْجَبَلُ:", "jabal"), M("الْفَأْرُ", "far-mouse", note=MAQ()), AQWA(MOUNT), P("هُوَ", "huwa", MOUSE, pre="wa"), V("يَحْفِرُ", "hafara", MOUSE, k="u", cl=KH_MUB_CL), J("فِي", "بَطْنِي!", "batn", H("يَحْفِرُ", "digs"), enc="ي", ref=MOUNT, sign="ya")]),
 ("The man looked at the mouse. The mouse is small, and it is strong!", "Adam fareye baktı. Fare küçüktür ama güçlüdür!", [V("نَظَرَ", "nazara"), F("الرَّجُلُ", "rajul"), J("إِلَى", "الْفَأْرِ.", "far-mouse", H("نَظَرَ", "looked")), M("الْفَأْرُ", "far-mouse"), K("صَغِيرٌ،", "saghir"), P("هُوَ", "huwa", MOUSE, pre="wa"), K("قَوِيٌّ!", "qawi")]),
 ])

GANG = ("الْقَوْمِ", "the men", "adamlar"); RAM = ("الْكَبْشِ", "the ram", "koç")
E["sahl-al-kabsh-wa-al-kalb"] = dict(level=1, book=KD, where=W("٢١٥", "215", "215", "207"),
 title={"ar": "الْكَبْشُ وَالْكَلْبُ", "en": "The Ram and the Dog", "tr": "Koç ile Köpek"},
 sub={"en": "If three men say it, is it true?", "tr": "Üç kişi söylerse doğru mudur?"},
 changed=("in the book the man is a hermit who bought the animal for an offering, and at last he thinks the seller bewitched his eye; we make him a man on his way home, name the animal a ram, and count the speakers as three.",
          "kitapta adam, hayvanı kurban için alan bir zâhiddir ve sonunda satıcının gözünü büyülediğini sanır; biz onu evine giden bir adam yaptık, hayvana koç dedik ve konuşanları üç kişi saydık."),
 here={"sahib": ("the owner (صَاحِبُ الْكَبْشِ: the ram's owner); a companion", "sahip (صَاحِبُ الْكَبْشِ: koçun sahibi); arkadaş")},
 S=[
 ("A man bought a ram and walked to his house.", "Bir adam bir koç satın aldı ve evine doğru yürüdü.", [V("اشْتَرَى", "ishtara", k="ma"), F("رَجُلٌ", "rajul"), O("كَبْشًا", "kabsh"), V("مَشَى", "masha", MAN, pre="wa"), J("إِلَى", "بَيْتِهِ.", "bayt", H("مَشَى", "walked"), enc="هِ", ref=MAN)]),
 ("Some men saw the ram and said: We want this ram!", "Birkaç adam koçu gördü ve dedi ki: Biz bu koçu istiyoruz!", [V("رَأَى", "raa"), F("قَوْمٌ", "qawm"), O("الْكَبْشَ", "kabsh"), QALU(GANG, pre=("wa",)), V("نُرِيدُ", "arada", GANG, k="u", hid="نَحْنُ", cl=MAQUL), D("maful"), B("الْكَبْشَ!", "kabsh", "nasb", ("هَذَا", "this", "bu"))]),
 ("A man of them came and said: What is this dog?", "Onlardan bir adam geldi ve dedi ki: Bu köpek de ne?", [V("جَاءَ", "jaa"), F("رَجُلٌ", "rajul"), JP("مِنْهُمْ", "هُمْ", HA("رَجُلٌ"), GANG), Q(("الرَّجُلِ", "the man", "adam"), pre="wa"), MAH(), D("khabar"), B("الْكَلْبُ؟", "kalb", "raf", ("هَذَا", "this", "bu"))]),
 ("The ram's owner said: This is a ram!", "Koçun sahibi dedi ki: Bu bir koç!", [Q(), F("صَاحِبُ", "sahib", mudaf=True), I("الْكَبْشِ:", "kabsh"), D("mubt", note=MAQ()), K("كَبْشٌ!", "kabsh")]),
 ("Then the second came and said: Your dog is big!", "Sonra ikincisi geldi ve dedi ki: Köpeğin büyükmüş!", [THUMMA(), V("جَاءَ", "jaa"), THANI(), Q(("الثَّانِي", "the second", "ikinci adam"), pre="wa"), M("كَلْبُكَ", "kalb", enc="كَ", ref=MAN, note=MAQ()), K("كَبِيرٌ!", "kabir")]),
 ("Then the third came and said: Why do you walk with this dog?", "Sonra üçüncüsü geldi ve dedi ki: Niçin bu köpekle yürüyorsun?", [THUMMA(), V("جَاءَ", "jaa"), F("الثَّالِثُ", "thalith"), Q(("الثَّالِثِ", "the third", "üçüncü adam"), pre="wa"), LIMADHA(), V("تَمْشِي", "masha", MAN, k="uy", hid="أَنْتَ", cl=MAQUL), Z("مَعَ", "maa", H("تَمْشِي", "walk")), I("الْكَلْبِ؟", "kalb")]),
 ("The man said to himself: This is a dog, and I did not know!", "Adam içinden dedi ki: Bu bir köpekmiş, bilmiyordum!", [Q(), F("الرَّجُلُ", "rajul"), NAFSIHI(MAN), D("mubt", note=MAQ()), K("كَلْبٌ،", "kalb"), MN(pre="wa"), V("عَرَفْتُ!", "arafa", "-", k="mtu")]),
 ("He left the ram and went away.", "Koçu bıraktı ve gitti.", [V("تَرَكَ", "taraka", MAN), O("الْكَبْشَ", "kabsh"), V("ذَهَبَ.", "dhahaba", MAN, pre="wa")]),
 ("So the men took the ram, and laughed!", "Böylece adamlar koçu aldı ve güldüler!", [V("أَخَذَ", "akhadha", pre="fa"), F("الْقَوْمُ", "qawm"), O("الْكَبْشَ", "kabsh"), V("ضَحِكُوا!", "dahika", "-", pre="wa")]),
 ])

# ---- Level 2 -------------------------------------------------------------------------------------------------------------
HARES = ("الْأَرَانِبِ", "the hares", "tavşanlar"); HARE2 = ("الْأَرْنَبِ", "the hare", "tavşan"); ELE = ("الْفِيلِ", "the elephant", "fil"); MOON = ("الْقَمَرِ", "the moon", "ay"); SPR = ("الْعَيْنِ", "the spring", "pınar")
E["sahl-al-arnab-wa-al-fil"] = dict(level=2, book=KD, where=W("٢٠٧–٢٠٩", "207–209", "207–209", "199–201"),
 title={"ar": "الْأَرْنَبُ وَالْفِيلُ", "en": "The Hare and the Elephant", "tr": "Tavşan ile Fil"},
 sub={"en": "«I am the moon's messenger!»", "tr": "«Ben ayın elçisiyim!»"},
 changed=("in the book a whole herd comes with its king and tramples the hares in their holes, the hare Fayrūz is sent by the king of the hares and speaks at length, and at the end the elephant bows to the moon; we have one elephant, a short talk, and leave out the trampling and the bowing.",
          "kitapta bir sürü, hükümdarıyla gelir ve tavşanları yuvalarında ezer; Feyrûz adlı tavşanı tavşanların hükümdarı gönderir, o da uzun konuşur; sonunda fil aya secde eder. Bizde tek fil ve kısa bir konuşma vardır; ezilmeyi ve secdeyi çıkardık."),
 quote=BOOKS("عَيْنُ الْقَمَرِ"),
 new={"khurtum": NN("خُرْطُوم", "خ ر ط م", "an elephant's trunk", "fil hortumu", level=2, plural="خَرَاطِيم")},
 S=[
 ("The hares had a spring, and its name was the Spring of the Moon.", "Tavşanların bir pınarı vardı; adı Ay Pınarı'ydı.", [KANA("كَانَتْ", "mt", ism="after"), JF("li", "الْأَرَانِبِ", "arnab", HKK), IK("عَيْنٌ،", "ayn-spring"), M("اسْمُهَا", "ism-name", pre="wa", enc="هَا", ref=SPR), K("عَيْنُ", "ayn-spring", mudaf=True), I("الْقَمَرِ.", "qamar")]),
 ("The elephant was thirsty, so he came to the spring and drank from it.", "Fil susadı; pınara geldi ve ondan içti.", [V("عَطِشَ", "atisha"), F("الْفِيلُ،", "fil-elephant"), V("جَاءَ", "jaa", ELE, pre="fa"), J("إِلَى", "الْعَيْنِ", "ayn-spring", H("جَاءَ", "came")), V("شَرِبَ", "shariba", ELE, pre="wa"), JP("مِنْهَا.", "هَا", H("شَرِبَ", "drank"), SPR)]),
 ("The hares were afraid of the elephant. A hare said: I will go to him!", "Tavşanlar filden korktu. Bir tavşan dedi ki: Ona ben giderim!", [V("خَافَتِ", "khafa"), F("الْأَرَانِبُ", "arnab"), J("مِنَ", "الْفِيلِ.", "fil-elephant", H("خَافَ", "feared")), Q(fem=1), F("أَرْنَبٌ:", "arnab"), P("أَنَا", "ana", HARE2, note=MAQ()), V("أَذْهَبُ", "dhahaba", HARE2, k="u", hid="أَنَا", cl=KH_MUB_CL), JP("إِلَيْهِ!", "هِ", H("أَذْهَبُ", "go"), ELE)]),
 ("In the night the hare went and said: O elephant, I am the moon's messenger!", "Tavşan gece gitti ve dedi ki: Ey fil, ben ayın elçisiyim!", [J("فِي", "اللَّيْلِ", "layl", H("ذَهَبَ", "went"), pre="wa"), V("ذَهَبَتِ", "dhahaba"), F("الْأَرْنَبُ", "arnab"), Q(HARE2, fem=True, pre="wa"), YA(), NAKIRA("فِيلُ،", "fil-elephant"), P("أَنَا", "ana", HARE2, note=MAQ()), K("رَسُولُ", "rasul", mudaf=True), I("الْقَمَرِ!", "qamar")]),
 ("The moon says: This is my spring, so do not drink from it!", "Ay diyor ki: Bu benim pınarımdır, ondan içme!", [M("الْقَمَرُ", "qamar"), V("يَقُولُ:", "qala", MOON, k="u", cl=KH_MUB_CL), D("mubt", fem=True, note=MAQ()), K("عَيْنِي،", "ayn-spring", enc="ي", ref=MOON, sign="ya"), NAHY(pre="fa"), V("تَشْرَبْ", "shariba", ELE, k="unh", hid="أَنْتَ"), JP("مِنْهَا!", "هَا", H("تَشْرَبْ", "drink"), SPR)]),
 ("The elephant said: Where is the moon? She said: It is in the spring. Look!", "Fil dedi ki: Ay nerede? Tavşan dedi ki: Pınarın içinde, bak!", [Q(), F("الْفِيلُ:", "fil-elephant"), AYNA(cl=MAQUL_N), ML("الْقَمَرُ؟", "qamar"), Q(HARE2, fem=True), P("هُوَ", "huwa", MOON, note=MAQ()), J("فِي", "الْعَيْنِ،", "ayn-spring", HK), V("انْظُرْ!", "nazara", "-", k="amr")]),
 ("The elephant looked at the water, and saw the moon in it.", "Fil suya baktı ve içinde ayı gördü.", [V("نَظَرَ", "nazara"), F("الْفِيلُ", "fil-elephant"), J("إِلَى", "الْمَاءِ،", "ma-water", H("نَظَرَ", "looked")), V("رَأَى", "raa", ELE, pre="fa"), O("الْقَمَرَ", "qamar"), JP("فِيهِ.", "هِ", H("رَأَى", "saw"), ("الْمَاءِ", "the water", "su"))]),
 ("He put his trunk in the water, and the moon moved!", "Hortumunu suya koydu; ay kımıldadı!", [V("وَضَعَ", "wadaa", ELE), O("خُرْطُومَهُ", "khurtum", enc="هُ", ref=ELE), J("فِي", "الْمَاءِ،", "ma-water", H("وَضَعَ", "put")), V("تَحَرَّكَ", "taharraka", pre="fa"), F("الْقَمَرُ!", "qamar")]),
 ("The elephant said: Is the moon angry? The hare said: Yes!", "Fil dedi ki: Ay kızdı mı? Tavşan dedi ki: Evet!", [Q(), F("الْفِيلُ:", "fil-elephant"), HAL_Q(), V("غَضِبَ", "ghadiba"), F("الْقَمَرُ؟", "qamar"), Q(fem=2), F("الْأَرْنَبُ:", "arnab"), NAAM()]),
 ("The elephant was afraid and went away, and he did not come back to the spring.", "Fil korktu ve gitti; bir daha pınara dönmedi.", [V("خَافَ", "khafa"), F("الْفِيلُ", "fil-elephant"), V("ذَهَبَ،", "dhahaba", ELE, pre="wa"), MN(pre="wa"), V("رَجَعَ", "rajaa", ELE), J("إِلَى", "الْعَيْنِ.", "ayn-spring", H("رَجَعَ", "came back"))]),
 ])

TURT = ("الْغَيْلَمِ", "the turtle", "kaplumbağa"); WIFE = ("زَوْجَةِ الْغَيْلَمِ", "the turtle's wife", "kaplumbağanın karısı")
E["sahl-al-qird-wa-al-ghaylam"] = dict(level=2, book=KD, where=W("٢٣٢–٢٣٦", "232–236", "232–236", "224–228"),
 title={"ar": "قَلْبُ الْقِرْدِ", "en": "The Monkey's Heart", "tr": "Maymunun Kalbi"},
 sub={"en": "«My heart is in the tree!»", "tr": "«Kalbim ağaçta!»"},
 changed=("in the book the monkey is an old king driven from his throne, the turtle's wife only feigns her illness at a neighbour's word, and the two friends talk long on the way; we say that she is ill, as the turtle believes, and keep the ride, the answer and the return.",
          "kitapta maymun tahtından sürülmüş yaşlı bir hükümdardır, kaplumbağanın karısı da komşusunun sözüyle yalnızca hasta gibi yapar; iki arkadaş yolda uzun uzun konuşur. Biz, kaplumbağanın inandığı gibi, onun hasta olduğunu söyledik; yolculuğu, cevabı ve dönüşü koruduk."),
 quote=BOOKS("قَلْبُ قِرْدٍ"),
 new={"tin-fig": NN("تِين", "ت ي ن", "figs, the fig tree (a collective noun)", "incir (cins ismi)", level=2), "ghaylam": NN("غَيْلَم", "غ ل م", "a male turtle", "erkek kaplumbağa", level=2, plural="غَيَالِم")},
 S=[
 ("A monkey lived in a fig tree by the sea.", "Deniz kenarında, bir incir ağacında bir maymun yaşardı.", [V("سَكَنَ", "sakana"), F("قِرْدٌ", "qird"), J("فِي", "شَجَرَةِ", "shajara", H("سَكَنَ", "lived"), mudaf=True), I("تِينٍ", "tin-fig"), Z("عِنْدَ", "inda", H("سَكَنَ", "lived")), I("الْبَحْرِ.", "bahr")]),
 ("He ate, and threw figs into the water.", "Yer, incir de suya atardı.", [V("أَكَلَ،", "akala", APE), V("رَمَى", "rama", APE, pre="wa"), O("التِّينَ", "tin-fig"), J("فِي", "الْمَاءِ.", "ma-water", H("رَمَى", "threw"))]),
 ("In the water was a turtle. He ate the figs and became the monkey's friend.", "Suda bir kaplumbağa vardı. İncirleri yedi ve maymunun dostu oldu.", [J("فِي", "الْمَاءِ", "ma-water", HKM, pre="wa"), ML("غَيْلَمٌ.", "ghaylam"), V("أَكَلَ", "akala", TURT), O("التِّينَ،", "tin-fig"), KANA("وَصَارَ", ism=("هُوَ", TURT), pre=("wa",), lex="sara"), n_("صَدِيقَ", "sadiq-friend", "khsara", "nasb", mudaf=True), I("الْقِرْدِ.", "qird")]),
 ("The turtle's wife is ill. They said: Her medicine is a monkey's heart!", "Kaplumbağanın karısı hasta. Dediler ki: Onun ilacı bir maymun kalbidir!", [M("زَوْجَةُ", "zawja", mudaf=True, pre="wa"), I("الْغَيْلَمِ", "ghaylam"), K("مَرِيضَةٌ.", "marid"), QALU(("النَّاسِ", "the people", "insanlar")), M("دَوَاؤُهَا", "dawa-medicine", enc="هَا", ref=WIFE, note=MAQ()), K("قَلْبُ", "qalb", mudaf=True), I("قِرْدٍ!", "qird")]),
 ("The turtle said to the monkey: I will carry you to my house!", "Kaplumbağa maymuna dedi ki: Seni evime taşırım!", [Q(), F("الْغَيْلَمُ", "ghaylam"), JF("li", "الْقِرْدِ:", "qird", H("قَالَ", "said")), P("أَنَا", "ana", TURT, note=MAQ()), V("أَحْمِلُكَ", "hamala", TURT, k="u", hid="أَنَا", enc="كَ", encref=APE, cl=KH_MUB_CL), J("إِلَى", "بَيْتِي!", "bayt", H("أَحْمِلُ", "carry"), enc="ي", ref=TURT, sign="ya")]),
 ("The monkey sat on his back.", "Maymun onun sırtına oturdu.", [V("جَلَسَ", "jalasa", pre="fa"), F("الْقِرْدُ", "qird"), J("عَلَى", "ظَهْرِهِ.", "zahr", H("جَلَسَ", "sat"), enc="هِ", ref=TURT)]),
 ("In the sea he said: My wife is ill, and her medicine is a monkey's heart!", "Denizde dedi ki: Karım hasta, ilacı da bir maymun kalbi!", [J("فِي", "الْبَحْرِ", "bahr", H("قَالَ", "said"), pre="wa"), Q(TURT), M("زَوْجَتِي", "zawja", enc="ي", ref=TURT, sign="ya", note=MAQ()), K("مَرِيضَةٌ،", "marid"), M("دَوَاؤُهَا", "dawa-medicine", pre="wa", enc="هَا", ref=WIFE), K("قَلْبُ", "qalb", mudaf=True), I("قِرْدٍ!", "qird")]),
 ("The monkey was afraid and said: My heart is in the tree!", "Maymun korktu ve dedi ki: Benim kalbim ağaçta!", [V("خَافَ", "khafa"), F("الْقِرْدُ", "qird"), Q(APE, pre="wa"), M("قَلْبِي", "qalb", enc="ي", ref=APE, sign="ya", note=MAQ()), J("فِي", "الشَّجَرَةِ!", "shajara", HK)]),
 ("The turtle went back to the tree, and the monkey climbed.", "Kaplumbağa ağaca döndü; maymun tırmandı.", [V("رَجَعَ", "rajaa"), F("الْغَيْلَمُ", "ghaylam"), J("إِلَى", "الشَّجَرَةِ،", "shajara", H("رَجَعَ", "went back")), V("صَعِدَ", "saada-climb", pre="fa"), F("الْقِرْدُ.", "qird")]),
 ("The turtle said: Where is your heart?", "Kaplumbağa dedi ki: Kalbin nerede?", [Q(), F("الْغَيْلَمُ:", "ghaylam"), AYNA(cl=MAQUL_N), ML("قَلْبُكَ؟", "qalb", enc="كَ", ref=APE)]),
 ("The monkey laughed and said: My heart is with me, and I am in my tree!", "Maymun güldü ve dedi ki: Kalbim yanımda, ben de ağacımdayım!", [V("ضَحِكَ", "dahika"), F("الْقِرْدُ", "qird"), Q(APE, pre="wa"), M("قَلْبِي", "qalb", enc="ي", ref=APE, sign="ya", note=MAQ()), Z("مَعِي،", "maa", HK, mudaf=False, enc="ي", ref=APE, sign="ya"), P("أَنَا", "ana", APE, pre="wa"), J("فِي", "شَجَرَتِي!", "shajara", HK, enc="ي", ref=APE, sign="ya")]),
 ])

E["sahl-jarrat-al-asal"] = dict(level=2, book=KD, where=W("٢٤١–٢٤٢", "241–242", "241–242", "233–234"),
 title={"ar": "جَرَّةُ الْعَسَلِ", "en": "The Jar of Honey", "tr": "Bal Küpü"},
 sub={"en": "A big plan over a small jar", "tr": "Küçük bir küpün altında büyük hesap"},
 changed=("in the book the man is an ascetic who counts year by year from ten goats to four hundred, a fine house, servants and a beautiful wife, and says that he would strike his son if he did not obey; we keep a short plan and let him only raise the staff.",
          "kitapta adam bir zâhiddir; on keçiden dört yüz keçiye, güzel bir eve, hizmetçilere ve güzel bir eşe kadar yıl yıl hesap yapar, oğlu söz dinlemezse ona vuracağını söyler. Biz kısa bir hesap bıraktık; adam yalnızca sopasını kaldırır."),
 new={"anz": NN("عَنْز", "ع ن ز", "a goat (a she-goat)", "keçi (dişi)", level=2, plural="عِنَاز")},
 S=[
 ("A man had a jar, and in it was honey.", "Bir adamın bir küpü vardı; içinde bal vardı.", [KANA("كَانَتْ", "mt", ism="after"), Z("عِنْدَ", "inda", HKK), I("رَجُلٍ", "rajul"), IK("جَرَّةٌ،", "jarra-jar"), JP("فِيهَا", "هَا", HKM, JAR, pre="wa"), ML("عَسَلٌ.", "asal")]),
 ("The jar was above his head, and his staff was in his hand.", "Küp başının üstündeydi; sopası elindeydi.", [KANA("كَانَتِ", "mt", ism="after"), IK("الْجَرَّةُ", "jarra-jar"), Z("فَوْقَ", "fawqa", HKA), I("رَأْسِهِ،", "ras", enc="هِ", ref=MAN), M("عَصَاهُ", "asa-staff", pre="wa", enc="هُ", ref=MAN, sign="maq"), J("فِي", "يَدِهِ.", "yad", HK, enc="هِ", ref=MAN)]),
 ("He said to himself: Tomorrow I sell the honey and buy a goat!", "İçinden dedi ki: Yarın balı satar, bir keçi alırım!", [Q(MAN), NAFSIHI(MAN), V("أَبِيعُ", "baa", MAN, k="u", hid="أَنَا", cl=MAQUL), O("الْعَسَلَ", "asal"), Z("غَدًا،", "ghadan", H("أَبِيعُ", "sell"), mudaf=False), V("أَشْتَرِي", "ishtara", MAN, k="uy", hid="أَنَا", pre="wa"), O("عَنْزًا!", "anz")]),
 ("Then I buy sheep and cows, and a big house!", "Sonra koyunlar, sığırlar ve büyük bir ev alırım!", [THUMMA(), V("أَشْتَرِي", "ishtara", MAN, k="uy", hid="أَنَا"), O("غَنَمًا", "ghanam"), T("بَقَرًا،", "baqar", "nasb", ("غَنَمًا", "sheep", "koyun")), T("بَيْتًا", "bayt", "nasb", ("غَنَمًا", "sheep", "koyun")), A("كَبِيرًا!", "kabir", "nasb", ("بَيْتًا", "a house", "ev"))]),
 ("Then I will have a boy, and I teach him good manners.", "Sonra bir oğlum olur, ona edep öğretirim.", [THUMMA(), KANA("يَكُونُ", "u", ism="after"), Z("عِنْدِي", "inda", HKK, mudaf=False, enc="ي", ref=MAN, sign="ya"), IK("وَلَدٌ،", "walad"), V("أُعَلِّمُهُ", "allama", MAN, k="u", hid="أَنَا", pre="wa", enc="هُ", encref=BOY), n_("الْأَدَبَ.", "adab", "maful2", "nasb")]),
 ("I say to him: Listen! And I raise my staff!", "Ona «Dinle!» derim ve sopamı kaldırırım!", [V("أَقُولُ", "qala", MAN, k="u", hid="أَنَا", pre="wa"), JP("لَهُ:", "هُ", H("أَقُولُ", "say"), BOY), V("اسْمَعْ!", "samia", "-", k="amr", cl=MAQUL), V("أَرْفَعُ", "rafaa", MAN, k="u", hid="أَنَا", pre="wa"), O("عَصَايَ!", "asa-staff", enc="يَ", ref=MAN, sign="maq")]),
 ("The man raised his staff, and it struck the jar!", "Adam sopasını kaldırdı; sopa küpe çarptı!", [V("رَفَعَ", "rafaa"), F("الرَّجُلُ", "rajul"), O("عَصَاهُ،", "asa-staff", enc="هُ", ref=MAN, sign="maq"), V("ضَرَبَتِ", "daraba", ("الْعَصَا", "the staff", "sopa"), pre="fa"), O("الْجَرَّةَ!", "jarra-jar")]),
 ("The jar broke, and the honey came down on his face.", "Küp kırıldı, bal yüzüne aktı.", [V("انْكَسَرَتِ", "inkasara"), F("الْجَرَّةُ،", "jarra-jar"), V("نَزَلَ", "nazala", pre="wa"), F("الْعَسَلُ", "asal"), J("عَلَى", "وَجْهِهِ.", "wajh", H("نَزَلَ", "came down"), enc="هِ", ref=MAN)]),
 ("So where is the goat? And where are the cows?", "Peki keçi nerede? Sığırlar nerede?", [AYNA(pre="fa"), ML("الْعَنْزُ؟", "anz"), AYNA(pre="wa"), ML("الْبَقَرُ؟", "baqar")]),
 ])

CAT = ("السِّنَّوْرِ", "the cat", "kedi"); HUNT = ("الصَّيَّادِ", "the hunter", "avcı")
E["sahl-al-far-wa-al-sinnawr"] = dict(level=2, book=KD, where=W("٢٤٥–٢٥٢", "245–252", "245–252", "237–244"),
 title={"ar": "الْفَأْرُ وَالسِّنَّوْرُ", "en": "The Mouse and the Cat", "tr": "Fare ile Kedi"},
 sub={"en": "Friends for one day", "tr": "Bir günlük dostluk"},
 changed=("in the book both animals have names and speak at length of friendship and enmity, and a weasel lies behind the mouse as well as the owl above; we keep the owl, the net, the last rope and the mouse's answer, which in the book ends «and I love you from afar» (وَأَنَا أَوَدُّكَ مِنْ بَعِيدٍ) — we say it with the verb the reader knows.",
          "kitapta iki hayvanın da adı vardır, dostluk ve düşmanlık üzerine uzun konuşurlar; farenin üstünde baykuş, arkasında da bir gelincik bekler. Biz baykuşu, ağı, son ipi ve farenin cevabını koruduk; cevap kitapta «ben seni uzaktan severim» (وَأَنَا أَوَدُّكَ مِنْ بَعِيدٍ) diye biter, biz okurun bildiği fiille söyledik."),
 new={"sinnawr": NN("سِنَّوْر", "س ن ر", "a cat", "kedi", level=2, plural="سَنَانِير")},
 S=[
 ("Under a tree were a cat and a mouse, and the cat was the mouse's enemy.", "Bir ağacın altında bir kedi ile bir fare vardı; kedi farenin düşmanıydı.", [KANA("كَانَ", ism="after"), Z("تَحْتَ", "tahta", HKK), I("شَجَرَةٍ", "shajara"), IK("سِنَّوْرٌ", "sinnawr"), T("فَأْرٌ،", "far-mouse", "raf", ("سِنَّوْرٌ", "a cat", "kedi")), M("السِّنَّوْرُ", "sinnawr", pre="wa"), K("عَدُوُّ", "aduww", mudaf=True), I("الْفَأْرِ.", "far-mouse")]),
 ("A hunter put down a net, and the cat fell into it.", "Bir avcı ağ kurdu; kedi içine düştü.", [V("وَضَعَ", "wadaa"), F("صَيَّادٌ", "sayyad"), O("شَبَكَةً،", "shabaka"), V("وَقَعَ", "waqaa", pre="fa"), F("السِّنَّوْرُ", "sinnawr"), JP("فِيهَا.", "هَا", H("وَقَعَ", "fell"), NET)]),
 ("The mouse went out, saw the cat in the net, and was glad.", "Fare çıktı, kediyi ağda gördü ve sevindi.", [V("خَرَجَ", "kharaja"), F("الْفَأْرُ،", "far-mouse"), V("رَأَى", "raa", MOUSE, pre="fa"), O("السِّنَّوْرَ", "sinnawr"), J("فِي", "الشَّبَكَةِ،", "shabaka", H("رَأَى", "saw")), V("فَرِحَ.", "fariha", MOUSE, pre="wa")]),
 ("Then he saw the owl in the tree, and was afraid!", "Sonra ağaçta baykuşu gördü ve korktu!", [THUMMA(), V("رَأَى", "raa", MOUSE), O("الْبُومَ", "bum"), J("فِي", "الشَّجَرَةِ،", "shajara", H("رَأَى", "saw")), V("خَافَ!", "khafa", MOUSE, pre="fa")]),
 ("The mouse said to the cat: I cut your rope, so do not eat me!", "Fare kediye dedi ki: Ben ipini keserim, sen de beni yeme!", [Q(), F("الْفَأْرُ", "far-mouse"), JF("li", "السِّنَّوْرِ:", "sinnawr", H("قَالَ", "said")), P("أَنَا", "ana", MOUSE, note=MAQ()), V("أَقْطَعُ", "qataa", MOUSE, k="u", hid="أَنَا", cl=KH_MUB_CL), O("حَبْلَكَ،", "habl", enc="كَ", ref=CAT), NAHY(pre="fa"), V("تَأْكُلْنِي!", "akala", CAT, k="unh", hid="أَنْتَ", enc="نِي", encref=MOUSE)]),
 ("The cat said: Yes, today you are my friend!", "Kedi dedi ki: Evet, sen bugün benim dostumsun!", [Q(), F("السِّنَّوْرُ:", "sinnawr"), NAAM("،"), P("أَنْتَ", "anta", MOUSE, note=MAQ()), Z("الْيَوْمَ", "yawm", ("بِـ«صَدِيقِي»", "«my friend»", "«صَدِيقِي» kelimesine"), mudaf=False), K("صَدِيقِي!", "sadiq-friend", enc="ي", ref=CAT, sign="ya")]),
 ("The mouse sat with the cat, so the owl went away.", "Fare kedinin yanına oturdu; baykuş da gitti.", [V("جَلَسَ", "jalasa"), F("الْفَأْرُ", "far-mouse"), Z("مَعَ", "maa", H("جَلَسَ", "sat")), I("السِّنَّوْرِ،", "sinnawr"), V("ذَهَبَ", "dhahaba", pre="fa"), F("الْبُومُ.", "bum")]),
 ("The mouse cut the ropes, and left one rope.", "Fare ipleri kesti, bir ip bıraktı.", [V("قَطَعَ", "qataa"), F("الْفَأْرُ", "far-mouse"), O("الْحِبَالَ،", "habl"), V("تَرَكَ", "taraka", MOUSE, pre="wa"), O("حَبْلًا", "habl"), A("وَاحِدًا.", "wahid", "nasb", ("حَبْلًا", "a rope", "ip"))]),
 ("Then the hunter came. The mouse cut the rope, and the cat fled.", "Sonra avcı geldi. Fare ipi kesti, kedi kaçtı.", [THUMMA(), V("جَاءَ", "jaa"), F("الصَّيَّادُ،", "sayyad"), V("قَطَعَ", "qataa", pre="fa"), F("الْفَأْرُ", "far-mouse"), O("الْحَبْلَ،", "habl"), V("هَرَبَ", "haraba-flee", pre="wa"), F("السِّنَّوْرُ.", "sinnawr")]),
 ("The next day the cat said: My friend, why are you afraid?", "Ertesi gün kedi dedi ki: Dostum, niçin korkuyorsun?", [J("فِي", "الْغَدِ", "ghad", H("قَالَ", "said"), pre="wa"), Q(), F("السِّنَّوْرُ:", "sinnawr"), YA(), YA_FRIEND(), LIMADHA(), V("تَخَافُ؟", "khafa", MOUSE, k="u", hid="أَنْتَ")]),
 ("The mouse said: You are a strong enemy. I love you from afar!", "Fare dedi ki: Sen güçlü bir düşmansın. Ben seni uzaktan severim!", [Q(), F("الْفَأْرُ:", "far-mouse"), P("أَنْتَ", "anta", CAT, note=MAQ()), K("عَدُوٌّ", "aduww"), A("قَوِيٌّ.", "qawi", "raf", ("عَدُوٌّ", "an enemy", "düşman")), P("أَنَا", "ana", MOUSE), V("أُحِبُّكَ", "ahabba", MOUSE, k="u", hid="أَنَا", enc="كَ", encref=CAT, cl=KH_MUB_CL), J("مِنْ", "بَعِيدٍ!", "baid", H("أُحِبُّ", "love"))]),
 ])

WEA = ("ابْنِ عِرْسٍ", "the weasel", "gelincik"); SNAKE = ("الْحَيَّةِ", "the snake", "yılan")
def IBNIRS(case, role, p="", **kw):
    """ابْنُ عِرْسٍ: the genus name, two words"""
    return [n_("ابْن" + {"raf": "ُ", "nasb": "َ", "jarr": "ِ"}[case], "ibn", role, case, mudaf=True, note=(" — وَ«ابْنُ عِرْسٍ» اسْمُ الْحَيَوَانِ كُلُّهُ", " — the two words together name the animal", " — iki kelime birlikte hayvanın adıdır"), **kw), I("عِرْسٍ" + p, "irs-weasel")]
E["sahl-ibn-irs"] = dict(level=2, book=KD, where=W("٢٤٣–٢٤٤", "243–244", "243–244", "235–236"),
 title={"ar": "ابْنُ عِرْسٍ", "en": "The Faithful Weasel", "tr": "Sadık Gelincik"},
 sub={"en": "«This is the fruit of haste»", "tr": "«Bu, aceleciliğin meyvesidir»"},
 changed=("in the book the man is an ascetic, his wife is at the bath, and the king's messenger calls him away; the snake is torn to pieces, and he beats his own head when he learns the truth. We say only that he went out, that the snake was dead, and that he wept.",
          "kitapta adam bir zâhiddir, karısı hamamdadır, onu hükümdarın elçisi çağırır; yılan parça parça edilir, adam gerçeği öğrenince başını döver. Biz yalnızca çıktığını, yılanın öldüğünü ve adamın ağladığını söyledik."),
 quote=BOOKS("هَذِهِ ثَمَرَةُ الْعَجَلَةِ"),
 new={"irs-weasel": NN("عِرْس", "ع ر س", "(ابْنُ عِرْسٍ) a weasel", "(ابْنُ عِرْسٍ) gelincik", level=2), "ajala": NN("عَجَلَة", "ع ج ل", "haste, hurry", "acele, acelecilik", level=2)},
 here={"hayy": ("alive, living", "sağ, canlı"), "thamara": ("a fruit; what a thing brings", "meyve; bir işin sonucu")},
 S=[
 ("A man had a small boy, and in his house was a weasel.", "Bir adamın küçük bir oğlu vardı; evinde de bir gelincik vardı.", [KANA("كَانَ", ism="after"), Z("عِنْدَ", "inda", HKK), I("رَجُلٍ", "rajul"), IK("وَلَدٌ", "walad"), A("صَغِيرٌ،", "saghir", "raf", ("وَلَدٌ", "a boy", "oğul")), KANA("وَكَانَ", ism="after", pre=("wa",)), J("فِي", "بَيْتِهِ", "bayt", HKK, enc="هِ", ref=MAN), IBNIRS("raf", "ismk", ".")]),
 ("The man went out, and left the weasel with the boy.", "Adam çıktı ve gelinciği çocuğun yanında bıraktı.", [V("خَرَجَ", "kharaja"), F("الرَّجُلُ،", "rajul"), V("تَرَكَ", "taraka", MAN, pre="wa"), IBNIRS("nasb", "maful"), Z("مَعَ", "maa", H("تَرَكَ", "left")), I("الْوَلَدِ.", "walad")]),
 ("A snake came to the boy!", "Çocuğun yanına bir yılan geldi!", [V("جَاءَتْ", "jaa", pre="wa"), F("حَيَّةٌ", "hayya-snake"), J("إِلَى", "الْوَلَدِ!", "walad", H("جَاءَ", "came"))]),
 ("The weasel killed the snake, and her blood was in his mouth.", "Gelincik yılanı öldürdü; yılanın kanı ağzındaydı.", [V("قَتَلَ", "qatala"), IBNIRS("raf", "fail"), O("الْحَيَّةَ،", "hayya-snake"), KANA("وَكَانَ", ism="after", pre=("wa",)), IK("دَمُهَا", "dam-blood", enc="هَا", ref=SNAKE), J("فِي", "فَمِهِ.", "fam", HKA, enc="هِ", ref=WEA)]),
 ("The man came back and saw the blood.", "Adam döndü ve kanı gördü.", [V("رَجَعَ", "rajaa"), F("الرَّجُلُ،", "rajul"), V("رَأَى", "raa", MAN, pre="fa"), O("الدَّمَ.", "dam-blood")]),
 ("He said: He killed my boy! And he struck him with his staff, and he died.", "Dedi ki: Oğlumu öldürmüş! Ona sopasıyla vurdu; gelincik öldü.", [Q(MAN), V("قَتَلَ", "qatala", WEA, cl=MAQUL), O("وَلَدِي!", "walad", enc="ي", ref=MAN, sign="ya"), V("ضَرَبَهُ", "daraba", MAN, pre="wa", enc="هُ", encref=WEA), JF("bi", "عَصَاهُ", "asa-staff", H("ضَرَبَ", "struck"), enc="هُ", ref=MAN, sign="maq"), V("مَاتَ.", "mata-die", WEA, pre="fa")]),
 ("Then he went into the house and found his boy alive, and beside him a dead snake!", "Sonra eve girdi; oğlunu sağ buldu, yanında da ölü bir yılan vardı!", [THUMMA(), V("دَخَلَ", "dakhala", MAN), J("إِلَى", "الْبَيْتِ،", "bayt", H("دَخَلَ", "went in")), V("وَجَدَ", "wajada", MAN, pre="fa"), O("وَلَدَهُ", "walad", enc="هُ", ref=MAN), n_("حَيًّا،", "hayy", "hal"), Z("عِنْدَهُ", "inda", HKM, pre="wa", mudaf=False, enc="هُ", ref=BOY), ML("حَيَّةٌ", "hayya-snake"), A("مَيِّتَةٌ!", "mayyit", "raf", ("حَيَّةٌ", "a snake", "yılan"))]),
 ("The man knew, and wept.", "Adam anladı ve ağladı.", [V("عَرَفَ", "arafa"), F("الرَّجُلُ", "rajul"), V("بَكَى.", "baka", MAN, pre="wa")]),
 ("His wife said: This is the fruit of haste!", "Karısı dedi ki: Bu, aceleciliğin meyvesidir!", [Q(fem=1), F("زَوْجَتُهُ:", "zawja", enc="هُ", ref=MAN), D("mubt", fem=True, note=MAQ()), K("ثَمَرَةُ", "thamara", mudaf=True), I("الْعَجَلَةِ!", "ajala")]),
 ])

FARMER = ("الزَّارِعِ", "the farmer", "çiftçi"); MERCH = ("ابْنِ التَّاجِرِ", "the merchant's son", "tüccarın oğlu"); PRINCE = ("ابْنِ الْمَلِكِ", "the king's son", "hükümdarın oğlu"); THREE_ = ("الثَّلَاثَةِ", "the three", "üçü")
KHC = lambda t: _end(t, " — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ الْمُبْتَدَأِ الْأَوَّلِ", "; the clause is the predicate of the first mubtadaʾ, in the seat of raf'", "; cümle ilk mübtedânın haberi, mahallen merfû")
def DAY_OF(what, lex, price):
    """عَمَلُ يَوْمٍ وَاحِدٍ ثَمَنُهُ …"""
    return [M(what, lex, mudaf=True, note=MAQ()), I("يَوْمٍ", "yawm"), A("وَاحِدٍ", "wahid", "jarr", ("يَوْمٍ", "a day", "gün")), KHC(M("ثَمَنُهُ", "thaman", enc="هُ", ref=price))]
E["sahl-amal-yawm"] = dict(level=2, book=KD, where=W("٣٠٨–٣١٣", "308–313", "308–313", "300–305"),
 title={"ar": "عَمَلُ يَوْمٍ وَاحِدٍ", "en": "One Day's Work", "tr": "Bir Günlük İş"},
 sub={"en": "What three companions wrote on the gate", "tr": "Üç yol arkadaşının kapıya yazdığı"},
 changed=("in the book the companions are four — the fourth is a handsome nobleman's son, whose day is left out here — and the king's son is first thrown into prison; the merchant's son buys the ship's goods on credit. The words on the gate are the book's, shortened; the last ones say in short what the book says of God's decree.",
          "kitapta yol arkadaşları dörttür; dördüncüsü yakışıklı bir soylu oğludur, onun günü burada çıkarıldı. Hükümdarın oğlu önce hapse atılır, tüccarın oğlu da geminin malını veresiye alır. Kapıdaki sözler kitabındır, kısaltılmıştır; sonuncusu kitabın Allah'ın kaza ve kaderi hakkında dediğini kısaca söyler."),
 quote=BOOKS("عَقْلُ يَوْمٍ وَاحِدٍ ثَمَنُهُ مِائَةُ أَلْفِ دِرْهَمٍ"),
 new={"zari": NN("زَارِع", "ز ر ع", "a farmer, one who sows (the ism fāʿil of زَرَعَ)", "çiftçi, ekici (زَرَعَ fiilinin ism-i fâili)", level=2, plural="زُرَّاع")},
 S=[
 ("A farmer, a merchant's son and a king's son walked to a city.", "Bir çiftçi, bir tüccarın oğlu ve bir hükümdarın oğlu bir şehre yürüdü.", [V("مَشَى", "masha"), F("زَارِعٌ", "zari"), T("ابْنُ", "ibn", "raf", ("زَارِعٌ", "a farmer", "çiftçi"), mudaf=True), I("تَاجِرٍ", "tajir"), T("ابْنُ", "ibn", "raf", ("زَارِعٌ", "a farmer", "çiftçi"), mudaf=True), I("مَلِكٍ", "malik-king"), J("إِلَى", "مَدِينَةٍ.", "madina", H("مَشَى", "walked"))]),
 ("And they had no food.", "Yiyecekleri yoktu.", [MN(pre="wa"), KANA("كَانَ", ism="after"), Z("عِنْدَهُمْ", "inda", HKK, mudaf=False, enc="هُمْ", ref=THREE_), IK("طَعَامٌ.", "taam")]),
 ("The farmer carried firewood to the city and sold it for a dirham.", "Çiftçi şehre odun taşıdı ve onu bir dirheme sattı.", [V("حَمَلَ", "hamala"), F("الزَّارِعُ", "zari"), O("حَطَبًا", "hatab"), J("إِلَى", "الْمَدِينَةِ،", "madina", H("حَمَلَ", "carried")), V("بَاعَهُ", "baa", FARMER, pre="wa", enc="هُ", encref=("الْحَطَبِ", "the firewood", "odun")), JF("bi", "دِرْهَمٍ.", "dirham", H("بَاعَ", "sold"))]),
 ("He wrote on the city's gate: One day's work — its price is a dirham.", "Şehrin kapısına yazdı: Bir günlük iş, değeri bir dirhem.", [V("كَتَبَ", "kataba", FARMER, pre="wa"), J("عَلَى", "بَابِ", "bab", H("كَتَبَ", "wrote"), mudaf=True), I("الْمَدِينَةِ:", "madina"), DAY_OF("عَمَلُ", "amal-work", ("الْعَمَلِ", "the work", "iş")), K("دِرْهَمٌ.", "dirham")]),
 ("The next day the merchant's son bought a ship's goods, then sold them.", "Ertesi gün tüccarın oğlu bir geminin malını satın aldı, sonra sattı.", [J("فِي", "الْغَدِ", "ghad", H("اشْتَرَى", "bought"), pre="wa"), V("اشْتَرَى", "ishtara", k="ma"), F("ابْنُ", "ibn", mudaf=True), I("التَّاجِرِ", "tajir"), O("مَتَاعَ", "mata-goods", mudaf=True), I("سَفِينَةٍ،", "safina"), THUMMA(), V("بَاعَهُ.", "baa", MERCH, enc="هُ", encref=("الْمَتَاعِ", "the goods", "mal"))]),
 ("He wrote on the gate: One day's reason — its price is a hundred thousand dirhams!", "Kapıya yazdı: Bir günlük akıl, değeri yüz bin dirhem!", [V("كَتَبَ", "kataba", MERCH, pre="wa"), J("عَلَى", "الْبَابِ:", "bab", H("كَتَبَ", "wrote")), DAY_OF("عَقْلُ", "aql", ("الْعَقْلِ", "the reason", "akıl")), K("مِائَةُ", "mia", mudaf=True), I("أَلْفِ", "alf", mudaf=True), I("دِرْهَمٍ!", "dirham")]),
 ("Then the king's son sat at the gate, and did nothing.", "Sonra hükümdarın oğlu kapının yanına oturdu ve bir şey yapmadı.", [THUMMA(), V("جَلَسَ", "jalasa"), F("ابْنُ", "ibn", mudaf=True), I("الْمَلِكِ", "malik-king"), Z("عِنْدَ", "inda", H("جَلَسَ", "sat")), I("الْبَابِ،", "bab"), MN(pre="wa"), V("عَمِلَ", "amila", PRINCE), O("شَيْئًا.", "shay")]),
 ("The king of the city died.", "Şehrin hükümdarı öldü.", [V("مَاتَ", "mata-die", pre="wa"), F("مَلِكُ", "malik-king", mudaf=True), I("الْمَدِينَةِ.", "madina")]),
 ("And he had no son.", "Oğlu yoktu.", [MN(pre="wa"), KANA("كَانَ", ism="after"), JP("لَهُ", "هُ", HKK, ("مَلِكِ الْمَدِينَةِ", "the city's king", "şehrin hükümdarı")), IK("وَلَدٌ.", "walad")]),
 ("The people said: This is a king's son!", "İnsanlar dedi ki: Bu bir hükümdar oğlu!", [Q(), F("النَّاسُ:", "nas"), D("mubt", note=MAQ()), K("ابْنُ", "ibn", mudaf=True), I("مَلِكٍ!", "malik-king")]),
 ("So he became their king.", "Böylece o, onların hükümdarı oldu.", [KANA("فَصَارَ", ism=("هُوَ", PRINCE), pre=("fa",), lex="sara"), n_("مَلِكَهُمْ.", "malik-king", "khsara", "nasb", enc="هُمْ", ref=("النَّاسِ", "the people", "insanlar"))]),
 ("The new king wrote on the gate: All this is from God.", "Yeni hükümdar kapıya yazdı: Bunların hepsi Allah'tandır.", [V("كَتَبَ", "kataba", pre="wa"), F("الْمَلِكُ", "malik-king"), A("الْجَدِيدُ", "jadid", "raf", ("الْمَلِكُ", "the king", "hükümdar")), J("عَلَى", "الْبَابِ:", "bab", H("كَتَبَ", "wrote")), D("mubt", note=MAQ()), n_("كُلُّهُ", "kull", "tawkid", "raf", of=("هَذَا", "this", "bu"), enc="هُ", ref=("هَذَا", "this", "bu")), fix_LAFZ()]),
 ])

if __name__ == "__main__":
    for slug in RT["single2"]:
        if len(sys.argv) > 1 and slug not in sys.argv[1:]: continue
        e = E[slug]
        m = manifest377(slug, e["level"], e["title"], e["sub"], e["where"], e["changed"], book=e["book"], quote=e.get("quote", ("", "", "")))
        finish377(slug, [e["title"]], [[SEN(k, en, tr, flat(ts)) for k, (en, tr, ts) in enumerate(e["S"], 1)]], e.get("new", {}), m, dict(NAFS_G, **e.get("here", {})) if any("نَفْسِهِ" in t["surface"]["full"] for _, _, ts in e["S"] for t in flat(ts)) else e.get("here"))
