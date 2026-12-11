#!/usr/bin/env python3
"""tools/eval/roles_parse.py <dir of cached pages pN.html> [--debug OUT.jsonl] [--only train,dev] — v369-T: the role-labelled corpus outside the stories.

Source of the role gold: «إعراب القرآن الكريم», a team of teachers, Dār al-Ṣaḥāba li-l-Turāth, Ṭanṭā 1427/2006, 4 vols (Shamela book 86).
The book prints each verse, then every word of it in «{…}» followed by its analysis; a sub-part of a word in «(…)»; an alternative
analysis in «[أو …]». This script reads the cached Shamela pages (downloaded data: run with `python3 -I`) and writes, per split of
content/eval/roles_split.json:
    content/eval/roles_train.jsonl, content/eval/roles_dev.jsonl, content/eval/roles_retired369.jsonl (the tier that was LOCKED until
    2026-12-11 — v371-R: retired to a development set by the owner's decision; it may be read row by row now)
one verse per line:  { id: "86:<sūra>:<āya>", sura, aya, split, page, n, text: "<the verse as the edition vowels it>",
                       words: [ { i, w, cls: noun|verb|particle, role?, alt?: [..], sub?, mood?, voice?, waw?, case? } ] }
— the verse's words and LABELS only: the book's own analysis prose is not written to the repository (with --debug it goes to a scratch
file, for the hand check of the parser on train / dev rows). A word the parser cannot label with confidence carries no `cls` (it is typed
with the verse but not graded): a noisy gold is worse than a small one.

The role classes are the app's own (the reader the story-corpus measure uses — CLAUDE.md «v368-N»): naib, mutlaq, lah, maah, maful, zarf,
ismKana, ismInna, khabarKana, khabarInna, mubtada, khabar, fail, mudafIlayh, nat, atf, badal, hal, tamyiz, tawkid, munada, mustathna, majrur.
(Until 2026-12-11 the third tier was locked and this script printed only counts for it; the fresh locked role set, v371-R, is
built by tools/eval/roles371_build.py from another book and is never displayed.)"""
import sys, re, html, json, os, pathlib, collections
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
D = sys.argv[1]
arg = lambda k: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else None
SPLIT = json.loads((ROOT / 'content/eval/roles_split.json').read_text(encoding='utf-8'))
ONLY = set((arg('--only') or 'train,dev,retired').split(','))
AD = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
MARKS = re.compile('[ً-ْٰـۖ-ۭٓ-ٕ]')
def bare(x): return MARKS.sub('', x)
def H(x): return re.sub('[أإآٱ]', 'ا', bare(x)).replace('ى', 'ي').replace('ة', 'ه')
def H1(x): return re.sub('[أإآٱ]', 'ا', x).replace('ى', 'ي').replace('ة', 'ه')   # the same length as x
def letters(x): return re.sub('[^ء-ي]', '', H(x))

