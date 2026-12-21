#!/usr/bin/env python3
"""tools/owner_rulings_apply.py — (v372-RUL) the owner's RULINGS on a second-check sheet, into his gold.

The second check (v371-R) sends the owner a sheet of the places where it disagrees with his gold («İkinci kontrol»: «GENEL KARARLAR», one
ruling for every listed place, then one row per word-field) with a yellow «✎ Karar» column: M = the engine is right · S = his own answer is
right · K = the second check is right · or his answer written out · BLANK = the current gold stays. He answers in free Turkish, so a ruling
is first READ into a decision a human can check, then applied:

    python3 tools/owner_rulings_apply.py extract SHEET.xlsx --set ibare --out RULINGS.json
        every row of the sheet (its places resolved against the gold), his ruling verbatim, and a «kind» where the cell says it alone
        (blank → unruled; «M» / «S» / «K»; a ticked «True» → K, marked «auto»); every other row has «kind»: null — READ it and fill in
    python3 tools/owner_rulings_apply.py apply RULINGS.json [--gold content/eval/owner_sentences.jsonl] [--dry-run]
        writes the decisions into the gold (a row with «kind»: null is refused) and prints what changed, by kind
    python3 tools/owner_rulings_apply.py --selftest

A row's decision (RULINGS.json «rows»[k]):
    kind     M | S | K | written | either | misprint | clarify | unruled
    set      {gold key: value} — the gold's own codes (vowelled, role, case, root, form, bab, tense, mood, voice, sigha); the row's own field
             and any field that follows from it (a vowel ruled manṣūb makes the case «mansub»); a place may carry its own «set» (a general row
             whose places differ)
    alts     {gold key: [values]} — with «either»: the readings he allows besides the gold (NO_VALUE «∅» = no value at all)
    reading  with «misprint»: the word the source should have printed
    follows  a BLANK row carried by the ruling of the row it depends on («023 · #13»): its kind is that row's
    note     how the ruling was read (shown with the gold)
Statuses written (per field, CLAUDE.md «v372-RUL»): «ruled (owner DATE): KIND[ · follows ROW]», «either (owner DATE)», «misprint (owner
DATE)», «owner to clarify», «unruled (second check C|D|E)». A blank C row keeps the value the gold has (the checker's answer, written in by
the scorer's --second-check); a blank D / E row stays held. Each touched word gets «rulings»: {field: {ruledAt, kind, row, ruling, note}}
(and «alts» / «misprint» / «pending»); each touched record a «ruledAt». THE TEST FIREWALL: the owner's TEST records are ruled like the rest,
but this tool never prints their words — they are counted.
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
from owner_sentences_sheet import nfc, bare, fold, FIELD_TR, VERB_KEYS, ROLE_LBL, FORMS, VOID, NO_VALUE  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GOLD = os.path.join(ROOT, 'content/eval/owner_sentences.jsonl')
KINDS = ('M', 'S', 'K', 'written', 'either', 'misprint', 'clarify', 'unruled')

# ---- reading the sheet ------------------------------------------------------------------------------------------------------------
def read_sheet(path):
    from openpyxl import load_workbook
    ws = load_workbook(path, data_only=True).worksheets[0]
    rows = list(ws.iter_rows(values_only=True))
    h = next(i for i, r in enumerate(rows) if r and str(r[0] or '').strip() == 'Kayıt · #')
    hdr = [str(c or '').strip() for c in rows[h]]
    col = lambda name: next(j for j, x in enumerate(hdr) if x.startswith(name) or name in x)
    C = {'word': col('Kelime'), 'cls': col('Tür'), 'field': col('Alan'), 'engine': col('Motor'), 'owner': col('Sizin'), 'second': col('İkinci'),
         'reason': col('Gerekçe'), 'ruling': col('Karar')}
    out = []; rec = None
    for n, r in enumerate(rows[h + 1:], h + 2):
        a = str(r[0] or '').strip()
        m_rec = re.match(r'^([a-z0-9]+-\d+)\s*·\s*(train|test|)\b', a)
        if m_rec: rec = m_rec.group(1); continue
        m_g = re.match(r'^(\d+) yer$', a); m_r = re.match(r'^(\d+)\s*·\s*#(\d+)$', a)
        if not (m_g or m_r): continue
        cell = lambda k: '' if r[C[k]] is None else (r[C[k]] if isinstance(r[C[k]], bool) else nfc(str(r[C[k]])).strip())
        row = {'n': n, 'row': a, 'general': bool(m_g), 'class': cell('cls'), 'field': cell('field'), 'word': cell('word'), 'engine': cell('engine'),
               'owner': cell('owner'), 'second': cell('second'), 'reason': cell('reason'), 'ruling': cell('ruling')}
        if m_g:
            places = []
            yer = row['reason'].split('Yerler:', 1)[1] if 'Yerler:' in row['reason'] else ''
            for part in yer.split(' · '):
                m = re.match(r'\s*(\d+)#(\d+)\s+(\S+)(?:\s*→\s*(.+))?', part)
                if m: places.append({'rec': m.group(1), 'i': int(m.group(2)), 'word': m.group(3), 'value': (m.group(4) or '').strip()})
            if len(places) != int(m_g.group(1)): sys.exit(f'sheet row {n}: «{a}» lists {len(places)} places')
            row['places'] = places
        else:
            if not rec or not rec.endswith('-' + m_r.group(1)) and not rec.endswith('-' + m_r.group(1).zfill(3)): sys.exit(f'sheet row {n}: «{a}» under no record header')
            row['places'] = [{'id': rec, 'i': int(m_r.group(2)), 'word': row['word']}]
        out.append(row)
    return out

def resolve(rows, set_prefix, gold):
    """each place's record id; the place's word must be the gold word's typed form (the sheet and the gold are the same set)"""
    for row in rows:
        for p in row['places']:
            if 'id' not in p:
                cand = [i for i in gold if i.startswith(set_prefix + '-') and re.sub(r'^.*-0*', '', i) == p['rec'].lstrip('0')]
                if len(cand) != 1: sys.exit(f"sheet row {row['n']}: place {p['rec']}#{p['i']} → {cand}")
                p['id'] = cand[0]; del p['rec']
            r = gold.get(p['id'])
            if not r: sys.exit(f"sheet row {row['n']}: {p['id']} is not in the gold")
            W = r['expect']['words']
            if not (1 <= p['i'] <= len(W)) or fold(W[p['i'] - 1]['typed']) != fold(p['word']):
                sys.exit(f"sheet row {row['n']}: {p['id']}#{p['i']} is «{W[p['i'] - 1]['typed'] if 1 <= p['i'] <= len(W) else '?'}», the sheet says «{p['word']}»")
            p['split'] = r.get('split', '')
    return rows

