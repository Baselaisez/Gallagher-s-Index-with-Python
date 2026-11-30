#!/usr/bin/env python3
"""(v365-M · sila365) «İbârî fiiller» (set expressions) and «Müteallikāt» (the verb with its preposition) — built by script.

  python3 tools/sila365.py <taalluq_raw.json> [<book dumps dir>]

<taalluq_raw.json> is what `node tools/sila365_mine.js prototype/reader.html <out>` writes: for every token of the shelf whose
authored line names it a jārr, the authored line's own reading (GrammarAudit339.taalluqRead) and TaalluqEngine's attachment.
<book dumps dir> (optional) holds b16406.txt / b6972.txt / b26099.txt = tools/authoring/shamela_src.py over the cached Shamela
pages; when given, the cited pages are (re)written to research/sources/ibari-sila-src.txt. Every `ar` of a book line is then
read back from THAT file (a verbatim substring, proved again by the smoke check).
Writes content/rules/ibari.json and content/rules/sila.json. Nothing in a story is changed: attestations are refs
[story, chapter, sentence id, token index …]; the reader shows the tokens' own authored lines and the sentences' own translations.
"""
import json, glob, re, os, sys, collections, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "research/sources/ibari-sila-src.txt")
V = re.compile('[ً-ْٰـ]')
def flat(s): return re.sub('[^ء-ي]', '', V.sub('', s or ''))
def bare(s): return flat(s).translate(str.maketrans('أإآىة', 'اااي' + 'ه'))
def canon(s):
    s = unicodedata.normalize('NFC', s or '').replace('ـ', '')
    out, marks = [], []
    for c in s:
        if 'ً' <= c <= 'ْ' or c == 'ٰ': marks.append(c)
        else: out.append(''.join(sorted(marks))); marks = []; out.append(c)
    out.append(''.join(sorted(marks))); return ''.join(out)

# ---------- the corpus ----------
gl, chap, ORDER = {}, {}, []
for d in sorted(glob.glob(ROOT + '/content/samples/*/') + glob.glob(ROOT + '/content/user-uploads/*/')):
    m = json.load(open(d + 'manifest.json')); sid = m['id']
    try: gl[sid] = json.load(open(d + 'glossary.json'))['entries']
    except Exception: gl[sid] = {}
    for f in glob.glob(d + 'chapters/*.json'):
        c = json.load(open(f)); n = c['chapter'] if isinstance(c['chapter'], int) else c['chapter'].get('n')
        chap[(sid, n)] = {s['id']: s for s in c['sentences']}
        ORDER.append((sid, n))
ORDER.sort()
def tok(ref): return chap[(ref[0], ref[1])][ref[2]]['tokens'][ref[3]]
def ar_of(t): return (t.get('irab') or {}).get('ar', '') or ''

# ---------- the books ----------
BOOKS = {
  'iq': ('16406', 'b16406.txt', 'كتاب الأفعال', 'Ibn al-Qūṭiyya, Kitāb al-afʿāl', 'İbnü\'l-Kûtıyye, Kitâbü\'l-ef\'âl'),
  'mughni': ('6972', 'b6972.txt', 'مغني اللبيب', 'Ibn Hishām, Mughnī al-labīb', 'İbn Hişâm, Muğni\'l-lebîb'),
  'jana': ('26099', 'b26099.txt', 'الجنى الداني', 'al-Murādī, al-Janā al-dānī', 'Murâdî, el-Cene\'d-dânî'),
}
def pages_of(text):
    P = {}; cur = None
    for line in text.split('\n'):
        m = re.match(r'=== (?:\S+ )?p\. (\d+) \(([^)]*)\) \[([^\]]*)\] ===', line)
        if m: cur = int(m.group(1)); P[cur] = {'pr': m.group(2), 'sec': m.group(3), 'lines': []}; continue
        if cur is not None: P[cur]['lines'].append(line)
    return P
def quote(page_text, pat):
    keep = [i for i, c in enumerate(page_text) if not ('ً' <= c <= 'ْ' or c in 'ٰـ')]
    s = ''.join(page_text[i] for i in keep)
    m = re.search(pat, s)
    if not m: raise SystemExit('book line not found: ' + pat)
    a, b = keep[m.start()], keep[m.end() - 1] + 1
    while b < len(page_text) and ('ً' <= page_text[b] <= 'ْ' or page_text[b] in 'ٰـ'): b += 1
    return page_text[a:b]

