#!/usr/bin/env python3
"""tools/eval/roles371_build.py <dir of cached pages pN.html> [--debug OUT.jsonl] [--write-open] [--write-locked] [--exclude HITS.json] [--walls F.jsonl …]
v371-R: the FRESH locked role set (and its open, development-side twin) — al-Būṣīrī's Burda, bayt by bayt, with the role of each word as
an iʿrāb BOOK states it.

Source of the role gold: «البردة شرحا وإعرابا وبلاغة لطلاب المعاهد والجامعات», Muḥammad Yaḥyā Ḥulw (rev. Muḥammad ʿAlī Ḥamīd Allāh),
Dār al-Bayrūtī, Damascus, 3rd ed. 1426 / 2005 (Shamela book 9779). The book prints each bayt, then «[اللغة:]», «[المعنى:]», «[الإعراب:]»,
«[الصورة البيانية:]»; under «الإعراب» every word of the bayt is a head («كلمة:») followed by its analysis, a word's parts as further heads
(«الهمزة: …، من: …»), the clauses last («جملة …:»). This script reads the cached Shamela pages (downloaded data: run with `python3 -I`) and
writes, per tier of content/eval/roles371_split.json (drawn by tools/eval/roles371_split.py BEFORE any page was fetched):
    content/eval/roles371_open.jsonl      the OPEN bayts — a development set; the parser was written and hand-checked on them
    content/eval/locked_roles371.jsonl    the LOCKED bayts — written ONCE, never displayed: this script prints only counts for them
one bayt per line, in the shape tools/eval_roles.js reads (the shape of the v369-T role sets):
    { id: "9779:<bayt>", bayt, split, page, n, text: "<the bayt as the edition prints it — its two halves, no punctuation>",
      words: [ { i, w, cls: noun|verb|particle, role?, alt?: [..], sub?, mood?, voice?, jm?, case?, mabni? } ] }
— the poem's words and the LABELS only: the book's own analysis prose is not written to the repository (with --debug it goes to a scratch
file, OPEN bayts only, for the hand check). A word the parser cannot label with confidence carries no `cls` (typed with the bayt, not
graded): a noisy gold is worse than a small one. A bayt the app already holds (a story, a ledger, a source file, the DEV sets — the
comparison of tools/eval/roles_dedupe.py, on the bayt and on each half) gets `inapp` and is left out of the test; --walls adds scratch
files to that comparison (the fine-tuned model's train / dev rows and its Tashkeela sample: {"words": [...]} or {"text": ...} per line), by
six consecutive words; --exclude names the bayts a phrase search of the Shamela library found in a book of the Tashkeela split (the corpus
itself was not on the machine: the search is a proxy — CLAUDE.md «v371-R» says what it does and does not prove).

The role classes are the app's own (tools/eval/roles_parse.py): naib, mutlaq, lah, maah, maful, zarf, ismKana, ismInna, khabarKana,
khabarInna, mubtada, khabar, fail, mudafIlayh, nat, atf, badal, hal, tamyiz, tawkid, munada, mustathna, majrur.
The edition vowels the poem lightly (the shadda, a few vowels): the test types a bayt BARE and AS PRINTED; a fully vowelled half needs a
vowelled edition (see CLAUDE.md «v371-R»)."""
import sys, re, html, json, os, pathlib, collections
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
D = sys.argv[1]
arg = lambda k: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else None
SPLIT = json.loads((ROOT / 'content/eval/roles371_split.json').read_text(encoding='utf-8'))
BOOK = SPLIT['book']['shamela']
AD = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
MARKS = re.compile('[ً-ْٰـۖ-ۭٓ-ٕ]')
def bare(x): return MARKS.sub('', x)
def H(x): return re.sub('[أإآٱ]', 'ا', bare(x)).replace('ى', 'ي').replace('ة', 'ه')
def letters(x): return re.sub('[^ء-ي]', '', H(x))

