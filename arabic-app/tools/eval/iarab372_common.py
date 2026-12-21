# -*- coding: utf-8 -*-
"""tools/eval/iarab372_common.py — v372-DATA: what the parsers of the CLASSICAL iʿrāb books share.

  · the Shamela page reader (the author's text only: everything under the page's rule — the editor's footnotes — is cut; a footnote
    call «(١)» is dropped; text the editor put in square brackets is kept apart as kind 'e' and never read as the author's statement);
  · the Qurʾān base text (the verses of the role corpus, content/eval/roles_{train,dev,retired369}.jsonl — the text the role corpus
    already uses) and each sūra's tier (content/eval/roles_split.json);
  · the reader of a classical iʿrāb STATEMENT → the app's own labels (the role list of tools/ml/ft_train.py / tools/eval/roles_parse.py:
    naib mutlaq lah maah maful zarf ismKana ismInna khabarKana khabarInna mubtada khabar fail mudafIlayh nat atf badal hal tamyiz tawkid
    munada mustathna majrur; «verb», «particle»; the case where stated: raf nasb jarr jazm).
The older grammarians do not write «مبتدأ مرفوع وعلامة رفعه …»: they write «رفع بالابتداء», «نصب على الحال», «جرّ بالإضافة», «نسق على …»,
«اسم ما لم يسمّ فاعله». CLAIMS below is that vocabulary. A statement is read ONLY at its head (the first words after the word it speaks
of); a statement that offers two analyses, a reading other than the base text's, or a hedge is marked `alt` and is no training label.
Downloaded pages are data: run the parsers with `python3 -I`."""
import re, html, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
AD = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
MARKS = re.compile('[ً-ْٰـۖ-ۭٓ-ٕ]')
def bare(x): return MARKS.sub('', x)
def H(x): return re.sub('[أإآٱ]', 'ا', bare(x)).replace('ى', 'ي').replace('ة', 'ه')
def letters(x): return re.sub('[^ء-ي]', '', H(x))
def lw(x): return [w for w in (letters(t) for t in x.split()) if w]
ROLES = ["mubtada", "khabar", "fail", "naib", "maful", "mutlaq", "lah", "maah", "zarf", "ismKana", "khabarKana", "ismInna", "khabarInna",
         "mudafIlayh", "majrur", "nat", "atf", "badal", "hal", "tamyiz", "tawkid", "munada", "mustathna", "noun", "verb", "particle"]
CASES = ["raf", "nasb", "jarr", "jazm"]
CASE_OF = dict(naib='raf', mubtada='raf', khabar='raf', fail='raf', ismKana='raf', khabarInna='raf', mutlaq='nasb', lah='nasb', maah='nasb', maful='nasb',
               zarf='nasb', ismInna='nasb', khabarKana='nasb', hal='nasb', tamyiz='nasb', mudafIlayh='jarr', majrur='jarr')

# ── the Shamela page ────────────────────────────────────────────────────────────────────────────────────────────────────────────
def load_page(path):
    """→ (print page number | None, [paragraph: [(kind, text)]]) — kinds: the span classes 'c1'…'c5', 't' plain text, 'e' the editor's
    square brackets. Footnotes (under the rule) are cut."""
    s = open(path, encoding='utf-8', errors='replace').read()
    m = re.search(r'<div class="nass[^"]*" data-page-id="(\d+)" data-page-num="(\d+)">(.*?)</div>\s*<div id="appended_pages">', s, re.S)
    if not m: return None, []
    raw = m.group(3)
    raw = re.sub(r'<a href="#p\d+" class="btn_tag[^>]*>.*?</a>', '', raw, flags=re.S)
    raw = re.sub(r'<span class="anchor" id="p\d+"></span>|<span id="p\d+" class="anchor"></span>', '', raw)
    raw = re.split(r'<hr|<p class="hamesh"', raw)[0]
    paras = []
    for para in re.findall(r'<p(?: [^>]*)?>(.*?)</p>', raw, re.S):
        toks = []; pos = 0
        # spans may nest one level (a c5 inside a c4): read the outermost
        for mm in re.finditer(r'<span class="(c\d)">((?:(?!<span).)*?(?:<span[^>]*>.*?</span>(?:(?!<span).)*?)*?)</span>', para, re.S):
            if mm.start() > pos: toks.append(('t', para[pos:mm.start()]))
            toks.append((mm.group(1), mm.group(2))); pos = mm.end()
        if pos < len(para): toks.append(('t', para[pos:]))
        out = []
        for k, x in toks:
            x = html.unescape(re.sub(r'<[^>]+>', '', x)); x = re.sub(r'\(\s*[٠-٩0-9]+\s*\)|⦗[^⦘]*⦘', ' ', x) if k == 't' else x
            if k == 't':                                         # the editor's square brackets inside plain text
                p2 = 0
                for b in re.finditer(r'\[[^\[\]]*\]', x):
                    if b.start() > p2: out.append(('t', x[p2:b.start()]))
                    out.append(('e', b.group(0))); p2 = b.end()
                if p2 < len(x): out.append(('t', x[p2:]))
            else: out.append((k, x))
        merged = []
        for k, x in out:
            if not x: continue
            if k == 't' and merged and merged[-1][0] == 't': merged[-1] = ('t', merged[-1][1] + x)
            else: merged.append((k, x))
        if merged: paras.append(merged)
    return int(m.group(2)), paras

