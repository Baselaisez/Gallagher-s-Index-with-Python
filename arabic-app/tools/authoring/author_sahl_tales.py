"""Author the single tales of the beginners' shelf — content/samples/sahl-*: fourteen RETELLINGS in our own simple words (v376-STO, stage two).

After Ibn al-Muqaffaʿ's Kalīla wa-Dimna (26537), al-Maydānī's Majmaʿ al-amthāl (12929) and Ibn al-Jawzī's al-Adhkiyāʾ (6938) and Akhbār al-Ḥamqā (11068);
the page of every tale stands in its attribution, with what we changed. Where a few words ARE the book's they are taken, with their own lines, from the
received package on the shelf (FROM) and named in the attribution. Plan: research/beginner-shelf-plan-2026-12-23.md.
Run: python3 tools/authoring/author_sahl_tales.py [slug …]
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from retellings377_common import *

KD = ("«كَلِيلَةُ وَدِمْنَةُ» لِعَبْدِ اللَّهِ بْنِ الْمُقَفَّعِ (ت ١٤٢ هـ) (الشَّامِلَةُ ٢٦٥٣٧)", "«Kalīla wa-Dimna» by ʿAbd Allāh ibn al-Muqaffaʿ (d. 142 AH) (Shamela book 26537)", "Abdullah b. el-Mukaffa'nın (ö. 142) «Kelîle ve Dimne» adlı eseri (Şâmile kitap 26537)")
MY = ("«مَجْمَعُ الْأَمْثَالِ» لِأَبِي الْفَضْلِ الْمَيْدَانِيِّ (ت ٥١٨ هـ) (الشَّامِلَةُ ١٢٩٢٩)", "«Majmaʿ al-amthāl» by Abū al-Faḍl al-Maydānī (d. 518 AH) (Shamela book 12929)", "Ebü'l-Fazl el-Meydânî'nin (ö. 518) «Mecmau'l-emsâl» adlı eseri (Şâmile kitap 12929)")
AD = ("«كِتَابُ الْأَذْكِيَاءِ» لِأَبِي الْفَرَجِ ابْنِ الْجَوْزِيِّ (ت ٥٩٧ هـ) (الشَّامِلَةُ ٦٩٣٨)", "«Kitāb al-Adhkiyāʾ» by Abū al-Faraj Ibn al-Jawzī (d. 597 AH) (Shamela book 6938)", "Ebü'l-Ferec İbnü'l-Cevzî'nin (ö. 597) «Kitâbü'l-Ezkiyâ» adlı eseri (Şâmile kitap 6938)")
HQ = ("«أَخْبَارُ الْحَمْقَى وَالْمُغَفَّلِينَ» لِأَبِي الْفَرَجِ ابْنِ الْجَوْزِيِّ (ت ٥٩٧ هـ) (الشَّامِلَةُ ١١٠٦٨)", "«Akhbār al-Ḥamqā wa-al-mughaffalīn» by Abū al-Faraj Ibn al-Jawzī (d. 597 AH) (Shamela book 11068)", "Ebü'l-Ferec İbnü'l-Cevzî'nin (ö. 597) «Ahbârü'l-hamkâ ve'l-mugaffelîn» adlı eseri (Şâmile kitap 11068)")
def W(ar, en, tr, sh_en): return ("ص " + ar, "p. " + en + " (Shamela p. " + sh_en + ")", "s. " + en + " (Şâmile s. " + sh_en + ")")
def BOOKS(*ws):
    """the words that are the book's own"""
    q = "، ".join("«" + w + "»" for w in ws)
    return ("وَمِنْ لَفْظِ الْكِتَابِ: " + q + ". ", "THE BOOK'S OWN WORDS, kept: " + ", ".join("«" + w + "»" for w in ws) + ". ", "KİTABIN KENDİ SÖZLERİ, korundu: " + ", ".join("«" + w + "»" for w in ws) + ". ")
NAFSIHI = lambda ref, p=":": J("فِي", "نَفْسِهِ" + p, "nafs", H("قَالَ", "said"), enc="هِ", ref=ref)
NAFS_G = {"nafs": ("self (فِي نَفْسِهِ: to himself)", "kendi, nefis (فِي نَفْسِهِ: içinden)")}
def fix_(t, *subs):
    for a, b in subs:
        assert any(a in t["irab"][l] for l in t["irab"]), (a, t["irab"])
        for l in t["irab"]: t["irab"][l] = t["irab"][l].replace(a, b)
    return t
def _end(t, ar, en, tr):
    for l, x in (("ar", ar), ("en", en), ("tr", tr)): t["irab"][l] = t["irab"][l].rstrip(".") + x + "."
    return t
def HALIYA(t):
    """the waw of the ḥāl clause"""
    fix_(t, ("الْوَاوُ عَاطِفَةٌ", "الْوَاوُ حَالِيَّةٌ"), ("The waw conjoins", "The waw opens a state («while»)"), ("«ve» + ", "«iken» (vâv-ı hâliyye) + "))
    return _end(t, " — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ حَالٌ", "; the clause is a ḥāl, in the seat of nasb", "; cümle hâldir, mahallen mansûb")
def ISTINAF(t): return fix_(t, ("الْوَاوُ عَاطِفَةٌ", "الْوَاوُ لِلِاسْتِئْنَافِ"), ("The waw conjoins", "The waw opens the speech"), ("«ve» + ", "«ve» (vâv-ı isti'nâf) + "))
def HADDUR(full, lex, **kw): return n_(full, lex, "khmh", **kw)
KU = lambda full, lex, enc=None, ref=None, ar="", pre=(): VERB(_w(full, pre)[0], lex, "amr", g=["mahmuz-verbs", "imperative-amr"], pre=(pre,) if isinstance(pre, str) else pre, p=_w(full, pre)[1], enc=enc, encref=ref, cl=MAQUL)
def ALA_T(full, lex): return None
E = {}
# ------------------------------------------------------------------------------------------------------------------------ 1
DOG = ("الْكَلْبِ", "the dog", "köpek")
E["sahl-al-kalb-wa-al-zill"] = dict(level=1, book=KD, where=W("٨٣", "83", "83", "75"),
 title={"ar": "الْكَلْبُ وَالظِّلُّ", "en": "The Dog and the Shadow", "tr": "Köpek ile Gölge"}, sub={"ar": "طَلَبَ عَظْمَيْنِ، فَمَا بَقِيَ لَهُ عَظْمٌ", "en": "He wanted two bones and kept none", "tr": "İki kemik istedi, biri de kalmadı"},
 changed=("in the book this is one sentence (a dog passing a river with a rib in its mouth sees its shadow in the water); the dog's words and the way home are ours.", "kitapta bu tek cümledir (ağzında kaburga ile nehirden geçen köpek gölgesini suda görür); köpeğin sözleri ve eve dönüş bize aittir."),
 S=[
 ("A dog found a bone and was glad.", "Bir köpek bir kemik buldu ve sevindi.", [V("وَجَدَ", "wajada"), F("كَلْبٌ", "kalb"), O("عَظْمًا،", "azm"), V("فَرِحَ.", "fariha", DOG, pre="fa")]),
 ("He took the bone and walked to his house.", "Kemiği aldı ve evine doğru yürüdü.", [V("أَخَذَ", "akhadha", DOG), O("الْعَظْمَ،", "azm"), V("مَشَى", "masha", DOG, pre="wa"), J("إِلَى", "بَيْتِهِ.", "bayt", H("مَشَى", "walked"), enc="هِ", ref=DOG)]),
 ("On the way was a river.", "Yolda bir nehir vardı.", [J("فِي", "الطَّرِيقِ", "tariq", HKM, pre="wa"), ML("نَهْرٌ.", "nahr")]),
 ("The dog looked into the water and saw a dog in it!", "Köpek suya baktı ve içinde bir köpek gördü!", [V("نَظَرَ", "nazara"), F("الْكَلْبُ", "kalb"), J("فِي", "الْمَاءِ،", "ma-water", H("نَظَرَ", "looked")), V("رَأَى", "raa", DOG, pre="fa"), JP("فِيهِ", "هِ", H("رَأَى", "saw"), ("الْمَاءِ", "the water", "su")), O("كَلْبًا!", "kalb")]),
 ("And in that dog's mouth was a big bone!", "O köpeğin ağzında da büyük bir kemik vardı!", [J("فِي", "فَمِ", "fam", HKM, pre="wa", mudaf=True), I("الْكَلْبِ", "kalb"), ML("عَظْمٌ", "azm"), A("كَبِيرٌ!", "kabir", "raf", ("عَظْمٌ", "a bone", "kemik"))]),
 ("The dog said to himself: I want that bone!", "Köpek içinden dedi ki: Ben o kemiği istiyorum!", [Q(), F("الْكَلْبُ", "kalb"), NAFSIHI(DOG), P("أَنَا", "ana", DOG, note=MAQ()), V("أُرِيدُ", "arada", DOG, k="u", hid="أَنَا", cl=KH_MUB_CL), O("الْعَظْمَ!", "azm")]),
 ("He opened his mouth, and his bone fell into the water.", "Ağzını açtı, kemiği suya düştü.", [V("فَتَحَ", "fataha", DOG), O("فَمَهُ،", "fam", enc="هُ", ref=DOG), V("سَقَطَ", "saqata", pre="fa"), F("عَظْمُهُ", "azm", enc="هُ", ref=DOG), J("فِي", "الْمَاءِ.", "ma-water", H("سَقَطَ", "fell"))]),
 ("He looked into the water and saw no bone.", "Suya baktı ve kemik görmedi.", [V("نَظَرَ", "nazara", DOG), J("فِي", "الْمَاءِ،", "ma-water", H("نَظَرَ", "looked")), MN(pre="fa"), V("رَأَى", "raa", DOG), O("عَظْمًا.", "azm")]),
 ("That was his shadow!", "O, kendi gölgesiydi!", [KANA("كَانَ", ism=("هُوَ", ("مَا رَآهُ", "what he saw", "gördüğü şey"))), n_("ظِلَّهُ!", "zill", "khk", enc="هُ", ref=DOG)]),
 ("And the dog went back to his house hungry.", "Köpek evine aç döndü.", [V("رَجَعَ", "rajaa", pre="wa"), F("الْكَلْبُ", "kalb"), J("إِلَى", "بَيْتِهِ", "bayt", H("رَجَعَ", "went back"), enc="هِ", ref=DOG), n_("جَائِعًا.", "jai", "hal")]),
 ])