# ── 1. the pages → one stream of tokens: ('v', verse header) | ('s', sūra number) | ('h', {word}) | ('p', (part)) | ('a', [alternative]) | ('t', text)
def page_tokens(raw):
    raw = re.sub(r'<a href="#p\d+" class="btn_tag[^>]*>.*?</a>', '', raw, flags=re.S)
    raw = re.sub(r'<span class="anchor" id="p\d+"></span>|<span id="p\d+" class="anchor"></span>', '', raw)
    raw = raw.split('<hr')[0]                                   # footnotes, if any, are not the analysis
    out = []
    for para in re.findall(r'<p(?: [^>]*)?>(.*?)</p>', raw, re.S):
        plain = html.unescape(re.sub(r'<[^>]+>', '', para)).strip()
        m = re.match(r'^\(([٠-٩]+)\)\s*سورة\s', plain)
        if m and len(plain) < 60: out.append(('s', int(m.group(1).translate(AD)))); continue
        if '<span class="c3">' not in para and (re.match(r'^[٠-٩]+(\s*[-،و]\s*[٠-٩]+)*\s*-\s*\{', plain) or re.match(r'^\{[^{}]*\([٠-٩]+\)\s*\}\s*$', plain)):   # «١٢ - {…(١٢)}» (vol. 1) or «{…(١٢)}» (the later volumes)
            out.append(('v', plain)); continue
        if plain in ('الإعراب', 'الإعراب:'): continue
        if plain.startswith('الإعراب '): para = para.replace('الإعراب', '', 1)
        # c4 = an alternative; it may hold nested spans
        pos = 0
        for m in re.finditer(r'<span class="c4">(.*?)\]</span>|<span class="c3">(.*?)</span>|<span class="c2">(.*?)</span>', para, re.S):
            if m.start() > pos: out.append(('t', html.unescape(re.sub(r'<[^>]+>', '', para[pos:m.start()]))))
            if m.group(1) is not None:
                inner = html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip('[] ')
                if len(inner.split()) <= 2 and not re.match(r'^(أو|او|ويجوز|وقيل)', inner): out.append(('p', inner)); out.append(('t', ': '))      # «[ينذر] مضارع …»: the later volumes name a word's part in brackets
                else: out.append(('a', inner))
            elif m.group(2) is not None: out.append(('h', html.unescape(re.sub(r'<[^>]+>', '', m.group(2)))))
            else: out.append(('p', html.unescape(re.sub(r'<[^>]+>', '', m.group(3)))))
            pos = m.end()
        if pos < len(para): out.append(('t', html.unescape(re.sub(r'<[^>]+>', '', para[pos:]))))
        out.append(('t', ' '))
    merged = []
    for k, x in out:
        if k == 't' and merged and merged[-1][0] == 't': merged[-1] = ('t', merged[-1][1] + x)
        else: merged.append((k, x))
    return merged

# ── 2. the role reader — the app's classes (ported from the story-corpus measure; forms in the accusative of an alternative are read too)
ROLE = [
    ('naib', r'نائب (عن )?(ال)?فاعل'), ('mutlaq', r'مفعول مطلق|نائب عن المفعول المطلق|نائب عن المصدر'), ('lah', r'مفعول (لاجله|له)(?![ا-ي])'), ('maah', r'مفعول معه'),
    ('maful', r'مفعول (به|اول|ثان)|مفعول(?= |$)(?! (مطلق|لاجله|له|معه|فيه))'), ('zarf', r'ظرف|مفعول فيه'),
    ('ismKana', r'اسم «?(?:ما |لا )?(كان|كانت|كانوا|كنتم|كنا|كنت|يكون|تكون|يكن|تكن|نكن|اكن|اكون|نكون|يكونوا|تكونوا|كونوا|كن|ليس|ليست|ليسوا|لستم|لست|لسنا|صار|اصبح|اصبحوا|اصبحتم|يصبح|تصبح|امسي|اضحي|ظل|ظلت|يظل|بات|زال|يزال|تزال|يزالون|زالت|دام|دمت|دمتم|كاد|يكاد|تكاد|كادوا|عسي|ما|لا|لات|ان النافيه)»?(?![ا-ي])|اسم (الفعل )?(الناقص|الناسخ)'),
    ('ismInna', r'اسم «?(ان|لكن|كان|لعل|ليت)»?(?![ا-ي])|اسم «?لا»? النافيه للجنس'),
    ('khabarKana', r'خبر «?(?:ما |لا )?(كان|كانت|كانوا|كنتم|كنا|كنت|يكون|تكون|يكن|تكن|نكن|اكن|اكون|نكون|يكونوا|تكونوا|كونوا|كن|ليس|ليست|ليسوا|لستم|لست|لسنا|صار|اصبح|اصبحوا|اصبحتم|يصبح|تصبح|امسي|اضحي|ظل|ظلت|يظل|بات|زال|يزال|تزال|يزالون|زالت|دام|دمت|دمتم|كاد|يكاد|تكاد|كادوا|عسي|ما|لات)»?(?![ا-ي])|خبر (الفعل )?(الناقص|الناسخ)'),
    ('khabarInna', r'خبر «?(ان|لكن|لعل|ليت|لا)»?(?![ا-ي])'),
    ('mubtada', r'(^|[^ال])مبتدا|^مبتدا'), ('khabar', r'(^|[ ،؛«])خبر(?![ا-ي])'), ('fail', r'(^|[ ،؛«])فاعل(?![ا-ي])'),
    ('mudafIlayh', r'مضاف اليه|مجرور بالاضافه'), ('nat', r'(^|[ ،؛])(نعت|صفه)(?![ا-ي])'), ('atf', r'معطوف|عطف علي|عطف بيان'), ('badal', r'(^|[ ،؛])بدل(?![ا-ي])'),
    ('hal', r'(^|[ ،؛])حال(?![ا-ي])|في موضع الحال'), ('tamyiz', r'تمييز'), ('tawkid', r'(^|[ ،؛])توكيد(?![ا-ي])'), ('munada', r'(^|[ ،؛])منادي'), ('mustathna', r'(^|[ ،؛])مستثني(?! منه)|علي الاستثناء'),
    ('majrur', r'(^|[ ،؛])(اسم )?مجرور|جار ومجرور|في محل جر'),
]
ROLE = [(k, re.compile(p)) for k, p in ROLE]
CASE_OF = dict(naib='raf', mubtada='raf', khabar='raf', fail='raf', ismKana='raf', khabarInna='raf', mutlaq='nasb', lah='nasb', maah='nasb', maful='nasb',
               zarf='nasb', ismInna='nasb', khabarKana='nasb', hal='nasb', tamyiz='nasb', mudafIlayh='jarr', majrur='jarr')
