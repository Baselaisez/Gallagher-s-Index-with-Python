# -*- coding: utf-8 -*-
"""(v379-BAL) The balāgha books of the Shamela dump and how each names its figures. Data only: every line was read off the book's own table of
contents; the name a chapter carries decides nothing until it stands here, because the books do not use one name for one thing
(Qudāma's «المطابق» is jinās, his «التكافؤ» is ṭibāq; al-ʿAskarī's «المماثلة» is tamthīl; Ibn al-Athīr's «الكناية» is his own)."""
import re

# id: (short key, author, death H, title as cited, tradition, role)   role: train | held (whole book kept for the measure) | verse (a didactic poem or a list, read apart)
BOOKS = {
 4341: ("ibn-al-mutazz", "ابن المعتز", 296, "البديع", "adab", "train"),
 6506: ("qudama", "قدامة بن جعفر", 337, "نقد الشعر", "adab", "train"),
 5034: ("rummani", "الرماني", 384, "النكت في إعجاز القرآن", "ijaz", "held"),
 6172: ("askari", "أبو هلال العسكري", 395, "الصناعتين", "adab", "held"),
 3977: ("ibn-rashiq", "ابن رشيق", 463, "العمدة", "adab", "held"),
 4130: ("khafaji", "ابن سنان الخفاجي", 466, "سر الفصاحة", "adab", "train"),
 2878: ("jurjani-asrar", "عبد القاهر الجرجاني", 471, "أسرار البلاغة", "jurjani", "train"),
 4455: ("jurjani-dalail", "عبد القاهر الجرجاني", 471, "دلائل الإعجاز", "jurjani", "train"),
 3287: ("usama", "أسامة بن منقذ", 584, "البديع في نقد الشعر", "adab", "train"),
 6356: ("sakkaki", "السكاكي", 626, "مفتاح العلوم", "talkhis", "train"),
 7541: ("ibn-al-athir-jami", "ضياء الدين ابن الأثير", 637, "الجامع الكبير", "adab", "train"),
 3862: ("ibn-al-athir-mathal", "ضياء الدين ابن الأثير", 637, "المثل السائر", "adab", "train"),
 6313: ("ibn-abi-al-isba", "ابن أبي الإصبع", 654, "تحرير التحبير", "badi", "train"),
 604: ("muzaffar", "المظفر العلوي", 656, "نضرة الإغريض", "adab", "train"),
 2611: ("qazwini-idah", "الخطيب القزويني", 739, "الإيضاح", "talkhis", "train"),
 6173: ("yahya-alawi", "يحيى بن حمزة العلوي", 745, "الطراز", "ijaz", "train"),
 4064: ("subki", "بهاء الدين السبكي", 773, "عروس الأفراح", "talkhis", "train"),
 3124: ("ibn-hijja", "ابن حجة الحموي", 837, "خزانة الأدب", "badi", "train"),
 5006: ("isfarayini-atwal", "عصام الدين الإسفراييني", 945, "الأطول", "talkhis", "train"),
 2458: ("abbasi", "أبو الفتح العباسي", 963, "معاهد التنصيص", "talkhis", "held"),
 8407: ("umari", "ابن عبد الحق العمري", 1024, "درر الفرائد المستحسنة", "talkhis", "train"),
 1862: ("ibn-masum", "ابن معصوم المدني", 1119, "أنوار الربيع", "badi", "train"),
 8386: ("dasuqi", "الدسوقي", 1230, "حاشية الدسوقي على مختصر المعاني", "talkhis", "train"),
}
_T = re.compile("[ً-ْٰـ]")
def fold(s): return " ".join(re.sub("[أإآٱ]", "ا", re.sub("[^ء-ي ]", " ", _T.sub("", s or ""))).replace("ى", "ي").replace("ة", "ه").split())

