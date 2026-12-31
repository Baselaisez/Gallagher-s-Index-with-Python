"""``Itar495``: the frames (إطار) a certain office stands in, one object each (v495-MOT, third reading).

A proof of ``burhan495`` may call a word «certain» (kesin) only inside one of these frames.  A frame is a short sentence plan that accounts for **every**
word of its clause: from where the clause opens (the start of the sentence, or the end of a clause a frame has read) to where it ends (the end, a stop, or
«و، ف، ثم» before a new verb).  One word it cannot place, and the frame says nothing; what stands outside every frame is «likely».  The *phrase* frames
(a letter and its noun, an annexation, a quality or a joined noun in jarr, a call) are closed in themselves: nothing outside the phrase changes them.

``read(s)`` gives ``{i: [(office, governor, frame), …]}``.  Twin of the page's class of the same name."""

from __future__ import annotations

import re
from typing import Callable, Dict, List, NamedTuple, Optional, Tuple

from .nahw374 import Sentence, Word
from .rul376.harf import t

Item = Tuple[int, str, int]                 # the word, its office, the word that governs it
Span = Optional[Tuple[int, List[Item]]]     # where the plan has come to, and what it has placed


def words(x: str) -> str:
    return "^(?:" + "|".join(x.split()) + ")$"


#: things that can be seen or handled, and what is read, said or learnt: as an object they are nothing else
SHAY = words("كتاب كتب درس دروس قلم اقلام دفتر دفاتر رساله رسائل قصه قصص حكايه جمله كلمه كلمات سوره ايه قصيده بيت بيوت باب ابواب نافذه مفتاح كرسي طاوله سرير غرفه "
             "صندوق سفينه سياره سيارات سفن دراجه طائره حقيبه حقائب كيس شبكه حبل سكين سيف قوس رمح ثوب ثياب قميص حذاء عمامه رداء خاتم سوار قلاده مراه ساعتي خبز لحم سمك سمكه ارز لبن حليب "
             "ماء شاي قهوه عصير عسل زيت ملح سكر تفاحه تفاح تمر تمره موز موزه برتقاله عنب تين رمان بيض بيضه جبن طعام فاكهه ثمر ثمره حبه قمح شجره شجر اشجار ورده زهره ازهار ورق ورقه غصن عشب "
             "حجر حجاره طين حطب خشب جدار سور قصر قصور مسجد مدرسه مستشفي مدينه قريه بئر جسر نهر بحر جبل كلب قط قطه حصان فرس ناقه جمل بقره غنم شاه خروف كبش عجل ثور حمار اسد ذئب ثعلب ارنب طائر طير عصفور "
             "حمامه دجاجه غراب هدهد حيه حوت نمله صنم اصنام هديه جائزه نقود دينار درهم كنز صوره لوحه خريطه مجله صحيفه جريده كوب كاس طبق قدر ملعقه مصباح شمعه نار شمس قمر نجم سماء كعبه قران توراه انجيل "
             "سؤال جواب خبر نصيحه راس وجه يد قلب عين لسان فم كره لعبه هاتف حاسوب بستان حديقه حقل مزرعه طريق سجن فاس وتر عقد جره منبر حمامه")
#: what is heard, owned or believed: an object only where it is definite or annexed, and never of a verb of its own root
MANA = words("الله رب كلام صوت علم مال رزق اسم حديث دين عذاب نعمه بلد حيوان امر قول خير حرث حبال عظم حديد صنم كوكب")
#: persons; without «ال» or an annexed noun only those no one is «while a …»
SHAKHS = words("ولد اولاد بنت بنات رجل رجال امراه نساء طفل اطفال طفله طالب طلاب طالبه طالبات تلميذ تلاميذ معلم معلمه معلمين مدرس استاذ شيخ امام ملك امير وزير قاضي طبيب طبيبه مهندس تاجر فلاح نجار خباز خياط حارس خادم جندي جنود جيش عدو "
               "لص سارق صديق صديقه اصدقاء جار جاره جيران ضيف ضيوف مسافر مريض فقير فقراء مسكين يتيم غني غلام صبي فتي شاب ناس قوم اب ام اخ اخت عم خال جد ابن زوج زوجه والد والده رسول نبي اسره عائله امه شاعر كاتب عالم علماء عامل عمال مدير رئيس سائق عبد خليفه مؤمن كافر كفار اخوه ابناء")
