"""Transitivity mined from the text — ``LazimEngine`` of prototype/reader.html (v372-OOP).

The page does not keep a list of transitive verbs: it READS the shelf. For every verb token of every story, the authored iʿrāb lines of the
words after it (up to six, inside the verb's clause — a stop or a colon closes it, wave 154) say whether the text seated a direct object
(مَفْعُولٌ بِهِ، … ثَانٍ), a noun doer (فَاعِل, not نَائِب or the active participle), two objects (مَفْعُولَيْنِ), or the doer with the object after
it (دَخَلَ مُوسَى الْمَدِينَةَ — wave 165) — and the pronoun the verb wears, where the line calls it an object (wave 167). The object of a DELETED
verb (أَهْلَ الْبَيْتِ «… لِفِعْلٍ مَحْذُوفٍ») is not the verb's (v333); the praise parenthesis after the Name (اللهُ تَعَالَى) is a clause of its own.

``TransitivityLedger.from_stories(stories)`` builds that ledger (``LazimEngine.ledger``) from the stories as tools/build_prototype.py builds
them for the page (``STORIES``); the verdicts are the page's:

* ``of(lemma, exclude)`` — the counts (uses, objects, doers, two objects, doer-and-object), the sentence ``exclude`` held out;
* ``transitive`` — an object at least once and at least twice as often as a noun doer (or, v378-FIX, two objects or more with the ones seated
  behind a noun doer, twice as often as a doer alone); ``takes_object`` — at least as often;
  ``seats_object`` — where the doer is already given (wave 165); ``ditransitive`` — two objects at least twice;
* ``lazim_why(lemma, exclude, root)`` — lāzim by the PATTERN PRIOR first (v326 · Shudhūr R202, the Maqṣūd: فَعُلَ, اِنْفَعَلَ, اِفْعَلَّ,
  اِفْعَالَّ, the root checked against the pattern's three letters), else by the ledger (three uses or more, never an object, a doer row
  that does not wear its own object pronoun — v333); ``lazim`` its truth.

**What it consults** (through ``root_of``): ``RootFinder.fromCorpus(lemma).root``, only where the analyzer gave no three-letter root.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from typing import Any, Callable, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

from ..sarf.shelf_age import NOUNS, vote
from .oracle import OracleMiss
from .text import JS_WS, fold_alef, letters

_OBJ = re.compile("مَفْعُولٌ? (بِهِ|ثَانٍ|أَوَّلُ|أَوَّلٌ|ثَانٍ)|مَفْعُولُ (الْأَوَّلُ|الثَّانِي)")
_DOER = re.compile("فَاعِل")
_NOT_DOER = re.compile("نَائِب|اسْمُ (الْ)?فَاعِل|▨")
_PART = re.compile("اسْم[ُِ][" + JS_WS + "]*(الْ)?(فَاعِل|مَفْعُول)[^" + JS_WS + "]*")
_PRAISE = re.compile("^[وف]?(تعالى|سبحانه|تبارك|تقدس|جل|عز|وجل)$")
_ENC_SUFFIX = re.compile("(ني|نا|ه|ها|هم|هن|هما|ك|كم|كما|كن)$")
_ENC_OBJ = re.compile("ضَمِير[^،.؛]*مَفْعُول|مَفْعُول[^،.؛]*ضَمِير")
_TWO = re.compile("مَفْعُولَيْنِ|مَفْعُولَيْهِ")
_DELETED = re.compile("[لب]فعل محذوف")
_SPLIT = re.compile("[()" + JS_WS + "]")
# the page's labels of the four lāzim patterns (LazimEngine.patternOf), as it writes them
PATTERNS = {
    "karuma": {"wazn": "فَعُلَ", "bab": "karuma", "ar": "فَعُلَ (بَابُ كَرُمَ)", "en": "faʿula (bāb karuma)", "tr": "feʿule (kerume babı)"},
    "VII": {"wazn": "اِنْفَعَلَ", "bab": "VII", "ar": "اِنْفَعَلَ", "en": "infaʿala", "tr": "infiʿâl"},
    "IX": {"wazn": "اِفْعَلَّ", "bab": "IX", "ar": "اِفْعَلَّ", "en": "ifʿalla", "tr": "ifʿilâl"},
    "XI": {"wazn": "اِفْعَالَّ", "bab": "XI", "ar": "اِفْعَالَّ", "en": "ifʿālla", "tr": "ifʿîlâl"},
}
_C, _SH = "([ء-ي])", "(?:َّ|َّ)"
_P_KARUMA = re.compile("^" + _C + "َ" + _C + "ُ" + _C + "َ$")
_P_VII = re.compile("^[اٱإ]ِ?نْ" + _C + "َ" + _C + "َ" + _C + "َ$")
_P_VII_HOLLOW = re.compile("^[اٱإ]ِ?نْ" + _C + "َا" + _C + "َ$")
_P_VII_DOUBLED = re.compile("^[اٱإ]ِ?نْ" + _C + "َ" + _C + _SH + "$")
_P_IX = re.compile("^[اٱإ]ِ?" + _C + "ْ" + _C + "َ" + _C + _SH + "$")
_P_XI = re.compile("^[اٱإ]ِ?" + _C + "ْ" + _C + "َا" + _C + _SH + "$")


_DOUBLED = re.compile("[ء-ي][\u064b-\u0650]?\u0651[\u064b-\u0650]?$")
_MARK = re.compile("[\u064b-\u0652]")
_FAULA = re.compile("[ء-ي]\u064E[ء-ي]\u064F[ء-ي]\u064E\\Z")


def _nfc(s: Any) -> str:
    return unicodedata.normalize("NFC", s) if isinstance(s, str) else ""


@dataclass(frozen=True)
class Use:
    """One verb token of the shelf: its sentence and what the text seated after it."""

    s: str
    obj: int
    doer: int
    dit: int
    both: int
    late: bool = False   # (v495-ULA) told by a story that came after ``shelf_age.NOUNS``


@dataclass(frozen=True)
class Counts:
    n: int = 0
    obj: int = 0
    doer: int = 0
    dit: int = 0
    both: int = 0

    def as_page(self) -> Mapping[str, int]:
        return {"n": self.n, "obj": self.obj, "doer": self.doer, "dit": self.dit, "both": self.both}


def doubled(word: str) -> bool:
    """``LazimEngine.doubled378``: the last letter wears a shadda («سَارَّ»), before or after its own vowel."""
    return _DOUBLED.search(_nfc(word)) is not None


def key(lemma: Any) -> str:
    """``LazimEngine.key``: the lemma's first word, its letters, the hamza seats folded; the shadda on the LAST letter stays (v378), so that
    «سَارَّ» (he told him a secret, with an object) and «سَارَ» (he went, with none) keep a row each."""
    w = _SPLIT.split(str(lemma or ""))[0]
    k = fold_alef(letters(w))
    return k + "\u0651" if k and doubled(w) else k


class TransitivityLedger:
    def __init__(self, ledger: Mapping[str, Sequence[Use]], root_of: Optional[Callable[[str], Optional[str]]] = None) -> None:
        self.ledger = ledger
        self.root_of = root_of

    # -- the ledger, mined ------------------------------------------------------------------------------------------------------
    @classmethod
    def from_stories(cls, stories: Iterable[Mapping[str, Any]], root_of: Optional[Callable[[str], Optional[str]]] = None) -> "TransitivityLedger":
        L: Dict[str, List[Use]] = {}
        for st in stories:
            try:
                cls._mine_story(st, L)
            except Exception:   # the page's per-story catch
                pass
        return cls(L, root_of)

    @staticmethod
    def _mine_story(st: Mapping[str, Any], L: Dict[str, List[Use]]) -> None:
        G = st.get("glossary") or {}
        late = vote(st, NOUNS) < 1

        def closes(u: Mapping[str, Any]) -> bool:   # (wave 154) punctuation closes the verb's clause
            return re.search("[:.؛!؟]", str(u.get("punctAfter") or "")) is not None

        def ar_of(u: Mapping[str, Any]) -> str:
            return _PART.sub("▨", _nfc(str((u.get("irab") or {}).get("ar") or "")))

        for ch in st.get("chapters") or []:
            for sen in ch.get("sentences") or []:
                tk = sen.get("tokens") or []
                sen_key = " ".join(t["s"]["full"] for t in tk)
                for i, t in enumerate(tk):
                    if t.get("pos") != "verb":
                        continue
                    if _PRAISE.search(key(t["s"]["full"]).replace("\u0651", "")):   # (wave 154) the praise parenthesis after the Name is a clause of its own
                        continue
                    g = G.get(t.get("lex")) if t.get("lex") is not None else None
                    k = key((g and g.get("lemma")) or t["s"]["full"])
                    if not k:
                        continue
                    ar0 = _nfc(str((t.get("irab") or {}).get("ar") or ""))
                    enc_obj = (bool(_ENC_SUFFIX.search(str(t["s"].get("bare") or ""))) and bool(_ENC_OBJ.search(ar0))) or bool(_TWO.search(ar0))
                    obj = doer = both = 0
                    dit = 1 if enc_obj and _TWO.search(ar0) else 0
                    seen = False
                    j = i + 1
                    while j < len(tk) and j <= i + 6 and not closes(t):
                        u = tk[j]
                        if u.get("pos") == "verb":
                            break
                        ar = ar_of(u)
                        if _OBJ.search(ar) and not _DELETED.search(re.sub("[ً-ٰ]", "", ar)):   # (v333) the object of a DELETED verb is not this verb's
                            if not seen:
                                obj, seen = 1, True
                                if enc_obj:
                                    dit = 1
                            else:
                                dit = 1
                        elif not seen and j <= i + 4 and _DOER.search(ar) and not _NOT_DOER.search(ar):
                            doer = 1
                            if enc_obj:
                                both = 1   # (wave 167) يَجْلِبُهُ الْعَامِلُ: the pronoun it wears is its object, seated before the noun doer
                            q = j + 1   # (wave 165) the object seated after the noun doer (دَخَلَ مُوسَى الْمَدِينَةَ)
                            while q < len(tk) and q <= j + 3 and not closes(tk[q - 1]):
                                w = tk[q]
                                if w.get("pos") == "verb":
                                    break
                                if _OBJ.search(ar_of(w)):
                                    both = 1
                                    break
                                q += 1
                            break
                        if closes(u):
                            break
                        j += 1
                    L.setdefault(k, []).append(Use(sen_key, obj, doer, dit, both, late))

    # -- the verdicts -----------------------------------------------------------------------------------------------------------
    def of(self, lemma: Any, exclude: Optional[str] = None) -> Counts:
        n = obj = doer = dit = both = 0
        k = key(lemma)
        rows = list(self.ledger.get(k) or ())
        if not _MARK.search(str(lemma or "")):   # (v378, LazimEngine.rows378) typed with no mark at all it may be either verb: both rows
            rows += list(self.ledger.get(k + "\u0651") or ())
        for x in rows:
            if exclude and x.s == exclude:
                continue
            n, obj, doer, dit, both = n + 1, obj + x.obj, doer + x.doer, dit + x.dit, both + (x.both or 0)
        return Counts(n, obj, doer, dit, both)

    WIDE381 = 3

    @staticmethod
    def faula(lemma: Any) -> bool:
        """(v378-FIX, ``LazimEngine.faula``) the measure فَعُلَ is never transitive (Ibn ʿAqīl 3:126, p. 804)."""
        return bool(_FAULA.match(unicodedata.normalize("NFC", str(lemma or ""))))

    def transitive(self, lemma: Any, exclude: Optional[str] = None) -> bool:
        if self.faula(lemma):
            return False
        o = self.of(lemma, exclude)
        if o.obj >= 1 and o.obj >= 2 * o.doer:
            return True
        w = o.obj + o.both   # (v378-FIX, LazimEngine.both378) the object behind the noun doer witnesses for the verb, not against it
        return w >= 2 and w >= self.WIDE381 * (o.doer - o.both)   # (v488, LazimEngine.wide381) three to one: «قَدِمَ الْكُوفَةَ» must not give «قَدِمَ صَدِيقُكَ» an object

    def takes_object(self, lemma: Any, exclude: Optional[str] = None) -> bool:
        if self.faula(lemma):
            return False
        o = self.of(lemma, exclude)
        return o.obj >= 1 and o.obj >= o.doer

    def seats_object(self, lemma: Any, exclude: Optional[str] = None) -> bool:
        if self.faula(lemma):
            return False
        o = self.of(lemma, exclude)
        return o.obj + o.both >= 1 and o.obj + o.both >= o.doer - o.both

    def ditransitive(self, lemma: Any, exclude: Optional[str] = None) -> bool:
        return self.of(lemma, exclude).dit >= 2

    def settled_two(self, lemma: Any) -> bool:
        """(v495-ULA, ``LazimEngine.settledTwo495``) the same, asked of the stories up to v494 only: «بِعْنِي هَذَا الثَّوْبَ», told twice, made a bare «بيعها» «it was sold to her»."""
        k = key(lemma)
        rows = list(self.ledger.get(k) or ())
        if not _MARK.search(str(lemma or "")):
            rows += list(self.ledger.get(k + "\u0651") or ())
        return sum(x.dit for x in rows if not x.late) >= 2

    def pattern_of(self, lemma: Any, root: Any) -> Optional[Mapping[str, str]]:
        """``LazimEngine.patternOf`` (v326 · Shudhūr R202): the four patterns that are lāzim by their wazn, the root framed by the pattern."""
        try:
            f = re.sub("[«»،.:!؟؛]", "", _nfc(_SPLIT.split(str(lemma or ""))[0]))
            if not f:
                return None
            rt = [x for x in str(root or "").split() if x]
            box = {"rt": rt}

            def need() -> bool:
                if len(box["rt"]) == 3:
                    return True
                try:
                    r = self.root_of(f) if self.root_of else None
                    box["rt"] = str(r).split() if r else []
                except OracleMiss:
                    raise
                except Exception:   # the page's catch around RootFinder.fromCorpus
                    box["rt"] = []
                return len(box["rt"]) == 3

            def eq(a: str, b: str) -> bool:
                h = lambda z: re.sub("[أإآؤئء]", "ء", str(z or ""))   # noqa: E731
                return h(a) == h(b)

            if _P_KARUMA.search(f):
                return PATTERNS["karuma"]
            m = _P_VII.search(f)
            if m and need() and eq(box["rt"][0], m[1]) and eq(box["rt"][1], m[2]) and eq(box["rt"][2], m[3]):
                return PATTERNS["VII"]
            m = _P_VII_HOLLOW.search(f)
            if m and need() and eq(box["rt"][0], m[1]) and re.search("^[وي]$", box["rt"][1]) and eq(box["rt"][2], m[2]):
                return PATTERNS["VII"]
            m = _P_VII_DOUBLED.search(f)
            if m and need() and eq(box["rt"][0], m[1]) and eq(box["rt"][1], m[2]) and eq(box["rt"][2], m[2]):
                return PATTERNS["VII"]
            m = _P_IX.search(f)
            if m and need() and eq(box["rt"][0], m[1]) and eq(box["rt"][1], m[2]) and eq(box["rt"][2], m[3]):
                return PATTERNS["IX"]
            m = _P_XI.search(f)
            if m and need() and eq(box["rt"][0], m[1]) and eq(box["rt"][1], m[2]) and eq(box["rt"][2], m[3]):
                return PATTERNS["XI"]
            return None
        except OracleMiss:
            raise
        except Exception:   # the page's catch around the whole reading
            return None

    # (hoca, hat-040; LazimEngine.OBJ494) «رَبِحَ التَّاجِرُ مَالًا»: the silence of our stories is no witness that this verb is lāzim. Only verbs the hoca has judged.
    OBJ494 = frozenset({"ربح"})

    @classmethod
    def takes494(cls, lemma: Any) -> bool:
        return key(lemma) in cls.OBJ494

    def lazim_why(self, lemma: Any, exclude: Optional[str] = None, root: Any = None) -> Optional[Mapping[str, Any]]:
        p = self.pattern_of(lemma, root)
        if p:
            return {"by": "pattern", **p}
        if self.takes494(lemma):
            return None
        o = self.of(lemma, exclude)
        # (v333) a doer row whose verb WEARS its object pronoun (زَارَهُ عَضُدُ الدَّوْلَةِ) is no witness that the verb is lāzim
        return {"by": "ledger", "n": o.n, "doer": o.doer} if (o.n >= 3 and o.obj == 0 and o.doer - (o.both or 0) >= 1) else None

    def lazim(self, lemma: Any, exclude: Optional[str] = None, root: Any = None) -> bool:
        return bool(self.lazim_why(lemma, exclude, root))