# ── the Qurʾān base text ────────────────────────────────────────────────────────────────────────────────────────────────────────
def quran():
    """→ (verses {(s, a): {'w': [vowelled words], 'l': [letters], 'page86': …}}, tier {s: train|dev|retired}, names {s: name})"""
    sp = json.loads((ROOT / 'content/eval/roles_split.json').read_text(encoding='utf-8'))
    tier = {int(n): v['split'] for n, v in sp['suras'].items()}; names = {int(n): v['name'] for n, v in sp['suras'].items()}
    V = {}
    for f in ('roles_train', 'roles_dev', 'roles_retired369'):
        for l in (ROOT / 'content/eval' / (f + '.jsonl')).read_text(encoding='utf-8').splitlines():
            if not l.strip(): continue
            r = json.loads(l); V[(r['sura'], r['aya'])] = {'w': [x['w'] for x in r['words']], 'l': [letters(x['w']) for x in r['words']], 'g86': r['words'], 'inapp': bool(r.get('inapp'))}
    return V, tier, names
# the muṣḥaf writes some words without the alif the books write (الرحمن / الرحمان, ملك / مالك, السموت / السماوات …): compare on a skeleton
def skel(x):
    x = letters(x); x = x.replace('ا', '').replace('ء', '').replace('ؤ', 'و').replace('ئ', 'ي')
    return x
def same_word(a, b):
    """two spellings of one Qurʾān word (letters; then without alif / hamza seats)"""
    a1, b1 = letters(a), letters(b)
    return bool(a1) and (a1 == b1 or (len(a1) > 1 and skel(a) == skel(b) and skel(a) != ''))

