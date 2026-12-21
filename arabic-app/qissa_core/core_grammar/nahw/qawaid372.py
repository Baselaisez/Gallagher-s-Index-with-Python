"""Rules from the classical statements (v372-QWD) — the twin of reader.html's ``Qawaid372``.

Mined on the TRAIN files of v372-DATA (``content/eval/iarab372_{quran,hadith}_train.jsonl``), written as the madrasa books state them, measured on the
DEV files and the open role sets. They run on the vowelling engine's reading of a sentence (``DabtEngine.decide``'s ``out``) where the iʿrāb card
reads it, and only on a word that reading left without an office (its rule «mabni» or empty) — an office the engine named is never renamed.

* **Q1 «مَنْ» before its verb** — «فِي مَوْضِعِ رَفْعٍ بِالِابْتِدَاءِ» (25 of the 57 statements on «من» in TRAIN; the rest are مِنْ the particle): مَنْ
  opening its clause (فَمَنْ; a وَمَنْ with nothing before it to be joined to; or nothing before it but a fronted jarr phrase / ẓarf), with a verb
  after it that has its object (a pronoun on it, a noun read as its mafʿūl) or reaches its complement by a jarr letter, is the mubtadaʾ
  (Ibn Hishām, Qawāʿid al-Iʿrāb; Shudhūr on the conditional nouns).
* **Q2 «مَنْ» not «مِنْ»** (:func:`man_at`) — a jarr letter never enters a verb: a bare «من» read as the jarr letter before a word the shelf owns only
  as a māḍī is the noun; the page reads the sentence again with «مَنْ» written.

Rows and outs are plain dicts as the page holds them (``w``, ``kind``, ``pk``, ``enc``, ``afterJarr``, ``fusedJarr``; ``rule``, ``k``).
Tried and dropped: «سُبْحَانَ» as the mafʿūl muṭlaq (the vowelling engine already reads it so wherever the office is open) and the fronted khabar
«سَلَامٌ هِيَ» (the card's line takes that office from the analyzer's notes; renaming decide's rule shows nothing).
``tests/test_qawaid372.py`` holds the page's record (``fixtures/qawaid372_page.json``, written by ``tools/istilah_page372.js``).
"""

from __future__ import annotations

import re
from typing import Dict, List, Optional

from .istilah import bare as _bare

JARRP = re.compile(r"^[وف]?(ل|ب|ك|من|عن|في|على|علي|الى|إلى|الي|لدى|لدي|عند|مع)(ه|ها|هم|هما|هن|ك|كم|كما|كن|ي|نا|ني)$")


def bare(r: Optional[Dict]) -> str:
    return _bare(str((r or {}).get("w") or ""))


def noun(r: Optional[Dict]) -> bool:
    return bool(r) and str(r.get("kind") or "").startswith("noun")


def verb(r: Optional[Dict]) -> bool:
    return bool(r) and str(r.get("kind") or "").startswith("verb")


def is_open(o: Optional[Dict]) -> bool:
    return bool(o) and (not o.get("rule") or o.get("rule") == "mabni")


def jarrish(r: Optional[Dict], o: Optional[Dict]) -> bool:
    return bool(r) and (str(r.get("pk") or "") == "jarr" or bool(r.get("fusedJarr")) or bool(r.get("afterJarr"))
                        or bool(re.match(r"^(jarr|majrur|zarf)$", str((o or {}).get("rule") or "")))
                        or (str(r.get("kind") or "") == "particle" and bool(JARRP.match(bare(r)))))


def _at(xs: List[Dict], i: int) -> Optional[Dict]:
    return xs[i] if 0 <= i < len(xs) else None


def man(rows: List[Dict], out: List[Dict]) -> None:
    for i, r in enumerate(rows):
        o = _at(out, i)
        if not o or not is_open(o) or str(r.get("pk") or "") != "man" or r.get("afterJarr") or r.get("fusedJarr"):
            continue
        if not re.match(r"^[وف]?من$", bare(r)):
            continue
        q = i - 1
        while q >= 0 and (jarrish(rows[q], _at(out, q)) or (_at(out, q) or {}).get("rule") == "mudafIlayh"):
            q -= 1
        if q >= 0:   # its own joiner opens a new clause: فَمَنْ always; وَمَنْ only where nothing stands before it that it could be joined to
            b, pv = bare(r), _at(rows, i - 1)
            if not re.match(r"^[وف]", b):
                continue
            if b.startswith("و") and pv and (noun(pv) or (verb(pv) and pv.get("enc"))):
                continue
        v = _at(rows, i + 1)
        if not verb(v):
            continue
        n, on = _at(rows, i + 2), _at(out, i + 2)
        # its object: a pronoun on the verb, a noun read as its mafʿūl, or a complement by a jarr letter (a noun after it that is its doer leaves the seat empty)
        has_obj = bool(v.get("enc")) or (noun(n) and bool(on) and on.get("rule") == "maful") or (bool(n) and jarrish(n, on))
        if not has_obj:
            continue
        o["rule"], o["q372"] = "mubtada", "Q1"


def apply(rows: List[Dict], out: List[Dict]) -> List[Dict]:
    """Q1 on the out given (changed in place and returned); Q2 (man_at) runs on the analyzer's rows before."""
    man(rows, out)
    return out


def man_at(rows: List[Dict], facts: List[Dict]) -> List[int]:
    """Q2 «مَنْ» not «مِنْ» (on the analyzer's rows, before the vowelling engine reads them): a jarr letter governs nouns only — لَا يَدْخُلُ حَرْفُ
    الْجَرِّ عَلَى الْفِعْلِ — so a bare «من» read as the jarr letter, before a bare word the shelf owns ONLY as a māḍī verb, is the noun مَنْ. ``facts[j]`` is what
    the page's lexicon says of row j's letters: ``{"tense": the corpus cell's tense or "", "noun": a noun entry of those letters}``. The indices
    returned are the rows the page reads again with «مَنْ» written."""
    marks = re.compile("[\u064b-\u0652]")
    at: List[int] = []
    for i, r in enumerate(rows):
        if str(r.get("kind") or "") != "particle" or str(r.get("pk") or "") != "jarr" or marks.search(str(r.get("w") or "")):
            continue
        if not re.match(r"^[وف]?من$", bare(r)):
            continue
        n = _at(rows, i + 1)
        if not n or marks.search(str(n.get("w") or "")):
            continue
        f = facts[i + 1] if i + 1 < len(facts) else {}
        if f.get("tense") != "mazi" or f.get("noun"):
            continue
        at.append(i)
    return at