# the common names → our kind (searched in the folded title, first hit wins; anchored where a word would run on)
NAMES = [
 ("tashbih", "تشبيه"), ("istiara", "استعار"), ("majaz-aqli", "مجاز العقلي|المجاز العقلي|المجاز المركب العقلي|الاسناد المجازي"), ("majaz-mursal", "المرسل"), ("tarid", "^(ذكر |باب )?(ال)?تعريض$"),
 ("kinaya", "كنايه|الارداف|التتبيع"), ("tamthil", "^(ذكر |باب )?التمثيل$"),
 ("jinas", "جناس|تجنيس|المجنس|التجانس"), ("jam-tafriq-taqsim", "الجمع مع التفريق والتقسيم"), ("jam-tafriq", "الجمع مع التفريق"), ("jam-taqsim", "الجمع مع التقسيم"),
 ("tibaq", "^(ذكر |باب |نعت )?(ال)?(طباق|مطابقه|تطبيق|تكافو|طبقات التطبيق)|باب الثالث من البديع"), ("tibaq-salb", "السلب والايجاب"), ("tadbij", "تدبيج"), ("muqabala", "مقابل"),
 ("muraat-al-nazir", "مراعاه النظير"), ("tashabuh-al-atraf", "تشابه الاطراف|تناسب الاطراف"), ("irsad", "تسهيم|ارصاد"), ("tawshih", "^(ذكر |باب )?التوشيح$"), ("mushakala", "مشاكله"),
 ("muzawaja", "^(ذكر |باب )?(ال)?مزاوجه$"), ("aks", "^(ذكر |باب )?العكس( والتبديل)?$"), ("ruju", "^(ذكر |باب )?(ال)?رجوع$"), ("tawriya", "توريه"), ("istikhdam", "استخدام"),
 ("laff-nashr", "النشر|تلفيف"), ("tafriq", "^(ذكر |باب )?التفريق$"), ("taqsim", "^(ذكر |باب )?(صحه )?(ال)?(تقسيم|اقسام)$"), ("jam", "^(ذكر |باب )?الجمع$"),
 ("tajrid", "^(ذكر |باب )?التجريد$|في التجريد"), ("mubalagha", "مبالغ|^(ذكر |باب )?(الاغراق|الغلو|الغلق)|الافراط في"), ("kalami", "مذهب الكلامي"), ("husn-talil", "تعليل$"), ("tafri", "^(ذكر |باب )?التفريع$"),
 ("takid-madh", "تاكيد المدح|المدح بما يشبه الذم"), ("takid-dhamm", "تاكيد الذم"), ("hajw-fi-marid-al-madh", "(الهجو|الهجاء) في معرض المدح"), ("istitba", "استتباع"), ("idmaj", "ادماج"), ("tawjih", "^(ذكر |باب )?التوجيه$|^(ذكر |باب )?الابهام$"),
 ("hazl-jidd", "الهزل"), ("tajahul", "تجاهل"), ("qawl-mujib", "القول بالموجب"), ("ittirad", "اطراد$"), ("radd-ajuz", "رد (ال)?(عجز|اعجاز)|^(ذكر |باب )?التصدير$|رد العجز"),
 ("saj", "^(ذكر |باب )?(ال)?(سجع|تسجيع)$|ذكر السجع"), ("tarsi", "ترصيع"), ("tasri", "^(ذكر |باب )?التصريع$"), ("luzum", "لزوم ما|^(ذكر |باب )?الالتزام$"), ("muwazana", "^(ذكر |باب )?(ال)?موازنه$"), ("tashri", "^(ذكر |باب )?(التشريع|التوءم)$"),
 ("tashtir", "تشطير"), ("tasmit", "تسميط"), ("qalb", "لا يستحيل بالانعكاس"), ("iktifa", "اكتفاء"), ("iqtibas", "اقتباس"), ("tadmin", "تضمين|ايداع"), ("aqd", "^(ذكر |باب )?(ال)?عقد$"), ("hall", "^باب الحل$"), ("talmih", "^التلميح$"),
 ("iltifat", "التفات|^الالتفاف$"), ("itirad", "اعتراض"), ("tadhyil", "تذييل"), ("tatmim", "تتميم|^باب التمام$"), ("takmil", "تكميل|احتراس"), ("ighal", "ايغال"), ("tawshi", "توشيع"), ("tikrar", "تكرار"),
 ("istitrad", "استطراد"), ("tafsir", "تفسير( والتبيين)?$"), ("jam-mutalif", "المختلفه|المؤتلف"), ("ijaz", "^(ذكر |باب )?(ال)?ايجاز$"), ("musawat", "^(ذكر |باب )?المساواه$"),
 ("husn-ibtida", "حسن الابتداء|براعه الاستهلال|المبادي والمطالع"), ("takhallus", "تخلص|حسن الخروج|باب التخلص"), ("husn-khitam", "حسن (ال)?(ختام|خاتمه)|الاواخر والمقاطع"),
 ("tahakkum", "تهكم"), ("nafy-bi-ijab", "نفي الشيء"), ("tardid", "ترديد"), ("taattuf", "تعطف"), ("taghayur", "تغاير|مغايره"), ("irsal-mathal", "ارسال المثل"), ("tafwif", "تفويف"),
 ("qasr", "قصر"), ("wasl-fasl", "الفصل والوصل|الوصل والفصل"), ("istifham", "استفهام"), ("amr", "^(ال)?امر$"), ("nahy", "^(ال)?نهي$"), ("nida", "^(ال)?نداء$"), ("tamanni", "^(ال)?تمني$"), ("itnab", "اطناب"),
 ("hadhf", "حذف"), ("taqdim", "تقديم"),
]
NAMES = [(k, re.compile(r)) for k, r in NAMES]
SKIP = re.compile("^(فهرس|مقدم|مدخل|تمهيد)|ترجم|مخطوط|تحقيق|المولف|دراسه|القرن")
def by_name(title):
    f = fold(title)
    if SKIP.search(f): return None
    for k, r in NAMES:
        if r.search(f): return k
    return None

