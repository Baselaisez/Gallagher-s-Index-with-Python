"""The case a word's place settles — the first naḥw twin (v371-P, round 3): ``CaseEngine.claim`` of prototype/reader.html.

``CaseEngine().claim(rows, i, oracle)`` answers what the page's ``CaseEngine.claim(rows, i)`` answers:
* ``Claim("raf" | "nasb" | "jarr" | "jazm")`` where the written word settles its case,
* ``Claim("harf")`` for a closed-class letter the analyzer is sure of, ``Claim("mabni")`` where bināʾ is the ruling,
* ``None`` — honest silence where the surface cannot decide (the page's own principle: «a default is not a verdict»).

The page's claim mostly reads the WRITTEN ENDING, guarded by the neighbours and by the analyzer's row. It does not walk governor
families (jarr letter → iḍāfa → inna → …). So the twin's families are the claim's own stages, in the page's order. Each stage
returns ``NEXT`` to pass the word on, or its decision:

1. :class:`Preamble`     the nūn of emphasis, the ism fiʿl, the genus-lā's muḍāf ism, the compound number;
2. :class:`ClosedClass`  the particles and the closed-class words (harf / mabni / silence); the ẓarf before its pronoun;
3. :class:`BuiltNouns`   the trimmed vocative, أَيّ, the restrained compounds, the built pronouns / demonstratives / relatives;
4. :class:`Construct`    the annexed dual and sound plural (بَنِي إِسْرَائِيلَ): the letter, or the governor before it;
5. :class:`Neighbours`   the readings the next or previous word settles (يَا أَبَتِ، لَمْ نَرَهُ، the heavy nūn);
6. :class:`MoodReader`   the verbs: built māḍī / amr, the muḍāriʿ's rafʿ / naṣb / jazm read at the seam (the moods);
7. :class:`NounEnding`   the nouns: the built ones, the five nouns, the seam before a pronoun, the munādā, the diptote, the
   sound feminine plural, and the realisation table (``realize``) narrowed by the jarr context.

The analyzer's row is the input, read as the page made it (``SentenceAnalyzer.analyze``). So are the answers of the OTHER engines the
claim consults; they are not twinned yet and arrive per token in an ``oracle`` mapping:
* ``ismFil``    ``IsmFilEngine.read``
* ``laMudaf``   ``CaseEngine.laMudaf330``
* ``adad``      ``AdadEngine.claim330``
* ``zarf``      ``TaalluqEngine.zarfBase328``;  ``endV``  ``TaalluqEngine.endVowel328``
* ``alifSeat``  ``DabtEngine.alifSeat``;  ``dip``  ``DabtEngine.diptote``
* ``office``    ``Murib.officeCase``;  ``pure``  ``Murib._decidePure(...).out[i]``
* ``nn``        ``RootFinder.nounFromCorpus`` by word
* ``mamnu``     ``MamnuEngine.verdict``

The check «v371-P — the case engine's twins agree» (tools/case_agree.py) compares every token of the shelf.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from typing import Any, Dict, FrozenSet, List, Mapping, Optional, Sequence

NEXT = object()   # a stage passes the word on
K_REALIZE = {"marfu": "raf", "mansub": "nasb", "majrur": "jarr", "majzum": "jazm"}
MABNI_PK = ("pron", "ishara", "mawsul", "shart-jazim", "istif-ism", "ism-fil", "ayyuha", "kinaya", "tafsir", "symbol")
JAZIM_PK = ("jazm", "shart", "shart-jazim", "lam-amr")
_MARKS = re.compile("[\u064b-\u0670\u0655]")
_PRON_TAIL = "(كُمَا|هُمَا|كُمْ|كُنَّ|هُمْ|هُنَّ|نِي|نَا|هَا|كَ|كِ|هُ|هِ)$"


def nfc(s: Any) -> str:
    return unicodedata.normalize("NFC", s) if isinstance(s, str) else ""


def strip_ar(s: Any) -> str:
    """The page's ``stripAr``: the marks off, the waṣl alif plain, the Qurʾānic pause marks gone."""
    if not s:
        return ""
    v = _MARKS.sub("", s)
    if re.search("[\u0671\u06d6-\u06ed]", v):
        v = re.sub("[\u06d6-\u06ed]", "", v.replace("\u0671", "ا"))
    return v


def bare(s: Any) -> str:
    return re.sub("[^\u0621-\u064a]", "", strip_ar(s))


def _t(rx: str, s: str) -> bool:
    return re.search(rx, s) is not None


def _zarf_lemma489(lemma) -> bool:
    """``CaseEngine.zarfLemma489`` (v489): an entry the glossary writes in its naṣb («حَقًّا», «أَيْضًا») is no maqṣūr; one that writes an alif is three letters («عَصًا»)."""
    x = nfc(re.split(r"[()\s]", str(lemma or ""))[0])
    return bool(re.search("\u064b\u0651?ا$", x)) and not re.search("^[ء-ي][\u064e-\u0650][ء-ي]\u064bا$", x)


@dataclass(frozen=True)
class Claim:
    k: str
    by: Optional[str] = None
    v: Optional[str] = None
    why: Optional[str] = None   # the page's «why370»

    def as_page(self) -> Dict[str, str]:
        out = {"k": self.k}
        if self.by is not None:
            out["by"] = self.by
        if self.v is not None:
            out["v"] = self.v
        if self.why is not None:
            out["why370"] = self.why
        return out


class Row:
    """One analyzer row, read-only; a missing field reads as None (the page's undefined)."""

    __slots__ = ("_d",)

    def __init__(self, d: Mapping[str, Any]) -> None:
        self._d = d

    def __getattr__(self, k: str) -> Any:
        return self._d.get(k)

    @property
    def kind_(self) -> str:
        return str(self._d.get("kind") or "")

    @property
    def tense(self) -> str:
        c = self._d.get("cell")
        return str((c or {}).get("tense") or "")


class Ctx:
    """What the stages share for one token."""

    def __init__(self, rows: Sequence[Row], i: int, oracle: Mapping[str, Any], laws: "Laws") -> None:
        self.rows, self.i, self.o, self.laws = rows, i, oracle, laws
        self.r = rows[i]
        w = nfc(self.r.w or "")
        self.w = re.sub("[«»،.:!؟\\s]", "", w)
        self.segs: List[str] = list(self.r.seg or [])
        self.last_seg = bare(self.segs[-1] if self.segs else "")

    def row(self, j: int) -> Optional[Row]:
        return self.rows[j] if 0 <= j < len(self.rows) else None

    def bw(self, j: int) -> str:
        x = self.row(j)
        return bare(x.w or "") if x else ""

    def noun(self, s: str) -> Optional[Mapping[str, Any]]:
        v = (self.o.get("nn") or {}).get(s)
        return v if isinstance(v, dict) and "err" not in v else None

    def office(self) -> Optional[str]:
        v = self.o.get("office")
        return v if isinstance(v, str) else None


@dataclass(frozen=True)
class Laws:
    """The closed lists the claim reads: ``IrabSign.MABNI`` and ``TaalluqEngine.JARR`` (the page's tables, handed in)."""

    mabni: FrozenSet[str]
    jarr: FrozenSet[str]