# ── the statement reader ────────────────────────────────────────────────────────────────────────────────────────────────────────
KANA = r'(?:كان|كانت|كانوا|كنتم|كنا|كنت|يكون|تكون|يكن|تكن|نكن|اكن|اكون|نكون|يكونوا|تكونوا|كونوا|كن|ليس|ليست|ليسوا|لستم|لست|لسنا|صار|اصبح|اصبحوا|اصبحتم|يصبح|تصبح|امسي|اضحي|ظل|ظلت|يظل|بات|زال|يزال|تزال|يزالون|زالت|دام|دمت|دمتم|كاد|يكاد|تكاد|كادوا|عسي|ما زال|لا يزال|ما دام)'
INNA = r'(?:ان|لكن|كان|لعل|ليت)'
B = r'(?![ء-ي])'       # a word's end
A = r'(?<![ء-ي])'      # a word's beginning
CS = r'(?:رفع|نصب|جر|خفض|مرفوع[هة]?|منصوب[هة]?|مجرور[هة]?|مخفوض[هة]?|في موضع رفع|في موضع نصب|في موضع جر|في موضع خفض|في محل رفع|في محل نصب|في محل جر|موضعه رفع|موضعه نصب|موضعه جر|موضعها رفع|موضعها نصب|موضعها جر)'
# (role, pattern) — read on H(text) (marks off, hamza seats folded, ى → ي, ة → ه); the EARLIEST match wins
CLAIMS = [
    ('naib',       A + r'(?:اسم|مفعول) ما لم يسم فاعله|' + A + r'نائب (?:عن )?(?:ال)?فاعل|' + A + r'(?:قام|يقوم|قائم|اقيم) مقام الفاعل|' + A + r'لما لم يسم فاعله|' + A + r'مفعول لم يسم فاعله'),
    ('mutlaq',     A + r'مفعول مطلق|(?:نصب|منصوب[هة]?|انتصب|انتصابه) علي (?:انه )?(?:ال)?مصدر' + B + r'|' + A + r'مصدر مؤكد|' + A + r'نائب عن المصدر'),
    ('lah',        A + r'مفعول (?:له|لاجله|من اجله)' + B),
    ('maah',       A + r'مفعول معه' + B),
    ('zarf',       A + r'مفعول فيه|(?:نصب|منصوب[هة]?|انتصب) علي (?:ال)?ظرف(?:يه)?' + B + r'|' + A + r'ظرف (?:زمان|مكان|ل|لما|ملغي|متعلق)|^ظرف' + B),
    ('maful',      A + r'مفعول (?:به|اول|ثان|ثاني|ثالث)' + B + r'|' + A + r'(?:ال)?مفعول(?:ه)?' + B + r'(?! (?:مطلق|له|لاجله|من اجله|معه|فيه|ما لم|لم يسم))'),
    ('ismKana',    A + r'اسم «?' + KANA + r'»?' + B + r'|' + A + r'اسم ما (?:الحجازيه|النافيه)|(?:رفع|مرفوع[هة]?) ب«?' + KANA + r'»?' + B),
    ('khabarKana', A + r'خبر «?' + KANA + r'»?' + B + r'|' + A + r'خبر ما (?:الحجازيه|النافيه)'),
    ('ismInna',    A + r'اسم «?' + INNA + r'»?' + B + r'|(?:نصب|منصوب[هة]?) ب«?' + INNA + r'»?' + B + r'|' + A + r'اسم لا (?:النافيه للجنس|التبرئه)|(?:نصب|منصوب[هة]?) ب(?:لا )?التبرئه'),
    ('khabarInna', A + r'خبر «?' + INNA + r'»?' + B),
    ('mubtada',    A + r'مبتدا' + B + r'|(?:رفع|مرفوع[هة]?|ارتفع|يرتفع) (?:ب|علي )الابتداء|' + A + r'ابتداء' + B + r'(?! الغايه| غايه)'),
    ('khabar',     A + r'خبر(?: ال)?(?:ابتداء|مبتدا)|' + A + r'(?:ال)?خبر(?:ه|ها)?' + B + r'(?! (?:«?' + KANA + r'|«?' + INNA + r'|ما' + B + r'|لا' + B + r'))'),
    ('fail',       A + r'فاعل(?:ه)?' + B + r'|(?:رفع|مرفوع[هة]?|ارتفع) بفعله(?:م|ا|ما)?' + B),
    ('mudafIlayh', A + r'مضاف اليه|(?:جر|خفض|مجرور[هة]?|مخفوض[هة]?) ب(?:ال)?اضافه'),
    ('nat',        A + r'(?:نعت|صفه)' + B + r'(?! مشبهه)|' + A + r'(?:ال)?نعت' + B + r'|' + A + r'وصف ل'),
    ('atf',        A + r'(?:معطوف[هة]?|عطف|نسق|منسوق) علي|' + A + r'عطف بيان|' + A + r'(?:جر|رفع|نصب|خفض) (?:ب|علي )?(?:ال)?نسق|^(?:معطوف|عطف|نسق)' + B + r'(?! و)'),
    ('badal',      A + r'بدل(?:ا)?' + B + r'(?! اشتمال من| عن)|' + A + r'البدل' + B + r'|' + A + r'(?:نصب|رفع|جر|خفض) علي البدل'),
    ('hal',        A + r'حال(?:ا)?' + B + r'|(?:نصب|منصوب[هة]?|انتصب) علي (?:ال)?حال|في موضع (?:ال)?حال|' + A + r'الحال' + B),
    ('tamyiz',     A + r'تمييز(?:ا)?' + B + r'|(?:نصب|منصوب[هة]?|انتصب) علي (?:ال)?(?:تمييز|تفسير|بيان)' + B + r'|' + A + r'التمييز' + B),
    ('tawkid',     A + r'(?:توكيد|تاكيد|توكيدا|تاكيدا) ل|' + A + r'(?:نصب|رفع|جر) علي (?:ال)?(?:توكيد|تاكيد)'),
    ('munada',     A + r'منادي' + B + r'|' + A + r'نداء (?:مضاف|مفرد|ثان|مرخم)|(?:نصب|منصوب[هة]?|انتصب) (?:علي|ب)(?:انه )?(?:ال)?نداء|مضموم(?:ه)? (?:علي|ب)النداء'),
    ('mustathna',  A + r'مستثني' + B + r'(?! منه)|(?:نصب|منصوب[هة]?|انتصب) علي (?:ال)?استثناء|' + A + r'استثناء (?:منقطع|متصل|ليس من الاول|من غير الجنس)'),
    ('majrur',     r'(?:جر|خفض|مجرور[هة]?|مخفوض[هة]?) ب(?!الاضافه|اضافه)(?:«|"|\()?[ء-ي]'),
]
CLAIMS = [(k, re.compile(p)) for k, p in CLAIMS]
VERB = re.compile(A + r'فعل(?: (?:ماض|مضارع|مستقبل|امر|مستانف))?' + B + r'(?! (?:الشرط|مضمر|محذوف|مقدر))|^(?:ماض|مضارع|امر)' + B)
PART = re.compile(r'^(?:ال)?(?:حرف|اداه|حروف)' + B + r'|^(?:و)?(?:لام|واو|فاء|الف|همزه|باء) (?:ال)?(?:تاكيد|توكيد|قسم|عطف|نسق|استفهام|امر|كي|جحود|تعليل|ابتداء|حال|جر)')
# a hedge, a second analysis, another reading: the statement is NOT a clean label
ALT = re.compile(A + r'(?:يجوز|ويجوز|وجوز|اجاز|جائز|جاز|وقيل|قيل|ويحتمل|يحتمل|محتمل|وجهان|وجهين|قولان|قولين|اوجه|وجوه|ان شئت|شئت جعلت|ويقرا|يقرا|قرئ|وقرئ|قرا|وقرا|قراءه|قراه|من قرا|من رفع|من نصب|من جر|من خفض|من جعل|فمن|ومن جعله|علي قول|علي مذهب|عند (?:سيبويه|الاخفش|الكوفيين|البصريين|الفراء|الكسائي|المبرد|الخليل)|وقال (?:الاخفش|الفراء|الكسائي|المبرد|الزجاج|سيبويه|الكوفيون|ابو)|او (?:علي|بدل|نعت|صفه|حال|خبر|مبتدا|عطف|مفعول|ظرف|بالابتداء|نصب|رفع|جر)|وان (?:شئت|جعلت)|والاخر|والثاني|احدهما|الاول ان|ضعيف|لا يجوز|ليس ب|وليس|غلط|خطا)' + B)
NEG = re.compile(A + r'(?:لا يكون|ليس|غير|لا يجوز ان يكون|ولا|لم يكن|ممتنع|يمتنع)' + B)
CASEW = [('raf', re.compile(A + r'(?:رفع|مرفوع[هة]?|بالرفع|ارتفع|يرتفع|موضع رفع|محل رفع)' + B)), ('nasb', re.compile(A + r'(?:نصب|منصوب[هة]?|بالنصب|انتصب|ينتصب|موضع نصب|محل نصب)' + B)),
         ('jarr', re.compile(A + r'(?:جر|خفض|مجرور[هة]?|مخفوض[هة]?|بالجر|بالخفض|انجر|موضع جر|موضع خفض|محل جر)' + B)), ('jazm', re.compile(A + r'(?:جزم|مجزوم[هة]?|بالجزم|انجزم|موضع جزم)' + B))]

