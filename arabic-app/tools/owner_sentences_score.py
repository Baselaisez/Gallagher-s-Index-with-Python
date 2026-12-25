#!/usr/bin/env python3
"""tools/owner_sentences_score.py — (v371-O) the owner's corrected REVIEW SHEET, read back: his gold, the engines' and models' scores,
and the errors clustered into a work order (which engine or model to fix, on which phenomenon, with the examples).

    python3 tools/owner_sentences_score.py SHEET.xlsx --out DIR
        [--jsonl content/eval/owner_sentences.jsonl]   where the owner's gold is written (default; records with the same id are replaced)
        [--source owner-2026-12-10]                    the records' source tag (the owner is a MAIN source: CLAUDE.md «Which source decides»)
        [--analysis DIR/owner_analysis.json]           only if the sheet lost its hidden «_veri» sheet
        [--no-jsonl]                                   score only
    python3 tools/owner_sentences_score.py --fill-from REF.txt SHEET.xlsx OUT.xlsx
        a STAND-IN revision for testing the loop: REF.txt holds the same sentences, in order, with their endings written
        (tools/typed_battery.txt's form: «~word» not judged); where the engine's word fails the typed gauge's judge the reference word is
        written into «✎ Doğru hareke», and where its written ending settles the case and the engine's case differs, into «✎ Doğru hal».
    python3 tools/owner_sentences_score.py --selftest
    python3 tools/owner_sentences_score.py --picture DIR/owner_analysis.json --out DIR     the FIRST error picture, before any gold: the
        engines' certainty, the words no lexicon knows, the verbs the Sarf path could not place, the words with no role, crashes, time

The sheet's rule: an EMPTY «✎» cell = the engine is right (confirmed by the owner), «?» = unsure (not scored), anything else = the
owner's answer. Only sentences marked in «✎ Bitti» are read (all of them, when none is marked). The owner's own vowels, where he typed
the sentence vowelled and left «✎ Doğru hareke» empty, are his answer for the vowelling.

Writes DIR/owner_score.txt (the report), DIR/owner_score.json, and the gold records (the owner's own split kept as given, «» when he gave
none; nothing enters a training set until the coordinator decides). THE TEST FIREWALL: errors on the owner's «test» records are counted
in every figure but never listed with their text (clusters, phenomena, the picture's lists) — nothing learned from them may feed a rule
or a training set.
"""
import argparse
import datetime
import json
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import owner_sentences_sheet as SH  # noqa: E402
from owner_sentences_sheet import (nfc, bare, judge, units, ending, read_role, read_case, same_case, read_bab, read_form, read_tense,  # noqa: E402
                                   read_voice, read_sigha, root_key, COARSE, ROLE_LBL, CASE_LBL, COLS, LISTS, VOID, is_dash, case_of_line, latin,
                                   GOLD_KEY, NO_VALUE, gold_get, unscored, answer_of)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENGINE = {
    'vowel': 'Zabt · DabtEngine (whole word)', 'ending': 'Zabt · DabtEngine (the last letter)', 'role': 'Jumla · SentenceAnalyzer + Murib (role)',
    'case': 'Jumla · Murib (case / mood)', 'root': 'Sarf · RootFinder (root)', 'form': 'Sarf · RootFinder (form I–X)', 'bab': 'Sarf · RootFinder / conjugation lab (bāb)',
    'tense': 'Jumla row · the verb cell (tense)', 'mood': 'Jumla row · the verb cell (mood)', 'voice': 'Jumla row · the verb cell (voice)',
    'sigha': 'Jumla row · the verb cell (ṣīgha)', 'conj': 'Sarf · conjugation generator (draws the form)',
    'ml_role': 'IrabModel — hint (top choice)', 'ml_bab': 'BabModel — hint (top choice)',
}
ORDER = list(ENGINE)

# ---- reading the sheet ----------------------------------------------------------------------------------------------------------
def load_sheet(path, analysis=None):
    from openpyxl import load_workbook
    wb = load_workbook(path, data_only=True)
    doc = None
    if '_veri' in wb.sheetnames:
        ds = wb['_veri']; blob = ''.join(str(r[0].value or '') for r in ds.iter_rows(min_col=1, max_col=1))
        if blob: doc = json.loads(blob)
    if doc is None:
        if not analysis: sys.exit('the sheet carries no «_veri» sheet: give --analysis DIR/owner_analysis.json')
        doc = json.load(open(analysis, encoding='utf-8'))
    ws = wb['Kelimeler'] if 'Kelimeler' in wb.sheetnames else wb.worksheets[min(1, len(wb.worksheets) - 1)]
    hdr = [str(c.value or '').strip() for c in ws[1]]
    by_head = {h: k for k, h, *_ in COLS}
    colk = {}
    for j, h in enumerate(hdr):
        if h in by_head: colk[j] = by_head[h]
        else:   # a header the owner retyped: its Turkish half
            for k, hh, *_ in COLS:
                if h and h.split('·')[0].strip() == hh.split('·')[0].strip(): colk[j] = k
    rows = {}; collapsed = {}
    done = set(); seen_sent = set()
    for row in ws.iter_rows(min_row=2, values_only=True):
        v = {colk[j]: row[j] for j in range(len(row)) if j in colk}
        key = str(v.get('key') or '').strip()
        if not key:
            sn, wi = v.get('sn'), v.get('wi')
            if sn in (None, ''): continue
            key = f'{int(sn)}:{int(wi) if wi not in (None, "") else 0}'
        if key.endswith(':c'):   # (v372-RUL, focus) a sentence's grey «certain» line: his writing there is read word by word below
            collapsed[int(key.split(':')[0])] = {k: ('' if x is None else str(x).strip()) for k, x in v.items()}; continue
        sn, wi = (int(x) for x in key.split(':'))
        if wi == 0:
            seen_sent.add(sn)
            if str(v.get('done') or '').strip(): done.add(sn)
            continue
        rows[(sn, wi)] = {k: ('' if x is None else str(x).strip()) for k, x in v.items()}
    doc['_certainLineWarnings'] = []
    for s in doc['sentences']:
        if s['n'] in collapsed:
            for i, cells in SH.read_collapsed(s, collapsed[s['n']], doc['_certainLineWarnings'].append).items():
                rows[(s['n'], i)] = dict(cells, _certainLine='x')
    return doc, rows, done, seen_sent

# ---- scoring -------------------------------------------------------------------------------------------------------------------------
def clitic_cands(w):
    """the owner's form of a verb less what is no part of the cell: a joined و / ف, لَ / لِ / سَ, an object pronoun (its marks optional:
    he may write only the vowels that matter)"""
    s = SH.vnorm(w); c = [s, re.sub('^[وف]َ?', '', s)]
    c += [re.sub('^(?:ل[َِ]?|سَ?)', '', x) for x in list(c)]
    for x in list(c):
        y = re.sub('(?:هُ?|هَ?ا|هُ?مْ?|هُ?مَ?ا|هُ?نَّ|كَ?|كِ|كُ?مْ?|كُ?مَ?ا|نِ?ي|نَ?ا|هِ|هِ?مْ?)$', '', x)
        if y != x and len(bare(y)) >= 3:
            c.append(y)
            if bare(y).endswith('و'): c.append(y + 'ا')   # نَصَرُونِي ← نَصَرُوا
    return list(dict.fromkeys(re.sub('^ا[َُِ]', 'ا', x) for x in c if bare(x)))

def phenomena(w, field, eng, gold):
    """what the word IS, and what kind of miss this is — an error can carry several"""
    t = []; z = w.get('zabt') or {}; ir = w.get('irab') or {}; V = w.get('verb') or {}
    b = bare(w.get('bare') or w.get('typed') or '')
    if field in ('vowel', 'ending'):
        a, g = units(gold), units(eng)
        if [x[0] for x in a] != [x[0] for x in g]: t.append('letters differ (hamza seat / alif / ى)')
        else:
            if ending(gold) != ending(eng): t.append('ending (iʿrāb mark)')
            if any(m and sorted(m) != sorted(g[i][1]) for i, (l, m) in enumerate(a[:-1])): t.append('stem vowels (ṣarf / lexicon)')
            if any('ّ' in m for l, m in a) and sum('ّ' in m for l, m in a) != sum('ّ' in m for l, m in g): t.append('shadda')   # only where the owner writes one
            if any(c in ending(gold) + ending(eng) for c in 'ًٌٍ') and ending(gold) != ending(eng): t.append('tanwīn')
    root = root_key(V.get('root') or ir.get('root') or '') or ''
    if re.search('[وي]', root) or (V and re.search('[اوىي]', b[1:])): t.append('weak letter (iʿlāl)')
    if re.search('[ءأإؤئآ]', b) or 'ء' in root: t.append('hamza')
    seg = ir.get('seg') or []
    if ir.get('enc') or (len(seg) > 1 and re.search('^(ه|ها|هم|هما|هن|ك|كم|كما|كن|ي|ني|نا)$', seg[-1] or '')): t.append('attached pronoun')
    if re.match('^[وفبلك]', b) and len(seg) > 1 and len(seg[0]) == 1: t.append('proclitic (و ف ب ل ك)')
    if re.match('^(و|ف|ب|ل|ك)?ال', b): t.append('the article ال')
    if re.search('(ان|ين|ون|ات)$', b) and len(b) > 4: t.append('dual / sound plural')
    if b.endswith('ة'): t.append('tāʾ marbūṭa')
    if len(root) == 3 and root[1] == root[2]: t.append('doubled root')
    cls = ir.get('cls') or ('verb' if V else '')
    if cls: t.append('POS: ' + cls)
    if V: t.append('verb: ' + (V.get('tense') or '?') + (' ' + V['mood'] if V.get('mood') else '') + (' majhul' if V.get('voice') == 'majhul' else '') + (' form ' + V['form'] if V.get('form') else ''))
    if V and V.get('finder', {}).get('via'): t.append('root via ' + V['finder']['via'])
    if field in ('vowel', 'ending') and z.get('rule'): t.append('zabt rule=' + z['rule'])
    if field in ('vowel', 'ending') and z.get('src'): t.append('zabt source=' + z['src'])
    return t