class Preamble:
    def decide(self, c: Ctx) -> Any:
        r, kind = c.r, c.r.kind_
        if r.tawkid326 and kind.startswith("verb"):
            t = r.tawkid326
            return Claim("mabni") if t.get("bina") != "murab" else Claim("jazm" if t.get("gov") == "jazm" else "raf")
        if not kind.startswith("verb") and c.o.get("ismFil") is True:
            return Claim("mabni")
        if c.i > 0 and kind.startswith("noun") and c.o.get("laMudaf") is True:
            return Claim("nasb", "laMudaf")
        if r.adad330:
            a = c.o.get("adad")
            if a or (r.adad330 or {}).get("part") == 1:
                return Claim(a["k"], a.get("by"), a.get("v")) if isinstance(a, dict) and a.get("k") else None
        return NEXT


class ClosedClass:
    def decide(self, c: Ctx) -> Any:
        r, kind = c.r, c.r.kind_
        if len(c.segs) >= 2 and re.match("^(هم|كم)$", c.last_seg) and not kind.startswith("verb"):
            c.w = re.sub("([هك][\u064f\u0650]م)\u064f$", "\\1\u0652", c.w, count=1)
        w = c.w
        b164t = bare(w)
        if kind == "particle" and _t("[\u064b-\u064d]", w) and len(b164t) >= 3 and not re.match("^(اذا|إذا|اذن|إذن)$", b164t) and not _t("ئذ$", b164t):
            return Claim("nasb" if "\u064b" in w else "raf" if "\u064c" in w else "jarr")
        bm = re.sub("^[وف](?=..)", "", bare(w), count=1)
        wm = re.sub("^[وف]\u064e", "", w, count=1)
        if (re.match("^(لم|بم|فيم|مم|علام|الام|إلام)$", bm) and _t("\u064e\u0651?$", wm) and not _t("\u0652$", wm)
                and (bm != "لم" or wm.startswith("ل\u0650")) and (bm != "بم" or wm.startswith("ب\u0650"))):
            return None
        if bm == "لما" and re.match("^ل\u064eم\u064eا$", wm):
            return None
        if kind == "particle" and len(c.segs) >= 2 and re.match("^(ني|نا|ه|ها|هم|هن|هما|ك|كم|كن|كما|ي)$", c.last_seg):
            return None
        bq = re.sub("^[أإآ]", "ا", re.sub("^[وف](?=...)", "", bare(w), count=1), count=1)
        if kind == "particle" and bq == "اذا" and w.startswith("فَ") and any(re.search("idha of SURPRISE", n or "") for n in (r.notes or [])):
            return Claim("harf")
        if bq == "كيف" and _t("[\u064b\u064c\u064d]$", w):
            return Claim("jarr" if w.endswith("\u064d") else "nasb" if w.endswith("\u064b") else "raf")
        if kind == "particle" and re.match("^(اذا|اذ|حيث|اين|كيف|متى|الان|هنا|ههنا|هاهنا|هناك|امس)$", bq):
            return Claim("mabni")
        nx = c.row(c.i + 1)
        if (kind == "particle" and re.sub("^[وف]", "", bare(w), count=1) == "لما" and "مَّ" in w and nx is not None
                and (nx.kind_.startswith("verb") or nx.pk == "kana" or re.match("^(ان|أن)$", bare(str(nx.w or ""))))
                and not re.search("mudari|majzum|mansub", nx.tense, re.I)
                and not (not nx.cell and re.match("^[يتنأ]", bare(str(nx.w or ""))) and nfc(str(nx.w or "")).endswith("\u0652"))):
            return Claim("mabni")
        if kind == "particle" and re.match("^[أا]?[وف]?كلما$", bare(w)):
            return Claim("mabni")
        if kind == "particle" and re.match("^(كذا|هكذا|كذلك|كذلكم)$", re.sub("^[وف]", "", bare(w), count=1)):
            return Claim("mabni")
        if kind == "particle":
            return Claim("harf") if r.sure else None
        z = c.o.get("zarf")
        pv = c.row(c.i - 1)
        if (isinstance(z, dict) and "err" not in z and z.get("hasPron") and not z.get("time") and not re.match("^(سوى|نحو|حين)$", z.get("base") or "")
                and not (pv is not None and pv.kind == "particle" and bare(pv.w or "") in c.laws.jarr)):
            if re.match("^(لدى|لدي|لدن)$", z.get("base") or ""):
                return Claim("mabni")
            if c.o.get("endV") == "nasb" or bare(c.segs[-1] if c.segs else "") == "ي":
                return Claim("nasb")
        return NEXT


class BuiltNouns:
    _K5 = {"\u064f": "raf", "\u064c": "raf", "\u064e": "nasb", "\u064b": "nasb", "\u0650": "jarr", "\u064d": "jarr"}

    def decide(self, c: Ctx) -> Any:
        r, w, rows, i, kind = c.r, c.w, c.rows, c.i, c.r.kind_
        if i == 0 and len(rows) > 1 and rows[1].kind_.startswith("verb") and bare(w) == "رب" and _t("\u0650\u0651?$", w) and "\u064d" not in w:
            return None
        if (r.pk or "") in ("shart-jazim", "istif-ism") and re.match("^[وف]?أي$", bare(w)):
            m = re.search("([\u064b\u064c\u064d\u064e\u064f\u0650])\u0651?$", w)
            return Claim(self._K5[m.group(1)]) if m else None
        bq2 = re.sub("[أإآ]", "ا", re.sub("^[وف](?=...)", "", bare(w), count=1))
        if re.match("^(كما|انما|كانما|ربما|لئن|كيما|حتى)$", bq2):
            return Claim("harf")
        ba = bare(w)
        if re.match("^[وف]?[بلك]?[أا]ي$", ba) and "\u0651" in w:
            if re.match("^[وف]?\u064e?[بلك]\u0650", w):
                return Claim("jarr")
            m = re.search("[\u064b-\u0650]$", w.replace("\u0651", ""))
            kk = self._K5.get(m.group(0)) if m else None
            if kk:
                return Claim(kk)
        if re.match("^[وف]?[أا][وف]?ليست?$", ba) and kind.startswith("verb"):
            return Claim("mabni")
        if re.match("^[وف]?[ينتأا]ك$", ba) and re.match("^[وف]?\u064e?[ينتأ]\u064eكُ$", w):
            return Claim("jazm")
        if re.match("^[وف]?[لبك](ان|أن|إن)(ه|ها|هم|هما|هن|ك|كم|كما|كن|ني|نا|ي)$", ba) and _t("ن\u064e?\u0651", w) and not kind.startswith("verb"):
            return None
        if (r.pk or "") in MABNI_PK:
            return Claim("mabni")
        bq = bare(w)
        if (bq == "كرب" and c.bw(i - 1) == "معدي") or (bq == "معدي" and c.bw(i + 1) == "كرب") or bq == "معديكرب":
            return Claim("mabni")
        if r.pk in ("ma", "man") and kind.startswith("noun"):
            return Claim("mabni")
        pv = c.row(i - 1)
        if i > 0 and pv is not None and bare(pv.w or "") == "يا" and w.endswith("َا") and kind.startswith("noun") and c.o.get("alifSeat") is True:
            return Claim("nasb", "ya-alif")
        return NEXT