# books whose sub-headings go on with the figure until a heading that is not a part of it (RESET in extract379.py)
TREE = {2878, 6173, 4064, 5006, 8386, 8407, 6356, 7541, 3862}
# only these headings of the book are read (editor's front matter, indexes, metres left out)
RANGE = {4341: (14, 32), 3287: (3, 185), 3124: (6, 147), 1862: (4, 169), 2611: (12, 101), 8407: (92, 219), 6356: (155, 205), 4455: (9, 64), 3862: (35, 126), 7541: (25, 124)}
# headings whose name misleads, read in the book itself: heading number → kind (None: leave out)
OVER = {
 4341: {16: "tibaq", 18: "kalami", 21: "itirad", 22: "ruju", 23: "takhallus", 24: "takid-madh", 25: "tajahul", 26: "hazl-jidd", 27: "tadmin", 28: "kinaya", 29: "mubalagha", 30: "tashbih", 31: "luzum", 32: "husn-ibtida"},
 6506: {14: "mubalagha", 34: "tibaq", 39: "irsad"},                                                             # al-takāfuʾ is ṭibāq; his tawshīḥ is what others call irṣād
 3287: {19: "radd-ajuz", 50: None, 72: "muqabala", 59: "muzawaja-lafz", 63: "ruju", 143: "tikrar", 145: None, 83: None, 129: None, 148: "iltifat", 171: None},   # al-tawshīḥ, al-musāwāt: other senses
 6172: {60: "tibaq", 68: "taqsim", 71: "tafsir", 77: "tamthil", 81: "mubalagha", 82: "mubalagha", 83: "mubalagha", 89: "tarid", 93: "aks", 99: "tadhyil", 102: "tarsi", 109: "irsad", 110: "irsad", 108: "irsad", 113: "radd-ajuz",
        117: "tatmim", 119: "iltifat", 129: "istitrad", 133: "jam-mutalif", 134: "jam-mutalif", 139: "tibaq-salb", 142: "istithna", 143: "istithna", 145: "kalami", 149: "tashtir", 152: None, 156: None, 164: None, 169: None, 172: None, 173: None, 175: None, 176: None, 181: "husn-ibtida", 183: "husn-ibtida", 35: None, 185: None, 186: None},
 6313: {11: "tatmim", 34: "irsad", 65: "istithna", 64: "ruju", 41: None, 42: "taattuf", 90: "muzawaja-lafz", 22: "taqsim"},
 3124: {29: "irsad", 47: "tawjih", 25: "tawjih", 40: "istithna", 101: None, 122: "takid-dhamm", 137: None},
 1862: {15: "istikhdam", 43: "irsad", 50: "istithna", 90: "tashbih", 91: "tashbih", 93: "tashbih", 94: "tashbih", 95: "tashbih", 118: "takid-dhamm", 146: None, 63: "tashabuh-al-atraf"},
 604: {18: "jinas", 28: "istithna"},
 3977: {54: "istithna", 59: "tajahul", 48: "taqsim", 46: None},
 5034: {8: None, 5: "saj"},
 6356: {171: None, 159: "istifham", 163: "nahy", 165: "nida", 177: None},
 7541: {39: "hadhf", 40: "hadhf", 111: "saj", 113: "jinas", 27: "tashbih", 89: "tibaq", 57: "tamthil", 94: None, 95: None, 96: "taqsim", 72: None, 70: None, 53: None, 54: None, 55: None, 66: None, 67: None, 103: "irsad", 122: "tarsi", 120: "tarsi"},
 3862: {35: "saj", 39: "muwazana", 69: "hadhf", 86: "ijaz", 93: "itnab", 85: "ijaz", 106: "kinaya", 104: "kinaya", 115: "muqabala", 113: "tibaq", 116: "taqsim", 126: None, 125: "irsad", 40: None, 45: None, 100: "tikrar", 101: "tikrar", 102: "tikrar", 107: None, 112: None, 61: None, 51: None, 53: None, 56: None, 57: None},
 2611: {13: None, 14: None, 20: None, 21: None, 22: None, 23: None, 24: None, 78: None, 48: "khilaf-zahir", 83: None, 91: None, 93: "wasl-fasl", 94: "wasl-fasl", 92: None, 95: "wasl-fasl", 101: "itnab", 17: None},   # headings of the modern editor's own essays
 6173: {63: None, 174: "istiara", 175: "istiara", 213: "istiara", 382: None, 391: "hadhf", 392: "hadhf", 422: "ijaz", 423: "ijaz", 497: "itnab", 337: None, 363: None, 368: "taqdim", 480: None},
 4064: {167: "tamthiliyya", 168: "istiara", 166: "istiara", 213: "qalb", 220: "hall", 171: "majaz-ziyada", 143: "wasl-fasl", 156: "tashbih", 157: "tashbih", 158: "tashbih", 159: "tashbih", 132: "amr", 134: "nahy", 138: "nida", 109: "qasr", 110: "qasr", 111: "qasr", 113: "qasr", 79: "iltifat", 78: "khilaf-zahir"},
 5006: {66: "tashbih", 67: "tashbih", 73: "tamthiliyya", 77: "majaz-ziyada", 50: "qasr", 53: "istifham", 58: "wasl-fasl", 117: "qalb", 124: "hall", 205: "ijaz", 282: "muzawaja", 305: "saj", 307: "muwazana", 295: "tajahul", 221: None, 271: "majaz-ziyada", 272: None, 172: None, 197: "wasl-fasl", 198: "wasl-fasl", 199: "wasl-fasl", 201: "wasl-fasl", 203: "wasl-fasl", 192: "qasr", 211: "itnab", 212: "tikrar"},
 8386: {2: None, 56: None, 154: "ijaz", 157: "itnab", 105: None, 125: "qasr", 126: "qasr", 127: "qasr", 134: "amr", 135: "nahy", 136: "nida", 132: "tamanni", 149: "wasl-fasl", 140: "wasl-fasl", 141: "wasl-fasl", 142: "wasl-fasl", 143: "wasl-fasl", 144: "wasl-fasl", 145: "wasl-fasl", 146: "wasl-fasl", 147: "wasl-fasl", 148: "wasl-fasl", 150: "wasl-fasl", 151: "wasl-fasl", 204: "tamthiliyya", 206: None, 207: None, 209: "majaz-ziyada", 28: None},
 8407: {209: None, 213: None, 215: None, 210: None, 211: None, 212: None, 218: None, 219: None, 177: "istiara", 189: "jinas", 132: None, 159: None, 161: None, 145: None},   # one line of the poem names several figures at once
}
# the Maʿāhid: number of the shāhid → the figure ʿAbd al-Raḥīm al-ʿAbbāsī himself names in his «والشاهد فيه …» (read one by one; what he gives for eloquence, for
# defining or indefinite nouns, or no statement, is left out). The dump's copy ends with the second volume, no. 127.
MAAHID = {13: "majaz-aqli", 14: "majaz-aqli", 15: "hadhf", 23: "taqdim", 26: "khilaf-zahir", 27: "khilaf-zahir", 28: "khilaf-zahir", 29: "iltifat", 30: "iltifat", 31: "qalb", 32: "qalb",
 33: "hadhf", 34: "hadhf", 35: "hadhf", 39: "taqdim", 40: "taqdim", 44: "hadhf", 45: "hadhf", 46: "tamanni", 47: "wasl-fasl", 48: "wasl-fasl", 49: "wasl-fasl", 51: "wasl-fasl", 52: "wasl-fasl", 53: "wasl-fasl",
 63: "ijaz", 64: "ighal", 65: "ighal", 66: "tadhyil", 67: "takmil", 69: "itirad", 70: "ijaz", 72: "itnab", 73: "tashbih", 74: "tashbih", 75: "tashbih", 76: "tashbih", 77: "tashbih", 78: "tashbih", 79: "tashbih",
 80: "tashbih", 81: "tashbih", 82: "tashbih", 83: "tashbih", 84: "tashbih", 86: "tashbih", 87: "tashbih", 88: "tashbih", 89: "tashbih", 90: "tashbih", 91: "tashbih", 92: "tashbih", 93: "tashbih", 94: "tashbih",
 95: "tashbih", 96: "tashbih", 97: "istiara", 98: "istiara", 99: "istiara", 100: "istiara", 101: "istiara", 102: "istiara", 103: "istiara", 104: "istiara", 105: "istiara", 106: "istiara", 107: "istiara", 108: "istiara",
 109: "istiara", 110: "istiara", 111: "istiara", 112: "kinaya", 114: "tibaq", 115: "tibaq", 117: "muraat-al-nazir", 118: "irsad", 119: "mushakala", 120: "muzawaja", 12: None, 122: "istikhdam", 123: "istikhdam",
 124: "laff-nashr", 125: "jam", 126: "tafriq", 127: "taqsim"}
