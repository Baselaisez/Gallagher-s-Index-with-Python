# -*- coding: utf-8 -*-
"""ft_iarab372.py — (v372-DATA) the CLASSICAL iʿrāb corpora as sources of the app's own model; called by tools/ml/ft_data.py build.

  TRAIN  iarab-quran    content/eval/iarab372_quran_train.jsonl — the TRAIN sūras (roles_split.json); ROLE and CASE labels as the classical
                        books state them (Ibn Khālawayh, Makkī, al-ʿUkbarī, al-Naḥḥās …; public domain), on the hard words only.
                        PARTIAL: a word the books do not speak of — and a word two books label differently — is masked (role null).
                        The ENDING is masked on every word: these verses are already rows of `quran-roles` with their vowels, and a
                        verse must not weigh twice in the ending head.
         iarab-hadith   content/eval/iarab372_hadith_train.jsonl — stretches of ḥadīth as four classical books quote them (al-ʿUkbarī,
                        al-Suyūṭī, Ibn Mālik, Ibn Farḥūn; public domain), the role of the words the author analyses; the ending only
                        on such a word, where the edition's vowel agrees with the office he states (the rest of the edition's
                        vowelling is the modern editor's and is masked). PARTIAL in the same way.
  DEV    dev-iarab-quran   iarab372_quran_dev.jsonl (DEV sūras)      dev-iarab-hadith   iarab372_hadith_dev.jsonl (the DEV draw)
  The RETIRED sūras' file (iarab372_quran_retired.jsonl) is NO source: those verses are the Qurʾān part of the locked vowelling set.
  The LOCKED ḥadīth test (content/eval/locked_hadith372.jsonl) is NOT opened here. What protects it: content/eval/hadith372_wall.json
  holds the sha1 of every five-word window of its items; `locked_hit` drops a training row of ANY source that holds one of them."""
import collections, hashlib, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "eval"))
import iarab372_common as IC

LICENSE = {"iarab-quran": "text: the Qurʾān; labels: classical iʿrāb books (authors d. 338–756 H) — public domain",
           "iarab-hadith": "ḥadīth text and labels as quoted and stated by classical authors (d. 616–911 H) — public domain; the editions' notes are not used",
           "dev-iarab-quran": "as iarab-quran", "dev-iarab-hadith": "as iarab-hadith"}
CASE = {"raf": "marfu", "nasb": "mansub", "jarr": "majrur", "jazm": "majzum"}
REFUTED = collections.Counter()   # corpus → labels _rows masked (0 since the files were corrected on 23 Dec 2026)
_LOCKED = None
def locked_grams():
    global _LOCKED
    if _LOCKED is None:
        p = ROOT / "content/eval/hadith372_wall.json"
        _LOCKED = set(json.loads(p.read_text(encoding="utf-8")).get("locked_grams", [])) if p.exists() else set()
    return _LOCKED
def locked_hit(words):
    """the wall of the locked ḥadīth test, by hash: → a reason, or None"""
    L = locked_grams()
    if not L: return None
    for g in IC.grams5(words):
        if hashlib.sha1(g.encode("utf-8")).hexdigest()[:16] in L: return "LOCKED ḥadīth test (v372-H) · five words"
    return None
def read_jsonl(name):
    p = ROOT / "content/eval" / name
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()] if p.exists() else []
def _rows(recs, source, split, row, clean, bare, MARK, with_vowels, group):
    out = []
    for r in recs:
        lab = {w["i"]: w for w in r["words"]}; toks = r["text"].split() if "text" in r else [w["w"] for w in r["words"]]
        ws, vs, ro, ca = [], [], [], []
        for i, t in enumerate(toks):
            v = clean(t); b = bare(v)
            if not b: continue
            w = lab.get(i) or {}
            if w.get("cls") and IC.word_refutes(w["cls"], t): w = {}; REFUTED[r["id"].split(":")[0]] += 1   # (v380) a label the word itself refutes («مِنْ» a noun, «وَهُوَ» a verb): masked, whatever file it came from
            # the ending is a label only on a word whose office the author states AND whose written vowel agrees with it (the editions' vowelling of
            # the other words is the modern editor's: not a label)
            ok = with_vowels and MARK.search(v) and w.get("cls") and IC.strong(w, toks, i)
            ws.append(b); vs.append(v if ok else None)
            ro.append((w.get("role") if w.get("cls") == "noun" else w.get("cls")) if w.get("cls") else None)
            ca.append(CASE.get(w.get("case") or "") if w.get("cls") == "noun" else None)
        if not any(ro): continue
        out.append(row(r["id"], source, split, group(r), ws, vs, ro, ca))
    return out
def train_rows(row, clean, bare, MARK):
    q = _rows(read_jsonl("iarab372_quran_train.jsonl"), "iarab-quran", "train", row, clean, bare, MARK, False, lambda r: "sura %d" % r["sura"])
    h = _rows(read_jsonl("iarab372_hadith_train.jsonl"), "iarab-hadith", "train", row, clean, bare, MARK, True, lambda r: r["book"])
    return q, h
def dev_rows(row, clean, bare, MARK):
    q = _rows([r for r in read_jsonl("iarab372_quran_dev.jsonl") if 4 <= r.get("n", 0) <= 25], "dev-iarab-quran", "dev", row, clean, bare, MARK, False, lambda r: "sura %d" % r["sura"])
    h = _rows([r for r in read_jsonl("iarab372_hadith_dev.jsonl") if 4 <= r.get("n", 0) <= 25], "dev-iarab-hadith", "dev", row, clean, bare, MARK, True, lambda r: r["book"])
    return [dict(x, genre="quran") for x in q] + [dict(x, genre="hadith") for x in h]
def wall_items():
    """the DEV ḥadīth items (words) for the builder's wall"""
    return [(r["id"], r["text"].split()) for r in read_jsonl("iarab372_hadith_dev.jsonl")]