# ── 1. the pages → paragraphs of tokens: ('h', head) | ('t', text); a reference «(كلمة)» of the book stays in the text as «كلمة»
def page_paras(raw):
    raw = re.sub(r'<a href="#p\d+" class="btn_tag[^>]*>.*?</a>', '', raw, flags=re.S)
    raw = re.sub(r'<span class="anchor" id="p\d+"></span>|<span id="p\d+" class="anchor"></span>', '', raw)
    raw = raw.split('<hr')[0]
    out = []
    for para in re.findall(r'<p(?: [^>]*)?>(.*?)</p>', raw, re.S):
        toks = []; pos = 0; sec = None
        for m in re.finditer(r'<span class="c4">(.*?)</span>|<span class="c5">(.*?)</span>|<span class="c2">(.*?)</span>', para, re.S):
            if m.start() > pos: toks.append(('t', html.unescape(re.sub(r'<[^>]+>', '', para[pos:m.start()]))))
            if m.group(1) is not None: toks.append(('s', html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip()))
            elif m.group(2) is not None: toks.append(('h', html.unescape(re.sub(r'<[^>]+>', '', m.group(2))).strip()))
            else: toks.append(('t', ' «' + html.unescape(re.sub(r'<[^>]+>', '', m.group(3))).strip('() ') + '» '))
            pos = m.end()
        if pos < len(para): toks.append(('t', html.unescape(re.sub(r'<[^>]+>', '', para[pos:]))))
        merged = []
        for k, x in toks:
            if k == 't' and merged and merged[-1][0] == 't': merged[-1] = ('t', merged[-1][1] + x)
            elif k == 't' and not x.strip() and not merged: continue
            else: merged.append((k, x))
        if merged: out.append(merged)
    return out

# ── 2. the role reader — the app's classes (the table of tools/eval/roles_parse.py, with this book's wordings)
ROLE = [
    ('naib', r'نائب (عن )?(ال)?فاعل'), ('mutlaq', r'مفعول مطلق|نائب عن المفعول المطلق|نائب عن المصدر'), ('lah', r'مفعول (لاجله|له|من اجله)(?![ا-ي])'), ('maah', r'مفعول معه'),
    ('maful', r'مفعول (به|اول|ثان)'), ('zarf', r'ظرف|مفعول فيه'),
    ('ismInna', r'اسم «?(ان|لكن|كانن|لعل|ليت)»?(?![ا-ي])|اسم «?لا»? النافيه للجنس'),      # «كانن» = «كأنّ» (statement() marks it before the hamza is folded)
    ('ismKana', r'اسم «?(?:ما |لا )?(كان|كانت|كانوا|كنتم|كنا|كنت|يكون|تكون|يكن|تكن|نكن|اكن|اكون|نكون|كن|ليس|ليست|لست|لسنا|صار|اصبح|امسي|اضحي|ظل|بات|زال|يزال|تزال|دام|كاد|يكاد|تكاد|عسي|ما|لا|لات)»?(?![ا-ي])'),
    ('khabarInna', r'خبر «?(ان|لكن|كانن|لعل|ليت)»?(?![ا-ي])|خبر «?لا»? النافيه للجنس'),
    ('khabarKana', r'خبر «?(?:ما |لا )?(كان|كانت|كانوا|كنتم|كنا|كنت|يكون|تكون|يكن|تكن|نكن|اكن|اكون|نكون|كن|ليس|ليست|لست|لسنا|صار|اصبح|امسي|اضحي|ظل|بات|زال|يزال|تزال|دام|كاد|يكاد|تكاد|عسي|ما|لا|لات)»?(?![ا-ي])'),
    ('mubtada', r'(^|[^ال])مبتدا|^مبتدا'), ('khabar', r'(^|[ ،؛«])خبر(?![ا-ي])'), ('fail', r'(^|[ ،؛«])فاعل(?![ا-ي])'),
    ('mudafIlayh', r'مضاف اليه|مجرور بالاضافه|جر بالاضافه'), ('nat', r'(^|[ ،؛])(نعت|صفه)(?![ا-ي])'), ('atf', r'معطوف|عطف علي|عطف بيان'), ('badal', r'(^|[ ،؛])بدل(?![ا-ي])'),
    ('hal', r'(^|[ ،؛])حال(?![ا-ي])'), ('tamyiz', r'تمييز'), ('tawkid', r'(^|[ ،؛])توكيد(?![ا-ي])'), ('munada', r'(^|[ ،؛])منادي'), ('mustathna', r'(^|[ ،؛])مستثني(?! منه)'),
    ('majrur', r'(^|[ ،؛])(اسم )?مجرور|في محل جر'),
]
ROLE = [(k, re.compile(p)) for k, p in ROLE]
CASE_OF = dict(naib='raf', mubtada='raf', khabar='raf', fail='raf', ismKana='raf', khabarInna='raf', mutlaq='nasb', lah='nasb', maah='nasb', maful='nasb',
               zarf='nasb', ismInna='nasb', khabarKana='nasb', hal='nasb', tamyiz='nasb', mudafIlayh='jarr', majrur='jarr')
