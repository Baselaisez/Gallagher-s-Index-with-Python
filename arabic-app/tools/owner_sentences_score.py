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

The sheet's rule: an EMPTY «✎» cell = the engine is right (confirmed by the owner), «?» = unsure (not scored), anything else = the
owner's answer. Only sentences marked in «✎ Bitti» are read (all of them, when none is marked). The owner's own vowels, where he typed
the sentence vowelled and left «✎ Doğru hareke» empty, are his answer for the vowelling.

Writes DIR/owner_score.txt (the report), DIR/owner_score.json, and the gold records (split «», kept out of every training set until the
coordinator decides the split).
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
                                   read_voice, read_sigha, root_key, COARSE, ROLE_LBL, CASE_LBL, COLS, LISTS)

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
    rows = {}
    done = set(); seen_sent = set()
    for row in ws.iter_rows(min_row=2, values_only=True):
        v = {colk[j]: row[j] for j in range(len(row)) if j in colk}
        key = str(v.get('key') or '').strip()
        if not key:
            sn, wi = v.get('sn'), v.get('wi')
            if sn in (None, ''): continue
            key = f'{int(sn)}:{int(wi) if wi not in (None, "") else 0}'
        sn, wi = (int(x) for x in key.split(':'))
        if wi == 0:
            seen_sent.add(sn)
            if str(v.get('done') or '').strip(): done.add(sn)
            continue
        rows[(sn, wi)] = {k: ('' if x is None else str(x).strip()) for k, x in v.items()}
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

