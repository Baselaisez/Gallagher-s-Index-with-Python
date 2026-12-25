#!/usr/bin/env python3
"""tools/owner_sentences_sheet.py — (v371-O) the owner's REVIEW SHEET, made from tools/owner_sentences.js's analysis.

    python3 tools/owner_sentences_sheet.py DIR/owner_analysis.json DIR/owner_review.xlsx     (owner_sentences.js calls this itself)

One row per word (and one grey row per sentence above its words): what the engines said, how sure they were, and next to every field an
empty «✎ doğrusu» column for the owner. Arabic cells are right-to-left. Sheet 1 is a one-paragraph Turkish instruction; the analysis
itself rides along in a hidden sheet («_veri») so the corrected file alone is enough for tools/owner_sentences_score.py.
The column table, the role / case / bāb / form / tense / voice / ṣīgha vocabularies and the readers of the owner's answers live here and
are shared with the scorer.
"""
import hashlib
import json
import re
import sys
import unicodedata

# ---- the vocabularies ------------------------------------------------------------------------------------------------------------
# the role classes as the page names them (Yaqin369.ROLE_LBL: Arabic, English, Turkish)
ROLE_LBL = {
    'mubtada': ('مُبْتَدَأٌ', 'mubtadaʾ', 'mübtedâ'), 'khabar': ('خَبَرٌ', 'khabar', 'haber'), 'fail': ('فَاعِلٌ', 'fāʿil', 'fâil'),
    'naib': ('نَائِبُ فَاعِلٍ', 'nāʾib al-fāʿil', 'nâib-i fâil'), 'maful': ('مَفْعُولٌ بِهِ', 'mafʿūl bihi', "mef'ûlün bih"),
    'mutlaq': ('مَفْعُولٌ مُطْلَقٌ', 'mafʿūl muṭlaq', "mef'ûl-i mutlak"), 'lah': ('مَفْعُولٌ لِأَجْلِهِ', 'mafʿūl li-ajlih', "mef'ûlün lieclih"),
    'maah': ('مَفْعُولٌ مَعَهُ', 'mafʿūl maʿah', "mef'ûlün maah"), 'zarf': ('ظَرْفٌ', 'ẓarf', 'zarf'),
    'ismKana': ('اسْمُ كَانَ', 'ism of kāna', "kâne'nin ismi"), 'khabarKana': ('خَبَرُ كَانَ', 'khabar of kāna', "kâne'nin haberi"),
    'ismInna': ('اسْمُ إِنَّ', 'ism of inna', "inne'nin ismi"), 'khabarInna': ('خَبَرُ إِنَّ', 'khabar of inna', "inne'nin haberi"),
    'mudafIlayh': ('مُضَافٌ إِلَيْهِ', 'muḍāf ilayh', 'muzâfun ileyh'), 'majrur': ('مَجْرُورٌ بِحَرْفِ الْجَرِّ', 'majrūr by a preposition', 'harf-i cerle mecrûr'),
    'nat': ('نَعْتٌ', 'naʿt', "na't"), 'atf': ('مَعْطُوفٌ', 'maʿṭūf', "ma'tûf"), 'badal': ('بَدَلٌ', 'badal', 'bedel'), 'hal': ('حَالٌ', 'ḥāl', 'hâl'),
    'tamyiz': ('تَمْيِيزٌ', 'tamyīz', 'temyiz'), 'tawkid': ('تَوْكِيدٌ', 'tawkīd', "te'kid"), 'munada': ('مُنَادًى', 'munādā', 'münâdâ'),
    'mustathna': ('مُسْتَثْنًى', 'mustathnā', 'müstesnâ'),
    'noun': ('اسْمٌ', 'a noun', 'isim'), 'verb': ('فِعْلٌ', 'a verb', 'fiil'), 'particle': ('حَرْفٌ', 'a particle', 'harf'),
}
CASE_LBL = {'marfu': ('مَرْفُوعٌ', 'merfû'), 'mansub': ('مَنْصُوبٌ', 'mansûb'), 'majrur': ('مَجْرُورٌ', 'mecrûr'), 'majzum': ('مَجْزُومٌ', 'meczûm'),
            'mabni': ('مَبْنِيٌّ', 'mebnî')}
BAB_LBL = {1: ('nasara', 'نَصَرَ يَنْصُرُ', 'a–u'), 2: ('daraba', 'ضَرَبَ يَضْرِبُ', 'a–i'), 3: ('fataha', 'فَتَحَ يَفْتَحُ', 'a–a'),
           4: ('semia', 'سَمِعَ يَسْمَعُ', 'i–a'), 5: ('keruma', 'كَرُمَ يَكْرُمُ', 'u–u'), 6: ('hasibe', 'حَسِبَ يَحْسِبُ', 'i–i')}
BAB_KEY = {'nasara': 1, 'daraba': 2, 'fataha': 3, 'samia': 4, 'karuma': 5, 'hasiba': 6}
FORMS = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X']
FORM_WAZN = {'I': 'فَعَلَ', 'II': 'فَعَّلَ', 'III': 'فَاعَلَ', 'IV': 'أَفْعَلَ', 'V': 'تَفَعَّلَ', 'VI': 'تَفَاعَلَ', 'VII': 'اِنْفَعَلَ', 'VIII': 'اِفْتَعَلَ',
             'IX': 'اِفْعَلَّ', 'X': 'اِسْتَفْعَلَ'}
TENSE_LBL = {'mazi': 'mâzî', 'mudari': 'muzâri', 'amr': 'emir'}
MOOD_LBL = {'marfu': 'merfû', 'mansub': 'mansûb', 'majzum': 'meczûm'}
VOICE_LBL = {'maruf': "ma'lûm", 'majhul': 'meçhûl'}
SIGHA_LBL = ['gâib (o, eril)', 'gâibân (o ikisi, eril)', 'gâibûn (onlar, eril)', 'gâibe (o, dişil)', 'gâibetân (o ikisi, dişil)', 'gâibât (onlar, dişil)',
             'muhâtab (sen)', 'muhâtabân (ikiniz)', 'muhâtabûn (siz)', 'muhâtabe (sen, dişil)', 'muhâtabetân (ikiniz, dişil)', 'muhâtabât (siz, dişil)',
             'mütekellim vahde (ben)', "mütekellim maa'l-gayr (biz)"]
