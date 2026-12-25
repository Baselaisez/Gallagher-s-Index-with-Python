"""What stands after «قَالَ» and after the fāʾ of an answer: the twin of ``Jawab378`` of prototype/reader.html (v378).

Six readings of an omitted mubtadaʾ and one of a naʿt, asked by ``HadhfEngine.read`` (the omission engine, itself without a twin) of the rows
of a sentence. ``facts(rows)`` is what the page reads of each word; ``Jawab378.read(F, i)`` the omission at word ``i``, or None;
``Jawab378.nisba(F, i)`` whether word ``i`` is a definite nisba describing the proper name before it, so that nothing is unsaid there:

* nisba — «قَالَ دَاوُدُ الطَّائِيُّ»; * reply — «قَالَتْ دَاوُدُ الطَّائِيُّ» (a masculine name is no doer of a feminine verb: it is what she said);
* count — «كَمْ قِيمَتُهُ؟ قَالَ ثَلَاثَةُ دَنَانِيرَ»; * speech — «قَالَ: شَرَارَةٌ وَقَعَتْ فِي جُبَّتِكَ», «قَالَ: مِنْ كِنَانَةَ» (behind the colon no doer
follows); * fa — «فَمَنْ لَمْ يَجِدْ فَصِيَامُ ثَلَاثَةِ أَيَّامٍ», «فَسِتُّونَ ذِرَاعًا», «وَإِلَّا فَاسْتِعَارَةٌ»; * def (v376-RUL) — «وَفِي الشَّرْعِ: عَقْدٌ يَرْتَفِعُ بِهِ …», «وَعِنْدَ الشَّافِعِيِّ فَرْضٌ»; * ka — «كَالتُّرَابِ وَالرَّمْلِ»; * like — «، نَحْوُ …», «، مِثْلُ …».

``Jawab378.pronoun(F, i, taqdir)`` (v376-RUL) is WHICH pronoun is unsaid: a derived khabar agrees with it, a jāmid one says nothing of it.

``python3 -m qissa_core.core_grammar.nahw.jawab378 DUMP.jsonl`` compares with the page's answers, one ``{id, rows, facts, read, nisba[, pron]}`` a line.
"""

from __future__ import annotations

import json
import re
import sys
from typing import Any, Dict, List, Mapping, Optional, Sequence

from .text import fold_alef, letters, nfc as _nfc, t

D, K, F_, S, SH = "\u064f", "\u0650", "\u064e", "\u0652", "\u0651"
_CLEAN = re.compile("[«»،.:!؟]")
_SUFFIX = re.compile("(نِي|نَا|هَا|هُمْ|هِمْ|هُنَّ|هِنَّ|هُمَا|هِمَا|كُمْ|كُنَّ|كُمَا)$")
_ENC = re.compile("(هُ|هَا|هُمْ|هِمْ|هُنَّ|هُمَا|كَ|كِ|كُمْ|كُنَّ|كُمَا|نِي|نَا)$")
_V = {F_: "nasb", D: "raf", K: "jarr"}


def _w(w: Any) -> str:
    return _CLEAN.sub("", _nfc(str(w or "")))


def _strip_suffix(f: str) -> str:
    f = _SUFFIX.sub("", f, count=1)
    f = re.sub("([\u064e\u064f\u0650\u0652])(هُ|هِ)$", r"\1", f, count=1)
    return re.sub("([\u064e\u064f\u0650\u0652]\u0651?)(كَ|كِ)$", r"\1", f, count=1)


def _end_v(w: str) -> str:
    m = re.search("[\u064b\u064c\u064d\u064e\u064f\u0650\u0652]\u0651?$", re.sub("[اى]$", "", _strip_suffix(w), count=1))
    return m.group(0)[0] if m else ""


def page_case(w: Any) -> str:
    """``HadhfEngine.pageCase``: the case the page's own marks show."""
    f = _w(w)
    a = _strip_suffix(f)
    for mark, c in (("\u064b", "nasb"), ("\u064c", "raf"), ("\u064d", "jarr")):
        if mark in f:
            return c
    if t("َيْنِ$|ِينَ$", a):
        return "nasb"
    if t("َانِ$|ُونَ$", a):
        return "raf"
    if t("(هُ|هَا|هُمْ|كَ|كُمْ|نَا|نِي)$", f):
        return _V.get(_end_v(f), "")
    if t("[ء-ي]َ[ىا]$", f) and len(letters(f)) >= 4:
        return ""
    return _V.get(_end_v(f), "")


