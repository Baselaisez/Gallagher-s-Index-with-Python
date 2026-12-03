# -*- coding: utf-8 -*-
"""tashkil_common.py — the shapes the v369 vowelling trainers share (and the page's Tashkil369 class mirrors on the reading side).

A fully vowelled corpus word is split into a FRAME and a SLOT:
  the slot  = the mark on the last letter of the word — or of its host, when a pronoun is joined (كِتَاب|ُ|هُ) — the place where the
              case / mood / person vowel stands: one of  a u i an un in o  (o = sukūn);  a word that ends in a long vowel has none;
  the frame = everything else: the word's letters with every other mark, the joined pronoun in its ḍamma form (هُ هُمْ — the page
              restores هِ after a kasra or a yāʾ).
A frame is written as one sign per letter (PAT): the app never stores a corpus word, only «these letters take these marks» with counts.
Nothing here segments a bare word: a joined pronoun is recognised on the VOWELLED form only, and only where the host is itself a word
of the corpus (is_host); the page asks the app's own analyser for the pronoun of a typed word (row.seg).
"""
import re, unicodedata

FA, DA, KA, SU, SH, FN, DN, KN, DG = (chr(c) for c in (0x64E, 0x64F, 0x650, 0x652, 0x651, 0x64B, 0x64C, 0x64D, 0x670))
MARKS = chr(0x64B) + "-" + chr(0x652) + chr(0x670)
VOW = chr(0x64B) + "-" + chr(0x650)
LET = chr(0x621) + "-" + chr(0x63A) + chr(0x641) + "-" + chr(0x64A)
MARK = re.compile("[" + MARKS + "]")
ALIF, AMAQ, WAW, YA, TA_M = chr(0x627), chr(0x649), chr(0x648), chr(0x64A), chr(0x629)
HAMZA_BELOW = chr(0x625)
SLOTS = ["a", "u", "i", "an", "un", "in", "o"]
SLOT_MARK = {"a": FA, "u": DA, "i": KA, "an": FN, "un": DN, "in": KN, "o": SU}
MARK_SLOT = {v: k for k, v in SLOT_MARK.items()}
PAT = {"": "-", FA: "a", DA: "u", KA: "i", SU: "o", FA + SH: "A", DA + SH: "U", KA + SH: "I", SH: "S", DG: "e", FA + DG: "E", FA + SH + DG: "F"}
PAT_INV = {v: k for k, v in PAT.items()}

_r1 = re.compile(HAMZA_BELOW + "(?![" + VOW + "])")
_r2 = re.compile("([" + LET + "])" + ALIF + FA)
_r3 = re.compile("([" + MARKS + "])" + ALIF + "[" + FA + DA + KA + "]")
_r4 = re.compile("^" + ALIF + "[" + FA + DA + KA + "](?=[" + LET + "](?:[" + VOW + "]?" + SH + "|" + SU + "))")
_r5 = re.compile("([" + LET + "])(?=" + ALIF + "(?![" + MARKS + "]))")
_small = re.compile("[" + chr(0x6D6) + "-" + chr(0x6ED) + chr(0x653) + "]")


def nfc(s): return unicodedata.normalize("NFC", s)
def bare(w): return MARK.sub("", w).replace(chr(0x640), "")


def canon(w):
    """a corpus word in the app's own dress: an unmarked «إ» gets its kasra, a tanwīn stands before its alif, a waṣl alif carries no
    vowel (وَاَلَّذِينَ → وَالَّذِينَ), the fatḥa before an alif is written, a long vowel carries no sukūn"""
    w = _small.sub("", nfc(w).replace(chr(0x640), ""))
    w = _r1.sub(HAMZA_BELOW + KA, w)
    w = w.replace(ALIF + FN, FN + ALIF).replace(AMAQ + FN, FN + AMAQ)
    w = _r2.sub(lambda m: m.group(1) + FA + ALIF, w)
    w = _r3.sub(lambda m: m.group(1) + ALIF, w)
    w = _r4.sub(ALIF, w)
    n = len(w)
    w = _r5.sub(lambda m: m.group(1) if (m.group(1) in (ALIF, chr(0x622)) or (m.group(1) == WAW and m.end() + 1 == n)) else m.group(1) + FA, w)
    w = w.replace(DA + WAW + SU, DA + WAW).replace(KA + YA + SU, KA + YA).replace(ALIF + SU, ALIF)
    return nfc(w)


def per_letter(w):
    out = []
    for ch in w:
        if MARK.match(ch):
            if out: out[-1][1] += ch
        else: out.append([ch, ""])
    return out


_P = lambda *xs: tuple(nfc(x) for x in xs)
PRONS = [_P("هُمَا", "هِمَا"), _P("كُمَا"), _P("هُمْ", "هِمْ", "هُمُ", "هِمُ"), _P("هُنَّ", "هِنَّ"), _P("كُمْ", "كُمُ"), _P("كُنَّ"), _P("هَا"),
         _P("نَا"), _P("هُ", "هِ"), _P("كَ"), _P("كِ")]


def split_pron(v, is_host):
    """(host, canonical pronoun) of a vowelled word, or (v, "") — only where the host is a corpus word of its own"""
    for grp in PRONS:
        for p in grp:
            if v.endswith(p) and len(v) > len(p):
                host = v[:-len(p)]; hb = bare(host)
                if len(hb) >= 2 and not MARK.match(host[0]) and is_host(hb): return host, grp[0]
    return v, ""


def slot_of(L):
    """index and class of the slot in a per_letter list, or (None, None)"""
    n = len(L)
    if not n: return None, None
    c, m = L[-1]
    if c in (ALIF, AMAQ) and not m and n >= 2 and FN in L[-2][1]: return n - 2, "an"
    if c in (ALIF, AMAQ, WAW, YA) and not m: return None, None
    v = m.replace(SH, "")
    if v in MARK_SLOT: return n - 1, MARK_SLOT[v]
    return None, None


def frame_of(v, is_host):
    """a canonical vowelled word → (pattern, slot class | "") or None. The pattern has one sign per letter of the bare word;
    «_» / «=» stand on the slot letter (without / with a shadda)."""
    host, pron = split_pron(v, is_host)
    L = per_letter(host); i, cls = slot_of(L)
    if pron and cls not in ("a", "u", "i"): host, pron = v, ""; L = per_letter(host); i, cls = slot_of(L)   # عَلَيْهِ، قَتَلُوهُ: no case vowel before the pronoun — the word as it is, its last vowel the slot
    pat = []
    for k, (c, m) in enumerate(L):
        if k == i:
            rest = m.replace(SLOT_MARK[cls], "", 1)
            if rest not in ("", SH): return None
            pat.append("=" if rest else "_")
        else:
            s = PAT.get(m)
            if s is None: return None
            pat.append(s)
    for c, m in per_letter(pron):
        s = PAT.get(m)
        if s is None: return None
        pat.append(s)
    return "".join(pat), (cls or "")


def build(bw, pat, cls):
    """the vowelled word a frame and a slot class give (the page's Tashkil369.dress does the same): the joined هُ / هُمْ / هُمَا / هُنَّ
    take a kasra after the slot's kasra"""
    out = []; k_slot = -1
    for k, (c, s) in enumerate(zip(bw, pat)):
        if s in "_=":
            k_slot = k; out.append(c + (SLOT_MARK[cls] if cls else "") + (SH if s == "=" else ""))
        elif k_slot >= 0 and k == k_slot + 1 and cls == "i" and c == chr(0x647) and s == "u": out.append(c + KA)
        else: out.append(c + PAT_INV[s])
    return nfc("".join(out))