TIER_TR = {'certain': 'kesin', 'likely': 'muhtemel', 'open': 'açık', '': '—'}
COARSE = {'fail': 'fail', 'naib': 'fail', 'maful': 'maful', 'mutlaq': 'maful', 'lah': 'maful', 'maah': 'maful', 'mustathna': 'maful', 'munada': 'maful',
          'mubtada': 'mubtada', 'ismKana': 'mubtada', 'ismInna': 'mubtada', 'khabar': 'khabar', 'khabarKana': 'khabar', 'khabarInna': 'khabar',
          'mudafIlayh': 'mudaf', 'hal': 'hal', 'tamyiz': 'hal', 'zarf': 'hal', 'nat': 'tabi', 'atf': 'tabi', 'badal': 'tabi', 'tawkid': 'tabi', 'majrur': 'jarr'}
# the role classes onto IrabModel's eight, as RoleEngine labels its training rows (fail maful mubtada khabar mudaf hal tabi jarr)

# ---- text ------------------------------------------------------------------------------------------------------------------------
MARKS = re.compile('[ً-ْٰ]')
def nfc(s): return unicodedata.normalize('NFC', str(s or ''))
def bare(s): return MARKS.sub('', nfc(s))
def fold(s):
    """the letters only, the hamza's seat and the alif maqṣūra folded — for reading a typed answer, never for judging vowels"""
    s = bare(s).replace('ـ', '')
    s = re.sub('[أإآٱ]', 'ا', s).replace('ى', 'ي').replace('ة', 'ه')
    return re.sub('[^ء-ي]', '', s)
def latin(s):
    s = nfc(s).lower().replace('ı', 'i').replace('İ', 'i')
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')
    return re.sub("[^a-z0-9]", '', s)
def vnorm(w):
    """a vowelled word as the judge reads it: tatweel off, alif waṣla a plain alif, the sukūn optional, the dagger alif a fatḥa, ً before its alif"""
    s = nfc(w).replace('ـ', '').replace('ٱ', 'ا').replace('ْ', '')
    s = re.sub('[^ء-يً-ّٰ]', '', s)
    s = s.replace('اً', 'ًا').replace('ٰ', 'َ')
    return nfc(s)
def units(w):
    out = []
    for ch in vnorm(w):
        if MARKS.match(ch):
            if out: out[-1][1] += ch
        else: out.append([ch, ''])
    return out
def judge(exp, got):
    """tools/typed_gauge.js's judge: the letters unchanged, every mark the expected word writes on the same letter, and the LAST letter
    carrying exactly the expected marks — so a correction may write only the vowels that matter, but always its ending"""
    a, b = units(exp), units(got)
    if [x[0] for x in a] != [x[0] for x in b]: return False
    for i, (l, m) in enumerate(a):
        last = i == len(a) - 1
        if (m or last) and sorted(m) != sorted(b[i][1]): return False
    return True
def ending(w):
    u = units(w)
    return u[-1][1] if u else ''

# ---- the owner's answers, read ---------------------------------------------------------------------------------------------------
ROLE_RE = [  # Yaqin369.ROLE (the reader of a composed line), on harakāt-free text
    ('naib', r'نائب (عن )?(ال)?فاعل'), ('mutlaq', r'مفعول مطلق|نائب عن المفعول المطلق|نائب عن المصدر'), ('lah', r'مفعول (لاجله|له)(?![ا-ي])'),
    ('maah', r'مفعول معه'), ('maful', r'مفعول (به|اول|ثان)|^مفعول$'), ('zarf', r'ظرف|مفعول فيه'),
    ('ismKana', r'اسم «?(كان|ليس|صار|يكون|تكون|كانت|كانوا|اصبح|امسي|اضحي|ظل|بات|ما زال|لا يزال|ما دام|زال|يزال|دام)»?(?![ا-ي])'),
    ('ismInna', r'اسم «?(ان|لكن|كان|لعل|ليت)»?(?![ا-ي])|اسم «?لا»? النافيه للجنس'),
    ('khabarKana', r'خبر «?(كان|ليس|صار|يكون|تكون|كانت|كانوا|اصبح|امسي|اضحي|ظل|بات|ما زال|لا يزال|ما دام|زال|يزال|دام)»?(?![ا-ي])'),
    ('khabarInna', r'خبر «?(ان|لكن|لعل|ليت|لا)»?(?![ا-ي])'),
    ('mubtada', r'مبتدا'), ('khabar', r'(^|[ ،؛«])خبر(?![ا-ي])'), ('fail', r'(^|[ ،؛«])فاعل(?![ا-ي])'),
    ('mudafIlayh', r'مضاف اليه'), ('nat', r'(^|[ ،؛])(نعت|صفه)(?![ا-ي])'), ('atf', r'معطوف(?!ه)'), ('badal', r'(^|[ ،؛])بدل(?![ا-ي])'),
    ('hal', r'(^|[ ،؛])حال(?![ا-ي])'), ('tamyiz', r'تمييز'), ('tawkid', r'(^|[ ،؛])توكيد(?![ا-ي])'), ('munada', r'(^|[ ،؛])منادي'),
    ('mustathna', r'(^|[ ،؛])مستثني(?! منه)'), ('majrur', r'(^|[ ،؛])(اسم )?مجرور'),
    ('verb', r'^فعل'), ('particle', r'^(حرف|اداه)'), ('noun', r'^اسم$'),
]
ROLE_TR = {  # Turkish / transliterated spellings, read through latin()
    'fail': 'fail fa il faail ozne', 'naib': 'naibifail naibfail naibulfail naibulfail', 'maful': 'mefulunbih mefulbih meful mefulbihi nesne mafulbihi maful',
    'mutlaq': 'mefulimutlak mefulmutlak mafulmutlaq', 'lah': 'mefulunlieclih mefullieclih mefulleh mefullehu mafulliajlih', 'maah': 'mefulunmaah mefulmaah mafulmaah',
    'zarf': 'zarf mefulfih mefulunfih', 'mubtada': 'mubteda mubtedaa mubtada', 'khabar': 'haber khabar',
    'ismKana': 'kaneninismi ismikane ismkana ismikana', 'khabarKana': 'kaneninhaberi haberikane khabarkana',
    'ismInna': 'inneninismi ismiinne isminna', 'khabarInna': 'inneninhaberi haberiinne khabarinna',
    'mudafIlayh': 'muzafunileyh muzafileyh muzafunileyhi mudafilayh', 'majrur': 'mecrur harficerlemecrur majrur mecrurbiharficer',
    'nat': 'nat naat sifat naatt', 'atf': 'matuf mathuf atf', 'badal': 'bedel badal', 'hal': 'hal', 'tamyiz': 'temyiz tamyiz', 'tawkid': 'tekid tekit tawkid',
    'munada': 'munada', 'mustathna': 'mustesna mustathna', 'verb': 'fiil verb', 'particle': 'harf particle edat', 'noun': 'isim noun',
}
_TR_ALIAS = {a: k for k, v in ROLE_TR.items() for a in v.split()}
for k, v in ROLE_LBL.items():
    _TR_ALIAS.setdefault(latin(v[2]), k); _TR_ALIAS.setdefault(latin(v[1]), k); _TR_ALIAS.setdefault(latin(k), k)