RAJUL = words("رجل امراه ولد بنت ضيف لص")
#: verbs that take one object and no measure, no second object, no new state of their subject
FIIL = words("كتب قرا حفظ فهم اكل شرب فتح اغلق اقفل اخذ حمل كسر قطع غسل طبخ لبس خلع باع اشتري زرع حصد سقي ذبح صاد بني هدم حفر رسم نظف رتب مزق حرق احرق اطفا اوقد فقد نسي ترجم شرح درس تعلم راجع سمع "
             "ركب دخل زار نصر ضرب قتل شكر مدح ذم كلم خاطب نادي ساعد اعان اكرم احب كره ابغض احترم اطاع عصي لقي قابل استقبل ودع دعا سال حرس حمي انقذ خدم رحم ظلم حسد خدع غلب هزم اسر حبس قبل صاحب رافق تبع انتظر "
             "عرف نقل دفع جمع رمي سرق وجد راي شاهد رعي قاد ساق ذكر حمد خاف بلع قصد ورث اخرج ادخل اراد طلب نصح نفع علق استعمل استعار امسك صنع عبد")
#: verbs whose noun in rafʿ is no plain doer: they are, or may be used as, sisters of «كَانَ», «كَادَ», «نِعْمَ»; and forms that are names as well
MASHKUK = words("كان ليس صار اصبح امسي اضحي ظل بات زال دام برح فتئ انفك بقي عاد رجع غدا راح اض استحال تحول انقلب ارتد كاد اوشك كرب عسي طفق جعل انشا هب شرع علق حري اخلولق نعم بئس ساء حبذا كفي زاد نقص امتلا ملا فاض قال زعم حكي قيل تعالي")
ISMFIIL = words("[وف]?(?:يزيد|يحيي|يعيش|يعمر|تغلب|احمد|اشرف|اكرم|اسعد|ينبع|ايمن|امجد|انور|ياسر|ينع)")
#: what is said, written or read may begin right after these
KALAM = words("كتب قرا انشد اجاب نادي صاح روي ذكر سمع علم راي وجد كرر ردد هتف سال اخبر تلا نقش اعلن ظن همس دعا غني")
#: words of time and place that stand in naṣb of themselves, and take the noun after them in jarr
MAKAN = words("[وف]?(?:امام|خلف|تحت|فوق|بين|عند|مع|حول|وراء|جنب|قرب|قبل|بعد|داخل|خارج|وسط|يوم|ليله|كل|طوال|خلال|اثناء|نصف|ربع)")
#: and those that stand alone
WAQT = words("(?:اليوم|الليله|امس|غدا|الان|صباحا|مساء|ليلا|نهارا|ظهرا|عصرا|فجرا|يوما|كثيرا|قليلا|جيدا|سنين|سنوات|اياما|عاما|شهرا|شهورا|ساعه|سنه|جدا|ايضا|سريعا|احيانا|دائما|مبكرا|معا)")
#: qualities that last: no one is «while large, while new», so after an object they are its naʿt
SABIT = words("كبير صغير جديد قديم طويل قصير جميل قبيح عظيم واسع ضيق سهل صعب مفيد نافع لذيذ ثقيل خفيف رخيص ثمين عميق عالي مرتفع ممتع واضح رائع عجيب ابيض اسود احمر اخضر ازرق اصفر حلو مر طيب مشهور")
#: qualities the lexicon does not always mark
SIFA = words("مريض وحيد حار بارد امين حفيظ عليم كريم بخيل فقير غني سعيد حزين فرح غضبان نائم جالس واقف قوي ضعيف كثير قليل قريب بعيد مظلم نظيف وسخ حاضر غائب صادق كاذب شجاع جبان رحيم ذكي غبي تعب جائع شبعان عطشان عاقل جاهل")
#: qualities that are as well said of the act («كَانَ قَلِيلًا يَضْحَكُ»): khabar only where the sentence ends with them
HALUHU = words("قديم حديث كثير قليل نادر سريع بطيء قريب بعيد دائم مبكر متاخر غالب تقريب طويل قصير وحيد سوي حقيقي ظاهر")
#: parts and measures that, without «ال», are as well the manner of the act («يَدًا بِيَدٍ، وَجْهًا لِوَجْهٍ، جُمْلَةً»)
ADAWAT = words("يد وجه راس عين فم لسان قلب جمله كلمه حرف باب بيت خبر سر جدار حب حبه قدر كاس طبق كيس صندوق حجر دينار درهم نقود هديه جائزه غصن ورقه")
#: names an oath is sworn by: «وَ» before them may be the letter of the oath
QASAM = words("الله رحمن رب نبي رسول كعبه قران مصحف سماء شمس قمر ليل نهار نجم فجر ضحي عصر طور تين زيتون سلام")
#: nouns that are feminine without a sign
MUANNATH = words("صحراء شمس نار ارض سماء عين يد اذن نفس روح حرب بئر دار ريح طريق سوق سكين كاس عصا بنت اخت ام")
HURUF = "^[وف]?(?:من|الي|عن|علي|في)$"
QADIMA = words("[وف]?(?:قد|لقد|سوف|لم|لن|لا|هل|ثم)")
KAN = "^[وف]?(?:كان|كانت|يكون|تكون|ليس|ليست)$"


