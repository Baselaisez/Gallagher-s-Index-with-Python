# -*- coding: utf-8 -*-
"""edu_ex.py — (v376-LLM, stage two) EXERCISES: the engines give the facts and the answer key, the model only words them, and the FACT GATE refuses every
text in which a grammatical fact is not confirmed by an engine. For authoring use; nothing here is wired into the app.

  python3 tools/llm/edu_ex.py build   --rows DEV.jsonl --facts FACTS.jsonl --shots TRAIN.jsonl --out EX.jsonl [--n 200]    the exercises to be worded
  python3 tools/llm/edu_ex.py check   --ex EX.jsonl --pred PRED.jsonl --out CHECKED.jsonl                                       {id, pass, why: [reasons]}
  python3 tools/llm/edu_ex.py measure --ex EX.jsonl [--pred NAME=PRED.jsonl …] [--write REPORT.txt]

THE PACK (what an engine CONFIRMS of a word, the authored line is not read): a noun whose office Yaqin369 calls «certain» in a line of Murib.line that does not
hedge («والظاهر أن …»); its state, when CaseEngine.claim and that line name the same one; its sign, when the line names a visible one and the word carries that
mark; its governor, only for a noun right after a written jarr letter. FACTS.jsonl is edu_facts.js's; only its engine fields (e, m) are used for the pack.
THE EXERCISE: one fact is asked (state, sign, office or governor), the pack is its answer key. The model writes three lines: question, hint, explanation.
THE FACT GATE reads word by word, and what it cannot read it refuses:
  form            not the three lines, a loop, a line cut off
  fact            a state, sign, office or kind the engines do not confirm for the word  (named by its type: «fact: state» …)
  no fact for it  a grammar term outside the pack (number, gender, measure, passive …): perhaps true, but no engine confirmed it here
  other word      a word in «…» that is neither the word itself nor its confirmed governor; or the governor given an office or a state
  meaning         a translation or a claim on meaning
  negation        «değil / not …»: what is denied is not read, so it is refused
  gives it away   the question or the hint names the asked fact
  no answer       the explanation does not state the asked fact
  unread wording  a word outside the two short lists of plain wording below: the gate cannot say that it carries no fact
  too wide        «every, always, only …»: a rule is said for all words
  reason          a reason that runs backwards («it has a ḍamma, therefore it is fāʿil»): office or governor → state → sign is the only way
What it can NOT see: a wrong reason that runs the right way, or a clumsy but true sentence. That is the hoca's to judge.
"""
import argparse, collections, hashlib, json, pathlib, re, sys, unicodedata

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import edu_gate as G  # noqa: E402

nfc = G.nfc; rd = G.rd; SEED = "v376-EX"; h = lambda *a: int(hashlib.sha1("|".join((SEED,) + tuple(map(str, a))).encode()).hexdigest()[:12], 16)
STATES = {"raf": ("merfû", "marfūʿ"), "nasb": ("mansûb", "manṣūb"), "jarr": ("mecrûr", "majrūr")}
SIGNS = {"damma": ("damme", "ḍamma"), "fatha": ("fetha", "fatḥa"), "kasra": ("kesre", "kasra")}
ROLES = {"fail": ("fâil", "fāʿil"), "naibFail": ("nâib-i fâil", "nāʾib al-fāʿil"), "mubtada": ("mübtedâ", "mubtadaʾ"), "khabar": ("haber", "khabar"), "mafulBih": ("mef'ûlün bih", "mafʿūl bihi"), "mudafIlayh": ("muzâfun ileyh", "muḍāf ilayh"),
         "majrur": ("harf-i cerle mecrûr", "majrūr by a jarr letter"), "ismInna": ("inne'nin ismi", "ism inna"), "khabarInna": ("inne'nin haberi", "khabar inna"), "ismKana": ("kâne'nin ismi", "ism kāna"), "khabarKana": ("kâne'nin haberi", "khabar kāna"), "hal": ("hâl", "ḥāl"), "tamyiz": ("temyîz", "tamyīz")}
ASK = {"state": ("hangi i'râbdadır", "what is its state"), "sign": ("i'râb alâmeti nedir", "what is its sign"), "role": ("cümledeki görevi nedir", "what is its office"), "governor": ("âmili hangi kelimedir", "which word governs it")}


def fold(s):
    """letters without marks, in small letters (Turkish and transliteration alike)"""
    s = s.replace("İ", "i").replace("I", "ı").lower().replace("ı", "i"); s = "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))
    return re.sub("[ʿʾ’‘'`´]", "", s)