# ---- the second check (v371-R) and the owner's rulings on it ----------------------------------------------------------------------
SC_COL = {'hareke': 'v_gold', 'görev': 'role_gold', 'hal': 'case_gold', 'kök': 'root_gold', 'bâb': 'bab_gold', 'form': 'form_gold', 'zaman': 'tense_gold',
          'voice': 'voice_gold', "ma'lûm-meçhûl": 'voice_gold', 'sîga': 'sigha_gold'}
VERB_COLS = ('root_gold', 'bab_gold', 'form_gold', 'tense_gold', 'voice_gold', 'sigha_gold')
def readable(col, v):
    """can the scorer read this answer for this column? (a second checker's «mine» that it cannot read is not applied)"""
    v = nfc(v).strip()
    if not v: return False
    if col == 'v_gold': return bool(re.search('[\u064b-\u0652]', v)) and '/' not in v
    if col in VERB_COLS and is_dash(v): return True
    return {'role_gold': read_role, 'case_gold': read_case, 'root_gold': root_key, 'bab_gold': read_bab, 'form_gold': read_form,
            'tense_gold': lambda x: read_tense(x)[0], 'voice_gold': read_voice, 'sigha_gold': read_sigha}[col](v) is not None
def load_second_check(path):
    """second_check.jsonl: per word-field {id, word_no, field, class, engine, owner, mine, group?}. C = the owner left the engine's wrong
    answer (it counts as an engine error, gold = «mine») · D = the owner's correction is doubtful (dropped from the gold until he rules) ·
    E = two defensible readings (not counted either way) · U = an answer the scorer could not read (now read by the readers themselves)"""
    out = defaultdict(list); order = []
    for l in open(path, encoding='utf-8'):
        if not l.strip(): continue
        r = json.loads(l)
        if r.get('counts') or r.get('class') not in ('C', 'D', 'E', 'U'): continue
        out[(r['id'], int(r['word_no']))].append(r)
        if r.get('group') and (r['group'], r['field'], r['class']) not in order: order.append((r['group'], r['field'], r['class']))
    return out, order
def load_rulings(path, second, order):
    """the owner's «✎ Karar» on the second-check sheet: M = the engine is right · S = his own answer is right · K = the second check is
    right · anything else = his answer itself. The «GENEL KARARLAR» rows rule a whole group (in the sheet's order of the groups); the
    record rows («005 · #10») one word-field. (v372-RUL) A .json is the rulings as READ by tools/owner_rulings_apply.py: each place gets
    its row's decision (kind / set / alts), which effective_row applies."""
    if path.endswith('.json'):
        rul = {}
        for row in json.load(open(path, encoding='utf-8'))['rows']:
            for p in row['places']:
                d = {k: row.get(k) for k in ('kind', 'set', 'alts', 'reading', 'follows')}; d['set'] = dict(row.get('set') or {}, **(p.get('set') or {}))
                rul[(p['id'], int(p['i']), row['field'])] = d
        return rul
    from openpyxl import load_workbook
    ws = load_workbook(path, data_only=True).worksheets[0]
    hdr_row = next(i for i, r in enumerate(ws.iter_rows(values_only=True), 1) if r and r[0] == 'Kayıt · #')
    hdr = [str(c.value or '').strip() for c in ws[hdr_row]]; ci = {h: k for k, h in enumerate(hdr)}
    kcol = next(k for h, k in ci.items() if 'Karar' in h)
    rul = {}; gi = 0; grows = defaultdict(list)
    for key, rs in second.items():
        for r in rs:
            if r.get('group'): grows[(r['group'], r['field'], r['class'])].append(r)
    for row in ws.iter_rows(min_row=hdr_row + 1, values_only=True):
        a = str(row[0] or '').strip()
        m_g = re.match(r'^(\d+) yer$', a); m_r = re.match(r'^(\d+)\s*·\s*#(\d+)$', a)
        if not (m_g or m_r): continue
        k = str(row[kcol] if kcol < len(row) and row[kcol] is not None else '').strip()
        if m_g:
            g = order[gi] if gi < len(order) else None; gi += 1
            if g and k:
                if len(grows[g]) != int(m_g.group(1)): print(f'  rulings: group {g} has {len(grows[g])} rows, the sheet says {m_g.group(1)} — applied all the same')
                for r in grows[g]: rul[(r['id'], int(r['word_no']), r['field'])] = k
            continue
        if k:
            rid_tail, wn, field = m_r.group(1), int(m_r.group(2)), str(row[ci['Alan']] or '').strip()
            ids = {r['id'] for rs in second.values() for r in rs if r['id'].endswith('-' + rid_tail)}
            for rid in ids: rul[(rid, wn, field)] = k
    return rul

def effective_row(row, sc, rulings, rid, i, tally, warnings):
    """the owner's row as the checked gold has it: a C row's «mine» written in, D / E rows held («?»), his rulings over both"""
    row = dict(row)
    for r in sc:
        col = SC_COL.get(r['field']); cls = r['class']
        if not col or cls == 'U': continue
        k = (rulings or {}).get((rid, i, r['field']), '')
        if isinstance(k, dict):   # (v372-RUL) a READ ruling: unruled → as before · misprint / to clarify → not scored · else its values
            kind = k.get('kind'); tally['ruling ' + str(kind)] += 1
            if kind in ('misprint', 'clarify'): row[col] = '?'; continue
            if kind != 'unruled':
                inv = {v: c for c, v in GOLD_KEY.items()}
                for gk, v in (k.get('set') or {}).items():
                    if gk in inv: row[inv[gk]] = answer_of(gk, v, (k.get('set') or {}).get('mood'))
                for gk, alts in (k.get('alts') or {}).items():
                    if gk in inv: row.setdefault('_alts', {})[inv[gk]] = [a if a == NO_VALUE else answer_of(gk, a) for a in alts]
                continue
            k = ''
        K = k.strip().upper()
        if K in ('M', 'S', 'K'):
            tally['ruling ' + K] += 1
            if K == 'M': row[col] = ''                         # the engine is right
            elif K == 'K': row[col] = r.get('mine', '')       # the second check is right
            continue                                          # S: his own answer stands as he wrote it
        if k: row[col] = k; tally['ruling (his answer)'] += 1; continue
        if cls == 'C':
            if readable(col, r.get('mine', '')): row[col] = r['mine']; tally['C applied'] += 1
            else: tally['C not readable — not applied'] += 1; warnings.append(f"second check {rid}#{i} {r['field']}: «{r.get('mine', '')}» not readable — not applied")
        else: row[col] = '?'; tally[cls + ' held'] += 1; row.setdefault('_held', []).append((col, cls))
    return row

def take_alt(row, w):
    """(v372-RUL) an engine answer the owner allows («either»: the gold word's «alts») is right — the alternative it matches becomes the
    row's answer; «∅» = the field may have no value: where the engine gives none, the field is not scored"""
    z = w.get('zabt') or {}; ir = w.get('irab') or {}; V = w.get('verb') or {}
    eng = {'v_gold': z.get('out', ''), 'role_gold': engine_role(ir) if ir else None,
           'case_gold': (case_of_line(ir['ar'], ir.get('cls', '')) if ir.get('ar') else ir.get('case', '')) if ir else '',
           'root_gold': root_key(V.get('root')), 'form_gold': V.get('form'), 'bab_gold': V.get('babNo'), 'tense_gold': V.get('tense'),
           'voice_gold': V.get('voice'), 'sigha_gold': V.get('sigha')}
    same = {'v_gold': judge, 'role_gold': lambda a, e: read_role(a) == e, 'case_gold': lambda a, e: bool(same_case(e, read_case(a))),
            'root_gold': lambda a, e: root_key(a) == e, 'form_gold': lambda a, e: read_form(a) == e, 'bab_gold': lambda a, e: read_bab(a) == e,
            'tense_gold': lambda a, e: read_tense(a)[0] == e, 'voice_gold': lambda a, e: read_voice(a) == e, 'sigha_gold': lambda a, e: read_sigha(a) == e}
    row = dict(row)
    for col, alts in (row.get('_alts') or {}).items():
        e = eng.get(col); none = e in (None, '', 0)
        for a in alts:
            if a == NO_VALUE:
                if none: row[col] = '?'; break
            elif not none and same[col](a, e): row[col] = a; break
    return row