# ── the words
def tan(r: Word) -> bool:
    return t("[\u064B-\u064D]\u0651?[اى]?$|[اى]\u064B$|[\u064C\u064D]و$", r.w)


def stem(r: Word) -> str:
    """Its letters without «و، ال», the pronoun and the alif of the tanwīn."""
    b = r.b
    if t("^[وفبلك]?الله$", b):
        return "الله"
    if r.joined and (r.al or not t(SHAY, b) and not t(SHAKHS, b)):
        b = b[1:]
    if r.fused:
        b = re.sub("^[بلك]", "", b)
    b = re.sub("^ال|^لل", "", b)
    if r.enc and b.endswith(r.enc):
        b = b[:-len(r.enc)]
        return re.sub("ت$", "ه", b) if t("[^ا]ت$", b) and not t("^(?:صوت|بيت|بنت|اخت|وقت|حوت|زيت|موت)$", b) else re.sub("[اوي]$", "", b) if t("^(?:اب|اخ)[اوي]$", b) else b
    return re.sub("ا$", "", b) if t("\u064B[اى]$|[اى]\u064B$", r.w) else b


def root(r: Word) -> str:
    from .burhan495 import root as one
    return one(r)


def quality(r: Word) -> bool:
    b = re.sub("ه$", "", stem(r))
    return bool(r.adj or r.act or r.fayl or r.nis or t(SABIT, b) or t(SIFA, b)) and not r.verb


def built(r: Word) -> bool:
    from .burhan495 import ISM, PRON
    return r.pron or t(ISM, r.b) or t(PRON, r.b)


def shows(r: Word, case: str) -> bool:
    """The case is written on the word and is this one."""
    from .burhan495 import marked
    return r.noun and not built(r) and (marked(r.w) or bool(r.enc)) and r.v == case and not (r.enc and case == "raf" and t("ا(?:ه|ها|هم|هما|ك|كم|نا)$", r.b)) and not r.enc == "ي"


def owned(r: Word) -> bool:
    """A pronoun is annexed to it, whether the page found it or not («يَدِهِ»)."""
    return bool(r.enc) or t("[\u064E\u064F\u0650]ه[\u064F\u0650]$|[\u064E\u064F\u0650]ه[\u064F\u0650]م\u0652?$", r.w)


def raji(r: Word) -> bool:
    """It carries a pronoun of the absent («بَيْتِهِ، مِنْهُ»), which may go back to a noun before it."""
    return r.enc.startswith("ه") or owned(r) and not r.enc or (r.pron or r.verb) and t("..?ه(?:ا|م|ما|ن)?$", r.b)


def fem(r: Word) -> bool:
    return t("ة", r.w) or t("ات$", r.b) or t(MUANNATH, stem(r)) or bool(r.enc) and t("ت" + r.enc + "$", r.b)


def agrees(n: Word, q: Word) -> bool:
    """A feminine quality for a feminine noun, a masculine one for the rest."""
    return fem(n) == fem(q)


def common(p: Word) -> bool:
    """A noun we know, and no name: with no tanwīn and no «ال» it is annexed to what follows."""
    x = stem(p)
    return t(SHAY, x) or t(SHAKHS, x) or t(MANA, x) or t(MAKAN, x) or t(MUDAF, x) and not t("^(?:[وف]\u064E)?أُخَر", p.w)


#: nouns that are mostly heard annexed
MUDAF = words("كل بعض جميع غير اهل صاحب اصحاب اسم حرف علم طلب قول فعل عمل حق نور ضوء صوت لون طعم رائحه اول اخر وقت زمن شهر سنه عام يوم ليله ساعه رب عبد ابن بنت راس قلب وجه ارض دار سوق وسط اخي ابي ذو ذا ذي ذات احد احدي نصف معني سبب باب حب خوف عدد")


# ── the phrases
def naat(s: Sentence, h: int, k: int, case: str) -> bool:
    """Word k is a quality of the noun h: written in the same case, as definite as it, and agreeing with it; after an object only a quality that lasts."""
    n, q = s[h], s[k]
    if not q or not shows(q, case) or q.joined or q.fused or q.enc or not quality(q) or quality(n) and not t(SHAY, stem(n)) and not t(SHAKHS, stem(n)) or t(SHAKHS, stem(q)) or not agrees(n, q):
        return False
    d = n.al or bool(n.enc) or n.propn or h + 1 < k and s[h + 1].noun and s[h + 1].v == "jarr" and not tan(s[h + 1])
    if d:
        return q.al
    return not q.al and tan(q) and (h + 1 < k or tan(n)) and (case != "nasb" or t(SABIT, re.sub("ه$", "", stem(q))))