def role_of(b):
    """the FIRST role the statement names (by position; of two at one place the first of the table), «مجرور» only when nothing else is named"""
    best, at, fb = None, 10 ** 9, None
    for k, rx in ROLE:
        m = rx.search(b)
        if not m: continue
        if k == 'majrur': fb = k; continue
        if m.start() < at: at, best = m.start(), k
    return best or fb
CUT = re.compile(r'والجار والمجرور|(?<![ا-ي])متعلق|والمصدر المؤول|والمصدر الموول|والفعل مؤول|والفعل موول|(?<![ا-ي])والتقدير|(?<![ا-ي])تقدير(ه|ها)(?![ا-ي])|والاصل|والفاعل |ونائب الفاعل |واسم(ه|ها) |وخبر(ه|ها) |وهو مضاف|وجمله|والجمله|وجواب')
PART = re.compile(r'^(و)?(ال)?(همزه|فاء|واو|باء|لام|كاف|سين|تاء|نون|ياء|هاء|الف|ميم)( .{0,22})?$|^(و)?(ال)?(ها|نا|هم|هما|هن|كم|كما|كن)$|^(و)?ال$')      # a letter or a pronoun named as a word's part
NOTE = re.compile(r'^(و)?(ال)?(تقدير|تقديره|تقديرها|اصل|معني|مراد|جمله|يجوز|قيل|يحتمل|مصدر|شاهد|خلاصه|ملاحظه|فائده)')
def statement(text):
    """the word's own statement: up to the first full stop, cut where the book turns to the phrase, the clause or a pronoun"""
    b = re.sub(r'\s+', ' ', H(re.sub('كأ[ًَُِّْ]*ن[ًَُِّْ]*(?![ء-ي])', 'كانن', text))).strip(' :،')
    m = CUT.search(b)
    if m: b = b[:m.start()]
    b = re.split(r'\.(?: |$)', b)[0]
    return b.strip(' :،.')