class Construct:
    def decide(self, c: Ctx) -> Any:
        r = c.r
        if not (r.construct and r.kind_.startswith("noun")):
            return NEXT
        letter = (r.construct or {}).get("letter")
        if letter in ("waw", "alif"):
            return Claim("raf")
        if r.fusedJarr or r.afterJarr:
            return Claim("jarr")
        p = c.row(c.i - 1)
        if p is None:
            return None
        if p.kind_.startswith("verb") or p.pk in ("inna", "kana"):
            return Claim("nasb")
        if p.pk == "jarr" or any(re.search("MUDAF — and its consequences", n or "") for n in (p.notes or [])):
            return Claim("jarr")
        return None


class Neighbours:
    def decide(self, c: Ctx) -> Any:
        r, w, i, kind = c.r, c.w, c.i, c.r.kind_
        pv = c.row(i - 1)
        pvB = re.sub("[أإآ]", "ا", bare(str(pv.w or ""))) if i > 0 and pv is not None else ""
        hostJ = re.sub(_PRON_TAIL, "", w, count=1)
        if r.ya163:
            return Claim("nasb")
        b164 = bare(w)
        if re.match("^ن\u064eع\u064eم\u0652$", w):
            return Claim("harf")
        if pvB == "يا" and re.match("^(ابت|امت)$", re.sub("[أإآ]", "ا", b164)) and w.endswith("\u0650"):
            return Claim("nasb")
        if b164 == "ربي" and re.match("^ر\u064eب(\u0650\u0651|\u0651\u0650)ي$", w):
            oc = c.office()
            return Claim(oc, "office") if oc == "jarr" else None
        if kind.startswith("verb") and re.match("^[وف]?\u064e?أ\u064e[\u0621-\u064a]\u0652[\u0621-\u064a]\u064eا(نَا|نِي)$", w):
            return Claim("mabni")
        if (re.match("^[وفا]?[وف]?لم$", pvB) and re.match("^[أنيت][\u064e\u064f]", w) and hostJ != w and _t("[\u064e\u064f\u0650]$", hostJ)
                and len(bare(hostJ)) <= 4):
            return Claim("jazm")
        if (pvB == "اي" and re.match("^(رب|قوم|ابت|عباد)$", re.sub("[أإآ]", "ا", bare(w))) and w.replace("\u0651", "").endswith("\u0650")
                and not _t("[\u064b-\u064d]", w) and re.sub("[^\u0621-\u064a\u064b-\u0652]", "", nfc(str(pv.w or ""))) == "أَيْ"):
            return None
        if (pvB == "لا" and re.match("^[أنيت][\u064e\u064f]", w) and _t("[\u0621-\u064a]\u064eن(?:\u064e\u0651|\u0651\u064e)$", hostJ)
                and len(bare(hostJ)) >= 5 and not _t("[\u064b-\u064d]", w)):
            return Claim("mabni")
        if (re.match("^[وف]?لَ[أنيت]", w) and _t("ن(?:\u064e\u0651|\u0651\u064e)$", re.sub(_PRON_TAIL, "", w, count=1))
                and len(bare(w)) >= 6 and not _t("[\u064b\u064c\u064d]", w)):
            return Claim("mabni")
        if (kind.startswith("verb") and r.enc and re.match("^[وف]?َ?أَ[بخ]َا", w) and re.match("^[وف]?[اأ][بخ]ا.{1,3}$", bare(w))
                and ((r.cell or {}).get("tense") == "mazi")):
            o5 = c.o.get("pure")
            if (isinstance(o5, dict) and "err" not in o5 and (o5.get("k") == "nasb" or re.match("^(maful|maful2|innaIsm|kanaKhabar|munada|munadaMudaf|atf|badal)$", o5.get("rule") or ""))
                    and o5.get("rule") != "mazi"):
                return Claim("nasb")
        return NEXT