def np(s: Sentence, k: int, case: str) -> Span:
    """A noun with its case written, the nouns it is annexed to, and its qualities."""
    r = s[k]
    if not r:
        return None
    if t("^" + ("[بلك]?" if case == "jarr" else "") + "(?:هذا|هذه|ذلك|تلك)$", r.b) and s[k + 1] and s[k + 1].al and shows(s[k + 1], case) and not r.stop:
        return k + 2, []
    if not shows(r, case):
        return None
    out: List[Item] = []
    e = k + 1
    if not (tan(r) or r.al or owned(r) or r.propn):
        if r.stop or not s[k + 1] or s[k + 1].fused or s[k + 1].joined:
            return None
        x = np(s, k + 1, "jarr")
        if not x or not idafa(s, k + 1):
            return None
        out = [(k + 1, "mudafIlayh", k)] + x[1]
        e = x[0]
    while e < len(s) and not s[e - 1].stop and naat(s, k, e, case):
        out.append((e, "nat", k))
        e += 1
    return e, out


def idafa(s: Sentence, i: int) -> bool:
    """The noun in jarr at i can be in jarr by nothing but the noun before it.  That one has dropped its tanwīn: on a kasra, on a ḍamma, or on a fatḥa
    where nothing puts it in jarr itself (a diptote in jarr wears a fatḥa and is annexed to nothing: «أَسْوَاقُ إِسْطَنْبُولَ الْقَدِيمَةِ»)."""
    r, p = s[i], s[i - 1]
    if not p or p.stop or not p.noun or p.pron or p.al or p.enc or tan(p) or built(p) or not shows(r, "jarr") or r.fused or r.joined or r.b == "امس":
        return False
    if t("\u0650\u0651?$", p.w):
        return not t("^[وفبلك]?امس$", p.b) and not p.propn and not t("انِ$|\u064Eي\u0652نِ$", p.w) and not (s[i - 2] and s[i - 2].b == "يا")
    if common(p):
        return True
    if p.propn or r.b.endswith("ات") or r.enc and t("ات" + r.enc + "$", r.b):
        return False
    q = s[i - 2]
    return t("\u064F\u0651?$", p.w) or t("[^ن]\u064E\u0651?$", p.w) and not p.fused and not p.joined and not p.jarr and (
        not q or q.stop or q.verb or q.noun and q.v != "jarr" and (q.al or bool(q.enc) or tan(q)))


def pp(s: Sentence, k: int) -> Span:
    """A letter of jarr and its noun, a letter with its pronoun, or a word of place or time with the noun annexed to it."""
    r = s[k]
    if not r or r.joined and not t(HURUF, r.b) and not r.pron:
        return None
    if r.pron:
        return k + 1, []
    if not r.noun and not r.verb and t(HURUF, r.b) and not r.stop:
        n = s[k + 1]
        if n and n.noun and n.propn and not n.al and not n.enc and n.w.endswith("\u064E"):
            return k + 2, []                        # «إِلَى مِصْرَ»: a name, with a fatḥa for its kasra
        x = np(s, k + 1, "jarr")
        return (x[0], [(k + 1, "majrur", k)] + x[1]) if x else None
    if r.noun and r.fused:
        return np(s, k, "jarr")
    if r.noun and t(MAKAN, r.b) and r.v == "nasb" and not tan(r) and not r.stop:
        x = np(s, k + 1, "jarr")
        return (x[0], [(k + 1, "mudafIlayh", k)] + x[1]) if x else None
    if r.noun and r.enc and t(MAKAN, r.b[:-len(r.enc)]):
        return k + 1, []
    return None


def lam(v: Word) -> bool:
    """«لِيَدْرُسَ»: a clause of purpose, that hangs on the act before it."""
    return t("^لِ[يتن]", v.w) and "منصوب" in v.L


def closes(s: Sentence, k: int) -> bool:
    """The clause is over at k: the sentence ends, a stop is written, «و، ف، ثم» opens a new verb, or a purpose is named."""
    if k >= len(s) or s[k - 1].stop:
        return True
    x, y = s[k], s[k + 1]
    if t("^و(?:لكن|هو$|هي$|هم$)", x.b):
        return True
    return x.verb and (x.joined or lam(x) or t("^[وف]\u064E[وف]", x.w)) or t("^(?:ثم|[وف](?:قد|لم|لن|لا|ما))$", x.b) and bool(y) and y.verb


