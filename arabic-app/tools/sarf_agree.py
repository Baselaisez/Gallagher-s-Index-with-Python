#!/usr/bin/env python3
"""The ṣarf analyzer's two interpreters, read on one word set (v371-T, 2026-12-10).

The derived-noun reader exists twice: IshtiqaqEngine.analyze in prototype/reader.html and
qissa_core/core_grammar/sarf/analyzer.py. They drifted once (CI failed on test_permitted_variants: the Python twin lacked
reader.html's said370). The smoke check «v371-T — the ṣarf analyzer's two interpreters agree» hands this script the page's
word set (every written form of the shelf + the words of tools/typed_battery.txt) on stdin as a JSON list and compares the top
reading (root, wazn) the page gives with the one printed here.

    python3 tools/sarf_agree.py < words.json          → JSON list, one [root, wazn] or null per word
    python3 tools/sarf_agree.py --shelf               → the same for the shelf's written forms (no page), counts only
"""
import glob, json, os, sys

APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, APP)
from qissa_core.core_grammar.sarf import Sarf  # noqa: E402
from qissa_core.core_grammar.sarf.orthography import fold  # noqa: E402


def key(r):
    """The page's rootKey: hamza seats folded to ء, the final yāʾ written ي."""
    return fold(r.root.key).replace('أ', 'ء').replace('إ', 'ء').replace('ؤ', 'ء').replace('ئ', 'ء').replace('ى', 'ي')


def read_all(words):
    S = Sarf()
    out = []
    for w in words:
        r = S.read(w)
        out.append([key(r), r.wazn.id] if r else None)
    return out


def main():
    if '--shelf' in sys.argv:
        words = set()
        for f in glob.glob(os.path.join(APP, 'content', '*', '*', 'chapters', '*.json')):
            for s in json.load(open(f, encoding='utf-8')).get('sentences', []):
                for t in s.get('tokens', []):
                    w = (t.get('surface') or {}).get('full')
                    if w: words.add(w)
        res = read_all(sorted(words))
        print(len(words), 'words,', sum(1 for x in res if x), 'read')
        return
    words = json.load(sys.stdin)
    json.dump(read_all(words), sys.stdout, ensure_ascii=False)


if __name__ == '__main__':
    main()