VOID = '—'   # «—» in a verb column: «this word is not a verb — the engine's verb fields are void»; in the bāb column alone: «no bāb»
def is_dash(s):
    t = nfc(s).strip()
    return bool(t) and (t[0] in '—–-' and not re.search('[a-zA-Z0-9]', t[:2])) or t.startswith('(boş')
KANA = 'كان|ليس|صار|يكون|تكون|كانت|كانوا|اصبح|امسي|اضحي|ظل|بات|ما زال|لا يزال|ما دام|زال|يزال|دام'
INNA = 'ان|لكن|كان|لعل|ليت'
def _role_ar(s):
    b = re.sub('[أإآٱ]', 'ا', bare(s)).replace('ى', 'ي').replace('ة', 'ه').replace('.', ' ').strip()
    best, at = None, 10 ** 9
    for k, rx in ROLE_RE:
        m = re.search(rx, b)
        if m and m.start() < at: best, at = k, m.start()
    return best
def _role_tr(s):
    t = latin(s)
    if not t: return None
    if t in _TR_ALIAS: return _TR_ALIAS[t]
    for a in sorted(_TR_ALIAS, key=len, reverse=True):   # «mef'ûlün bih (nesne)», «fâil, merfû»
        if len(a) >= 3 and t.startswith(a): return _TR_ALIAS[a]
    return None
def read_role(s):
    """a role as the owner writes it: the sheet's own drop-down value («fiil · فِعْلٌ», «mef'ûlün bih · مَفْعُولٌ بِهِ» — the Turkish half is
    read first, then the Arabic), Turkish or Arabic alone, or «<a governor>'nin haberi / ismi» («ليس'nin haberi», «kâne'nin ismi»)"""
    s = nfc(s).strip()
    if not s or is_dash(s): return None
    m = re.match("^\\s*([\u0621-\u064a\u064b-\u0652 ]+?)\\s*['’]?\\s*n[iı]n\\s+(haber|ism)", s)
    if m:
        g = re.sub('[أإآٱ]', 'ا', bare(m.group(1))).replace('ى', 'ي').strip(); ism = m.group(2) == 'ism'
        if re.fullmatch(KANA, g): return 'ismKana' if ism else 'khabarKana'
        if re.fullmatch(INNA, g): return 'ismInna' if ism else 'khabarInna'
        if g == 'لا': return 'ismInna' if ism else 'khabarInna'
    parts = [p.strip() for p in s.split('·') if p.strip()]
    for p in parts:   # the Turkish half first (the sheet's drop-down puts it first), then each Arabic half
        if not re.search('[ء-ي]', p):
            r = _role_tr(p)
            if r: return r
    for p in parts:
        if re.search('[ء-ي]', p):
            r = _role_ar(p)
            if r: return r
    if re.search('[ء-ي]', s): return _role_ar(s) or _role_tr(re.sub('[ء-ي]', '', s))
    return _role_tr(s)
def read_case(s):
    t = latin(s); b = re.sub('[أإآ]', 'ا', bare(s))
    mah = None
    m = re.search('في محل (رفع|نصب|جر|جزم)', b)
    if m: mah = {'رفع': 'marfu', 'نصب': 'mansub', 'جر': 'majrur', 'جزم': 'majzum'}[m.group(1)]
    CS = (('marfu', ('merfu', 'marfu', 'raf', 'ref'), 'مرفوع'), ('mansub', ('mansub', 'nasb'), 'منصوب'), ('majrur', ('mecrur', 'majrur', 'jarr', 'cer'), 'مجرور'),
          ('majzum', ('meczum', 'majzum', 'jazm', 'cezm'), 'مجزوم'))
    if t.startswith('mahall'):
        rest = re.sub('^mahall(en|i)?', '', t)
        for c, ks, ar in CS:
            if any(rest.startswith(x) for x in ks): mah = c
    if 'mahalsiz' in t or 'mahalli yok' in s or 'لا محل' in b: return 'mabni:-'   # built, and no seat at all
    if 'مبني' in b or t.startswith('mebni') or t.startswith('mabni'): return 'mabni:' + mah if mah else 'mabni'
    if mah: return 'mabni:' + mah
    for c, ks, ar in CS:
        if ar in b or any(t.startswith(x) for x in ks): return c
    return None
CASE_AR = (('مرفوع', 'marfu'), ('منصوب', 'mansub'), ('مجرور', 'majrur'), ('مجزوم', 'majzum'), ('مبني', 'mabni'))
def case_of_line(ar, cls=''):
    """the case / mood / built state an iʿrāb line names (tools/owner_sentences.js's caseOf). For a VERB only its own clause is read: the line
    goes on to its attached subject pronoun («…، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ رَفْعٍ فَاعِلٌ») and to its sentence («وَالْجُمْلَةُ … فِي مَحَلِّ
    جَرٍّ»), whose seats are not the verb's own; «فِي مَحَلِّ جَزْمٍ فِعْلُ الشَّرْطِ» right after the verb's state is its own"""
    b = re.sub('[أإآٱ]', 'ا', bare(ar)).replace('ى', 'ي')
    if cls == 'verb':   # its own clause: the line's items up to the first that opens with «وَ» (وَالتَّاءُ…، وَالْفَاعِلُ…، وَالْجُمْلَةُ…)
        segs = [x.strip() for x in re.split('[،.]', b)]; keep = []
        for k, x in enumerate(segs):
            if k and x.startswith('و'): break
            keep.append(x)
        b = '، '.join(keep)
    best, at = None, 10 ** 9
    for w, v in CASE_AR:
        i = b.find(w)
        if 0 <= i < at: best, at = v, i
    m = re.search('في محل (رفع|نصب|جر|جزم)', b)
    if best == 'mabni' and m: best = 'mabni:' + {'رفع': 'marfu', 'نصب': 'mansub', 'جر': 'majrur', 'جزم': 'majzum'}[m.group(1)]
    return best or ''
def same_case(eng, gold):
    if not eng or not gold: return None
    if gold == 'mabni:-': return eng == 'mabni'
    if gold == 'mabni': return eng.startswith('mabni')
    if eng.startswith('mabni:') and not gold.startswith('mabni'): return eng[6:] == gold   # the owner wrote the seat's case for a built word
    return eng == gold