class MoodReader:
    """The verbs: what the muḍāriʿ's ending says of its mood, read at the seam past the object pronoun."""

    @staticmethod
    def _prev_jazim(c: Ctx) -> bool:
        p = c.row(c.i - 1)
        return bool(c.i > 0 and p is not None and ((p.pk or "") in JAZIM_PK or p.nahy))

    def gem_jazm(self, c: Ctx, host: str) -> Optional[str]:
        """The page's ``CaseEngine.gemJazm334``: the doubled muḍāriʿ after a jāzim keeps the jazm whatever vowel its twin wears."""
        r, pv = c.r, c.row(c.i - 1)
        if pv is None or r.enc:
            return None
        if not ((pv.pk or "") in JAZIM_PK or pv.nahy):
            return None
        rd = [x for x in re.split(r"\s+", str(r.root or "")) if x]
        if len(rd) != 3 or rd[1] != rd[2]:
            return None
        h = nfc(str(host or ""))
        m = re.search("([\u064b-\u0652]?)([\u0621-\u064a])([\u064e\u064f\u0650])\u0651$", h)
        if not m or m.group(2) != rd[2]:
            return None
        if not re.match("^[يتنأ]", strip_ar(h)):
            return None
        v = "fatha" if m.group(3) == "\u064e" else "kasra" if m.group(3) == "\u0650" else "damma"
        if v == "damma" and m.group(1) != "\u064f":
            return None
        return v

    @staticmethod
    def _nun_root373(r: Any, host: str) -> bool:
        """V373-INT: «أَنْ تَسْتَعِينَ» — the nūn is the verb's own last root letter and the person none of the five (the page's CaseEngine.nunRoot373)."""
        cell = r.cell
        if not cell:
            return False
        form = bare(str(cell.get("form") or ""))
        person = cell["person"] if isinstance(cell.get("person"), int) else cell.get("i")  # a derived cell's person: «تُفْتَنُونَ» (root ف ت ن) is one of the five
        return person in (0, 3, 6, 12, 13) and bare(str(r.root or "")).endswith("ن") and bool(re.search("[^ن]ن$", form)) and bare(host).endswith(form)

    def decide(self, c: Ctx) -> Any:
        r, w, i, rows = c.r, c.w, c.i, c.rows
        if not r.kind_.startswith("verb"):
            return NEXT
        t = r.tense
        pv, nx = c.row(i - 1), c.row(i + 1)
        if ("majhulMazi" in t and re.match("^أ\u064f[\u0621-\u064a]\u0652[\u0621-\u064a]\u0650[\u0621-\u064a]\u064e$", w) and i > 0 and pv is not None and nx is not None
                and re.match("^[وف]?(ان|أن|لن|كي)$", bare(pv.w or ""))
                and re.match("^ال.*\u064e$", re.sub("[«»،.:!؟\\s]", "", nfc(str(nx.w or ""))).replace("\u0651", ""))):
            return Claim("nasb")
        if re.search("mazi|amr|majhulMazi", t):
            return Claim("mabni")
        if re.match("^[وف]?أ?ليس$", bare(w)):
            return Claim("mabni")
        cform = str((r.cell or {}).get("form") or "")
        cellB = bare(cform)
        wB = re.sub("^ل(?=[يتنأ]..)", "", re.sub("^[وف](?=...)", "", bare(w), count=1), count=1)
        whole = bool(cellB) and cellB == wB and (not r.enc or (
            re.sub("[\u064b-\u0652]+$", "", re.sub("^[وف]\u064e", "", w, count=1), count=1) == re.sub("[\u064b-\u0652]+$", "", nfc(cform), count=1)
            and i > 0 and pv is not None and re.match("^[وف]?(ان|أن|لن|كي|لكي|حتى|اذن|إذن)$", bare(str(pv.w or "")))))
        host = re.sub("^[وف]َ", "", w, count=1)
        if not whole:
            host = re.sub("(نِي|نَا|كُمَا|كُمْ|كُنَّ|كَ|كِ|هُمَا|هِمَا|هُمْ|هِمْ|هُنَّ|هِنَّ|هَا|هُ|هِ)$", "", host, count=1)
        is_mudari = bool(re.search("mudari|mansub|majzum|majhulMudari", t)) or (not t and bool(re.match("^[يتنأآ]", bare(host))))
        if not is_mudari:
            return None
        prev_jazim = self._prev_jazim(c)
        if t.startswith("majzum") and r.enc and prev_jazim and not re.search("[اوي]$", cellB):
            return Claim("jazm")
        hb = bare(host)
        if re.search("[اى]$", hb):
            return None
        if hb.endswith("ي"):
            return Claim("nasb") if host.endswith("يَ") else None
        if len(hb) <= 2:
            return None
        if _t("ن(?:\u064e\u0651|\u0651\u064e)$", re.sub(_PRON_TAIL, "", w, count=1)) and re.match("^[وف]?لَ[أنيت]", w):
            return Claim("mabni")
        if _t("ن[\u064b-\u0670]*\u0651[\u064b-\u0670]*$", host):
            rt5 = re.sub("[^\u0621-\u064a]", "", str(r.root or ""))
            if rt5 and not rt5.endswith("ن"):
                return Claim("mabni")
        if _t("\u064f\u0651?و$", host) and cellB.endswith("و") and re.search("[اىو]$", bare(str(r.lemma or ""))):
            return None
        if _t("\u064f\u0651?و$", host):
            for j in range(i - 1, -1, -1):
                if (rows[j].pk or "") in ("shart", "shart-jazim", "jazm"):
                    return Claim("jazm")
            return None
        if host.endswith("وْنَ"):
            return Claim("raf")
        if host.endswith("ْنَ"):
            return Claim("mabni")
        if _t("\u064f\u0651?ونَ$|\u064e\u0651?انِ$|\u0650\u0651?ينَ$", host) and not self._nun_root373(r, host) and len(re.sub("^[وف]?ل(?=[يتنأ])", "", hb, count=1)) >= 5:
            return Claim("raf")
        marks = [ch for ch in host if ch in "\u064b\u064c\u064d\u064e\u064f\u0650\u0652"]
        last = marks[-1] if marks else None
        lm = bare(str(r.lemma or ""))
        jz = prev_jazim or (bool(re.match("^[وف]?لْ?ِ?[يتنأ]", w)) and t.startswith("majzum"))
        if (re.search("[اىوي]$", lm) and not re.search("[اىوي]$", hb) and _t("[\u064e\u064f\u0650]$", host) and t.startswith("majzum")
                and (jz or (not r.enc and len(hb) >= 3 and len(hb) == len(lm) and i > 0 and pv is not None
                            and re.match("^[وفأ]?[وف]?(لم|لا|ان|إن|لما)$", bare(str(pv.w or "")))))):
            return Claim("jazm")
        g = self.gem_jazm(c, host)
        if g:
            return Claim("jazm", "gem334", g)
        if last == "\u064f":
            return Claim("raf")
        if last == "\u064e":
            return Claim("jazm" if t.startswith("majzum") and r.cell and ((r.cell or {}).get("gov") == "jazim" or prev_jazim) else "nasb")
        if last == "\u0652":
            return Claim("jazm")
        if last == "\u0650" and t.startswith("majzum"):
            return Claim("jazm")
        return None