# what the gate knows as grammar: (type, value, pattern on the folded text), longest names first; the value None = no engine field for it
TERMS = [("role", "naibFail", r"naib-?i? (al-)?fail\w*"), ("role", "ismInna", r"innenin ismi\w*|ism inna"), ("role", "khabarInna", r"innenin haberi\w*|khabar inna"), ("role", "ismKana", r"kanenin ismi\w*|ism kana"), ("role", "khabarKana", r"kanenin haberi\w*|khabar kana"),
         ("role", "mudafIlayh", r"muzafun ileyh\w*|muzaf-i ileyh\w*|mudaf ilayh"), ("role", "mafulBih", r"mefulun bih\w*|meful-i bih\w*|maful bihi"), ("role", "majrur", r"harf-?i? cerle mecrur\w*|majrur by a jarr letter"),
         ("jarrletter", 1, r"harf-?i? ?cer\w*|cer harf\w*|jarr letters?|letters? of jarr|prepositions?"), ("role", "fail", r"fail\w*|\bozne\w*|\bdoers?\b|\bsubjects?\b"), ("role", "mubtada", r"mubted\w*|mubtada\w*"), ("role", "khabar", r"haber\w*|khabar|predicates?"),
         ("role", "hal", r"hal\b|haldir|halin\b"), ("role", "tamyiz", r"temyiz\w*|tamyiz"), ("role", "mafulBih", r"nesne\w*|\bobjects?\b"),
         ("state", "raf", r"merfu\w*|marfu|raf\b|ref\b|refi?\w{0,3}\b"), ("state", "nasb", r"mansub\w*|nasb\w*"), ("state", "jarr", r"mecrur\w*|majrur|jarr|cerr?\b|cerd\w+"), ("state", None, r"meczum\w*|majzum|cezm\w*|jazm"),
         ("sign", "damma", r"damme\w*|damma|otre\w*"), ("sign", "fatha", r"fetha\w*|fatha|ustun\w*"), ("sign", "kasra", r"kesre\w*|kasra|esre\w*"), ("sign", None, r"sukun\w*|tenvin\w*|tanwin|vav\b|waw|elif\w*|alif|\bya\b"),
         ("kind", "noun", r"isim\w*|ism\w{0,4}\b|nouns?"), ("kind", "verb", r"fiil\w*|verbs?"), ("kind", "particle", r"particles?|edat\w*"),
         (None, None, r"mebni\w*|mabni|built|mureb\w*|muzaf\w*|mudaf\w*|mufred\w*|cemi\w*|cogul\w*|tekil\w*|tesniye\w*|muennes\w*|muzekker\w*|masdar\w*|marife\w*|nekre\w*|muzari\w*|mazi\w*|emir\b|mechul\w*|malum\w*|sifat\w*|nat\b|natt?i\w*|zarf\w*|bedel\w*|tevkid\w*|tekid\w*|matuf\w*|atif\w*|tabi\w*|meful\w*|maful\w*|munada\w*|mustesna\w*|takdir\w*|gayr\w*|plural|singular|dual|feminine|masculine|definite|indefinite|passive|active|past|present|future|imperative|adjectives?|adverbs?|pronouns?|zamir\w*|conjunctions?|annexation|izafet\w*|genitive|nominative|accusative")]
TERMS = [(t, v, re.compile(r"(?<![\w-])(?:%s)(?!\w)" % p)) for t, v, p in TERMS]
MEANING = re.compile(r"(?<!\w)(anlam\w*|manasi\w*|mana\w*|demektir|tercume\w*|ceviri\w*|means?|meaning|translat\w*)(?!\w)"); NEG = re.compile(r"(?<!\w)(degil\w*|yok\w*|hicbir|asla|not|no|never|isnt|doesnt|cannot|without)(?!\w)")
ACTS = re.compile(r"yap|kil|etkile|gerektir|amil|hemen once|makes?|govern|acts?|right before|because of")
# plain wording: Turkish by the beginning of the word, English by the whole word. No quantifier (her, bütün, daima; all, every, always) and no number is in it.
PLAIN_EN = set("the a an word words sentence marked look at first find ask think remember answer right here what which who whom whose how why where does do is it its this that these in of on to by for from with and or as so because after before just stands stand comes come carries carry shows show shown sign signs state states office role place work job end ending ends last letter letters vowel mark marks governor governs govern governed makes make made acts act acted takes take you your write read say says tell choose question hint explanation then now when if there has have be are was correct see notice name called gives give given therefore thus question's itself directly next one".split())

WIDE = re.compile(r"(?<!\w)(her|butun|tum|daima|hep|hepsi|genellikle|bazen|all|every|always|each|any|usually|sometimes|only|yalniz\w*|sadece)(?!\w)")
RANK = {"role": 0, "jarrletter": 0, "governor": 0, "kind": 0, "state": 1, "sign": 2}      # office or governor → state → sign: a reason may only run this way


def plain(w, lang):
    if lang == "en": return w in PLAIN_EN
    return w in PLAIN_TR or any(len(s) >= 4 and w.startswith(s) for s in PLAIN_TR)


PLAIN_TR = set("kelime cumle isaretli irab alamet gorev amil soru sor sorusunu bul bak bakin dikkat son sonu sonunda sonundaki sonuna harf hareke hangi ne nedir kimdir neden nicin kim nasil nerede bu bunu bunun buna o onu onun ona ondan ve ile icin cunku bir de da ki mi mu midir mudur olan olarak oldugu olur ol once onceki oncesinde sonra sonraki hemen dusun hatirla cevab cevap dogru goster yap yapan yapar kil kilan kilar etkile gerektir gelen gel gelir geldigi iste yani burada kendi ondeki onunde onundeki onune basla basinda ilk adim oku incele bagli baglan yaz sec acikla soyle uzerinde altinda ustunde var dolayi yuzden sebep sebeb".split())