# (book, shamela page, a regex on the vowel-stripped page) — the line is cut verbatim from the page
IB_BOOK = {
  'la-siyyama': [('mughni', 175, r'من لا سيما اسم بمنزلة مثل وزنا ومعنى')],
  'la-jarama': [('jana', 395, r'السابع: بعد لا جرم\. المشهور بعدها فتح أن، كقوله تعالى " لا جرم أن لهم النار "'),
                ('jana', 396, r'وجرم اسم لا، وهي بمعنى: لا بد، ولا محالة')],
  'la-budda': [('jana', 396, r'وجرم اسم لا، وهي بمعنى: لا بد، ولا محالة')],
  'la-mahala': [('jana', 396, r'وجرم اسم لا، وهي بمعنى: لا بد، ولا محالة')],
  'baynama': [('jana', 171, r'ولا تكون للمفاجأة إلا بعد بينا وبينما\. قال سيبويه: بينا أنا كذا إذ جاء زيد')],
  'ma-dama': [('mughni', 388, r'والزمانية نحو \{ما دمت حيا\} أصله مدة دوامي حيا')],
  'kaannama': [('jana', 3, r'وأما نحو: إنما وكأنما، مما هو كلمتان، فهو حرفان، لا حرف واحد')],
  'layta-shiri': [('jana', 14, r'وتقع همزة التسوية بعد سواء، وليت شعري، وما أبالي، وما أدري')],
  'habbadha': [('jana', 339, r'يا حبذا جبل الريان، من جبل \.\.\. وحبذا ساكن الريان، من كانا')],
}
SL_BOOK = {
  ('تاب', 'إِلَى'): [('iq', 284, r'تاب الله على عبده، والعبد إلى ربه توبا وتوبة: رجع')],
  ('تاب', 'عَلَى'): [('iq', 284, r'تاب الله على عبده، والعبد إلى ربه توبا وتوبة: رجع')],
  ('نظر', 'فِي'): [('iq', 113, r'ونظرت في الكتاب والأمر وبالعين وإلى الشيء نظرا: أبصرت وتدبرت')],
  ('نظر', 'إِلَى'): [('iq', 113, r'ونظرت في الكتاب والأمر وبالعين وإلى الشيء نظرا: أبصرت وتدبرت')],
  ('رغب', 'فِي'): [('iq', 103, r'ورغبت الشيء وفيه: طلبته وأحببته، وعن الشيء: لما أرضه')],
  ('رغب', 'عَنْ'): [('iq', 103, r'ورغبت الشيء وفيه: طلبته وأحببته، وعن الشيء: لما أرضه')],
  ('دعا', 'إِلَى'): [('iq', 278, r'دعا الله عز وجل دعاء: رغب إليه، والشيء: ناديته، وإلى الطعام، أو بيعة، أو صلالة، دعوة')],
  ('ذهب', 'بِـ'): [('mughni', 127, r'تقول في ذهب زيد ذهبت بزيد وأذهبته ومنه \{ذهب الله بنورهم\}')],
}