class NounEnding:
    UNIT = re.compile("^(احد|احدى|ثلاث|ثلاثة|اربع|اربعة|خمس|خمسة|ست|ستة|سبع|سبعة|ثماني|ثمانية|تسع|تسعة|حادي|حادية|ثاني|ثانية|ثالث|ثالثة|رابع|رابعة|خامس|خامسة|سادس|سادسة|سابع|سابعة|ثامن|ثامنة|تاسع|تاسعة)$")
    TEN = re.compile("^(عشر|عشرة)$")

    @staticmethod
    def _lemma0(x: Any) -> str:
        return re.split("[()\\s]", str(x or ""))[0]

    def _nb(self, c: Ctx, j: int) -> str:
        x = c.row(j)
        if x is None:
            return ""
        s = re.sub("[أإآ]", "ا", bare(str(x.w or "")))
        s = re.sub("^[وفبكل](?=...)", "", s, count=1)
        return re.sub("^ال(?=...)", "", s, count=1)

    @staticmethod
    def _fat(x: Any) -> bool:
        return re.sub("[«»،.:!؟\\s]", "", nfc(str(x or ""))).endswith("\u064e")

    def decide(self, c: Ctx) -> Any:   # noqa: C901 — the page's own cascade, step for step
        r, w, i, kind, rows = c.r, c.w, c.i, c.r.kind_, c.rows
        if not kind.startswith("noun"):
            return NEXT
        pv, nx = c.row(i - 1), c.row(i + 1)
        me = self._nb(c, i)
        if self.TEN.match(me) and self._fat(w) and ((self.UNIT.match(self._nb(c, i - 1)) and self._fat(pv.w if pv else "")) or re.match("^(اثنا|اثني|اثنتا|اثنتي)$", self._nb(c, i - 1))):
            return Claim("mabni")
        if self.UNIT.match(me) and self._fat(w) and nx is not None and self.TEN.match(self._nb(c, i + 1)) and self._fat(nx.w):
            return Claim("mabni")
        bw = bare(w)
        if re.match("^[وف]?اللهم$", bw):
            return Claim("mabni")
        if re.match("^(قبل|بعد)$", re.sub("^[وف]", "", bw, count=1)) and w.endswith("\u064f") and not r.enc:
            return Claim("mabni")
        if bw == "غير" and w.endswith("\u064f") and i > 0 and re.match("^[وف]?(لا|ليس)$", bare(str(pv.w or "") if pv else "")):
            return Claim("mabni")
        if re.match("^[وف]حسب$", bw) and w.endswith("\u064f") and not r.enc:
            return Claim("mabni")
        if w.endswith("وَيْهِ") and (re.match("^[وفبكل]?(سيبويه|نفطويه|راهويه|خالويه|درستويه|عمرويه|مسكويه|حمدويه)$", bw) or bare(str(r.lemma or "")).endswith("ويه")):
            return Claim("mabni")
        if re.match("^[وفبكل]?(ذلكما|ذلكم|ذلكن|تلكما|تلكم|تلكن|اولئكم)$", re.sub("[أإآ]", "ا", bw)):
            return Claim("mabni")
        if w.endswith("يَ") and not w.endswith("\u0650\u0651يَ"):
            return None
        if r.ya187 and not r.afterJarr and w.endswith("\u0650\u0651ي"):
            oc = c.office()
            return Claim(oc, "office") if oc == "jarr" else None
        if w.endswith("ِي") and not re.match("^[وفبكل]?ال", bw):
            return None
        if re.search("\u064d\u0651?$", w) and not (r.afterJarr and not (i > 0 and pv is not None and re.match("^[وف]?رب$", bare(pv.w or "")))):   # (v372-ENG) مُتَعَدٍّ: the kasratān stands before the shadda
            nn = c.noun(w)
            lms = [re.split("[\\s(]", nfc(x))[0] for x in (str(r.lemma or ""), str((nn or {}).get("lemma") or ""))]
            if any(re.search("\u064d\u0651?$|ِي$", x) for x in lms):
                return None
            if not r.lemma and not nn and re.match("^.ا.$", bw):
                return None
        if re.match("^[وف]?[وفتب]?ا?لله$", bw):
            m = re.search("([\u064b\u064c\u064d\u064e\u064f\u0650])\u0651?$", w)
            lm = m.group(1) if m else None
            return Claim("jarr") if lm == "\u0650" else Claim("raf") if lm == "\u064f" else Claim("nasb") if lm == "\u064e" else None
        lemB = bare(self._lemma0(r.lemma))
        whole_pl = False
        if re.search("[هك][\u064e\u064f\u0650]$", w):
            e = c.noun(re.sub("^[وف]\u064e", "", w, count=1))
            pb = re.split("[\\s،]+", re.sub("[^\u0621-\u064a\\s،]", "", strip_ar(str((e or {}).get("plural") or ""))))
            whole_pl = bool(e and re.sub("^[وف](?=...)", "", bw, count=1) in pb)
        seam = None
        if not (whole_pl or (re.match("^[وف]?([بكل]?ال|لل)", bw) and not (len(lemB) >= 3 and bw.startswith(lemB)))):
            seam = re.match("^(.+)(هُمَا|كُمَا|هِمَا|هُمْ|هِمْ|هُنَّ|هِنَّ|كُمْ|كُنَّ|نَا|هَا|هُ|هِ|كَ|كِ)$", w)
        if seam and len(bare(seam.group(1))) >= 2:
            host = seam.group(1)
            hostB = bare(host)
            tl = (bare(seam.group(2)) or "")[:1]
            lb = bare(str(r.lemma or ""))
            if not (lb and tl and lb.endswith(tl) and len(lb) == len(hostB) + 1):
                h5 = re.sub("[أإآ]", "ا", hostB)
                h5 = re.sub("^[وف](?=...)", "", h5, count=1)
                h5 = re.sub("^[بلك](?=(ابي|اخي|حمي)$)", "", h5, count=1)
                if re.match("^(ابا|اخا|حما)$", h5):
                    return Claim("nasb")
                if re.match("^(ابو|اخو|حمو)$", h5):
                    return Claim("raf")
                if re.match("^(ابي|اخي|حمي)$", h5):
                    return Claim("jarr")
                if seam.group(2).startswith("ك") and host.endswith("\u064e"):
                    return None
                if re.search("[اىوي]$", hostB):
                    return None
                if _t("\u064e[\u064b-\u0670]*اتِ$", host) and len(hostB) >= 4 and not bare(self._lemma0(r.lemma)).endswith("ات"):
                    if r.afterJarr or r.fusedJarr:
                        return Claim("jarr")
                    oc = c.office()
                    return Claim(oc, "office") if oc in ("nasb", "jarr") else None
                if re.sub("ى", "ي", re.sub("[أإآ]", "ا", hostB)) in c.laws.mabni:
                    return Claim("mabni")
                marks = [ch for ch in host if ch in "\u064b\u064c\u064d\u064e\u064f\u0650\u0652"]
                lm = marks[-1] if marks else None
                return Claim("raf") if lm == "\u064f" else Claim("jarr") if lm == "\u0650" else Claim("nasb") if lm == "\u064e" else None
        whole = re.sub("ى", "ي", re.sub("[أإآ]", "ا", bw))
        if re.sub("^[وفبكل]", "", whole, count=1) in c.laws.mabni and whole not in c.laws.mabni and not _t("[\u064b-\u064d]", w):
            return None
        if re.sub("[«»،.:!؟]", "", nfc(w)).endswith("\u0652"):
            return None
        if (_t("\u064e\u0651?$", w) and "\u064b" not in w and r.afterJarr and not bw.startswith("ال")
                and not (whole in c.laws.mabni and not _t("[\u064b\u064c\u064d]", w))):
            return Claim("jarr")
        dip = c.o.get("dip") is True
        if any(re.search("MUDAF ILAYH — in jarr", n or "") for n in (r.notes or [])) and w.endswith("\u064e") and not _t("[\u064b\u064c\u064d]", w) and not r.enc:
            if dip:
                return Claim("jarr", "fatha-niyaba")
        if w.endswith("\u064e") and "\u064b" not in w and not r.enc and not re.match("^[وفبكل]?ال", bw):
            if dip and c.office() == "jarr":
                return Claim("jarr", "fatha-niyaba")
        if w.endswith("\u064e") and "\u064b" not in w:
            nn = c.noun(w)
            if nn and "propn" in str(nn.get("pos") or ""):
                pw = re.sub("[«»،.:!؟\\s]", "", nfc(str(pv.w or ""))) if (i > 0 and pv is not None) else ""
                pn = c.noun(pw) if (pv is not None and pv.kind_.startswith("noun")) else None
                if (pv is not None and pv.kind_.startswith("noun") and not pv.enc and not _t("[\u064b-\u064d]", pw)
                        and _t("[\u064e-\u0650]$", pw.replace("\u0651", "")) and not re.match("^[وفبكل]?ال", bare(pw))
                        and not (pn and "propn" in str(pn.get("pos") or ""))
                        and not _t("(هُ|هِ|هَا|هُمْ|هِمْ|هُمَا|هِمَا|هُنَّ|كَ|كِ|كُمْ|كُمَا|نَا)$", pw) and not re.match("^[وف]\u064e", w)):
                    return Claim("jarr", "idafa")
                oc = c.office()
                return Claim(oc, "office") if oc in ("nasb", "jarr") else None
            if re.match("^أفعل", re.sub("[أإآ]", "أ", bare(str(r.wazn or "")))):
                return None
            wb0 = re.sub("^[وفبكل]?(ال)?", "", bw, count=1)
            if re.match("^(آخر|أخر|أخرى|اخرى|كبرى|صغرى|عظمى|عليا|قصوى|أولى|اولى|وسطى)$", wb0):
                return None
            if re.match("^[وفبكل]?[\u0621-\u064a]\u064e[\u0621-\u064a]\u0652[\u0621-\u064a]\u064eاءَ$", nfc(w)):
                return None
            nd = c.noun(w)
            if nd and nd.get("gloss"):
                g = nd["gloss"]
                txt = str((g.get("en") or "") + " " + (g.get("tr") or ""))
                if re.match("^(?![\\s\\S]*triptote)[\\s\\S]*(diptote|mamnu|gayr-ı munsarif)", txt, re.I):
                    return None
        if "\u064b" in w and re.search("[اى]$", bare(str(r.lemma or ""))) and not _zarf_lemma489(r.lemma):
            return None
        if (w.replace("\u0651", "").endswith("\u064e") and "\u064b" not in w and i > 0 and pv is not None
                and re.sub("^[وف]", "", bare(pv.w or ""), count=1) == "لا"
                and not re.match("^[وف]?\u064e?ال(\u0652|[\u0621-\u064a][\u064b-\u0650]?\u0651)", w)):
            return Claim("mabni")
        if i > 0 and pv is not None and bare(pv.w or "") == "يا":
            if _t("(ُونَ|َانِ)$", w):
                return Claim("mabni")
            if _t("\u0650[\u064b-\u0670]*ينَ$", w):
                return Claim("nasb")
            if _t("[\u064b\u064e]$", w.replace("\u0651", "")):
                return Claim("nasb")
            if re.sub("[أإآ]", "ا", bare(w)) in ("ابا", "اخا", "حما"):   # (v493) يَا أَبَا مُحَمَّدٍ: annexed, manṣūb by the alif of the five nouns
                return Claim("nasb")
            if r.enc and re.match("^(نا|ه|ها|هم|هما|هن|ك|كم|كما|كن|ي)$", str(r.enc)) and kind.startswith("noun"):
                return Claim("nasb")
            if w.replace("\u0651", "").endswith("\u0650") and "\u064d" not in w:
                return None
            return Claim("mabni")
        if _t("\u064e[\u064b-\u0670]*اتِ$|\u064e[\u064b-\u0670]*اتٍ$", w):
            if r.afterJarr or re.match("^[وف]?\u064e?(لِل|بِال|كَال)(\u0652|[\u0621-\u064a][\u064b-\u0650]?\u0651)", w):
                return Claim("jarr")
            oc = c.office()
            return Claim(oc, "office") if oc in ("nasb", "jarr") else None
        bw5 = re.sub("[أإآ]", "ا", bw)
        if re.match("^[وف]", bw5) and len(bw5) == 4 and re.match("^[وف]\u064e", nfc(w)):
            bw5 = bw5[1:]
        if bw5 in ("ابو", "اخو", "حمو"):
            return Claim("raf")
        if bw5 in ("ابا", "اخا", "حما"):
            return Claim("nasb")
        if bw5 == "ذا" and (r.afterJarr or len(r.seg or []) >= 2):
            return Claim("mabni")
        if (_t("(\u064b\u0627|\u0627\u064b|ة\u064b|ء\u064b)$", w.replace("\u0651", "")) and (not re.search("[ىا]$", bare(str(r.lemma or ""))) or _zarf_lemma489(r.lemma))
                and not re.match("^(إذا|اذا|إذن|اذن)$", bw)):
            return Claim("nasb")
        mv = c.o.get("mamnu")
        if (w.replace("\u0651", "").endswith("\u064e") and not r.enc and not re.match("^[وفبكل]?ال", bw)
                and isinstance(mv, dict) and mv.get("sure") and mv.get("barred") and not mv.get("mabni")):
            oc = c.office()
            if oc in ("jarr", "nasb"):
                return Claim(oc, "office")
        rz = r.realize
        if not rz or not rz.get("cases"):
            return None
        cases = list(rz.get("cases") or [])
        if "mabni" in cases:
            return Claim("mabni")
        if rz.get("manner") in ("taqdiri", "mahalli"):
            return None
        if rz.get("by") == "huruf" and _t("\u064e[\u064b-\u0670]*انِ$", w):
            after_mundhu = i > 0 and pv is not None and re.match("^[وف]?(مذ|منذ)$", bare(pv.w or "")) is not None   # (v372-ENG) «مُنْذُ يَوْمَانِ»
            return Claim("jarr") if (r.afterJarr and not after_mundhu) else None
        if rz.get("by") == "huruf":
            if ((w.endswith("ُونَ") and len(bw) < 5 and not re.match("^[\u0621-\u064a][\u064e\u0650]", w))
                    or (w.endswith("نِ") and not _t("\u064e[\u064b-\u0670]*انِ$", w) and not _t("\u0650ينَ?$", w)
                        and not (w.endswith("َيْنِ") and len(re.sub("^[وفبكل]?(ال|لل)?", "", bw, count=1)) >= 5))):
                m2 = [ch for ch in w if ch in "\u064b\u064c\u064d\u064e\u064f\u0650"]
                lm2 = m2[-1] if m2 else None
                if lm2 in ("\u064f", "\u064c"):
                    return Claim("raf")
                if lm2 in ("\u064e", "\u064b"):
                    return Claim("nasb")
                if lm2 in ("\u0650", "\u064d"):
                    return Claim("jarr")
                return None
        cand = [K_REALIZE[x] for x in cases if x in K_REALIZE]
        if len(cand) > 1 and r.afterJarr:
            cand = [x for x in cand if x == "jarr"]
        if len(cand) > 1 and (r.fusedJarr or (re.match("^[وف]?[بكل]\u0650?[\u064b-\u0670]*(ال|ل)", w) and re.match("^[وف]?(بال|كال|لل)", bw))):
            cand = [x for x in cand if x == "jarr"]
        if bw.endswith("لذين"):
            return None
        bq = re.sub("^[وف](?=...)", "", bw, count=1)
        lq = re.sub("^ال", "", bare(self._lemma0(r.lemma)), count=1)
        if len(cand) > 1 and re.match("^[بكل]", bq) and lq and lq[0] != bq[0] and re.match("^(?:[وف]َ)?(?:[بل]ِ|كَ)", w):
            cand = [x for x in cand if x == "jarr"]
        if _t("(َيْنِ|ِينَ|\u064e[\u064b-\u0670]*اتِ)$", w) and kind.startswith("noun") and re.match("^[وف]?\u064e?(لِل|بِال|كَال)(\u0652|[\u0621-\u064a][\u064b-\u0650]?\u0651)", w):
            return Claim("jarr")
        if (_t("(َيْنِ|ِينَ)$", w) and any(x in ("nasb", "jarr") for x in cand) and "raf" not in cand
                and not (len(cand) == 1 and cand[0] == "jarr" and (r.afterJarr or r.fusedJarr)) and kind.startswith("noun")):
            oc = c.office()
            if oc in ("nasb", "jarr"):
                return Claim(oc, "office")
        return Claim(cand[0]) if len(cand) == 1 else None