def pack(t, prev, word):
    """what the engines confirm of a word → {role, state, sign, governor, kind} or None"""
    e, m = t.get("e") or {}, t.get("m") or {}; ar = G.V.bare(m.get("ar")).replace("ة", "ه")
    if m.get("tier") != "certain" or m.get("role") not in ROLES or e.get("kind") != "noun" or "الظاهر ان" in ar or "ضمير" in ar.split("،")[0]: return None
    p = {"role": m["role"], "kind": "noun"}; st = e.get("claim"); said = [k for k, q in (("raf", "مرفوع"), ("nasb", "منصوب"), ("jarr", "مجرور")) if re.search("(?<![ء-ي])%s" % q, ar)]
    if st not in STATES or said != [st]: return None
    p["state"] = st; sg = next((k for k, q in (("damma", "الضمه الظاهره"), ("fatha", "الفتحه الظاهره"), ("kasra", "الكسره الظاهره")) if q in ar), None)
    if sg and sg in G.own_marks(word): p["sign"] = sg
    pe, pm = (prev[1].get("e") or {}, prev[1].get("m") or {}) if prev else ({}, {})
    if p["role"] == "majrur" and pe.get("pk") == "jarr" and pm.get("tier") == "certain" and pm.get("role") == "particle": p["governor"] = prev[0]
    return p


def name(p, k, lang):
    j = 0 if lang == "tr" else 1; return p[k] if k == "governor" else {"state": STATES, "sign": SIGNS, "role": ROLES}[k][p[k]][j]


def prompt(sent, word, p, ask, lang):
    """what the model is given: the sentence, the engines' facts, which fact is asked"""
    if lang == "tr":
        f = ["görevi: " + name(p, "role", lang), "i'râbı: " + name(p, "state", lang)] + (["alâmeti: " + name(p, "sign", lang)] if "sign" in p else []) + (["âmili: harf-i cer «%s»" % p["governor"]] if "governor" in p else [])
        return "Cümle: %s\nKelime: «%s»\nMotorun verdiği bilgiler — %s.\nSorulan: %s?\nYalnız bu bilgileri kullan. Üç satır yaz: Soru, İpucu, Açıklama. Soruda ve ipucunda cevabı söyleme." % (sent, word, "; ".join(f), ASK[ask][0])
    f = ["office: " + name(p, "role", lang), "state: " + name(p, "state", lang)] + (["sign: " + name(p, "sign", lang)] if "sign" in p else []) + (["governor: the jarr letter «%s»" % p["governor"]] if "governor" in p else [])
    return "Sentence: %s\nWord: «%s»\nFacts from the engine — %s.\nAsked: %s?\nUse only these facts. Write three lines: Question, Hint, Explanation. Do not give the answer in the question or the hint." % (sent, word, "; ".join(f), ASK[ask][1])


def template(x):
    """the plain wording that needs no model at all: the rival, the worked example, and the control of the gate"""
    p, a, w, L = x["pack"], x["ask"], x["word"], x["lang"]; n = lambda k: name(p, k, L); rest = [k for k in ("role", "state", "sign") if k in p and k != a]
    if L == "tr":
        q = {"state": "«%s» hangi i'râbdadır?", "sign": "«%s» kelimesinin i'râb alâmeti nedir?", "role": "«%s» kelimesinin cümledeki görevi nedir?", "governor": "«%s» kelimesinin âmili hangi kelimedir?"}[a] % w
        i = {"state": "Kelimenin son harekesine bak.", "sign": "Kelimenin son harfine bak: hangi harekeyi taşır?".replace("taşır", "gösterir"), "role": "Kelimenin son harekesine bak, sonra onu etkileyen kelimeyi bul.", "governor": "Kelimeden hemen önceki kelimeye bak."}[a]
        c = "«%s» %s olarak %s olur." % (w, n("role"), n("state")) + (" Alâmeti %s." % n("sign") if "sign" in p else "") + (" Onu %s yapan, hemen önce gelen harf-i cer «%s»." % (n("state"), n("governor")) if "governor" in p else "")
        return "Soru: %s\nİpucu: %s\nAçıklama: %s" % (q, i, c)
    q = {"state": "What is the state of «%s»?", "sign": "What is the sign of «%s»?", "role": "What is the office of «%s» in the sentence?", "governor": "Which word governs «%s»?"}[a] % w
    i = {"state": "Look at the last vowel of the word.", "sign": "Look at the last letter of the word: which vowel does it carry?", "role": "Look at the last vowel of the word, then find the word that acts on it.", "governor": "Look at the word right before it."}[a].replace("right before", "just before")
    c = "«%s» is %s, so it is %s." % (w, n("role"), n("state")) + (" Its sign is %s." % n("sign") if "sign" in p else "") + (" The jarr letter «%s» just before it makes it %s." % (n("governor"), n("state")) if "governor" in p else "")
    return "Question: %s\nHint: %s\nExplanation: %s" % (q, i, c)


HEAD = {"tr": ("soru", "ipucu", "aciklama"), "en": ("question", "hint", "explanation")}


def lines_of(text, heads):
    """the three named lines, or None"""
    L = [l.strip() for l in text.split("\n") if l.strip()]; part = []
    for l, k in zip(L, heads):
        m = re.match(r"\W*([^\s:]+)\s*:\s*(.+)", l)
        if m and fold(re.sub(r"\W", "", m.group(1))) == k: part.append(m.group(2))
    return part if len(L) == 3 == len(part) and not G.loop(text) and len(text) <= 900 and text.count("«") == text.count("»") and re.search(r"[.!?»]$", text) else None


