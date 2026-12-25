# -*- coding: utf-8 -*-
"""edu_gate.py — (v376-LLM) THE GATE: a sentence of the language model reaches the hoca's review sheet only when the engines do not contradict it.
For authoring use. It sees what an author sees — the vowelled sentence, the word, the model's answer — and never an authored line.

  python3 tools/llm/edu_gate.py facts   --rows ROWS.jsonl --out FACTS.jsonl            the engines' reading of the rows' sentences (opens the page once)
  python3 tools/llm/edu_gate.py check   --rows ROWS.jsonl --pred PRED.jsonl --facts FACTS.jsonl [--strict] --out CHECKED.jsonl     {id, pass, why: [reasons]}
  python3 tools/llm/edu_gate.py measure --rows DEV.jsonl --facts FACTS.jsonl [--train TRAIN.jsonl] [--pred NAME=PRED.jsonl …] [--write REPORT.txt]

Rules for an iʿrāb line (irab) — each one is a reason to REFUSE:
  empty / broken   no Arabic, letters of another script, a line cut off or running in a loop, or a line the app's readers cannot class
  class            the word is a verb / particle for the engine and the line says otherwise (only where the engine is «certain» or «likely»)
  state            the state the line names is not the one CaseEngine.claim reads from the ending and its governor
  office           the engine's office is «certain» and the line names another; a «likely» office: the line's must be it or one of its alternatives
  sign             the sign the line names is not the mark the word carries (before a joined pronoun, where there is one)
  against itself   inside the line an office stands in a state it cannot have (a doer «in the place of naṣb»), or a pronoun after a jarr letter is not in jarr
  foreign word     the line ties the word to «…» and that word is not in the sentence
A word the line calls QUOTED (محكي) is not judged by class or office: no engine knows that a word is quoted. «strict» does not pass it.
Rules for an explanation (why), a hint, a correction (fix): state and sign as above; a governor quoted must stand in the sentence; a hint may not
give the answer away; a correction must change ONE word of the sentence, in its vowels only (or its case letters), and the engines must read the
state it names in the corrected sentence.
  office (text)    an explanation or a correction names an office for the word that is not the engine's own (certain) or one of its alternatives (likely)
--strict passes only what an engine CONFIRMS, and nothing beside it:
  the state agrees; the office is named and is the engine's own, and the engine calls it CERTAIN; NO other office, other state or denial («fâil değil») stands in the
  text, except inside the book's definition of the engine's own office (DEFS). An office told without its name («fiilin üzerine düştüğü») is not confirmed.
  In an iʿrāb line the second half counts too: what is said of a joined pronoun, of the clause or of «الجار والمجرور» passes only where the form
  settles it (after a jarr letter: «in the place of jarr»; on a noun: «muḍāf ilayh, jarr»). No engine reads the rest, so strict refuses it.
  The sign that is named, a particle's job («nāfiya», «nāhiya», «ʿāṭifa»…), a tie to another word («mutaʿalliq bi-…») and a verb's place pass only where the engine's own line says the same.
Without --strict a governor that is named must only stand in the sentence; whether it is the right one is not checked there.
"""
import argparse, collections, json, os, pathlib, re, subprocess, sys, unicodedata

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import iarab_eval as E, edu_eval as V, edu_sft as D  # noqa: E402
from edu_second import second  # noqa: E402