def label(text):
    b = statement(text)
    if len(b) < 3: return None
    head = ' '.join(b.split(' ')[:4]); out = {'src': b}
    if re.match(r'^(فعل)( |$)', b) and 'اسم فعل' not in head:
        out['cls'] = 'verb'; out['sub'] = 'madi' if re.search(r'ماض', b[:24]) else 'mudari' if re.search(r'مضارع', b[:24]) else 'amr' if re.search(r'امر', b[:24]) else None
        if out['sub'] is None: return None
        if out['sub'] == 'mudari': out['mood'] = 'jazm' if re.search(r'مجزوم|في محل جزم', b) else 'nasb' if re.search(r'منصوب', b) else 'raf' if re.search(r'مرفوع', b) else None
        if re.search(r'مبني للمجهول|للمفعول|لما لم يسم', b): out['voice'] = 'majhul'
        if re.search(r'ناقص|ناسخ', b): out['naqis'] = True
        return out
    if re.match(r'^(حرف|اداه|نافيه|ناهيه|زائده|مصدريه|استئنافيه|حاليه|عاطفه|الفصيحه|فصيحه|رابطه|واقعه|كافه|مهمله|تعليليه|تفسيريه|ابتدائيه|اعتراضيه|ناصبه|جازمه|شرطيه|لام |للتعليل|للابتداء|للقسم|للتوكيد|للاستفهام|موطئه|مزحلقه|المزحلقه|زائد)( |،|$)', b):
        out['cls'] = 'particle'; out['src'] = b.split('،')[0]; return out
    if re.match(r'^جار ومجرور', b):                           # «وَبِالْمَاءِ: جار ومجرور معطوفان على …»: the word is a majrūr; what the phrase is joined to is its second label
        a = [k for k, rx in ROLE if k != 'majrur' and rx.search(b)]
        out.update(cls='noun', role='majrur', jm=True, case='jarr')
        if a: out['alt'] = a
        return out
    r = role_of(b)
    if not r: return None                                   # a noun whose office the statement does not name is not gold
    out['cls'] = 'noun'; out['role'] = r
    a = []
    m2 = re.search(r'(?:^|[ ،])او (.{2,40})', b)              # «صفة أو حال من …»: the book's own second reading
    if m2:
        for k, rx in ROLE:
            if rx.search(' ' + re.sub(r'([ا-ي]{3,})ا(?= |$|،)', r'\1', m2.group(1))) and k != r and k != 'majrur' and k not in a: a.append(k)
    if re.search(r'مجرور( ب[^ ،]+)? لفظا', b) and r != 'majrur' and 'majrur' not in a: a.append('majrur')
    if a: out['alt'] = a
    cs = 'jarr' if re.search(r'مجرور|في محل جر', b) else 'nasb' if re.search(r'منصوب|في محل نصب', b) else 'raf' if re.search(r'مرفوع|في محل رفع', b) else CASE_OF.get(r)
    if cs: out['case'] = cs
    if re.search(r'مبني|في محل', b): out['mabni'] = True
    return out

# ── 3. the book in order: bayts, each with the paragraphs of its «الإعراب»
pages = sorted(int(m.group(1)) for f in os.listdir(D) for m in [re.match(r'p(\d+)\.html$', f)] if m)
first = SPLIT['bayts']['1']['page']; last = max(pages) if pages else 0; last_n = 0
missing = [p for p in range(first, SPLIT['bayts'][str(SPLIT['book']['bayts'])]['page'] + 1) if p not in pages]
bayts = []; cur = None; sec = None; seen_irab = False; missed = 0
PAGE_OF = {int(n): v['page'] for n, v in SPLIT['bayts'].items()}
UNNUM = set(SPLIT.get('unnumbered') or [])          # the bayts whose number the table of contents (and the page) lost: named by the draw
for p in range(first, last + 1):
    f = os.path.join(D, 'p%d.html' % p)
    if not os.path.exists(f): continue
    s = open(f, encoding='utf-8', errors='replace').read()
    m = re.search(r'<div class="nass[^"]*"[^>]*>(.*?)</div>\s*<div id="appended_pages">', s, re.S) or re.search(r'<div class="nass[^"]*"[^>]*>(.*?)</div>', s, re.S)
    if not m: missing.append(p); continue
    for para in page_paras(m.group(1)):
        plain = ''.join(x for _, x in para).strip()
        hm = re.match(r'^\[?\s*([٠-٩]+)\s*-\s*(.+?)\s*\.\.\.\s*(.+?)\s*\]?$', plain)
        if hm and not any(k == 'h' for k, _ in para):
            n = int(hm.group(1).translate(AD))
            if cur is None or n > last_n:
                cur = {'n': n, 'page': p, 'h': [hm.group(2), hm.group(3)], 'irab': []}; bayts.append(cur); last_n = n; sec = None; seen_irab = False; continue
        # a bayt printed without its number (the table of contents lost it too): two halves around «...», outside the iʿrāb, on the page the draw's table gives the next bayt
        um = re.match(r'^\[?\s*([^٠-٩\[\]:]{8,}?)\s*\.\.\.\s*([^\[\]:]{8,}?)\s*\]?$', plain)
        if um and (last_n + 1) in UNNUM and sec != 'irab' and not any(k == 'h' for k, _ in para) and PAGE_OF.get(last_n + 1) in (p, p - 1) and len(um.group(1).split()) >= 3 and len(um.group(2).split()) >= 3:
            cur = {'n': last_n + 1, 'page': p, 'h': [um.group(1), um.group(2)], 'irab': []}; bayts.append(cur); last_n += 1; sec = None; seen_irab = False; continue
        if len(para) == 1 and para[0][0] == 's':
            if 'الإعراب' in para[0][1]:
                if seen_irab: cur = None; missed += 1          # a second «الإعراب» under one bayt: the next bayt's line was not recognised — its analysis is NOT given to this bayt
                sec = 'irab'; seen_irab = True
            else: sec = 'other'
            continue
        if cur is not None and sec == 'irab': cur['irab'].append(para)