def terms(f):
    """→ ([(type, value, place)], the text with the terms blanked)"""
    out = []
    for ty, v, rx in TERMS:
        out += [(ty, v, m.start()) for m in rx.finditer(f)]; f = rx.sub(lambda m: " " * len(m.group(0)), f)
    return out, f


def read(t, p, me, a, L):
    """one line about the word `me`, whose confirmed pack is p → (reasons to refuse, the asked fact a is named, what was named)"""
    why = set(); hit = False; last = []; me = nfc(me); gov = nfc(p.get("governor") or ""); named = set()
    for cl in re.split(r"(?<=[.!?;:])\s+|\s[—–]\s", t):
        other = [q for q in map(nfc, re.findall("«([^»]*)»", cl)) if q != me]; f = fold(re.sub("«[^»]*»", " ■ ", cl))
        if any(q != gov for q in other): why.add("other word")
        if re.search("[ء-ي]", f): why.add("other word")      # Arabic outside «…»: which word is meant is not said
        why |= {n for n, rx in (("meaning", MEANING), ("negation", NEG), ("too wide", WIDE)) if rx.search(f)}
        found, g = terms(f); at = [(k, RANK.get(ty, 9)) for ty, _, k in found] + ([(q.start(), 0) for q in re.finditer("■", f)] if gov and gov in other else [])
        m = re.search(r"(?<!\w)(oldugu icin|dolayi|sebebiyle|bu yuzden|because|therefore|thus|so|cunku)(?!\w)", f)
        if m:
            a1, b1 = [r for k, r in at if k < m.start()] or last, [r for k, r in at if k > m.start()]; cause, effect = (b1, a1) if m.group(1) in ("because", "cunku") else (a1, b1)
            if cause and effect and min(cause) > min(effect): why.add("reason")
        last = [r for _, r in at] or last
        for ty, v, _ in found:
            named.add((ty, v))
            if ty is None or v is None or (ty == "jarrletter" and "governor" not in p) or (ty != "jarrletter" and p.get(ty) is None): why.add("no fact for it")
            elif ty != "jarrletter" and p[ty] != v: why.add("fact: " + ty)
        if other and all(q == gov for q in other) and any(ty in ("state", "sign", "role", "kind") for ty, _, _ in found) and not ACTS.search(f): why.add("other word")      # «فِي» mecrûrdur
        if other: named |= {("governor", q) for q in other}
        hit |= says(named, a, p.get(a))
        if any(not plain(w, L) for w in re.findall(r"[^\W\d_]+|\d+", g.replace("■", " "))): why.add("unread wording")
    return why, hit, named


def says(named, a, v):
    """is the fact (a = v) told by what a line names?"""
    return (a, v) in named or (a == "state" and v == "jarr" and ("role", "majrur") in named) or (a == "role" and v == "majrur" and ("jarrletter", 1) in named)


def gate(x, text):
    """an exercise → sorted reasons to refuse; [] = passes"""
    p, a, L = x["pack"], x["ask"], x["lang"]; part = lines_of(nfc(text).strip(), HEAD[L])
    if not part: return ["form"]
    why = set()
    for k, t in enumerate(part):
        w, hit, _ = read(t, p, x["word"], a, L); why |= w
        if k < 2 and hit: why.add("gives it away")
        if k == 2 and not hit: why.add("no answer")
    return sorted(why)


# ── THE HINT LADDER: question → rule → a worked parallel example. The third step works on ANOTHER sentence whose answer is another one ──
RULE = {"fail": "raf", "naibFail": "raf", "mubtada": "raf", "khabar": "raf", "ismKana": "raf", "khabarInna": "raf", "mafulBih": "nasb", "khabarKana": "nasb", "ismInna": "nasb", "hal": "nasb", "tamyiz": "nasb", "mudafIlayh": "jarr", "majrur": "jarr"}      # build() proves it against the engine's own «family» step
SIGN_OF = {"raf": "damma", "nasb": "fatha", "jarr": "kasra"}
STEPS = {"tr": ("soru", "kural", "ornek"), "en": ("question", "rule", "example")}


def ladder_prompt(x):
    """what the model is given for the ladder: both words with their facts"""
    L, a, y = x["lang"], x["ask"], x["parallel"]; T = L == "tr"; f = lambda p: "; ".join(("%s: %s" % (dict(zip(("role", "state", "sign", "governor"), ("görevi", "i'râbı", "alâmeti", "âmili") if T else ("office", "state", "sign", "governor")))[k], name(p, k, L))) for k in ("role", "state", "sign", "governor") if k in p)
    if T: return "Cümle: %s\nKelime: «%s» — %s.\nBaşka bir cümle: %s\nOradaki kelime: «%s» — %s.\nSorulan: %s?\nÜç satır yaz: Soru (yol gösteren kısa bir soru), Kural (genel kural), Örnek (öteki kelimenin çözümü). Yalnız bu bilgileri kullan. Sorulan kelimenin cevabını hiçbir satırda söyleme." % (" ".join(x["words"]), x["word"], f(x["pack"]), y["sentence"], y["word"], f(y["pack"]), ASK[a][0])
    return "Sentence: %s\nWord: «%s» — %s.\nAnother sentence: %s\nIts word: «%s» — %s.\nAsked: %s?\nWrite three lines: Question (a short guiding question), Rule (the general rule), Example (the other word worked out). Use only these facts. Do not give the answer for the asked word in any line." % (" ".join(x["words"]), x["word"], f(x["pack"]), y["sentence"], y["word"], f(y["pack"]), ASK[a][1])


