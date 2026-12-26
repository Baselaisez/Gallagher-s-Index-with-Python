"""Author the four easy retellings of the series «Öğreten Peygamber ﷺ» — content/samples/hadith-muallim-sahl-* (v494-MUA).

The narrator's sentences are OURS, in simple words; the words of the Prophet ﷺ are the RECEIVED ones, taken token by token out of the received package
(FROM), so not a letter of them can drift. No scene, feeling or speech is added. Every retelling ends with the way to its report (Seri492.ASL).
Run AFTER the six received ones: python3 tools/authoring/author_muallim_sahl.py [slug …]
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import muallim494_common as U
import author_sahl_tales as _t
from author_sahl_tales import *
import retellings377_common as _r
from stories376_common import NAQ, MA_Q

_r.SLUGS377 = tuple(_r.SLUGS377) + U.SAHL494; _r._ns["SLUGS377"] = _r.SLUGS377; _r.PUBLISHED = "2026-12-25"
FORM.update({"allama": "form-ii-verbs", "atamma": "form-iv-verbs", "fakkara": "form-ii-verbs", "istahya": "form-x-verbs", "akhbara": "form-iv-verbs", "salla": "form-ii-verbs", "arada": "form-iv-verbs"})
CLASS["naqis-verbs"] += " istahya salla"; CLASS["doubled-verbs"] += " atamma zanna"
_r.PREP["عَنْ"] = "an"      # «ask ABOUT», not the «from, away from» of the kit
NABI = U.NABI; E = {}
ANAS = ("أَنَسٍ", "Anas", "Enes"); BOY = ("الصَّبِيِّ", "the boy", "çocuk"); BIRD = ("الطَّائِرِ", "the bird", "kuş"); US = ("أَنَسٍ وَأَهْلِهِ", "Anas and his family", "Enes ve ailesi")
AR = ("أَبِي رِفَاعَةَ", "Abū Rifāʿa", "Ebû Rifâa"); CHAIR = ("الْكُرْسِيِّ", "the chair", "kürsü"); SERMON = ("الْخُطْبَةِ", "the sermon", "hutbe")
IU = ("عَبْدِ اللَّهِ", "ʿAbd Allāh", "Abdullah"); IUS = ("عَبْدِ اللَّهِ وَمَنْ مَعَهُ", "ʿAbd Allāh and those with him", "Abdullah ve yanındakiler"); TREE = ("الشَّجَرَةِ", "the tree", "ağaç"); PPL = ("النَّاسِ", "the people", "insanlar"); DAD = ("أَبِيهِ", "his father", "babası")
MU = ("مُعَاوِيَةَ", "Muʿāwiya", "Muâviye"); MAN = ("الرَّجُلِ", "the man", "adam")
def N(role, end=None):
    """«النَّبِيُّ صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ»"""
    return U.NABI_N(role, p=end, by="إِلَى" if role == "majr" else None)
def KN(full, kind, ism=None, pre=(), cl=("", "", "")): return U.KANA(_r._w(full, (pre,) if isinstance(pre, str) and pre else tuple(pre))[0], kind, ism, pre=(pre,) if isinstance(pre, str) and pre else tuple(pre), cl=cl)
LI_ME = lambda who, p=None: U.ANA_LI(*who, *U.KHM_FIRST, p=p)
def ILAYYA(hang, who, p=""): return JP("إِلَيَّ" + p, "يَّ", hang, who)
def YA_RASUL(p=None): return U.YA_RASUL(p)
def QULTU(pre=(), who=None): return V("قُلْتُ:", "qala", "-", k="mtu", pre=pre, cl=QALA_W)
QALA_W = U.QALA_W; WIQAYA = U.WIQAYA; MQ = U.MAQUL_N
TALIM = ("كَلَامُ النَّبِيِّ ﷺ فِيهَا مَنْقُولٌ بِلَفْظِهِ حَرْفًا حَرْفًا مِنَ الْخَبَرِ، لَمْ يُبَسَّطْ مِنْهُ شَيْءٌ. ",
         "The words of the Prophet ﷺ in it are the RECEIVED ones, letter for letter as the report has them; none of them is made simpler. ",
         "İçindeki Peygamber ﷺ sözleri hadisteki LAFZIYLA, harfi harfine aktarılmıştır; hiçbiri sadeleştirilmemiştir. ")

NO_TALIM = ("لَيْسَ فِي الْخَبَرِ وَلَا فِيهَا لَفْظٌ مِنْ كَلَامِ النَّبِيِّ ﷺ: الْخَبَرُ يَذْكُرُ أَنَّهُ عَلَّمَ الرَّجُلَ وَلَا يَنْقُلُ مَا قَالَ. ",
            "It quotes no words of the Prophet ﷺ, because the report quotes none: it says that he taught the man, not what he said. ",
            "İçinde Peygamber ﷺ'in bir sözü aktarılmaz, çünkü haber de aktarmaz: ona öğrettiğini söyler, ne dediğini söylemez. ")
def HT(ar, en): return ("بِـ«" + ar + "»", "«" + en + "»", "«" + ar + "» ism-i tafdîline")            # hangs on an elative, which is a noun

def KADHA_J(atf=False):
    if atf: return tok("وَكَذَا", "kadha", "pron", ["al-kinayat-wal-zuruf-al-mabniyya", "atf-nasaq"], "الْوَاوُ عَاطِفَةٌ، وَكَذَا كِنَايَةٌ مَبْنِيَّةٌ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ مَعْطُوفَةٌ عَلَى الْأُولَى.", "The waw conjoins; «and such a thing» is joined to the first, in the seat of jarr.", "Vâv atıf; «ve bu şey» öncekine ma'tûf, mahallen mecrûr.", punct=".", segments=[seg("وَ", "wa", "conj"), seg("كَذَا", "kadha", "pron")])
    return tok("كَذَا", "kadha", "pron", ["al-kinayat-wal-zuruf-al-mabniyya", "huruf-jarr"], "كِنَايَةٌ مَبْنِيَّةٌ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ بِـ«مِنْ».", "«such a thing», a word that stands for something not named, built, in the seat of jarr after مِنْ.", "«Şu şey» — adı söylenmeyen bir şeyin kinâyesi, mebnî, «min» ile mahallen mecrûr.")

E["hadith-muallim-sahl-abu-umayr"] = dict(snd=("إِسْنَادُ الْخَبَرِ صَحِيحٌ، وَأَصْلُهُ فِي الصَّحِيحَيْنِ (الْبُخَارِيُّ ٦٢٠٣، مُسْلِمٌ ٢١٥٠)", "the report's chain is sound, and its core is in al-Bukhārī (6203) and Muslim (2150)", "haberin isnadı sahihtir; aslı Buhârî'de (6203) ve Müslim'de (2150) vardır"), ser=("فِي بَابِ التَّعْلِيمِ بِالْمُمَازَحَةِ وَالْمُدَاعَبَةِ", "under teaching by light and playful words", "şakalaşarak ve gönül alarak öğretme başlığı altındadır"),
 here={"kunya": ("a by-name that opens with «abū» or «umm»", "künye: «ebû» yahut «ümm» ile başlayan ad"), "sabi-boy": ("a little boy", "küçük çocuk"), "tair": ("a bird", "kuş")},
 book=U._k.BOOK["abudawud"], where=("رَقْمِ ٤٩٦٩، ج ٧ ص ٣٢٥", "no. 4969, 7:325", "no. 4969, 7:325"),
 title={"ar": "طَائِرُ أَبِي عُمَيْرٍ", "en": "Abū ʿUmayr's Bird", "tr": "Ebû Umeyr'in Kuşu"},
 sub={"ar": "مَاتَ طَائِرُ الصَّبِيِّ، فَكَلَّمَهُ النَّبِيُّ ﷺ", "en": "A little boy's bird died, and the Prophet ﷺ spoke to him", "tr": "Küçük bir çocuğun kuşu öldü, Peygamber ﷺ onunla konuştu"},
 changed=("the narrator's sentences are simpler and shorter; «a nughar» is explained as «a small bird»; nothing is told that the report does not tell.",
          "anlatanın cümleleri daha sade ve kısadır; «nugar»ın «küçük bir kuş» olduğu açıklandı; haberde olmayan hiçbir şey anlatılmadı."),
 S=[
 ("Anas said:", "Enes dedi ki:", [Q(), F("أَنَسٌ:", "anas", pos="propn")]),
 ("The Prophet (peace and blessings be upon him) used to visit us.", "Peygamber (sallallâhu aleyhi ve sellem) bize uğrardı.",
  [KN("كَانَ", "m", "after", cl=MQ), N("ismk"), V("يَدْخُلُ", "dakhala", NABI, k="u", cl=U.KH_KANA), JP("عَلَيْنَا.", "نَا", H("يَدْخُلُ", "come in"), US)]),
 ("I had a little brother,", "Benim küçük bir kardeşim vardı;", [tok("وَلِي", "li", "prep", ["huruf-jarr", "al-bariz-al-muttasil", "ya-al-mutakallim"], "الْوَاوُ وَاوُ الْحَالِ، وَاللَّامُ حَرْفُ جَرٍّ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، يَعُودُ عَلَى أَنَسٍ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ.",
      "The waw of the ḥāl; the lam is a jarr letter and the ya («me», Anas) is in the seat of jarr; the phrase hangs on an omitted predicate, placed first.", "Hâl vâvı; lâm cer harfi; yâ (Enes) bitişik zamir, mahallen mecrûr; câr-mecrûr öne alınmış mahzûf habere müteallik.", segments=[seg("وَ", "wa", "conj"), seg("لِ", "li", "prep"), seg("ي", "pron-1s", "pron")]),
   ML("أَخٌ", "akh", note=(" — وَجُمْلَةُ الْمُبْتَدَأِ وَالْخَبَرِ فِي مَحَلِّ نَصْبٍ حَالٌ", "; the sentence is a ḥāl, in the seat of nasb", "; isim cümlesi hâl olarak mahallen mansûb")), A("صَغِيرٌ،", "saghir", "raf", ("أَخٌ", "brother", "ahun"))]),
 ("called Abū ʿUmayr;", "künyesi Ebû Umeyr'di;", [M("كُنْيَتُهُ", "kunya", enc="هُ", ref=("الْأَخِ", "the brother", "kardeş")), n_("أَبُو", "ab", "khabar", sign="5", mudaf=True, g=["five-nouns"], note=U.NAAT_RAF), I("عُمَيْرٍ،", "abu-umayr-boy", pos="propn")]),
 ("and the boy had a nughar", "çocuğun bir nugarı vardı,", [JF(("wa", "li"), "الصَّبِيِّ", "sabi-boy", U.KHM_FIRST), ML("نُغَرٌ", "nughar", note=(" — وَالْجُمْلَةُ مَعْطُوفَةٌ عَلَى «لِي أَخٌ»", "; the sentence is conjoined to «I had a brother»", "; cümle «lî ahun» cümlesine ma'tûftur"))]),
 ("that he used to play with.", "onunla oynardı.", [V("يَلْعَبُ", "laiba", BOY, k="u", cl=U.NAAT_RAF), JP("بِهِ.", "هِ", H("يَلْعَبُ", "play"), BIRD)]),
 ("The nughar is a small bird.", "Nugar küçük bir kuştur.", [M("النُّغَرُ", "nughar"), K("طَائِرٌ", "tair"), A("صَغِيرٌ.", "saghir", "raf", ("طَائِرٌ", "a bird", "tâirun"))]),
 ("Then the bird died.", "Sonra kuş öldü.", [U.THUMMA(), V("مَاتَ", "mata-die"), F("الطَّائِرُ.", "tair")]),
 ("The Prophet (peace and blessings be upon him) came in and saw that the boy was sad.", "Peygamber (sallallâhu aleyhi ve sellem) içeri girdi ve çocuğu üzgün gördü.",
  [V("دَخَلَ", "dakhala"), N("fail"), V("رَأَى", "raa", NABI, pre="wa"), O("الصَّبِيَّ", "sabi-boy"), n_("حَزِينًا.", "hazin", "hal")]),
 ("He asked: «What is the matter with him?»", "«Nesi var?» diye sordu.", [Q(NABI, pre="fa"), FROM("hadith-muallim-abu-umayr", "مَا", 2, {1: "؟"})]),
 ("They said: «His bird has died.»", "«Kuşu öldü» dediler.", [U.QALU(("أَهْلِ الْبَيْتِ", "the people of the house", "ev halkı")), V("مَاتَ", "mata-die", cl=MAQUL), F("طَائِرُهُ.", "tair", enc="هُ", ref=BOY)]),
 ("So he said: «O Abū ʿUmayr, what did the nughayr do?»", "Bunun üzerine ona: «Ey Ebû Umeyr, nugayr ne yaptı?» dedi.", [Q(NABI, pre="fa"), FROM("hadith-muallim-abu-umayr", "يَا", 6, {5: "؟"})]),
 ])

E["hadith-muallim-sahl-abu-rifaa"] = dict(snd=("رَوَاهُ مُسْلِمٌ فِي صَحِيحِهِ", "the report is in Muslim's Ṣaḥīḥ", "haber Müslim'in Sahîh'indedir"), ser=("فِي كَلَامِهِ عَلَى تَوَاضُعِ النَّبِيِّ ﷺ لِلْمُتَعَلِّمِ وَالسَّائِلِ", "where he speaks of the humility of the Prophet ﷺ towards the learner and the asker", "Peygamber ﷺ'in öğrenene ve sorana karşı tevazuunu anlattığı yerdedir"),
 here={"rijl": ("a leg, a foot; pl. أَرْجُل", "ayak, bacak; ç. أَرْجُل")},
 book=U._k.BOOK["muslim"], where=("رَقْمِ ٨٧٦، ج ٢ ص ٥٩٧", "no. 876, 2:597", "no. 876, 2:597"),
 title={"ar": "أَبُو رِفَاعَةَ وَالْكُرْسِيُّ", "en": "Abū Rifāʿa and the Chair", "tr": "Ebû Rifâa ve Kürsü"},
 sub={"ar": "تَرَكَ النَّبِيُّ ﷺ خُطْبَتَهُ لِيُعَلِّمَ رَجُلًا وَاحِدًا", "en": "The Prophet ﷺ left his sermon to teach one man", "tr": "Peygamber ﷺ tek bir adama öğretmek için hutbesini bıraktı"},
 changed=("Abū Rifāʿa says «I» where the report has him say «a man»; the words are easier; «a chair was brought» and «of what God had taught him» are the report's own words. What he was taught is not told, because the report does not tell it.",
          "Ebû Rifâa, haberde kendinden «bir adam» diye söz eder; burada «ben» der; kelimeler kolaylaştırıldı; «bir kürsü getirildi» ve «Allah'ın ona öğrettiklerinden» haberin kendi sözleridir. Ona ne öğretildiği söylenmedi, çünkü haber de söylemez."),
 S=[
 ("Abū Rifāʿa said: I came to the Prophet (peace and blessings be upon him) while he was giving the sermon.", "Ebû Rifâa dedi ki: Peygamber'e (sallallâhu aleyhi ve sellem) geldim; hutbe okuyordu.",
  [Q(), n_("أَبُو", "ab", "fail", sign="5", mudaf=True, g=["five-nouns"]), n_("رِفَاعَةَ:", "abu-rifaa", "mi", pos="propn", dipt="tanith"), V("جِئْتُ", "jaa", "-", k="mtu", cl=MAQUL), PREPT("إِلَى", "ila", H("جِئْتُ", "came")), N("majr"),
   U.HUWA("وَهُوَ", pre=("wa-hal",), ref=NABI, extra=U.HAL_WAW), V("يَخْطُبُ.", "khataba-sermon", NABI, k="u", cl=U.KH_MUBT)]),
 ("I said: «Messenger of God, I am a stranger.", "«Ey Allah'ın Elçisi, ben yabancı bir adamım» dedim.", [QULTU("fa"), YA_RASUL("،"), P("أَنَا", "ana", AR, note=MQ), K("رَجُلٌ", "rajul"), A("غَرِيبٌ.", "gharib-stranger", "raf", ("رَجُلٌ", "a man", "racülün"))]),
 ("I have come to ask about my religion.", "«Dinimi sormaya geldim.", [V("جِئْتُ", "jaa", "-", k="mtu"), V("أَسْأَلُ", "saala", AR, k="u", hid="أَنَا", cl=U.HALCL), J("عَنْ", "دِينِي.", "din", H("أَسْأَلُ", "ask"), sign="ya", enc="ي", ref=AR)]),
 ("I do not know what my religion is.»", "Dinimin ne olduğunu bilmiyorum.»", [U.LA_NAFIYA(), V("أَعْرِفُ", "arafa", AR, k="u", hid="أَنَا"), MA_Q(("مُبْتَدَأٌ، وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَفْعُولُ «أَعْرِفُ»", "the mubtadaʾ; the question is the object of «know», in the seat of nasb", "mübtedâ; soru cümlesi «a'rifü»nün mef'ûlü, mahallen mansûb")), K("دِينِي.", "din", sign="ya", enc="ي", ref=AR)]),
 ("The Prophet (peace and blessings be upon him) left his sermon and came to me.", "Peygamber (sallallâhu aleyhi ve sellem) hutbesini bıraktı ve bana geldi.",
  [V("تَرَكَ", "taraka", pre="fa"), N("fail"), O("خُطْبَتَهُ", "khutba", enc="هُ", ref=NABI), V("جَاءَ", "jaa", NABI, pre="wa"), ILAYYA(H("جَاءَ", "came"), AR, ".")]),
 ("A chair was brought.", "Bir kürsü getirildi.", [FROM("hadith-muallim-abu-rifaa-wa-al-kursi", "فَأُتِيَ", 2, {1: "."})]),
 ("I thought its legs were iron.", "Ayaklarını demir sandım.", [V("ظَنَنْتُ", "zanna", "-", k="mtu", g=["mafulayn"]), O("أَرْجُلَهُ", "rijl", enc="هُ", ref=CHAIR, g=["jam-taksir"], note=(" — وَهُوَ الْمَفْعُولُ الْأَوَّلُ", "; this is the first object", "; birinci mef'ûldür")), n_("حَدِيدًا.", "hadid", "maful2")]),
 ("The Prophet (peace and blessings be upon him) sat on the chair", "Peygamber (sallallâhu aleyhi ve sellem) kürsüye oturdu", [V("جَلَسَ", "jalasa", pre="fa"), N("fail"), J("عَلَى", "الْكُرْسِيِّ", "kursi", H("جَلَسَ", "sat"))]),
 ("and taught me of what God had taught him.", "ve Allah'ın ona öğrettiklerinden bana öğretti.", [V("عَلَّمَنِي", "allama", NABI, pre="wa", enc="نِي", encref=AR, note=WIQAYA), FROM("hadith-muallim-abu-rifaa-wa-al-kursi", "مِمَّا", 3, {2: "."}, sub=(("«يُعَلِّمُ»", "«عَلَّمَ»"), ("«teach»", "«taught»"), ("«yuallimü»ye", "«alleme»ye")))]),
 ("Then he went back to his sermon and completed it.", "Sonra hutbesine döndü ve onu tamamladı.", [U.THUMMA(), V("رَجَعَ", "rajaa", NABI), J("إِلَى", "خُطْبَتِهِ", "khutba", H("رَجَعَ", "went back"), enc="هِ", ref=NABI), V("أَتَمَّهَا.", "atamma", NABI, k="m", pre="wa", enc="هَا", encref=SERMON)]),
 ])

E["hadith-muallim-sahl-al-nakhla"] = dict(snd=("مُتَّفَقٌ عَلَيْهِ (الْبُخَارِيُّ ١٣١، مُسْلِمٌ ٢٨١١)", "agreed upon (al-Bukhārī 131, Muslim 2811)", "müttefekun aleyh (Buhârî 131, Müslim 2811)"), ser=("تَحْتَ عُنْوَانِ «سُؤَالُهُ ﷺ أَصْحَابَهُ لِيَكْشِفَ ذَكَاءَهُمْ وَمَعْرِفَتَهُمْ»", "under «His asking his Companions, to bring out their cleverness and their knowledge»", "«Zekâlarını ve bilgilerini ortaya çıkarmak için ashabına soru sorması» başlığı altındadır"),
 here={"layta": ("if only! would that …!", "keşke!"), "sual": ("a question", "soru"), "sahra": ("a desert", "çöl"), "fakkara": ("to think", "düşünmek")},
 book=U._k.BOOK["bukhari"], where=("رَقْمِ ١٣١، ج ١ ص ٣٨", "no. 131, 1:38", "no. 131, 1:38"),
 title={"ar": "مَا هَذِهِ الشَّجَرَةُ؟", "en": "What Is This Tree?", "tr": "Bu Ağaç Nedir?"},
 sub={"ar": "سُؤَالٌ عَنْ شَجَرَةٍ لَا يَسْقُطُ وَرَقُهَا", "en": "A riddle about a tree whose leaves do not fall", "tr": "Yaprağı düşmeyen bir ağaç bilmecesi"},
 changed=("the narrator's sentences are simpler; ʿUmar's answer to his son is put in easier words, and its sense is kept.",
          "anlatanın cümleleri sadeleştirildi; Ömer'in oğluna verdiği cevap, anlamı korunarak daha kolay kelimelerle söylendi."),
 S=[
 ("ʿAbd Allāh ibn ʿUmar said:", "Abdullah b. Ömer dedi ki:", [Q(), n_("عَبْدُ", "abd", "fail", mudaf=True), U.ALLAH_MI(), U.BN("raf", IU), n_("عُمَرَ:", "umar", "mi", pos="propn", dipt="adl")]),
 ("The Prophet (peace and blessings be upon him) asked us a question.", "Peygamber (sallallâhu aleyhi ve sellem) bize bir soru sordu.", [V("سَأَلَنَا", "saala", None, enc="نَا", encref=IUS, g=["mafulayn"]), N("fail"), n_("سُؤَالًا.", "sual", "mm")]),
 ("He said: «Among the trees there is a tree whose leaves do not fall.", "Dedi ki: «Ağaçlar içinde bir ağaç vardır ki yaprağı düşmez;", [Q(NABI), FROM("hadith-muallim-al-nakhla", "إِنَّ", 7)]),
 ("It is the likeness of the Muslim. Tell me: what is it?»", "o, Müslümanın benzeridir. Söyleyin bana, o nedir?»", [FROM("hadith-muallim-al-nakhla", "وَهِيَ", 6)]),
 ("The people thought of the trees of the desert.", "İnsanlar çöl ağaçlarını düşündü.", [V("فَكَّرَ", "fakkara", pre="fa"), F("النَّاسُ", "nas"), J("فِي", "شَجَرِ", "shajar", H("فَكَّرَ", "thought"), mudaf=True), I("الصَّحْرَاءِ.", "sahra")]),
 ("I said to myself: It is the palm.", "Ben içimden: O, hurma ağacıdır, dedim.", [V("قُلْتُ", "qala", "-", k="mtu", pre="wa", cl=QALA_W), J("فِي", "نَفْسِي:", "nafs", H("قُلْتُ", "said"), sign="ya", enc="ي", ref=IU), P("هِيَ", "hiya", TREE, note=MQ), K("النَّخْلَةُ.", "nakhla")]),
 ("But I was shy and said nothing.", "Ama utandım ve bir şey söylemedim.", [U.LAKINNI(), V("اسْتَحْيَيْتُ", "istahya", "-", k="mtu", cl=U.KH_LAKIN), MN("wa"), V("قُلْتُ", "qala", "-", k="mtu"), O("شَيْئًا.", "shay")]),
 ("The people said: «Messenger of God, tell us what it is.»", "İnsanlar: «Ey Allah'ın Elçisi, onu bize söyle» dedi.", [Q(), F("النَّاسُ:", "nas"), YA_RASUL("،"), FROM("hadith-muallim-al-nakhla", "أَخْبِرْنَا", 2, {1: "."})]),
 ("He said: «It is the palm.»", "O da: «O, hurma ağacıdır» dedi.", [Q(NABI, pre="fa"), P("هِيَ", "hiya", TREE, note=MQ), K("النَّخْلَةُ.", "nakhla")]),
 ("Then I told my father what I had said to myself.", "Sonra içimden söylediğimi babama anlattım.", [U.THUMMA(), V("أَخْبَرْتُ", "akhbara", "-", k="mtu"), n_("أَبِي", "ab", "maful", sign="ya", enc="ي", ref=IU), 
   PART("بِمَا", "bi", "الْبَاءُ حَرْفُ جَرٍّ، وَ«مَا» اسْمٌ مَوْصُولٌ مَبْنِيٌّ عَلَى السُّكُونِ فِي مَحَلِّ جَرٍّ، وَالْجَارُّ وَالْمَجْرُورُ مُتَعَلِّقَانِ بِـ«أَخْبَرْتُ».", "The ba is a jarr letter, and مَا «what» a relative noun, built, in the seat of jarr; the phrase hangs on «told».", "Bâ cer harfi; «mâ» ism-i mevsûl, mebnî, mahallen mecrûr; câr-mecrûr «ahbertü»ye müteallik.", ["huruf-jarr", "ism-mawsul"], pos="prep"),
   V("قُلْتُ", "qala", "-", k="mtu", cl=U.SILA_), J("فِي", "نَفْسِي.", "nafs", H("قُلْتُ", "said"), sign="ya", enc="ي", ref=IU)]),
 ("My father said: «If only you had said it!", "Babam: «Keşke onu söyleseydin!", [Q(pre="fa"), n_("أَبِي:", "ab", "fail", sign="ya", enc="ي", ref=IU),
   tok("لَيْتَكَ", "layta", "part", ["inna-wa-akhawatuha", "al-bariz-al-muttasil"], "حَرْفُ تَمَنٍّ وَنَصْبٍ، وَالْكَافُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ نَصْبٍ اسْمُهَا، يَعُودُ عَلَى عَبْدِ اللَّهِ.", "لَيْتَ «if only», a sister of إِنَّ; the kaf «you» (ʿAbd Allāh) is its noun, in the seat of nasb.", "«Leyte» temennî ve nasb harfi; kâf (sen: Abdullah) ismi, mahallen mansûb.", segments=[seg("لَيْتَ", "layta", "part"), seg("كَ", "pron-2ms", "pron")]),
   V("قُلْتَهَا!", "qala", "-", k="mta", enc="هَا", encref=("كَلِمَةِ «النَّخْلَةِ»", "the word «the palm»", "«hurma» sözü"), cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ رَفْعٍ خَبَرُ «لَيْتَ»", "; the clause is the predicate of لَيْتَ, in the seat of raf'", "; cümle leyte'nin haberi olarak mahallen merfû"))]),
 ("That is dearer to me than such and such.»", "Bu bana şundan bundan daha sevimlidir» dedi.", [U.ISHARA_T("ذَلِكَ", "dhalika", "فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ", "in the seat of raf' as the mubtadaʾ", "mübtedâ olarak mahallen merfû", built="الْفَتْحِ", g=["mubtada-khabar"]),
   K("أَحَبُّ", "ahabb", dipt="wasf", g=["ism-tafdil", "mamnu-min-sarf"]), ILAYYA(HT("أَحَبُّ", "dearer"), DAD), PREPT("مِنْ", "min", HT("أَحَبُّ", "dearer")), KADHA_J(), KADHA_J(True)]),
 ])
E["hadith-muallim-sahl-muawiya"] = dict(snd=("رَوَاهُ مُسْلِمٌ فِي صَحِيحِهِ", "the report is in Muslim's Ṣaḥīḥ", "haber Müslim'in Sahîh'indedir"), ser=("فِي أَوَائِلِهِ، تَحْتَ عُنْوَانِ «إِثْبَاتُ السُّنَّةِ أَنَّ الرَّسُولَ ﷺ هَادٍ بَصِيرٌ»", "near its beginning, under «The Sunna's proof that the Messenger ﷺ is a clear-sighted guide»", "baş taraflarda, «Sünnetin, Resûl ﷺ'in basiretli bir yol gösterici olduğunu ispatı» başlığı altındadır"),
 here={"rijl": ("a leg, a foot; pl. أَرْجُل", "bacak, ayak; ç. أَرْجُل"), "nahara-rebuke": ("to scold", "azarlamak")},
 book=U._k.BOOK["muslim"], where=("رَقْمِ ٥٣٧، ج ١ ص ٣٨١–٣٨٢", "no. 537, 1:381–382", "no. 537, 1:381–382"),
 title={"ar": "مُعَلِّمٌ لَا يَنْهَرُ", "en": "A Teacher Who Does Not Scold", "tr": "Azarlamayan Öğretmen"},
 sub={"ar": "تَكَلَّمَ مُعَاوِيَةُ فِي الصَّلَاةِ، فَعَلَّمَهُ النَّبِيُّ ﷺ", "en": "Muʿāwiya spoke in the prayer, and the Prophet ﷺ taught him", "tr": "Muâviye namazda konuştu, Peygamber ﷺ ona öğretti"},
 changed=("the narrator's sentences are simpler; his cry «واثكل أمياه» is left out, and so are his closing words «or as God's Messenger said it», by which he says that he may not have kept every word; «their thighs» is «their legs»; his praise of his teacher is shorter (without his oath, and without «before him or after him») and stands at the end, after the teaching.",
          "anlatanın cümleleri sadeleştirildi; «واثكل أمياه» nidâsı çıkarıldı; sözün sonundaki «yahut Allah'ın Elçisi nasıl dediyse öyle» kaydı da alınmadı (râvi bununla, her kelimeyi aynen aktaramamış olabileceğini söyler); «uylukları» yerine «bacakları» denildi; öğretmenini övdüğü söz kısaltıldı (yemini ve «ondan önce de sonra da» kaydı yok) ve öğretilenden sonraya, sona alındı."),
 S=[
 ("Muʿāwiya ibn al-Ḥakam said:", "Muâviye b. el-Hakem dedi ki:", [Q(), F("مُعَاوِيَةُ", "muawiya-al-sulami", pos="propn", dipt="tanith"), U.BN("raf", MU), I("الْحَكَمِ:", "al-hakam-name", pos="propn")]),
 ("I was praying with the Prophet (peace and blessings be upon him).", "Peygamber (sallallâhu aleyhi ve sellem) ile namaz kılıyordum.", [KN("كُنْتُ", "mtu", cl=MAQUL), V("أُصَلِّي", "salla", MU, k="uy", hid="أَنَا", cl=U.KH_KANA), Z("مَعَ", "maa", H("أُصَلِّي", "praying")), N("mi", ".")]),
 ("A man sneezed.", "Bir adam aksırdı.", [V("عَطَسَ", "atasa", pre="fa"), F("رَجُلٌ.", "rajul")]),
 ("I said to him: «God have mercy on you!»", "Ona: «Allah sana rahmet etsin!» dedim.", [V("قُلْتُ", "qala", "-", k="mtu", pre="fa", cl=QALA_W), JP("لَهُ:", "هُ", H("قُلْتُ", "said"), MAN), FROM("hadith-muallim-muawiya-al-sulami", "يَرْحَمُكَ", 2, {1: "!"})]),
 ("The people looked at me.", "İnsanlar bana baktı.", [V("نَظَرَ", "nazara", pre="fa"), F("النَّاسُ", "nas"), ILAYYA(H("نَظَرَ", "looked"), MU, ".")]),
 ("I said: «Why are you looking at me?»", "«Niçin bana bakıyorsunuz?» dedim.", [QULTU(), LIMADHA(), V("تَنْظُرُونَ", "nazara", "-", k="u5", g=["afal-khamsa"], cl=MAQUL), ILAYYA(H("تَنْظُرُونَ", "look"), MU, "؟")]),
 ("They struck their legs with their hands.", "Elleriyle bacaklarına vurdular.", [V("ضَرَبُوا", "daraba", "-", k="mw", pre="fa"), JF("bi", "أَيْدِيهِمْ", "yad", H("ضَرَبُوا", "struck"), sign="manqy", enc="هِمْ", ref=PPL, g=["jam-taksir"]), J("عَلَى", "أَرْجُلِهِمْ.", "rijl", H("ضَرَبُوا", "struck"), enc="هِمْ", ref=PPL, g=["jam-taksir"])]),
 ("They wanted me to be silent, so I was silent.", "Susmamı istiyorlardı; ben de sustum.", [V("أَرَادُوا", "arada", "-", k="mw"), U.AN_M(("فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ لِـ«أَرَادُوا»", "the object of «wanted», in the seat of nasb", "«erâdû»nun mef'ûlün bihi, mahallen mansûb")), V("أَسْكُتَ،", "sakata", MU, k="us", hid="أَنَا"), V("سَكَتُّ.", "sakata", "-", k="mtu", pre="fa")]),
 ("When the Prophet (peace and blessings be upon him) had prayed, he taught me.", "Peygamber (sallallâhu aleyhi ve sellem) namazı bitirince bana öğretti.", [U.LAMMA(pre=("wa",)), V("صَلَّى", "salla", None, k="ma", cl=U.JARR_LAMMA), N("fail", "،"), V("عَلَّمَنِي.", "allama", NABI, enc="نِي", encref=MU, note=WIQAYA, cl=U.JAWAB_LAMMA)]),
 ("He did not scold me, he did not strike me, he did not insult me.", "Beni azarlamadı, dövmedi, bana sövmedi.", [MN(), V("نَهَرَنِي", "nahara-rebuke", NABI, enc="نِي", encref=MU, note=WIQAYA), U.WALA(), V("ضَرَبَنِي", "daraba", NABI, enc="نِي", encref=MU, note=WIQAYA, cl=U.ATF_CL), U.WALA(), V("شَتَمَنِي.", "shatama", NABI, enc="نِي", encref=MU, note=WIQAYA, cl=U.ATF_CL)]),
 ("He said: «In this prayer nothing of people's talk is right;", "Dedi ki: «Bu namazda insan sözünden hiçbir şey uygun değildir;", [Q(NABI), FROM("hadith-muallim-muawiya-al-sulami", "إِنَّ", 10)]),
 ("it is only glorifying God, saying «God is most great», and reciting the Qurʾan.»", "o ancak tesbih, tekbir ve Kur'an okumaktır.»", [FROM("hadith-muallim-muawiya-al-sulami", "إِنَّمَا", 6)]),
 ("I have never seen a teacher better than he!", "Ondan daha güzel bir öğretmen görmedim!", [MN(), V("رَأَيْتُ", "raa", "-", k="mtu"), O("مُعَلِّمًا", "muallim"), A("أَحْسَنَ", "ahsan", "nasb", ("مُعَلِّمًا", "a teacher", "muallimen"), dipt="wasf", g=["ism-tafdil", "mamnu-min-sarf"]), JP("مِنْهُ!", "هُ", HT("أَحْسَنَ", "better"), NABI)]),
 ])

# the words of the Prophet ﷺ, as they must stand — each is looked for in the received package and in the retelling
SAID = {"hadith-muallim-sahl-abu-umayr": ["مَا شَأْنُهُ", "يَا أَبَا عُمَيْرٍ مَا فَعَلَ النُّغَيْرُ"], "hadith-muallim-sahl-abu-rifaa": [],
        "hadith-muallim-sahl-al-nakhla": ["إِنَّ مِنَ الشَّجَرِ شَجَرَةً لَا يَسْقُطُ وَرَقُهَا وَهِيَ مَثَلُ الْمُسْلِمِ حَدِّثُونِي مَا هِيَ", "هِيَ النَّخْلَةُ"],
        "hadith-muallim-sahl-muawiya": ["إِنَّ هَذِهِ الصَّلَاةَ لَا يَصْلُحُ فِيهَا شَيْءٌ مِنْ كَلَامِ النَّاسِ إِنَّمَا هُوَ التَّسْبِيحُ وَالتَّكْبِيرُ وَقِرَاءَةُ الْقُرْآنِ"]}
def words(slug): return " ".join(t["surface"]["full"] for f in sorted((U.ROOT / "content/samples" / slug / "chapters").glob("*.json")) for x in json.loads(f.read_text(encoding="utf-8"))["sentences"] for t in x["tokens"])
if __name__ == "__main__":
    from qissa_core.rule_extractor.shawahid import locked_hit
    for slug in U.SAHL494:
        if len(sys.argv) > 1 and slug not in sys.argv[1:]: continue
        e, asl = E[slug], U.LIST494["received"][slug]; at = json.loads((U.ROOT / "content/samples" / asl / "manifest.json").read_text(encoding="utf-8"))["title"]
        S = U.word494([SEN(k, en, tr, flat(ts)) for k, (en, tr, ts) in enumerate(e["S"], 1)])
        w = [U.DIA_.sub("", t["surface"]["full"]) for x in S for t in x["tokens"]]
        assert not locked_hit(w), ("the wall of the locked hadith test", slug)
        g = json.loads((U.ROOT / "content/samples" / asl / "glossary.json").read_text(encoding="utf-8"))["entries"]
        used = {t["lex"] for x in S for t in x["tokens"]} | {y["lex"] for x in S for t in x["tokens"] for y in t.get("segments", [])}
        here = {k: (v["gloss"]["en"], v["gloss"]["tr"]) for k, v in g.items() if k in used and k not in U.OWN494}
        here.update(e.get("here", {}))
        m = manifest377(slug, 2, e["title"], e["sub"], e["where"], e["changed"], book=e["book"], quote=TALIM if SAID[slug] else NO_TALIM, extra=U.ADD(U.SOUND(*e["snd"]), U.SERIES(*e["ser"]),
            (f"وَالْخَبَرُ بِلَفْظِهِ عَلَى الرَّفِّ نَفْسِهِ: «{at["ar"]}». ", f"The RECEIVED text stands on the same shelf: «{at["en"]}». ", f"Hadisin LAFZI aynı raftadır: «{at["tr"]}». ")))
        finish377(slug, [e["title"]], [S], e.get("new", {}), m, here)
        for q in SAID[slug]: assert q in words(slug) and q in words(asl), ("the received words of the Prophet", slug, q)