def rest(s: Sentence, k: int, h: int = -1, case: str = "", plain: bool = False, g: int = -1) -> Span:
    """What may follow when the frame has its nouns: jarr phrases, words of time, the verb's own maṣdar (g), one quality in naṣb (a ḥāl), one noun joined to h.  All of it, or nothing."""
    out: List[Item] = []
    hal = False
    while not closes(s, k):
        r = s[k]
        x = pp(s, k)
        if x:
            if plain and any(raji(s[j]) for j in range(k, x[0])):
                return None
            k, out = x[0], out + x[1]
        elif r.noun and t(WAQT, r.b) and (r.v == "nasb" or t("^(?:امس|الان)$", r.b)):
            k += 1
        elif g >= 0 and r.noun and shows(r, "nasb") and tan(r) and not r.joined and r.root and root(r) == root(s[g]) and not quality(r):
            k, g = k + 1, -1                        # «غَضِبَ غَضَبًا شَدِيدًا»: its own maṣdar, and its quality
            if k < len(s) and not s[k - 1].stop and shows(s[k], "nasb") and tan(s[k]) and not s[k].joined and quality(s[k]):
                k += 1
        elif not plain and not hal and r.noun and shows(r, "nasb") and tan(r) and not r.joined and quality(r):
            k, hal = k + 1, True
        elif h >= 0 and atf(s, h, k, case) and closes(s, k + 1):
            if case != "nasb":                      # after an object «وَالْقَلَمَ» may be «together with the pen»
                out.append((k, "atf", h))
            k += 1
        else:
            return None
    return k, out


def atf(s: Sentence, h: int, k: int, case: str) -> bool:
    """«وَ» and a noun we know, in the case of the noun h and as definite as it, right after its phrase."""
    r, n = s[k], s[h]
    if not r or not shows(r, case) or not t("^و\u064E", r.w) or r.fused:
        return False
    if r.al:
        return r.b.startswith("وال") and n.al and not t(QASAM, stem(r))
    x = re.sub("^و", "", r.b)
    x = re.sub("ا$", "", x) if t("\u064B[اى]$|[اى]\u064B$", r.w) else x
    return tan(r) and tan(n) and (r.propn and n.propn or not n.propn and (t(SHAY, x) or t(SHAKHS, x)))


# ── the verb
def voiced(v: Word) -> bool:
    """Its vowels are written, so its voice is known: no letter but the last and the long vowels stands bare."""
    w = v.w
    last = max((k for k, c in enumerate(w) if t("[ء-غف-ي]", c)), default=-1)
    for k in range(last):
        c, p = w[k], w[k - 1] if k else ""
        if t("[ء-غف-ي]", c) and not t("[اىآ]", c) and not t("[\u064B-\u0652\u0670]", w[k + 1]) and not (c == "و" and p == "\u064F") and not (c == "ي" and p == "\u0650"):
            return False
    return True


def verb(v: Optional[Word]) -> bool:
    from .burhan495 import passive, verb as full
    return full(v) and bool(v) and not passive(v) and voiced(v) and not t(MASHKUK, v.lem) and not t(ISMFIIL, v.b) and bool(v.lem) and not t("^[وف]?ل[يتن]", v.b)


def qadima(s: Sentence, k: int, doer: bool = True) -> int:
    """Where the verb of a main clause stands, when only words that change nothing are before it."""
    x = s[k]
    if x and x.noun and t("^(?:اليوم|الليله|امس|غدا|الان)$", x.b) and not x.stop:
        k += 1
    elif x and not x.verb and t(HURUF, x.b):
        y = pp(s, k)
        if y and (s[y[0] - 1].al or s[y[0] - 1].enc) and s[y[0]] and s[y[0]].verb and not s[y[0] - 1].stop and t("فعل ماض", s[y[0]].L):
            k = y[0]
    while s[k] and not s[k].verb and not s[k].stop and t(QADIMA, s[k].b):
        k += 1
    return k if s[k] and s[k].verb else -1


def sets(s: Sentence, k: int) -> Span:
    """The verb has said its doer in itself, or hides it: its object, if it has one, and the rest."""
    from .burhan495 import third
    v = s[k]
    if not verb(v):
        return None
    if v.stop:
        return k + 1, []
    x = obj(s, k, k + 1) if not third(v) or "وفاعله" not in v.L else None
    if x:
        y = rest(s, x[0], k + 1, "nasb")
        return (y[0], x[1] + y[1]) if y else None
    return rest(s, k + 1)


def obj(s: Sentence, k: int, i: int) -> Span:
    """The noun in naṣb at i is what the act of verb k falls on: a thing or a person we know, or a name with its tanwīn, after a verb of one object."""
    v, r = s[k], s[i]
    if r and t("^(?:هذا|هذه)$", r.b) and t(FIIL, v.lem) and not v.enc:
        return np(s, i, "nasb")
    if not r or not shows(r, "nasb") or r.joined or not t(FIIL, v.lem) or v.enc:
        return None
    x = np(s, i, "nasb")
    if not x or r.root and root(r) == root(v) and not (r.al or r.enc):
        return None
    b = stem(r)
    amr = "فعل امر" in v.L
    thing, man = t(SHAY, b), t(SHAKHS, b)
    if thing and tan(r) and t(ADAWAT, b) and x[0] == i + 1:
        return None
    if not (thing or man and (r.al or r.enc or t(RAJUL, b) or x[0] > i + 1 and not tan(r) and not amr) or r.propn and (tan(r) or not r.al and not r.enc) and not quality(r)
            or t(MANA, b) and not tan(r) and not (b == "رب" and amr) and not (t(KALAM, v.lem) and t("^(?:كلام|قول|صوت|حديث)$", b) and v.lem != "سمع")):
        return None
    y = s[x[0]]
    if y and not s[x[0] - 1].stop and y.b == r.b:
        return None                 # «صَفْحَةً صَفْحَةً»
    return x[0], [(i, "maful", k)] + x[1]