# ------------------------------------------------------------------------------------------------------------------------ 2
BOY = ("الْوَلَدِ", "the boy", "çocuk"); FOLK = ("الْقَوْمِ", "the people", "topluluk")
E["sahl-al-sabi-wa-al-taam"] = dict(level=1, book=AD, where=W("٢٠٣", "203", "203", "199"),
 title={"ar": "الْوَلَدُ وَالطَّعَامُ", "en": "The Boy and the Hot Food", "tr": "Çocuk ile Sıcak Yemek"}, sub={"ar": "لِمَاذَا بَكَى الْوَلَدُ؟", "en": "Why did the boy cry?", "tr": "Çocuk niçin ağladı?"},
 changed=("the last two lines (they laughed and waited for him) are ours. The received tale stands on the shelf in the book's words: «adhkiya-al-sabi-wa-al-taam».", "son iki satır (güldüler ve onu beklediler) bize aittir. Hikâyenin kitaptaki lafzı da raftadır: «adhkiya-al-sabi-wa-al-taam»."),
 S=[
 ("A boy sat with some people at the food.", "Bir çocuk, bir toplulukla yemeğe oturdu.", [V("جَلَسَ", "jalasa"), F("وَلَدٌ", "walad"), Z("مَعَ", "maa", H("جَلَسَ", "sat")), I("قَوْمٍ", "qawm"), J("إِلَى", "الطَّعَامِ.", "taam", H("جَلَسَ", "sat"))]),
 ("The people ate, and the boy cried.", "Topluluk yedi, çocuk ise ağladı.", [V("أَكَلَ", "akala"), F("الْقَوْمُ،", "qawm"), V("بَكَى", "baka", pre="wa", doer=None), F("الْوَلَدُ.", "walad")]),
 ("They said: Why are you crying?", "Dediler ki: Niçin ağlıyorsun?", [QALU(FOLK), LIMADHA(), V("تَبْكِي؟", "baka", BOY, k="uy", hid="أَنْتَ", cl=MAQUL)]),
 ("The boy said: The food is hot!", "Çocuk dedi ki: Yemek sıcak!", [Q(), F("الْوَلَدُ:", "walad"), M("الطَّعَامُ", "taam", note=MAQ()), K("حَارٌّ!", "harr-hot")]),
 ("They said: Leave the food an hour.", "Dediler ki: Yemeği bir süre bırak.", [QALU(FOLK), V("اتْرُكِ", "taraka", "-", k="amr", cl=MAQUL, note=("، وَكُسِرَ آخِرُهُ لِالْتِقَاءِ السَّاكِنَيْنِ", "; its end takes a kasra because two quiescents meet", "; iki sâkin karşılaştığı için sonu kesrelendi")), O("الطَّعَامَ", "taam"), Z("سَاعَةً.", "saa-hour", H("اتْرُكْ", "leave"), mudaf=False)]),
 ("The boy said: And you do not leave the food!", "Çocuk dedi ki: Siz ise yemeği bırakmıyorsunuz!", [Q(), F("الْوَلَدُ:", "walad"), ISTINAF(P("أَنْتُمْ", "antum", FOLK, pre="wa", note=MAQ())), LA_NAFIYA(), V("تَتْرُكُونَ", "taraka", "-", k="u5", g=["afal-khamsa"], cl=KH_MUB_CL), O("الطَّعَامَ!", "taam")]),
 ("The people laughed and left the food an hour.", "Topluluk güldü ve yemeği bir süre bıraktı.", [V("ضَحِكَ", "dahika"), F("الْقَوْمُ،", "qawm"), V("تَرَكُوا", "taraka", "-", pre="wa"), O("الطَّعَامَ", "taam"), Z("سَاعَةً.", "saa-hour", H("تَرَكُوا", "left"), mudaf=False)]),
 ("Then they ate with the boy.", "Sonra çocukla birlikte yediler.", [THUMMA(), V("أَكَلُوا", "akala", "-"), Z("مَعَ", "maa", H("أَكَلُوا", "ate")), I("الْوَلَدِ.", "walad")]),
 ])
# ------------------------------------------------------------------------------------------------------------------------ 3
MAN = ("الرَّجُلِ", "the man", "adam"); THIEF = ("السَّارِقِ", "the thief", "hırsız")
E["sahl-al-naim-wa-al-liss"] = dict(level=1, book=KD, where=("ص ٦١–٦٢", "pp. 61–62 (Shamela pp. 53–54)", "s. 61–62 (Şâmile s. 53–54)"),
 title={"ar": "الرَّجُلُ وَالسَّارِقُ", "en": "The Man and the Thief", "tr": "Adam ile Hırsız"}, sub={"ar": "عَرَفْتُ، وَمَا عَمِلْتُ!", "en": "He knew — and did nothing", "tr": "Bildi, ama bir şey yapmadı"},
 changed=("in the book the man means to get up when the thief has finished, and sleep overcomes him: that plan is left out; the things the thief takes and the man's repeated words are ours; the closing image (knowledge is a tree and work its fruit) is the book's thought in our words.", "kitapta adam, hırsız işini bitirince kalkmayı düşünür, ama uykuya yenilir: bu tasarı anlatılmadı; hırsızın aldığı şeyler ve adamın tekrarlanan sözü bize aittir; sondaki benzetme (ilim ağaçtır, amel onun meyvesi) kitabın düşüncesidir, sözü bizimdir."),
 here={"amila": ("to do, to act", "yapmak, amel etmek"), "amal-work": ("work, a deed", "amel, iş"), "mal": ("money, property", "mal, para")},
 S=[
 ("A thief went into a house, and in the house was a man.", "Bir hırsız bir eve girdi; evde bir adam vardı.", [V("دَخَلَ", "dakhala"), F("سَارِقٌ", "sariq"), J("إِلَى", "بَيْتٍ،", "bayt", H("دَخَلَ", "went in")), J("فِي", "الْبَيْتِ", "bayt", HKM, pre="wa"), ML("رَجُلٌ.", "rajul")]),
 ("The man heard the voice and said: This is a thief!", "Adam sesi duydu ve dedi ki: Bu bir hırsız!", [V("سَمِعَ", "samia"), F("الرَّجُلُ", "rajul"), O("الصَّوْتَ،", "sawt"), Q(MAN, pre="wa"), D("mubt", note=MAQ()), K("سَارِقٌ!", "sariq")]),
 ("The thief took the garment. The man said: I know!", "Hırsız elbiseyi aldı. Adam dedi ki: Biliyorum!", [V("أَخَذَ", "akhadha"), F("السَّارِقُ", "sariq"), O("الثَّوْبَ.", "thawb"), Q(), F("الرَّجُلُ:", "rajul"), P("أَنَا", "ana", MAN, note=MAQ()), V("أَعْرِفُ!", "arafa", MAN, k="u", hid="أَنَا", cl=KH_MUB_CL)]),
 ("The thief took the money. The man said: I know!", "Hırsız parayı aldı. Adam dedi ki: Biliyorum!", [V("أَخَذَ", "akhadha"), F("السَّارِقُ", "sariq"), O("الْمَالَ.", "mal"), Q(), F("الرَّجُلُ:", "rajul"), P("أَنَا", "ana", MAN, note=MAQ()), V("أَعْرِفُ!", "arafa", MAN, k="u", hid="أَنَا", cl=KH_MUB_CL)]),
 ("Then the man slept, and the thief went out.", "Sonra adam uyudu, hırsız da çıktı.", [THUMMA(), V("نَامَ", "nama"), F("الرَّجُلُ،", "rajul"), V("خَرَجَ", "kharaja", pre="wa"), F("السَّارِقُ.", "sariq")]),
 ("In the morning the man found nothing in the house.", "Sabahleyin adam evde hiçbir şey bulamadı.", [J("فِي", "الصَّبَاحِ", "sabah", H("وَجَدَ", "found"), pre="wa"), MN(), V("وَجَدَ", "wajada"), F("الرَّجُلُ", "rajul"), J("فِي", "الْبَيْتِ", "bayt", H("وَجَدَ", "found")), O("شَيْئًا.", "shay")]),
 ("The man wept and said: I knew, and I did nothing!", "Adam ağladı ve dedi ki: Bildim, ama bir şey yapmadım!", [V("بَكَى", "baka", doer=None), F("الرَّجُلُ،", "rajul"), Q(MAN, pre="wa"), V("عَرَفْتُ،", "arafa", "-", k="mtu", cl=MAQUL), MN(pre="wa"), V("عَمِلْتُ", "amila", "-", k="mtu"), O("شَيْئًا!", "shay")]),
 ("Knowledge is a tree, and work is its fruit.", "İlim bir ağaçtır, amel ise onun meyvesidir.", [M("الْعِلْمُ", "ilm"), K("شَجَرَةٌ،", "shajara"), M("الْعَمَلُ", "amal-work", pre="wa"), K("ثَمَرُهَا.", "thamar", enc="هَا", ref=("الشَّجَرَةِ", "the tree", "ağaç"))]),
 ])