# ---------- 1. set expressions ----------
# id, the words as vowelled in the stories (one list per accepted spelling), the authored-line tests [(word, regex on the
# vowel-stripped line)] that show the story's own iʿrāb reads the words as THIS expression, the joint meaning en / tr.
LA_ISM = r'اسم «?لا»?'
IB = [
  ('la-budda', [['لَا', 'بُدَّ']], [(1, LA_ISM)], 'there is no escaping it — must, necessarily', 'kaçınılmaz; mutlaka, -meli'),
  ('la-siyyama', [['لَا', 'سِيَّمَا'], ['لَا', 'سِيَّ', 'مَا']], [(1, r'سي')], 'especially, above all', 'bilhassa, özellikle'),
  ('la-jarama', [['لَا', 'جَرَمَ']], [], 'surely, inevitably', 'şüphesiz, elbette'),
  ('la-shakka', [['لَا', 'شَكَّ']], [(1, LA_ISM)], 'no doubt, doubtless', 'şüphesiz'),
  ('la-rayba', [['لَا', 'رَيْبَ']], [(1, LA_ISM)], 'no doubt', 'şüphe yok'),
  ('la-basa', [['لَا', 'بَأْسَ']], [(1, LA_ISM)], 'no harm — it is all right', 'beis yok, sakıncası yok'),
  ('la-mahala', [['لَا', 'مَحَالَةَ']], [(1, LA_ISM)], 'inevitably, without fail', 'kaçınılmaz olarak, mutlaka'),
  ('amma-badu', [['أَمَّا', 'بَعْدُ']], [(1, r'ظرف')], 'now then — to proceed (after the opening praise)', 'imdi; hamd ve salâttan sonra söze geçiş'),
  ('habbadha', [['حَبَّذَا']], [], 'how excellent is …! (praise)', 'ne güzeldir …! (övgü)'),
  ('layta-shiri', [['لَيْتَ', 'شِعْرِي']], [], 'would that I knew …', 'keşke bilseydim …'),
  ('baynama', [['بَيْنَمَا'], ['بَيْنَا']], [(0, r'ظرف|بين')], 'while — (and) just as …', '… iken, derken'),
  ('ma-dama', [['مَا', 'دَامَ']], [(0, r'مصدري')], 'as long as', '… dığı sürece'),
  ('ma-zala', [['مَا', 'زَالَ']], [(1, r'ناقص')], 'still — kept on (doing)', 'hâlâ; … mekte devam etti'),
  ('la-yazalu', [['لَا', 'يَزَالُ']], [(1, r'ناقص')], 'still — keeps on (doing)', 'hâlâ; … mekte devam eder'),
  ('idh-dhaka', [['إِذْ', 'ذَاكَ']], [(0, r'ظرف')], 'at that time, then', 'o zaman, o vakit'),
  ('hinaidhin', [['حِينَئِذٍ']], [(0, r'ظرف')], 'at that time — then, in that case', 'o zaman, o takdirde'),
  ('ala-anna', [['عَلَى', 'أَنَّ']], [], 'yet — although (correcting what came before)', 'bununla birlikte, şu var ki'),
  ('maa-anna', [['مَعَ', 'أَنَّ']], [], 'although, even though', '… olduğu hâlde'),
  ('illa-anna', [['إِلَّا', 'أَنَّ']], [], 'except that — however', 'ancak, şu var ki'),
  ('kaannama', [['كَأَنَّمَا']], [], 'as if', 'sanki, güya'),
  ('fahasb', [['فَحَسْبُ']], [], 'only — and that is all', 'sadece, o kadar'),
  ('ayyan-ma', [['أَيًّا', 'مَا']], [], 'whichever, whatever', 'hangisi olursa'),
  ('min-thamma', [['مِنْ', 'ثَمَّ']], [(1, r'اشارة|إشارة')], 'hence — from there', 'bundan dolayı, buradan'),
  ('ma-khala', [['مَا', 'خَلَا']], [(0, r'مصدري')], 'except', 'hariç, … dışında'),
  ('ma-ada', [['مَا', 'عَدَا']], [(0, r'مصدري')], 'except', 'hariç, … dışında'),
  ('bayna-bayna', [['بَيْنَ', 'بَيْنَ']], [(1, r'مركب')], 'between the two (a sound between two letters)', 'ikisi arası (iki harf arası bir ses)'),
]
PFX = ('وَ', 'فَ')
CLAUSE = {'ala-anna', 'maa-anna'}
def word_eq(surf, want, first):
    c, w = canon(surf), canon(want)
    if c == w: return True
    if first:
        for p in PFX:
            if c.startswith(canon(p)) and c[len(canon(p)):] == w: return True
    return False