def head_clause(text, maxw=9):
    """the head of a statement: up to the first full stop / semicolon / colon-less break, at most `maxw` words"""
    t = re.sub(r'\s+', ' ', text).strip(' :،.-–')
    t = re.split(r'[.؛!؟]|\n', t)[0]
    t = re.split(r'[،,]?\s+و?(?:ال)?(?:هاء|كاف|ياء|واو|الف|نون|تاء|ميم|لام|فاء|باء|همزه|همزة|ألف)(?:ان)?\s', t)[0] if not re.match(r'^\s*و?(?:ال)?(?:هاء|كاف|ياء|واو|الف|ألف|نون|تاء|ميم|لام|فاء|باء|همزه|همزة)\s', t) else ''
    return ' '.join(t.split()[:maxw])

def read_claim(text, whole=None, maxw=9, start_only=True):
    """a classical statement → {'cls', 'role'?, 'case'?, 'alt'?: True, 'at': offset} or None.
    `text` = what follows the word; `whole` = the statement up to the next word's entry (searched for hedges)."""
    hc = head_clause(text, maxw); b = re.sub(r'\s+', ' ', H(hc)).strip()
    if not b: return None
    b = re.sub(r'^(?:ف|و)?(?:هو|هي|انه|انها|انما هو)\s+', '', b)
    best = None
    for k, rx in CLAIMS:
        m = rx.search(b)
        if m and (best is None or m.start() < best[1]): best = (k, m.start(), m.end())
    out = None
    first2 = ' '.join(b.split()[:2])
    if VERB.search(first2) and not re.search(A + r'اسم' + B, first2): best = None; out = {'cls': 'verb', 'at': 0}      # «فعل مضارع وهو خبر إن»: the word is a verb first
    elif PART.search(b) and not (best and best[1] == 0):
        if best and re.search(A + r'(?:وهو|وهي|موضعه|موضعها)' + B, b[:best[1]]): pass      # «حرف شرط وهو رفع بالابتداء»: the office is stated
        elif best: return None                                                             # a ḥarf and an office in one breath: not read
        else: out = {'cls': 'particle', 'at': 0}
    if out is not None: pass
    elif best and (not start_only or len(b[:best[1]].split()) <= 3 or re.search(A + r'(?:وهو|وهي)\s*$', b[:best[1]])):
        pre = b[:best[1]]
        if NEG.search(pre): return None
        out = {'cls': 'noun', 'role': best[0], 'at': best[1]}
        # a second, different office in the same head clause → two analyses («خبر أو بدل»); «مفعول … والفاعل …» of another word is not read here
        for k, rx in CLAIMS:
            if k != best[0]:
                m = rx.search(b, best[2])
                if m and re.search(A + r'او' + B, b[best[2]:m.start()]): out['alt'] = True
    elif VERB.search(' '.join(b.split()[:3])) and not re.search(A + r'اسم' + B, ' '.join(b.split()[:2])): out = {'cls': 'verb', 'at': 0}
    elif PART.search(b): out = {'cls': 'particle', 'at': 0}
    if out is None: return None
    for c, rx in CASEW:
        m = rx.search(b)
        if m and len(b[:m.start()].split()) <= 4: out['case'] = c; break
    if out['cls'] == 'noun' and 'case' not in out and CASE_OF.get(out['role']) and False: out['case'] = CASE_OF[out['role']]
    if ALT.search(H(whole if whole is not None else hc)): out['alt'] = True
    out['phrase'] = hc
    return out