# ── 4. the entries of a bayt aligned to its words
PUNC = re.compile(r'[،؛:!؟.«»"()\[\]…*]|[٠-٩0-9]+')      # punctuation, and a footnote's number
stats = collections.Counter(); out = {'open': [], 'locked': []}; dbg = []
def parts_of(paras, j, isword=lambda h: False):
    """paragraph j opens a word's entry: → (head, [(name | None, text)]) with the paragraphs that continue it (no head of their own, or a part's head)"""
    para = paras[j]; head = para[0][1].strip(' :'); P = []; curp = [None, '']
    def feed(pp, skipfirst):
        nonlocal curp
        for q, (k, x) in enumerate(pp):
            if skipfirst and q == 0: continue
            if k == 'h': P.append(curp); curp = [x.strip(' :'), '']
            elif k == 't': curp[1] += x
    feed(para, True); used = 1
    while j + used < len(paras):
        nx = paras[j + used]; k0, x0 = nx[0]
        if k0 == 'h':
            nm = H(x0.strip(' :')).strip()
            if not PART.match(nm) or isword(letters(x0)): break
        elif k0 == 't':
            t0 = H(x0).strip()
            if re.match(r'^(و)?(يجوز|قيل|يحتمل)', t0) or re.match(r'^جمله', t0): break
        feed(nx, False); used += 1
    P.append(curp)
    return head, P, used
def named_inline(text):
    """«الهمزة: حرف استفهام،» at the start of a head's text → (name, rest); a letter named without its colon too («الباء حرف جر،»)"""
    m = re.match(r'^\s*([^\s:،.]+(?: [^\s:،.]+)?)\s*:\s*(.*)$', text, re.S)
    if m: return (m.group(1), m.group(2))
    m = re.match(r'^\s*((?:ال)?(?:همزة|فاء|واو|باء|لام|كاف|سين|تاء))\s+(.*)$', text, re.S)
    return (m.group(1), m.group(2)) if m else None