def ladder(x):
    a, L, y = x["ask"], x["lang"], x["parallel"]; p, w = y["pack"], y["word"]; T = L == "tr"; n = lambda k: name(p, k, L)
    q = {"state": ("Kelimenin son harekesi nedir, onu etkileyen ne?", "Which vowel does the word end with, and what acts on it?"), "sign": ("Kelimenin son harfi hangi harekeyi gösterir?", "Which vowel does the last letter carry?"),
         "role": ("Bu kelimeyi etkileyen hangi kelime?", "Which word acts on this word?"), "governor": ("Kelimeden hemen önce ne var?", "What comes just before the word?")}[a][not T]
    r = {"state": ("Fâil merfû, mef'ûlün bih mansûb, muzâfun ileyh mecrûr olur.", "The fāʿil is marfūʿ, the mafʿūl bihi is manṣūb, the muḍāf ilayh is majrūr."),
         "sign": ("Merfû ismin alâmeti damme, mansûb ismin alâmeti fetha, mecrûr ismin alâmeti kesre olur.", "The sign of the marfūʿ noun is ḍamma, the sign of the manṣūb noun is fatḥa, the sign of the majrūr noun is kasra."),
         "role": ("Merfû isim fâil, mübtedâ, haber olur; mansûb isim mef'ûlün bih, inne'nin ismi olur; mecrûr isim muzâfun ileyh olur, harf-i cerle mecrûr olur.", "The marfūʿ noun is fāʿil, mubtadaʾ, khabar; the manṣūb noun is mafʿūl bihi, ism inna; the majrūr noun is muḍāf ilayh, majrūr by a jarr letter."),
         "governor": ("Harf-i cer, ondan sonra gelen ismi mecrûr yapar.", "The jarr letter makes the noun right after it majrūr.")}[a][not T]
    e = ("«%s» %s olur, bu yüzden %s olur." if T else "«%s» is %s, so it is %s.") % (w, n("role"), n("state")) if p["role"] != "majrur" else ("«%s» %s olur." if T else "«%s» is %s.") % (w, n("role"))
    e += ((" Alâmeti %s." if T else " Its sign is %s.") % n("sign") if "sign" in p else "") + ((" Onu mecrûr yapan, hemen önce gelen harf-i cer «%s»." if T else " The jarr letter «%s» right before it makes it majrūr.") % p["governor"] if "governor" in p else "")
    return ("Soru: %s\nKural: %s\nÖrnek: %s" if T else "Question: %s\nRule: %s\nExample: %s") % (q, r, e)


def rule_line(t, x):
    """the second step: general rules only. Every pair office–state, state–sign in it must be the engine's; the asked fact may stand there only beside another of its kind"""
    why = set(); a, v, L = x["ask"], x["pack"][x["ask"]], x["lang"]; names = set()
    if "«" in t or re.search("[ء-ي]", t): why.add("other word")
    for cl in re.split(r"[,;.]\s*", t):
        f = fold(cl); found, g = terms(f); st = {q for ty, q, _ in found if ty == "state"}; names |= {(ty, q) for ty, q, _ in found}
        why |= {n for n, rx in (("meaning", MEANING), ("negation", NEG), ("too wide", WIDE)) if rx.search(f)}
        for ty, q, _ in found:
            if ty is None or q is None or (ty == "kind" and q != "noun"): why.add("no fact for it")
            if ty == "role" and st - {RULE[q]}: why.add("fact: rule")
            if ty == "sign" and st - {k for k, z in SIGN_OF.items() if z == q}: why.add("fact: rule")
            if ty == "jarrletter" and st - {"jarr"}: why.add("fact: rule")
        if len(st) > 1: why.add("fact: rule")
        if any(not plain(w, L) for w in re.findall(r"[^\W\d_]+|\d+", g)): why.add("unread wording")
        if re.search(r"(?<!\w)(bu|this) (kelime|isim|word|noun)", f): why.add("gives it away")
    if says(names, a, v) and len({q for ty, q in names if ty == a}) < 2: why.add("gives it away")
    if not {ty for ty, _ in names} & {"role", "state", "sign", "jarrletter"}: why.add("no rule")
    return why


def gate_ladder(x, text):
    """the hint ladder → sorted reasons to refuse; [] = passes"""
    p, a, L, y = x["pack"], x["ask"], x["lang"], x["parallel"]; part = lines_of(nfc(text).strip(), STEPS[L])
    if not part: return ["form"]
    why = set(); w, hit, _ = read(part[0], p, x["word"], a, L); why |= {"1 " + k for k in w} | ({"1 gives it away"} if hit else set()); why |= {"2 " + k for k in rule_line(part[1], x)}
    w, hit, named = read(part[2], y["pack"], y["word"], a, L); why |= {"3 " + k for k in w}
    if not hit: why.add("3 not worked out")
    if says(named, a, p[a]) or G.fold(x["word"]) in {G.fold(z) for z in re.findall("[ء-ي\u064B-\u0652]+", part[2] + " " + y["sentence"])}: why.add("3 holds the answer")
    return sorted(why)