nfc = lambda s: unicodedata.normalize("NFC", str(s or "")); rd = V.rd
CASES = ("raf", "nasb", "jarr", "jazm"); MARK = {"ُ": "damma", "ٌ": "damma", "َ": "fatha", "ً": "fatha", "ِ": "kasra", "ٍ": "kasra", "ْ": "sukun"}
SIGNW = [("damma", "الضمه|بالضمه"), ("fatha", "الفتحه|بالفتحه"), ("kasra", "الكسره|بالكسره"), ("sukun", "السكون|بالسكون")]
FAMILY = [("رفع|مرفوع", "فاعل|نائب فاعل|مبتدا|خبر ان|خبر المبتدا|اسم كان"), ("نصب|منصوب", "مفعول به|مفعول مطلق|مفعول فيه|مفعول لاجله|حال|تمييز|خبر كان|اسم ان|ظرف زمان|ظرف مكان"), ("جر|مجرور", "مضاف اليه")]
TIE = re.compile("(?:معطوف على|معطوفه على|يعود على|عائد على|متعلق ب|متعلقان ب|بدل من|نعت ل|صفه ل)ـ? ?«([^»]+)»".replace("على", "علي")); ENC = re.compile("(هما|كما|هم|هن|ها|كم|كن|نا|ه|ك)$"); OFFICES = {("ismKana", "fail"), ("fail", "ismKana")}
PRON = set("هو هي هم هما هن انا نحن انت انتم انتما انتن".split()); SAME = {"khabarKana": "khabar", "khabarInna": "khabar"}
# offices in a Turkish / English text (folded: small letters, no marks), the engine's own names, longest first; a set = a word that may be any of these and confirms none
OFFW = [({"other"}, r"(?:leyseye benzeyen |nefy-?i cins )?(?:ma|la)(?:nin|sinin) (?:ismi|haberi)\w*|(?:subject|predicate) of (?:the )?(?:ma|la)\b"), ("naib", r"naib-?i? ?(?:al-)?fail\w*|deputy doers?|sozde ozne\w*|passive subject"), ("ismInna", r"(?:inne|enne|lakinne|leyte|lealle|keenne)nin ismi\w*|ism inna|subject of (?:inna|anna)"),
        ("khabarInna", r"(?:inne|enne|lakinne|leyte|lealle|keenne)nin haberi\w*|khabar inna|predicate of (?:inna|anna)"), ("ismKana", r"(?:kane|kanenin|leysenin|sarenin)(?:nin)? ismi\w*|ism kana|subject of (?:kana|laysa)"), ("khabarKana", r"(?:kane|leyse|sare)(?:nin)? haberi\w*|khabar kana|predicate of (?:kana|laysa)"),
        ("mutlaq", r"mef?ul-?i? mutla\w*(?: naib\w*)?|maful mutlaq|absolute objects?|stand-in for the maful mutlaq|cognate (?:object|accusative)s?"), ("zarf", r"meful-?u?n? fih\w*|maful fihi?|zarf\w*|adverbs?(?: of (?:time|place)(?: or place)?)?"), ("lah", r"meful-?u?n? (?:leh|liecl)\w*|maful lahu?|objects? of purpose"), ({"other"}, r"meful-?u?n? maah\w*|maful maahu?|objects? of company"),
        ("mudafIlayh", r"muzaf-?(?:un|i)? ileyh\w*|mudaf ilayhi?|second term(?: of (?:an|the) (?:annexation|idafa))?|tamlayan\w*|genitive"), ("maful", r"meful-?(?:un|u|i)? ?bih\w*|maful bihi?|nesne\w*|direct objects?|tumlec\w*"), ("majrur", r"harf-?i? cerle mecrur\w*|cer harfiyle mecrur\w*|governed by a (?:jarr letter|letter of jarr|preposition)|majrur by a jarr letter|objects? of (?:a|the) preposition"),
        ("hal", r"hal(?:dir|idir|i)?(?![\w-])|circumstances?|circumstantial"), ("tamyiz", r"temyiz\w*|tamyiz|specifiers?|specification"), ("munada", r"munada\w*|vocative|the one called"), ("mustathna", r"mustesna\w*|mustathna|the excepted"), ("tawkid", r"te[kv]kid\w*|tekid\w*|tawkid|corroborative"), ({"badal", "nat", "atf"}, r"atf-?i beyan\w*|atf bayan|explicative"), ("badal", r"bedel\w*|badal|substitutes?|apposit\w+"),
        ("nat", r"nat(?:dir|tir|i|idir)?(?![\w-])|sifat(?:tir|i|idir)?(?!\w)|adjectives?|epithets?"), ("atf", r"matuf(?:tur|dur|u)?(?!\w)|coupled words?|conjoined|conjunct"), ("fail", r"fail(?!ed|ing|ure|s\b)\w*|doers?|agents?"), ("mubtada", r"mubted\w*|mubtada\w*|inchoative|subject of (?:a|the) nominal sentence"), ("khabar", r"haber(?!\s+veril)\w*|khabar"),
        ({"khabar", "khabarKana", "khabarInna"}, r"predicates?|yuklem\w*"), ({"fail", "naib", "mubtada", "ismKana", "ismInna"}, r"subjects?|ozne\w*"), ({"maful", "mutlaq", "lah"}, r"(?<!the doer or the )objects?|meful\w*|maful\w*")]