for b in bayts:
    sp = (SPLIT['bayts'].get(str(b['n'])) or {}).get('split')
    if sp not in out: stats['bayt-outside-the-draw'] += 1; continue
    text = re.sub(r'\s+', ' ', PUNC.sub(' ', b['h'][0] + ' ' + b['h'][1])).strip()
    W = text.split(); LW = [letters(w) for w in W]; lab = [None] * len(W); amb = set(); ptr = 0
    paras = b['irab']; j = 0; altmode = False
    while j < len(paras):
        para = paras[j]; k0, x0 = para[0]
        if k0 != 'h':
            t0 = H(x0).strip()
            if re.match(r'^(و)?(يجوز|قيل|يحتمل)', t0):               # «ويجوز أن نعرب «ما» اسما موصولا …»: the words it names have two readings — not graded
                for ref in re.findall(r'«([^»]+)»', x0):
                    for s in range(len(W)):
                        if LW[s] == letters(ref): amb.add(s)
            j += 1; continue
        hn = H(x0.strip(' :')).strip()
        if re.match(r'^(و)?(يجوز|قيل|يحتمل)', hn): altmode = True; j += 1; continue
        isword = lambda h: bool(h) and h in LW[ptr:ptr + 3]
        if NOTE.match(hn) or (PART.match(hn) and not isword(letters(x0))): j += 1; continue
        head, P, used = parts_of(paras, j, isword); j += used
        hw = [letters(x) for x in head.split()]
        if not hw or not all(hw): continue
        if altmode:                                                  # the entry after «ويجوز أن نقول:» is a second reading of a word already read
            altmode = False
            for s in range(len(W)):
                if LW[s:s + len(hw)] == hw: amb.update(range(s, s + len(hw)))
            continue
        at = -1
        for s in range(ptr, min(len(W), ptr + 7)):
            if LW[s:s + len(hw)] == hw: at = s; break
        if at < 0: stats['head-unaligned:' + sp] += 1; continue
        # the statement of each word of the head
        if P and P[0][0] is None:
            ni = named_inline(P[0][1])
            if ni and not P[0][1].strip().startswith('«') and (len(hw) > 1 or PART.match(H(ni[0]).strip()) or (letters(ni[0]) and letters(ni[0]) != hw[0] and hw[0].endswith(letters(ni[0])) is False and letters(ni[0]) in hw[0])):
                P = [[ni[0], ni[1]]] + P[1:]
        if len(hw) == 1:
            main = None
            named = [(name, tx) for name, tx in P if name is not None and not NOTE.match(H(name).strip())]
            # «مِنْهُ / عَلَيْكَ / بِهِ»: a jarr letter and the pronoun it governs in one word — «جار ومجرور» (the role sets of v369-T label it a majrūr, `jm`)
            fusedjm = len(named) >= 2 and re.match(r'^\s*حرف جر', H(named[0][1])) and any(PART.match(H(name).strip()) and re.search(r'في محل جر(?! بالاضافه)', H(tx)) for name, tx in named[1:]) and not any(re.search(r'اسم مجرور|مضاف اليه', H(tx)) for _, tx in named)
            if fusedjm: lab[at] = {'cls': 'noun', 'role': 'majrur', 'jm': True, 'case': 'jarr', 'mabni': True, 'src': 'جار ومجرور'}
            elif P and P[0][0] is None and len(statement(P[0][1])) >= 3: main = P[0][1]
            else:
                best = 0
                for name, tx in P:
                    if name is None: continue
                    nm = H(name).strip(); nl = letters(name)
                    if PART.match(nm) or NOTE.match(nm) or not nl: continue
                    for cand in (nl, nl[1:] if nl.startswith('و') else ''):
                        if len(cand) >= 2 and hw[0].endswith(cand) and len(cand) > best: best, main = len(cand), tx
                        elif len(cand) >= 2 and cand in hw[0] and len(cand) > best and len(hw[0]) - len(cand) <= 4: best, main = len(cand), tx
                if main is None:
                    pre = [tx for name, tx in P if name is not None and not NOTE.match(H(name).strip())]
                    if pre and re.search(r'حرف جر', H(pre[0])) and any(re.search(r'في محل جر', H(tx)) for tx in pre[1:]): lab[at] = {'cls': 'noun', 'role': 'majrur', 'jm': True, 'case': 'jarr', 'mabni': True, 'src': 'جار ومجرور'}
            if main is not None and lab[at] is None:
                L = label(main)
                if L and L.get('cls') == 'particle' and re.match(r'^حرف جر', L.get('src') or '') and re.match(r'^(?:من|عن|في|الي|علي|لدي|مع|ب|ل|ك)(?:ه|ها|هم|هما|هن|ك|كم|كما|كن|ي|ني|نا)$', hw[0]) and hw[0] not in ('لك', 'بك', 'في', 'علي', 'الي', 'لدي', 'مني', 'عني'): L = {'cls': 'noun', 'role': 'majrur', 'jm': True, 'case': 'jarr', 'mabni': True, 'src': 'جار ومجرور'}
                if L: lab[at] = L
            ptr = at + 1
        else:
            if len(hw) == 2 and P and P[0][0] is None and re.match(r'^\s*جار ومجرور', H(P[0][1])):      # «في موكب: جار ومجرور متعلقان بـ…»
                if lab[at] is None: lab[at] = {'cls': 'particle', 'src': 'جار ومجرور (1)'}
                if lab[at + 1] is None: lab[at + 1] = {'cls': 'noun', 'role': 'majrur', 'case': 'jarr', 'src': 'جار ومجرور (2)'}
            for q, h in enumerate(hw):
                for name, tx in P:
                    if name is None: continue
                    nl = letters(name)
                    if PART.match(H(name).strip()) or NOTE.match(H(name).strip()): continue
                    if nl == h or (nl.startswith('و') and nl[1:] == h) or (len(nl) >= 2 and h.startswith(nl) and len(h) - len(nl) <= 3 and not any(letters(n2) == h for n2, _ in P if n2)):      # the stem named for the word: «اتعظ» for «اتعظت», «جهل» for «جهلها»
                        L = label(tx)
                        if L and lab[at + q] is None: lab[at + q] = L
                        break
            ptr = at + len(hw)
    words = []
    for i, w in enumerate(W):
        o = {'i': i, 'w': w}; L = lab[i] if i not in amb else None
        if i in amb and lab[i]: stats['two-readings-not-graded:' + sp] += 1
        if L:
            for f in ('cls', 'role', 'alt', 'sub', 'mood', 'voice', 'case', 'jm', 'mabni', 'naqis'):
                if L.get(f) is not None: o[f] = L[f]
            stats['labelled:' + sp] += 1; stats['cls:%s:%s' % (L['cls'], sp)] += 1
            if sp == 'open' and arg('--debug'): dbg.append({'id': '%d:%d' % (BOOK, b['n']), 'i': i, 'w': w, 'cls': L.get('cls'), 'role': L.get('role'), 'alt': L.get('alt'), 'sub': L.get('sub'), 'mood': L.get('mood'), 'voice': L.get('voice'), 'jm': L.get('jm'), 'src': L.get('src')})
        else:
            stats['unlabelled:' + sp] += 1
            if sp == 'open' and arg('--debug'): dbg.append({'id': '%d:%d' % (BOOK, b['n']), 'i': i, 'w': w, 'cls': None})
        words.append(o)
    out[sp].append({'id': '%d:%d' % (BOOK, b['n']), 'bayt': b['n'], 'split': sp, 'page': b['page'], 'n': len(W), 'text': text, 'half': len(re.sub(r'\s+', ' ', PUNC.sub(' ', b['h'][0])).split()), 'words': words})
    stats['bayts:' + sp] += 1; stats['words:' + sp] += len(W)