# ------------------------------------------------------------------------------------------------------------------------ 4
WOLF = ("الذِّئْبِ", "the wolf", "kurt"); GAZ = ("الْغَزَالِ", "the gazelle", "ceylan")
E["sahl-al-dhib-wa-al-qaws"] = dict(level=1, book=KD, where=W("١٨٧", "187", "187", "179"),
 title={"ar": "الذِّئْبُ وَالْقَوْسُ", "en": "The Wolf and the Bow", "tr": "Kurt ile Yay"}, sub={"ar": "الْيَوْمَ هَذَا، وَغَدًا اللَّحْمُ!", "en": "He saved the meat for tomorrow", "tr": "Eti yarına bıraktı"},
 changed=("the hunter and the boar who lie dead beside the gazelle in the book are left out; only the gazelle and the bow remain.", "kitapta ceylanın yanında ölü yatan avcı ile domuz anlatılmadı; yalnız ceylan ile yay kaldı."),
 here={"watar": ("a bowstring", "yay kirişi")},
 S=[
 ("A wolf went out to the forest, and he was hungry.", "Bir kurt ormana çıktı; açtı.", [V("خَرَجَ", "kharaja"), F("ذِئْبٌ", "dhib"), J("إِلَى", "الْغَابَةِ،", "ghaba-forest", H("خَرَجَ", "went out")), HALIYA(P("هُوَ", "huwa", WOLF, pre="wa")), K("جَائِعٌ.", "jai")]),
 ("He found a dead gazelle, and beside it a bow.", "Ölü bir ceylan buldu; yanında bir yay vardı.", [V("وَجَدَ", "wajada", WOLF), O("غَزَالًا", "ghazal"), A("مَيِّتًا،", "mayyit", "nasb", ("غَزَالًا", "a gazelle", "ceylan")), Z("عِنْدَهُ", "inda", HKM, pre="wa", mudaf=False, enc="هُ", ref=GAZ), ML("قَوْسٌ.", "qaws")]),
 ("The wolf said: This is much meat!", "Kurt dedi ki: Bu çok et!", [Q(), F("الذِّئْبُ:", "dhib"), D("mubt", note=MAQ()), K("لَحْمٌ", "lahm"), A("كَثِيرٌ!", "kathir", "raf", ("لَحْمٌ", "meat", "et"))]),
 ("Today I eat the bowstring, and tomorrow I eat the meat!", "Bugün kirişi yerim, yarın eti yerim!", [Z("الْيَوْمَ", "yawm", H("آكُلُ", "eat"), mudaf=False), V("آكُلُ", "akala", WOLF, k="u", hid="أَنَا"), O("الْوَتَرَ،", "watar"), Z("غَدًا", "ghadan", H("آكُلُ", "eat"), pre="wa", mudaf=False), V("آكُلُ", "akala", WOLF, k="u", hid="أَنَا"), O("اللَّحْمَ!", "lahm")]),
 ("The wolf ate the bowstring, and the bow struck him.", "Kurt kirişi yedi; yay ona vurdu.", [V("أَكَلَ", "akala"), F("الذِّئْبُ", "dhib"), O("الْوَتَرَ،", "watar"), V("ضَرَبَتْهُ", "daraba", pre="fa", enc="هُ", encref=WOLF), F("الْقَوْسُ.", "qaws")]),
 ("The wolf fell to the ground and died.", "Kurt yere düştü ve öldü.", [V("سَقَطَ", "saqata", pre="fa"), F("الذِّئْبُ", "dhib"), J("عَلَى", "الْأَرْضِ،", "ard", H("سَقَطَ", "fell")), V("مَاتَ.", "mata-die", WOLF, pre="wa")]),
 ("And tomorrow did not come!", "Yarın gelmedi!", [MN(pre="wa"), V("جَاءَ", "jaa"), F("الْغَدُ!", "ghad")]),
 ])