def rows_from_gold(doc, gold, prefix=None):
    """(v372-RUL) the gold records (content/eval/owner_sentences.jsonl) as the sheet rows score() reads, so a fresh analysis is scored
    against the gold with no sheet: every field written out as the owner's sheet writes it; «?» where the field is in no figure (held,
    misprint, owner to clarify, a blank D / E row) or where the gold has no value (a field the engine was silent on and the owner left);
    a blank C row is scored as before; the word's «alts» ride as «_alts». A record whose words differ from the analysis' is skipped."""
    rows, done, skipped = {}, set(), []
    for s in doc['sentences']:
        g = gold.get(s.get('id'))
        if not g or (prefix and not s.get('id', '').startswith(prefix + '-')): continue
        W = g['expect']['words']
        if [bare(w['typed']) for w in s['words']] != [bare(x['typed']) for x in W]: skipped.append(s.get('id')); continue
        done.add(s['n'])
        for w, x in zip(s['words'], W):
            st = x.get('status') or {}; row = {}; mood = (x.get('verb') or {}).get('mood')
            for col, k in GOLD_KEY.items():
                v = gold_get(x, k)
                row[col] = '?' if unscored(st.get(k)) or v in (None, '') else answer_of(k, v, mood)
            if str(st.get('vowelled', '')).startswith('abbreviation'): row['v_gold'] = 'اهـ'
            if x.get('role') == 'notVerb': row['role_gold'] = ''; row['tense_gold'] = VOID
            if x.get('alts'):
                inv = {v: c for c, v in GOLD_KEY.items()}
                row['_alts'] = {inv[k]: [a if a == NO_VALUE else answer_of(k, a) for a in v] for k, v in x['alts'].items() if k in inv}
            rows[(s['n'], w['i'])] = row
    return rows, done, skipped

def engine_role(ir):
    """the role the engine's line names. The page's reader (Yaqin369.read) lists «لا» among kāna's sisters before «اسْمُ لَا النَّافِيَةِ
    لِلْجِنْسِ», so the line «… اسْمُ لَا النَّافِيَةِ لِلْجِنْسِ» came out ismKana; the line itself says the noun of lā (ismInna's class)"""
    r = ir.get('role') or ''
    if r == 'ismKana' and 'النافيه للجنس' in re.sub('[أإآٱ]', 'ا', bare(ir.get('ar', ''))).replace('ة', 'ه'): return 'ismInna'
    return r

def ctx_of(s, w, n=12):
    """the word in its piece (the engines' unit): up to n words either side, as the engine vowelled them"""
    ws = [x for x in s['words'] if x.get('seg', 1) == w.get('seg', 1)]
    k = next((j for j, x in enumerate(ws) if x['i'] == w['i']), 0)
    out = ' '.join((x.get('zabt') or {}).get('out') or x['typed'] for x in ws[max(0, k - n):k + n + 1])
    return ('… ' if k > n else '') + out + (' …' if k + n + 1 < len(ws) else '')