# ── 5. what the app and the sets already hold (the comparison of roles_dedupe.py — the bayt and each half; plus --walls, by six words)
def sk(x):
    x = re.sub('[ً-ْٰـۖ-ۭٓ-ٕ]', '', x); x = re.sub('[أإآٱءؤئ]', 'ا', x).replace('ى', 'ي').replace('ة', 'ه')
    return re.sub('[^ء-ي]', '', x).replace('ا', '')
hay = []
for base, pats in ((ROOT / 'content', ('samples/**/*.json', 'user-uploads/**/*.json', 'rules/**/*.json', 'eval/typed_sentences.jsonl', 'eval/owner_sentences.jsonl', 'eval/roles_train.jsonl', 'eval/roles_dev.jsonl', 'eval/roles_retired369.jsonl', 'eval/devside_vowel.jsonl', 'eval/fawaid_typed.jsonl')), (ROOT / 'research' / 'sources', ('*.txt', '*.json'))):
    for pat in pats:
        for f in base.glob(pat):
            try: hay.append(sk(f.read_text(encoding='utf-8', errors='replace')))      # read by the machine only: nothing of these files is printed
            except Exception: pass
HAY = '\u0001'.join(hay)
grams = set(); wallfiles = []
if '--walls' in sys.argv:
    for a in sys.argv[sys.argv.index('--walls') + 1:]:
        if a.startswith('--'): break
        wallfiles.append(a)
