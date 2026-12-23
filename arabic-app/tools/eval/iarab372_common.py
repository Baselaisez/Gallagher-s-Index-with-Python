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
import re, html, json, pathlib, collections, unicodedata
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
    square brackets, 'n' a bracketed number (a ḥadīth's number in some books, a footnote call in others). Footnotes (under the rule) are cut."""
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
            elif k == 'c2' and re.match(r'^\s*\(\s*[٠-٩]+\s*\)\s*$', x): out.append(('n', x))      # a number in brackets: a ḥadīth's number or a footnote call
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
    return bool(a1) and (a1 == b1 or (len(a1) > 1 and skel(a) == skel(b) and len(skel(a)) >= 3))

# ── the statement reader ────────────────────────────────────────────────────────────────────────────────────────────────────────
KANA = r'(?:كان|كانت|كانوا|كنتم|كنا|كنت|يكون|تكون|يكن|تكن|نكن|اكن|اكون|نكون|يكونوا|تكونوا|كونوا|كن|ليس|ليست|ليسوا|لستم|لست|لسنا|صار|اصبح|اصبحوا|اصبحتم|يصبح|تصبح|امسي|اضحي|ظل|ظلت|يظل|بات|زال|يزال|تزال|يزالون|زالت|دام|دمت|دمتم|كاد|يكاد|تكاد|كادوا|عسي|ما زال|لا يزال|ما دام)'
INNA = r'(?:ان|لكن|كان|لعل|ليت)'
B = r'(?![ء-ي])'       # a word's end
A = r'(?<![ء-ي])'      # a word's beginning
NSB = r'(?:نصب|منصوب[هة]?|انتصب|انتصابه|انتصابها|بالنصب|النصب|ينتصب|تنصب|نصبه|نصبها)'
CS = r'(?:رفع|نصب|جر|خفض|مرفوع[هة]?|منصوب[هة]?|مجرور[هة]?|مخفوض[هة]?|في موضع رفع|في موضع نصب|في موضع جر|في موضع خفض|في محل رفع|في محل نصب|في محل جر|موضعه رفع|موضعه نصب|موضعه جر|موضعها رفع|موضعها نصب|موضعها جر)'
# (role, pattern) — read on H(text) (marks off, hamza seats folded, ى → ي, ة → ه); the EARLIEST match wins
CLAIMS = [
    ('naib',       A + r'(?:اسم|مفعول) ما لم يسم فاعله|' + A + r'نائب (?:عن )?(?:ال)?فاعل|' + A + r'(?:قام|يقوم|قائم|اقيم) مقام الفاعل|' + A + r'لما لم يسم فاعله|' + A + r'مفعول لم يسم فاعله'),
    ('mutlaq',     A + r'مفعول مطلق|' + NSB + r' علي (?:انه )?(?:ال)?مصدر' + B + r'|' + A + r'مصدر مؤكد|' + A + r'نائب عن المصدر'),
    ('lah',        A + r'مفعول (?:له|لاجله|من اجله)' + B + r'|' + NSB + r' علي (?:انه )?(?:ال)?مفعول (?:له|لاجله|من اجله)'),
    ('maah',       A + r'مفعول معه' + B),
    ('zarf',       A + r'مفعول فيه|' + NSB + r' علي (?:ال)?ظرف(?:يه)?' + B + r'|' + A + r'ظرف (?:زمان|مكان|ل|لما|ملغي|متعلق)|^ظرف' + B),
    ('maful',      A + r'مفعول (?:به|اول|ثان|ثاني|ثالث)' + B + r'|' + r'(?<!اسم )(?<!اسم ال)' + A + r'(?:ال)?مفعول(?:ه)?' + B + r'(?! (?:من' + B + r'|بمعني|في المعني|مطلق|له|لاجله|من اجله|معه|فيه|ما لم|لم يسم))'),
    ('ismKana',    A + r'اسم «?' + KANA + r'»?' + B + r'|' + A + r'اسم ما (?:الحجازيه|النافيه)|(?:رفع|مرفوع[هة]?) ب«?' + KANA + r'»?' + B),
    ('khabarKana', A + r'خبر «?' + KANA + r'»?' + B + r'|' + A + r'خبر ما (?:الحجازيه|النافيه)'),
    ('ismInna',    A + r'اسم «?' + INNA + r'»?' + B + r'|(?:نصب|منصوب[هة]?) ب«?' + INNA + r'»?' + B + r'|' + A + r'اسم لا (?:النافيه للجنس|التبرئه)|(?:نصب|منصوب[هة]?) ب(?:لا )?التبرئه'),
    ('khabarInna', A + r'خبر «?' + INNA + r'»?' + B),
    ('mubtada',    A + r'مبتدا' + B + r'|(?:رفع|مرفوع[هة]?|ارتفع|يرتفع) (?:ب|علي )الابتداء|' + A + r'ابتداء' + B + r'(?! الغايه| غايه)'),
    ('khabar',     A + r'خبر(?: ال)?(?:ابتداء|مبتدا)|' + A + r'(?:ال)?خبر(?:ه|ها)?' + B + r'(?! (?:«?' + KANA + r'|«?' + INNA + r'|ما' + B + r'|لا' + B + r'))'),
    ('fail',       r'(?<!اسم )(?<!اسم ال)(?<!نائب )(?<!نائب ال)(?<!علي )(?<!وزن )' + A + r'فاعل(?:ه)?' + B + r'(?! في المعني)' + r'|(?:رفع|مرفوع[هة]?|ارتفع) بفعله(?:م|ا|ما)?' + B),
    ('mudafIlayh', A + r'مضاف اليه|(?:جر|خفض|مجرور[هة]?|مخفوض[هة]?) ب(?:ال)?اضافه'),
    ('nat',        A + r'(?:نعت|صفه)' + B + r'(?! مشبهه| غالبه| مدح| ذم| الله| من صفات)|' + A + r'(?:ال)?نعت' + B + r'|' + A + r'وصف ل'),
    ('atf',        A + r'(?:معطوف[هة]?|عطف|نسق|منسوق) علي|' + A + r'عطف بيان|' + A + r'(?:جر|رفع|نصب|خفض) (?:ب|علي )?(?:ال)?نسق|^(?:معطوف|عطف|نسق)' + B + r'(?= (?:عليه|عليها|عليهما|عليهم)|$)'),
    ('badal',      A + r'بدل(?:ا)?' + B + r'(?! عن| من (?:ال)?(?:واو|ياء|همزه|الف|تاء|نون|ميم|هاء|لام|حرف|ها' + B + r'))|' + A + r'البدل' + B + r'|' + A + r'(?:نصب|رفع|جر|خفض) علي البدل'),
    ('hal',        A + r'حال(?:ا)?' + B + r'|' + NSB + r' علي (?:ال)?حال|في موضع (?:ال)?حال|' + A + r'الحال' + B),
    ('tamyiz',     A + r'تمييز(?:ا)?' + B + r'|' + NSB + r' علي (?:ال)?(?:تمييز|تفسير)' + B + r'|' + A + r'التمييز' + B),
    ('tawkid',     A + r'(?:توكيد|تاكيد) ل|' + A + r'(?:نصب|رفع|جر) علي (?:ال)?(?:توكيد|تاكيد)'),
    ('munada',     A + r'منادي' + B + r'|' + A + r'نداء (?:مضاف|مفرد|ثان|مرخم)|' + NSB + r' (?:علي|ب)(?:انه )?(?:ال)?نداء|مضموم(?:ه)? (?:علي|ب)النداء'),
    ('mustathna',  A + r'مستثني' + B + r'(?! منه)|' + NSB + r' علي (?:ال)?استثناء|' + A + r'استثناء (?:منقطع|متصل|ليس من الاول|من غير الجنس)'),
    ('majrur',     r'(?:جر|خفض|مجرور[هة]?|مخفوض[هة]?) ب(?!الاضافه|اضافه)(?:«|"|\()?[ء-ي]'),
]
CLAIMS = [(k, re.compile(p)) for k, p in CLAIMS]
VERB = re.compile(A + r'فعل(?: (?:ماض|مضارع|مستقبل|امر|مستانف))?' + B + r'(?! (?:الشرط|مضمر|محذوف|مقدر|من' + B + r'|بمعني))')
PART = re.compile(r'^(?:حرف|اداه)' + B + r'|^(?:نافيه|ناهيه|عاطفه|مصدريه|جازمه|ناصبه|زائده|كافه|تفسيريه)' + B + r'(?! (?:او|و))' + r'|^(?:و)?(?:لام|واو|فاء|الف|همزه|باء) (?:ال)?(?:تاكيد|توكيد|قسم|عطف|نسق|استفهام|امر|كي|جحود|تعليل|ابتداء|حال|جر)')
# a hedge, a second analysis, another reading: the statement is NOT a clean label
ALT = re.compile(A + r'(?:علي هذا|علي الاول|علي الثاني|علي الوجه|علي القول|وفي موضع|وفي محل|ان جعلت|اذا جعلت|كما يقول|كما قال|علي راي|في قول|عند من|علي لغه|في لغه|يجوز|ويجوز|وجوز|اجاز|جائز|جاز|وقيل|قيل|ويحتمل|يحتمل|محتمل|وجهان|وجهين|قولان|قولين|اوجه|وجوه|ان شئت|شئت جعلت|ويقرا|يقرا|قرئ|وقرئ|قرا|وقرا|قراءه|قراه|من قرا|من رفع|من نصب|من جر|من خفض|من جعل|فمن|ومن جعله|علي قول|علي مذهب|عند (?:سيبويه|الاخفش|الكوفيين|البصريين|الفراء|الكسائي|المبرد|الخليل)|وقال (?:الاخفش|الفراء|الكسائي|المبرد|الزجاج|سيبويه|الكوفيون|ابو)|او (?:علي|بدل|نعت|صفه|حال|خبر|مبتدا|عطف|مفعول|ظرف|بالابتداء|نصب|رفع|جر)|وان (?:شئت|جعلت)|والاخر|والثاني|احدهما|الاول ان|ضعيف|لا يجوز|ليس ب|وليس|غلط|خطا)' + B)
NEG = re.compile(A + r'(?:لا يكون|ليس|غير|لا يجوز ان يكون|ولا|لم يكن|ممتنع|يمتنع)' + B)
CASEW = [('raf', re.compile(A + r'(?:رفع|مرفوع[هة]?|بالرفع|ارتفع|يرتفع|موضع رفع|محل رفع)' + B)), ('nasb', re.compile(A + r'(?:نصب|منصوب[هة]?|بالنصب|انتصب|ينتصب|موضع نصب|محل نصب)' + B)),
         ('jarr', re.compile(A + r'(?:جر|خفض|مجرور[هة]?|مخفوض[هة]?|بالجر|بالخفض|انجر|موضع جر|موضع خفض|محل جر)' + B)), ('jazm', re.compile(A + r'(?:جزم|مجزوم[هة]?|بالجزم|انجزم|موضع جزم)' + B))]

def head_clause(text, maxw=9):
    """the head of a statement: up to the first full stop / semicolon / colon-less break, at most `maxw` words"""
    t = re.sub(r'\s+', ' ', text).strip(' :،.-–')
    t = re.split(r'[.؛!؟]|\n', t)[0]
    t = re.split(r'[،,]?\s+و?(?:ال)?(?:هاء|كاف|ياء|واو|الف|نون|تاء|ميم|لام|فاء|باء|همزه|همزة|ألف)(?:ان)?\s', t)[0] if not re.match(r'^\s*و?(?:ال)?(?:هاء|كاف|ياء|واو|الف|ألف|نون|تاء|ميم|لام|فاء|باء|همزه|همزة)\s', t) else ''
    return ' '.join(t.split()[:maxw])

ANTE_KANA = re.compile(A + r'اسم «?' + KANA + r'|' + A + r'اسمها' + B + r'|(?:رفع|مرفوع[هة]?) ب«?' + KANA)
ANTE_INNA = re.compile(A + r'اسم «?' + INNA + r'»?' + B + r'|(?:نصب|منصوب[هة]?) ب«?' + INNA + r'»?' + B)
ANTE_MUB = re.compile(A + r'مبتدا' + B + r'|بالابتداء|' + A + r'ابتداء' + B)
def read_claim(text, whole=None, maxw=9, start_only=True, before=None):
    """a classical statement → {'cls', 'role'?, 'case'?, 'alt'?: True, 'at': offset} or None.
    `text` = what follows the word; `whole` = the statement up to the next word's entry (searched for hedges)."""
    hc = head_clause(text, maxw); b = re.sub(r'\s+', ' ', H(hc)).strip()
    if not b: return None
    b0 = b; b = re.sub(r'^(?:ف|و)?(?:هو|هي|انه|انها|انما هو)\s+', '', b); lead = b0[:len(b0) - len(b)]
    best = None
    for k, rx in CLAIMS:
        m = rx.search(b)
        if m and (best is None or m.start() < best[1]): best = (k, m.start(), m.end())
    out = None
    first2 = ' '.join(b.split()[:2])
    if re.match(r'(?:هو )?فعل' + B, b) and VERB.search(first2) and not re.search(A + r'اسم' + B, first2): best = None; out = {'cls': 'verb', 'at': 0}      # «فعل مضارع وهو خبر إن»: the word is a verb first
    elif PART.search(b) and not (best and best[1] == 0):
        if best and re.search(A + r'(?:وهو|وهي|موضعه|موضعها)' + B, b[:best[1]]): pass      # «حرف شرط وهو رفع بالابتداء»: the office is stated
        elif best: return None                                                             # a ḥarf and an office in one breath: not read
        else: out = {'cls': 'particle', 'at': 0}
    if out is not None: pass
    elif best and (not start_only or len(b[:best[1]].split()) <= 3 or re.search(A + r'(?:وهو|وهي)\s*$', b[:best[1]])):
        pre = b[:best[1]]
        if NEG.search(pre): return None
        out = {'cls': 'noun', 'role': best[0], 'at': best[1]}
        if re.match(r'\s*(?:«?[ء-ي]+»?\s+)?(?:ال)?(?:ضمير|مضمر|مستتر|محذوف|مقدر)', b[best[2]:]): return None      # «اسم كان ضمير …», «فاعله مضمر»: not this word's office
        if best[0] == 'maful' and re.match(r'\s*(?:ال|لل|بال)?قول' + B, b[best[2]:]): return None      # «مفعول القول»: a clause that is said
        if best[0] == 'mubtada' and re.match(r'\s*وخبر' + B, b[best[2]:]): return None      # «ابتداء وخبر»: said of two words together
        if best[0] == 'khabar' and re.match(r'(?:ال)?خبر(?:ه|ها|هما)?' + B, b[best[1]:]) and not re.match(r'خبر(?: ال)?(?:ابتداء|مبتدا)', b[best[1]:]):
            # «خبره», «خبرها», «الخبر»: whose khabar — the word before decides (اسم كان … / اسم إن … / مبتدأ …); unknown → not read
            bf = H(before or '')[-160:]; hits = [(m.end(), k) for k, rx in (('khabarKana', ANTE_KANA), ('khabarInna', ANTE_INNA), ('khabar', ANTE_MUB)) for m in rx.finditer(bf)]
            if re.match(r'(?:ال)?خبرها' + B, b[best[1]:]): hits = [h for h in hits if h[1] != 'khabar']      # «خبرها»: of kāna / inna — a mubtadaʾ is «خبره»
            if before is not None:
                if not hits: return None
                out['role'] = max(hits)[1]
        # a second, different office in the same head clause → two analyses («خبر أو بدل»); «مفعول … والفاعل …» of another word is not read here
        if re.search(A + r'او' + B, b[best[2]:best[2] + 60]): out['alt'] = True      # «حال أو بيان», «بدل من ذا أو عطف بيان»: two analyses
    elif re.match(r'(?:هو )?فعل' + B, b) and VERB.search(' '.join(b.split()[:3])): out = {'cls': 'verb', 'at': 0}
    elif PART.search(b): out = {'cls': 'particle', 'at': 0}
    if out is None: return None
    for c, rx in CASEW:
        m = rx.search(b)
        if m and len(b[:m.start()].split()) <= 4: out['case'] = c; break
    if out['cls'] == 'noun' and 'case' not in out and CASE_OF.get(out['role']) and False: out['case'] = CASE_OF[out['role']]
    if ALT.search(H(whole if whole is not None else hc)): out['alt'] = True
    # the verbatim phrase: the head clause up to the comma that follows the office
    end = best[2] if (best and out.get('cls') == 'noun') else 0; acc = 0; keep = []
    for seg in re.split(r'(?<=[،,])', hc):
        keep.append(seg); acc += len(re.sub(r'\s+', ' ', H(seg)))
        if acc >= end and end: break
        if not end and len(keep) >= 1: break
    out['phrase'] = re.sub(r'\s+', ' ', ''.join(keep).replace('«', ' ').replace('»', ' ')).strip(' ،,:')
    out['pre'] = lead + (b[:best[1]] if (best and out.get('cls') == 'noun') else '')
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
def prep_prefixed(w):
    """«بِمكة», «لِلناس», «بالحق», «كالجبال»: a word under a joined jarr letter (by its written kasra, or by the article behind the letter)"""
    v = re.sub('[ۖ-ۭ]', '', w); b = letters(w)
    if b in ('لله', 'بالله', 'تالله', 'والله', 'فلله', 'ولله'): return True
    if re.match(r'^[وف]?[َ]?[بل]ِ[ء-ي]', v) and len(b) > 3: return True
    if re.match(r'^[وف]?(?:بال|لل|كال)', b) and len(b) > 4: return True
    return False
def verbish(w):
    """the word's letters and vowels show a VERB (a plural in «ـوا / ـون», a muḍāriʿ by its first letter and its ending): a noun office
    said of it is a clause's office (the maṣdar of «أن …», a ḥāl clause) — no label"""
    v = re.sub('[ۖ-ۭ]', '', w); b = letters(w); b1 = re.sub('^[وفل]', '', b) if len(b) > 3 else b
    if nounish(w) or re.search('[ًٌٍ]', v): return False
    if b1.endswith('وا') and len(b1) >= 4: return True
    if re.match('^[يت]', b1) and len(b1) >= 4 and (b1.endswith('ون') or re.search('[ُْ]$', v)): return True
    return False
def nounish(w):
    """the word's own letters and vowels show a noun: tanwīn, the article, or tāʾ marbūṭa"""
    v = re.sub('[ۖ-ۭ]', '', w); b = letters(w)
    if re.search('[ًٌٍ]', v): return True
    b0 = re.sub('[^ء-ي]', '', bare(v))                             # the article has a plain alif: «ألهتني» is not «الـ…»
    if re.match(r'^[وفبلك]?(?:ال|ٱل|لل)', b0) and len(b0) > 4: return True
    if re.search('ة[ً-ْ]*$', v): return True
    return False
RAFV, NASBV, JARRV = 'ٌُ', 'ًَ', 'ٍِ'
def shown_case(w):
    """the case a noun's own final vowel shows (None where it cannot be told: no mark, a long vowel, a joined pronoun)"""
    w = re.sub('[ۖ-ۭ]', '', w)
    if re.search('ً[اى]?$', w): return 'nasb'
    mp = re.match('^(.*[ء-ي])([ً-ْ]*)(هُ|هِ|هَا|ها|هُمْ|هِمْ|هُمُ|هِمُ|هُمَا|هِمَا|هُما|هِما|هُنَّ|هِنَّ|كَ|كِ|كُمْ|كُمُ|كُمَا|كُما|كُنَّ|نَا|نا)$', w)
    if mp and len(letters(mp.group(1))) >= 2 and not letters(w).endswith(('الله', 'لله', 'اله')):                       # (after the locked ḥadīth set was written, 68acf66) a joined pronoun: the case is the HOST's last vowel
        marks = mp.group(2).replace('ّ', '')                        # («صُدُورُهُمْ» → rafʿ, «كِتابَهُ» → naṣb); a host that ends in a long vowel or a sukūn tells nothing
        return ('raf' if marks == 'ُ' else 'nasb' if marks == 'َ' else 'jarr' if marks == 'ِ' else None) if len(marks) == 1 else None
    m = re.search('([ء-ي])([ً-ْ]*)$', w)
    if not m: return None
    marks = m.group(2).replace('ّ', '')
    if len(marks) != 1: return None
    return 'raf' if marks in RAFV else 'nasb' if marks in NASBV else 'jarr' if marks in JARRV else None
PARTW = {'ما', 'لا', 'ان', 'من', 'لم', 'لن', 'قد', 'هل', 'بل', 'لو', 'لولا', 'لما', 'الا', 'اما', 'او', 'ام', 'ثم', 'حتي', 'كي', 'في', 'علي', 'الي', 'عن', 'يا', 'ايا', 'هلا', 'الا', 'كلا', 'نعم', 'بلي', 'اذن', 'لكن', 'ليت', 'لعل', 'كان', 'انما', 'و', 'ف', 'ب', 'ل', 'ك', 'س', 'سوف', 'ها', 'اي', 'اجل', 'لات', 'مذ', 'منذ', 'رب', 'ال', 'ا', 'ولا', 'فلا', 'وما', 'فما', 'وان', 'فان', 'ومن', 'فمن', 'اذ', 'اذا'}
KANAW = {'كان', 'كانت', 'كانوا', 'كنت', 'كنا', 'كنتم', 'يكون', 'تكون', 'يكن', 'تكن', 'ليس', 'ليست', 'ليسوا', 'لست', 'صار', 'اصبح', 'ظل', 'بات', 'يكونوا', 'يكونا', 'كن'}
BUILT = {'الذي', 'التي', 'الذين', 'اللذان', 'اللتان', 'اللاتي', 'اللائي', 'من', 'ما', 'هذا', 'هذه', 'ذلك', 'تلك', 'هؤلاء', 'اولئك', 'هو', 'هي', 'هم', 'هما', 'هن', 'انت', 'انتم', 'انا', 'نحن', 'ذا', 'هذان', 'هاتان'}
_MIN = re.compile('^(?:[وف][ً-ْ]*)?(?:لَ?)?مِّ?ن[ً-ْ]*$')      # (NFC writes the kasra before the shadda: مِّن after a joined nūn)
def word_refutes(cls, w):
    """(v380) → the reason why the WORD ITSELF, as the text writes and vowels it, cannot be of this class, or None. It asks nothing of the book's
    own spelling of the named word: one print gives «مِنْ» مبتدأ for مَنْ (Tibyān on 3:19), so comparing the two spellings lets it through.
      مِنْ (وَمِنْ، فَمِنَ، لَمِنَ، مِّن) is never a noun — that is مَنْ;   هُوَ (وَهُوَ، فَهُوَ) is never a verb."""
    if cls == 'noun' and _MIN.match(re.sub('[^ء-غف-يٱً-ْ]', '', unicodedata.normalize('NFC', w))): return '«مِنْ» is no noun (the statement is on مَنْ)'
    if cls == 'verb' and re.sub('^[وف](?=هو$)', '', letters(w)) == 'هو': return '«هُوَ» is no verb (the statement is on another word)'
    return None
SOFT = {'atf', 'badal', 'tawkid', 'nat', 'khabar', 'khabarInna', 'khabarKana', 'hal'}      # offices a verb, a clause or a jarr phrase may hold too
def gate(claim, w, prev=None):
    """a claim against the WORD it is put on → (claim | None, reason). Drops what the word's own letters and vowels refute:
    another reading's case, a phrase's office on a jarr word, a noun office on what does not show a noun, a verb label on a noun."""
    no = word_refutes(claim['cls'], w)
    if no: return None, no
    cl = dict(claim); ph = H(cl.get('phrase', '')); sc = shown_case(w); b = letters(w)
    inplace = bool(re.search('موضع|محل', ph))
    b1 = re.sub('^[وف]', '', b) if len(b) > 2 else b
    if cl['cls'] == 'particle':
        if b1 not in PARTW and b not in PARTW and not (cl.get('named') == 'quoted' and len(b1) <= 4 and re.search(A + r'(?:حرف|اداه)' + B, ph)): return None, 'a particle class said of a word that is no known particle'
        if b1 in ('كان', 'كانت') and not re.search(A + r'حرف' + B, ph): return None, 'kāna / kaʾanna: the letters do not tell which'
        if (b1 in BUILT or b in BUILT) and b1 not in ('ما', 'من'): return None, 'a particle label on a built noun'
        cl.pop('case', None)                                       # «حرف جزم», «حرف نصب»: the particle's work, not its case
        if b in ZARFW or re.sub('^[وف]', '', b) in ZARFW: return None, 'a ẓarf the book calls a ḥarf'
        if nounish(w): return None, 'particle label on a noun'
        return cl, None
    if cl['cls'] == 'verb':
        if cl.get('case') and not re.search(A + r'فعل (?:[ء-ي]+ ){0,2}(?:مجزوم|منصوب|مرفوع)', ph): cl.pop('case', None)      # a case word further on belongs to the next word
        if nounish(w): return None, 'verb label on a noun (another reading)'
        if re.search('ماض', ph) and re.search('[ء-ي]ُ$', re.sub('[ۖ-ّۭ]', '', w)): return None, 'a māḍī that ends in ḍamma (another reading)'
        return cl, None
    role = cl['role']
    if verbish(w): return None, 'a noun office on a word that shows a verb (a clause\'s office)'
    if re.match(r'^[وفبل]?ان(?:ه|ها|هم|هما|هن|ك|كم|ي|نا|ني|كما)?$', b): return None, '«أنّ / إنّ» with its pronoun: the office is the clause\'s'
    if role == 'atf' and not nounish(w) and sc != 'jarr': return None, 'a conjoined word that does not show a noun (a verb joined to a verb)'
    if cl.get('pair') and not (nounish(w) or (sc and sc == CASE_OF.get(role))): return None, 'two words named together: the first does not show the office\'s case'
    if (b1 in ZARFW or b in ZARFW) and role != 'zarf': return None, 'a ẓarf given a phrase\'s office'
    if prev is not None and letters(prev) in ('من', 'في', 'عن', 'علي', 'الي', 'حتي', 'ومن', 'وفي', 'وعن', 'وعلي', 'والي', 'فمن', 'ففي') and role != 'majrur' and not inplace: return None, 'an office other than majrūr on the word a jarr letter governs (another wording)'
    if b1 in KANAW and role in ('ismKana', 'khabarKana', 'ismInna', 'khabarInna', 'fail', 'mubtada', 'khabar'): return None, 'an office said beside a nāsikh verb (its hidden pronoun)'
    if inplace and re.match('^[وف]?[بلك]', b) and len(b1) > 3 and role != 'majrur' and b1 not in BUILT: return None, 'an in-place office on a word that may stand under a joined jarr letter'
    # «على أنه فاعل», «على الحال» with no case stated: one side of «يروى بالرفع والنصب» — a label only where the word's own vowel shows that case
    if re.search(A + r'علي (?:ان|انه|انها|ال)', H(cl.get('pre', '') + ' ' + ph)[:60]) and not cl.get('case') and not (sc and CASE_OF.get(role) == sc): cl['alt'] = True
    if role == 'majrur':
        m = re.search(r'(?:جر|خفض|مجرور[هة]?|مخفوض[هة]?) ب(.+)$', ph); x = (m.group(1) if m else '').strip(' «»"()')
        x1 = ' '.join(x.split()[:2]); x0 = x.split()[0] if x else ''
        if x0 in PREPS or x1 in PREPS or 'ب' + x0 in PREPS: pass
        elif prev is not None and x0 and same_word(prev, x0) and letters(prev) not in ('من', 'في', 'عن', 'علي', 'الي'):
            if letters(prev) in ZARFW or True: cl['role'] = role = 'mudafIlayh'      # «جرّ بغير», «جرّ ببعد»: the Kufan wording for the muḍāf ilayh
        elif prev is not None and x0 and same_word(prev, x0): pass
        else: return None, '«جر ب…»: the governor is not read'
    if prep_pron(w) and role != 'majrur': return None, 'a jarr letter with its pronoun: the phrase\'s office'
    if prep_prefixed(w) and role not in ('majrur',): return None, 'a word under a joined jarr letter: the phrase\'s office'
    if cl.get('case') and sc and sc != cl['case'] and not inplace: return None, 'case-clash (another reading)'
    imp = CASE_OF.get(role)
    if imp and sc and sc != imp and not inplace and not cl.get('case'): return None, 'the office\'s case is not the word\'s (a phrase\'s office, another reading)'
    if imp and sc and sc != imp and inplace: return None, 'in-place office on a word that shows another case (a jarr phrase)'
    if inplace and not nounish(w) and re.sub('^[وف]', '', b) not in BUILT and b not in BUILT and not sc: return None, 'an in-place office on a word that is no built noun (a clause, a verb, a particle)'
    if role in SOFT and not nounish(w) and not cl.get('muDaf') and not cl.get('case') and not (sc == 'jarr' and cl.get('named') == 'quoted' and role in ('nat', 'badal', 'atf', 'tawkid')) and not (sc in ('raf', 'jarr') and re.search('[ٌٍُِ]$', re.sub('[ۖ-ۭ]', '', w)) and False):
        return None, 'a follower / predicate office on a word that does not show a noun (no case stated)'
    return cl, None

# ── the generic extractor: the author's running text → claims anchored on the words of the locus it speaks of ───────────────────
FUNC = {'هو', 'هي', 'هم', 'هما', 'هن', 'انت', 'انا', 'نحن', 'هذا', 'هذه', 'ذلك', 'تلك', 'ما', 'من', 'الذي', 'التي', 'الذين', 'في', 'علي', 'الي', 'عن', 'لا', 'ان', 'او', 'ثم', 'بل', 'قد', 'لم', 'لن', 'كل', 'بعض', 'غير',
        'مثل', 'اي', 'كان', 'ليس', 'قال', 'قوله', 'اذا', 'اذ', 'لو', 'حتي', 'هل', 'الا', 'انما', 'له', 'به', 'فيه', 'عليه', 'منه', 'الله', 'ذا', 'كما', 'هنا', 'هاهنا', 'ههنا', 'يكون', 'تكون', 'الاول', 'الثاني', 'الاخر', 'واحد',
        'الخبر', 'المبتدا', 'الفاعل', 'المفعول', 'الحال', 'الجمله', 'الفعل', 'الاسم', 'الحرف', 'الضمير', 'الهاء', 'الكاف', 'الياء', 'الواو', 'الالف', 'اللام', 'الباء', 'التاء', 'النون', 'الميم', 'الفاء', 'الهمزه', 'الظرف', 'المصدر',
        'اسم', 'فعل', 'حرف', 'جمله', 'كلمه', 'لفظ', 'قول', 'معني', 'معناه', 'معناها', 'تقديره', 'نحو', 'مثله', 'وجه', 'الجار', 'المجرور', 'العامل', 'التقدير', 'المعني', 'الكلام', 'اللفظ', 'الموضع', 'الصله', 'الموصول', 'العائد', 'المضاف', 'الصفه', 'النعت', 'البدل', 'الجواب', 'الشرط', 'القول', 'الوجه', 'الرفع', 'النصب', 'الجر', 'هاء'}
LEADOK = {'في', 'موضع', 'موضعه', 'موضعها', 'محل', 'هو', 'هي', 'هنا', 'ههنا', 'هاهنا', 'ايضا', 'بالرفع', 'بالنصب', 'بالجر', 'بالخفض', 'مرفوع', 'منصوب', 'مجرور', 'مرفوعه', 'منصوبه', 'رفع', 'نصب', 'جر', 'خفض', 'علي', 'انه', 'انها',
          'لانه', 'لانها', 'يكون', 'تكون', 'ان', 'وهو', 'وهي', 'فهو', 'فهي', 'ف', 'اسم', 'هذا', 'ايضا'}
QTOK = re.compile(r'«([^«»]*)»|([^\s«»]+)')
def tokens(text):
    """→ [(kind 'q' | 'w', text, start, end)] — a quote «…» is one token"""
    return [('q' if m.group(1) is not None else 'w', m.group(1) if m.group(1) is not None else m.group(2), m.start(), m.end()) for m in QTOK.finditer(text)]
def strip_cl(x):
    """a word without the conjunction it is joined to in the author's prose («وموسى» → موسى)"""
    b = letters(x)
    return b[1:] if len(b) > 3 and b[0] in 'وف' else b
EXACT = [False]      # the ḥadīth parsers set this: outside the muṣḥaf a word is compared by its letters, not by its skeleton
def find_in(base_l, sub, also_prefix=True):
    """the places a named word stands in the locus (letters; without the alif the muṣḥaf drops; without the word's own prefix)"""
    s = letters(sub); hits = [i for i, x in enumerate(base_l) if (x == s if EXACT[0] else same_word(x, s))]
    if not hits and also_prefix and len(s) >= 3:
        hits = [i for i, x in enumerate(base_l) if x.endswith(s) and x[:len(x) - len(s)] in ('و', 'ف', 'ب', 'ل', 'ك', 'ال', 'وال', 'فال', 'بال', 'لل', 'ول', 'فل', 'وب', 'فب', 'ولل', 'كال')]
    return hits
def extract_claims(text, base_l, strict_plain=True):
    """→ [(index in the locus, claim dict, offset in text)]. A claim is taken where the author names a word of the locus — quoted
    «كلمة», or bare «وكلمة» — and states its office in the very next words. The word must stand ONCE in the locus."""
    T = tokens(text); out = []; used = set()
    inq = [(m.start(), m.end()) for m in re.finditer(r'﴿[^﴿﴾]*﴾', text)]      # a quotation of several words: none of its words is «named»
    OPEN = {'و', 'ف', 'ان', 'فان', 'وان', 'قوله', 'وقوله', 'اما', 'واما', 'فاما', 'ترفع', 'تنصب', 'رفع', 'نصب', 'ورفع', 'ونصب', 'يكون', 'تكون', 'جعل', 'تجعل', 'وجعل', 'فيكون', 'في'}
    for j, (k, x, a, b) in enumerate(T):
        if k == 'q':
            ws = x.split()
            if len(ws) == 2:                                        # «صلاةَ أحدكم» مفعول ومضاف إليه: the first word's office, the second its muḍāf ilayh
                rest2 = text[b:b + 120]; m2 = re.match(r'^\s*:?\s*(.{2,40}?)\s+و(?:ال)?مضاف (?:اليه|إليه)', bare(rest2))
                cl2 = read_claim(m2.group(1), whole=m2.group(0), maxw=6) if m2 else None
                if cl2 and cl2['cls'] == 'noun' and cl2['at'] == 0:
                    L2 = [letters(w) for w in ws]; at2 = [i for i in range(len(base_l) - 1) if base_l[i] == L2[0] and base_l[i + 1] == L2[1]]
                    if len(at2) == 1:
                        cl2['named'] = 'quoted'; cl2['phrase'] = '«%s» %s' % (x, re.sub(r'\s+', ' ', rest2[:len(m2.group(0)) + 8]).strip(' :،.')); out.append((at2[0], cl2, a))
                        out.append((at2[0] + 1, {'cls': 'noun', 'role': 'mudafIlayh', 'at': 0, 'pre': '', 'named': 'quoted', 'phrase': cl2['phrase']}, a))
                    continue
                # «مستقبلَ الشام» حالٌ ثانية: an annexation named whole — the office is its first word's (never where two offices are dealt out: «مبتدأ وخبر», «فعل وفاعل»)
                cl3 = read_claim(rest2, whole=re.split(r'[.؛]', rest2)[0][:200], maxw=8, before=text[max(0, a - 200):a]); L2 = [letters(w) for w in ws]
                if cl3 and cl3['cls'] == 'noun' and not cl3['pre'].strip() and len(L2[0]) >= 3 and L2[0] not in FUNC and strip_cl(ws[0]) not in FUNC and L2[0] not in PARTW and cl3.get('role') not in SOFT and (L2[1].startswith('ال') or L2[1] == 'الله' or cl3.get('role') in ('maful', 'mubtada', 'fail', 'naib', 'zarf', 'ismKana', 'ismInna', 'mutlaq', 'lah', 'tamyiz', 'munada')) and not prep_prefixed(ws[0]) \
                        and not re.search(r'^\s*:?\s*\S+(?:\s+\S+)?\s+و(?:ال)?(?:خبر|فاعل|مفعول|مجرور|مبتدا|مضاف)', H(rest2)):
                    at2 = [i for i in range(len(base_l) - 1) if base_l[i] == L2[0] and base_l[i + 1] == L2[1]]
                    if len(at2) == 1 and (at2[0], cl3.get('role')) not in used:
                        used.add((at2[0], cl3.get('role'))); cl3['named'] = 'quoted'; cl3['muDaf'] = True; cl3['pair'] = True; cl3['phrase'] = '«%s» %s' % (x, cl3['phrase']); out.append((at2[0], cl3, a))
                continue
            if len(ws) != 1: continue
            sub = ws[0]
        else:
            if '﴿' in x or '﴾' in x or any(s0 <= a < e0 for s0, e0 in inq): continue
            sub = x.strip('،.؛:()[]"\'')
            sl = strip_cl(sub)
            if len(sl) < 3 or sl in FUNC or letters(sub) in FUNC: continue
            # a bare word is the subject of a statement only where a statement can begin: joined to «و / ف», after a stop, a quotation or an opener
            pk, px = (T[j - 1][0], T[j - 1][1]) if j else ('q', '')
            if not (letters(sub)[:1] in 'وف' and letters(sub) != sl or j == 0 or pk == 'q' or re.search(r'[.،:؛]$', px) or letters(px) in OPEN): continue
        rest = text[b:b + 220]
        # the statement runs to the next sentence end; the head must be at the very start (a few carrier words allowed)
        rb = re.sub(r'\s+', ' ', H(rest)).strip(' :،')
        if not rb: continue
        cl = read_claim(rest, whole=re.split(r'[.؛]', rest)[0][:200], maxw=10, before=text[max(0, a - 200):a])
        if not cl: continue
        if re.search('[،,]', cl['pre']): continue                   # the office belongs to what stands after the comma, not to this word
        pre = [w for w in re.sub('[^ء-ي ]', ' ', cl['pre']).split()]
        if any(w not in LEADOK for w in pre) or len(pre) > 4: continue
        if cl.get('role') == 'tawkid':                             # «توكيد لـ…»: the word it emphasises must itself stand in the locus (not «تأكيد للنفي», «للشمول»)
            m = re.search(r'(?:توكيد|تاكيد) ل(?:ل)?«?\s*([ء-ي]+)', H(cl['phrase']))
            if not (m and (find_in(base_l, m.group(1)) or find_in(base_l, 'ال' + m.group(1)))) and not re.search('علي (?:ال)?(?:توكيد|تاكيد)', H(cl['phrase'])): continue
        if k == 'w' and strict_plain and len(pre) > 1: continue
        if k == 'w' and cl['cls'] == 'verb' and not re.match(r'(?:هو )?فعل (?:ماض|مضارع|امر|مستقبل)', re.sub(r'\s+', ' ', H(rest)).strip(' :،')): continue      # «أحدهم فعل كذا»: the word «فعل» in its plain sense
        hits = find_in(base_l, sub if k == 'q' else (sub if find_in(base_l, sub, False) else strip_cl(sub)))
        if k == 'w' and not hits: hits = find_in(base_l, strip_cl(sub))
        if len(hits) != 1: continue
        if (hits[0], cl.get('role') or cl['cls']) in used: continue
        used.add((hits[0], cl.get('role') or cl['cls']))
        if re.search(A + r'(?:قيل|وقيل|يجوز|ويجوز|ويحتمل|يحتمل|وقرئ|قرئ|ويقرا|يقرا|من قرا|وقال قوم|وقال بعضهم)' + B + r'[^.؛]{0,40}$', H(text[max(0, a - 60):a])): cl['alt'] = True      # «وقيل: هو مفعول …»: a view he reports
        cl['subj'] = sub
        cl['named'] = 'quoted' if k == 'q' else 'bare'; cl['phrase'] = (('«%s» ' % x) if k == 'q' else x + ' ') + cl['phrase']
        out.append((hits[0], cl, a))
    # one word, two different offices in one locus text → the book gives two analyses: both marked alt
    by = collections.defaultdict(set)
    for i, cl, a in out: by[i].add(cl.get('role') or cl['cls'])
    for i, cl, a in out:
        if len(by[i]) > 1: cl['alt'] = True
    return out

def gate_llm(claim, w, prev=None):
    """the gate for a label the LLM read: as `gate`, but «جر ب…» need not name its governor in the phrase (the model read the sentence)"""
    cl = dict(claim); no = word_refutes(cl['cls'], w)
    if no: return None, no
    if cl['cls'] == 'noun' and cl.get('role') == 'majrur':
        if prep_pron(w) or prep_prefixed(w) or (prev is not None and letters(prev) in ('من', 'في', 'عن', 'علي', 'الي', 'حتي', 'رب', 'مذ', 'منذ')) or re.match(r'^[وف]?[بلك]', letters(w)): 
            return cl, None
        return None, 'majrur on a word with no jarr letter before it'
    return gate(cl, w, prev)

# ── walls ───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
def grams5(words, n=5):
    f = [x for x in (letters(w) for w in words) if x]
    return {' '.join(f[i:i + n]) for i in range(len(f) - n + 1)}
def owner_irab(csv_path):
    """the owner's own iʿrāb passages (research/owner-sentences/irab-300-2026-12-21.csv): → (TEST 5-grams, TEST pages {(shamela, page)},
    TRAIN 5-grams, counts). His TEST passages are read BY MACHINE ONLY: nothing of them is printed or written."""
    import csv
    T, P, TR = set(), set(), set(); n = collections.Counter()
    if not csv_path or not pathlib.Path(csv_path).exists(): return T, P, TR, n
    for r in csv.DictReader(open(csv_path, encoding='utf-8-sig')):
        g = grams5((r.get('arabic') or '').split()); m = re.search(r'shamela\.ws/book/(\d+)/(\d+)', r.get('link') or '')
        if (r.get('split') or '').strip() == 'test':
            T |= g; n['test passages'] += 1
            if m: P.add((int(m.group(1)), int(m.group(2))))
        else: TR |= g; n['train passages'] += 1
    return T, P, TR, n
def owner_irab_path():
    for p in (ROOT / 'research/owner-sentences/irab-300-2026-12-21.csv', pathlib.Path('/home/user/Gallagher-s-Index-with-Python/arabic-app/research/owner-sentences/irab-300-2026-12-21.csv')):
        if p.exists(): return str(p)
    return None


# ── a STRONG label: one the base text's own vowels confirm (the test sets grade only these) ─────────────────────────────────────
TABI = re.compile(r'(?:صفه|نعت|وصف|بدل|معطوف[هة]?|عطف|نسق|توكيد|تاكيد)[ء-ي]*\s+(?:بيان\s+)?(?:ل|لل|من|علي)\s*«?\s*([ء-ي]+)')
def strong(label, ws, i):
    """→ True where the word's own written vowel agrees with the office: the case the office demands (an object in naṣb, a doer in
    rafʿ …); for a follower (naʿt, ʿaṭf, badal, tawkīd) the case of the word it follows, named in the statement and found in the text;
    a verb the author calls «فعل ماض / مضارع / أمر»; a particle of the closed list."""
    w = ws[i]; b = letters(w); b1 = re.sub('^[وف]', '', b) if len(b) > 2 else b; ph = H(label.get('phrase', '')); sc = shown_case(w)
    if label['cls'] == 'particle': return b1 in PARTW or b in PARTW
    if label['cls'] == 'verb': return bool(re.search(A + r'فعل (?:ماض|مضارع|امر|مستقبل)', ph)) and not nounish(w)
    role = label.get('role'); imp = CASE_OF.get(role)
    if imp: return sc == imp or (label.get('case') == imp and sc == imp)
    if label.get('case') and sc: return sc == label['case']
    m = TABI.search(ph)
    if m and sc:
        hits = [j for j, x in enumerate(ws) if j != i and (letters(x) == m.group(1) or letters(x).endswith(m.group(1)) and len(letters(x)) - len(m.group(1)) <= 2 or letters(x) == 'ال' + m.group(1))]
        return len(hits) == 1 and shown_case(ws[hits[0]]) == sc
    return False