MAAHID_P = {(45, 256): "hadhf", (45, 260): "qasr", (12, 257): "ruju"}      # numbers misprinted twice, told apart by the page
# where a book's chapter ends though the next heading names no figure (read off each book's own table of contents)
RESET = {6173: "^الفصل|^الصنف|^المقدمه|^القانون|^الجهه|الافتتاح|^المرتبه .* (علم|تحقق)|^النكته .*(خلق|التوحيد|الارض|علم الله|تنزيه|ابليس|الانبياء|الرسول)|المجري",
 3862: "^النوع|المجلد|المقاله|محتويات", 7541: "^النوع|من النوع الثالث في (الاخبار|عكس|الحمل)", 6356: ".", 8386: "فهرس|^-|في حسن الابتداء",
 5006: "مقدمه|الفصاح|البلاغ|الخطبه|تسميه|تنافر|غرابه|المخالفه|الكراهه|خلوصه|النظم$|الانتقال|ملكه|مقتضي|طرفان$|الاحتراز|ذكره|تعريفه|^فبالاضمار|الخطاب|^وبال|الاستغراق|تنكيره|وصفه|توكيده|بيانه|الابدال|العطف$|الفصل$|كلمه كل|متشابهات|تاخيره|ما ينبغي|ينبغي",
 8407: "^(٢[٠-٩]|٣[٠-٣]|٣٥|٤٨|٦[١-٧]) |تتمه", 4064: "فهرس|ينبغي|فصل \\[ما ينبغي", 2878: "هذا كلام في ذكر|تقسيم المجاز|^فصل اخر|^فصل في$"}
SUB = [("^منها: الامر|انواع الطلب: الامر", "amr"), ("^منها: النهي|انواع الطلب: النهي", "nahy"), ("^منها: النداء|انواع الطلب: النداء", "nida"), ("^القلب$", "qalb"), ("^الحل$", "hall"), ("^منه التوجيه$", "tawjih"), ("^منه التجريد$", "tajrid")]
# a chapter that runs on into another subject without a heading: (book, kind) → the first page no longer read
CUT = {(6356, "nida"): 323, (6356, "kinaya"): 414, (1862, "ruju"): 359}      # Ibn Maʿṣūm leaves the rujūʿ on p. 358 for a long anthology
OVER[8407].update({217: None})      # the poem's line on borrowings: thefts, not iqtibās