def read_bab(s):
    s = nfc(s).strip(); t = latin(s)
    m = re.match(r'^\s*([1-6١-٦])\b', s)
    if m: return int(m.group(1).translate(str.maketrans('١٢٣٤٥٦', '123456')))
    for k, n in (('nasara', 1), ('nasr', 1), ('daraba', 2), ('darb', 2), ('fataha', 3), ('feth', 3), ('semia', 4), ('samia', 4), ('semi', 4), ('keruma', 5), ('karuma', 5), ('kerum', 5), ('hasibe', 6), ('hasiba', 6), ('hasib', 6)):
        if t.startswith(k): return n
    b = fold(s)
    for k, n in (('نصر', 1), ('ضرب', 2), ('فتح', 3), ('سمع', 4), ('كرم', 5), ('حسب', 6)):
        if k in b: return n
    pat = {'فَعَلَ يَفْعُلُ': 1, 'فَعَلَ يَفْعِلُ': 2, 'فَعَلَ يَفْعَلُ': 3, 'فَعِلَ يَفْعَلُ': 4, 'فَعُلَ يَفْعُلُ': 5, 'فَعِلَ يَفْعِلُ': 6}
    return pat.get(' '.join(nfc(s).split()[:2]))   # a typed pair «فَعِلَ يَفْعَلُ»
def read_form(s):
    s = nfc(s).strip(); u = s.upper().replace(' ', '')
    m = re.match(r'^(X|IX|VIII|VII|VI|V|IV|III|II|I)(\b|\W|$)', u)
    if m: return m.group(1)
    m = re.match(r'^\s*(10|[1-9]|١٠|[١-٩])\b', s)
    if m: return FORMS[int(m.group(1).translate(str.maketrans('١٢٣٤٥٦٧٨٩٠', '1234567890'))) - 1]
    t = latin(s)
    for k, f in (('mucerred', 'I'), ('sulasimucerred', 'I'), ('tefil', 'II'), ('mufaale', 'III'), ('ifal', 'IV'), ('tefaul', 'VI'), ('tefaal', 'V'), ('infial', 'VII'), ('iftial', 'VIII'), ('ifilal', 'IX'), ('istifal', 'X')):
        if t.startswith(k): return f
    b = re.sub('[أإآٱ]', 'ا', bare(s)).split()
    if b:
        w = b[0]; sh = 'ّ' in nfc(s).split()[0]
        table = [('استفعل', 'X'), ('افتعل', 'VIII'), ('انفعل', 'VII'), ('تفاعل', 'VI'), ('تفعل', 'V'), ('فاعل', 'III'), ('افعل', 'IX' if sh else 'IV'), ('فعل', 'II' if sh else 'I')]
        for k, f in table:
            if w == k: return f
    return None
def read_tense(s):
    t = latin(s); b = fold(s)
    tense = 'mazi' if (t.startswith('mazi') or t.startswith('madi') or 'gecmis' in t or t.startswith('past') or 'ماض' in b or 'ماضي' in b) else \
            'mudari' if (t.startswith('muzari') or t.startswith('mudari') or t.startswith('present') or 'مضارع' in b) else \
            'amr' if (t.startswith('emir') or t.startswith('amr') or t.startswith('imperative') or 'امر' in b) else None
    mood = 'majzum' if ('meczum' in t or 'majzum' in t or 'مجزوم' in b) else 'mansub' if ('mansub' in t or 'منصوب' in b) else 'marfu' if ('merfu' in t or 'marfu' in t or 'مرفوع' in b) else None
    if 'mechul' in t or 'majhul' in t or 'مجهول' in b: voice = 'majhul'
    elif 'malum' in t or 'maruf' in t or 'معلوم' in b: voice = 'maruf'
    else: voice = None
    return tense, mood, voice
def read_voice(s):
    t = latin(s); b = fold(s)
    if 'mechul' in t or 'majhul' in t or t.startswith('pass') or 'مجهول' in b: return 'majhul'
    if 'malum' in t or 'maruf' in t or t.startswith('act') or 'معلوم' in b or 'معروف' in b: return 'maruf'
    return None
def read_sigha(s):
    s = nfc(s).strip()
    m = re.match(r'^\s*(1[0-4]|[1-9]|١[٠-٤]|[١-٩])\b', s)
    if m: return int(m.group(1).translate(str.maketrans('١٢٣٤٥٦٧٨٩٠', '1234567890')))
    t = latin(s)
    for i, lbl in sorted(enumerate(SIGHA_LBL), key=lambda x: -len(latin(x[1].split(' (')[0]))):
        if t.startswith(latin(lbl.split(' (')[0])): return i + 1
    return None
def root_key(r):
    """a root's letters, its hamza on any seat one letter — «ق و ل», «قول», «ق-و-ل» are one root"""
    b = re.sub('[^ء-ي]', '', bare(r or '')).replace('ى', 'ي')
    return re.sub('[أإآؤئ]', 'ء', b) or None

# ---- (v372-RUL) the gold's own codes and the statuses that say how a field was decided ---------------------------------------------
# A gold word (content/eval/owner_sentences.jsonl) keeps vowelled / role / case on the word and root / form / bab / tense / mood / voice /
# sigha under «verb»; «status» names, per field, how its value was decided. The owner's rulings on a second check (tools/owner_rulings_apply.py)
# add: «ruled (owner DATE): M|S|K|written» (· follows ROW, where a blank row is carried by the ruling of the row it depends on), «either
# (owner DATE)» (the gold is his preferred reading; the word's «alts» holds the others he allows), «misprint (owner DATE)» (the source's word
# is a misprint: the word's «misprint» holds the right reading; the field is no label), «owner to clarify» (his rulings disagree: held),
# «unruled (second check C|D|E)» (a row he left blank: C keeps the value it has, D / E stay held).
FIELD_TR = {'hareke': 'vowelled', 'görev': 'role', 'hal': 'case', 'kök': 'root', 'bâb': 'bab', 'form': 'form', 'zaman': 'tense',
            "ma'lûm-meçhûl": 'voice', 'voice': 'voice', 'sîga': 'sigha'}
VERB_KEYS = ('root', 'form', 'bab', 'tense', 'mood', 'voice', 'sigha')
GOLD_KEY = {'v_gold': 'vowelled', 'role_gold': 'role', 'case_gold': 'case', 'root_gold': 'root', 'bab_gold': 'bab', 'form_gold': 'form',
            'tense_gold': 'tense', 'voice_gold': 'voice', 'sigha_gold': 'sigha'}