# ------------------------------------------------------------------------------------------------------------------------ 5
JU = ("جُحَا", "Juḥā", "Cuha"); CLOUD = ("السَّحَابَةِ", "the cloud", "bulut")
JUH = lambda full="جُحَا", role="fail": n_(full, "juha", role, "raf", pos="propn", sign="maq", dipt="adl")
E["sahl-juha-wa-al-sahaba"] = dict(level=1, book=HQ, where=W("٤٩", "49", "49", "37"),
 title={"ar": "جُحَا وَالسَّحَابَةُ", "en": "Juḥā and the Cloud", "tr": "Cuha ile Bulut"}, sub={"ar": "الْمَالُ تَحْتَ السَّحَابَةِ!", "en": "His money is under the cloud", "tr": "Parası bulutun altında"},
 changed=("in the book this is one sentence: Juḥā buried dirhams in a desert and made a cloud that shaded them the sign of the place; the morning after and his last words are ours.", "kitapta bu tek cümledir: Cuha çölde dirhem gömer ve üstündeki bulutu yerin işareti yapar; ertesi sabah ve son sözleri bize aittir."),
 here={"mal": ("money, property", "mal, para")},
 S=[
 ("Juḥā had money.", "Cuha'nın parası vardı.", [Z("عِنْدَ", "inda", HKM), fix_(n_("جُحَا", "juha", "mi", "jarr", pos="propn", sign="maq", dipt="adl"), ("بِالْفَتْحَةِ نِيَابَةً عَنِ الْكَسْرَةِ", "بِالْفَتْحَةِ الْمُقَدَّرَةِ عَلَى الْأَلِفِ نِيَابَةً عَنِ الْكَسْرَةِ")), ML("مَالٌ.", "mal")]),
 ("Juḥā went out to the desert and dug in the ground.", "Cuha çöle çıktı ve yeri kazdı.", [V("خَرَجَ", "kharaja"), JUH(), J("إِلَى", "الصَّحْرَاءِ،", "sahra", H("خَرَجَ", "went out")), V("حَفَرَ", "hafara", JU, pre="wa"), J("فِي", "الْأَرْضِ.", "ard", H("حَفَرَ", "dug"))]),
 ("He put the money in the ground.", "Parayı toprağa koydu.", [V("وَضَعَ", "wadaa", JU), O("الْمَالَ", "mal"), J("فِي", "الْأَرْضِ.", "ard", H("وَضَعَ", "put"))]),
 ("He looked at the sky and saw a big cloud.", "Gökyüzüne baktı ve büyük bir bulut gördü.", [V("نَظَرَ", "nazara", JU), J("إِلَى", "السَّمَاءِ،", "sama", H("نَظَرَ", "looked")), V("رَأَى", "raa", JU, pre="fa"), O("سَحَابَةً", "sahaba-cloud"), A("كَبِيرَةً.", "kabir", "nasb", ("سَحَابَةً", "a cloud", "bulut"))]),
 ("Juḥā said: The money is under the cloud!", "Cuha dedi ki: Para bulutun altında!", [Q(), JUH("جُحَا:"), M("الْمَالُ", "mal", note=MAQ()), Z("تَحْتَ", "tahta", HK), I("السَّحَابَةِ!", "sahaba-cloud")]),
 ("He went back to his house and slept.", "Evine döndü ve uyudu.", [V("رَجَعَ", "rajaa", JU), J("إِلَى", "بَيْتِهِ،", "bayt", H("رَجَعَ", "went back"), enc="هِ", ref=JU), V("نَامَ.", "nama", JU, pre="wa")]),
 ("In the morning he went out to the desert and looked at the sky.", "Sabahleyin çöle çıktı ve gökyüzüne baktı.", [J("فِي", "الصَّبَاحِ", "sabah", H("خَرَجَ", "went out"), pre="wa"), V("خَرَجَ", "kharaja", JU), J("إِلَى", "الصَّحْرَاءِ،", "sahra", H("خَرَجَ", "went out")), V("نَظَرَ", "nazara", JU, pre="wa"), J("إِلَى", "السَّمَاءِ.", "sama", H("نَظَرَ", "looked"))]),
 ("He did not find the cloud!", "Bulutu bulamadı!", [MN(), V("وَجَدَ", "wajada", JU), O("السَّحَابَةَ!", "sahaba-cloud")]),
 ("Juḥā said: The cloud went away — so where is my money?", "Cuha dedi ki: Bulut gitti; peki param nerede?", [Q(), JUH("جُحَا:"), V("ذَهَبَتِ", "dhahaba", cl=MAQUL), F("السَّحَابَةُ،", "sahaba-cloud"),
   ISTIF("أَيْنَ", "ayna", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ ظَرْفُ مَكَانٍ، مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ", "«Where?» — a question noun, built on fatḥa, an adverb of place; it hangs on an omitted predicate placed first", "«Nerede?» — soru ismi, fetha üzere mebnî, mekân zarfı; öne alınmış mahzûf habere müteallik", g=["maful-fih"], pre="fa"), ML("مَالِي؟", "mal", enc="ي", ref=JU, sign="ya")]),
 ])
# ------------------------------------------------------------------------------------------------------------------------ 6
WOM = ("امْرَأَةٍ", "a woman", "kadın"); TRA = ("التَّاجِرِ", "the merchant", "tüccar")
AYNA = lambda pre=(), cl=("", "", ""): ISTIF("أَيْنَ", "ayna", "اسْمُ اسْتِفْهَامٍ مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ ظَرْفُ مَكَانٍ، مُتَعَلِّقٌ بِمَحْذُوفٍ خَبَرٍ مُقَدَّمٍ" + cl[0], "«Where?» — a question noun, built on fatḥa, an adverb of place; it hangs on an omitted predicate placed first" + cl[1], "«Nerede?» — soru ismi, fetha üzere mebnî, mekân zarfı; öne alınmış mahzûf habere müteallik" + cl[2], g=["maful-fih"], pre=pre)
QMS = lambda: [JP("عَلَيْهِ", "هِ", HKM, BOY), ML("قَمِيصٌ", "qamis"), A("أَحْمَرُ!", "ahmar", "raf", ("قَمِيصٌ", "a shirt", "gömlek"), dipt="wasf")]
E["sahl-al-qamis-al-ahmar"] = dict(level=1, book=HQ, where=W("١٧٩", "179", "179", "167"),
 title={"ar": "الْقَمِيصُ الْأَحْمَرُ", "en": "The Red Shirt", "tr": "Kırmızı Gömlek"}, sub={"ar": "أَيْنَ وَلَدِي؟", "en": "Where is my boy?", "tr": "Oğlum nerede?"},
 changed=("in the book the man strikes the boy at the end and scolds him: that is left out, and the woman, the merchant and the boy's laugh and answer are ours. The received tale stands on the shelf: «hamqa-al-sabi-ala-atiqihi».", "kitapta adam sonunda çocuğa vurur ve onu azarlar: bu alınmadı; kadın, tüccar, çocuğun gülmesi ve cevabı bize aittir. Hikâyenin kitaptaki lafzı da raftadır: «hamqa-al-sabi-ala-atiqihi»."),
 S=[
 ("A man went out with his boy, and on the boy was a red shirt.", "Bir adam oğluyla çıktı; çocuğun üzerinde kırmızı bir gömlek vardı.", [V("خَرَجَ", "kharaja"), F("رَجُلٌ", "rajul"), Z("مَعَ", "maa", H("خَرَجَ", "went out")), I("وَلَدِهِ،", "walad", enc="هِ", ref=MAN), J("عَلَى", "الْوَلَدِ", "walad", HKM, pre="wa"), ML("قَمِيصٌ", "qamis"), A("أَحْمَرُ.", "ahmar", "raf", ("قَمِيصٌ", "a shirt", "gömlek"), dipt="wasf")]),
 ("The man carried the boy on his shoulder.", "Adam çocuğu omzunda taşıdı.", [V("حَمَلَ", "hamala"), F("الرَّجُلُ", "rajul"), O("الْوَلَدَ", "walad"), J("عَلَى", "عَاتِقِهِ.", "atiq-shoulder", H("حَمَلَ", "carried"), enc="هِ", ref=MAN)]),
 ("He walked and walked, and forgot the boy!", "Yürüdü, yürüdü ve çocuğu unuttu!", [V("مَشَى", "masha", MAN), V("مَشَى،", "masha", MAN, pre="wa"), V("نَسِيَ", "nasiya", MAN, pre="wa", k="m"), O("الْوَلَدَ!", "walad")]),
 ("He said to a woman: Where is my boy? On him is a red shirt!", "Bir kadına dedi ki: Oğlum nerede? Üzerinde kırmızı bir gömlek var!", [V("قَالَ", "qala", MAN, cl=QALA_W), JF("li", "امْرَأَةٍ:", "imraa", H("قَالَ", "said")), AYNA(cl=MAQUL_N), ML("وَلَدِي؟", "walad", enc="ي", ref=MAN, sign="ya")] + QMS()),
 ("He said to a merchant: Where is my boy? On him is a red shirt!", "Bir tüccara dedi ki: Oğlum nerede? Üzerinde kırmızı bir gömlek var!", [V("قَالَ", "qala", MAN, pre="wa", cl=QALA_W), JF("li", "تَاجِرٍ:", "tajir", H("قَالَ", "said")), AYNA(cl=MAQUL_N), ML("وَلَدِي؟", "walad", enc="ي", ref=MAN, sign="ya")] + QMS()),
 ("The merchant said: On your shoulder is a boy!", "Tüccar dedi ki: Omzunda bir çocuk var!", [Q(), F("التَّاجِرُ:", "tajir"), J("عَلَى", "عَاتِقِكَ", "atiq-shoulder", HKM, enc="كَ", ref=MAN), ML("وَلَدٌ!", "walad", note=MAQ())]),
 ("The man looked and found his boy.", "Adam baktı ve oğlunu buldu.", [V("نَظَرَ", "nazara"), F("الرَّجُلُ،", "rajul"), V("وَجَدَ", "wajada", MAN, pre="fa"), O("وَلَدَهُ.", "walad", enc="هُ", ref=MAN)]),
 ("The boy laughed and said: I am with you!", "Çocuk güldü ve dedi ki: Ben senin yanındayım!", [V("ضَحِكَ", "dahika"), F("الْوَلَدُ،", "walad"), Q(BOY, pre="wa"), P("أَنَا", "ana", BOY, note=MAQ()), Z("مَعَكَ!", "maa", HK, mudaf=False, enc="كَ", ref=MAN)]),
 ])
# ------------------------------------------------------------------------------------------------------------------------ 7
CALF = ("الْعِجْلِ", "the calf", "buzağı"); JAR = ("الْجَرَّةِ", "the jar", "küp"); TEA = ("الْمُعَلِّمِ", "the teacher", "muallim")
E["sahl-al-ijl-wa-al-jarra"] = dict(level=1, book=HQ, where=W("١٥٢", "152", "152", "140"),
 title={"ar": "الْعِجْلُ وَالْجَرَّةُ", "en": "The Calf and the Jar", "tr": "Buzağı ile Küp"}, sub={"ar": "أَنَا أَعْرِفُ! قَالَ الْمُعَلِّمُ", "en": "«I know what to do!» said the teacher", "tr": "«Ben bilirim!» dedi muallim"},
 changed=("the book's jar (جُبّ) is «جَرَّة» here, and the places and names of the chain are left out. The received tale stands on the shelf: «hamqa-al-ijl-wa-al-jubb».", "kitaptaki küp (جُبّ) burada «جَرَّة»dir; rivayet zincirindeki yer ve adlar alınmadı. Hikâyenin kitaptaki lafzı da raftadır: «hamqa-al-ijl-wa-al-jubb»."),
 quote=BOOKS("بارك الله فيك، قتلت العجل، وكسرت"),
 new={"jarra-jar": NN("جَرَّة", "ج ر ر", "a clay jar", "küp, testi", level=1, plural="جِرَار")},
 S=[
 ("A man had a calf and a jar.", "Bir adamın bir buzağısı ve bir küpü vardı.", [Z("عِنْدَ", "inda", HKM), I("رَجُلٍ", "rajul"), ML("عِجْلٌ", "ijl"), T("جَرَّةٌ.", "jarra-jar", "raf", ("عِجْلٌ", "a calf", "buzağı"))]),
 ("The calf drank from the jar, and its head went into it.", "Buzağı küpten su içti ve başı içine girdi.", [V("شَرِبَ", "shariba"), F("الْعِجْلُ", "ijl"), J("مِنَ", "الْجَرَّةِ،", "jarra-jar", H("شَرِبَ", "drank")), V("دَخَلَ", "dakhala", pre="fa"), F("رَأْسُهُ", "ras", enc="هُ", ref=CALF), JP("فِيهَا.", "هَا", H("دَخَلَ", "went in"), JAR)]),
 ("And the head did not come out!", "Baş dışarı çıkmadı!", [MN(pre="wa"), V("خَرَجَ", "kharaja"), F("الرَّأْسُ!", "ras")]),
 ("The teacher came and said: I know!", "Muallim geldi ve dedi ki: Ben bilirim!", [V("جَاءَ", "jaa"), F("الْمُعَلِّمُ،", "muallim"), Q(TEA, pre="wa"), P("أَنَا", "ana", TEA, note=MAQ()), V("أَعْرِفُ!", "arafa", TEA, k="u", hid="أَنَا", cl=KH_MUB_CL)]),
 ("He slaughtered the calf, and the head fell into the jar.", "Buzağıyı kesti; baş küpün içine düştü.", [V("ذَبَحَ", "dhabaha", TEA), O("الْعِجْلَ،", "ijl"), V("وَقَعَ", "waqaa", pre="fa"), F("الرَّأْسُ", "ras"), J("فِي", "الْجَرَّةِ.", "jarra-jar", H("وَقَعَ", "fell"))]),
 ("Then he broke the jar, and the head came out.", "Sonra küpü kırdı; baş dışarı çıktı.", [THUMMA(), V("كَسَرَ", "kasara", TEA), O("الْجَرَّةَ،", "jarra-jar"), V("خَرَجَ", "kharaja", pre="fa"), F("الرَّأْسُ.", "ras")]),
 ("The teacher said: The head came out!", "Muallim dedi ki: Baş çıktı!", [Q(), F("الْمُعَلِّمُ:", "muallim"), V("خَرَجَ", "kharaja", cl=MAQUL), F("الرَّأْسُ!", "ras")]),
 ("The man said: God bless you! You killed the calf and broke the jar!", "Adam dedi ki: Allah sana bereket versin! Buzağıyı öldürdün, küpü de kırdın!", [Q(), F("الرَّجُلُ:", "rajul"), FROM("hamqa-al-ijl-wa-al-jubb", "بَارَكَ", 6, {2: "!", 4: "،"}), O("الْجَرَّةَ!", "jarra-jar")]),
 ])
# ------------------------------------------------------------------------------------------------------------------------ 8
BIRDS = ("الطَّيْرِ", "the birds", "kuşlar"); DOVE = ("الْحَمَامَةِ", "the dove", "güvercin"); HUNTER = ("الصَّيَّادِ", "the hunter", "avcı"); NET = ("الشَّبَكَةِ", "the net", "ağ"); MOUSE = ("الْفَأْرِ", "the mouse", "fare")
E["sahl-al-hamama"] = dict(level=2, book=KD, where=("ص ١٧٧–١٨٠", "pp. 177–180 (Shamela pp. 169–172)", "s. 177–180 (Şâmile s. 169–172)"),
 title={"ar": "الْحَمَامَةُ وَالشَّبَكَةُ", "en": "The Dove and the Net", "tr": "Güvercin ile Ağ"}, sub={"ar": "طِيرُوا مَعِي!", "en": "«Fly with me!»", "tr": "«Benimle uçun!»"},
 changed=("in the book they are all doves, and she is their leader: here they are «birds»; the crow who watches, the talk about fate and the rest of the chapter are left out; in the book the dove asks the mouse to free her friends before herself.", "kitapta hepsi güvercindir, o da onların başıdır: burada «kuşlar»; olanı seyreden karga, kader üzerine konuşma ve bâbın devamı anlatılmadı; kitapta güvercin fareden önce arkadaşlarını kurtarmasını ister."),
 here={"lb-hamama": ("a dove, a pigeon", "güvercin"), "sayyad": ("a hunter", "avcı")},
 S=[
 ("A hunter put his net under a tree, and put food on it.", "Bir avcı ağını bir ağacın altına koydu, üzerine de yem koydu.", [V("وَضَعَ", "wadaa"), F("صَيَّادٌ", "sayyad"), O("شَبَكَتَهُ", "shabaka", enc="هُ", ref=HUNTER), Z("تَحْتَ", "tahta", H("وَضَعَ", "put")), I("شَجَرَةٍ،", "shajara"), V("وَضَعَ", "wadaa", HUNTER, pre="wa"), JP("عَلَيْهَا", "هَا", H("وَضَعَ", "put"), NET), O("طَعَامًا.", "taam")]),
 ("A dove came down with many birds, and they fell into the net.", "Bir güvercin birçok kuşla indi ve ağa düştüler.", [V("نَزَلَتْ", "nazala"), F("حَمَامَةٌ", "lb-hamama"), Z("مَعَ", "maa", H("نَزَلَتْ", "came down")), I("طَيْرٍ", "tayr"), A("كَثِيرٍ،", "kathir", "jarr", ("طَيْرٍ", "birds", "kuşlar")), V("وَقَعُوا", "waqaa", "-", pre="fa"), J("فِي", "الشَّبَكَةِ.", "shabaka", H("وَقَعُوا", "fell"))]),
 ("The dove said: Fly with me!", "Güvercin dedi ki: Benimle uçun!", [Q(fem=2), F("الْحَمَامَةُ:", "lb-hamama"), V("طِيرُوا", "tara", "-", k="amrw", cl=MAQUL), Z("مَعِي!", "maa", H("طِيرُوا", "fly"), mudaf=False, enc="ي", ref=DOVE, sign="ya")]),
 ("The birds flew, and the net flew with them!", "Kuşlar uçtu, ağ da onlarla uçtu!", [V("طَارَ", "tara"), F("الطَّيْرُ،", "tayr"), V("طَارَتِ", "tara", pre="wa"), F("الشَّبَكَةُ", "shabaka"), Z("مَعَهُمْ!", "maa", H("طَارَتْ", "flew"), mudaf=False, enc="هُمْ", ref=BIRDS)]),
 ("The hunter saw his net in the sky!", "Avcı ağını gökyüzünde gördü!", [V("رَأَى", "raa", doer=None), F("الصَّيَّادُ", "sayyad"), O("شَبَكَتَهُ", "shabaka", enc="هُ", ref=HUNTER), J("فِي", "السَّمَاءِ!", "sama", H("رَأَى", "saw"))]),
 ("The birds came down beside a mouse, and he is the dove's friend.", "Kuşlar bir farenin yanına indi; o, güvercinin dostuydu.", [V("نَزَلَ", "nazala"), F("الطَّيْرُ", "tayr"), Z("عِنْدَ", "inda", H("نَزَلَ", "came down")), I("فَأْرٍ،", "far-mouse"), P("هُوَ", "huwa", MOUSE, pre="wa"), K("صَدِيقُ", "sadiq-friend", mudaf=True), I("الْحَمَامَةِ.", "lb-hamama")]),
 ("The mouse cut the net, and the birds came out.", "Fare ağı kesti; kuşlar çıktı.", [V("قَطَعَ", "qataa"), F("الْفَأْرُ", "far-mouse"), O("الشَّبَكَةَ،", "shabaka"), V("خَرَجَ", "kharaja", pre="fa"), F("الطَّيْرُ.", "tayr")]),
 ("The dove came out after them, and she was glad.", "Güvercin onlardan sonra çıktı ve sevindi.", [V("خَرَجَتِ", "kharaja", pre="wa"), F("الْحَمَامَةُ", "lb-hamama"), Z("بَعْدَهُمْ،", "bada", H("خَرَجَتْ", "came out"), mudaf=False, enc="هُمْ", ref=BIRDS), V("فَرِحَتْ.", "fariha", DOVE, pre="wa")]),
 ])
# ------------------------------------------------------------------------------------------------------------------------ 9
REDB = ("الثَّوْرِ الْأَحْمَرِ", "the red bull", "kızıl öküz"); TWO = ("الثَّوْرَيْنِ", "the two bulls", "iki öküz"); WHITE = ("الْأَبْيَضِ", "the white one", "beyaz olan"); BLACK = ("الْأَسْوَدِ", "the black one", "siyah olan")
SELF = lambda full, lex, case, pre=(), role="naat", **kw: n_(full, lex, role, case, pre=pre, **kw)
def KUL(ref): return VERB("كُلْهُ", "akala", "amr", g=["mahmuz-verbs", "imperative-amr"], p="!", enc="هُ", encref=ref, cl=MAQUL)
E["sahl-al-thawr-al-abyad"] = dict(level=2, book=MY, where=("١:٢٥، الْمَثَلُ ٨١ (صَفْحَةُ الشَّامِلَةِ ٨٩)", "1:25, proverb 81 (Shamela p. 89)", "1:25, 81. mesel (Şâmile s. 89)"),
 title={"ar": "الثَّوْرُ الْأَبْيَضُ", "en": "The White Bull", "tr": "Beyaz Öküz"}, sub={"ar": "أُكِلْتُ يَوْمَ أُكِلَ الثَّوْرُ الْأَبْيَضُ", "en": "«I was eaten the day the white bull was eaten»", "tr": "«Beyaz öküzün yendiği gün yendim»"},
 changed=("in the book the Commander of the Faithful ʿAlī (may Allah be pleased with him) tells this tale of himself and ʿUthmān (may Allah be pleased with him), about the day ʿUthmān was killed: that frame is left out, and the tale alone is retold; that the lion was hungry is ours. WHEN IT IS SAID: of a man struck through the loss of his brother.", "kitapta bu hikâyeyi mü'minlerin emîri Hz. Ali (Allah ondan razı olsun), Hz. Osman'ın (Allah ondan razı olsun) şehit edildiği gün hakkında, kendisi ile onu misal vererek anlatır: o çerçeve alınmadı, yalnız hikâye anlatıldı; aslanın aç olması bize aittir. NE ZAMAN SÖYLENİR: kardeşini kaybetmekle vurulan kimse için."),
 quote=BOOKS("إنما أكلت يوم أكل الثور الأبيض"),
 S=[
 ("In the forest are three bulls: a white, a black and a red.", "Ormanda üç öküz var: beyaz, siyah ve kızıl.", [J("فِي", "الْغَابَةِ", "ghaba-forest", HKM), ML("ثَلَاثَةُ", "thalatha", mudaf=True), I("ثِيرَانٍ:", "thawr"), B("أَبْيَضُ", "abyad", "raf", ("ثَلَاثَةُ", "three", "üç"), dipt="wasf"), T("أَسْوَدُ", "aswad", "raf", ("أَبْيَضُ", "white", "beyaz"), dipt="wasf"), T("أَحْمَرُ.", "ahmar", "raf", ("أَبْيَضُ", "white", "beyaz"), dipt="wasf")]),
 ("With them is a hungry lion.", "Yanlarında aç bir aslan var.", [Z("مَعَهُمْ", "maa", HKM, pre="wa", mudaf=False, enc="هُمْ", ref=("الثِّيرَانِ", "the bulls", "öküzler")), ML("أَسَدٌ", "asad"), A("جَائِعٌ.", "jai", "raf", ("أَسَدٌ", "a lion", "aslan"))]),
 ("The lion said to himself: They are three, and I am one!", "Aslan içinden dedi ki: Onlar üç, ben ise birim!", [Q(), F("الْأَسَدُ", "asad"), NAFSIHI(LION), P("هُمْ", "hum", ("الثِّيرَانِ", "the bulls", "öküzler"), note=MAQ()), K("ثَلَاثَةٌ،", "thalatha"), P("أَنَا", "ana", LION, pre="wa"), K("وَاحِدٌ!", "wahid")]),
 ("He said to the black and the red: People know our place by the colour of the white one.", "Siyaha ve kızıla dedi ki: İnsanlar yerimizi beyazın renginden biliyor.", [V("قَالَ", "qala", LION, cl=QALA_W), JF("li", "الْأَسْوَدِ", "aswad", H("قَالَ", "said")), T("الْأَحْمَرِ:", "ahmar", "jarr", ("الْأَسْوَدِ", "the black one", "siyah olan")), M("النَّاسُ", "nas", note=MAQ()), V("يَعْرِفُونَ", "arafa", "-", k="u5", g=["afal-khamsa"], cl=KH_MUB_CL), O("مَكَانَنَا", "makan", enc="نَا", ref=("الْجَمِيعِ", "all of us", "hepimiz")), J("مِنْ", "لَوْنِ", "lawn", H("يَعْرِفُونَ", "know"), mudaf=True), I("الْأَبْيَضِ.", "abyad")]),
 ("They said: Eat him! So he ate him.", "Dediler ki: Onu ye! O da onu yedi.", [V("قَالَا:", "qala", "-", k="mA", cl=QALA_W), KUL(WHITE), V("أَكَلَهُ.", "akala", LION, pre="fa", enc="هُ", encref=WHITE)]),
 ("Then he said to the red: My colour is like your colour. I will eat the black one!", "Sonra kızıla dedi ki: Rengim senin rengin gibi. Siyahı yiyeceğim!", [THUMMA(), V("قَالَ", "qala", LION, cl=QALA_W), JF("li", "الْأَحْمَرِ:", "ahmar", H("قَالَ", "said")), M("لَوْنِي", "lawn", enc="ي", ref=LION, sign="ya", note=MAQ()), JF("ka", "لَوْنِكَ.", "lawn", HK, enc="كَ", ref=REDB), P("أَنَا", "ana", LION), V("آكُلُ", "akala", LION, k="u", hid="أَنَا", cl=KH_MUB_CL), O("الْأَسْوَدَ!", "aswad")]),
 ("The red one said: Eat him! So he ate him.", "Kızıl olan dedi ki: Onu ye! O da onu yedi.", [Q(), F("الْأَحْمَرُ:", "ahmar"), KUL(BLACK), V("أَكَلَهُ.", "akala", LION, pre="fa", enc="هُ", encref=BLACK)]),
 ("Then the lion said: And now I will eat you!", "Sonra aslan dedi ki: Şimdi de seni yiyeceğim!", [THUMMA(), Q(), F("الْأَسَدُ:", "asad"), ISTINAF(P("أَنَا", "ana", LION, pre="wa", note=MAQ())), V("آكُلُكَ", "akala", LION, k="u", hid="أَنَا", enc="كَ", encref=REDB, cl=KH_MUB_CL), Z("الْيَوْمَ!", "yawm", H("آكُلُ", "eat"), mudaf=False)]),
 ("The red bull said: I was only eaten the day the white bull was eaten!", "Kızıl öküz dedi ki: Ben ancak beyaz öküzün yendiği gün yendim!", [Q(), F("الثَّوْرُ", "thawr"), A("الْأَحْمَرُ:", "ahmar", "raf", ("الثَّوْرُ", "the bull", "öküz")),
   PART("إِنَّمَا", "innama", "كَافَّةٌ وَمَكْفُوفَةٌ لِلْحَصْرِ، لَا عَمَلَ لَهَا.", "«only»: إِنَّ with its مَا that stops its work; it restricts.", "«Ancak»: amelden alıkonmuş «inne» ile «mâ»; hasr bildirir.", ["inna-wa-akhawatuha"]),
   tok("أُكِلْتُ", "akala", "verb", ["naib-al-fail", "mahmuz-verbs", "al-bariz-al-muttasil"], "فِعْلٌ مَاضٍ مَبْنِيٌّ لِلْمَجْهُولِ مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِالتَّاءِ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ رَفْعٍ نَائِبُ فَاعِلٍ — وَالْجُمْلَةُ فِي مَحَلِّ نَصْبٍ مَقُولُ الْقَوْلِ.",
       "A past verb in the passive, built on sukūn for the ta attached to it; the ta («I») is the deputy doer, in the seat of raf'; the clause is what was said.", "Meçhul mâzî, bitişen tâ sebebiyle sükûn üzere mebnî; tâ (ben) nâib-i fâildir, mahallen merfû; cümle mekūlü'l-kavl."),
   Z("يَوْمَ", "yawm", H("أُكِلْتُ", "was eaten")), V("أُكِلَ", "akala", k="p", g=["naib-al-fail"], cl=(" — وَالْجُمْلَةُ فِي مَحَلِّ جَرٍّ مُضَافٌ إِلَيْهِ", "; the clause is the second term of «the day», in the seat of jarr", "; cümle «gün»ün muzâfun ileyhi olarak mahallen mecrûr")),
   n_("الثَّوْرُ", "thawr", "naib"), A("الْأَبْيَضُ!", "abyad", "raf", ("الثَّوْرُ", "the bull", "öküz"))]),
 ])
# ------------------------------------------------------------------------------------------------------------------------ 10
HARE = ("الْأَرْنَبِ", "the hare", "tavşan"); FX = ("الثَّعْلَبِ", "the fox", "tilki"); DATE = ("التَّمْرَةِ", "the date", "hurma"); DAB = ("الضَّبِّ", "the lizard", "keler")
E["sahl-al-arnab-wa-al-dabb"] = dict(level=2, book=MY, where=("٢:٧٢ (صَفْحَةُ الشَّامِلَةِ ٢٨١٨)", "2:72 (Shamela p. 2818)", "2:72 (Şâmile s. 2818)"),
 title={"ar": "الْأَرْنَبُ وَالضَّبُّ", "en": "The Hare and the Lizard Judge", "tr": "Tavşan ile Hakem Keler"}, sub={"ar": "فِي بَيْتِهِ يُؤْتَى الْحَكَمُ", "en": "«The judge is visited in his own house»", "tr": "«Hakeme evinde gidilir»"},
 changed=("the fruit is a date here (al-Bakrī's telling has «تمرة»), and several of the lizard's sayings are put in easier words. The received tale stands on the shelf: «mathal-fi-baytihi-yuta-al-hakam». WHEN IT IS SAID: that one goes to the judge, and he is not called out.", "meyve burada hurmadır (el-Bekrî'nin rivayetinde «تمرة»); kelerin bazı sözleri daha kolay kelimelerle söylendi. Hikâyenin kitaptaki lafzı da raftadır: «mathal-fi-baytihi-yuta-al-hakam». NE ZAMAN SÖYLENİR: hakemin ayağına gidileceğini, onun çağrılmayacağını anlatmak için."),
 quote=BOOKS("في بيته يؤتى الحكم", "حلوة فكليها"),
 S=[
 ("A hare found a date.", "Bir tavşan bir hurma buldu.", [V("وَجَدَتْ", "wajada"), F("أَرْنَبٌ", "arnab"), O("تَمْرَةً.", "tamra")]),
 ("The fox took the date and ate it.", "Tilki hurmayı aldı ve yedi.", [V("أَخَذَ", "akhadha"), F("الثَّعْلَبُ", "thalab"), O("التَّمْرَةَ،", "tamra"), V("أَكَلَهَا.", "akala", FX, pre="wa", enc="هَا", encref=DATE)]),
 ("The hare struck the fox, and the fox struck the hare.", "Tavşan tilkiye vurdu, tilki de tavşana vurdu.", [V("ضَرَبَتِ", "daraba"), F("الْأَرْنَبُ", "arnab"), O("الثَّعْلَبَ،", "thalab"), V("ضَرَبَ", "daraba", pre="wa"), F("الثَّعْلَبُ", "thalab"), O("الْأَرْنَبَ.", "arnab")]),
 ("They went to the lizard, and he is the judge.", "Kelere gittiler; hakem odur.", [V("ذَهَبَا", "dhahaba", "-", k="mA"), J("إِلَى", "الضَّبِّ،", "dabb", H("ذَهَبَا", "went")), HALIYA(P("هُوَ", "huwa", DAB, pre="wa")), K("الْحَكَمُ.", "hakam")]),
 ("The hare said: Come out to us! He said: The judge is visited in his own house.", "Tavşan dedi ki: Yanımıza çık! O dedi ki: Hakeme evinde gidilir.", [Q(fem=2), F("الْأَرْنَبُ:", "arnab"), V("اخْرُجْ", "kharaja", "-", k="amr", cl=MAQUL), JP("إِلَيْنَا!", "نَا", H("اخْرُجْ", "come out"), ("الْأَرْنَبِ وَالثَّعْلَبِ", "the hare and the fox", "tavşan ile tilki")), Q(DAB), FROM("mathal-fi-baytihi-yuta-al-hakam", "فِي", 4, {3: "."})]),
 ("She said: I found a date. He said: A sweet one; eat it!", "Tavşan dedi ki: Bir hurma buldum. O dedi ki: Tatlıdır, onu ye!", [Q(HARE, fem=True), V("وَجَدْتُ", "wajada", "-", k="mtu", cl=MAQUL), O("تَمْرَةً.", "tamra"), Q(DAB), FROM("mathal-fi-baytihi-yuta-al-hakam", "حُلْوَةٌ", 2, {1: "!"}, sub=(("الثَّمَرَةِ", "التَّمْرَةِ"), ("the fruit", "the date"), ("meyve", "hurma")))]),
 ("She said: The fox took it! He said: He wanted good for himself.", "Tavşan dedi ki: Onu tilki aldı! O dedi ki: Kendisi için iyilik istedi.", [Q(HARE, fem=True), V("أَخَذَهَا", "akhadha", enc="هَا", encref=DATE, cl=MAQUL), F("الثَّعْلَبُ!", "thalab"), Q(DAB), V("أَرَادَ", "arada", FX, cl=MAQUL), O("الْخَيْرَ", "khayr"), JF("li", "نَفْسِهِ.", "nafs", H("أَرَادَ", "wanted"), enc="هِ", ref=FX)]),
 ("She said: I struck him! He said: You took your right.", "Tavşan dedi ki: Ona vurdum! O dedi ki: Hakkını aldın.", [Q(HARE, fem=True), V("ضَرَبْتُهُ!", "daraba", "-", k="mtu", enc="هُ", encref=FX, cl=MAQUL), Q(DAB), V("أَخَذْتِ", "akhadha", "-", k="mti", cl=MAQUL), O("حَقَّكِ.", "haqq", enc="كِ", ref=HARE)]),
 ("She said: Judge between us! He said: I have judged!", "Tavşan dedi ki: Aramızda hüküm ver! O dedi ki: Hüküm verdim!", [Q(HARE, fem=True), V("احْكُمْ", "hakama", "-", k="amr", cl=MAQUL), Z("بَيْنَنَا!", "bayna", H("احْكُمْ", "judge"), mudaf=False, enc="نَا", ref=("الْأَرْنَبِ وَالثَّعْلَبِ", "the hare and the fox", "tavşan ile tilki")), Q(DAB), V("حَكَمْتُ!", "hakama", "-", k="mtu", cl=MAQUL)]),
 ], here={"dabb": ("the spiny-tailed lizard of the desert", "keler (çöl kertenkelesi)")},
)
# ------------------------------------------------------------------------------------------------------------------------ 11
URQ = ("عُرْقُوبٍ", "ʿUrqūb", "Urkūb"); BRO = ("أَخِيهِ", "his brother", "kardeşi"); PALM = ("النَّخْلَةِ", "the palm", "hurma ağacı")
UR = lambda full="عُرْقُوبٌ", **kw: n_(full, "urqub", "fail", pos="propn", **kw)
def TRIP(en1, tr1, adj, lex, ar_adj):
    return ("After a month his brother came back. ʿUrqūb said: The fruit is " + en1 + "; come back after a month!", "Bir ay sonra kardeşi döndü. Urkūb dedi ki: Meyve " + tr1 + "; bir ay sonra dön!",
     [Z("بَعْدَ", "bada", H("رَجَعَ", "came back"), pre="wa"), I("شَهْرٍ", "shahr"), V("رَجَعَ", "rajaa"), F("أَخُوهُ.", "akh", sign="5", enc="هُ", ref=URQ), Q(), UR("عُرْقُوبٌ:"), M("الثَّمَرُ", "thamar", note=MAQ()), K(adj, lex, **ar_adj), V("ارْجِعْ", "rajaa", "-", k="amr"), Z("بَعْدَ", "bada", H("ارْجِعْ", "come back")), I("شَهْرٍ!", "shahr")])
E["sahl-nakhlat-urqub"] = dict(level=2, book=MY, where=("٢:٣١١، الْمَثَلُ ٤٠٧٠ (صَفْحَةُ الشَّامِلَةِ ٤١٦١)", "2:311, proverb 4070 (Shamela p. 4161)", "2:311, 4070. mesel (Şâmile s. 4161)"),
 title={"ar": "نَخْلَةُ عُرْقُوبٍ", "en": "ʿUrqūb's Palm", "tr": "Urkūb'un Hurma Ağacı"}, sub={"ar": "ارْجِعْ بَعْدَ شَهْرٍ!", "en": "«Come back after a month!»", "tr": "«Bir ay sonra gel!»"},
 changed=("the book names five stages of the fruit (spathe, green, coloured, fresh ripe, dry); here they are fewer, and the brother's hunger and «after a month» are ours. The received tale stands on the shelf: «mathal-mawaid-urqub». WHEN IT IS SAID: of a man who breaks his promises.", "kitap meyvenin beş hâlini sayar (tomurcuk, yeşil, renklenmiş, taze olgun, kuru); burada daha azı vardır; kardeşin açlığı ve «bir ay sonra» bize aittir. Hikâyenin kitaptaki lafzı da raftadır: «mathal-mawaid-urqub». NE ZAMAN SÖYLENİR: sözünde durmayan kimse için."),
 quote=BOOKS("مواعيد عرقوب"),
 new={"mawaid-promises": NN("مَوْعِد", "و ع د", "a promise, an appointed time (pl. مَوَاعِيد)", "söz, vade (ç. مَوَاعِيد)", level=2, plural="مَوَاعِيد")},
 S=[
 ("ʿUrqūb had a palm.", "Urkūb'un bir hurma ağacı vardı.", [Z("عِنْدَ", "inda", HKM), n_("عُرْقُوبٍ", "urqub", "mi", pos="propn"), ML("نَخْلَةٌ.", "nakhla")]),
 ("His brother came to him and said: I am hungry!", "Kardeşi ona geldi ve dedi ki: Açım!", [V("جَاءَ", "jaa"), JP("إِلَيْهِ", "هِ", H("جَاءَ", "came"), URQ), F("أَخُوهُ،", "akh", sign="5", enc="هُ", ref=URQ), Q(BRO, pre="wa"), P("أَنَا", "ana", BRO, note=MAQ()), K("جَائِعٌ!", "jai")]),
 ("ʿUrqūb said: The palm's fruit is yours. Come back after a month!", "Urkūb dedi ki: Ağacın meyvesi senindir. Bir ay sonra dön!", [Q(), UR("عُرْقُوبٌ:"), M("ثَمَرُ", "thamar", mudaf=True, note=MAQ()), I("النَّخْلَةِ", "nakhla"), JP("لَكَ.", "كَ", HK, BRO), V("ارْجِعْ", "rajaa", "-", k="amr"), Z("بَعْدَ", "bada", H("ارْجِعْ", "come back")), I("شَهْرٍ!", "shahr")]),
 TRIP("small", "küçük", "صَغِيرٌ.", "saghir", {}),
 TRIP("yellow", "sarı", "أَصْفَرُ.", "asfar", {"dipt": "wasf"}),
 ("His brother came back a third time and looked at the palm. He found no fruit on it!", "Kardeşi üçüncü kez döndü ve ağaca baktı. Üzerinde meyve bulamadı!", [V("رَجَعَ", "rajaa"), F("أَخُوهُ", "akh", sign="5", enc="هُ", ref=URQ), n_("مَرَّةً", "marra-once", "nmm"), A("ثَالِثَةً،", "thalith", "nasb", ("مَرَّةً", "a time", "kez")), V("نَظَرَ", "nazara", BRO, pre="wa"), J("إِلَى", "النَّخْلَةِ.", "nakhla", H("نَظَرَ", "looked")), MN(), V("وَجَدَ", "wajada", BRO), JP("عَلَيْهَا", "هَا", H("وَجَدَ", "found"), PALM), O("ثَمَرًا!", "thamar")]),
 ("ʿUrqūb took the fruit in the night!", "Meyveyi Urkūb gece almıştı!", [V("أَخَذَ", "akhadha"), UR("عُرْقُوبٌ"), O("الثَّمَرَ", "thamar"), J("فِي", "اللَّيْلِ!", "layl", H("أَخَذَ", "took"))]),
 ("The people said: ʿUrqūb's promises!", "İnsanlar dedi ki: Urkūb'un sözleri!", [Q(), F("النَّاسُ:", "nas"), HADDUR("مَوَاعِيدُ", "mawaid-promises", mudaf=True, note=("، وَالتَّقْدِيرُ: هَذِهِ", " — «these are …»", " — takdîri: «bunlar»")), n_("عُرْقُوبٍ!", "urqub", "mi", pos="propn")]),
 ])
# ------------------------------------------------------------------------------------------------------------------------ 12
CAM = ("الْبَعِيرِ", "the camel", "deve")
HB = (("هَبَنَّقَةَ", "الرَّجُلِ"), ("Habannaqa", "the man"), ("Hebenneka", "adam"))
E["sahl-bair-habannaqa"] = dict(level=2, book=MY, where=("١:٢١٧، الْمَثَلُ ١١٦٩ (صَفْحَةُ الشَّامِلَةِ ١١٩١)", "1:217, proverb 1169 (Shamela p. 1191)", "1:217, 1169. mesel (Şâmile s. 1191)"),
 title={"ar": "مَنْ وَجَدَ بَعِيرِي؟", "en": "Who Has Found My Camel?", "tr": "Devemi Kim Buldu?"}, sub={"ar": "أَيْنَ حَلَاوَةُ الْوِجْدَانِ؟", "en": "The sweetness of finding", "tr": "Bulmanın tadı"},
 changed=("the man is not named here (in the book he is Habannaqa); the man's weeping is ours, and the question of the people is in our words. The received tale stands on the shelf: «mathal-ahmaq-min-habannaqa».", "adamın adı burada anılmadı (kitapta Hebenneka'dır); adamın ağlaması bize aittir, insanların sorusu bizim sözümüzdür. Hikâyenin kitaptaki lafzı da raftadır: «mathal-ahmaq-min-habannaqa»."),
 quote=BOOKS("من وجد بعيري فهو له", "فأين حلاوة الوجدان"),
 S=[
 ("A man had a camel.", "Bir adamın bir devesi vardı.", [Z("عِنْدَ", "inda", HKM), I("رَجُلٍ", "rajul"), ML("بَعِيرٌ.", "bair")]),
 ("The camel was lost, and the man wept.", "Deve kayboldu; adam ağladı.", [V("ضَاعَ", "daa-lose"), F("الْبَعِيرُ،", "bair"), V("بَكَى", "baka", pre="fa", doer=None), F("الرَّجُلُ.", "rajul")]),
 ("He sought the camel and did not find it.", "Deveyi aradı ve bulamadı.", [V("طَلَبَ", "talaba", MAN), O("الْبَعِيرَ،", "bair"), MN(pre="wa"), V("وَجَدَهُ.", "wajada", MAN, enc="هُ", encref=CAM)]),
 ("He went out to the people and said: Whoever finds my camel, it is his!", "İnsanların yanına çıktı ve dedi ki: Devemi kim bulursa onundur!", [V("خَرَجَ", "kharaja", MAN), J("إِلَى", "النَّاسِ،", "nas", H("خَرَجَ", "went out")), Q(MAN, pre="wa"), FROM("mathal-ahmaq-min-habannaqa", "مَنْ", 5, {2: "،", 4: "!"}, sub=HB + (("الْجُمْلَةُ مَقُولُ النِّدَاءِ", "الْجُمْلَةُ مَقُولُ الْقَوْلِ"),))]),
 ("The people laughed and said: Why do you seek it?", "İnsanlar güldü ve dedi ki: Onu niçin arıyorsun?", [V("ضَحِكَ", "dahika"), F("النَّاسُ،", "nas"), QALU(PPL := ("النَّاسِ", "the people", "insanlar"), pre=("wa",)), LIMADHA(), V("تَطْلُبُهُ؟", "talaba", MAN, k="u", hid="أَنْتَ", enc="هُ", encref=CAM, cl=MAQUL)]),
 ("The man said: Then where is the sweetness of finding?", "Adam dedi ki: Peki bulmanın tadı nerede?", [Q(), F("الرَّجُلُ:", "rajul"), FROM("mathal-ahmaq-min-habannaqa", "فَأَيْنَ", 3, {2: "؟"}, sub=HB)]),
 ])
# ------------------------------------------------------------------------------------------------------------------------ 13
FRI = ("الصَّدِيقِ", "the friend", "dost"); IRON = ("الْحَدِيدِ", "the iron", "demir"); SON = ("الِابْنِ", "the son", "oğul")
E["sahl-al-hadid-wa-al-far"] = dict(level=2, book=KD, where=("ص ١٥١–١٥٢", "pp. 151–152 (Shamela pp. 143–144)", "s. 151–152 (Şâmile s. 143–144)"),
 title={"ar": "الْفَأْرُ وَالْحَدِيدُ", "en": "The Mice That Ate Iron", "tr": "Demir Yiyen Fareler"}, sub={"ar": "أَكَلَ الْفَأْرُ حَدِيدَكَ!", "en": "«The mice have eaten your iron!»", "tr": "«Demirini fareler yedi!»"},
 changed=("in the book it is Kalīla who tells this to Dimna, it is rats that eat the iron and a hawk that carries the boy off, and the friend pays the price of the iron; here he gives the iron back.", "kitapta bunu Dimne'ye Kelîle anlatır, demiri yiyen sıçanlar, çocuğu kapan bir doğandır ve dost demirin bedelini öder; burada demiri geri veriyor."),
 here={"far-mouse": ("mouse, mice", "fare, fareler")},
 S=[
 ("A merchant put his iron at his friend's and travelled.", "Bir tüccar demirini dostunun yanına koydu ve yolculuğa çıktı.", [V("وَضَعَ", "wadaa"), F("تَاجِرٌ", "tajir"), O("حَدِيدَهُ", "hadid", enc="هُ", ref=TRA), Z("عِنْدَ", "inda", H("وَضَعَ", "put")), I("صَدِيقِهِ،", "sadiq-friend", enc="هِ", ref=TRA), V("سَافَرَ.", "safara", TRA, pre="wa")]),
 ("The merchant came back and said: Where is my iron?", "Tüccar döndü ve dedi ki: Demirim nerede?", [V("رَجَعَ", "rajaa"), F("التَّاجِرُ،", "tajir"), Q(TRA, pre="wa"), AYNA(cl=MAQUL_N), ML("حَدِيدِي؟", "hadid", enc="ي", ref=TRA, sign="ya")]),
 ("The friend said: The mice ate your iron!", "Dost dedi ki: Demirini fareler yedi!", [Q(), F("الصَّدِيقُ:", "sadiq-friend"), V("أَكَلَ", "akala", cl=MAQUL), F("الْفَأْرُ", "far-mouse"), O("حَدِيدَكَ!", "hadid", enc="كَ", ref=TRA)]),
 ("The merchant was silent and went out.", "Tüccar sustu ve çıktı.", [V("سَكَتَ", "sakata"), F("التَّاجِرُ،", "tajir"), V("خَرَجَ.", "kharaja", TRA, pre="wa")]),
 ("At the door he found his friend's son and took him to his house.", "Kapıda dostunun oğlunu buldu ve onu evine götürdü.", [Z("عِنْدَ", "inda", H("وَجَدَ", "found"), pre="wa"), I("الْبَابِ", "bab"), V("وَجَدَ", "wajada", TRA), O("ابْنَ", "ibn", mudaf=True), I("صَدِيقِهِ،", "sadiq-friend", enc="هِ", ref=TRA), V("أَخَذَهُ", "akhadha", TRA, pre="fa", enc="هُ", encref=SON), J("إِلَى", "بَيْتِهِ.", "bayt", H("أَخَذَ", "took"), enc="هِ", ref=TRA)]),
 ("The friend came and said: Where is my son?", "Dost geldi ve dedi ki: Oğlum nerede?", [V("جَاءَ", "jaa"), F("الصَّدِيقُ،", "sadiq-friend"), Q(FRI, pre="wa"), AYNA(cl=MAQUL_N), ML("ابْنِي؟", "ibn", enc="ي", ref=FRI, sign="ya")]),
 ("The merchant said: A bird took your son and flew!", "Tüccar dedi ki: Oğlunu bir kuş aldı ve uçtu!", [Q(), F("التَّاجِرُ:", "tajir"), V("أَخَذَ", "akhadha", cl=MAQUL), F("طَائِرٌ", "tair"), O("ابْنَكَ،", "ibn", enc="كَ", ref=FRI), V("طَارَ!", "tara", ("الطَّائِرِ", "the bird", "kuş"), pre="wa")]),
 ("The friend said: This is a lie!", "Dost dedi ki: Bu yalan!", [Q(), F("الصَّدِيقُ:", "sadiq-friend"), D("mubt", note=MAQ()), K("كَذِبٌ!", "kadhib")]),
 ("The merchant said: The mice here eat iron, and the bird takes a boy!", "Tüccar dedi ki: Burada fare demir yer, kuş da çocuk kapar!", [Q(), F("التَّاجِرُ:", "tajir"), M("الْفَأْرُ", "far-mouse", note=MAQ()), V("يَأْكُلُ", "akala", ("الْفَأْرِ", "the mice", "fareler"), k="u", cl=KH_MUB_CL), O("الْحَدِيدَ،", "hadid"), M("الطَّائِرُ", "tair", pre="wa"), V("يَأْخُذُ", "akhadha", ("الطَّائِرِ", "the bird", "kuş"), k="u", cl=KH_MUB_CL), O("الْوَلَدَ!", "walad")]),
 ("The friend understood. He gave him his iron, and took his son.", "Dost anladı. Ona demirini verdi ve oğlunu aldı.", [V("فَهِمَ", "fahima", pre="fa"), F("الصَّدِيقُ.", "sadiq-friend"), V("أَعْطَاهُ", "aata", FRI, k="ma", enc="هُ", encref=TRA), n_("حَدِيدَهُ،", "hadid", "maful2" if "maful2" in ROLE else "maful", enc="هُ", ref=TRA), V("أَخَذَ", "akhadha", FRI, pre="wa"), O("ابْنَهُ.", "ibn", enc="هُ", ref=FRI)]),
 ])
# ------------------------------------------------------------------------------------------------------------------------ 14
CRAB = ("السَّرَطَانِ", "the crab", "yengeç"); BB = ("الطَّائِرِ", "the bird", "kuş"); FSH = ("السَّمَكِ", "the fish", "balıklar"); ONE = ("السَّمَكَةِ", "the fish", "balık")
E["sahl-al-saratan"] = dict(level=2, book=KD, where=("ص ١١٢–١١٤", "pp. 112–114 (Shamela pp. 104–106)", "s. 112–114 (Şâmile s. 104–106)"),
 title={"ar": "السَّرَطَانُ وَالطَّائِرُ", "en": "The Crab and the Heron", "tr": "Yengeç ile Balıkçıl"}, sub={"ar": "أَنَا أَحْمِلُكُمْ إِلَى مَاءٍ بَعِيدٍ", "en": "«I will carry you to a far water»", "tr": "«Sizi uzak bir suya taşırım»"},
 changed=("the heron (عُلْجُوم) is called simply «a big bird» here; it is old and can no longer hunt, and it carries two fish a day: here one; the fishes' council and the crab's long thoughts are left out.", "balıkçıl (عُلْجُوم) burada yalnız «büyük bir kuş» diye anılıyor; kitapta kuş yaşlıdır, avlanamaz ve günde iki balık taşır: burada bir; balıkların danışması ve yengecin uzun düşünceleri anlatılmadı."),
 new={"saratan-crab": NN("سَرَطَان", "س ر ط ن", "a crab", "yengeç", level=2, plural="سَرَاطِين")}, here=dict(NAFS_G, **{"sayyad": ("a hunter, a fisherman", "avcı, balıkçı")}),
 S=[
 ("In the water were many fish and one crab.", "Suda çok balık ve bir yengeç vardı.", [J("فِي", "الْمَاءِ", "ma-water", HKM), ML("سَمَكٌ", "samak"), A("كَثِيرٌ", "kathir", "raf", ("سَمَكٌ", "fish", "balık")), T("سَرَطَانٌ.", "saratan-crab", "raf", ("سَمَكٌ", "fish", "balık"))]),
 ("A big bird came and said: The fisherman is coming!", "Büyük bir kuş geldi ve dedi ki: Balıkçı geliyor!", [V("جَاءَ", "jaa"), F("طَائِرٌ", "tair"), A("كَبِيرٌ،", "kabir", "raf", ("طَائِرٌ", "a bird", "kuş")), Q(BB, pre="wa"), V("جَاءَ", "jaa", cl=MAQUL), F("الصَّيَّادُ!", "sayyad")]),
 ("I will carry the fish to a far water!", "Balıkları uzak bir suya taşırım!", [P("أَنَا", "ana", BB), V("أَحْمِلُ", "hamala", BB, k="u", hid="أَنَا", cl=KH_MUB_CL), O("السَّمَكَ", "samak"), J("إِلَى", "مَاءٍ", "ma-water", H("أَحْمِلُ", "carry")), A("بَعِيدٍ!", "baid", "jarr", ("مَاءٍ", "a water", "su"))]),
 ("Every day the bird carried a fish and came back.", "Kuş her gün bir balık taşıdı ve geri döndü.", [Z("كُلَّ", "kull", H("حَمَلَ", "carried"), pre="wa"), I("يَوْمٍ", "yawm"), V("حَمَلَ", "hamala"), F("الطَّائِرُ", "tair"), O("سَمَكَةً،", "samaka"), V("رَجَعَ.", "rajaa", BB, pre="wa")]),
 ("The crab said: Carry me! So the bird carried him and flew.", "Yengeç dedi ki: Beni taşı! Kuş onu taşıdı ve uçtu.", [Q(), F("السَّرَطَانُ:", "saratan-crab"), tok("احْمِلْنِي", "hamala", "verb", ["imperative-amr", "al-bariz-al-muttasil", "ya-al-mutakallim", "maful-bihi"], VK["amr"][0] + "، وَالنُّونُ لِلْوِقَايَةِ، وَالْيَاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ نَصْبٍ مَفْعُولٌ بِهِ، يَعُودُ عَلَى السَّرَطَانِ" + MAQUL[0] + ".",
     VK["amr"][1] + "; the nūn guards it, and the ya («me») is its object, in the seat of nasb" + MAQUL[1] + ".", VK["amr"][2] + "; nûn vikāye içindir, yâ (beni) mef'ûldür, mahallen mansûb" + MAQUL[2] + ".", punct="!", segments=[seg("احْمِلْ", "hamala", "verb"), seg("نِي", "pron-1s", "pron")]),
   V("حَمَلَهُ", "hamala", pre="fa", enc="هُ", encref=CRAB), F("الطَّائِرُ،", "tair"), V("طَارَ.", "tara", BB, pre="wa")]),
 ("The crab looked at the ground and saw the bones of the fish!", "Yengeç yere baktı ve balıkların kemiğini gördü!", [V("نَظَرَ", "nazara"), F("السَّرَطَانُ", "saratan-crab"), J("إِلَى", "الْأَرْضِ،", "ard", H("نَظَرَ", "looked")), V("رَأَى", "raa", CRAB, pre="fa"), O("عَظْمَ", "azm", mudaf=True), I("السَّمَكِ!", "samak")]),
 ("He said to himself: The bird ate the fish!", "İçinden dedi ki: Balıkları kuş yedi!", [V("قَالَ", "qala", CRAB, cl=QALA_W), NAFSIHI(CRAB), V("أَكَلَ", "akala", cl=MAQUL), F("الطَّائِرُ", "tair"), O("السَّمَكَ!", "samak")]),
 ("The crab took the bird's neck, and the bird fell and died.", "Yengeç kuşun boynunu tuttu; kuş düştü ve öldü.", [V("أَخَذَ", "akhadha"), F("السَّرَطَانُ", "saratan-crab"), O("عُنُقَ", "unuq", mudaf=True), I("الطَّائِرِ،", "tair"), V("سَقَطَ", "saqata", pre="fa"), F("الطَّائِرُ،", "tair"), V("مَاتَ.", "mata-die", BB, pre="wa")]),
 ("The crab went back to the fish, and they were glad.", "Yengeç balıklara döndü; balıklar sevindi.", [V("رَجَعَ", "rajaa", pre="wa"), F("السَّرَطَانُ", "saratan-crab"), J("إِلَى", "السَّمَكِ،", "samak", H("رَجَعَ", "went back")), V("فَرِحَ", "fariha", pre="fa"), F("السَّمَكُ.", "samak")]),
 ])

AR_NO = "٠١٢٣٤٥٦٧٨٩"
if __name__ == "__main__":
    for slug in RT["single"]:
        if len(sys.argv) > 1 and slug not in sys.argv[1:]: continue
        e = E[slug]
        m = manifest377(slug, e["level"], e["title"], e["sub"], e["where"], e["changed"], book=e["book"], quote=e.get("quote", ("", "", "")))
        finish377(slug, [e["title"]], [[SEN(k, en, tr, flat(ts)) for k, (en, tr, ts) in enumerate(e["S"], 1)]], e.get("new", {}), m, dict(NAFS_G, **e.get("here", {})) if any("نَفْسِهِ" in t["surface"]["full"] for _, _, ts in e["S"] for t in flat(ts)) else e.get("here"))