OFFW = [(v if isinstance(v, set) else {v}, isinstance(v, str), re.compile(r"(?<![\w-])(?:%s)(?!\w)" % q)) for v, q in OFFW]
# the book's own definitions (edu_sft's ladder), and the same offices told without their names: role → what may stand in a text about it
DEFS = {"fail": r"fiili yapan\w*|isi yapan\w*|the one who does the (?:verb|act)", "maful": r"fiilin uzerine (?:islendigi|dustugu)\w*|(?:the one )?the (?:verb|act) is done to|the verb falls (?:on|upon)", "naib": r"mechul fiilde failin yerini tutan\w*|fiil onun uzerine yapilmistir|in a passive verb, the word that takes the doers place(?: ?— ?the one the verb was done to)?|failin yerini tut\w*|takes the doers place",
        "mubtada": r"isim cumlesinin, hakkinda haber verilen basi\w*|hakkinda haber verilen\w*|the word the sentence starts from(?: and says something about)?|the ibtida", "khabar": r"mubteda hakkinda verilen bilgi(?:; cumleyi tamamlar)?|what is said about the mubtada", "ismInna": r"inne ya da kardesinin pekistirdigi, hakkinda haber verilen isim|the noun that inna or a sister stresses", "khabarInna": r"innenin ismi hakkinda verilen bilgi|what is said about innas subject",
        "ismKana": r"kane ya da kardesinin hakkinda haber verdigi isim|the noun that kana or a sister says something about", "khabarKana": r"kane ya da kardesinin ismi hakkinda verdigi bilgi|what kana or a sister says about its subject", "hal": r"is olurken failin ya da mefulun durumunu anlatan\w*|the word that tells the state of the doer or the object while the act happens", "mudafIlayh": r"kendinden onceki isim \(muzaf\) ona baglanir|the noun the word before it is annexed to",
        "majrur": r"bir cer harfinden sonra gelen isim|the noun that comes after a letter of jarr", "nat": r"onceki ismi niteleyen\w*|a follower that describes the noun before it", "atf": r"bir atif harfiyle onceki kelimeye baglanan\w*|a follower joined to an earlier word by a conjunction", "badal": r"onceki kelimenin yerine gecip asil kastedileni soyleyen\w*|stands for the word before it and names what is really meant", "tawkid": r"onceki kelimeyi pekistiren\w*|makes the word before it firm",
        "zarf": r"isin ne zaman ya da nerede yapildigini bildiren\w*|the word that tells when or where the act was done", "lah": r"isin nicin yapildigini bildiren\w*|the word that tells why the act was done", "mutlaq": r"fiilin kendi masdari\w*|the verbs own masdar", "tamyiz": r"kapali bir kelimenin ya da ifadenin neyi kastettigini acan\w*|the word that clears up what a vague word or statement means", "munada": r"yâ? ve benzerleriyle seslenilen\w*|ya ve benzerleriyle seslenilen\w*|the one addressed with ya", "mustathna": r"illa ve benzerlerinden sonra, hukmun disinda tutulan\w*|the word left out of what the sentence says"}
DEFS = {k: re.compile(v) for k, v in DEFS.items()}; STATEW = [("raf", r"merfu\w*|marfu\w*|ref(?:i|dir)?(?!\w)|raf(?!\w)|nominative"), ("nasb", r"mansub\w*|nasb\w*|accusative"), ("jarr", r"mecrur\w*|majrur\w*|jarr|cerr?(?!\w)|genitive"), ("jazm", r"meczum\w*|cezm\w*|majzum|jazm|jussive")]; STATEW = [(k, re.compile(r"(?<![\w-])(?:%s)(?!\w)" % v)) for k, v in STATEW]
DENY = re.compile(r"(?<!\w)(?:degil\w*|not|isnt|neither|nor|never|hayir|yanlis\w*|sanilma\w*|rather than|instead of)(?!\w)"); VERBW = re.compile(r"(?<!\w)(?:fiil\w*|verbs?|mazi\w*|muzari\w*|emir)(?!\w)"); PARTW = re.compile(r"(?<!\w)(?:harf\w*|edat\w*|particles?|letters?|conjunctions?|prepositions?)(?!\w)")


PRONCL = re.compile(r"(?:joined |attached |bitisik )?(?:zamir|pronoun)\w*[^;—.:]{0,60}?(?:muzafun ileyh\w*|mudaf ilayhi?|(?:the )?second term)(?: ?— ?mahallen mecrur(?!\w))?")