# ── gates from the base text itself (never from another book's labels) ──────────────────────────────────────────────────────────
PREPS = {'في', 'من', 'الي', 'علي', 'عن', 'الباء', 'باء', 'بالباء', 'اللام', 'لام', 'باللام', 'الكاف', 'كاف', 'بالكاف', 'حتي', 'رب', 'مذ', 'منذ', 'واو القسم', 'الواو', 'التاء', 'ب', 'ل', 'ك', 'خلا', 'عدا', 'حاشا', 'لام الجر', 'باء الجر', 'لام الملك', 'باء القسم', 'تاء القسم', 'بواو القسم', 'اللام الزائده', 'الباء الزائده', 'من الزائده'}
ZARFW = {'اذا', 'اذ', 'مع', 'عند', 'حين', 'يوم', 'قبل', 'بعد', 'فوق', 'تحت', 'بين', 'لدي', 'لدن', 'حيث', 'لما', 'يومئذ', 'حينئذ', 'اين', 'متي', 'ايان', 'اني', 'دون', 'امام', 'خلف', 'وراء', 'ثم', 'هنا', 'هنالك', 'الان', 'امس', 'غدا', 'ابدا', 'قط'}
PRONSUF = ('ه', 'ها', 'هم', 'هما', 'هن', 'ك', 'كم', 'كما', 'كن', 'ي', 'نا')
PREPHOST = ('ل', 'ب', 'في', 'علي', 'الي', 'عن', 'من', 'مع', 'لدي', 'ك', 'عند', 'بين', 'دون', 'فوق', 'تحت', 'قبل', 'بعد', 'خلف', 'حول', 'نحو', 'مثل', 'غير', 'سوي', 'لدن', 'خلال', 'امام', 'وراء')
def prep_pron(w):
    """«لهم», «به», «فيها», «عليهم», «منه» …: a jarr letter with its pronoun — the app's label for it is «majrur» only"""
    x = letters(w); x = re.sub(r'^[وف]', '', x) if len(x) > 2 else x
    x2 = x.replace('الي', 'الي').replace('علي', 'علي')
    for h in ('ل', 'ب', 'في', 'علي', 'الي', 'عن', 'من', 'ك', 'لدي'):
        for s in PRONSUF:
            if x2 == h + s or (h in ('من', 'عن') and x2 == h + 'ن' + s) or (h == 'ل' and x2 == 'ل' + s): return True
    return False