NO_VALUE = '∅'   # in «alts»: the field may have no value at all (a particle reading of a word the gold gives a case)
def gold_get(w, k): return (w.get('verb') or {}).get(k) if k in VERB_KEYS else w.get(k)
DASH_ST = 'dash'   # (v380) «—» in the case column: he names no case. No answer the scorer can judge and NO agreement with the engine: a blank cell is «confirmed», a dash never is
DASH_CASE = DASH_ST + ' (the owner wrote «—»: no case named, not scored)'
def unscored(status):
    """a field that is in no figure: held for a ruling, a misprint of the source, a ruling the owner is asked to clarify, a blank D / E row, a dash for a case"""
    s = str(status or '')
    return s.startswith(('held', 'misprint', 'owner to clarify', 'unruled (second check D', 'unruled (second check E', 'unreviewed', DASH_ST))
def not_a_label(status):
    """a field no training row may take a label from: every unscored field, and a blank C row (the second checker's answer the owner has
    not confirmed — scored as before, never learned from)"""
    return unscored(status) or str(status or '').startswith('unruled (second check C')
def answer_of(k, v, mood=None):
    """a gold code written as the owner's sheet writes it — what the readers above read back to the same code (the selftest proves it)"""
    if v in (None, ''): return ''
    if k == 'vowelled' or k == 'root': return str(v)
    if k == 'role': return ROLE_LBL[v][2] if v in ROLE_LBL else str(v)
    if k == 'case':
        if v == 'mabni:-': return 'mahalsiz'
        if v.startswith('mabni:'): return 'mahallen ' + MOOD_LBL.get(v[6:], CASE_LBL.get(v[6:], ('', v[6:]))[1])
        return CASE_LBL[v][1] if v in CASE_LBL else str(v)
    if k == 'bab': return VOID if v == VOID else str(v)
    if k == 'form': return str(v)
    if k == 'tense': return TENSE_LBL.get(v, str(v)) + (' · ' + MOOD_LBL[mood] if mood in MOOD_LBL and v == 'mudari' else '')
    if k == 'voice': return VOICE_LBL.get(v, str(v))
    if k == 'sigha': return str(v)
    return str(v)

# ---- the columns -------------------------------------------------------------------------------------------------------------------
# key, header (Turkish · English), width, kind: id / eng / tier / gold / info / note
COLS = [
    ('sn', 'No', 5, 'id'), ('wi', '#', 4, 'id'), ('done', '✎ Bitti (x)', 7, 'done'), ('typed', 'Yazılan · typed', 14, 'ar'),
    ('v_eng', 'Harekeli (motor) · engine vowels', 16, 'ar'), ('v_tier', 'Kesin mi? · sure?', 10, 'tier'), ('v_alts', 'Diğer harekeler · offered', 18, 'ar'),
    ('v_gold', '✎ Doğru hareke · correct vowels', 16, 'gold-ar'),
    ('irab_ar', "İ'rab (motor) · engine i'rab", 46, 'ar'), ('irab_tr', "İ'rab (Türkçe)", 30, 'info'),
    ('role_eng', 'Görev (motor) · role', 18, 'info'), ('role_tier', 'Görev kesin mi? · sure?', 18, 'tier'), ('role_gold', '✎ Doğru görev · correct role', 16, 'gold'),
    ('case_eng', 'Hal · case/mood', 14, 'info'), ('case_gold', '✎ Doğru hal', 12, 'gold'),
    ('root_eng', 'Fiil kökü · root', 10, 'ar'), ('root_gold', '✎ Doğru kök', 10, 'gold-ar'),
    ('bab_eng', 'Bâb (motor)', 20, 'info'), ('bab_gold', '✎ Doğru bâb', 12, 'gold'),
    ('form_eng', 'Form (I–X)', 12, 'info'), ('form_gold', '✎ Doğru form', 10, 'gold'),
    ('tense_eng', 'Zaman · kip', 16, 'info'), ('tense_gold', '✎ Doğru zaman', 12, 'gold'),
    ('voice_eng', "Ma'lûm / meçhûl", 11, 'info'), ('voice_gold', '✎ Doğru', 9, 'gold'),
    ('sigha_eng', 'Sîga', 20, 'info'), ('sigha_gold', '✎ Doğru sîga (1–14)', 12, 'gold'),
    ('conj_eng', 'Tasrîf lab', 18, 'info'), ('why', 'Neden? (motor)', 30, 'info'), ('ml', 'Model ipucu 🧠 (hint)', 22, 'info'),
    ('note', '✎ Not', 24, 'note'), ('rid', 'Kayıt · id', 10, 'info'), ('split', 'Bölüm · split', 7, 'info'), ('seg', 'Parça · piece', 6, 'info'), ('key', '_key', 6, 'key'),
]
COLKEYS = [c[0] for c in COLS]
GOLD_OF = {'v_gold': 'vowel', 'role_gold': 'role', 'case_gold': 'case', 'root_gold': 'root', 'bab_gold': 'bab', 'form_gold': 'form', 'tense_gold': 'tense',
           'voice_gold': 'voice', 'sigha_gold': 'sigha'}
LISTS = {
    'role_gold': [f'{v[2]} · {v[0]}' for k, v in ROLE_LBL.items()],
    'case_gold': [f'{v[1]} · {v[0]}' for v in CASE_LBL.values()] + ['mahallen merfû', 'mahallen mansûb', 'mahallen mecrûr', 'mahallen meczûm'],
    'bab_gold': [f'{n} · {v[0]} · {v[1]}' for n, v in BAB_LBL.items()],
    'form_gold': [f'{f} · {FORM_WAZN[f]}' for f in FORMS],
    'tense_gold': ['mâzî', 'muzâri · merfû', 'muzâri · mansûb', 'muzâri · meczûm', 'emir'],
    'voice_gold': ["ma'lûm", 'meçhûl'],
    'sigha_gold': [f'{i + 1} · {s}' for i, s in enumerate(SIGHA_LBL)],
}

def bab_text(n): return f'{n} · {BAB_LBL[n][0]} · {BAB_LBL[n][1]}' if n in BAB_LBL else ''
def role_text(r):
    if not r: return '—'
    v = ROLE_LBL.get(r)
    return f'{v[0]} · {v[2]}' if v else r
def case_text(c, sign=''):
    if not c: return ''
    if c == 'mabni:-': return 'mebnî · mahalsiz'
    if c.startswith('mabni:'): return f'mebnî · mahallen {CASE_LBL[c[6:]][1]}'
    return CASE_LBL[c][1] + (f' · {sign}' if sign else '')