def role_of(text):
    """the FIRST role the statement names (by position), «مجرور» only when nothing else is named"""
    b = re.sub(r'\s+', ' ', H(text)).strip(); best, at, fb = None, 10 ** 9, None
    for k, rx in ROLE:
        m = rx.search(b)
        if not m: continue
        if k == 'majrur': fb = k; continue
        if m.start() < at: at, best = m.start(), k
    return best or fb
def alt_roles(text):
    b = H(text); b = re.sub(r'([ا-ي]{3,})ا(?= |$|،|؛|\])', r'\1', b)       # نعتا → نعت, حالا → حال, مفعولا مطلقا → مفعول مطلق
    out = []
    for k, rx in ROLE:
        if rx.search(b) and k not in out: out.append(k)
    if 'majrur' in out and len(out) > 1 and not re.search(r'(^|[ ،؛])(اسم )?مجرور', b): out.remove('majrur')
    return out

LETTER = {'الواو', 'الفاء', 'اللام', 'الباء', 'الكاف', 'الهمزه', 'السين', 'التاء', 'لام', 'واو', 'فاء', 'همزه', 'باء', 'كاف'}
PREFIX = {'الواو', 'الفاء', 'اللام', 'الباء', 'الكاف', 'الهمزه', 'السين', 'التاء', 'ال', 'لام', 'واو', 'فاء', 'همزه', 'الهمزه للاستفهام', 'اللام المزحلقه', 'لام التوكيد', 'ما', 'لا', 'يا', 'ها', 'ان', 'قد'}
PRON = {'الهاء', 'الياء', 'الكاف', 'نا', 'هم', 'ها', 'هما', 'كم', 'كما', 'هن', 'كن', 'الواو', 'الالف', 'النون', 'التاء', 'تاء', 'ياء', 'واو', 'الميم', 'الياء المحذوفه', 'تم', 'تما', 'تن', 'نون النسوه', 'ياء المخاطبه', 'واو الجماعه', 'الف الاثنين'}
WAW = [('atifa', r'عاطف|حرف عطف|للعطف'), ('istinaf', r'استئناف|ابتدائي'), ('hal', r'حالي|واو الحال|للحال'), ('qasam', r'قسم'), ('maiyya', r'معي'), ('itirad', r'اعتراض'), ('zaida', r'زائد'), ('jawab', r'رابط|واقعه في جواب|جواب'), ('sabab', r'سببي'), ('fasiha', r'فصيح|الفصيحه')]
STOP = re.compile(r'(^|[ .،؛:])(و)?(ال)?(جمله|مصدر المؤول|مصدر الموول)(?![ا-ي])|(^|[ .،])(و)?(جواب الشرط محذوف|المخصوص ب)')
SKIP = re.compile(r'سبق|مثل(?![ا-ي])|تقدم|كما (في|مر)|انظر|السابقه|اعرابه|اعرابها|نظيره')
def cls_of(b):
    """verb / particle / noun from the head of the statement (bare, hamza-folded)"""
    head = ' '.join(b.split(' ')[:5])
    if re.search(r'(^| )(فعل)( |$|،|\.)', head) and 'اسم فعل' not in head: return 'verb'
    if re.match(r'^(مضارع|ماض|امر)( |$|،|\.)', head): return 'verb'
    if re.search(r'(^| )(جار ومجرور)', head): return 'jm'
    if re.search(r'(^| )(حرف|اداه|عاطفه|نافيه|ناهيه|زائده|مصدريه|استئنافيه|حاليه|ناصبه|جازمه|شرطيه|للحصر|للاضراب|صله|لتوكيد|لتاكيد|منقطعه|اضراب|استدراك|تحضيض|تنبيه|ردع|تفصيل|نفي|نهي|نداء|مزحلقه|المزحلقه|للابتداء|للقسم|موطئه|مهمله|واقعه|رابطه|تعليليه|تفسيريه|استفتاحيه|مخففه|كافه|للتوكيد|للاستفهام|استفهاميه|الفجائيه|فجائيه|لام |للتعليل|للجحود|تحقيق|حرف)( |$|،|\.|:)', head) and not re.search(r'(^| )(اسم|ضمير|ظرف|مبتدا|خبر|فاعل|مفعول)( |$|،|\.)', head): return 'particle'
    return 'noun'