# ── the frames
class Itar(NamedTuple):
    id: str
    ex: Tuple[str, int, str]                        # a sentence, the word and the office it is asked of
    at: Callable[[Sentence, int], Span]


def f_fail(s: Sentence, k: int) -> Span:
    """[قَدْ، لَمْ …] verb + doer + [object] + rest"""
    from .burhan495 import third
    j = qadima(s, k)
    v = s[j] if j >= 0 else None
    if not verb(v) or v.stop or not third(v):
        return None
    i, out, far = j + 1, [], False
    x = pp(s, i)
    if x and not s[x[0] - 1].stop:                  # «دَخَلَ فِي الْبَيْتِ رَجُلٌ»
        i, out, far = x[0], x[1], True
    d = np(s, i, "raf")
    if not d or s[i].joined or t("^(?:نحو|مثل)$", s[i].b):
        return None
    r, e = s[i], d[0]
    if far and (t(KALAM, v.lem) or quality(r) and not r.al or not (t(SHAKHS, stem(r)) or t(SHAY, stem(r)) or r.propn) or not closes(s, e)):
        return None
    out = out + [(i, "fail", j)] + d[1]
    o = obj(s, j, e) if s[e] and not s[e - 1].stop else None
    if o:
        y = rest(s, o[0], e, "nasb")
        return (y[0], out + o[1] + y[1]) if y else None
    if raji(r):
        return (e, out) if closes(s, e) else None   # «رَجَعَ يَدُهُ فَارِغَةٌ»: such a noun may open a clause of state
    n = s[e]
    if n and not s[e - 1].stop and t("^(?:عرف|علم|سمع|راي|ظن|ايقن|فهم)$", v.lem) and t("^أَنَّ$", n.w) and f_inna(s, e):
        return e, out                               # «عَرَفَ زَيْدٌ أَنَّ …»: what he knew is a whole frame of its own
    y = rest(s, e, i, "raf", False, j)
    if not y or t(KALAM, v.lem) and y[0] > e and not (s[e].noun and s[e].v == "nasb"):
        return None                                 # «قَرَأَ الْحَمْدُ لِلَّهِ»: what was read
    return y[0], out + y[1]


def f_maful(s: Sentence, k: int) -> Span:
    """[قَدْ، لَمْ …] a verb that carries its doer + object + rest"""
    j = qadima(s, k)
    return sets(s, j) if j >= 0 else None


def f_ism(s: Sentence, k: int) -> Span:
    """a definite noun or a pronoun that opens + a verb that hides its doer + object + rest: the object is proved, the opening noun is not"""
    from .burhan495 import PRON, third
    r = s[k]
    if not r or r.stop:
        return None
    if r.noun and t(PRON, r.b):
        e = k + 1
    else:
        x = np(s, k, "raf")
        if not x or not (r.al or r.enc or r.propn) or s[x[0] - 1].stop:
            return None
        e = x[0]
    while s[e] and t("^(?:قد|سوف|لم|لن|لا)$", s[e].b):
        e += 1
    return sets(s, e) if s[e] and s[e].verb and not s[e].joined and not (third(s[e]) and "وفاعله" in s[e].L) else None


