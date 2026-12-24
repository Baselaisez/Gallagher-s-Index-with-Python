"""Two judgements on a line of iʿrāb over a WRITTEN text — the twin of reader.html's ``Kind380``.

``refuse``: may the decision change a word's class?  A verb stays a verb where the shelf's verb owns the form vowel for vowel and no noun
does, where the shelf uses the verb three times as often, or where the seat is jarr and the word ends on a written fatḥa or ḍamma (the jarr is the noun's own mark, al-Kāfiya 1, and this word
does not carry it); a noun stays a noun where only a noun owns the form,
or uses it three times as often; a letter of the closed list stays a letter.

``sign``: the sign a line names must be the one the word wears.  «مِصْرَ» in jarr is a diptote (al-Kāfiya: «غَيْرُ الْمُنْصَرِفِ: بِالضَّمَّةِ
وَالْفَتْحَةِ»), «يَدَيِ» a dual that lost its nūn; any other contradiction leaves the seat, names no sign and is not certain.

``tests/test_kind380.py`` holds the page's record.
"""

from __future__ import annotations

import re
import unicodedata
from typing import Any, Dict, Tuple

_NAMED = re.compile("وَعَلَامَةُ (رَفْعِهِ|نَصْبِهِ|جَرِّهِ|جَزْمِهِ) (الضَّمَّةُ|الْفَتْحَةُ|الْكَسْرَةُ|السُّكُونُ) الظَّاهِرَةُ")
_WEARS = {"الضَّمَّةُ": "\u064f\u064c", "الْفَتْحَةُ": "\u064e\u064b", "الْكَسْرَةُ": "\u0650\u064d", "السُّكُونُ": "\u0652"}
_MARK = re.compile("[\u064b-\u0652]")


def _n(x: str) -> str:
    return re.sub(r"[«»،؛:.!؟\s]", "", unicodedata.normalize("NFC", x or ""))


def diptote(w: str) -> bool:
    """A pattern of the diptotes: أَفْعَل, مَفَاعِل, or a feminine ending."""
    b = re.sub("[\u064b-\u065f\u0670]", "", re.sub("^[وفبلك][َِ](?=[ء-ي])", "", _n(w)))
    return bool(re.search("^[أآ][ء-ي]{2,3}$|^[ء-ي]{2}ا[ء-ي]{2,3}$|[ةىء]$", b))


def refuse(q: Dict[str, Any]) -> bool:
    f, x, y = q["f"], q["x"], q["y"]
    if not x or not y or x == y or not _MARK.search(f[:-1]):
        return False
    if x == "V" and y == "N":
        if re.search("[\u064b-\u064d]", f) or not q["verb"]:
            return False
        if not q["noun"]:
            return True
        if re.search("^(?:[وف]\u064e)?أَ[ء-ي][\u064b-\u0652]*(?:[ء-ي][\u064b-\u0650\u0652]*ه|[ء-يً-ْ]*[ء-ني])\u064f\u0651?$", f) or (q["k"] == "jarr" or q["rule"] in ("jarr", "mudafIlayh")) and re.search("\u0650\u0651?$", f):   # (v489) «هُوَ أَعْلَمُ», «فِي سَمِّ»
            return False
        if q["nV"] >= 3 * max(1, q["nN"]):  # both own the form: the one the shelf uses three times as often is the word
            return True
        return (q["k"] == "jarr" or q["rule"] in ("jarr", "mudafIlayh")) and f[-1:] in "\u064e\u064f" and not diptote(f)
    if x == "N" and y == "V":
        return bool(q["noun"]) and (not q["verb"] or q["nN"] >= 3 * max(1, q["nV"]))
    return x == "H" and bool(q["letter"])


def sign(q: Dict[str, Any]) -> Tuple[str, str]:
    """The kind of the answer ('' where the word wears the sign named) and the line as it reads then."""
    ar = q["ar"]
    m = _NAMED.search(ar)
    if not m:
        return "", ar
    w = re.sub("\u064b[اى]$", "\u064b", _n(q["w"]).replace("\u0651", ""))
    v = w[-1:]
    twain = m.group(1) == "جَرِّهِ" and re.search("\u064eي\u0650$", _n(q["w"]))  # «يَدَيِ»: the kasra under the yāʾ is no sign, the yāʾ is
    if not twain and (not v or v not in "\u064b\u064c\u064d\u064e\u064f\u0650\u0652" or v in _WEARS[m.group(2)]):
        return "", ar
    if q["noun"] and re.search("َ[يى][\u0650\u0652]$", w) and m.group(1) in ("جَرِّهِ", "نَصْبِهِ"):
        return "dual", ar.replace(m.group(0), "وَعَلَامَةُ " + m.group(1) + " الْيَاءُ لِأَنَّهُ مُثَنًّى، وَحُذِفَتِ النُّونُ لِلْإِضَافَةِ", 1)
    if q["noun"] and m.group(1) == "جَرِّهِ" and v == "\u064e" and not q["al"] and not q["enc"] and not re.search("مُضَافٌ(?! إِلَيْهِ)", ar):
        return "diptote", ar.replace(m.group(0), "وَعَلَامَةُ جَرِّهِ الْفَتْحَةُ نِيَابَةً عَنِ الْكَسْرَةِ لِأَنَّهُ مَمْنُوعٌ مِنَ الصَّرْفِ", 1)
    if not q["noun"] and m.group(2) == "السُّكُونُ" and v == "\u0650":   # (v489) «يَفْعَلِ» at the rhyme: its sign is the sukūn still
        return "kasr", ar.replace(m.group(0), "وَعَلَامَةُ جَزْمِهِ السُّكُونُ، وَحُرِّكَ بِالْكَسْرِ", 1)
    return "open", ar.replace(" " + m.group(0), "", 1).replace(m.group(0), "", 1)