def analyse(head, toks):
    """one entry: the head {words} and the tokens up to the next head → a list of per-word labels (or None)"""
    hw = head.split()
    # cut at the first clause / maṣdar statement; collect alternatives that stand before the cut
    parts, alts, cut, inalt = [], [], False, None
    for k, x in toks:
        if cut: break
        if inalt is not None:                                   # inside a «[أو …]» the edition did not mark as a span
            if k == 't' and ']' in x: alts.append(inalt + x[:x.index(']')]); inalt = None; x = x[x.index(']') + 1:]
            else: inalt += ' ' + x; continue
        if k == 't':
            while '[' in x:
                a, b = x.split('[', 1)
                if ']' in b: alts.append(b[:b.index(']')]); x = a + ' ' + b[b.index(']') + 1:]
                else: inalt = b; x = a; break
            m = STOP.search(H1(x))
            if m: x = x[:m.start()]; cut = True
            parts.append(('t', x))
        elif k == 'a': alts.append(x)
        else: parts.append((k, x))
    if inalt: alts.append(inalt)
    # sub-entries: «(X):» followed by text
    subs, cur = [], ['', '']   # [name, text]
    for j, (k, x) in enumerate(parts):
        nm = H(x.strip('() ')).strip(); nl = letters(x); hl0 = letters(head)
        colon = j + 1 < len(parts) and parts[j + 1][0] == 't' and re.match(r'^\s*:', parts[j + 1][1])
        loose = k == 'p' and not colon and ((nm in LETTER or nm in PRON) and re.search(r'(^|[ .،:]|^و|[ .،:]و)\s*$', H(cur[1])) or (nl and len(nl) > 1 and (nl == hl0 or nl == hl0[1:] or nl == hl0[2:])))      # the later volumes: «(الفاء) رابطة … و (اصبر) فعل أمر»
        if k == 'p' and (colon or loose):
            subs.append(cur); cur = [x.strip('() '), '']
        elif k == 't': cur[1] += x
        else: cur[1] += ' «' + x.strip('(){} ') + '» '
    subs.append(cur)
    lead = subs[0][1].strip(' :،.'); named = subs[1:]
    res = {'waw': None}
    for name, text in named:
        nb = H(name)
        if nb in ('الواو', 'الفاء') and letters(head).startswith(nb[2]) and res['waw'] is None:
            tb = H(text)
            for wk, rx in WAW:
                if re.search(rx, tb): res['waw'] = nb[2] + ':' + wk; break
    main = None
    if len(lead) > 3: main = lead
    if main is None or (H(main).strip(' :،.') in ('', 'و')):
        main = None; hl = letters(head); best = 0
        for name, text in named:                                  # the part that is the word itself: the longest named part standing in the word, no prefix letter, no suffix pronoun
            nm = H(name).strip(); nb = letters(name)
            if nm in LETTER or not nb or nb not in hl: continue
            if nm in PRON and not hl.startswith(nb): continue
            if len(nb) > best: best, main = len(nb), text
        if main is None:
            pre = [(n, t) for n, t in named if H(n).strip() in LETTER]; suf = [(n, t) for n, t in named if H(n).strip() in PRON and H(n).strip() not in LETTER]
            if pre and suf and re.search(r'جر', H(pre[-1][1])): main = 'جار ومجرور'; res['fused'] = True      # {لَهُمْ}: «(اللام): حرف جر، و (هم): …»
    if main is None: return None
    main = re.sub(r'^\s*:', '', main).strip()
    # the word's own statement ends where a pronoun's begins: «، و «الهاء» …» is already split off (named subs); cut a trailing «و» too
    b = re.sub(r'\s+', ' ', H(main)).strip(' .،:')
    if not b or (SKIP.search(b) and len(b) < 60 and not role_of(b)): return None
    if SKIP.search(' '.join(b.split(' ')[:4])): return None
    c = cls_of(b); out = dict(res); out['src'] = main; out['alts_src'] = alts
    if len(hw) == 1:
        if c == 'verb':
            out['cls'] = 'verb'; out['sub'] = 'madi' if re.search(r'ماض', b[:30]) else 'mudari' if re.search(r'مضارع', b[:30]) else 'amr' if re.search(r'امر', b[:30]) else None
            if out['sub'] == 'mudari': out['mood'] = 'jazm' if re.search(r'مجزوم|في محل جزم', b) else 'nasb' if re.search(r'منصوب', b) else 'raf' if re.search(r'مرفوع', b) else None
            if re.search(r'مبني للمجهول|للمفعول|لما لم يسم', b): out['voice'] = 'majhul'
            if re.search(r'ناقص|ناسخ', b): out['naqis'] = True
        elif c == 'particle': out['cls'] = 'particle'
        else:
            out['cls'] = 'noun'; out['role'] = 'majrur' if c == 'jm' else role_of(b)
            if c == 'jm': out['jm'] = True
            a = []
            m2 = re.search(r'[،, ]او (.{3,60})', b)                # «بدل من أيّ، أو عطف بيان» inside the statement itself
            for x in ([m2.group(1)] if m2 else []) + alts:
                for r in alt_roles(x):
                    if r != out['role'] and r not in a: a.append(r)
            if re.search(r'مجرور لفظا', b) and out['role'] != 'majrur' and 'majrur' not in a: a.append('majrur')      # «مجرور لفظا مرفوع محلا مبتدأ» (مِنْ الزائدة): the book itself calls the word majrūr in its letters
            if a: out['alt'] = a
            cs = 'jarr' if re.search(r'مجرور|في محل جر', b) else 'nasb' if re.search(r'منصوب|في محل نصب', b) else 'raf' if re.search(r'مرفوع|في محل رفع', b) else 'jazm' if re.search(r'في محل جزم', b) else CASE_OF.get(out['role'])
            if cs: out['case'] = cs
            if re.search(r'مبني|في محل', b): out['mabni'] = True
            if not out['role']: return None                       # a noun whose office the statement does not name is not gold (often a statement the parser cut short)
        return [out]
    # a group: only «جار ومجرور» of two words is labelled (particle + majrūr)
    if len(hw) == 2 and c == 'jm':
        a = {'cls': 'particle', 'src': main, 'alts_src': [], 'waw': None}; n = {'cls': 'noun', 'role': 'majrur', 'case': 'jarr', 'jm': True, 'src': main, 'alts_src': alts, 'waw': None}
        return [a, n]
    return [None] * len(hw)