def mention(t): return bool(re.match(r'\s*«?لفظ محكي', V.sub('', ar_of(t))))
ibari, ib_hoca = [], []
for (iid, spells, tests, en, tr) in IB:
    refs = []
    for key in ORDER:
        for senid, sen in chap[key].items():
            tk = sen['tokens']
            for i in range(len(tk)):
                for sp in spells:
                    if i + len(sp) > len(tk): continue
                    if not all(word_eq(tk[i + j]['surface']['full'], w, j == 0) for j, w in enumerate(sp)): continue
                    if not all(re.search(rx, V.sub('', ar_of(tk[i + j]))) for j, rx in tests): continue
                    # «عَلَى أَنَّ» / «مَعَ أَنَّ» open a clause; after a verb (يَدُلُّ عَلَى أَنَّ) they are its complement, not the expression
                    if iid in CLAUSE and not (i == 0 or canon(tk[i]['surface']['full'])[:1] in 'وف' or (tk[i - 1].get('punctAfter') or '').strip()): continue
                    refs.append([key[0], key[1], senid, i, len(sp), 1 if any(mention(tk[i + j]) for j in range(len(sp))) else 0])
                    break
    ar = ' '.join(spells[0])
    ibari.append({'id': iid, 'ar': ar, 'en': en, 'tr': tr, 'book': [], 'refs': refs, 'review': 'pending'})

# ---------- 2. the verb with its preposition ----------
PREP = {'fi': 'فِي', 'min': 'مِنْ', 'ala': 'عَلَى', 'ila': 'إِلَى', 'li': 'لِـ', 'bi': 'بِـ', 'an': 'عَنْ', 'an-jarr': 'عَنْ'}
def prep_of(t):
    for g in [t] + list(t.get('segments') or []):
        if g.get('pos') in ('prep', 'part') and g.get('lex') in PREP: return PREP[g['lex']]
    b = flat(t['surface']['full'])
    for k, v in (('في', 'فِي'), ('من', 'مِنْ'), ('على', 'عَلَى'), ('الى', 'إِلَى'), ('إلى', 'إِلَى'), ('عن', 'عَنْ')):
        if b.lstrip('وف').startswith(k): return v
    return None
def verb_of(t, sid):
    lx = t.get('lex') if t.get('pos') == 'verb' else next((g['lex'] for g in t.get('segments') or [] if g.get('pos') == 'verb'), None)
    if not lx: return None
    return (gl[sid].get(lx) or {}).get('lemma') or lx
def voice(t):
    a = V.sub('', ar_of(t))
    if re.search(r'للمجهول|لما لم يسم فاعله|مبني للمفعول|نائب الفاعل|نائب فاعل', a): return 'p'
    # a past verb whose first letter carries ḍamma is passive whatever the line says (no active past begins so)
    w = canon(t['surface']['full']); w = w[2:] if w[:1] in 'وف' and w[1:2] == 'َ' else w
    if re.match(r'\s*«?(ال\S+ \S+، )?و?فعل ماض', a) and len(w) > 1 and w[1:2] == 'ُ': return 'p'
    return 'a'
raw = json.load(open(sys.argv[1]))['out']
pairs = collections.defaultdict(list); lemma_of = {}
for sid, n, senid, i, R, got in raw:
    toks = chap[(sid, n)][senid]['tokens']; t = toks[i]; p = prep_of(t)
    if not p or (R and R.get('md')): continue
    at, how = None, None
    if R and R.get('vb'):
        at = next((k for k in range(i - 1, -1, -1) if verb_of(toks[k], sid)), None); how = 'a'
    elif R and R.get('want'):
        w = flat(R['want']); w = w[2:] if w.startswith('ال') else w
        c = [k for k, x in enumerate(toks) if k != i and w and flat(x['surface']['full']).endswith(w)]
        if c: at = min(c, key=lambda k: abs(k - i)); how = 'a'
    if at is None and got and got.get('k') == 'found' and isinstance(got.get('at'), int): at, how = got['at'], 'e'
    if at is None: continue
    lem = verb_of(toks[at], sid)
    if not lem: continue
    fl = flat(lem); lemma_of.setdefault(fl, collections.Counter())[lem] += 1
    near = at < i and (i - at == 1 or (i - at <= 3 and all(x.get('pos') != 'verb' and re.search('فاعل', V.sub('', ar_of(x))) and not re.search('اسم فاعل', V.sub('', ar_of(x))) for x in toks[at + 1:i])))
    pairs[(fl, p)].append({'ref': [sid, n, senid, at, i], 'how': how, 'near': near, 'v': voice(toks[at])})