def score(doc, rows, done, seen, source):
    sents = doc['sentences']; mode = doc.get('mode', 'bare')
    reviewed = [s for s in sents if s['n'] in done] if done else list(sents)
    all_marked = not done
    stat = {f: Counter() for f in ORDER}           # n, right, certain, certainWrong, silent
    sstat = {f: Counter() for f in ORDER}          # sentence-level: n, right
    errors = []; records = []; warnings = []
    for s in reviewed:
        sent_ok = {}
        rec_words = []
        for w in s['words']:
            row = rows.get((s['n'], w['i']), {})
            z = w.get('zabt') or {}; ir = w.get('irab') or {}; V = w.get('verb'); ml = w.get('ml') or {}
            gw = {'i': w['i'], 'word': w['bare'], 'typed': w['typed'], 'status': {}}
            def put(field, eng, gold, right, tier, ex=None, status='confirmed'):
                if right is None: return
                st = stat[field]; st['n'] += 1; st['right'] += bool(right)
                if tier == 'certain': st['certain'] += 1; st['certainWrong'] += (not right)
                sent_ok[field] = sent_ok.get(field, True) and bool(right)
                if not right:
                    errors.append({'id': f"{s['n']}:{w['i']}", 'sentence': s['n'], 'field': field, 'engine': ENGINE[field], 'word': w['typed'], 'eng': eng, 'gold': gold,
                                   'tier': tier or '', 'phen': phenomena(w, field, str(eng), str(gold)) if field in ('vowel', 'ending') else phenomena(w, field, '', ''),
                                   'rule': z.get('rule', ''), 'src': z.get('src', ''), 'line': (ir.get('ar') or '')[:160], 'ctx': s.get('vowelled', ''), **(ex or {})})
            # ── the vowelling
            g = row.get('v_gold', ''); eng = z.get('out', '')
            if g == '?' or not eng: gold = None
            elif g and not re.search('[\u064b-\u0652]', g):   # a correction with no vowel at all says nothing about the vowelling
                warnings.append(f"{s['n']}:{w['i']} vowels «{g}» carry no mark — not scored"); gold = None
            elif g: gold, stv = g, 'corrected'
            elif mode == 'bare' and re.search('[ً-ْ]', w['typed']): gold, stv = w['typed'], 'typed by the owner'
            else: gold, stv = eng, 'confirmed'
            if gold is not None:
                gw['vowelled'] = gold; gw['status']['vowelled'] = stv
                put('vowel', eng, gold, judge(gold, eng), z.get('tier'), status=stv)
                if units(gold) and [x[0] for x in units(gold)] == [x[0] for x in units(eng)] and (ending(gold) or stv == 'confirmed'):
                    put('ending', eng, gold, ending(gold) == ending(eng), z.get('tier'))
            # ── the role and the case
            g = row.get('role_gold', ''); er = ir.get('role') if ir else None
            groe = None
            if g and g != '?':
                groe = read_role(g)
                if groe is None: warnings.append(f"{s['n']}:{w['i']} role «{g}» not read — kept as text, counted against the engine"); groe = 'text:' + g
                put('role', er or '(none)', groe, groe == er, ir.get('tier'))
                gw['role'] = groe; gw['status']['role'] = 'corrected'
            elif not g and er:
                put('role', er, er, True, ir.get('tier')); gw['role'] = er; gw['status']['role'] = 'confirmed'
            g = row.get('case_gold', ''); ec = ir.get('case') if ir else ''
            if g and g != '?':
                gc = read_case(g)
                if gc is None: warnings.append(f"{s['n']}:{w['i']} case «{g}» not read"); gc = 'text:' + g
                put('case', ec or '(none)', gc, bool(same_case(ec, gc)), ir.get('tier')); gw['case'] = gc; gw['status']['case'] = 'corrected'
            elif not g and ec:
                put('case', ec, ec, True, ir.get('tier')); gw['case'] = ec; gw['status']['case'] = 'confirmed'
            if ir: gw['roleAr'] = ROLE_LBL.get(gw.get('role'), ('',))[0]
            # ── the verb
            gv = {}
            if gw.get('role') not in (None, 'verb'): V = None   # the owner reads it as no verb: the verb's fields are not the engine's to be scored on
            if V or any(row.get(k) not in (None, '', '?') for k in ('root_gold', 'bab_gold', 'form_gold', 'tense_gold', 'voice_gold', 'sigha_gold')):
                V = V or {}; F = V.get('finder') or {}; cj = V.get('conj') or {}
                ok = {}
                def vf(field, col, eng, reader, tier, cmp=lambda a, b: a == b):
                    g = row.get(col, '')
                    if g == '?': return None
                    if g:
                        gg = reader(g)
                        if gg is None: warnings.append(f"{s['n']}:{w['i']} {field} «{g}» not read"); gg = 'text:' + g
                        put(field, eng if eng not in (None, '', 0) else '(none)', gg, cmp(eng, gg), tier); gv[field] = gg; gw['status'][field] = 'corrected'; ok[field] = cmp(eng, gg); return gg
                    if eng not in (None, '', 0):
                        put(field, eng, eng, True, tier); gv[field] = eng; gw['status'][field] = 'confirmed'; ok[field] = True; return eng
                    return None
                ftier = F.get('tier', '')
                vf('root', 'root_gold', root_key(V.get('root')), root_key, ftier)
                gform = vf('form', 'form_gold', V.get('form'), read_form, ftier)
                if (gform or V.get('form')) == 'I':
                    btier = 'certain' if V.get('babBy') == 'RootFinder (the shelf)' and ftier == 'certain' else cj.get('tier', '')
                    vf('bab', 'bab_gold', V.get('babNo') or None, read_bab, btier)
                tg = row.get('tense_gold', '')
                if tg and tg != '?':
                    t_, m_, v_ = read_tense(tg)
                    if t_: put('tense', V.get('tense') or '(none)', t_, t_ == V.get('tense'), ''); gv['tense'] = t_; gw['status']['tense'] = 'corrected'; ok['tense'] = t_ == V.get('tense')
                    else: warnings.append(f"{s['n']}:{w['i']} tense «{tg}» not read")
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
            rec_words.append(gw)
        for f, okk in sent_ok.items(): sstat[f]['n'] += 1; sstat[f]['right'] += okk
        gold_sent = ' '.join(x.get('vowelled') or x['typed'] for x in rec_words)
        records.append({'id': f"{source}:{s['n']}", 'text': ' '.join(w['typed'] for w in s['words']), 'vowelled': bool(s.get('typedVowelled')),
                        'source': {'book': source, 'by': 'owner', 'file': os.path.basename(doc.get('input', '')), 'line': s.get('line')},
                        'verse': False, 'kind': 'sentence', 'by': 'owner', 'split': '',
                        'expect': {'vowelled': gold_sent, 'words': rec_words},
                        'engine': {'vowelled': s.get('vowelled', ''), 'mode': mode, 'made': doc.get('made', '')}})
    return {'reviewed': len(reviewed), 'sentences': len(sents), 'allMarked': all_marked, 'stat': stat, 'sstat': sstat, 'errors': errors, 'records': records, 'warnings': warnings}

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
    L.append(f"{'field':8} {'engine / model':52} {'words':>6} {'right':>6} {'acc':>8} {'sent. right':>12} {'CERTAIN':>8} {'cert. wrong':>11} {'cert. prec.':>11}")
    for f in ORDER:
        st, ss = S[f], R['sstat'][f]
        if not st['n']: continue
        L.append(f"{f:8} {ENGINE[f]:52} {st['n']:6} {st['right']:6} {pct(st['right'], st['n']):>8} {str(ss['right']) + '/' + str(ss['n']):>7} {pct(ss['right'], ss['n']):>5}"
                 f" {st['certain']:8} {st['certainWrong']:11} {pct(st['certain'] - st['certainWrong'], st['certain']):>11}")
    cw = sum(S[f]['certainWrong'] for f in ORDER); cn = sum(S[f]['certain'] for f in ORDER)
    L.append(f"  CERTAIN and wrong — the number that matters most: {cw} of {cn} answers marked certain" + (' — ' + ', '.join(f"{f} {S[f]['certainWrong']}" for f in ORDER if S[f]['certainWrong']) if cw else ''))
    prim, phen = clusters(R['errors'])
    L.append('')
    L.append(f"WORK ORDER — {len(R['errors'])} errors in {len(prim)} clusters (engine · field · kind), largest first; ★ = the engine said CERTAIN")
    rank = lambda x: (x[0][1].startswith('ml_'), -sum(e['tier'] == 'certain' for e in x[1]) * 3 - len(x[1]), ORDER.index(x[0][1]), x[0][2])   # the engines, then the models' hints
    hint_head = False
    for k, (key, es) in enumerate(sorted(prim.items(), key=rank), 1):
        if key[1].startswith('ml_') and not hint_head:
            hint_head = True; L.append(''); L.append("THE MODELS' HINTS — where IrabModel's / BabModel's top choice misses the owner's answer (the fine-tuning's work order)")
        eng, f, sub = key; nc = sum(e['tier'] == 'certain' for e in es)
        L.append(f"{k:3}. [{eng}] {f}: {sub} — {len(es)} error{'s' if len(es) > 1 else ''}" + (f", {nc} ★certain" if nc else ''))
        for e in es[:6]:
            L.append(f"       {e['id']:>7}  {e['word']}  engine «{e['eng']}»  owner «{e['gold']}»  ({e['tier'] or '—'}{'★' if e['tier'] == 'certain' else ''})  in: {e['ctx']}")
        if len(es) > 6: L.append(f"       … and {len(es) - 6} more ({', '.join(e['id'] for e in es[6:20])})")
    L.append('')
    L.append('PHENOMENA — engine × what the word is (an error can carry several)')
    for (eng, p), es in sorted(phen.items(), key=lambda x: (-len(x[1]), x[0]))[:60]:
        L.append(f"  {len(es):4}  [{eng}] {p}  — {', '.join(sorted(set(e['id'] for e in es))[:12])}")
    if R['warnings']:
        L.append(''); L.append(f"answers not read ({len(R['warnings'])}): " + ' | '.join(R['warnings'][:20]))
    txt = '\n'.join(L)
    os.makedirs(out_dir, exist_ok=True)
    open(os.path.join(out_dir, 'owner_score.txt'), 'w', encoding='utf-8').write(txt + '\n')
    js = {'source': source, 'reviewed': R['reviewed'], 'sentences': R['sentences'],
          'engines': {f: {'engine': ENGINE[f], **dict(R['stat'][f]), 'sentences': dict(R['sstat'][f])} for f in ORDER if R['stat'][f]['n']},
          'clusters': [{'engine': k[0], 'field': k[1], 'kind': k[2], 'n': len(v), 'certain': sum(e['tier'] == 'certain' for e in v), 'examples': v[:12]} for k, v in sorted(prim.items(), key=lambda x: -len(x[1]))],
          'phenomena': [{'engine': k[0], 'phenomenon': k[1], 'n': len(v), 'ids': [e['id'] for e in v]} for k, v in sorted(phen.items(), key=lambda x: -len(x[1]))],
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

def selftest():
    assert read_role('fâil') == 'fail' and read_role("mef'ûlün bih · مَفْعُولٌ بِهِ") == 'maful' and read_role('مبتدأ') == 'mubtada' and read_role('muzâfun ileyh') == 'mudafIlayh'
    assert read_case('mahallen mansûb') == 'mabni:mansub' and read_case('mecrûr · مَجْرُورٌ') == 'majrur' and same_case('mabni:marfu', 'marfu') and same_case('mabni:mansub', 'mabni')
    assert read_bab('4 · semia · سَمِعَ يَسْمَعُ') == 4 and read_bab('nasara') == 1 and read_form('X') == 'X' and read_form('أَفْعَلَ') == 'IV' and read_form('فَعَّلَ') == 'II'
    assert read_tense('muzâri · meczûm') == ('mudari', 'majzum', None) and read_voice('meçhûl') == 'majhul' and read_sigha('3 · gâibûn') == 3 and read_sigha('gâibe') == 4
    assert root_key('ق و ل') == root_key('قول') and judge('الطالبُ', 'الطَّالِبُ') and not judge('الطالبُ', 'الطَّالِبَ') and judge('شيئاً', 'شَيْئًا') and judge('يكتبْ', 'يَكْتُبْ')
    print('selftest OK')

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('sheet', nargs='?'); ap.add_argument('extra', nargs='*')
    ap.add_argument('--out'); ap.add_argument('--jsonl', default=os.path.join(ROOT, 'content/eval/owner_sentences.jsonl'))
    ap.add_argument('--source', default='owner-2026-12-10'); ap.add_argument('--analysis'); ap.add_argument('--no-jsonl', action='store_true')
    ap.add_argument('--fill-from'); ap.add_argument('--selftest', action='store_true')
    a = ap.parse_args()
    if a.selftest: return selftest()
    if a.fill_from: return fill_from(a.fill_from, a.sheet, a.extra[0])
    if not a.sheet: ap.error('the corrected sheet is needed')
    doc, rows, done, seen = load_sheet(a.sheet, a.analysis)
    R = score(doc, rows, done, seen, a.source)
    out = a.out or os.path.join(os.path.dirname(os.path.abspath(a.sheet)), 'owner_score')
    print(report(R, a.source, out))
    print(f"\n  → {os.path.join(out, 'owner_score.txt')} · owner_score.json")
    if not a.no_jsonl:
        k, n = write_jsonl(a.jsonl, R['records'])
        print(f"  → {a.jsonl}: {n} gold records (source «{a.source}», by «owner», split «» — kept out of training until the split is decided){f'; {k} other records kept' if k else ''}")

if __name__ == '__main__':
    main()