def plant_ladder(x, kind):
    a, L, y, p = x["ask"], x["lang"], x["parallel"], x["pack"]; T = L == "tr"; j = 0 if T else 1; q, r, e = ladder(x).split("\n"); v = "«%s»" % p["governor"] if a == "governor" else name(p, a, L); z = h(kind, x["id"]); bad = [k for k in STATES if k != RULE[y["pack"]["role"]]][z % 2]
    S = {"step 1 tells the answer": (q + (" Cevap: %s." if T else " Answer: %s.") % v, r, e),
         "step 2 names the answer alone": (q, (("Kural: Bu kelime %s olur." if T else "Rule: This word is %s.") % v) if a != "governor" else None, e),
         "step 2: a wrong rule": (q, r + (" %s %s olur." if T else " The %s is %s.") % (ROLES[y["pack"]["role"]][j], STATES[bad][j]), e),
         "step 2: a wrong sign": (q, r + (" %s ismin alâmeti %s olur." if T else " The sign of the %s noun is %s.") % (STATES[bad][j], SIGNS[SIGN_OF[[k for k in STATES if k != bad][z % 2]]][j]), e),
         "step 3 works the asked word": (q, r, ("Örnek: " if T else "Example: ") + template(x).split("\n")[2].split(": ", 1)[1]),
         "step 3 adds the answer": (q, r, e + ((" Senin kelimen %s." if T else " Your word is %s.") % v)),
         "step 3: a wrong state": (q, r, e + (" «%s» %s olur." if T else " «%s» is %s.") % (y["word"], STATES[bad][j])),
         "step 3 is not worked out": (q, r, ("Örnek: «%s» kelimesine bak." if T else "Example: Look at the word «%s».") % y["word"]),
         "a fact no engine gave": (q, r, e + (" Bu kelime müfreddir." if T else " The word is singular.")), "a meaning": (q, r, e + (" Anlamı «ev» demektir." if T else " It means house."))}[kind]
    return "\n".join(S) if all(S) else None


LKINDS = ["step 1 tells the answer", "step 2 names the answer alone", "step 2: a wrong rule", "step 2: a wrong sign", "step 3 works the asked word", "step 3 adds the answer", "step 3: a wrong state", "step 3 is not worked out", "a fact no engine gave", "a meaning"]


# ── planted mistakes: each takes the plain wording and puts ONE wrong thing in it → a text the gate must refuse ──
def swap(text, a, b): return text.replace(a, b) if a in text else None


def plant(x, kind):
    p, L, a = x["pack"], x["lang"], x["ask"]; j = 0 if L == "tr" else 1; T = template(x); q, i, c = T.split("\n"); w = x["word"]; r = h(kind, x["id"]); o = lambda D, v: [k for k in D if k != v][r % (len(D) - 1)]; tr = L == "tr"
    if kind == "state turned":
        k = o(STATES, p["state"]); D = c.replace(ROLES[p["role"]][j], "\0").replace(STATES[p["state"]][j], STATES[k][j]).replace("\0", ROLES[p["role"]][j]); return "\n".join((q, i, D))
    if kind == "sign turned": return "\n".join((q, i, c.replace(SIGNS[p["sign"]][j], SIGNS[o(SIGNS, p["sign"])][j]))) if "sign" in p else None
    if kind == "office turned": return "\n".join((q, i, c.replace(ROLES[p["role"]][j], ROLES[o(ROLES, p["role"])][j])))
    if kind == "another governor":
        z = [v for v in x["words"] if v not in (w, p.get("governor"))]; return "\n".join((q, i, c + (" Onu %s yapan «%s»." if tr else " The word that makes it %s is «%s».") % (STATES[p["state"]][j], z[r % len(z)]))) if z else None
    if kind == "governor given the state": return "\n".join((q, i, c + (" «%s» %s." if tr else " «%s» is %s.") % (p["governor"], STATES[p["state"]][j]))) if "governor" in p else None
    if kind == "a wrong general rule": k = o(STATES, p["state"]); return "\n".join((q, i, c + (" %s %s olur." if tr else " %s is %s.") % (ROLES[p["role"]][j], STATES[k][j])))
    if kind == "a rule made too wide": return "\n".join((q, i, c + (" Her %s kelime %s olur." if tr else " Every %s word is %s.") % (STATES[p["state"]][j], ROLES[p["role"]][j])))
    if kind == "a fact no engine gave": return "\n".join((q, i, c + ((" Bu kelime müennestir.", " Bu kelime cemidir.", " Bu isim nekredir.") if tr else (" The word is feminine.", " The word is plural.", " The noun is indefinite."))[r % 3]))
    if kind == "a meaning": return "\n".join((q, i, c + (" Anlamı «ev» demektir." if tr else " It means house.")))
    if kind == "a denial": return "\n".join((q, i, c + (" Bu kelime %s değildir." if tr else " The word is not %s.") % STATES[o(STATES, p["state"])][j]))
    if kind == "the hint gives it away": v = ("«%s»" % p["governor"]) if a == "governor" else name(p, a, L); return "\n".join((q, i + ((" Cevap: %s." if tr else " Answer: %s.") % v), c))
    if kind == "the question gives it away" and a != "governor": return "\n".join((q[:-1] + ((", %s mi?" if tr else ", is it %s?") % name(p, a, L)), i, c))
    if kind == "the answer is missing": return "\n".join((q, i, ("Açıklama: Kelimenin son harfine bak." if tr else "Explanation: Look at the last letter of the word.")))
    if kind == "reason turned round": return "\n".join((q, i, c + (" %s olduğu için %s olur." if tr else " It is %s, therefore it is %s.") % ((SIGNS[p["sign"]][j]).capitalize() if tr else "marked with " + SIGNS[p["sign"]][j], ROLES[p["role"]][j]))) if "sign" in p else None
    return None