def score(doc, rows, done, seen, source, second=None, rulings=None):
    sents = doc['sentences']; mode = doc.get('mode', 'bare')
    reviewed = [s for s in sents if s['n'] in done] if done else list(sents)
    all_marked = not done
    stat = {f: Counter() for f in ORDER}           # n, right, certain, certainWrong, silent
    sstat = {f: Counter() for f in ORDER}          # sentence-level: n, right
    errors = []; records = []; warnings = []; tally = Counter()
    def warn(m):   # the test firewall: an answer on a TEST record that is not read is counted, never shown
        if cur.get('split') == 'test': tally['answers on TEST records not read (not shown)'] += 1
        else: warnings.append(m)
    cur = {}
    for s in reviewed:
        cur = s
        sent_ok = {}
        rec_words = []
        for w in s['words']:
            row = rows.get((s['n'], w['i']), {})
            if second: row = effective_row(row, second.get((s.get('id'), w['i']), []), rulings, s.get('id'), w['i'], tally, warnings if s.get('split') != 'test' else [])
            if row.get('_alts'): row = take_alt(row, w); tally['fields with an accepted alternative (either)'] += 1
            hidden = w.get('shown') is False   # (v372-RUL, focus) not shown to him: no field is gold unless he wrote it on the certain line
            if hidden:
                row = {c: (row.get(c) or ('' if c == 'v_gold' and re.search('[\u064b-\u0652]', w['typed']) and ending(w['typed']) else '?')) for c in GOLD_KEY} | {k: v for k, v in row.items() if k not in GOLD_KEY}
                tally['words not shown (focus) — unreviewed unless written on the certain line'] += 1
                if any(row.get(c) not in ('', '?') for c in GOLD_KEY): tally['hidden words he corrected on the certain line'] += 1
            z = w.get('zabt') or {}; ir = w.get('irab') or {}; V = w.get('verb'); ml = w.get('ml') or {}
            gw = {'i': w['i'], 'word': w['bare'], 'typed': w['typed'], 'status': {}}
            for col, cls in row.get('_held', []):   # held until the owner rules: in no figure and in no gold
                gw['status'][{'v_gold': 'vowelled', 'role_gold': 'role', 'case_gold': 'case'}.get(col, col.replace('_gold', ''))] = f'held (second check {cls})'
            # «اهـ» in the vowel column: the abbreviation of انتهى — no vowels, no iʿrāb (the word is not scored)
            if re.sub('[ـ\\s]', '', bare(row.get('v_gold', ''))) == 'اه' and not re.search('[\u064b-\u0652]', row.get('v_gold', '')):
                gw['status']['vowelled'] = 'abbreviation (اهـ)'; tally['اهـ (abbreviation, not scored)'] += 1; rec_words.append(gw); continue
            # «—» in a verb column other than the bāb: the owner says the word is no verb — the engine's verb fields are void
            notverb = any(is_dash(row.get(c, '')) for c in VERB_COLS if c != 'bab_gold')
            def put(field, eng, gold, right, tier, ex=None, status='confirmed'):
                if right is None: return
                st = stat[field]; st['n'] += 1; st['right'] += bool(right)
                if s.get('split') == 'test': st['testN'] += 1; st['testRight'] += bool(right)
                if tier == 'certain': st['certain'] += 1; st['certainWrong'] += (not right)
                sent_ok[field] = sent_ok.get(field, True) and bool(right)
                if not right:
                    errors.append({'id': f"{s['n']}:{w['i']}", 'rid': (s.get('id') or '') + (f"#{w['i']}" if s.get('id') else ''), 'split': s.get('split', ''), 'sentence': s['n'], 'field': field, 'engine': ENGINE[field], 'word': w['typed'], 'eng': eng, 'gold': gold,
                                   'tier': tier or '', 'phen': phenomena(w, field, str(eng), str(gold)) if field in ('vowel', 'ending') else phenomena(w, field, '', ''),
                                   'rule': z.get('rule', ''), 'src': z.get('src', ''), 'line': (ir.get('ar') or '')[:160], 'ctx': ctx_of(s, w), **(ex or {})})
            # ── the vowelling
            g = row.get('v_gold', ''); eng = z.get('out', '')
            if g == '?' or not eng: gold = None
            elif g and not re.search('[\u064b-\u0652]', g):   # a correction with no vowel at all says nothing about the vowelling
                warn(f"{s['n']}:{w['i']} vowels «{g}» carry no mark — not scored"); gold = None
            elif g: gold, stv = g, 'corrected'
            elif mode == 'bare' and re.search('[ً-ْ]', w['typed']): gold, stv = w['typed'], 'typed by the owner'
            else: gold, stv = eng, 'confirmed'
            if gold is not None:
                gw['vowelled'] = gold; gw['status']['vowelled'] = stv
                put('vowel', eng, gold, judge(gold, eng), z.get('tier'), status=stv)
                if units(gold) and [x[0] for x in units(gold)] == [x[0] for x in units(eng)] and (ending(gold) or stv == 'confirmed'):
                    put('ending', eng, gold, ending(gold) == ending(eng), z.get('tier'))
            # ── the role and the case
            g = row.get('role_gold', ''); er = engine_role(ir) if ir else None
            groe = None; lanote = re.search('nafiye|nafiyeli|cins', latin(row.get('note', ''))) or 'النافية للجنس' in bare(row.get('note', ''))
            if g and g != '?':
                groe = read_role(g)
                if groe == 'noun' and lanote:   # «isim · اسْمٌ» with his note: the noun of لا النافية للجنس (v371-R §5)
                    groe = 'ismInna'
                    if not row.get('case_gold'): row['case_gold'] = 'mahallen mansûb'
                if groe is None: warn(f"{s['n']}:{w['i']} role «{g}» not read — kept as text, counted against the engine"); groe = 'text:' + g
                right = (ir.get('cls') == 'noun') if groe == 'noun' else groe == er   # «isim» alone names the class, not an office
                put('role', er or '(none)', groe, right, ir.get('tier'))
                gw['role'] = groe; gw['status']['role'] = 'corrected'
            elif not g and notverb and er == 'verb':
                put('role', er, 'not a verb', False, ir.get('tier')); gw['role'] = 'notVerb'; gw['status']['role'] = 'corrected («—» in the verb columns)'
            elif not g and er:
                put('role', er, er, True, ir.get('tier')); gw['role'] = er; gw['status']['role'] = 'confirmed'
            g = row.get('case_gold', ''); ec = (case_of_line(ir['ar'], ir.get('cls', '')) if ir.get('ar') else ir.get('case', '')) if ir else ''   # a verb's own state, never its pronoun's seat
            if is_dash(g) and read_case(g) is None:   # (v380) «—»: he names no case — no value, no figure, and never the branch below that writes the engine's case as «confirmed»
                gw['status']['case'] = SH.DASH_CASE; tally['«—» for a case (no value, not scored)'] += 1
            elif g and g != '?':
                gc = read_case(g)
                if gc is None: warn(f"{s['n']}:{w['i']} case «{g}» not read"); gc = 'text:' + g
                put('case', ec or '(none)', gc, bool(same_case(ec, gc)), ir.get('tier')); gw['case'] = gc; gw['status']['case'] = 'corrected'
            elif not g and ec:
                put('case', ec, ec, True, ir.get('tier')); gw['case'] = ec; gw['status']['case'] = 'confirmed'
            if ir: gw['roleAr'] = ROLE_LBL.get(gw.get('role'), ('',))[0]
            # ── the verb
            gv = {}
            if gw.get('role') not in (None, 'verb') or notverb: V = None   # the owner reads it as no verb: the verb's fields are not the engine's to be scored on
            if notverb: tally['«—» in the verb columns (not a verb: verb fields void)'] += 1
            if V or (not notverb and any(row.get(k) not in (None, '', '?') and not is_dash(row.get(k)) for k in VERB_COLS)):
                V = V or {}; F = V.get('finder') or {}; cj = V.get('conj') or {}
                ok = {}
                def vf(field, col, eng, reader, tier, cmp=lambda a, b: a == b):
                    g = row.get(col, '')
                    if g == '?': return None
                    if g:
                        gg = reader(g)
                        if gg is None: warn(f"{s['n']}:{w['i']} {field} «{g}» not read"); gg = 'text:' + g
                        put(field, eng if eng not in (None, '', 0) else '(none)', gg, cmp(eng, gg), tier); gv[field] = gg; gw['status'][field] = 'corrected'; ok[field] = cmp(eng, gg); return gg
                    if eng not in (None, '', 0):
                        put(field, eng, eng, True, tier); gv[field] = eng; gw['status'][field] = 'confirmed'; ok[field] = True; return eng
                    return None
                ftier = F.get('tier', '')
                vf('root', 'root_gold', root_key(V.get('root')), root_key, ftier)
                gform = vf('form', 'form_gold', V.get('form'), read_form, ftier)
                if (gform or V.get('form')) == 'I':
                    btier = 'certain' if V.get('babBy') == 'RootFinder (the shelf)' and ftier == 'certain' else cj.get('tier', '')
                    vf('bab', 'bab_gold', V.get('babNo') or None, lambda x: VOID if is_dash(x) else read_bab(x), btier)   # «—»: no bāb (ليس, a jāmid verb)
                tg = row.get('tense_gold', '')
                if tg and tg != '?':
                    t_, m_, v_ = read_tense(tg)
                    if t_: put('tense', V.get('tense') or '(none)', t_, t_ == V.get('tense'), ''); gv['tense'] = t_; gw['status']['tense'] = 'corrected'; ok['tense'] = t_ == V.get('tense')
                    else: warn(f"{s['n']}:{w['i']} tense «{tg}» not read")
                    if m_ and (t_ or V.get('tense')) == 'mudari': put('mood', V.get('mood') or '(none)', m_, m_ == V.get('mood'), ''); gv['mood'] = m_
                    if v_ and not row.get('voice_gold'): put('voice', V.get('voice') or '(none)', v_, v_ == V.get('voice'), ''); gv['voice'] = v_
                elif not tg and V.get('tense'):
                    put('tense', V['tense'], V['tense'], True, ''); gv['tense'] = V['tense']; gw['status']['tense'] = 'confirmed'; ok['tense'] = True
                    if V['tense'] == 'mudari' and V.get('mood'): put('mood', V['mood'], V['mood'], True, ''); gv['mood'] = V['mood']
                vf('voice', 'voice_gold', V.get('voice'), read_voice, '')
                vf('sigha', 'sigha_gold', V.get('sigha'), read_sigha, '')
                # the conjugation lab: given a root, form and bāb the owner let stand, does it draw his form of the verb?
                if cj.get('drawnForms') and ok.get('root') and ok.get('form', True) and ok.get('bab', True) and gw.get('vowelled'):
                    forms = set(cj['drawnForms']); cands = clitic_cands(gw['vowelled'])
                    # the cells print the pause form: a final vowel of the seam (طَبَخَتِ الْأُمُّ, اُكْتُبِ الدَّرْسَ — the kasra that meets
                    # two sākins) or of the mood stands on a letter the table leaves vowelless (tools/owner_sentences.js reads it the same way)
                    # the owner may write only the vowels that matter: judged as the vowelling is (tools/typed_gauge.js's judge)
                    drawn = any(c in forms or any(judge(c, f) or judge(re.sub('[\u064e\u064f\u0650]$', '', c), f) for f in forms) for c in cands)
                    put('conj', cj.get('drawn'), gw['vowelled'], drawn, '')   # the lab's tier is the bāb's, not a claim that this form is drawn
                if gv: gw['verb'] = gv
            # ── the models' hints, against the owner's final answer
            gr = gw.get('role')
            if ml.get('irab') and gr in COARSE:
                top = ml['irab']['top'][0]['r']; put('ml_role', top, COARSE[gr], top == COARSE[gr], '')
            gb = (gw.get('verb') or {}).get('bab')
            if ml.get('bab') and isinstance(gb, int):
                top = ml['bab']['top'][0]['no']; put('ml_bab', top, gb, top == gb, '')
            if row.get('note'): gw['note'] = row['note']
            if 'shown' in w:
                gw['shown'] = bool(w['shown'])
                if hidden:
                    for f in ('vowelled', 'role', 'case') + (('root', 'form', 'bab', 'tense', 'voice', 'sigha') if w.get('verb') else ()):
                        gw['status'].setdefault(f, 'unreviewed (focus: not shown)')
            rec_words.append(gw)
        for f, okk in sent_ok.items(): sstat[f]['n'] += 1; sstat[f]['right'] += okk
        gold_sent = ' '.join(x.get('vowelled') or x['typed'] for x in rec_words)
        src = {'book': source, 'by': 'owner', 'file': os.path.basename(doc.get('input', '')), 'line': s.get('line')}
        for f in ('kaynak', 'foy', 'ibare'):
            if s.get(f) not in (None, ''): src[f] = s[f]
        records.append({'id': s.get('id') or f"{source}:{s['n']}", 'text': s['raw'] if s.get('id') else ' '.join(w['typed'] for w in s['words']), 'vowelled': bool(s.get('typedVowelled')),
                        'source': src, 'verse': False, 'kind': 'sentence', 'by': 'owner', 'split': s.get('split', ''),   # the owner's split, kept exactly; empty = not decided
                        'expect': {'vowelled': gold_sent, 'words': rec_words},
                        'engine': {'vowelled': s.get('vowelled', ''), 'mode': mode, 'made': doc.get('made', '')}})
    return {'reviewed': len(reviewed), 'sentences': len(sents), 'allMarked': all_marked, 'certainLine': doc.get('_certainLineWarnings') or [], 'stat': stat, 'sstat': sstat, 'errors': errors, 'records': records, 'warnings': warnings, 'tally': tally}

def pct(a, b): return f'{100 * a / b:5.1f} %' if b else '   — '