# ── the passes the page lays over the claim afterwards (reader.html: Nahw368's «مَا» seat, V370's decade, v371-E's «مَا» negation) ──

_PUNCT_F = re.compile('[«»،.:!؟؛•"()]')
_PUNCT_N = re.compile("[«»،.:!؟؛]")
_STOP_SEAT = re.compile("[.:!؟؛،]")


def _N(s: Any) -> str:
    return nfc(str(s or "")) if s is not None else ""


def _b370(s: Any) -> str:
    """``V370.B``: the bare letters, the hamza seats kept."""
    return re.sub("[^\u0621-\u064a]", "", strip_ar(_N(s)))


def _nbare(r: Optional[Row]) -> str:
    """``Nahw368.bare``: the bare letters, the hamza seats and the alif maqṣūra read plain."""
    h = re.sub("[\u064b-\u0652\u0670\u0640]", "", _N((r.w if r else None) or ""))
    return re.sub("[^\u0621-\u064a]", "", h).translate(str.maketrans("أإآٱى", "ااااي"))


def _F(r: Optional[Row]) -> str:
    return _PUNCT_F.sub("", _N((r.w if r else None) or ""))


def _is_v(x: Optional[Row]) -> bool:
    return x is not None and x.kind_.startswith("verb") and not x.kindNoun


