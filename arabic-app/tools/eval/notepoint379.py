#!/usr/bin/env python3
"""tools/eval/notepoint379.py — (v379-FED) the note a word opens: content/rules/note_pointers379.json read the way the page reads it (NotePoint379).
  of(token, previous token) → the notes shown, in order. `rule(note, token, previous)` → the rule taken, or None."""
import json, pathlib, re, unicodedata
D = json.loads((pathlib.Path(__file__).resolve().parents[2] / "content/rules/note_pointers379.json").read_text(encoding="utf-8"))
NOTES = {r["note"] for r in D["rules"]}
def fold(s): return re.sub("[\u0622\u0623\u0625\u0671]", "\u0627", re.sub("[\u0610-\u061a\u0640\u064b-\u065f\u0670\u06d6-\u06ed]", "", unicodedata.normalize("NFC", s or "")))
def _irab(t): return fold(((t or {}).get("irab") or {}).get("ar"))
def rule(note, t, prev=None, off=True):
    """`off` = also the rules that are switched off (for measuring)."""
    w, a, p = fold(((t.get("surface") or {}).get("full"))), _irab(t), _irab(prev)
    for r in D["rules"]:
        if r["note"] == note and (off or r["on"]) and re.search(r.get("w", ""), w) and re.search(r.get("irab", ""), a) and not ("without" in r and re.search(r["without"], a)) and re.search(r.get("prev", ""), p): return r
def of(t, prev=None):
    out = []
    for g in t.get("grammar") or []:
        r = rule(g, t, prev, off=False)
        for x in ([g] if not r else ([g] if r.get("keep") else []) + r["to"]):
            if x not in out: out.append(x)
    return out