def clusters(errors):
    prim = defaultdict(list)
    for e in errors:
        f = e['field']
        if f in ('vowel', 'ending'):
            kinds = [p for p in e['phen'] if p in ('ending (iʿrāb mark)', 'stem vowels (ṣarf / lexicon)', 'letters differ (hamza seat / alif / ى)', 'shadda')]
            sub = (kinds[0] if kinds else 'other') + (f" · rule={e['rule']}" if e['rule'] else '')
        else:
            sub = f"{e['eng']} → {e['gold']}"
        prim[(e['engine'], f, sub)].append(e)
    phen = defaultdict(list)
    for e in errors:
        for p in e['phen']: phen[(e['engine'], p)].append(e)
    return prim, phen

def report(R, source, out_dir):
    L = []; S = R['stat']
    L.append(f"OWNER SENTENCES — scored ({source}): {R['reviewed']} of {R['sentences']} sentences read" + (' (none marked «Bitti»: all read)' if R['allMarked'] else ' (those marked «Bitti»)'))
    L.append('')
    L.append(f"{'field':8} {'engine / model':52} {'words':>6} {'right':>6} {'acc':>8} {'sent. right':>12} {'CERTAIN':>8} {'cert. wrong':>11} {'cert. prec.':>11} {'TRAIN acc':>15} {'TEST acc':>14}")
    for f in ORDER:
        st, ss = S[f], R['sstat'][f]
        if not st['n']: continue
        L.append(f"{f:8} {ENGINE[f]:52} {st['n']:6} {st['right']:6} {pct(st['right'], st['n']):>8} {str(ss['right']) + '/' + str(ss['n']):>7} {pct(ss['right'], ss['n']):>5}"
                 f" {st['certain']:8} {st['certainWrong']:11} {pct(st['certain'] - st['certainWrong'], st['certain']):>11} {(pct(st['right'] - st['testRight'], st['n'] - st['testN']) + ' of ' + str(st['n'] - st['testN'])) if st['testN'] else '':>15} {(pct(st['testRight'], st['testN']) + ' of ' + str(st['testN'])) if st['testN'] else '':>14}")
    if R.get('tally'): L.append('  gold as checked: ' + ' · '.join(f'{k} {v}' for k, v in sorted(R['tally'].items())))
    cw = sum(S[f]['certainWrong'] for f in ORDER); cn = sum(S[f]['certain'] for f in ORDER)
    L.append(f"  CERTAIN and wrong — the number that matters most: {cw} of {cn} answers marked certain" + (' — ' + ', '.join(f"{f} {S[f]['certainWrong']}" for f in ORDER if S[f]['certainWrong']) if cw else ''))
    prim, phen = clusters(R['errors'])
    L.append('')
    L.append(f"WORK ORDER — {len(R['errors'])} errors in {len(prim)} clusters (engine · field · kind), largest first; ★ = the engine said CERTAIN")
    L.append("  (the owner's TEST records are counted, never shown: nothing learned from their gold may feed a rule or a training set)")
    rank = lambda x: (x[0][1].startswith('ml_'), -sum(e['tier'] == 'certain' for e in x[1]) * 3 - len(x[1]), ORDER.index(x[0][1]), x[0][2])   # the engines, then the models' hints
    hint_head = False
    for k, (key, es) in enumerate(sorted(prim.items(), key=rank), 1):
        if key[1].startswith('ml_') and not hint_head:
            hint_head = True; L.append(''); L.append("THE MODELS' HINTS — where IrabModel's / BabModel's top choice misses the owner's answer (the fine-tuning's work order)")
        eng, f, sub = key; nc = sum(e['tier'] == 'certain' for e in es)
        L.append(f"{k:3}. [{eng}] {f}: {sub} — {len(es)} error{'s' if len(es) > 1 else ''}" + (f", {nc} ★certain" if nc else ''))
        shown = [e for e in es if e.get('split') != 'test']; nt = len(es) - len(shown)
        for e in shown[:6]:
            L.append(f"       {e.get('rid') or e['id']:>7}  {e['word']}  engine «{e['eng']}»  owner «{e['gold']}»  ({e['tier'] or '—'}{'★' if e['tier'] == 'certain' else ''})  in: {e['ctx']}")
        if len(shown) > 6: L.append(f"       … and {len(shown) - 6} more ({', '.join(e.get('rid') or e['id'] for e in shown[6:20])})")
        if nt: L.append(f"       + {nt} on TEST records (not shown)")
    L.append('')
    L.append('PHENOMENA — engine × what the word is (an error can carry several)')
    for (eng, p), es in sorted(phen.items(), key=lambda x: (-len(x[1]), x[0]))[:60]:
        nt = sum(e.get('split') == 'test' for e in es)
        L.append(f"  {len(es):4}  [{eng}] {p}  — {', '.join(sorted(set(e.get('rid') or e['id'] for e in es if e.get('split') != 'test'))[:12])}{f' (+{nt} test)' if nt else ''}")
    if R.get('certainLine'): L.append('  the grey «certain» lines: ' + ' | '.join(R['certainLine'][:20]))
    if R['warnings']:
        L.append(''); L.append(f"answers not read ({len(R['warnings'])}): " + ' | '.join(R['warnings'][:20]))
    txt = '\n'.join(L)
    os.makedirs(out_dir, exist_ok=True)
    open(os.path.join(out_dir, 'owner_score.txt'), 'w', encoding='utf-8').write(txt + '\n')
    js = {'source': source, 'reviewed': R['reviewed'], 'sentences': R['sentences'],
          'engines': {f: {'engine': ENGINE[f], **dict(R['stat'][f]), 'sentences': dict(R['sstat'][f])} for f in ORDER if R['stat'][f]['n']},
          'clusters': [{'engine': k[0], 'field': k[1], 'kind': k[2], 'n': len(v), 'test': sum(e.get('split') == 'test' for e in v), 'certain': sum(e['tier'] == 'certain' for e in v),
                        'examples': [e for e in v if e.get('split') != 'test'][:12]} for k, v in sorted(prim.items(), key=lambda x: -len(x[1]))],
          'phenomena': [{'engine': k[0], 'phenomenon': k[1], 'n': len(v), 'test': sum(e.get('split') == 'test' for e in v), 'ids': [e.get('rid') or e['id'] for e in v if e.get('split') != 'test']}
                        for k, v in sorted(phen.items(), key=lambda x: -len(x[1]))],
          'warnings': R['warnings']}
    json.dump(js, open(os.path.join(out_dir, 'owner_score.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return txt

def write_jsonl(path, records):
    ids = {r['id'] for r in records}; keep = []
    if os.path.exists(path):
        keep = [l for l in open(path, encoding='utf-8').read().split('\n') if l.strip() and json.loads(l).get('id') not in ids]
    now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')
    with open(path, 'w', encoding='utf-8') as fh:
        for l in keep: fh.write(l + '\n')
        for r in records: r['reviewedAt'] = now; fh.write(json.dumps(r, ensure_ascii=False) + '\n')
    return len(keep), len(records)

# ---- the stand-in revision (for testing the loop) -------------------------------------------------------------------------------
CASE_OF_MARK = {'ٌ': 'merfû', 'ً': 'mansûb', 'ٍ': 'mecrûr'}
def fill_from(ref_path, sheet, out):
    from openpyxl import load_workbook
    doc, rows, done, seen = load_sheet(sheet)
    refs = [l.strip() for l in open(ref_path, encoding='utf-8').read().split('\n') if l.strip() and not l.strip().startswith('#')]
    wb = load_workbook(sheet); ws = wb['Kelimeler']
    hdr = [str(c.value or '').strip() for c in ws[1]]; col = {k: hdr.index(h) + 1 for k, h, *_ in COLS if h in hdr}
    at = {}
    for r in range(2, ws.max_row + 1):
        key = str(ws.cell(row=r, column=col['key']).value or '')
        if key: at[key] = r
    nv = nc = ns = 0
    for s, ref in zip(doc['sentences'], refs):
        rw = ref.split()
        if len(rw) != len(s['words']): print(f"  sentence {s['n']}: {len(rw)} reference words, {len(s['words'])} engine words — skipped"); continue
        for w, x in zip(s['words'], rw):
            if x.startswith('~') or not re.search('[\u064b-\u0652]', x): continue   # «~» and a word written with no mark: the battery makes no claim
            r = at.get(f"{s['n']}:{w['i']}"); z = w.get('zabt') or {}; ir = w.get('irab') or {}
            if r is None: continue
            if not judge(x, z.get('out', '')):
                ws.cell(row=r, column=col['v_gold'], value=x); nv += 1
            e = ending(x); b = bare(x); ec = ir.get('case') or ''
            gc = None
            if any(t in e for t in CASE_OF_MARK): gc = next(CASE_OF_MARK[t] for t in CASE_OF_MARK if t in e)
            elif ir.get('cls') == 'noun' and re.match('^(و|ف|ب|ل|ك)?ال', b) and not re.search('(ان|ين|ون|ات)$', b):
                gc = {'ُ': 'merfû', 'َ': 'mansûb', 'ِ': 'mecrûr'}.get(e)
            elif ir.get('cls') == 'verb' and (w.get('verb') or {}).get('tense') == 'mudari' and not re.search('(ان|ون|ين|ن)$', b):
                gc = {'ُ': 'merfû', 'َ': 'mansûb'}.get(e)   # a kasra on a verb is the seam's (لَمْ يَذْهَبِ الْوَلَدُ), no case
            if gc and ec and not ec.startswith('mabni') and read_case(gc) != ec:
                ws.cell(row=r, column=col['case_gold'], value=gc); nc += 1
        if s['n'] != doc['sentences'][-1]['n']:   # every sentence marked done but the last — the «Bitti» rule is part of the test
            ws.cell(row=at[f"{s['n']}:0"], column=col['done'], value='x'); ns += 1
    wb.save(out)
    print(f'  stand-in revision: {nv} vowellings and {nc} cases corrected, {ns} sentences marked «Bitti» → {out}')

# ---- the first error picture, before the gold (the engines' own uncertainty and silences) ----------------------------------------
def picture(doc, out_dir, top=50):
    """what the engines could not do, read off the analysis alone: the certainty of the vowelling, the words no lexicon knows, the verbs
    the Sarf path could not place, the words the Jumla path gave no role, crashes and empties, time. Lists come from the records that
    are NOT the owner's test records (those are counted only)."""
    S = doc['sentences']; W = [(s, w) for s in S for w in s['words']]
    train = lambda s: s.get('split') != 'test'
    L = []; J = {}
    nt = sum(1 for s in S if s.get('split') == 'test')
    L.append(f"FIRST ERROR PICTURE (no gold yet) — {len(S)} records ({nt} test), {len(W)} words, {doc.get('pieces', '?')} pieces; engines run on the text BARE")
    # Zabt
    tiers = Counter((w.get('zabt') or {}).get('tier') or 'none' for s, w in W)
    offered = sum(1 for s, w in W if (w.get('zabt') or {}).get('tier') in ('likely', 'open') and (w['zabt'].get('alts') or []))
    nothing = sum(1 for s, w in W if not w.get('zabt') or not re.search('[ً-ْ]', w['zabt'].get('out', '')) or w['zabt'].get('src') == 'none')
    src = Counter((w.get('zabt') or {}).get('src') or 'none' for s, w in W)
    J['zabt'] = {'certain': tiers['certain'], 'likely': tiers['likely'], 'open': tiers['open'], 'offeredChoices': offered, 'nothing': nothing, 'source': dict(src)}
    L.append(f"\nZabt · DabtEngine (vowelling): CERTAIN {tiers['certain']} ({pct(tiers['certain'], len(W)).strip()}) · likely {tiers['likely']} · open {tiers['open']} — "
             f"of the not-certain, {offered} come with other vowellings offered · no vowel written at all {nothing} · source of the vowels: " + ', '.join(f'{k} {v}' for k, v in src.most_common()))
    # Jumla
    noun_norole = [(s, w) for s, w in W if (w.get('irab') or {}).get('cls') == 'noun' and not w['irab'].get('role')]
    no_irab = [(s, w) for s, w in W if not w.get('irab')]
    ytiers = Counter((w.get('irab') or {}).get('tier') or 'none' for s, w in W)
    guess = sum(1 for s, w in W if w.get('irab') and not w['irab'].get('sure'))
    recs_norole = sorted({s.get('id') or str(s['n']) for s, w in noun_norole})
    J['jumla'] = {'noRow': len(no_irab), 'nounNoRole': len(noun_norole), 'recordsWithANounWithoutRole': len(recs_norole), 'tiers': dict(ytiers), 'analyzerGuess': guess}
    L.append(f"\nJumla · SentenceAnalyzer + Murib (iʿrāb): role tier CERTAIN {ytiers['certain']} · likely {ytiers['likely']} · open {ytiers['open']} · words the analyzer marks a guess {guess}; "
             f"a noun with NO role named {len(noun_norole)} words in {len(recs_norole)} records; a word with no card {len(no_irab)}")
    ex = Counter(bare(w['typed']) for s, w in noun_norole if train(s))
    L.append('   no role, most frequent (train records): ' + ', '.join(f'{k} {v}' for k, v in ex.most_common(25)))
    # the lexicon
    # (a closed-class word — a pronoun, a demonstrative, مَا, كَانَ / لَيْسَ, a particle with its pronoun — carries no lemma by design: not a gap)
    unk = [(s, w) for s, w in W if (w.get('irab') or {}).get('cls') in ('noun', 'verb') and not w['irab'].get('lemma') and not w['irab'].get('pk') and (w.get('zabt') or {}).get('src') != 'bina']
    cu = Counter(bare(w['typed']) for s, w in unk if train(s))
    J['lexicon'] = {'unknownWords': len(unk), 'unknownTrain': sum(cu.values()), 'distinctTrain': len(cu), 'top': cu.most_common(top)}
    L.append(f"\nWords no lexicon knows (an open-class noun or verb the analyzer gives no lemma): {len(unk)} of {len(W)} ({pct(len(unk), len(W)).strip()}); {len(cu)} distinct in the train records. The {top} most frequent (train):")
    items = cu.most_common(top)
    for k in range(0, len(items), 10): L.append('   ' + '، '.join(f'{w} {n}' for w, n in items[k:k + 10]))
    # Sarf
    V = [(s, w, w['verb']) for s, w in W if w.get('verb')]
    rules = [(s, w, v) for s, w, v in V if (v.get('finder') or {}).get('via') != 'corpus']
    noform = [(s, w, v) for s, w, v in V if not v.get('form')]
    babhint = [(s, w, v) for s, w, v in V if v.get('form') == 'I' and 'BabModel' in (v.get('babBy') or '')]
    notdrawn = [(s, w, v) for s, w, v in V if (v.get('conj') or {}).get('drawn') == 'no']
    J['sarf'] = {'verbs': len(V), 'rootByRuleNotShelf': len(rules), 'noForm': len(noform), 'formIbabFromBabModelOnly': len(babhint), 'conjNotDrawn': len(notdrawn),
                 'forms': dict(Counter(v.get('form') or '-' for s, w, v in V))}
    L.append(f"\nSarf · RootFinder + conjugation lab: {len(V)} verbs (forms " + ', '.join(f'{k} {n}' for k, n in Counter(v.get('form') or '-' for s, w, v in V).most_common()) + ")")
    def lst(xs): return ', '.join(f"{w['typed']}→{v.get('root') or '?'}{' ' + v['form'] if v.get('form') else ''}" for s, w, v in xs if train(s))[:900]
    L.append(f"   root found by RULE, not on the shelf: {len(rules)} — {lst(rules)}")
    L.append(f"   no form found: {len(noform)} — {lst(noform)}")
    L.append(f"   Form I with the bāb from BabModel only (the shelf silent; samāʿī): {len(babhint)} — {lst(babhint)}")
    L.append(f"   the conjugation lab does not draw the verb's own form: {len(notdrawn)} — {lst(notdrawn)}")
    # the models
    mi = [(s, w) for s, w in W if (w.get('ml') or {}).get('irab')]
    agree = sum(1 for s, w in mi if (w.get('irab') or {}).get('role') and COARSE.get(w['irab']['role']) == w['ml']['irab']['top'][0]['r'])
    mb = [(s, w) for s, w in W if (w.get('ml') or {}).get('bab')]
    bagree = sum(1 for s, w in mb if w['verb'].get('babNo') and w['ml']['bab']['top'][0]['no'] == w['verb']['babNo'] and 'BabModel' not in (w['verb'].get('babBy') or ''))
    bshelf = sum(1 for s, w in mb if w['verb'].get('babNo') and 'BabModel' not in (w['verb'].get('babBy') or ''))
    J['models'] = {'irabHints': len(mi), 'irabAgreesWithJumla': agree, 'babHints': len(mb), 'babAgreesWithShelf': bagree, 'babShelfKnown': bshelf}
    L.append(f"\nModels (hints): IrabModel's top choice agrees with the Jumla role on {agree} of {len(mi)} words it ranks; BabModel agrees with the shelf's bāb on {bagree} of {bshelf} Form-I verbs the shelf knows")
    # crashes, empties, time
    errs = [e for s in S for e in s.get('err', [])]
    empt = [s.get('id') or s['n'] for s in S if any(not w.get('zabt') or not (w['zabt'].get('out')) for w in s['words'])]
    unal = [s.get('id') or s['n'] for s in S if not s.get('aligned', True)]
    ms = [sum((s.get('ms') or {}).values()) for s in S]
    J['run'] = {'crashes': len(errs), 'empties': len(empt), 'unaligned': unal, 'msPerRecord': round(sum(ms) / max(1, len(ms))), 'msPerPiece': doc.get('msPerPiece'), 'msWorstPiece': doc.get('msWorstPiece'), 'pageErrors': len(doc.get('pageErrors') or [])}
    L.append(f"\nRun: crashes {len(errs)} · empty answers {len(empt)} · pieces the labs split differently {len(unal)} · page errors {len(doc.get('pageErrors') or [])} · "
             f"{round(sum(ms) / max(1, len(ms)))} ms per record in the labs ({doc.get('msPerPiece')} ms per piece, worst {doc.get('msWorstPiece')} ms — the first, the page warming)")
    txt = '\n'.join(L); os.makedirs(out_dir, exist_ok=True)
    open(os.path.join(out_dir, 'owner_picture.txt'), 'w', encoding='utf-8').write(txt + '\n')
    json.dump(J, open(os.path.join(out_dir, 'owner_picture.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return txt

def selftest():
    assert read_role('fâil') == 'fail' and read_role("mef'ûlün bih · مَفْعُولٌ بِهِ") == 'maful' and read_role('مبتدأ') == 'mubtada' and read_role('muzâfun ileyh') == 'mudafIlayh'
    assert read_case('mahallen mansûb') == 'mabni:mansub' and read_case('mecrûr · مَجْرُورٌ') == 'majrur' and same_case('mabni:marfu', 'marfu') and same_case('mabni:mansub', 'mabni')
    assert read_bab('4 · semia · سَمِعَ يَسْمَعُ') == 4 and read_bab('nasara') == 1 and read_form('X') == 'X' and read_form('أَفْعَلَ') == 'IV' and read_form('فَعَّلَ') == 'II'
    assert read_tense('muzâri · meczûm') == ('mudari', 'majzum', None) and read_voice('meçhûl') == 'majhul' and read_sigha('3 · gâibûn') == 3 and read_sigha('gâibe') == 4
    assert root_key('ق و ل') == root_key('قول') and judge('الطالبُ', 'الطَّالِبُ') and not judge('الطالبُ', 'الطَّالِبَ') and judge('شيئاً', 'شَيْئًا') and judge('يكتبْ', 'يَكْتُبْ')
    # (v371-O, the second checker's §5) the sheet's own drop-down values, «—», the governor's khabar, «mahalsiz»
    assert read_role('fiil · فِعْلٌ') == 'verb' and read_role('harf · حَرْفٌ') == 'particle' and read_role('isim · اسْمٌ') == 'noun' and read_role('فِعْلٌ') == 'verb'
    assert read_role("kâne'nin haberi · خَبَرُ كَانَ") == 'khabarKana' and read_role("ليس'nin haberi (bâ zâide)") == 'khabarKana' and read_role("ma'tûf") == 'atf' and read_role('—') is None
    assert is_dash('—') and is_dash('— (câmid)') and is_dash('(boş — kelime fiil değil)') and not is_dash('-1') and readable('bab_gold', '— (câmid)') and not readable('v_gold', 'قَلَّدَ / قُلِّدَ')
    assert read_case('mebnî (mahalsiz; x)') == 'mabni:-' and same_case('mabni', 'mabni:-') and not same_case('mabni:majzum', 'mabni:-') and read_case('mebnî; cümle mahallen mansûb') == 'mabni'
    # a verb's case is its own: never its attached pronoun's seat nor its sentence's; «فِي مَحَلِّ جَزْمٍ فِعْلُ الشَّرْطِ» is its own
    assert case_of_line('فِعْلٌ مَاضٍ، مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِضَمِيرِ رَفْعٍ مُتَحَرِّكٍ، وَالتَّاءُ ضَمِيرٌ مُتَّصِلٌ مَبْنِيٌّ فِي مَحَلِّ رَفْعٍ فَاعِلٌ.', 'verb') == 'mabni'
    assert case_of_line('فِعْلٌ مَاضٍ، مَبْنِيٌّ عَلَى السُّكُونِ لِاتِّصَالِهِ بِضَمِيرِ رَفْعٍ مُتَحَرِّكٍ، فِي مَحَلِّ جَزْمٍ فِعْلُ الشَّرْطِ، وَالتَّاءُ ضَمِيرٌ', 'verb') == 'mabni:majzum'
    assert case_of_line('اسْمٌ مَبْنِيٌّ عَلَى الضَّمِّ فِي مَحَلِّ رَفْعٍ مُبْتَدَأٌ', 'noun') == 'mabni:marfu'
    assert engine_role({'role': 'ismKana', 'ar': 'اسْمٌ، مَبْنِيٌّ عَلَى الْفَتْحِ فِي مَحَلِّ نَصْبٍ، اسْمُ لَا النَّافِيَةِ لِلْجِنْسِ.'}) == 'ismInna'
    # the second check: C writes «mine» in, D / E are held, the owner's rulings win
    T = Counter(); Wn = []; sc = [{'field': 'kök', 'class': 'C', 'mine': 'ف ت ي'}, {'field': 'hareke', 'class': 'D', 'mine': 'يَحْرُمَا'}, {'field': 'görev', 'class': 'E', 'mine': 'a / b'}]
    r0 = {'root_gold': '', 'v_gold': 'يُحَرَّمَا', 'role_gold': ''}
    e = effective_row(r0, sc, {}, 'x', 1, T, Wn); assert e['root_gold'] == 'ف ت ي' and e['v_gold'] == '?' and e['role_gold'] == '?'
    e = effective_row(r0, sc, {('x', 1, 'kök'): 'M', ('x', 1, 'hareke'): 's', ('x', 1, 'görev'): 'fâil'}, 'x', 1, T, Wn)
    assert e['root_gold'] == '' and e['v_gold'] == 'يُحَرَّمَا' and e['role_gold'] == 'fâil'
    # (v372-RUL) a READ ruling: misprint / to clarify not scored, its values written in, an accepted alternative right
    e = effective_row(r0, sc, {('x', 1, 'kök'): {'kind': 'misprint', 'set': {}}, ('x', 1, 'hareke'): {'kind': 'either', 'set': {'vowelled': 'يُحَرَّمَا'}, 'alts': {'vowelled': ['يَحْرُمَا']}},
                               ('x', 1, 'görev'): {'kind': 'unruled', 'set': {}}}, 'x', 1, T, Wn)
    assert e['root_gold'] == '?' and e['v_gold'] == 'يُحَرَّمَا' and e['_alts'] == {'v_gold': ['يَحْرُمَا']} and e['role_gold'] == '?'
    wz = {'zabt': {'out': 'يَحْرُمَا'}, 'irab': {'role': 'particle', 'ar': 'حَرْفٌ'}}
    assert take_alt(e, wz)['v_gold'] == 'يَحْرُمَا' and take_alt(dict(e, _alts={'v_gold': ['يَكْتُبُ']}), wz)['v_gold'] == 'يُحَرَّمَا'
    assert take_alt({'case_gold': 'mahallen mecrûr', '_alts': {'case_gold': [NO_VALUE]}}, {'irab': {}})['case_gold'] == '?'
    assert take_alt({'role_gold': "na't", '_alts': {'role_gold': ["kâne'nin haberi"]}}, {'irab': {'role': 'khabarKana', 'ar': 'خَبَرُ يَكُونَ'}})['role_gold'] == "kâne'nin haberi"
    doc = {'sentences': [{'n': 1, 'id': 'x-1', 'words': [{'i': 1, 'typed': 'وحفظ'}, {'i': 2, 'typed': 'المرجوع'}, {'i': 3, 'typed': 'ليس'}]}]}
    gw = {'x-1': {'expect': {'words': [{'typed': 'وحفظ', 'vowelled': 'وَحِفْظَ', 'role': 'atf', 'case': 'mabni:mansub', 'status': {'vowelled': 'ruled (owner 2026-12-21): written', 'role': 'unruled (second check C)', 'case': 'confirmed'}},
                                        {'typed': 'المرجوع', 'role': 'mudafIlayh', 'status': {'vowelled': 'misprint (owner 2026-12-21)', 'role': 'owner to clarify'}, 'alts': {'case': [NO_VALUE]}},
                                        {'typed': 'ليس', 'verb': {'root': 'ليس', 'form': 'I', 'bab': VOID, 'tense': 'mudari', 'mood': 'majzum'}, 'status': {}}]}}}
    rows, done, sk = rows_from_gold(doc, gw)
    assert done == {1} and not sk and rows[(1, 1)]['v_gold'] == 'وَحِفْظَ' and read_role(rows[(1, 1)]['role_gold']) == 'atf' and read_case(rows[(1, 1)]['case_gold']) == 'mabni:mansub'
    assert rows[(1, 2)]['v_gold'] == '?' and rows[(1, 2)]['role_gold'] == '?' and rows[(1, 2)]['case_gold'] == '?' and rows[(1, 2)]['_alts'] == {'case_gold': [NO_VALUE]}
    assert is_dash(rows[(1, 3)]['bab_gold']) and read_tense(rows[(1, 3)]['tense_gold'])[:2] == ('mudari', 'majzum') and rows[(1, 3)]['voice_gold'] == '?'
    # (v372-RUL) the FOCUSED sheet: a hidden certain word is unreviewed (never confirmed) unless he writes it on the grey line
    import tempfile
    from openpyxl import load_workbook
    def word(i, t, out, zt, rt, role='fail', cls='noun', ml=None):
        return {'i': i, 'typed': t, 'bare': t, 'zabt': {'out': out, 'tier': zt}, 'irab': {'role': role, 'cls': cls, 'tier': rt, 'ar': 'فَاعِلٌ مَرْفُوعٌ'}, **({'ml': ml} if ml else {})}
    fd = {'mode': 'bare', 'sentences': [{'n': 1, 'id': 'f-001', 'split': 'train', 'raw': 'a b c d', 'words': [
        word(1, 'جاء', 'جَاءَ', 'certain', 'certain', 'verb', 'verb'), word(2, 'زيد', 'زَيْدٌ', 'likely', 'certain'),
        word(3, 'اليوم', 'الْيَوْمَ', 'certain', 'certain', 'zarf'), word(4, 'مسرعا', 'مُسْرِعًا', 'certain', 'certain', 'hal', ml={'irab': {'top': [{'r': 'maful', 'pct': 60}]}})]}]}
    pl = SH.focus_plan(fd, rate=0.0)
    W = fd['sentences'][0]['words']
    assert W[1]['shown'] and W[1]['focusWhy'] == ['vowel likely'] and W[3]['focusWhy'] == ['model disagrees'] and pl['sample'] == 1   # one sampled a sentence at least
    hid = [w for w in W if w['shown'] is False]; assert len(hid) == 1 and pl['hidden'] == 1
    tmp = tempfile.mkdtemp(); xf = os.path.join(tmp, 'f.xlsx'); SH.build(json.loads(json.dumps(fd)), xf, {'rate': 0.0})
    wb = load_workbook(xf); ws = wb['Kelimeler']; hdr = [c.value for c in ws[1]]; keys = [ws.cell(row=r, column=hdr.index('_key') + 1).value for r in range(2, ws.max_row + 1)]
    assert keys.count('1:c') == 1 and len(keys) == 1 + 3 + 1   # the grey sentence row, three word rows, one certain line
    d0, rows0, _, _ = load_sheet(xf); R0 = score(d0, rows0, set(), set(), 'selftest')
    g0 = {w['i']: w for w in R0['records'][0]['expect']['words']}; h = hid[0]['i']
    assert g0[h]['shown'] is False and g0[h]['status']['role'] == 'unreviewed (focus: not shown)' and 'role' not in g0[h] and SH.unscored(g0[h]['status']['role'])
    assert all(g0[w['i']]['shown'] for w in W if w['shown']) and R0['tally']['words not shown (focus) — unreviewed unless written on the certain line'] == 1
    r_c = keys.index('1:c') + 2; ws.cell(row=r_c, column=hdr.index('✎ Doğru görev · correct role') + 1, value=f'#{h} = mef\'ûlün bih'); wb.save(xf)
    d1, rows1, _, _ = load_sheet(xf); R1 = score(d1, rows1, set(), set(), 'selftest')
    g1 = {w['i']: w for w in R1['records'][0]['expect']['words']}
    assert g1[h]['role'] == 'maful' and g1[h]['status']['role'] == 'corrected' and g1[h]['status']['case'] == 'unreviewed (focus: not shown)' and R1['stat']['role']['n'] == R0['stat']['role']['n'] + 1
    # (v380) «—» in the case column: no value and no figure, and it stays so when the gold is read back; a blank cell is still «confirmed», an unreadable answer still counted
    cd = {'mode': 'bare', 'sentences': [{'n': 1, 'id': 'd-001', 'split': 'train', 'raw': 'a b c', 'words': [word(i, 'زيد', 'زَيْدٌ', 'likely', 'likely') for i in (1, 2, 3)]}]}
    R2 = score(cd, {(1, 1): {'case_gold': '—'}, (1, 2): {'case_gold': ''}, (1, 3): {'case_gold': 'xyz'}}, {1}, set(), 'selftest'); g2 = R2['records'][0]['expect']['words']
    assert 'case' not in g2[0] and g2[0]['status']['case'] == SH.DASH_CASE and SH.unscored(SH.DASH_CASE) and SH.not_a_label(SH.DASH_CASE) and 'confirmed' not in SH.DASH_CASE
    assert g2[1]['case'] == 'marfu' and g2[1]['status']['case'] == 'confirmed' and g2[2]['case'] == 'text:xyz' and R2['stat']['case']['n'] == 2
    r2, _, _ = rows_from_gold(cd, {'d-001': R2['records'][0]}); assert r2[(1, 1)]['case_gold'] == '?' and r2[(1, 2)]['case_gold'] == 'merfû'
    assert score(cd, r2, {1}, set(), 'selftest')['stat']['case']['n'] == 2
    print('selftest OK')

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('sheet', nargs='?'); ap.add_argument('extra', nargs='*')
    ap.add_argument('--out'); ap.add_argument('--jsonl', default=os.path.join(ROOT, 'content/eval/owner_sentences.jsonl'))
    ap.add_argument('--source', default='owner-2026-12-10'); ap.add_argument('--analysis'); ap.add_argument('--no-jsonl', action='store_true')
    ap.add_argument('--fill-from'); ap.add_argument('--selftest', action='store_true'); ap.add_argument('--picture', action='store_true')
    ap.add_argument('--second-check', help='second_check.jsonl: C rows count as engine errors (gold = the checker\'s answer), D held, E not counted')
    ap.add_argument('--rulings', help='the second-check sheet with the owner\'s «✎ Karar» column (M / S / K / his answer); needs --second-check')
    ap.add_argument('--gold', help='(v372-RUL) score --analysis A.json against this gold jsonl (no sheet): the owner\'s rulings as the gold holds them')
    ap.add_argument('--set', help='with --gold: only the records of this set (ibare, kanal, kanal3, …)')
    a = ap.parse_args()
    if a.selftest: return selftest()
    if a.gold:
        if not a.analysis: ap.error('--gold needs --analysis DIR/owner_analysis.json')
        doc = json.load(open(a.analysis, encoding='utf-8'))
        gold = {json.loads(l)['id']: json.loads(l) for l in open(a.gold, encoding='utf-8') if l.strip()}
        rows, done, skipped = rows_from_gold(doc, gold, a.set)
        if skipped: print(f'  records whose words differ from the analysis — not scored: {len(skipped)}')
        R = score(doc, rows, done, set(), 'gold ' + os.path.basename(a.gold))
        out = a.out or os.path.join(os.path.dirname(os.path.abspath(a.analysis)), 'owner_score')
        print(report(R, 'gold ' + os.path.basename(a.gold) + (' · set ' + a.set if a.set else ''), out)); print(f"\n  → {os.path.join(out, 'owner_score.txt')} · owner_score.json"); return
    if a.picture:   # SHEET may be the .xlsx or the owner_analysis.json
        doc = json.load(open(a.sheet, encoding='utf-8')) if a.sheet.endswith('.json') else load_sheet(a.sheet)[0]
        out = a.out or os.path.join(os.path.dirname(os.path.abspath(a.sheet)), 'owner_score')
        print(picture(doc, out)); print(f"\n  → {os.path.join(out, 'owner_picture.txt')} · owner_picture.json"); return
    if a.fill_from: return fill_from(a.fill_from, a.sheet, a.extra[0])
    if not a.sheet: ap.error('the corrected sheet is needed')
    doc, rows, done, seen = load_sheet(a.sheet, a.analysis)
    second = rulings = None
    if a.rulings and not a.second_check: ap.error('--rulings needs --second-check')
    if a.second_check:
        second, order = load_second_check(a.second_check)
        if a.rulings: rulings = load_rulings(a.rulings, second, order); print(f'  rulings read: {len(rulings)} word-fields')
    R = score(doc, rows, done, seen, a.source, second, rulings)
    out = a.out or os.path.join(os.path.dirname(os.path.abspath(a.sheet)), 'owner_score')
    print(report(R, a.source, out))
    print(f"\n  → {os.path.join(out, 'owner_score.txt')} · owner_score.json")
    if not a.no_jsonl:
        k, n = write_jsonl(a.jsonl, R['records'])
        print(f"  → {a.jsonl}: {n} gold records (source «{a.source}», by «owner», split «» — kept out of training until the split is decided){f'; {k} other records kept' if k else ''}")

if __name__ == '__main__':
    main()