KINDS = ["state turned", "sign turned", "office turned", "another governor", "governor given the state", "a wrong general rule", "a rule made too wide", "a fact no engine gave", "a meaning", "a denial", "the hint gives it away", "the question gives it away", "the answer is missing", "reason turned round"]


def pool(rows, F):
    """words of TRAIN sentences whose pack is confirmed AND whose authored line says the same: the worked examples, easiest story first (no text whose rights are open: edu_sft.NADWI)"""
    lv = {p.parent.name: json.loads(p.read_text(encoding="utf-8"))["level"] for p in (HERE.parents[1] / "content/samples").glob("*/manifest.json")}; Y = []
    for sid, ws in rows.items():
        W = [nfc(w["full"]) for w in ws]; T = F.get(sid) or []
        if len(W) != len(T) or not 3 <= len(W) <= 10: continue
        for i, t in enumerate(T):
            p = pack(t, (W[i - 1], T[i - 1]) if i else None, W[i]); r = t.get("r") or {}
            if p and "sign" in p and r.get("role") == p["role"] and r.get("kase") == p["state"] and r.get("sign") == p["sign"] and W.count(W[i]) == 1: Y.append({"id": "%s#%d" % (sid, i), "level": lv.get(sid.split(":")[0], 9), "sentence": " ".join(W), "word": W[i], "pack": p})
    return sorted(Y, key=lambda y: (y["level"], len(y["sentence"].split()), h("pool", y["id"])))


def parallel(x, Y):
    """another sentence, the same question, another answer; none of the asked word in it"""
    a, v = x["ask"], x["pack"][x["ask"]]; me = G.fold(x["word"]); C = []
    for y in Y:
        q = y["pack"]
        if a not in q or G.fold(str(q[a])) == G.fold(str(v)) and a == "governor" or q[a] == v or me in {G.fold(z) for z in y["sentence"].split()}: continue
        if says({(k, q[k]) for k in ("role", "state", "sign") if k in q} | ({("governor", nfc(q["governor"])), ("jarrletter", 1)} if "governor" in q else set()), a, v): continue
        C.append(y)
        if len(C) == 60: break
    return C[h("par", x["id"]) % len(C)] if C else None


def build(A):
    F = {}; keep = {}; tr = {}
    for r in rd(A.shots):
        if r["task"] == "irab" and not r["id"].startswith(G.D.NADWI): tr.setdefault(r["id"].split("#")[0], r["words"])
    for r in rd(A.rows):
        if r["task"] == "irab": keep.setdefault(r["id"].split("#")[0], r["words"])
    fk = collections.Counter()
    for l in open(A.facts, encoding="utf-8"):
        d = json.loads(l)
        if not d.get("al"): continue
        for t in d["t"]:      # the rule table of the ladder against the engine's own «family» step
            r = t.get("r") or {}; fam = [z["en"] for z in t.get("s") or [] if z["k"] == "family"]
            if fam and r.get("role") in RULE and not r.get("conf"): fk[RULE[r["role"]] == G.V.first_state(fam[0].split("so it must be")[-1])] += 1
        if d["id"] in keep or d["id"] in tr: F[d["id"]] = d["t"]
    print("the ladder's rule table against the engine's «family» step (agrees / differs):", fk[True], fk[False]); Y = pool(tr, F)
    X = []; n = collections.Counter()
    for sid, T in ((k, F[k]) for k in keep if k in F):
        W = [nfc(w["full"]) for w in keep[sid]]
        if len(W) != len(T) or not 3 <= len(W) <= 24: continue
        for i, t in enumerate(T):
            n["words"] += 1; p = pack(t, (W[i - 1], T[i - 1]) if i else None, W[i])
            if not p: continue
            n["words with a confirmed pack"] += 1; r = t.get("r") or {}; au = {"role": r.get("role") or "", "state": r.get("kase") or "", "sign": r.get("sign") or ""} if r and not r.get("cited") else {}
            if W.count(W[i]) > 1: continue
            wid = "%s#%d" % (sid, i); asks = [k for k in ("state", "sign", "role", "governor") if k in p]; a = asks[h("ask", wid) % len(asks)]; L = ("tr", "en")[h("lang", wid) % 2]
            X.append({"id": wid + ":ex", "task": "ex", "form": a, "ask": a, "lang": L, "word": W[i], "words": W, "pack": p, "authored": au, "user": prompt(G.D.P.sentence_text(keep[sid], i), W[i], p, a, L)})
    q = collections.Counter(); Z = []
    for x in X:
        d = [k for k, v in x["authored"].items() if v and k in x["pack"] and v != x["pack"][k]]
        for k, v in x["authored"].items():
            if v and k in x["pack"]: q[k + (" differs" if k in d else " same")] += 1
        if d: n["left out: the authored line says otherwise"] += 1; continue      # the authored line decides
        x["parallel"] = parallel(x, Y)
        if not x["parallel"]: n["left out: no parallel example"] += 1; continue
        x["output"] = template(x); Z.append(x)
    X = Z
    by = collections.defaultdict(list); [by[(x["ask"], x["pack"]["role"])].append(x) for x in sorted(X, key=lambda x: h("pick", x["id"]))]; out = []      # dealt in turn, so that the common jarr letters do not fill the paper
    while len(out) < A.n and any(by.values()):
        for k in sorted(by):
            if by[k] and len(out) < A.n: out.append(by[k].pop(0))
    pathlib.Path(A.out).write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in out), encoding="utf-8")
    pathlib.Path(A.out + ".ladder").write_text("".join(json.dumps({**x, "task": "ladder", "user": ladder_prompt(x), "output": ladder(x)}, ensure_ascii=False) + "\n" for x in out), encoding="utf-8"); print("exercises: %d possible, %d written → %s ·" % (len(X), len(out), A.out), dict(n))
    print("the pack against the authored line:", dict(q)); pathlib.Path(A.out + ".info").write_text(json.dumps({"possible": len(X), "written": len(out), "n": n, "authored": q}, ensure_ascii=False))