def word_cells(s, w, mode):
    """the engine's half of one word's row: {column key: value} and the tiers for colouring"""
    z = w.get('zabt') or {}; ir = w.get('irab') or {}; V = w.get('verb'); ml = w.get('ml') or {}
    c = {'sn': s['n'], 'wi': w['i'], 'typed': w['typed'], 'key': f"{s['n']}:{w['i']}", 'rid': s.get('id', ''), 'split': s.get('split', ''), 'seg': w.get('seg', '')}
    c['v_eng'] = z.get('out', ''); c['v_tier'] = TIER_TR.get(z.get('tier', ''), z.get('tier', '')); c['v_alts'] = ' · '.join(z.get('alts') or [])
    if ir:
        c['irab_ar'] = ir.get('ar', ''); c['irab_tr'] = ir.get('tr', '')
        c['role_eng'] = role_text(ir.get('role')) + (' (?)' if ir.get('hedged') else '')
        alts = [ROLE_LBL[a['role']][2] + (f" %{a['pct']}" if a.get('pct') else '') for a in (ir.get('alts') or []) if a.get('role') in ROLE_LBL]
        c['role_tier'] = TIER_TR.get(ir.get('tier', ''), ir.get('tier', '')) + (' — veya: ' + ', '.join(alts) if alts else '')
        c['case_eng'] = case_text(case_of_line(ir.get('ar', ''), ir.get('cls', '')) if ir.get('ar') else ir.get('case', ''), '')
        n = ir.get('neden') or {}
        c['why'] = (n.get('one') or '') + (' — ' + ' '.join(n.get('steps') or [])[:400] if n.get('steps') else '')
    hints = []
    if ml.get('irab'): hints.append('IrabModel: ' + ', '.join(f"{m['r']} %{m['pct']}" for m in ml['irab']['top']))
    if ml.get('bab'): hints.append('BabModel: ' + ', '.join(f"{m['no']} {m['bab']} %{m['p']}" for m in ml['bab']['top']))
    c['ml'] = ' | '.join(hints)
    if V:
        F = V.get('finder') or {}
        c['root_eng'] = V.get('root', '') + (f" ({TIER_TR.get(F.get('tier', ''), '')})" if F.get('tier') else '')
        c['bab_eng'] = (bab_text(V.get('babNo')) if V.get('babNo') else (V.get('bab') or '—')) + (f" [{V.get('babBy')}]" if V.get('babBy') and V.get('babNo') else '')
        c['form_eng'] = (V.get('form') or '') + (f" · {FORM_WAZN.get(V.get('form'), '')}" if V.get('form') in FORM_WAZN else '')
        c['tense_eng'] = ' · '.join(x for x in [TENSE_LBL.get(V.get('tense'), V.get('tense') or ''), MOOD_LBL.get(V.get('mood'), '') if V.get('tense') == 'mudari' else ''] if x)
        c['voice_eng'] = VOICE_LBL.get(V.get('voice'), '')
        c['sigha_eng'] = f"{V['sigha']} · {SIGHA_LBL[V['sigha'] - 1]}" if V.get('sigha') and 1 <= V['sigha'] <= 14 else (V.get('sighaTr') or '')
        cj = V.get('conj') or {}
        if cj: c['conj_eng'] = {'exact': 'çizdi ✓', 'mood': 'çizdi (başka kip) ✓', 'no': 'çizmedi ✗'}.get(cj.get('drawn'), '') + f" · bâb {TIER_TR.get(cj.get('tier', ''), cj.get('tier', ''))}"
    return c, {'v_tier': z.get('tier', ''), 'role_tier': (ir or {}).get('tier', '')}

# ---- (v372-RUL) the FOCUSED sheet: only what needs his eye, the certain rest one grey line a sentence ----------------------------
FOCUS_SEED = 'v372-focus'
FOCUS_MODES = ('tiers', 'open')
def focus_plan(doc, mode='tiers', seed=FOCUS_SEED, rate=0.08):
    """marks every word w['shown'] = True / False and w['focusWhy'] = [reasons]; doc['focus'] = the plan. A word is SHOWN when
      · its role tier — or its vowelling tier, unless he typed the word with its ending (his own vowels are his answer) — is not certain
        (mode «tiers»: likely or open; mode «open»: open only — «likely» is about 3 % wrong on set 1, «open» about a third);
      · the engines' role and the role model's top choice disagree (IrabModel's coarse class);
      · it is a verb whose root finder is not certain (its root / bāb / form / tense / voice / ṣīgha rows with it);
      · it falls in the seeded SAMPLE of the rest (sha1(seed|record|word) < rate; at least one a sentence where it has any), so the
        precision of what is not shown is still measured on his gold.
    The rest is one grey line a sentence («kesin — değiştirmezseniz kabul»): editable, but NOT gold unless he writes there — the scorer
    counts such a word as unreviewed, never as confirmed."""
    assert mode in FOCUS_MODES, mode
    bad = ('likely', 'open') if mode == 'tiers' else ('open',)
    n = {'shown': 0, 'hidden': 0, 'sample': 0}
    for s in doc['sentences']:
        rest = []
        for w in s['words']:
            z = w.get('zabt') or {}; ir = w.get('irab') or {}; V = w.get('verb'); ml = (w.get('ml') or {}).get('irab'); why = []
            rt = ir.get('tier') or 'open'; vt = z.get('tier') or 'open'
            if not ir or rt in bad: why.append('role ' + rt)
            if not (MARKS.search(w['typed']) and ending(w['typed'])) and vt in bad: why.append('vowel ' + vt)
            if ml and COARSE.get(ir.get('role')) and COARSE[ir['role']] != ml['top'][0]['r']: why.append('model disagrees')
            if V and ((V.get('finder') or {}).get('tier') or 'open') != 'certain': why.append('verb finder ' + ((V.get('finder') or {}).get('tier') or 'none'))
            w['focusWhy'] = why; w['shown'] = bool(why)
            if not why: rest.append((int(hashlib.sha1(f"{seed}|{s.get('id') or s['n']}|{w['i']}".encode()).hexdigest(), 16) / 16 ** 40, w))
        pick = [w for h, w in rest if h < rate] or ([min(rest, key=lambda x: x[0])[1]] if rest else [])
        for w in pick: w['shown'] = True; w['focusWhy'] = ['sample']; n['sample'] += 1
        for w in s['words']: n['shown' if w['shown'] else 'hidden'] += 1
    doc['focus'] = {'mode': mode, 'seed': seed, 'rate': rate, **n}
    return n