def _punct(x: Optional[Row]) -> str:
    return str((x.punct if x else None) or "")


class MaSeat:
    """``Nahw368.maSeat`` with its v370 extension: the «مَا» the claim read as a letter («harf») that the matn's frame makes a noun
    (built, «mabni»): «بِمَعْنَى مَا»، «مِنْ لِـ … وَمَا لِـ», the elative question «مَا أَحْسَنُ مِنْ …», «وَهُوَ مَا …», «مَعَ مَا», «مَا أَحْسَنَهُ», the doer
    after a jarr phrase. The page applies it only where the analyzer's pk is «ma»."""

    NAQ = re.compile("^(زال|يزال|تزال|نزال|برح|يبرح|فتئ|يفتا|انفك|ينفك|دام)$")
    SPEECH = re.compile("^[وف]?(قال|قالت|قالوا|قلت|يقول|تقول|يقولون|قيل|فقال)$")
    PP = re.compile("^(اليها|اليه|اليهم|عليها|عليه|عليهم|لها|له|لهم|بها|به|بهم|منها|منه|منهم|لكان|لكأن)$")

    @staticmethod
    def _row(rows: Sequence[Row], j: int) -> Optional[Row]:
        return rows[j] if 0 <= j < len(rows) else None

    def elative_q(self, rows: Sequence[Row], i: int) -> bool:
        n, n2 = self._row(rows, i + 1), self._row(rows, i + 2)
        if not n or not n2:
            return False
        nf = _F(n).replace("\u0651", "")
        if not re.search("^أَ.ْ.َ.ُ$|^أَ.َ.ُ$", nf):
            return False
        p = self._row(rows, i - 1)
        pb = _nbare(p) if p else ""
        if (i > 0 and not re.match("^[وف]", _nbare(rows[i])) and not re.match("^[وف]?(قال|قالت|قالوا|قلت|قيل|فقال|فقالت)$", pb)
                and not _STOP_SEAT.search(_punct(p))):
            return False
        n2b, n2f = _nbare(n2), _F(n2).replace("\u0651", "")
        return bool(re.match("^(من|منه|منها|منهم|منك|مني)$", n2b) or (n2b.startswith("ال") and re.search("(ِ|َيْنِ|ِينَ)$", n2f)))

    def seat368(self, rows: Sequence[Row], i: int, c: Optional[Claim]) -> Optional[Claim]:
        b = _nbare(rows[i])
        if b not in ("ما", "وما", "فما") or (c and c.k != "harf"):
            return None
        n = self._row(rows, i + 1)
        if not n:
            return None
        nb, nf = _nbare(n), _F(n)
        if re.match("^بمعن[يا]", nb):
            return Claim("mabni", "maMana368")
        if re.match("^[وف]", b) and nf.startswith("لِ") and len(nb) >= 4:
            for j in range(i - 1, max(0, i - 4) - 1, -1):
                nx = self._row(rows, j + 1)
                if re.match("^[وف]?من$", _nbare(rows[j])) and re.search("ْ$|ِ$", _F(rows[j])) and nx and _F(nx).startswith("لِ"):
                    return Claim("mabni", "maNamed368")
        if self.elative_q(rows, i):
            return Claim("mabni", "maElative368")
        return None

    def seat370(self, rows: Sequence[Row], i: int, c: Optional[Claim]) -> Optional[Claim]:
        b = _nbare(rows[i])
        if not re.match("^[وف]?ما$", b) or (c and c.k != "harf"):
            return None
        n, p, p2 = self._row(rows, i + 1), self._row(rows, i - 1), self._row(rows, i - 2)
        if not n:
            return None
        nb, nf = _nbare(n), _PUNCT_N.sub("", _N(n.w))
        pb = _nbare(p) if p else ""
        p_stop = not p or bool(_STOP_SEAT.search(_punct(p)))
        if re.match("^[وف]?(هو|هي)$", pb) and not p_stop and _is_v(n) and not self.NAQ.search(nb):
            return Claim("mabni", "maDef370")
        if re.match("^[وف]?مع$", pb) and not p_stop and not re.match("^ال[\u0621-\u064a]+(ية|يه|ي)$", nb):
            return Claim("mabni", "maMaa370")
        if (re.match("^أَ[\u0621-\u064a]ْ[\u0621-\u064a]َ[\u0621-\u064a]َ(?:هُ|هَا|هُمْ|هُمَا|هُنَّ|كَ|كُمْ|نَا)$", nf.replace("\u0651", ""))
                and (not self._row(rows, i + 2) or _STOP_SEAT.search(_punct(n)))):
            return Claim("mabni", "maTaajjub370")
        if (b == "ما" and p and p2 and not p_stop and _is_v(n) and not _STOP_SEAT.search(_punct(p2))
                and (p.afterJarr or re.match("^(ل|ب)", str((p.seg or [""])[0] if p.seg else "")) or self.PP.match(pb))
                and (_is_v(p2) or re.match("^ال?م[\u0621-\u064a]{3,}", re.sub("^[وف](?=..)", "", _nbare(p2), count=1)))
                and not self.SPEECH.search(_nbare(p2))):
            return Claim("mabni", "maDoer370")
        return None

    def seat(self, rows: Sequence[Row], i: int, c: Optional[Claim]) -> Optional[Claim]:
        return self.seat368(rows, i, c) or self.seat370(rows, i, c)


class DecadeNasb:
    """V370: a decade number written «ـِينَ» right after a verb, where the claim stayed silent, is naṣb (Qaṭr: «فَاجْلِدُوهُمْ ثَمَانِينَ جَلْدَةً»)."""

    DECADES = re.compile("^(عشرين|ثلاثين|اربعين|أربعين|خمسين|ستين|سبعين|ثمانين|تسعين)$")

    def decide(self, rows: Sequence[Row], i: int) -> Optional[Claim]:
        r = rows[i] if 0 <= i < len(rows) else None
        p = rows[i - 1] if 1 <= i <= len(rows) else None
        if (r and p and r.kind_.startswith("noun") and p.kind_.startswith("verb")
                and re.search("ِينَ$", re.sub("[«»،.:!؟]", "", _N(r.w))) and self.DECADES.match(_b370(r.w))):
            return Claim("nasb", why="decade")
        return None