def tfold(s):
    s = nfc(s).replace("İ", "i").replace("I", "ı").lower().replace("ı", "i"); s = "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)); return re.sub("[ʿʾ’‘'`´]", "", s)


def offices(p, own=None):
    """the offices a Turkish / English text names, in their order: [(set of engine names, is it a proper name)]. The definition of the word's own office is taken out first; another office's definition counts as that office"""
    q = tfold(re.sub("«[^»]*»", " ", p)); L = []
    if own and own not in ("verb", "particle"): q = PRONCL.sub(lambda m: " " * len(m.group()), q)      # a pronoun joined to a noun IS its muḍāf ilayh: the form settles it
    if own in DEFS: q = DEFS[own].sub(lambda m: " " * len(m.group()), q)
    for k, x in DEFS.items(): q = x.sub(lambda m: L.append((m.start(), {k}, False)) or " " * len(m.group()), q)
    for v, name, x in OFFW: q = x.sub(lambda m: L.append((m.start(), v, name)) or " " * len(m.group()), q)
    return [x[1:] for x in sorted(L, key=lambda x: x[0])]


def told(p, t, strict):
    """what a text says of the word against the engine's reading t → (reasons, the office is confirmed)"""
    er, tier = t.get("role") or "", t.get("tier"); own = er if tier in ("certain", "likely") else None; L = offices(p, own); fits = lambda v, a: any(x == a or x == SAME.get(a) or not strict and (eq(x, a) or (x, a) in OFFICES) for x in v); why = []; q = tfold(re.sub("«[^»]*»", " ", p))
    if er in ("verb", "particle") and own:
        lead = p.split(":")[0] if ":" in p[:60] else p[:60]
        if tier == "certain" and any(name for _, name in offices(lead)) and not (VERBW if er == "verb" else PARTW).search(tfold(p)): why.append("office")
        return why, (tier == "certain" or not strict) and not L and bool((VERBW if er == "verb" else PARTW).search(q)) and not DENY.search(q)
    if not own: return why, False
    allowed = [er] + (t.get("alts") or [] if tier == "likely" else [])
    if L and not any(fits(L[0][0], a) for a in allowed): why.append("office")      # the first office named is the word's
    if any(name and fits(v, er) for v, name in L) is False and any(name for _, name in L) and tier == "certain" and not why: why.append("office")
    if strict and not why and any(not fits(v, er) for v, _ in L): why.append("another office")
    st = {k for k, x in STATEW if x.search(DEFS[er].sub(" ", q) if er in DEFS else q)}
    if strict and not why and t.get("claim") in CASES and st - {t["claim"]}: why.append("another state")
    if strict and not why and DENY.search(q): why.append("not confirmed")
    return why, not why and (tier == "certain" or not strict) and any(name and fits(v, er) for v, name in L)


SECOND = re.compile("الجمله|المضارع بعده|المصدر|مقول القول|جمله |الجار |شبه|المصدر الموول|المصدر المؤول|ضمير|الهاء|الكاف|الياء|ياء |واو الجماعه|والواو|الواو |الف الاثنين|الالف|التاء|نون النسوه|والنون|(?:^| )و?(?:ها|هم|هما|هن|كم|كما|نا)(?: |$)|الفاعل|فاعله|صله|اسمها|اسمه |خبره")
SAYS = re.compile("محل|(?:فاعل|نائب|مبتدا|خبر|مفعول|مضاف اليه|حال|تمييز|بدل|نعت|صفه|صله|معطوف|توكيد|جواب|اسمها|اسمه|مستتر|مرفوع|منصوب|مجرور|مجزوم)")


# what a line says a particle (or a joined و / ف, or a verb of the كان family) DOES. Strict: each job named must stand in the engine's own line for the word
JOBS = [("negation", "نفي|نافيه"), ("prohibition", "نهي|ناهيه"), ("joining", "عطف|عاطفه"), ("new start", "استئناف"), ("certainty", "تحقيق"), ("rareness", "تقليل"), ("masdar", "مصدريه?(?![ء-ي])"), ("condition", "شرط"), ("question", "استفهام"), ("exception", "استثناء"),
        ("restriction", "حصر"), ("call", "نداء"), ("whole kind", "للجنس"), ("extra", "زائد"), ("circumstance", "حاليه|واو الحال"), ("answer", "رابطه|في جواب|لجواب"), ("stress", "توكيد|تاكيد"), ("oath", "قسم"), ("likeness", "تشبيه"), ("but", "استدراك"), ("start", "ابتداء"), ("reason", "تعليل|سببيه"),
        ("surprise", "فجائيه|مفاجاه"), ("hope", "ترج[يى]|تمن[يى]"), ("future", "استقبال|تسويف"), ("defective", "ناقص"), ("reply", "حرف جواب"), ("aim", "غايه"), ("explaining", "تفسير"), ("urging", "تحضيض|عرض")]
JOBS = [(k, re.compile(v)) for k, v in JOBS]; plainw = lambda p: re.sub(" +", " ", re.sub("[«»ـ]", "", V.bare(p)).replace("ة", "ه").replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("على", "علي"))
TIE2 = re.compile("(?:معطوفه? علي|يعود علي|عائد علي|متعلق(?:ان|ه)? ب|بدل من|نعت ل|صفه ل|باضافه) ?([ء-ي]+)")


SIGNED = re.compile("(?:علامه [ء-ي]+ |ب)(?:ال)?(ضمه|فتحه|كسره|سكون|الف|ياء|واو|ثبوت|حذف)(?![ء-ي])")


def confirmed(p, line, er):
    """strict: every sign, every job, every tie to another word and every place of a verb that the line names stands in the engine's own line too"""
    q, e = plainw(p), plainw(line)
    if any(x.search(q) and not x.search(e) for _, x in JOBS): return False
    if set(TIE2.findall(q)) - set(TIE2.findall(e)): return False
    if set(SIGNED.findall(q)) - set(SIGNED.findall(e)): return False
    return not (er == "verb" and set(re.findall("محل (رفع|نصب|جر|جزم)", q)) - set(re.findall("محل (رفع|نصب|جر|جزم)", e)))


def second_half(p, er, w):
    """strict, an iʿrāb line: what is said beside the word itself (a joined pronoun, the clause, the phrase). True = every such claim is settled by the form"""
    b = V.bare(p).replace("ة", "ه").replace("أ", "ا").replace("إ", "ا").replace("آ", "ا"); parts = [x.strip() for x in re.split("[،؛—.]", re.sub("[«»]", " ", b)) if x.strip()]
    for k, x in enumerate(parts):
        if not (SECOND.search(x) and SAYS.search(x)) or (k == 0 and er not in ("particle", "verb") and not re.search("ضمير|الهاء|الجمله|الجار ", x)): continue
        sts = set(re.findall("محل (رفع|نصب|جر|جزم)", x)); joined = re.search("ضمير|الهاء|الكاف|الياء|ياء |(?:^| )و?(?:ها|هم|هما|هن|كم|كما|نا)(?: |$)", x) and not re.search("الجمله|الجار |مستتر", x)
        if joined and er == "particle" and re.search("حرف جر", b) and sts == {"جر"} and not re.search("فاعل|مبتدا|خبر|مفعول|حال|تمييز|بدل|نعت|اسمها", x): continue
        if joined and er not in ("particle", "verb", "") and re.search("مضاف اليه", x) and not sts - {"جر"} and not re.search("فاعل|مبتدا|خبر|مفعول|حال|تمييز|بدل|نعت", x): continue
        return False
    return True


fold = lambda s: re.sub("[^ء-ي ]", "", V.bare(s)).replace("ة", "ه"); eq = lambda a, b: a == b or SAME.get(a, a) == SAME.get(b, b)
words_of = lambda u: re.sub("[⟦⟧«»،.؛:!؟…\"()\\-—]", " ", re.search(r"(?:Sentence|الجملة): (.*)", u).group(1)).split()


def sentence(r):
    """→ (words, index of the marked word or None)"""
    if "words" in r: return [nfc(w["full"]) for w in r["words"]], r["i"]
    u = r["user"]; w = [nfc(x) for x in words_of(u)]; m = re.search("⟦([^⟧]+)⟧", u); k = None
    if m: pre = words_of("Sentence: " + re.search(r"(?:Sentence|الجملة): (.*)", u).group(1).split("⟦")[0]); k = len(pre)
    return w, k


def facts(items, out):
    tmp = str(out) + ".in"; pathlib.Path(tmp).write_text("".join(json.dumps({"id": i, "w": w}, ensure_ascii=False) + "\n" for i, w in items), encoding="utf-8")
    r = subprocess.run(["node", str(HERE / "edu_gate.js"), "--in", tmp, "--out", str(out)]); os.remove(tmp)
    if r.returncode: sys.exit("!! edu_gate.js failed")


def load_facts(p): return {d["id"]: d for d in rd(p)}


def end_mark(w):
    w = re.sub("[^ء-ي\u064B-\u0652]", "", nfc(w)); m = re.search("([ء-ي])\u0651?([\u064B-\u0652]?)\u0651?(ا|ى)?$", w)
    return MARK.get(m.group(2)) if m and m.group(2) in MARK else None


def own_marks(w):
    """the marks that may show the case: the last one, and before a joined pronoun (سُؤَالِهِمْ → kasra). A word on ـه or ـك may end in a letter of its own (وَجْهَ): both are kept"""
    e = end_mark(w); u = re.findall("[ء-ي][\u064B-\u0652]*", re.sub("[^ء-ي\u064B-\u0652]", "", nfc(w))); b = "".join(x[0] for x in u); m = ENC.search(b)
    if not m or len(b) - len(m.group(1)) < 2: return {e} - {None}
    v = [MARK[c] for c in u[len(b) - len(m.group(1)) - 1] if c in MARK]; return set(v[-1:]) | ({e} - {None} if m.group(1) in ("ه", "ك", "نا") else set())


def against_itself(p):
    b = V.bare(p).replace("ة", "ه")
    for k, (st, of) in enumerate(FAMILY):
        others = "|".join(x[0] for j, x in enumerate(FAMILY) if j != k)
        if re.search("محل (%s) (%s)(?![ء-ي])" % ("|".join(x[0].split("|")[0] for j, x in enumerate(FAMILY) if j != k), of), b): return True
        if re.search("(?:^|، و?|— )(%s) (%s)(?![ء-ي])" % (of, "|".join(x[0].split("|")[1] for j, x in enumerate(FAMILY) if j != k)), b) and not re.search("(خبر|اسم) (ان|كان)", b): return True
    for st, no in (("مرفوع", "بالفتحه|بالكسره|بالياء|بالسكون|[^،—]{0,12}علامه (نصبه|جره|جزمه)"), ("منصوب", "بالضمه|بالواو|بالسكون|بضمه|[^،—]{0,12}علامه (رفعه|جره|جزمه)"), ("مجرور", "بالضمه|بالواو|بالسكون|بضمه|[^،—]{0,12}علامه (رفعه|نصبه|جزمه)")):
        if re.search("%s[هان]*،? ?و?(%s)" % (st, no), b): return True
    if re.search("(مبتدا|فاعل)( مؤخر| مقدم| ثان)? (منصوب|مجرور)|(حال|تمييز|مفعول به)( مقدم| مؤخر| ثان)? (مرفوع|مجرور)", b): return True
    m = re.match("حرف جر، [^—؛]*?ضمير[^—؛،]*محل (رفع|نصب)", b); return bool(m)


def loop(p):
    t = p.split(); return any(len(set(t[k:k + 24])) <= 6 for k in range(0, max(1, len(t) - 23), 6)) if len(t) >= 24 else False


def gate_irab(rows, preds, F, strict=False):
    R = E.read_lines([{"line": preds[r["id"]] or "؟", "sentence": [{"full": w, "ar": ""} for w in sentence(r)[0]], "i": sentence(r)[1]} for r in rows]); out = {}
    for r, c in zip(rows, R):
        p = nfc(preds[r["id"]]); w, i = sentence(r); f = F.get(r["id"].split("#")[0]) or {}; t = f["t"][i] if f.get("al") and i < len(f["t"]) else {}; why = []; seen = False
        if not re.search("[ء-ي]{2}", V.bare(p)) or re.search("[A-Za-z\u0400-\u04FF\u4E00-\u9FFF]", p) or loop(p) or len(p) > 420 or p.count("«") != p.count("»"): why.append("broken")
        if against_itself(p): why.append("against itself")
        quoted = "محكي" in V.bare(p); cl, st = c.get("cls"), c.get("case"); ek = {"noun": "noun", "verb": "verb", "particle": "particle"}.get((t.get("kind") or "").split("-")[0].split(" ")[0]); er = t.get("role") or ""; ec = {"verb": "verb", "particle": "particle"}.get(er, "noun" if er else ek)
        if ec and not quoted and t.get("tier") in ("certain", "likely") and cl and cl != ec: why.append("class")
        claim = t.get("claim")
        if claim == "mabni" and st in CASES and not c.get("mahall") and cl == "verb" and t.get("tier") != "open": why.append("state")
        dip = st == "jarr" and "نيابه" in V.bare(p).replace("ة", "ه")
        if claim in CASES and st in CASES and not dip and not quoted:
            if st != claim: why.append("state")
            else: seen = True
        if claim in CASES and st == "mabni" and t.get("tier") == "certain" and not c.get("mahall"): why.append("state")
        role = c.get("role") if cl == "noun" and not quoted else None
        if role and er and er not in ("verb", "particle"):
            if t["tier"] == "certain" and not (eq(role, er) or (role, er) in OFFICES): why.append("office")
            elif t["tier"] == "likely" and not (eq(role, er) or (role, er) in OFFICES) and not any(eq(role, a) for a in t.get("alts") or []): why.append("office")
        s = c.get("sign"); em = own_marks(w[i]); sw = s and str(s.get("sign", ""))
        named = next((k for k, q in SIGNW if sw and re.search(q, V.bare(sw).replace("ة", "ه"))), None) or (sw if sw in ("damma", "fatha", "kasra", "sukun") else None)
        if named and em and named not in em and not re.search("المقدر|مقدر|نيابه|ممنوع|مؤنث|بدل", V.bare(p).replace("ة", "ه")) : why.append("sign")
        allw = " ".join(fold(x) for x in w)
        if f.get("al") and any(not all(z in allw or z in PRON or len(z) < 3 for z in q.split()) for q in map(fold, TIE.findall(V.bare(p).replace("ة", "ه")))) and "محذوف" not in V.bare(p): why.append("foreign word")
        if strict and quoted and not why: why.append("not confirmed")
        if strict and not why and not (second_half(p, er, w) and confirmed(p, t.get("line") or "", er)): why.append("not confirmed")
        if strict and not why:
            if ec in ("verb", "particle") and cl == ec and (ec == "particle" or claim not in CASES or seen): pass
            elif not (seen and role and er and eq(role, er) and t.get("tier") == "certain"): why.append("not confirmed")
        out[r["id"]] = (not why, why)
    return out


def gate_text(rows, preds, F, FX=None, strict=False):
    out = {}
    for r in rows:
        p = nfc(preds[r["id"]]).strip(); why = []; w, i = sentence(r); S = [fold(x) for x in w]; key = r["id"] + "|s"; f = F.get(key) or {}; t = f["t"][i] if f.get("al") and i is not None and i < len(f["t"]) else {}; ok = False
        if len(p) < 15 or loop(p) or p.count("«") != p.count("»"): why.append("broken")
        if r["task"] == "why" and not why:
            c = V.why_claims(p, "ladder" if ":" in p[:90] else "note")
            if t.get("claim") in CASES and c["state"] in CASES: ok = c["state"] == t["claim"]; why += [] if ok else ["state"]
            if c.get("sign") in ("damma", "fatha", "kasra", "sukun") and own_marks(w[i]) and c["sign"] not in own_marks(w[i]) and not re.search("takdir|taqdīr|ağır|heavy|yerine|place of", p): why.append("sign")
            if c.get("governor") and fold(c["governor"]) not in S: why.append("foreign word")
            bad, sure = told(p, t, strict); why += bad; ok = sure and (ok or t.get("role") in ("verb", "particle") and c["state"] is None and "state" not in why)
        if r["task"] == "hint" and not why:
            gv = [q for q in re.findall("«([^»?؟]*[ء-ي][^»?؟]*)»", p)]
            q = p
            for g in gv: q = q.replace("«%s»" % g, "")
            if D.LEAK[r["lang"]].search(q) or D.LEAK_AR.search(V.bare(q)): why.append("gives the answer away")
            if any(fold(g) not in S for g in gv): why.append("foreign word")
            if any(fold(g) == S[i] for g in gv if i is not None and i < len(S)): why.append("points at the word itself")
        if r["task"] == "fix" and not why:
            m = re.search(r"(?:Yanlış|Wrong): «(.+?)»\. (?:Doğrusu|Right): «(.+?)»\.", p); none = re.search("yanlış yok|no mistake", p, re.I)
            if m:
                a, b = nfc(m.group(1)), nfc(m.group(2)); j = [k for k, x in enumerate(w) if x == a]
                if not j: why.append("foreign word")
                elif a == b or fold(a).rstrip("اي") != fold(b).rstrip("اي"): why.append("not a change of ending")
                else:
                    fx = (FX or {}).get(r["id"]) or {}; tt = fx["t"][j[0]] if fx.get("al") else {}; st = V.why_claims(p[m.end():].strip(), "ladder")["state"]
                    if tt.get("claim") in CASES and st in CASES: ok = tt["claim"] == st; why += [] if ok else ["state"]
                    if tt: bad, sure = told(p[m.end():], tt, strict); why += bad; ok = ok and sure
                    t0 = (F.get(key) or {}).get("t") or []
                    if j[0] < len(t0) and t0[j[0]].get("tier") == "certain" and t0[j[0]].get("claim") == st: why.append("the engine finds no mistake there")
            elif not none: why.append("broken")
            else: ok = False
        if strict and not why and not ok and r["task"] != "hint": why.append("not confirmed")
        out[r["id"]] = (not why, why)
    return out


def corrected(rows, preds):
    """the sentences as the model corrects them (fix), for a second reading by the engines"""
    L = []
    for r in rows:
        m = r["task"] == "fix" and re.search(r"(?:Yanlış|Wrong): «(.+?)»\. (?:Doğrusu|Right): «(.+?)»\.", nfc(preds.get(r["id"])))
        if m: w, _ = sentence(r); L.append((r["id"], [nfc(m.group(2)) if x == nfc(m.group(1)) else x for x in w]))
    return L


def check(rows, preds, F, FX=None, strict=False):
    a = [r for r in rows if r["task"] == "irab" and r["id"] in preds]; b = [r for r in rows if r["task"] in ("why", "hint", "fix") and r["id"] in preds]; out = {}
    if a: out.update(gate_irab(a, preds, F, strict))
    out.update(gate_text(b, preds, F, FX, strict)); return out


def nearest(rows, train):
    """a rival and a realistic liar: the authored line of the same written word in a TRAIN story (same neighbours first)"""
    ix = collections.defaultdict(list)
    for r in train:
        if r["task"] == "irab": w = r["words"]; i = r["i"]; ix[nfc(r["word"])].append((V.bare(w[i - 1]["full"]) if i else "", V.bare(w[i + 1]["full"]) if i + 1 < len(w) else "", r["output"]))
    P = {}
    for r in rows:
        if r["task"] != "irab" or nfc(r["word"]) not in ix: continue
        w, i = r["words"], r["i"]; a, b = V.bare(w[i - 1]["full"]) if i else "", V.bare(w[i + 1]["full"]) if i + 1 < len(w) else ""; c = collections.Counter()
        for x, y, o in ix[nfc(r["word"])]: c[o] += 1 + 4 * (x == a) + 2 * (y == b)
        P[r["id"]] = sorted(c.items(), key=lambda z: (-z[1], z[0]))[0][0]
    return P


def measure(A):
    rows = [r for r in rd(A.rows) if r["task"] in ("irab", "why", "hint", "fix") and r["form"] not in ("questions", "mistake")]; F = load_facts(A.facts); rep = []; say = lambda *x: (rep.append(" ".join(map(str, x))), print(*x, flush=True))
    for r in rows:
        if r["task"] == "irab": r.setdefault("ctx", {})
    by = {t: [r for r in rows if r["task"] == t] for t in ("irab", "why", "hint", "fix")}
    say("v376-LLM — THE GATE, measured on DEV (tools/llm/edu_gate.py measure): %s" % {t: len(v) for t, v in by.items()}, ""); say("«passes» = the gate lets the line through · «wrong among the passed» = of those, the authored line contradicts it (irab: edu_eval's «wrong»; the others: not right)", "")
    def rowset(name, R, preds, bad_all=None):
        R = [r for r in R if r["id"] in preds]
        if not R: return
        FX = load_facts(A.fixed) if A.fixed and os.path.exists(A.fixed) else None; S = {}
        if R[0]["task"] == "irab": S, _ = V.irab(R, preds); wrong = {k for k, v in S.items() if v[1]}; right = {k for k, v in S.items() if v[0]}; core = {k for k, v in second(R, preds).items() if v[1]}
        else: S = V.score(R, preds)["_ok"]; right = {k for k, v in S.items() if v}; wrong = {r["id"] for r in R} - right; core = None
        for strict in (False, True):
            if strict and R[0]["task"] == "hint": continue
            G = check(R, preds, F, FX, strict); ps = {k for k, v in G.items() if v[0]}; why = collections.Counter(x for v in G.values() for x in v[1]); pc = lambda a, b: "%5.1f %%" % (100 * a / b) if b else "   –  "
            say("  %-46s %-6s n %6d · passes %s · wrong before %s → among the passed %s (%d of %d)%s · right lines refused %s · %s" % (name, "strict" if strict else "plain", len(R), pc(len(ps), len(R)), pc(len(wrong), len(R)), pc(len(ps & wrong), len(ps)), len(ps & wrong), len(ps), "" if core is None else " · in office, state or sign %s (%d)" % (pc(len(ps & core), len(ps)), len(ps & core)), pc(len(right - ps), len(right)), dict(why.most_common(6))))
    say("İRÂB LINES"); I = by["irab"]; rowset("the authored lines themselves", I, {r["id"]: r["output"] for r in I})
    for k in ("case", "role", "cls", "sign"): pr = {r["id"]: c for r in I for c in [E.corrupt(r["output"], k)] if c}; rowset("one %s turned round" % k, I, pr)
    sh = {r["id"]: I[(j + 137) % len(I)]["output"] for j, r in enumerate(I)}; rowset("another word's line (any)", I, sh)
    if A.train: rowset("the same word's line from a TRAIN story", I, nearest(I, (json.loads(l) for l in open(A.train, encoding="utf-8"))))
    say("", "WHY / HINT / FIX")
    for t in ("why", "hint", "fix"):
        rowset(t + ": the gold", by[t], {r["id"]: r["output"] for r in by[t]}); pr = {r["id"]: s for r in by[t] for s in [V.spoil(r)] if s and not (t == "fix" and r["form"] == "clean")}; rowset(t + ": spoilt", by[t], pr)
    for x in A.pred or []:
        n, f = x.split("=", 1); P = {d["id"]: d["pred"] for d in rd(f)}; say("", "MODEL ANSWERS — " + n); [rowset(t, by[t], P) for t in by]
    if A.write: pathlib.Path(A.write).write_text("\n".join(rep) + "\n", encoding="utf-8")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    for n in ("facts", "check", "measure"): s = sub.add_parser(n); s.add_argument("--rows", required=True); s.add_argument("--out"); s.add_argument("--facts"); s.add_argument("--fixed"); s.add_argument("--train"); s.add_argument("--write"); s.add_argument("--strict", action="store_true"); s.add_argument("--pred", nargs="*")
    A = ap.parse_args()
    if A.cmd == "facts":
        R = [r for r in rd(A.rows) if r["task"] in ("irab", "why", "hint", "fix") and r["form"] not in ("questions", "mistake")]; it = {}
        for r in R: it[r["id"].split("#")[0] if r["task"] == "irab" else r["id"] + "|s"] = sentence(r)[0]
        facts(it.items(), A.out)
        if A.pred or A.fixed: P = {d["id"]: d["pred"] for d in rd(A.pred[0])} if A.pred else {r["id"]: r["output"] for r in R}; facts(corrected(R, P), A.fixed or A.out + ".fixed")
    elif A.cmd == "check":
        R = rd(A.rows); P = {d["id"]: d["pred"] for d in rd(A.pred[0])}; G = check(R, P, load_facts(A.facts), load_facts(A.fixed) if A.fixed else None, A.strict)
        pathlib.Path(A.out).write_text("".join(json.dumps({"id": k, "pass": v[0], "why": v[1]}, ensure_ascii=False) + "\n" for k, v in G.items()), encoding="utf-8"); print("%d of %d pass" % (sum(v[0] for v in G.values()), len(G)))
    else: measure(A)