for wf in wallfiles:
    for l in open(wf, encoding='utf-8', errors='replace'):
        try: r = json.loads(l)
        except Exception: continue
        ws = r.get('words') if isinstance(r.get('words'), list) else str(r.get('text') or '').split()
        ws = [sk(x if isinstance(x, str) else str(x.get('w') or x.get('typed') or '')) for x in ws]; ws = [x for x in ws if x]
        for q in range(len(ws) - 5): grams.add(' '.join(ws[q:q + 6]))
EXCL = (json.load(open(arg('--exclude'), encoding='utf-8')).get('bayts') or {}) if arg('--exclude') else {}      # bayts a search of the library found in a book of the Tashkeela split (numbers only)
for sp, rows in out.items():
    for r in rows:
        ws = r['text'].split(); halves = [' '.join(ws[:r['half']]), ' '.join(ws[r['half']:])]; hit = None
        for piece in [r['text']] + halves:
            s = sk(piece)
            if len(s) >= 10 and s in HAY: hit = 'app'; break
        if not hit and grams:
            g = [sk(x) for x in ws]
            if any(' '.join(g[q:q + 6]) in grams for q in range(len(g) - 5)): hit = 'wall'
        r.pop('half', None)
        if not hit and str(r['bayt']) in EXCL: hit = 'search'
        if hit: r['inapp'] = True; stats['inapp:%s:%s' % (hit, sp)] += 1
        if 4 <= r['n'] <= 25 and not hit: stats['test-bayts:' + sp] += 1; stats['test-words:' + sp] += r['n']; stats['test-graded:' + sp] += sum(1 for w in r['words'] if w.get('cls')); stats['test-roles:' + sp] += sum(1 for w in r['words'] if w.get('cls') == 'noun')

# ── 6. the files
want = {int(n) for n, v in SPLIT['bayts'].items()}; got = {b['n'] for b in bayts}
print('pages read', len(pages), 'missing', missing[:8], '· bayts found', len(bayts), 'of', len(want), '· not found', sorted(want - got)[:12], '· a bayt line not recognised (its analysis dropped)', missed, '· app text skeleton', len(HAY), 'letters in', len(hay), 'files · wall six-word windows', len(grams))
if '--write-open' in sys.argv:
    (ROOT / 'content/eval/roles371_open.jsonl').write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in out['open']), encoding='utf-8'); print('wrote content/eval/roles371_open.jsonl', len(out['open']))
if '--write-locked' in sys.argv:
    p = ROOT / 'content/eval/locked_roles371.jsonl'
    if p.exists(): print('locked_roles371.jsonl exists — it is built ONCE and is not rewritten')
    else: p.write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in out['locked']), encoding='utf-8'); print('wrote content/eval/locked_roles371.jsonl (rows:', len(out['locked']), ') — LOCKED from this moment: never opened, never displayed')
if arg('--debug'): open(arg('--debug'), 'w', encoding='utf-8').write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in dbg))
print(json.dumps(dict(sorted(stats.items())), ensure_ascii=False))