class MaNegation:
    """v371-E: the «مَا» + past verb that answers «لَوْ» / «لَئِنْ» / an oath is the negating letter (Mughnī, «لَوْ»), and a «وَمَا» joined to it
    is the same letter. It re-reads only a «مَا» the claim built («mabni»)."""

    KANA = re.compile("^(كان|يكون|كانت|ليس|صار|اصبح|أصبح|ظل|بات|امسى|أمسى)$")
    PAST_SUFFIX = re.compile("(ْتُ|ْتَ|ْتِ|ْتُمْ|ْتُنَّ|ْنَا|ُوا|َتْ|َتَا)(?:هُ|هَا|هُمْ|هُمَا|هُنَّ|كَ|كِ|كُمْ|نِي|نَا)?$")

    @staticmethod
    def stop(r: Optional[Row]) -> bool:
        return r is not None and bool(re.search("[.؟!؛:]", _punct(r)))

    def past(self, x: Optional[Row]) -> bool:
        if not _is_v(x):
            return False
        w = _PUNCT_N.sub("", _N(x.w))
        if not re.match("^(?:[وف]َ)?[أيتن][َُ]", w):
            return True
        return bool(self.PAST_SUFFIX.search(w))

    def decide(self, rows: Sequence[Row], i: int, c: Optional[Claim], again) -> Optional[Claim]:
        r = rows[i] if 0 <= i < len(rows) else None
        if not r or not c or c.k != "mabni":
            return c
        b = _b370(r.w)
        if not re.match("^[وف]?ما$", b):
            return c
        n = rows[i + 1] if i + 1 < len(rows) else None
        if not self.past(n):
            return c
        p = rows[i - 1] if i >= 1 else None
        lau = lain = -1
        for k in range(i - 1, max(0, i - 12) - 1, -1):
            x = rows[k]
            if self.stop(x):
                break
            xb = _b370(x.w)
            if re.match("^[وف]?لو$", xb):
                lau = k
                break
            if re.match("^[وف]?لئن$", xb):
                lain = k
                break
        h = lau if lau >= 0 else lain
        between = list(rows[h + 1:i]) if h >= 0 else []
        kana_open = (h >= 0 and any(_is_v(x) and self.KANA.match(re.sub("^[وف]", "", _b370(x.w), count=1)) for x in between)
                     and not any(x.kind_.startswith("noun") and re.search("[ٌُ]$", _PUNCT_N.sub("", _N(x.w))) for x in between))
        if (b == "ما" and h >= 0 and not kana_open and p and not _is_v(p) and any(_is_v(x) for x in between)
                and not any(re.match("^[وف]?ما$", _b370(x.w)) for x in between)):
            return Claim("harf", "maLau371" if lau >= 0 else "maLain371")
        r0 = rows[0] if rows else None
        r0w = _N(r0.w if r0 else "")
        oath = bool(r0) and bool((re.match("^وَ(?:ال|اللّ|ٱل)[\u0621-\u064a]", r0w) and re.search("ِ$", _PUNCT_N.sub("", r0w)))
                                 or re.match("^[تب]َ?اللّ?َ?هِ", r0w))
        if (b == "ما" and oath and 1 <= i <= 5 and not any(re.match("^[وف]?ما$", _b370(x.w)) for x in rows[1:i])
                and (i == 1 or re.match("^(اذا|إذا)$", _b370(rows[1].w)))):
            return Claim("harf", "maQasam371")
        if b.startswith("و"):
            for k in range(i - 1, max(0, i - 5) - 1, -1):
                if self.stop(rows[k]):
                    break
                if _b370(rows[k].w) == "ما" and self.past(rows[k + 1]):
                    c2 = again(k)
                    if c2 and c2.k == "harf" and (c2.by or "").endswith("371"):
                        return Claim("harf", "maJoined371")
                    break
        return c


class CaseEngine:
    """The page's ``CaseEngine.claim``, stage by stage (see the module doc), then the three passes the page lays over it:
    the «مَا» seat (pk «ma» only), the decade's naṣb (only where the claim is silent), the «مَا» of negation (only over «mabni»)."""

    STAGES = (Preamble(), ClosedClass(), BuiltNouns(), Construct(), Neighbours(), MoodReader(), NounEnding())
    SEAT, DECADE, NEG = MaSeat(), DecadeNasb(), MaNegation()

    def __init__(self, laws: Laws) -> None:
        self.laws = laws

    def base(self, rows: Sequence[Row], i: int, oracle: Mapping[str, Any]) -> Optional[Claim]:
        r = rows[i] if 0 <= i < len(rows) else None
        if r is None or not r.kind:
            return None
        c = Ctx(rows, i, oracle or {}, self.laws)
        for stage in self.STAGES:
            d = stage.decide(c)
            if d is not NEXT:
                return d
        return None

    def claim(self, rows: Sequence[Row], i: int, oracle: Optional[Mapping[str, Any]] = None,
              oracles: Optional[Sequence[Mapping[str, Any]]] = None) -> Optional[Claim]:
        """``oracle`` is the token's own (see the module doc); ``oracles`` the sentence's list, read when the «وَمَا» pass claims an earlier «مَا»."""
        if oracle is None:
            oracle = (oracles[i] if oracles and 0 <= i < len(oracles) else None) or {}
        c = self.base(rows, i, oracle)
        r = rows[i] if 0 <= i < len(rows) else None
        if r is not None and r.pk == "ma":
            c = self.SEAT.seat(rows, i, c) or c
        if not c:
            c = self.DECADE.decide(rows, i)
        c = self.NEG.decide(rows, i, c, lambda k: self.claim(rows, k, None, oracles))
        # (v376-RUL) «إِوَزِّي»: the kasra before the speaker's yāʾ stands in every case, so by itself it says nothing; a word with «ال» has no such yāʾ
        if c and c.k == "jarr" and c.by != "office" and r is not None and r.enc == "ي" and not r.afterJarr and not r.fusedJarr:
            w = re.sub("[^ء-ي\u064b-\u0652]", "", nfc(str(r.w or "")))
            if w.endswith("\u0650\u0651ي") and not re.match("^[وف]?[بك]?ل?ال|^[وف]?لل", re.sub("[^ء-ي]", "", w)):
                return None
        return c

    def stage_of(self, rows: Sequence[Row], i: int, oracle: Mapping[str, Any],
                 oracles: Optional[Sequence[Mapping[str, Any]]] = None) -> str:
        """Which stage decided (the family a token belongs to, for the agreement report); a pass that changed it names itself."""
        r = rows[i] if 0 <= i < len(rows) else None
        if r is None or not r.kind:
            return "none"
        c = Ctx(rows, i, oracle or {}, self.laws)
        name = "none"
        for stage in self.STAGES:
            if stage.decide(c) is not NEXT:
                name = type(stage).__name__
                break
        b, f = self.base(rows, i, oracle), self.claim(rows, i, oracle, oracles)
        if b != f:
            name = {"maLau371": "MaNegation", "maLain371": "MaNegation", "maQasam371": "MaNegation", "maJoined371": "MaNegation"}.get(
                (f.by if f else None) or "", "DecadeNasb" if (f and f.why == "decade") else "MaSeat")
        return name


__all__ = ["CaseEngine", "Claim", "DecadeNasb", "Laws", "MaNegation", "MaSeat", "NEXT", "Row", "bare", "strip_ar"]