COLLAPSED = 'kesin — değiştirmezseniz kabul'
def collapsed_words(s): return [w for w in s['words'] if w.get('shown') is False]
def read_collapsed(s, vals, warn):
    """his writing on a sentence's grey «certain» line → {word no: {column: answer}}. In any ✎ column: «#7 = answer» items separated by «;»
    (or one per line); in the vowel column a vowelled word alone is matched to the hidden word with the same letters"""
    hid = collapsed_words(s); out = {}
    for col, v in vals.items():
        if col not in GOLD_OF or not str(v or '').strip(): continue
        for item in re.split('[;؛\n]+', str(v)):
            item = item.strip()
            if not item: continue
            m = re.match(r'^#?\s*([0-9]+)\s*[=:]\s*(.+)$', item)
            if m: i, ans = int(m.group(1)), m.group(2).strip()
            else:
                hits = [w['i'] for w in hid if col == 'v_gold' and fold(w['typed']) == fold(item)]
                if len(hits) != 1: warn(f"{s['n']}: «{item}» on the certain line names no single hidden word — not read"); continue
                i, ans = hits[0], item
            if i not in {w['i'] for w in hid}: warn(f"{s['n']}: #{i} on the certain line is not one of its hidden words — not read"); continue
            out.setdefault(i, {})[col] = ans
    return out

INSTR = ("Bu tabloda gönderdiğiniz cümleler, uygulamanın kendi motorlarıyla (Zabt: harekeleme, Cümle: i'rab, Sarf: kök-bâb-sîga) "
         "harekesiz olarak okundu; her satır bir kelimedir, gri satır cümlenin kendisidir. Sizden istenen: motorun yanlış dediği yerde, "
         "yanındaki sarı «✎ Doğru …» sütununa doğrusunu yazmanız — kelimenin tamamını harekesiyle (sonu dahil), görevi Arapça ya da "
         "Türkçe (ör. «fâil», «mef'ûlün bih», «مُبْتَدَأٌ»), hali «merfû / mansûb / mecrûr / meczûm / mebnî», bâbı 1–6 ya da «nasara», "
         "formu I–X, sîgayı 1–14 (Emsile sırası) olarak. Motor doğruysa hücreyi BOŞ bırakın (boş = doğru); emin değilseniz «?» yazın. "
         "Açılır listeler yalnız kolaylık içindir, serbest de yazabilirsiniz. Bir cümleyi bitirince gri satırdaki «✎ Bitti» hücresine "
         "«x» koyun — yalnız işaretli cümleler sayılır (hiçbiri işaretli değilse hepsi sayılır). Söylemek istediğiniz her şey için «✎ Not» "
         "sütunu var. «Kesin mi?» sütunu motorun kendinden ne kadar emin olduğunu gösterir: yeşil «kesin», sarı «muhtemel», kırmızı «açık»; "
         "en çok, «kesin» denip yanlış olan yerler işimize yarar. 🧠 sütunu yapay öğrenme modellerinin tahminidir, yalnız ipucudur. "
         "Uzun ibareler motorlara noktalama yerlerinden parça parça verildi; tabloda kelimeler yine ibarenin sırasıyla, kendi kimliği "
         "(«Kayıt») ve sizin ayırdığınız bölümüyle («train / test») durur. Dosyayı Excel'de, Google E-Tablolar'da ya da telefonda düzenleyip aynı adla geri gönderin.")

INSTR_FOCUS = ("ODAKLI TABLO: yalnız motorun emin olmadığı kelimeler, fiil bilgisi kesin olmayan fiiller ve kesin kelimelerden küçük bir "
               "örneklem (yaklaşık %8) ayrı satır olarak gösterildi. Her cümlenin altındaki gri «kesin — değiştirmezseniz kabul» satırı geri kalan "
               "kesin kelimeleri (numarasıyla) toplar: doğruysa dokunmayın. Yanlış bir kelime görürseniz o satırın sarı sütununa «#7 = doğrusu» "
               "yazın (birden çoksa «;» ile ayırın); hareke sütununa harekeli kelimeyi yazmanız da yeter.")