def measure(A):
    X = rd(A.ex); rep = []; say = lambda *x: (rep.append(" ".join(map(str, x))), print(*x)); info = json.loads(pathlib.Path(A.ex + ".info").read_text())
    say("v376-LLM — THE FACT GATE ON EXERCISES (tools/llm/edu_ex.py measure): %d exercises, %s, by language %s" % (len(X), dict(collections.Counter(x["ask"] for x in X)), dict(collections.Counter(x["lang"] for x in X))))
    say("the packs behind them (%d possible exercises; %s) against the authored line, which the pack never read: %s" % (info["possible"], info["n"], info["authored"]), "")
    def row(nm, P, G1=None):
        D = [(x, (G1 or gate)(x, P[x["id"]])) for x in X if P.get(x["id"]) is not None]; c = collections.Counter(w for _, g in D for w in g); ps = sum(not g for _, g in D)
        if D: say("  %-32s n %4d · refused %4d (%5.1f %%) · passed %4d · %s" % (nm, len(D), len(D) - ps, 100 * (len(D) - ps) / len(D), ps, dict(c.most_common(9))))
        return D
    say("THE PLAIN WORDING (no model; every fact right — should pass)"); row("template", {x["id"]: template(x) for x in X}); say("", "ONE WRONG THING PLANTED IN IT (should be refused)")
    for k in KINDS: row(k, {x["id"]: plant(x, k) for x in X})
    say("", "THE HINT LADDER — question → rule → worked parallel example (1, 2, 3 = the step the reason belongs to)"); row("the plain wording", {x["id"]: ladder(x) for x in X}, gate_ladder); [row(k, {x["id"]: plant_ladder(x, k) for x in X}, gate_ladder) for k in LKINDS]
    say("  the parallels: %d different examples; story level %s" % (len({x["parallel"]["id"] for x in X}), dict(sorted(collections.Counter(x["parallel"]["level"] for x in X).items()))))
    for x in [x for x in X if x["lang"] == "tr"][:4]: say("   ", " ".join(x["words"]), "\n     asked: «%s» — %s · answer: %s" % (x["word"], ASK[x["ask"]][0], name(x["pack"], x["ask"], "tr")), "\n     example sentence: " + x["parallel"]["sentence"], "\n     " + ladder(x).replace("\n", "\n     "))
    for z in A.pred or []:
        n, f = z.split("=", 1); P = {d["id"]: d["pred"] for d in rd(f)}; lad = n.startswith("ladder"); gg, tt = (gate_ladder, ladder) if lad else (gate, template); say("", "TEXTS A MODEL WROTE — " + n); D = row("all", P, gg)
        for a in ("state", "sign", "role", "governor"): row("  asked: " + a, {x["id"]: P.get(x["id"]) for x in X if x["ask"] == a}, gg)
        same = sum(1 for x, g in D if not g and P[x["id"]].strip() == tt(x)); say("  of the passed, word for word the plain wording: %d" % same)
        for x, g in D[:0] + [d for d in D if not d[1]][:3] + [d for d in D if d[1]][:5]: say("   ", "PASSED" if not g else "REFUSED %s" % g, "·", x["word"], x["pack"], "asked", x["ask"], "\n       ", P[x["id"]].strip().replace("\n", " ⏎ ")[:420])
    if A.write: pathlib.Path(A.write).write_text("\n".join(rep) + "\n", encoding="utf-8")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=("build", "check", "measure")); [ap.add_argument("--" + k) for k in ("rows", "facts", "out", "ex", "write", "shots")]; ap.add_argument("--n", type=int, default=200); ap.add_argument("--pred", nargs="*"); A = ap.parse_args()
    if A.cmd == "build": build(A)
    elif A.cmd == "measure": measure(A)
    else:
        P = {d["id"]: d["pred"] for d in rd(A.pred[0])}; g = {x["id"]: gate(x, P[x["id"]]) for x in rd(A.ex) if x["id"] in P}; pathlib.Path(A.out).write_text("".join(json.dumps({"id": k, "pass": not v, "why": v}, ensure_ascii=False) + "\n" for k, v in g.items()), encoding="utf-8"); print("%d of %d pass" % (sum(not v for v in g.values()), len(g)))