def core(w: Any) -> str:
    b = letters(str(w or ""))
    return b[1:] if t("^[وف].{2,}$", b) else b


def _enc(r: Mapping[str, Any]) -> bool:
    if r.get("enc"):
        return True
    w = _nfc(str(r.get("w") or ""))
    m = _ENC.search(w)
    return bool(m) and len(letters(w[: m.start()])) >= 3


def _amr_shaped(w: Any) -> bool:
    f = re.sub("^[وف]َ", "", _w(w), count=1)
    b = letters(f)
    return (len(b) >= 3 and f.endswith(S) and not t("[\u064b\u064c\u064d]", f) and t("^(ا|أ|[ء-ي]َ[ء-ي]ِّ|[ء-ي]َ[ء-ي]ْ[ء-ي]ِ)", f)
            and not t("^(أن|إن|لن|لم|من|عن|كم|بل|هل|قد|لو|أو|أم|إذ|مذ)$", b))


def fact(r: Mapping[str, Any]) -> Dict[str, Any]:
    """``Jawab378.fact``: what the rules may look at, of one word."""
    kind = str(r.get("kind") or "")
    verb = kind.startswith("verb") or bool(r.get("cell")) or (kind == "noun" and r.get("pos") is None and _amr_shaped(r.get("w")))
    b = core(r.get("w"))
    pron = kind == "pron" or t("^(هو|هي|هم|هن|هما|أنت|انت|أنتم|انتم|أنتما|أنتن|أنا|انا|نحن)$", b)
    return {"w": _w(r.get("w")), "b": b, "noun": kind.startswith("noun") and not verb and not pron, "verb": verb,
            "al": t("^(?:[وف][َ]?)?(?:[بلك][ِ]?)?[اٱ][\u064b-\u0670]*ل", _w(r.get("w"))), "enc": _enc(r), "c": page_case(r.get("w")),
            "name": r.get("pos") == "propn", "lem": fold_alef(letters(str(r.get("lemma") or ""))), "stop": t("[•.؛:!؟]", str(r.get("punct") or "")),
            "colon": ":" in str(r.get("punct") or ""), "comma": "،" in str(r.get("punct") or "")}


def facts(rows: Sequence[Mapping[str, Any]]) -> List[Dict[str, Any]]:
    return [fact(r) for r in rows]


_DUAL_PL = "ُّ?ونَ$|َانِ$"
_JARR_PL = "ِّ?ينَ$|َيْنِ$"
_NISBA = "ي(?:\u064f\u0651|\u0651\u064f)$"
_NUM = ("^(ثلاث|اربع|أربع|خمس|ست|سبع|ثمان|ثماني|تسع|عشر)ة?$|^(عشر|ثلاث|اربع|أربع|خمس|ست|سبع|ثمان|تسع)ون$|"
        "^(مئة|مائة|مئتان|مائتان|ألف|الف|ألفان|الفان)$")
_UNIT = "^(درهم|دراهم|دينار|دنانير|درهما|دينارا|سنة|سنين|يوما|أيام|ايام|شهرا|أشهر|اشهر|ذراعا|أذرع|اذرع)$"   # what is counted is no speaker