def L(fl): return lemma_of[fl].most_common(1)[0][0]
# the sense rows: (verb, preposition, en, tr). The preposition '' = the verb with a direct object (no jārr): سَأَلَ.
SL = [
  ('تاب', 'إِلَى', 'turned back in repentance to (said of the servant)', '(kul) tövbe edip … e döndü'),
  ('تاب', 'عَلَى', 'turned to him in forgiveness (said of God)', '(Allah) tövbesini kabul etti, onu affetti'),
  ('قال', 'لِـ', 'said to', '… e dedi'),
  ('قال', 'فِي', 'said about — said within (oneself)', '… hakkında dedi; içinden dedi'),
  ('قال', 'بِـ', 'held (a view) — said with (a voice, a letter)', '(bir görüşü) savundu — (bir sesle, bir harfle) söyledi'),
  ('نظر', 'فِي', 'looked into, examined', 'inceledi, üzerinde düşündü'),
  ('نظر', 'إِلَى', 'looked at', '… e baktı'),
  ('رغب', 'فِي', 'desired, wanted', 'istedi, rağbet etti'),
  ('رغب', 'عَنْ', 'turned away from, did not want', 'yüz çevirdi, istemedi'),
  ('دعا', 'لِـ', 'prayed for', '… için dua etti'),
  ('دعا', 'عَلَى', 'invoked against', '… e beddua etti'),
  ('دعا', 'إِلَى', 'called to, invited to', '… e çağırdı, davet etti'),
  ('قام', 'إِلَى', 'rose (and went) to', 'kalkıp … e yöneldi'),
  ('قام', 'بِـ', 'took on (a matter), saw to — (an act) subsists in (one)', '(bir işi) üstlendi, gördü — (fiil) … de kâimdir'),
  ('قام', 'عَلَى', 'tended, stood over — (a proof) stands against', '… e baktı, başında durdu — (hüccet) … e karşı kâim olur'),
  ('مال', 'إِلَى', 'inclined to', '… e meyletti'),
  ('مال', 'عَلَى', 'turned upon', '… in üzerine yöneldi'),
  ('خرج', 'مِنْ', 'went out of, left', '… den çıktı'),
  ('خرج', 'إِلَى', 'went out to, set out for', '… e çıktı'),
  ('خرج', 'عَنْ', 'went beyond, departed from', '… in dışına çıktı'),
  ('أتى', 'بِـ', 'brought', 'getirdi'),
  ('أتى', 'عَلَى', 'came upon — (time) passed over', '… e uğradı — (zaman) … in üzerinden geçti'),
  ('ذهب', 'بِـ', 'went off with, took away', 'alıp götürdü'),
  ('ذهب', 'إِلَى', 'went to', '… e gitti'),
  ('ذهب', 'عَنْ', 'went away from, left (him)', '… den gitti, … i bıraktı'),
  ('سأل', 'عَنْ', 'asked about', '… i sordu'),
  ('سأل', '', 'asked (someone) — asked for (something)', '… e sordu; … i istedi'),
  ('آمن', 'بِـ', 'believed in', '… e inandı, iman etti'),
  ('آمن', 'لِـ', 'believed (a person), took his word', '… e inandı (sözüne güvendi)'),
  ('رضي', 'عَنْ', 'was pleased with', '… den razı oldu'),
  ('رجع', 'إِلَى', 'returned to', '… e döndü'),
  ('رجع', 'عَنْ', 'turned back from, gave up', '… den vazgeçti'),
  ('دخل', 'عَلَى', 'came in upon (a person) — (a word) comes before', '… in yanına girdi; (bir kelime) … in başına gelir'),
  ('دل', 'عَلَى', 'points to, indicates', '… e delâlet eder'),
  ('مر', 'بِـ', 'passed by', '… in yanından geçti'),
  ('أمر', 'بِـ', 'commanded (it)', '… i emretti'),
  ('صلى', 'عَلَى', 'blessed — prayed for blessings upon', '… e salât etti'),
  ('حدث', 'عَنْ', 'related from — told about', '… den rivayet etti; … i anlattı'),
  ('غفر', 'لِـ', 'forgave', '… i bağışladı'),
  ('قدر', 'عَلَى', 'was able to', '… e gücü yetti'),
  ('جاء', 'بِـ', 'brought — came with', 'getirdi — … ile geldi'),
  ('سجد', 'لِـ', 'prostrated to', '… e secde etti'),
  ('أشرك', 'بِـ', 'associated (partners) with', '… e ortak koştu'),
]
# refs read by hand and dropped: the jārr hangs on another word, or the verb is another sense (sid, sentence id, prep token)
DROP = {('al-usul-al-munifa', 8, 's3', 25), ('luqman-wa-ibnuh', 1, 's3', 7), ('muhammad-ibn-zayd-wa-al-umawi', 6, 's1', 9),
        ('al-usul-al-munifa', 25, 's17', 77), ('muallaqat-labid', 12, 's4', 3), ('muallaqat-tarafa', 12, 's6', 2),
        ('qisas-al-nabiyyin-4', 17, 's2', 16)}