def auto_kind(row):
    k = row['ruling']
    if k is True: return 'K', True
    if k in ('', None, False): return 'unruled', True
    if str(k).strip().upper() in ('M', 'S', 'K'): return str(k).strip().upper(), True
    return None, False

def cmd_extract(a):
    gold = load_gold(a.gold)
    rows = resolve(read_sheet(a.sheet), a.set, gold)
    for row in rows:
        k, auto = auto_kind(row)
        row['kind'] = k
        if k and k != 'unruled' and auto: row['auto'] = True
        if row['ruling'] is True: row['ruling'] = 'True'
    doc = {'_': 'tools/owner_rulings_apply.py — the owner\'s rulings on a second-check sheet, READ into decisions; fill every «kind»: null, then apply',
           'sheet': os.path.basename(a.sheet), 'set': a.set, 'ruledAt': a.date, 'rows': rows}
    json.dump(doc, open(a.out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    c = Counter(r['kind'] or 'TO READ' for r in rows)
    print(f'  {len(rows)} rows ({sum(len(r["places"]) for r in rows)} places) → {a.out}: ' + ' · '.join(f'{k} {v}' for k, v in sorted(c.items())))

# ---- the gold ---------------------------------------------------------------------------------------------------------------------
def load_gold(path):
    return {json.loads(l)['id']: json.loads(l) for l in open(path, encoding='utf-8') if l.strip()}

CASE_RE = re.compile(r'^(marfu|mansub|majrur|majzum|mabni(:(marfu|mansub|majrur|majzum|-))?)$')
def valid(k, v, w, misprint=False):
    if v == NO_VALUE: return True
    if k == 'vowelled': return bool(re.search('[\u064b-\u0652]', v)) and (misprint or fold(v) == fold(w['typed']))
    if k == 'role': return v in ROLE_LBL or v == 'notVerb'
    if k == 'case': return bool(CASE_RE.match(v))
    if k == 'root': return bool(re.fullmatch('[ء-ي]{2,4}', v))
    if k == 'form': return v in FORMS
    if k == 'bab': return v == VOID or v in (1, 2, 3, 4, 5, 6)
    if k == 'tense': return v in ('mazi', 'mudari', 'amr')
    if k == 'mood': return v in ('marfu', 'mansub', 'majzum')
    if k == 'voice': return v in ('maruf', 'majhul')
    if k == 'sigha': return isinstance(v, int) and 1 <= v <= 14
    return False

def put(w, k, v):
    if k in VERB_KEYS:
        w.setdefault('verb', {})[k] = v
    else:
        w[k] = v
        if k == 'role': w['roleAr'] = ROLE_LBL[v][0] if v in ROLE_LBL else ''
def drop(w, k):
    if k in VERB_KEYS: (w.get('verb') or {}).pop(k, None)
    else:
        w.pop(k, None)
        if k == 'role': w['roleAr'] = ''

def label(row): return row['row'].replace(' · ', '').replace(' ', '') if not row['general'] else row['row'] + ' (' + row['word'] + ')'

def apply(doc, gold, today=None):
    """→ (changed records, tally, report lines). Every decision is checked before anything is written."""
    date = doc.get('ruledAt') or today
    by_row = {r['row'] + '|' + r['field']: r for r in doc['rows']}
    tally = Counter(); changes = []; lines = []; touched = set(); groups = []
    bad = [r for r in doc['rows'] if r.get('kind') not in KINDS]
    if bad: sys.exit('rows not read yet (kind null or unknown): ' + ', '.join(f"{r['row']} {r['field']}" for r in bad))
    for row in doc['rows']:
        kind = row['kind']; fk = FIELD_TR[row['field']]
        gov = None
        if row.get('follows'):
            gov = next((r for r in doc['rows'] if r['row'] == row['follows'] and not r['general']), None)
            if gov is None: sys.exit(f"{row['row']}: follows «{row['follows']}», no such row")
        nplace = Counter()
        for p in row['places']:
            r = gold[p['id']]; w = r['expect']['words'][p['i'] - 1]; st = w.setdefault('status', {})
            sset = dict(row.get('set') or {}); sset.update(p.get('set') or {})
            before = json.dumps({k: SH.gold_get(w, k) for k in set(sset) | {fk}} | {'_st': {k: st.get(k) for k in set(sset) | {fk}}}, ensure_ascii=False, sort_keys=True)
            rec = {'ruledAt': date, 'kind': kind, 'row': row['row'], 'ruling': row['ruling'] if not gov else gov['ruling'], 'note': row.get('note', '')}
            if gov: rec['follows'] = row['follows']
            if kind == 'unruled':
                cls = row['class']
                st[fk] = f'unruled (second check {cls})'
                if cls in ('D', 'E'): drop(w, fk)
                w.setdefault('pending', {})[fk] = {'engine': row['engine'], 'owner': row['owner'], 'second': row['second'], 'class': cls}
            elif kind == 'clarify':
                drop(w, fk); st[fk] = 'owner to clarify'
                w.setdefault('pending', {})[fk] = {'engine': row['engine'], 'owner': row['owner'], 'second': row['second'], 'class': row['class'], 'ruling': row['ruling']}
            elif kind == 'misprint':
                if not row.get('reading'): sys.exit(f"{row['row']}: a misprint needs its «reading»")
                drop(w, fk); st[fk] = f'misprint (owner {date})'
                w['misprint'] = {'field': fk, 'reading': row['reading'], 'typed': w['typed']}
            else:
                if fk not in sset: sys.exit(f"{row['row']} {row['field']}: «{kind}» but no value for «{fk}» in «set»")
                for k, v in sset.items():
                    if not valid(k, v, w): sys.exit(f"{row['row']} {p['id']}#{p['i']}: «{k}» = «{v}» is not a gold value for «{w['typed']}»")
                for k, v in (row.get('alts') or {}).items():
                    for x in v:
                        if not valid(k, x, w): sys.exit(f"{row['row']} {p['id']}#{p['i']}: alternative «{k}» = «{x}» is not a gold value")
                for k, v in sset.items():
                    put(w, k, v)
                    head = f'either (owner {date})' if k in (row.get('alts') or {}) else f"ruled (owner {date}): {kind}{' (general)' if row['general'] else ''}"
                    if gov: head += f" · follows {row['follows'].replace(' · ', '')}"
                    elif k != fk: head += f" · follows the ruling on the {fk}"
                    st[k] = head
                    if k != fk: w.setdefault('rulings', {})[k] = dict(rec, note=(rec['note'] + ' ' if rec['note'] else '') + f'(follows the ruling on the {fk})')
                    w.get('pending', {}).pop(k, None)
                for k in (row.get('alts') or {}):
                    if k not in sset:   # a field he allows two readings of, its value as the gold has it
                        st[k] = f'either (owner {date}) · follows the ruling on the {fk}'
                        w.setdefault('rulings', {})[k] = dict(rec, note=(rec['note'] + ' ' if rec['note'] else '') + f'(follows the ruling on the {fk})')
                if row.get('alts'): w.setdefault('alts', {}).update({k: list(v) for k, v in row['alts'].items()})
                for k in [k for k in (w.get('pending') or {}) if k in sset]: w['pending'].pop(k)
                if 'pending' in w and not w['pending']: del w['pending']
            w.setdefault('rulings', {})[fk] = rec
            after = json.dumps({k: SH.gold_get(w, k) for k in set(sset) | {fk}} | {'_st': {k: st.get(k) for k in set(sset) | {fk}}}, ensure_ascii=False, sort_keys=True)
            ch = json.loads(before) != json.loads(after)
            vb = {k: v for k, v in json.loads(before).items() if k != '_st'}; va = {k: v for k, v in json.loads(after).items() if k != '_st'}
            vchanged = vb != va
            touched.add(p['id']); r['ruledAt'] = date
            tally[kind + (' (follows)' if gov else '')] += 1; nplace['test' if p['split'] == 'test' else 'train'] += 1
            if vchanged: tally['values changed'] += 1
            if p['split'] != 'test':
                changes.append(f"  {p['id']}#{p['i']} {w['typed']} [{row['field']}] {kind}{' · follows ' + row['follows'] if gov else ''}: "
                               + (', '.join(f"{k} {vb.get(k)!s} → {va.get(k)!s}" for k in va if vb.get(k) != va.get(k)) if vchanged else 'value unchanged') + ('' if ch else ' (already so)'))
            else: tally['places on TEST records (not shown)'] += 1
        if row['general']: groups.append((row['row'], row['word'], row['field'], row['class'], kind, dict(nplace)))
    for i in touched:
        r = gold[i]; r['expect']['vowelled'] = ' '.join(x.get('vowelled') or x['typed'] for x in r['expect']['words'])
    return touched, tally, changes, groups

def write_gold(path, gold):
    order = [json.loads(l)['id'] for l in open(path, encoding='utf-8') if l.strip()]
    with open(path, 'w', encoding='utf-8') as fh:
        for i in order: fh.write(json.dumps(gold[i], ensure_ascii=False) + '\n')

def cmd_apply(a):
    doc = json.load(open(a.rulings, encoding='utf-8')); gold = load_gold(a.gold)
    for row in doc['rows']:
        for p in row['places']:
            if p['id'] not in gold: sys.exit(f"{row['row']}: {p['id']} not in {a.gold}")
    touched, tally, changes, groups = apply(doc, gold, a.date)
    print(f"RULINGS {doc.get('sheet')} (set {doc.get('set')}, ruled {doc.get('ruledAt')}): {len(doc['rows'])} rows, {sum(len(r['places']) for r in doc['rows'])} places, {len(touched)} records")
    print('  by kind (places): ' + ' · '.join(f'{k} {v}' for k, v in sorted(tally.items())))
    print('  general rows: ' + ' | '.join(f"{g[0]} {g[1]} [{g[2]} {g[3]}] → {g[4]} ({', '.join(f'{k} {v}' for k, v in sorted(g[5].items()))})" for g in groups))
    clar = [f"{r['row']} {r['field']}" for r in doc['rows'] if r['kind'] == 'clarify' and all(p['split'] != 'test' for p in r['places'])]
    if clar: print('  OWNER TO CLARIFY: ' + ' · '.join(clar))
    print('\n'.join(changes))
    if a.dry_run: print('  (dry run: nothing written)'); return
    write_gold(a.gold, gold); print(f'  → {a.gold}: {len(touched)} records rewritten')

# ---- the selftest -----------------------------------------------------------------------------------------------------------------
def selftest():
    W = lambda **k: dict({'i': 1, 'word': 'x', 'typed': 'وحفظ', 'status': {'vowelled': 'held (second check E)', 'role': 'confirmed', 'case': 'confirmed'},
                          'role': 'mubtada', 'case': 'marfu', 'roleAr': ''}, **k)
    g = {'t-001': {'id': 't-001', 'split': 'train', 'expect': {'vowelled': '', 'words': [W(), W(i=2, typed='قلد', status={'vowelled': 'held (second check E)'}),
                                                                                    W(i=3, typed='المرجوع', status={'vowelled': 'held (second check E)'}),
                                                                                    W(i=4, typed='علم', vowelled='عَلِمَ', verb={'voice': 'maruf'}, status={'vowelled': 'corrected', 'voice': 'confirmed'}),
                                                                                    W(i=5, typed='جهل', vowelled='جَهْلٍ', status={'vowelled': 'corrected'})]}}}
    P = lambda i, t: [{'id': 't-001', 'i': i, 'word': t, 'split': 'train'}]
    base = dict(general=False, engine='e', owner='o', second='s', reason='', ruling='r', **{'class': 'E'})
    doc = {'ruledAt': '2026-12-21', 'rows': [
        dict(base, row='001 · #1', field='hareke', places=P(1, 'وحفظ'), kind='written', set={'vowelled': 'وَحِفْظَ', 'role': 'atf', 'case': 'mansub'}),
        dict(base, row='001 · #2', field='hareke', places=P(2, 'قلد'), kind='unruled'),
        dict(base, row='001 · #3', field='hareke', places=P(3, 'المرجوع'), kind='misprint', reading='الرُّجُوعِ'),
        dict(base, row='001 · #4', field='hareke', places=P(4, 'علم'), kind='either', set={'vowelled': 'عُلِمَ', 'voice': 'majhul'}, alts={'vowelled': ['عَلِمَ'], 'voice': ['maruf']}),
        dict(base, row='001 · #5', field='hareke', places=P(5, 'جهل'), kind='unruled', **{'class': 'C'})]}
    t, tally, ch, gr = apply(doc, g)
    w = g['t-001']['expect']['words']
    assert w[0]['vowelled'] == 'وَحِفْظَ' and w[0]['role'] == 'atf' and w[0]['case'] == 'mansub' and w[0]['status']['vowelled'] == 'ruled (owner 2026-12-21): written'
    assert w[0]['status']['case'].startswith('ruled (owner 2026-12-21): written · follows') and w[0]['roleAr'] == 'مَعْطُوفٌ' and w[0]['rulings']['vowelled']['ruling'] == 'r'
    assert 'vowelled' not in w[1] and w[1]['status']['vowelled'] == 'unruled (second check E)' and w[1]['pending']['vowelled']['second'] == 's'
    assert 'vowelled' not in w[2] and w[2]['misprint']['reading'] == 'الرُّجُوعِ' and w[2]['status']['vowelled'] == 'misprint (owner 2026-12-21)'
    assert w[3]['vowelled'] == 'عُلِمَ' and w[3]['verb']['voice'] == 'majhul' and w[3]['alts'] == {'vowelled': ['عَلِمَ'], 'voice': ['maruf']} and w[3]['status']['vowelled'] == 'either (owner 2026-12-21)' and w[3]['status']['voice'].startswith('either (owner 2026-12-21) · follows')
    assert w[4]['vowelled'] == 'جَهْلٍ' and w[4]['status']['vowelled'] == 'unruled (second check C)'
    assert g['t-001']['expect']['vowelled'].split()[:3] == ['وَحِفْظَ', 'قلد', 'المرجوع'] and g['t-001']['ruledAt'] == '2026-12-21'
    assert SH.unscored('misprint (owner 2026-12-21)') and SH.unscored('owner to clarify') and SH.unscored('unruled (second check D)') and not SH.unscored('unruled (second check C)')
    assert SH.not_a_label('unruled (second check C)') and not SH.not_a_label('either (owner 2026-12-21)') and not SH.not_a_label('ruled (owner 2026-12-21): K')
    # the gold's codes written as answers read back to the same codes (the scorer's --gold mode stands on this)
    for k, vals in (('role', list(ROLE_LBL)), ('case', ['marfu', 'mansub', 'majrur', 'majzum', 'mabni', 'mabni:-', 'mabni:marfu', 'mabni:mansub', 'mabni:majrur', 'mabni:majzum']),
                    ('bab', [1, 2, 3, 4, 5, 6, VOID]), ('form', FORMS), ('voice', ['maruf', 'majhul']), ('sigha', list(range(1, 15)))):
        rd = {'role': SH.read_role, 'case': SH.read_case, 'bab': lambda x: VOID if SH.is_dash(x) else SH.read_bab(x), 'form': SH.read_form, 'voice': SH.read_voice, 'sigha': SH.read_sigha}[k]
        for v in vals: assert rd(SH.answer_of(k, v)) == v, (k, v, SH.answer_of(k, v), rd(SH.answer_of(k, v)))
    for t, m in (('mazi', None), ('amr', None), ('mudari', 'marfu'), ('mudari', 'mansub'), ('mudari', 'majzum')):
        assert SH.read_tense(SH.answer_of('tense', t, m))[:2] == (t, m)
    print('selftest OK')

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--selftest', action='store_true')
    sub = ap.add_subparsers(dest='cmd')
    e = sub.add_parser('extract'); e.add_argument('sheet'); e.add_argument('--set', required=True); e.add_argument('--out', required=True)
    e.add_argument('--gold', default=GOLD); e.add_argument('--date', default=datetime.date.today().isoformat())
    p = sub.add_parser('apply'); p.add_argument('rulings'); p.add_argument('--gold', default=GOLD); p.add_argument('--dry-run', action='store_true')
    p.add_argument('--date', default=datetime.date.today().isoformat())
    a = ap.parse_args()
    if a.selftest: return selftest()
    if a.cmd == 'extract': return cmd_extract(a)
    if a.cmd == 'apply': return cmd_apply(a)
    ap.print_help()

if __name__ == '__main__':
    main()