class Jawab378:
    """Each rule has its switch: an id in ``off`` is not asked."""

    SEAT = (("reply", "mubtadaJawab", "هُوَ"), ("count", "mubtadaJawab", "هُوَ / هِيَ"), ("fa", "mubtadaFa", "هُوَ"), ("speech", "mubtadaJawab", ""), ("def", "mubtadaJawab", "هُوَ"), ("hukm", "mubtadaJawab", "هُوَ"), ("ka", "mubtadaNahw", "ذٰلِكَ"), ("like", "mubtadaNahw", "ذٰلِكَ"))

    def __init__(self, off: Sequence[str] = ()) -> None:
        self.off = frozenset(off)

    def nisba(self, F: Sequence[Mapping[str, Any]], i: int) -> bool:
        if "nisba" in self.off or i < 1:
            return False
        r, p = F[i], F[i - 1]
        return p["name"] and not p["stop"] and r["noun"] and r["al"] and t(_NISBA, r["w"]) and p["c"] not in ("jarr", "nasb")

    def reply(self, F: Sequence[Mapping[str, Any]], i: int) -> bool:
        if i < 1 or i + 1 >= len(F):
            return False
        p, r, n = F[i - 1], F[i], F[i + 1]
        return (p["b"] == "قالت" and r["name"] and r["c"] == "raf" and not r["stop"]
                and (t("^بْنُ$", n["w"]) or (n["noun"] and n["al"] and t(_NISBA, n["w"]))))

    def count(self, F: Sequence[Mapping[str, Any]], i: int) -> bool:
        if i < 1:
            return False
        r = F[i]
        return (t("^(قال|قالت|قالوا|قلت)$", F[i - 1]["b"]) and r["noun"] and not r["al"] and t(_NUM, r["b"])
                and (r["c"] == "raf" or t(_DUAL_PL, r["w"])) and (any(x["b"] == "كم" for x in F[: i - 1]) or any(t(_UNIT, x["b"]) for x in F[i + 1:i + 3])))

    def speech(self, F: Sequence[Mapping[str, Any]], i: int) -> bool:
        if i < 1:
            return False
        p, r, n = F[i - 1], F[i], F[i + 1] if i + 1 < len(F) else None
        if not p["colon"] or r["colon"] or not t("^(قال|قالت|يقول|تقول|قلت)$", p["b"]):
            return False
        if n is not None and t("^(قال|قالت|يقول|تقول|يقال|قيل)$", n["b"]):   # another speaker's turn
            return False
        if t("^مِنَ?$|^مِنْ$", r["w"]):
            return n is not None and not n["b"].startswith("أي") and self.names(F, i + 1)
        if self.told(F, i):
            return False
        return r["noun"] and not r["al"] and not r["enc"] and not r["name"] and not t("^أَ", r["w"]) and t("\u064c\u0651?$", r["w"])

    @staticmethod
    def told(F: Sequence[Mapping[str, Any]], i: int) -> bool:
        """(v489) «قَالَ: دُعَاءٌ كُنْتُ أَسْمَعُكَ تَدْعُو بِهِ …، جِئْتُ لِأَكْتُبَهُ»: described, then told of by a clause whose pronoun returns to it — the noun is the mubtadaʾ itself."""
        c = -1
        for j in range(i + 1, len(F)):
            if c >= 0 and F[j]["verb"] and t("(?:هُ|هَا)$", F[j]["w"]) and F[c + 1]["verb"] and not t("^[وف]َ", F[c + 1]["w"]):
                return bool(F[i + 1]["verb"])
            if F[j]["stop"]:
                return False
            if c < 0 and F[j]["comma"]:
                c = j
        return False

    @staticmethod
    def names(F: Sequence[Mapping[str, Any]], j: int) -> bool:
        while j < len(F) and not (j > 0 and F[j - 1]["stop"]):
            if not F[j]["noun"] or not (F[j]["c"] == "jarr" or F[j]["name"]):
                return False
            j += 1
        return True

    def like(self, F: Sequence[Mapping[str, Any]], i: int) -> bool:
        return i >= 1 and F[i - 1]["comma"] and t("^(نَحْوُ|مِثْلُ)$", F[i]["w"]) and i + 1 < len(F)

    @staticmethod
    def ends(F: Sequence[Mapping[str, Any]], j: int, fi: bool) -> bool:
        """From ``j`` on the clause holds nothing but the muḍāf ilayh and a counted noun in naṣb."""
        while j < len(F) and not F[j - 1]["stop"]:
            x = F[j]
            if not (fi and x["b"] == "في" and j + 1 < len(F)):
                if not x["noun"] or x["enc"] or t("^(?:وَ)?[لب]ِ", x["w"]) or not (x["c"] == "jarr" or t(_JARR_PL, x["w"]) or t("ًا?$|اً$", x["w"])):
                    return False
            j += 1
        return True

    def fa(self, F: Sequence[Mapping[str, Any]], i: int) -> bool:
        if i < 1:
            return False
        r, illa = F[i], t("^(إلا|الا)$", F[i - 1]["b"])
        if (not r["noun"] or r["al"] or r["enc"] or not t("^فَ", r["w"]) or (t("^فَا", r["w"]) and not illa)
                or r["lem"].startswith("ف")):   # «فَيْءُ الشَّجَرَةِ»: the fāʾ is the word's own
            return False
        k = ["" if t("^(?:[وف]َ)?مِن", x["w"]) else x["b"] for x in F[:i]]   # «مِنْ» the preposition is no «مَنْ»
        if not any(t("^(إن|ان|إذا|اذا|من|مهما|متى|لو|إلا|الا|أما|اما)$", b) for b in k):
            return False
        a = next((q for q, b in enumerate(k) if t("^(أما|اما)$", b)), -1)
        if a >= 0 and any(x["noun"] and x["c"] == "raf" for x in F[a + 1:i]):
            return False
        if t(_DUAL_PL, r["w"]):
            return self.ends(F, i + 1, True)
        n = F[i + 1] if i + 1 < len(F) else None
        if illa and t("[\u064c\u064d]\u0651?$", r["w"]):
            return True
        if t("\u064c\u0651$", r["w"]):
            return a < 0 and (self.ends(F, i + 1, True) or (n is not None and n["verb"] and t("^وَ", n["w"])))
        if t("^فَأَ[ء-ي]ْ[ء-ي]َ[ء-ي]ُ$", r["w"]):
            return n is not None and n["b"] == "من"
        return t("ُ$", r["w"]) and not r["stop"] and n is not None and (n["c"] == "jarr" or t("ِّ?ينَ$", n["w"])) and self.ends(F, i + 1, False)

    TERM = "^(شرع|شريعة|لغة|اصطلاح|عرف|حقيقة)$"
    JUDGE = "^(فرض|واجب|سنة|مستحب|مندوب|مكروه|مباح|حلال|حرام|جائز|باطل|فاسد|صحيح|لازم|شرط|ركن|طاهر|نجس|معرب|مبني|زائد|أصلي|موصول)ة?$"
    SEATS = "^(خبر|فعل|فاعل|اسم|حرف|صفة|بدل|حال|عطف|جمع)$"
    PRAY = "^(رحمه|رحمها|رحمهم|رحمهما|رضي|تعالى|الله|عنه|عنها|عنهم|عنهما)$"
    REAL = "^(أم|ام|بنت|أخت|اخت|امرأة|ابنة|زوجة|جارية|عجوز|جدة|عمة|خالة)$"

    def def_(self, F: Sequence[Mapping[str, Any]], i: int) -> bool:
        r = F[i]
        if i < 2 or not r["noun"] or r["al"] or r["enc"] or r["name"] or r["c"] != "raf":
            return False
        k = i - 1
        while k > 0 and not (F[k - 1]["stop"] and not t("^(الشرع|الشريعة|اللغة|الاصطلاح|العرف)$", F[k - 1]["b"])) and not t("^(عند|في)$", F[k]["b"]):
            k -= 1
        h, n = F[k], F[i + 1] if i + 1 < len(F) else None
        own = re.sub("^و(?=...)", "", re.sub("[\u064b-\u0652]", "", r["w"]))
        annexed = r["w"].endswith(D) and n is not None and n["noun"] and n["c"] == "jarr"
        if not t("^(عند|في)$", h["b"]) or not (k == 0 or F[k - 1]["stop"] or h["w"].startswith("وَ")):
            return False
        for j in range(i + 1, len(F)):
            if F[j - 1]["stop"] or F[j - 1]["comma"]:
                break
            x = F[j]
            if (x["noun"] and x["c"] == "raf" and not t("^[وف]َ", x["w"]) and not any(y["verb"] for y in F[i + 1:j])
                    and not (not x["al"] and "\u064c" in x["w"] and "\u064c" in r["w"])):
                return False
        if h["b"] == "في":
            return (k == i - 2 and t(self.TERM, re.sub("^ال", "", F[i - 1]["b"])) and n is not None and not r["stop"]
                    and (n["verb"] or own == "عبارة" or annexed))
        for x in F[k + 1:i]:
            if t(self.PRAY, x["b"]):
                continue
            if not x["noun"] or not (x["c"] == "jarr" or x["name"] or x["enc"] or t("ِينَ$|ِّ?ي$", x["w"])):
                return False
        return k < i - 1 and (t(self.JUDGE, own) or t("^مَ[ء-ي]ْ[ء-ي]ُو[ء-ي]", r["w"]) or annexed and t(self.SEATS, r["b"]))

    def pronoun(self, F: Sequence[Mapping[str, Any]], i: int, taqdir: str) -> str:
        r = F[i] if i < len(F) else None
        if "agree" in self.off or r is None or not r["noun"] or taqdir not in ("هُوَ", "هِيَ"):
            return taqdir
        w, b = re.sub("^فَ(?=.)", "", r["w"]), re.sub("^ف(?=...)", "", r["b"])
        if t("َانِ$", w):
            return "هُمَا"
        if t(self.REAL, b):
            return "هِيَ"
        if b.endswith("ة"):
            own = t("ِيّ?[ّ]?َ[ّ]?ةُ?ٌ?$", w) or t("^مُ[ء-ي]", w) or t("^مَ[ء-ي]ْ[ء-ي]ُو[ء-ي]َة", w) or t("^[ء-ي]َا[ء-ي]ِ[ء-ي]َة", w)
            return "هِيَ" if own else "هُوَ / هِيَ"
        return "هُوَ / هِيَ" if t(_NUM, b) else taqdir

    def hukm(self, F: Sequence[Mapping[str, Any]], i: int) -> bool:
        """«وَمَأْجُورٌ عَلَيْهِ، وَهُوَ مَا زَادَ …», «فَرْضٌ، وَهُوَ …» (al-Ikhtiyār): the sentence opens with a judgement, and «وَهُوَ» goes on to say what it is."""
        r = F[i]
        if i != 0 or not r["noun"] or r["al"] or r["enc"] or r["name"] or not t("\u064c\u0651?$", r["w"]):
            return False
        own = re.sub("^و(?=...)", "", re.sub("[\u064b-\u0652]", "", r["w"]))
        if not t(self.JUDGE, own) and not t("^(?:وَ)?مَ[ء-ي]ْ[ء-ي]ُو[ء-ي]ٌ", r["w"]):
            return False
        k = 1
        while k < len(F) and k < 4 and not F[k]["verb"] and (t("^(?:[بلف]ِ|فِي$|مِن|عَنْ?|عَلَى|عَلَيْ|إِلَ)", F[k]["w"]) or F[k]["noun"] and F[k]["c"] == "jarr"):
            k += 1
        return k < len(F) and t("^وَهُوَ$|^وَهِيَ$", F[k]["w"])

    def ka(self, F: Sequence[Mapping[str, Any]], i: int) -> bool:
        return i == 0 and t("^كَال", F[0]["w"]) and F[0]["c"] == "jarr" and not any(x["verb"] or (x["noun"] and x["c"] == "raf") for x in F)

    def read(self, F: Sequence[Mapping[str, Any]], i: int) -> Optional[Dict[str, str]]:
        if i >= len(F) or F[i]["verb"]:
            return None
        for rid, seat, taqdir in self.SEAT:
            if rid not in self.off and getattr(self, "def_" if rid == "def" else rid)(F, i):
                if rid == "speech":
                    b = F[i]["b"]
                    taqdir = "أَنَا" if F[i - 1]["b"] == "قلت" or b == "من" else "هِيَ" if b.endswith("ة") else "هُوَ"
                return {"id": rid, "seat": seat, "taqdir": taqdir}
        return None


def agree(path: str) -> Dict[str, Any]:
    """The page's dump against this module: words read, omissions and nisbas on the page, and every difference."""
    out: Dict[str, Any] = {"sentences": 0, "words": 0, "read": {}, "nisba": 0, "differ": 0, "first": []}
    J = Jawab378()
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            d = json.loads(line)
            F = facts(d["rows"])
            out["sentences"] += 1
            for i, f in enumerate(F):
                out["words"] += 1
                page = [d["facts"][i], d["read"][i], d["nisba"][i]]
                mine = [f, J.read(F, i), bool(J.nisba(F, i))]
                if d["read"][i]:
                    out["read"][d["read"][i]["id"]] = out["read"].get(d["read"][i]["id"], 0) + 1
                out["nisba"] += bool(d["nisba"][i])
                if "pron" in d:
                    page.append(d["pron"][i])
                    mine.append([J.pronoun(F, i, p) for p in ("هُوَ", "هِيَ")])
                if page != mine:
                    out["differ"] += 1
                    if len(out["first"]) < 5:
                        out["first"].append([d["id"], i, page, mine])
    return out


if __name__ == "__main__":
    print(json.dumps(agree(sys.argv[1]), ensure_ascii=False))