def nounish(w):
    """the word's own letters and vowels show a noun: tanwīn, the article, or tāʾ marbūṭa"""
    v = re.sub('[ۖ-ۭ]', '', w); b = letters(w)
    if re.search('[ًٌٍ]', v): return True
    if re.match(r'^[وفبلك]?(?:ال|لل)', b) and len(b) > 4: return True
    if re.search('ة[ً-ْ]*$', v): return True
    return False
RAFV, NASBV, JARRV = 'ٌُ', 'ًَ', 'ٍِ'
def shown_case(w):
    """the case a noun's own final vowel shows (None where it cannot be told: no mark, a long vowel, a joined pronoun)"""
    w = re.sub('[ۖ-ۭ]', '', w)
    if re.search('ً[اى]?$', w): return 'nasb'
    m = re.search('([ء-ي])([ً-ْ]*)$', w)
    if not m: return None
    marks = m.group(2).replace('ّ', '')
    if len(marks) != 1: return None
    return 'raf' if marks in RAFV else 'nasb' if marks in NASBV else 'jarr' if marks in JARRV else None
SOFT = {'atf', 'badal', 'tawkid', 'nat', 'khabar', 'khabarInna', 'khabarKana', 'hal'}      # offices a verb, a clause or a jarr phrase may hold too
def gate(claim, w, prev=None):
    """a claim against the WORD it is put on → (claim | None, reason). Drops what the word's own letters and vowels refute:
    another reading's case, a phrase's office on a jarr word, a noun office on what does not show a noun, a verb label on a noun."""
    cl = dict(claim); ph = H(cl.get('phrase', '')); sc = shown_case(w); b = letters(w)
    inplace = bool(re.search('موضع|محل', ph))
    if cl['cls'] == 'particle':
        if b in ZARFW or re.sub('^[وف]', '', b) in ZARFW: return None, 'a ẓarf the book calls a ḥarf'
        if nounish(w): return None, 'particle label on a noun'
        return cl, None
    if cl['cls'] == 'verb':
        if nounish(w): return None, 'verb label on a noun (another reading)'
        if re.search('ماض', ph) and re.search('[ء-ي]ُ$', re.sub('[ۖ-ّۭ]', '', w)): return None, 'a māḍī that ends in ḍamma (another reading)'
        return cl, None
    role = cl['role']
    if role == 'majrur':
        m = re.search(r'(?:جر|خفض|مجرور[هة]?|مخفوض[هة]?) ب(.+)$', ph); x = (m.group(1) if m else '').strip(' «»"()')
        x1 = ' '.join(x.split()[:2]); x0 = x.split()[0] if x else ''
        if x0 in PREPS or x1 in PREPS or 'ب' + x0 in PREPS: pass
        elif prev is not None and x0 and same_word(prev, x0) and letters(prev) not in ('من', 'في', 'عن', 'علي', 'الي'):
            if letters(prev) in ZARFW or True: cl['role'] = role = 'mudafIlayh'      # «جرّ بغير», «جرّ ببعد»: the Kufan wording for the muḍāf ilayh
        elif prev is not None and x0 and same_word(prev, x0): pass
        else: return None, '«جر ب…»: the governor is not read'
    if prep_pron(w) and role != 'majrur': return None, 'a jarr letter with its pronoun: the phrase\'s office'
    if cl.get('case') and sc and sc != cl['case'] and not inplace: return None, 'case-clash (another reading)'
    imp = CASE_OF.get(role)
    if imp and sc and sc != imp and not inplace and not cl.get('case'): return None, 'the office\'s case is not the word\'s (a phrase\'s office, another reading)'
    if imp and sc and sc != imp and inplace: return None, 'in-place office on a word that shows another case (a jarr phrase)'
    if role in SOFT and not nounish(w) and not cl.get('case') and not (sc in ('raf', 'jarr') and re.search('[ٌٍُِ]$', re.sub('[ۖ-ۭ]', '', w)) and False):
        return None, 'a follower / predicate office on a word that does not show a noun (no case stated)'
    return cl, None
