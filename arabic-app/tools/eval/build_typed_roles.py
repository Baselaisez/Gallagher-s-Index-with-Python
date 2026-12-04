#!/usr/bin/env python3
"""tools/eval/build_typed_roles.py — (v368-N) the ROLE half of content/eval/typed_sentences.jsonl.

The owner (2026-12-03): the sentence that is in NO story — typed or pasted by a user — must be read right. This script harvests the grammar
books' OWN example sentences from the ledgers (content/rules/coverage_{ibn_aqil,qawaid_al_irab,shudhur,shudhur_sharh,izhar,kafiya}.json: each
probe is a sentence cut from the book with the word its rule is about and what the line must say), drops every sentence that also occurs in
a story package (letters compared bare), and writes one JSON line per (sentence, word):

  {"id": "ibn_aqil:A12.1#0", "text": "<the sentence as the ledger holds it>", "vowelled": true|false,
   "source": {"book": "...", "ledger": "coverage_ibn_aqil.json", "entry": "A12.1", "file": "...", "line": 123},
   "verse": false, "expect": {"role": {"word": "<bare word>", "re": "<what the line must say, harakāt-free regex>", "not": "<optional>"}},
   "by": "nahw"}

Records of other agents (any "by" other than "nahw") already in the file are KEPT; this script replaces only its own. Nothing is composed:
every sentence is the ledger's, which the ledger builders cut from research/sources/ and prove there. Usage: python3 tools/eval/build_typed_roles.py
"""
import json, os, re, glob, unicodedata, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'content', 'eval', 'typed_sentences.jsonl')
BOOKS = {'ibn_aqil': 'Sharḥ Ibn ʿAqīl', 'qawaid_al_irab': 'Qawāʿid al-Iʿrāb', 'shudhur': 'Shudhūr al-Dhahab', 'shudhur_sharh': 'Sharḥ Shudhūr al-Dhahab', 'izhar': 'Iẓhār al-Asrār', 'kafiya': 'al-Kāfiya'}
def bare(x):
    x = unicodedata.normalize('NFC', x or ''); x = re.sub('[ً-ْٰـۖ-ۭ]', '', x)
    x = re.sub('[أإآٱ]', 'ا', x).replace('ى', 'ي'); return re.sub(r'[^ء-ي ]', ' ', x)
def squash(x): return re.sub(r'\s+', ' ', bare(x)).strip()
story = []
for f in glob.glob(os.path.join(ROOT, 'content', 'samples', '*', 'chapters', '*.json')):
    try: d = json.load(open(f, encoding='utf-8'))
    except Exception: continue
    for s in d.get('sentences', []):
        story.append(' ' + squash(' '.join((t.get('s') or t.get('surface') or {}).get('full', '') for t in s.get('tokens', []))) + ' ')
blob = '\n'.join(story)
recs, seen, dropped = [], set(), 0
for key, book in BOOKS.items():
    p = os.path.join(ROOT, 'content', 'rules', 'coverage_%s.json' % key)
    if not os.path.exists(p): continue
    d = json.load(open(p, encoding='utf-8'))
    for e in d.get('entries', []):
        for k, pr in enumerate(e.get('probes') or []):
            s = pr.get('sv') or pr.get('s'); w = pr.get('w'); rx = pr.get('re') or pr.get('any')
            if not s or not rx or pr.get('js'): continue
            sq = squash(s)
            if len(sq.split()) < 2: continue
            if (' ' + sq + ' ') in blob: dropped += 1; continue            # the sentence also stands in a story: not held out
            if (sq, w or '', rx) in seen: continue
            seen.add((sq, w or '', rx))
            vow = bool(re.search('[ً-ْ]', s))
            role = {'word': w, 're': rx} if w else {'any': rx}
            if pr.get('not'): role['not'] = pr['not']
            recs.append({'id': '%s:%s#%d' % (key, e.get('id'), k), 'text': s, 'vowelled': vow,
                         'source': {'book': book, 'ledger': 'coverage_%s.json' % key, 'entry': e.get('id'), 'file': e.get('file') or (d.get('source_file') if isinstance(d.get('source_file'), str) else None), 'line': e.get('line')},
                         'verse': bool(re.search(r'\*\*\*|…\s*…|•', s)), 'expect': {'role': role}, 'by': 'nahw'})
keep = []
if os.path.exists(OUT):
    for l in open(OUT, encoding='utf-8'):
        l = l.strip()
        if l and json.loads(l).get('by') != 'nahw': keep.append(l)
with open(OUT, 'w', encoding='utf-8') as f:
    for l in keep: f.write(l + '\n')
    for r in recs: f.write(json.dumps(r, ensure_ascii=False) + '\n')
import collections
print('typed_sentences.jsonl: %d role records (%d sentences) by nahw, %d of other agents kept; %d ledger sentences dropped (they stand in a story)' % (len(recs), len(set(squash(r['text']) for r in recs)), len(keep), dropped))
print(dict(collections.Counter(r['source']['book'] for r in recs)), 'vowelled', sum(r['vowelled'] for r in recs))