def build(doc, out_path, focus=None):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
    from openpyxl.worksheet.datavalidation import DataValidation
    from openpyxl.utils import get_column_letter
    wb = Workbook()
    ins = wb.active; ins.title = 'Okuyun'
    ins['A1'] = 'Sahibin cümleleri — inceleme tablosu (v371-O)'; ins['A1'].font = Font(bold=True, size=14)
    ins['A3'] = INSTR; ins['A3'].alignment = Alignment(wrap_text=True, vertical='top'); ins.column_dimensions['A'].width = 100; ins.row_dimensions[3].height = 330
    n_s = len(doc['sentences']); n_w = sum(len(s['words']) for s in doc['sentences'])
    ins['A5'] = f"{n_s} cümle · {n_w} kelime · motorlar harekesiz metinle çalıştı ({doc.get('mode')}) · {doc.get('made', '')[:16]} UTC"
    ins['A6'] = 'English: one row per word; write the correct value in the yellow «✎» column only where the engine is wrong (empty = right, «?» = unsure); mark «x» in «✎ Bitti» when a sentence is done.'
    ins['A6'].alignment = Alignment(wrap_text=True); ins.row_dimensions[6].height = 45
    if focus:
        F = focus_plan(doc, **focus)
        ins['A8'] = INSTR_FOCUS + f" ({F['shown']} kelime gösterildi, {F['hidden']} kelime gri satırlarda; örneklem {F['sample']}.)"
        ins['A8'].alignment = Alignment(wrap_text=True, vertical='top'); ins.row_dimensions[8].height = 120
    ws = wb.create_sheet('Kelimeler'); wb.active = 1
    # one or two lines a row, whatever the cell holds (a tall row is a scroll on a phone): only the iʿrāb line wraps; a long cell reads on tap
    RTL = Alignment(horizontal='right', vertical='top', readingOrder=2, wrap_text=False); RTLW = Alignment(horizontal='right', vertical='top', readingOrder=2, wrap_text=True)
    LTR = Alignment(vertical='top', wrap_text=False)
    AR = Font(size=14); HEAD = Font(bold=True, size=10); SENT = Font(bold=True, size=14)
    fills = {'gold': PatternFill('solid', fgColor='FFF6C9'), 'sent': PatternFill('solid', fgColor='E4E4E4'), 'certain': PatternFill('solid', fgColor='D8F0D2'),
             'likely': PatternFill('solid', fgColor='FCE9C4'), 'open': PatternFill('solid', fgColor='F8D3CF'), 'head': PatternFill('solid', fgColor='C9D7EA'), 'none': PatternFill('solid', fgColor='F4F4F4')}
    thin = Border(bottom=Side(style='thin', color='BBBBBB'))
    for j, (k, h, wdt, kind) in enumerate(COLS, 1):
        c = ws.cell(row=1, column=j, value=h); c.font = HEAD; c.alignment = Alignment(wrap_text=True, vertical='center'); c.fill = fills['gold'] if kind.startswith('gold') or kind in ('note', 'done') else fills['head']
        ws.column_dimensions[get_column_letter(j)].width = wdt
    ws.row_dimensions[1].height = 42
    col = {k: j for j, (k, *_ ) in enumerate(COLS, 1)}
    r = 2
    for s in doc['sentences']:
        meta = ' · '.join(x for x in [s.get('id', ''), s.get('split', ''), (f"föy {s['foy']}" if s.get('foy') not in (None, '') else ''), (f"ibare {s['ibare']}" if s.get('ibare') not in (None, '') else ''), s.get('kaynak', '')] if x)
        raw = s.get('raw') or ' '.join(w['typed'] for w in s['words'])
        # the record's grey row: its id, the text as received (in the wide i'rab column, wrapped), where it comes from
        vals = {'sn': s['n'], 'typed': s.get('id') or '', 'irab_ar': raw, 'irab_tr': (meta + ' — ' if meta else '') + ' | '.join(dict.fromkeys(x for x in s.get('sentenceType', '').split(' | ') if x)),
                'key': f"{s['n']}:0", 'rid': s.get('id', ''), 'split': s.get('split', '')}
        for k, j in col.items():
            c = ws.cell(row=r, column=j, value=vals.get(k)); c.fill = fills['gold'] if k == 'done' else fills['sent']
            c.alignment = RTLW if k == 'irab_ar' else LTR
            if k == 'irab_ar': c.font = SENT
            if k == 'typed': c.font = Font(bold=True)
        ws.row_dimensions[r].height = max(30, 24 * (len(raw) // 38 + 1)); r += 1
        for w in s['words']:
            if w.get('shown') is False: continue   # (focus) one grey line below holds it
            vals, tiers = word_cells(s, w, doc.get('mode'))
            isverb = bool(w.get('verb'))
            for k, j in col.items():
                kind = COLS[j - 1][3]; c = ws.cell(row=r, column=j, value=vals.get(k)); c.border = thin
                c.alignment = RTLW if k == 'irab_ar' else RTL if kind in ('ar', 'gold-ar') else LTR
                if kind in ('ar', 'gold-ar') or k == 'irab_ar': c.font = AR
                if kind.startswith('gold') or kind == 'note': c.fill = fills['gold']
                if k in ('root_gold', 'bab_gold', 'form_gold', 'tense_gold', 'voice_gold', 'sigha_gold') and not isverb: c.fill = fills['none']
                if k == 'done': c.fill = fills['none']
                if k in tiers and tiers[k] in fills: c.fill = fills[tiers[k]]
            ws.row_dimensions[r].height = 40
            r += 1
        hid = collapsed_words(s)
        if hid:   # (focus) the certain rest: one grey line, its ✎ cells still open
            vals = {'sn': s['n'], 'typed': COLLAPSED, 'irab_ar': ' · '.join(f"#{w['i']} {(w.get('zabt') or {}).get('out') or w['typed']}" for w in hid),
                    'irab_tr': f'{len(hid)} kesin kelime — yanlış varsa sarı hücreye «#n = doğrusu»', 'key': f"{s['n']}:c", 'rid': s.get('id', ''), 'split': s.get('split', '')}
            for k, j in col.items():
                kind = COLS[j - 1][3]; c = ws.cell(row=r, column=j, value=vals.get(k)); c.border = thin
                c.fill = fills['gold'] if kind.startswith('gold') or kind == 'note' else fills['none']
                c.alignment = RTLW if k == 'irab_ar' else LTR
                if k == 'irab_ar': c.font = AR
            ws.row_dimensions[r].height = max(30, 24 * (len(vals['irab_ar']) // 60 + 1)); r += 1
    last = r - 1
    ws.freeze_panes = 'E2'
    ws.column_dimensions[get_column_letter(col['key'])].hidden = True
    ws.auto_filter.ref = f'A1:{get_column_letter(len(COLS))}{last}'
    # the drop-downs: a convenience only (free text is accepted)
    ls = wb.create_sheet('Listeler')
    for j, (k, items) in enumerate(LISTS.items(), 1):
        ls.cell(row=1, column=j, value=k)
        for i, it in enumerate(items, 2): ls.cell(row=i, column=j, value=it)
        L = get_column_letter(j)
        dv = DataValidation(type='list', formula1=f'=Listeler!${L}$2:${L}${len(items) + 1}', allow_blank=True, showErrorMessage=False, showDropDown=False)
        ws.add_data_validation(dv); dv.add(f'{get_column_letter(col[k])}2:{get_column_letter(col[k])}{last}')
    ls.sheet_state = 'hidden'
    # the analysis, so the returned file alone is enough for the scorer
    dsh = wb.create_sheet('_veri'); blob = json.dumps(doc, ensure_ascii=False, separators=(',', ':'))
    for i in range(0, len(blob), 30000): dsh.cell(row=i // 30000 + 1, column=1, value=blob[i:i + 30000])
    dsh.sheet_state = 'hidden'
    wb.save(out_path)
    return n_s, n_w

if __name__ == '__main__':
    # python3 tools/owner_sentences_sheet.py A.json OUT.xlsx [--focus [tiers|open]] [--rate 0.08] [--seed S]
    args = [a for a in sys.argv[1:]]
    if len(args) < 2: sys.exit(__doc__)
    focus = None
    if '--focus' in args:
        k = args.index('--focus'); m = args[k + 1] if k + 1 < len(args) and args[k + 1] in FOCUS_MODES else 'tiers'
        focus = {'mode': m}
        if '--rate' in args: focus['rate'] = float(args[args.index('--rate') + 1])
        if '--seed' in args: focus['seed'] = args[args.index('--seed') + 1]
    doc = json.load(open(args[0], encoding='utf-8'))
    n_s, n_w = build(doc, args[1], focus)
    F = doc.get('focus')
    print(f'  review sheet: {n_s} sentences, {n_w} words → {args[1]}' + (f" · FOCUS ({F['mode']}): {F['shown']} word rows shown ({F['sample']} of them the sample of the certain), {F['hidden']} words on {sum(1 for s in doc['sentences'] if collapsed_words(s))} grey «certain» lines" if F else ''))