# ── 3. the book in order
pages = sorted(int(m.group(1)) for f in os.listdir(D) for m in [re.match(r'p(\d+)\.html$', f)] if m)
sura_of_page = {}
for n, s in SPLIT['suras'].items():
    for p in range(s['from'], s['to'] + 1): sura_of_page.setdefault(p, int(n))
stream = []; missing = []
for p in range(SPLIT['suras']['1']['from'], max(pages) + 1 if pages else 0):
    f = os.path.join(D, 'p%d.html' % p)
    if not os.path.exists(f): missing.append(p); stream.append(('gap', p)); continue
    s = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'<div class="nass[^"]*" data-page-id="(\d+)" data-page-num="(\d+)">(.*?)</div>\s*<div id="appended_pages">', s, re.S)
    if not m: missing.append(p); stream.append(('gap', p)); continue
    stream.append(('page', p)); stream += page_tokens(m.group(3))

verses = []; sura = None; page = None; cur = None; gap = False
def close():
    global cur
    if cur and not cur.get('gap'): verses.append(cur)
    cur = None
for k, x in stream:
    if k == 'page': page = x; continue
    if k == 'gap': gap = True; (cur or {}).update(gap=True); close(); continue
    if k == 's': close(); sura = x; gap = False; continue
    if k == 'v':
        close()
        if sura is None or gap and False: continue
        body = x[x.index('{') + 1:]; body = body[:body.rindex('}')] if '}' in body else body
        nums = [int(n.translate(AD)) for n in re.findall(r'\(([٠-٩]+)\)', body)]
        text = re.sub(r'\s+', ' ', re.sub(r'\([٠-٩]+\)', ' ', body)).strip()
        cur = {'sura': sura, 'aya': nums[0] if nums else None, 'ayas': nums, 'page': page, 'text': text, 'toks': []}
        gap = False; continue
    if cur is not None: cur['toks'].append((k, x))