SL_HOCA = [
  ('قال', 'عَنْ', 'no sentence of the shelf hangs عَنْ on قَالَ (the one candidate hangs it on تَرْغَبُ); no book line found'),
  ('نظر', 'لِـ', 'one candidate, not next to the verb — not shown'),
  ('مال', 'عَنْ', 'not attested on the shelf; no book line found'),
  ('خرج', 'عَلَى', 'two attestations, two senses (went out on a horse · came out before his people) — which to teach?'),
  ('حدث', 'عَنْ', 'al-usul-al-munifa ch. 25 s11: «وَحُدِّثْتُ» is vowelled passive, but its authored line names the pronoun «فَاعِلٌ» (نَائِبُ فَاعِلٍ?) — the card marks it passive by its vowels; the line is not touched'),
  ('عمل', 'بِـ', 'the candidates are «عَمِلَ بِلَا شَرْطٍ» (governs without condition) and «عَمِلْنَا بِالِاثْنَيْنِ» — not «acted upon»'),
]
def sen_len(r): return len(chap[(r[0], r[1])][r[2]]['tokens'])
def tr_len(r): return len(chap[(r[0], r[1])][r[2]]['translation'].get('en', ''))
def pick(xs, k=4):
    xs = sorted(xs, key=lambda x: (x['how'] != 'a', x['ref'][4] - x['ref'][3], tr_len(x['ref']) > 160, tr_len(x['ref'])))
    out, seen = [], collections.Counter()
    for x in xs:
        if seen[x['ref'][0]] >= 2: continue
        out.append(x); seen[x['ref'][0]] += 1
        if len(out) >= k: break
    return out
# سَأَلَ with its object and no jārr hung on it: the verb's own line or the next word's names the مفعول به
hung = {(x['ref'][0], x['ref'][1], x['ref'][2], x['ref'][3]) for xs in pairs.values() for x in xs}
for key in ORDER:
    for senid, sen in chap[key].items():
        tk = sen['tokens']
        for k, t in enumerate(tk):
            lem = verb_of(t, key[0])
            if not lem or flat(lem) != 'سأل' or (key[0], key[1], senid, k) in hung: continue
            nxt = [V.sub('', ar_of(x)) for x in tk[k + 1:k + 3]]
            if re.search(r'مفعول به', V.sub('', ar_of(t))) or any(re.match(r'\s*«?\S*»?\s*مفعول به', x) for x in nxt):
                pairs[('سأل', '')].append({'ref': [key[0], key[1], senid, k, k], 'how': 'a', 'near': True, 'v': voice(t)})
                lemma_of.setdefault('سأل', collections.Counter())[lem] += 1
rows = []
for (fl, p, en, tr) in SL:
    xs = [x for x in pairs.get((fl, p), []) if x['near'] and (x['ref'][0], x['ref'][1], x['ref'][2], x['ref'][4]) not in DROP]
    if not xs: raise SystemExit('no attestation for ' + fl + ' ' + p)
    rid = (fl + '-' + (flat(p) or 'obj'))
    rows.append({'id': rid, 'verb': L(fl), 'vf': fl, 'prep': p, 'pf': flat(p), 'en': en, 'tr': tr, 'book': [],
                 'ex': [x['ref'] + [x['v']] for x in pick(xs)], 'refs': [x['ref'] + [x['v']] for x in xs], 'review': 'pending'})
table = sorted(({'v': L(fl), 'p': p, 'n': len(xs), 'a': sum(x['how'] == 'a' for x in xs)} for (fl, p), xs in pairs.items() if len(xs) >= 3 and p),
               key=lambda r: -r['n'])