def khabar(s: Sentence, i: int, h: int, case: str, office: str, g: int) -> Span:
    """The khabar in its case, right after the ism h: a quality that agrees with it and the rest, or a noun we know that ends the clause, with or without qualities."""
    r = s[i]
    if r and shows(r, case) and not tan(r) and not r.al and not r.joined and not r.fused and (t(SHAKHS, stem(r)) or t(SHAY, stem(r)) or stem(r) == "رب"):
        x = np(s, i, case)                          # «إِنَّ اللهَ رَبُّ الْقَمَرِ»: it stands, and is not named
        return x if x and closes(s, x[0]) else None
    if not r or not shows(r, case) or not tan(r) or r.joined or r.fused or t(WAQT, r.b):
        return None
    if quality(r) and not t(SHAKHS, stem(r)):
        n = s[i + 1]
        one, two = re.sub("ه$", "", stem(r)), re.sub("ه$", "", stem(n)) if n else ""
        if t("^(?:قريب|بعيد)$", one) and n and not r.stop and t("^(?:من|عن)$", n.b) and agrees(s[h], r):
            y = rest(s, i + 1, -1, "", True)
            return (y[0], [(i, office, g)] + y[1]) if y else None
        if (t(SIFA, one) or t(SABIT, one)) and not t(HALUHU, one) and n and not r.stop and shows(n, case) and tan(n) and not n.joined and (t(SIFA, two) or t(SABIT, two)) and agrees(s[h], r) and agrees(r, n) and closes(s, i + 2):
            return i + 2, [(i, office, g)]          # «كَانَ حَفِيظًا عَلِيمًا»
        if not agrees(s[h], r) or t(HALUHU, re.sub("ه$", "", stem(r))) and not closes(s, i + (2 if s[i + 1] and s[i + 1].b == "جدا" else 1)):
            return None
        y = rest(s, i + 1, -1, "", True)
        return (y[0], [(i, office, g)] + y[1]) if y else None
    if not (t(SHAKHS, stem(r)) or t(SHAY, stem(r))):
        return None
    x = np(s, i, case)
    if not x:
        return None
    e = x[0]
    while not closes(s, e) and shows(s[e], case) and tan(s[e]) and not s[e].joined and quality(s[e]) and agrees(r, s[e]):
        e += 1                                      # «كَانَ نُوحٌ رَجُلًا صَالِحًا»: the qualities are read, and not named
    if not closes(s, e) and s[e].b == "من" and t(SHAKHS, stem(r)) and not t("^(?:طفل|ولد|غلام|صبي|فتي|شاب|بنت)", stem(r)):
        y = rest(s, e, -1, "", True)
        e = y[0] if y else e
    return (e, [(i, office, g)] + x[1]) if closes(s, e) else None


def nasikh(s: Sentence, g: int, case: str, ism: str, kh: str, khcase: str) -> Span:
    """the noun of «كَانَ» or «إِنَّ» + its khabar: a noun, a jarr phrase, or a verb that hides its doer"""
    from .burhan495 import zarf
    i = g + 1
    r = s[i]
    x = np(s, i, case)
    if not x or r.joined or s[x[0] - 1].stop or case == "nasb" and zarf(r) or not (r.al or r.enc or r.propn or not tan(r)):
        return None
    e = x[0]
    if not (r.al or r.enc or r.propn) and (tan(s[e - 1]) or not (s[i + 1].al or s[i + 1].enc or s[i + 1].propn or s[e - 1].al)):
        return None
    out = [(i, ism, g)] + x[1]
    y = khabar(s, e, i, khcase, kh, g)
    if not y and (t(SHAKHS, stem(r)) or t(SHAY, stem(r)) or r.propn):
        if pp(s, e):
            y = rest(s, e, -1, "", True)
        elif s[e] and s[e].verb and not s[e].joined and t("فعل مضارع", s[e].L) and "وفاعله" not in s[e].L and t("^[يت]", s[e].b):
            y = sets(s, e)
    return (y[0], out + y[1]) if y else None


def f_kana(s: Sentence, k: int) -> Span:
    """[قَدْ، لَمْ …] «كَانَ» + its noun + its khabar"""
    from .burhan495 import KANA
    j = qadima(s, k)
    v = s[j] if j >= 0 else None
    if not v or v.stop or v.enc or KANA not in v.L or not t("^[وف]?(?:كان|كانت|يكون|تكون|يكن|تكن|ليس|ليست|صار|صارت|اصبح|اصبحت|امسي|امست|ظل|ظلت|بات|باتت)$", v.b):
        return None
    y = nasikh(s, j, "raf", "ismKana", "khabarKana", "nasb")
    if y and not t(KAN, v.b) and not any(o == "khabarKana" for _, o, _ in y[1]):
        return None                                 # «أَمْسَى الْمَسَاءُ عَلَيْنَا»: these are whole as well
    return y


def f_inna(s: Sentence, k: int) -> Span:
    """«إِنَّ» or a sister of it + its noun + its khabar"""
    from .burhan495 import INNA
    r = s[k]
    if not r or r.stop or r.verb or not t(INNA, r.b) or not t("\u064E\u0651$|\u0651\u064E$|لَيْتَ|لَعَلَّ", r.w):
        return None
    return nasikh(s, k, "nasb", "ismInna", "khabarInna", "raf")


def f_hadha(s: Sentence, k: int) -> Span:
    """«هٰذَا، هُوَ» + a noun with tanwīn + its quality, and the sentence is over"""
    r, n = s[k], s[k + 1]
    if not r or r.stop or not t("^(?:هذا|هذه|ذلك|تلك|هو|هي)$", r.b) or not n or not shows(n, "raf") or not tan(n) or n.propn or quality(n) or n.joined:
        return None
    x = np(s, k + 1, "raf")
    return x if x and x[0] > k + 2 and closes(s, x[0]) else None


def p_jarr(s: Sentence, k: int) -> Span:
    """a letter of jarr + a noun on a kasra"""
    p, r = s[k], s[k + 1]
    ok = p and r and not p.stop and not p.noun and not p.verb and t(HURUF, p.b) and not t("\u0651\u064E$", p.w) and r.noun and not built(r) and not r.fused and t("[\u0650\u064D]\u0651?$", r.w)
    return (k + 2, [(k + 1, "majrur", k)]) if ok and not (k and not s[k - 1].noun and t(HURUF, s[k - 1].b)) else None