# ── 4. entries aligned to the verse's words
stats = collections.Counter(); out = {'train': [], 'dev': [], 'retired': []}; dbg = []
for v in verses:
    sp = SPLIT['suras'].get(str(v['sura']), {}).get('split')
    if sp not in ONLY or v['aya'] is None or len(v['ayas']) != 1: stats['verse-skipped'] += 1; continue
    if '--dump' in sys.argv and '%d:%d' % (v['sura'], v['aya']) == arg('--dump'): print(v['text']); print(v['toks'])
    W = v['text'].split(); LW = [letters(w) for w in W]; lab = [None] * len(W); ptr = 0
    T = v['toks']; heads = []; weak = set()
    for j, (k, x) in enumerate(T):
        if k != 'h': continue
        inner = x.strip('{} ')
        if '...' in inner or '…' in inner: continue
        prev = H(T[j - 1][1]).strip() if j and T[j - 1][0] == 't' else ''
        nxt = T[j + 1][1] if j + 1 < len(T) and T[j + 1][0] == 't' else ''
        first = not any(kk == 'h' for kk, _ in T[:j])
        if re.search(r'(جمله|تقديره|اي|مثل|من|ب\u200d|ل\u200d)\s*:?\s*$', prev): continue      # a clause named, a word referred to
        part = (not nxt.strip()) and j + 2 < len(T) and T[j + 1][0] == 't' and T[j + 2][0] == 'p'      # «{وَيُنْذِرَ} (الواو): عاطفة»
        strong = bool(re.match(r'^\s*:', nxt)) or (first and not prev) or part
        if not strong and (re.search(r'(علي|في|الي|عن|ل|ب|هو|هي|بين|الفعل|فاعل|مفعول|خبر|اسم|ل‍|ب‍)\s*:?\s*$', prev) or not nxt.strip()): continue      # a word referred to
        weak.add(j)
        if strong: weak.discard(j)
        heads.append(j)
    for hi, j in enumerate(heads):
        inner = T[j][1].strip('{} '); hw = [letters(w) for w in inner.split()]
        if not hw or not all(hw): continue
        # the next place (from the pointer on, at most 8 words ahead) where the head's words stand
        at = -1
        for s in range(ptr, min(len(W), ptr + 9)):
            if LW[s:s + len(hw)] == hw: at = s; break
        if j in weak and at != ptr: continue                          # an entry without its colon (the later volumes) is taken only at the very next word
        if at < 0:
            if len(hw) == 1:   # the edition writes a hamzat al-waṣl word differently inside the verse and at the head: {اجْعَلْ} / اِجْعَلْ — letters equal; else a prefix was dropped: {إِسْماعِيلُ} for وَإِسْماعِيلُ
                for s in range(max(0, ptr - 1), min(len(W), ptr + 4)):
                    if LW[s].endswith(hw[0]) and len(LW[s]) - len(hw[0]) <= 2 and lab[s] is None: at = -2 - s; break
            if at == -1:
                stats['head-unaligned'] += 1
                if '--trace' in sys.argv and stats['head-unaligned'] % 23 == 0: print('UNALIGNED', v['sura'], v['aya'], inner, '| ptr', ptr, W[ptr:ptr + 5], '| prev:', (T[j - 1][1][-40:] if j else ''))
                continue
        end = heads[hi + 1] if hi + 1 < len(heads) else len(T)
        if at <= -2:
            s = -2 - at; r = analyse(inner, T[j + 1:end])
            if r and r[0] and lab[s] is None: lab[s] = r[0]; ptr = s + 1
            continue
        r = analyse(inner, T[j + 1:end])
        for q in range(len(hw)):
            if r and q < len(r) and r[q] and lab[at + q] is None: lab[at + q] = r[q]
        ptr = at + len(hw)
    words = []
    for i, w in enumerate(W):
        o = {'i': i, 'w': w}; L = lab[i]
        if L:
            for f in ('cls', 'role', 'alt', 'sub', 'mood', 'voice', 'waw', 'case', 'jm', 'mabni', 'fused', 'naqis'):
                if L.get(f) is not None: o[f] = L[f]
            stats['labelled'] += 1; stats['cls:' + str(L.get('cls'))] += 1
            if L.get('cls') == 'noun': stats['noun-role' if L.get('role') else 'noun-norole'] += 1
            if arg('--debug'): dbg.append({'id': '86:%d:%d' % (v['sura'], v['aya']), 'i': i, 'w': w, 'split': sp, 'cls': L.get('cls'), 'role': L.get('role'), 'alt': L.get('alt'), 'sub': L.get('sub'), 'mood': L.get('mood'), 'waw': L.get('waw'), 'src': L.get('src'), 'alts_src': L.get('alts_src'), 'text': v['text']})
        else:
            stats['unlabelled'] += 1
            if '--trace' in sys.argv and stats['unlabelled'] % 47 == 0: print('UNLABELLED', v['sura'], v['aya'], i, w, '| around:', ' '.join(W[max(0, i - 2):i + 3]))
        words.append(o)
    out[sp].append({'id': '86:%d:%d' % (v['sura'], v['aya']), 'sura': v['sura'], 'aya': v['aya'], 'split': sp, 'page': v['page'], 'n': len(W), 'text': v['text'], 'words': words})
    stats['verses:' + sp] += 1; stats['words:' + sp] += len(W)
NAMES = {'train': 'roles_train.jsonl', 'dev': 'roles_dev.jsonl', 'retired': 'roles_retired369.jsonl'}
if '--write' in sys.argv:
    for k, rows in out.items():
        if k in ONLY: (ROOT / 'content/eval' / NAMES[k]).write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows), encoding='utf-8')
if arg('--debug'): open(arg('--debug'), 'w', encoding='utf-8').write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in dbg))
print('pages read', len(pages), 'missing', len(missing), missing[:8])
print(json.dumps(dict(sorted(stats.items())), ensure_ascii=False))