# ---------- the books: the cited pages into one house-format source file, every line cut from it ----------
cites = {}
for spec in list(IB_BOOK.values()) + list(SL_BOOK.values()):
    for (b, pg, _) in spec: cites.setdefault(b, set()).add(pg)
if len(sys.argv) > 2:
    out = ['# ibari-sila-src.txt — (v365-M · sila365) the Shamela pages cited by content/rules/ibari.json and sila.json, verbatim',
           '# (tools/authoring/shamela_src.py over the cached pages; one block per Shamela page; the e-texts are as received — every vowel is theirs).', '']
    for b in ('iq', 'mughni', 'jana'):
        bid, fn, ar, en, _ = BOOKS[b]
        P = pages_of(open(os.path.join(sys.argv[2], fn), encoding='utf-8').read())
        out.append(f'##### book {b} · shamela {bid} · {ar} · {en}')
        for pg in sorted(cites.get(b, ())):
            out.append(f"=== {b} p. {pg} ({P[pg]['pr']}) [{P[pg]['sec']}] ===")
            out += P[pg]['lines']
        out.append('')
    open(SRC, 'w', encoding='utf-8').write('\n'.join(out))
SRCT = open(SRC, encoding='utf-8').read()
BP = {}
for blk in re.split(r'(?m)^##### book ', SRCT)[1:]:
    b = blk.split(' ')[0]; BP[b] = pages_of(blk)
def cite(spec):
    out = []
    for (b, pg, pat) in spec:
        P = BP[b][pg]; ar = quote('\n'.join(P['lines']), pat)
        assert ar in SRCT
        out.append({'b': b, 'p': pg, 'pr': P['pr'], 'ar': ar})
    return out
for e in ibari: e['book'] = cite(IB_BOOK.get(e['id'], []))
for r in rows: r['book'] = cite(SL_BOOK.get((r['vf'], r['prep']), []))
books = {b: {'shamela': v[0], 'ar': v[2], 'en': v[3], 'tr': v[4]} for b, v in BOOKS.items()}
for e in ibari:
    if not e['refs'] and not e['book']: ib_hoca.append({'id': e['id'], 'ar': e['ar'], 'why': 'not attested on the shelf as the expression (every «' + e['ar'] + '» there hangs on a verb before it, or none occurs) and no book line found — kept out'})
ibari = [e for e in ibari if e['refs'] or e['book']]
meta = {'tag': 'sila365', 'review': 'pending-scholarly-review', 'built': 'tools/sila365.py', 'books': books}
json.dump(dict(meta, entries=ibari, hoca=ib_hoca), open(ROOT + '/content/rules/ibari.json', 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(dict(meta, rows=rows, table=table, hoca=[{'verb': L(v) if v in lemma_of else v, 'prep': p, 'why': w} for v, p, w in SL_HOCA]),
          open(ROOT + '/content/rules/sila.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('ibari', len(ibari), 'entries', sum(len(e['refs']) for e in ibari), 'refs; hoca', [h['id'] for h in ib_hoca])
print('sila', len(rows), 'rows', sum(len(r['refs']) for r in rows), 'refs; table', len(table), '; book-backed', sum(bool(r['book']) for r in rows))
print('bytes', os.path.getsize(ROOT + '/content/rules/ibari.json'), os.path.getsize(ROOT + '/content/rules/sila.json'))
if os.environ.get('SILA_REVIEW'):
    for e in ibari: print('IB', e['id'], len(e['refs']), 'm', sum(r[5] for r in e['refs']), [b['ar'][:50] for b in e['book']])
    for r in rows:
        print('##', r['verb'], r['prep'] or '(obj)', len(r['refs']), 'p:', sum(x[5] == 'p' for x in r['refs']), [b['ar'][:40] for b in r['book']])
        for x in r['ex']:
            sen = chap[(x[0], x[1])][x[2]]; tk = sen['tokens']
            print('   ', x[0][:14], x[1], x[2], x[4], x[5], ' '.join(('[' + t['surface']['full'] + ']') if k in (x[3], x[4]) else t['surface']['full'] for k, t in enumerate(tk[max(0, x[3] - 1):x[4] + 3], max(0, x[3] - 1))), '|', sen['translation']['en'][:90])