def p_idafa(s: Sentence, k: int) -> Span:
    """a noun that has dropped its tanwīn + a noun in jarr"""
    return (k + 2, [(k + 1, "mudafIlayh", k)]) if s[k + 1] and idafa(s, k + 1) else None


def p_nat(s: Sentence, k: int) -> Span:
    """a noun in jarr by a letter or by annexation + its quality"""
    r = s[k]
    ok = r and r.noun and not r.stop and shows(r, "jarr") and t("\u0650\u0651?$|\u064D\u0651?$|\u0650[هك]", r.w) and s[k + 1] and naat(s, k, k + 1, "jarr")
    return (k + 2, [(k + 1, "nat", k)]) if ok and (r.fused or k and (idafa(s, k) or p_jarr(s, k - 1))) else None


def p_atf(s: Sentence, k: int) -> Span:
    """two nouns with «ال» in jarr, joined by «و»"""
    r = s[k]
    ok = r and r.noun and not r.stop and r.al and shows(r, "jarr") and s[k + 1] and atf(s, k, k + 1, "jarr")
    return (k + 2, [(k + 1, "atf", k)]) if ok and (r.fused or k and (idafa(s, k) or p_jarr(s, k - 1))) else None


def p_nida(s: Sentence, k: int) -> Span:
    """«يَا» + a noun on ḍamma, or in naṣb and annexed"""
    p, r = s[k], s[k + 1]
    if not p or p.b != "يا" or p.stop or not r or not r.noun or r.al or built(r) or tan(r):
        return None
    return (k + 2, [(k + 1, "munada", k)]) if t("\u064F\u0651?$", r.w) or r.v == "nasb" and (r.enc or s[k + 2] and idafa(s, k + 2)) else None


#: the plans of a whole clause, asked in this order where a clause opens
CLAUSE = [
    Itar("fiil-fail", ("نَصَرَ زَيْدٌ عَمْرًا", 1, "fail"), f_fail),
    Itar("fiil-maful", ("كَتَبْتُ رِسَالَةً", 1, "maful"), f_maful),
    Itar("ism-fiil", ("الْوَلَدُ يَقْرَأُ كِتَابًا", 2, "maful"), f_ism),
    Itar("kana", ("كَانَ الْوَلَدُ نَائِمًا", 2, "khabarKana"), f_kana),
    Itar("inna", ("إِنَّ الْوَلَدَ نَائِمٌ", 2, "khabarInna"), f_inna),
    Itar("hadha", ("هٰذَا كِتَابٌ مُفِيدٌ", 2, "nat"), f_hadha),
]
#: the plans of a phrase, asked at every word
PHRASE = [
    Itar("jarr", ("الْكِتَابُ فِي الْبَيْتِ", 2, "majrur"), p_jarr),
    Itar("idafa", ("كِتَابُ الْوَلَدِ جَدِيدٌ", 1, "mudafIlayh"), p_idafa),
    Itar("nat-jarr", ("الْوَلَدُ فِي بَيْتٍ كَبِيرٍ", 3, "nat"), p_nat),
    Itar("atf-jarr", ("ذَهَبَ الْوَلَدُ إِلَى الْبَيْتِ وَالْمَدْرَسَةِ", 4, "atf"), p_atf),
    Itar("anna", ("عَلِمْتُ أَنَّ الْوَلَدَ نَائِمٌ", 2, "ismInna"), f_inna),
    Itar("nida", ("يَا زَيْدُ", 1, "munada"), p_nida),
]


def read(s: Sentence, off: Tuple[str, ...] = ()) -> Dict[int, List[Tuple[str, int, str]]]:
    """What the frames place: for each word its office, its governor and the frame."""
    out: Dict[int, List[Tuple[str, int, str]]] = {}

    def put(f: Itar, items: List[Item]) -> None:
        for i, office, g in items:
            if not any(o == office for o, _, _ in out.get(i, [])):
                out.setdefault(i, []).append((office, g, f.id))

    k = 0
    while k < len(s):
        x = p_nida(s, k) if "nida" not in off else None      # a call first, then its speech
        if x:
            e = np(s, k + 1, "raf") or np(s, k + 1, "nasb")
            k = e[0] if e else x[0]
            continue
        for f in CLAUSE:
            x = f.at(s, k) if f.id not in off else None
            if x and x[0] > k:
                put(f, x[1])
                break
        if not x:
            while k < len(s) and not s[k].full:
                k += 1
            k += 1
            continue
        k = x[0]
    for k in range(len(s)):
        for f in PHRASE:
            x = f.at(s, k) if f.id not in off else None
            if x:
                put(f, x[1])
    return out
