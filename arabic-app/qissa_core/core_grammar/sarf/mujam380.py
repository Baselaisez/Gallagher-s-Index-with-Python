"""What the classical lexica SAY of a word: the store content/rules/mujam380.json read as objects (v380-LEX).

Twelve lexica were read (al-Miṣbāḥ, Mukhtār al-Ṣiḥāḥ, al-Mughrib, Dīwān al-Adab, Iṣlāḥ al-manṭiq, al-Faṣīḥ and its commentary, the books of
the masculine and feminine, of the maqṣūr and mamdūd); every fact here keeps the author, the volume and the page it was read on.  The class
answers from those facts and from nothing else:

* it never derives and never guesses — a verb no author gives a bāb for has an empty answer, not a likely one;
* three grades (:data:`HOW`): «stated» the author says it in words, «vowels» his printed vowels show it, «inferred» the extraction concluded it
  (a preposition printed right after the verb, a heading).  An answer holds the first two; ``inferred=True`` admits the third;
* two authors saying the same = ``Fact.confirmed``.  al-Faṣīḥ and its commentary are ONE voice; an inferred witness confirms nothing;
* authors who exclude one another are both kept, and the answer says ``khilaf`` (:func:`disagree`).  Two plurals or two maṣdars are no khilāf.

    m = Mujam.load(path)
    m.bab("ن ز ع", "نَزَعَ")   → Answer: Fact(kind="bab", value="2", …) with its witnesses

A word may be asked with or without its vowels; written vowels must agree with the lexicon's, missing ones do not choose between homographs —
all of them are answered, each fact under its own lemma.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, FrozenSet, Iterable, Iterator, List, Mapping, Optional, Tuple

from .bab import nfc, root_key

HOW: Mapping[str, str] = {"": "stated", "v": "vowels", "i": "inferred"}
#: the kinds in which two values exclude one another; in every other kind (plural, maṣdar …) a second value is only a second form
EXCLUSIVE: FrozenSet[str] = frozenset({"bab", "trans", "gender", "maqsur_mamdud", "diptote"})

#: which book the page names first: the two that name the model verb («مِنْ بَابِ …») before those that only list the verb under its bāb
PAGE_ORDER = "MRGSFHDTBNWQ"

_MARKS = "\u064b-\u0652\u0670"
_UNIT = re.compile(f"([ء-ي])([{_MARKS}]*)")
_REF = re.compile(r"([A-Z])(?:(\d+):)?(\d+)(?:-(\d+))?([vi]?)(~?)$")
_TATWIL = "\u0640"
_TANWIN = str.maketrans("\u064b\u064c\u064d", "\u064e\u064f\u0650")   # «قَفًا» and «قَفَا» are one word
_ARTICLE = re.compile(f"^ا[{_MARKS}]*ل[{_MARKS}]*(?=[ء-ي][{_MARKS}]*[ء-ي])")


def units(word: str) -> Tuple[Tuple[str, str], ...]:
    """The word as (letter, its marks). Not part of the word: the marks of an alif (a connecting alif's vowel, a tanwīn's seat), the dagger alif, and the sukūn of a
    long vowel's letter («مُوْسَى» = «مُوسَى»)."""
    out: List[Tuple[str, str]] = []
    for c, m in _UNIT.findall(nfc(word).replace(_TATWIL, "")):
        m = "" if c == "ا" else m.replace("\u0670", "").translate(_TANWIN)
        if m == "\u0652" and out and out[-1][1][:1] == {"و": "\u064f", "ي": "\u0650"}.get(c):
            m = ""
        out.append((c, m))
    return tuple(out)


def root_of(root: str) -> str:
    """The shelf's root key (bab.root_key), «هـ» read as «ه»."""
    return root_key(root).replace(_TATWIL, "")


def without_article(word: str) -> str:
    """The word without «ال», and without the shadda a sun letter takes from it."""
    w = nfc(word)
    m = _ARTICLE.match(w)
    return w if not m else re.sub("^(.[\u064b-\u0650]?)\u0651", r"\1", w[m.end():])


def bare(word: str) -> str:
    """The letters alone."""
    return "".join(c for c, _ in units(word))


def compatible(a: str, b: str) -> bool:
    """The same letters, and no letter whose marks — where both write them — differ. The last letter's vowel (the iʿrāb) is not compared."""
    x, y = units(a), units(b)
    if not x or len(x) != len(y):
        return False
    last = len(x) - 1
    for i, ((c, m), (d, n)) in enumerate(zip(x, y)):
        if c != d:
            return False
        if i == last:
            continue
        if m and n and set(m) != set(n):
            return False
    return True


@dataclass(frozen=True)
class Source:
    """One of the twelve books. ``voice`` groups a text with its commentary: together they are one witness."""

    code: str
    title: str
    author: str
    death: int
    shamela: int
    voice: str


@dataclass(frozen=True)
class Witness:
    """Where one author says one thing. ``unvowelled``: his print does not vowel the word (or the plural, the maṣdar it names) fully; it was joined
    to the only one it fits."""

    source: Source
    vol: Optional[int]
    page: int
    page_to: Optional[int]
    how: str
    unvowelled: bool = False
    note: str = ""
    quote: str = ""

    @classmethod
    def read(cls, text: str, sources: Mapping[str, Source]) -> "Witness":
        ref, note, quote = (text.split("¦") + ["", ""])[:3]
        m = _REF.match(ref)
        if not m:
            raise ValueError(f"not a witness: {text!r}")
        code, vol, page, to, how, un = m.groups()
        return cls(sources[code], int(vol) if vol else None, int(page), int(to) if to else None, HOW[how], bool(un), note, quote)

    @property
    def cite(self) -> str:
        return f"{self.source.author}، {self.source.title} {f'{self.vol}:' if self.vol else ''}{self.page}"


@dataclass(frozen=True)
class Fact:
    """One thing said of one word, with everyone who says it."""

    root: str
    lemma: str
    kind: str
    value: str
    witnesses: Tuple[Witness, ...]

    @property
    def voices(self) -> FrozenSet[str]:
        """The independent voices that state it or print its vowels; the inferred ones are not counted."""
        return frozenset(w.source.voice for w in self.witnesses if w.how != "inferred")

    @property
    def attested(self) -> bool:
        return bool(self.voices)

    @property
    def confirmed(self) -> bool:
        return len(self.voices) > 1


def claims(kind: str, value: str) -> FrozenSet[str]:
    """What a value of an exclusive kind asserts, so that two authors can be compared.

    A gender is asserted whole — «feminine» denies the «both» of another author, and «mostly feminine» (f~m) or «either, the feminine better»
    (both>f) is a «both»; the other kinds assert each use they name: «lāzim and mutaʿaddī» holds both of them.
    """
    if kind == "gender":
        return frozenset({value if value in ("m", "f") else "both"})
    if kind == "trans":
        said = {bare(w) for w in value.split()}   # «يتعدى بالحرف» is said of a verb that is lāzim by itself
        return frozenset(x for x, ws in (("lazim", {"لازم", "بالحرف"}), ("mutaaddi", {"متعد", "ومتعد"})) if said & ws)
    return frozenset(value.split("~"))


def disagree(facts: Iterable[Fact]) -> bool:
    """A khilāf: of the facts of ONE word and ONE exclusive kind, two voices share no claim. (A voice that gives two bābs, beside one
    that gives one of them, adds; it does not contradict.)"""
    said: Dict[str, set] = {}
    for f in facts:
        if f.kind in EXCLUSIVE:
            for v in f.voices:
                said.setdefault(v, set()).update(claims(f.kind, f.value))
    sets = list(said.values())
    return any(not (a & b) for i, a in enumerate(sets) for b in sets[i + 1:])


@dataclass(frozen=True)
class Entry:
    """A word of the lexica with its facts. ``root``: of a noun it can be several, «|» between them (the authors put صَلَاة under ص ل و and
    under ص ل ي), or none; ``root_stated``: it is the article the word stands under, not a look-up of ours."""

    pos: str
    root: str
    lemma: str
    root_stated: bool
    facts: Tuple[Fact, ...]

    def of(self, kind: str, inferred: bool = False) -> Tuple[Fact, ...]:
        return tuple(f for f in self.facts if f.kind == kind and (inferred or f.attested))

    def khilaf(self, kind: str) -> bool:
        return disagree(self.of(kind))


@dataclass(frozen=True)
class Answer:
    """The facts that answer a question (none = no author read here says it) and whether the authors exclude one another on it."""

    facts: Tuple[Fact, ...] = ()
    khilaf: bool = False

    def __iter__(self) -> Iterator[Fact]:
        return iter(self.facts)

    def __len__(self) -> int:
        return len(self.facts)

    @property
    def values(self) -> Tuple[str, ...]:
        return tuple(dict.fromkeys(f.value for f in self.facts))


@dataclass(frozen=True)
class Lahn:
    """«Say this, do not say that»: ``type`` is form, sense (a right word in a wrong sense), construction or limit."""

    say: str
    wrong: Tuple[str, ...]
    type: str
    who: str
    witness: Witness


@dataclass(frozen=True)
class Pair:
    """Form I (or II) beside Form IV of one root, as printed: «same» in meaning or «different»."""

    root: str
    first: str
    fourth: str
    relation: str
    witness: Witness


class Mujam:
    """The store, asked by root or by word."""

    def __init__(self, data: Mapping[str, Any]) -> None:
        self.sources: Dict[str, Source] = {
            c: Source(c, b["title"], b["author"], b["death"], b["shamela"], b["voice"]) for c, b in data["books"].items()}
        store = data["store"]
        self.entries: List[Entry] = [self._entry(pos, root, lemma, raw) for pos in ("verb", "noun")
                                     for root, words in store[pos].items() for lemma, raw in words.items()]
        self._verbs: Dict[str, List[Entry]] = {}
        self._words: Dict[Tuple[str, str], List[Entry]] = {}
        for e in self.entries:
            if e.pos == "verb":
                self._verbs.setdefault(root_of(e.root), []).append(e)
            self._words.setdefault((e.pos, bare(e.lemma)), []).append(e)
        self._lahn = [Lahn(r["say"], tuple(r["not"]), r["type"], r["who"], self._witness(r["w"])) for r in store["lahn"]]
        self._pairs = [Pair(r["root"], r["first"], r["fourth"], r["rel"], self._witness(r["w"])) for r in store["pairs"]]

    @classmethod
    def load(cls, path: Path) -> "Mujam":
        return cls(json.loads(Path(path).read_text(encoding="utf-8")))

    def _witness(self, text: str) -> Witness:
        return Witness.read(text, self.sources)

    def _entry(self, pos: str, root: str, lemma: str, raw: Mapping[str, Any]) -> Entry:
        facts = tuple(Fact(root, lemma, kind, value, tuple(map(self._witness, ws)))
                      for kind, values in raw.items() if kind != "looked_up" for value, ws in values.items())
        return Entry(pos, root, lemma, bool(root) and not raw.get("looked_up"), facts)

    # ---- the questions

    def verbs(self, root: str, past: Optional[str] = None) -> Tuple[Entry, ...]:
        """The verbs of a root; with ``past``, those it can be a writing of."""
        return tuple(e for e in self._verbs.get(root_of(root), ()) if past is None or compatible(past, e.lemma))

    def words(self, pos: str, word: str) -> Tuple[Entry, ...]:
        return tuple(e for e in self._words.get((pos, bare(word)), ()) if compatible(word, e.lemma))

    @staticmethod
    def _answer(entries: Iterable[Entry], *kinds: str, inferred: bool = False) -> Answer:
        es = tuple(entries)
        return Answer(tuple(f for e in es for k in kinds for f in e.of(k, inferred)), any(e.khilaf(k) for e in es for k in kinds))

    def bab(self, root: str, past: Optional[str] = None) -> Answer:
        """The bābs («1» نصر … «6» حسب) the authors give the Form I verbs of the root."""
        return self._answer(self.verbs(root, past), "bab")

    def masdars(self, root: str, past: Optional[str] = None) -> Answer:
        return self._answer(self.verbs(root, past), "masdar")

    def governs(self, verb: str, inferred: bool = False) -> Answer:
        """What the verb reaches its object by: ``trans`` (lāzim, mutaʿaddī), ``prep``, ``taadiya`` (made transitive by the hamza …)."""
        return self._answer(self.words("verb", verb), "trans", "prep", "taadiya", inferred=inferred)

    def gender(self, noun: str) -> Answer:
        """m, f, both, or both with a preference (``f~m`` mostly feminine, ``both>f`` the feminine better)."""
        return self._answer(self.words("noun", noun), "gender")

    def plurals(self, noun: str) -> Answer:
        return self._answer(self.words("noun", noun), "plural")

    def lahn(self, form: str) -> Tuple[Lahn, ...]:
        """The places where an author forbids this form. A writing that also fits the form he prescribes (its vowels are missing) names no
        error, and nothing is answered."""
        def same(a: str, b: str) -> bool:
            x, y = a.split(), b.split()
            if len(x) == len(y) == 1:   # in a phrase the article may be the very point («مِنْ رَأْسٍ»، not «مِنَ الرَّأْسِ»)
                return compatible(without_article(a), without_article(b))
            return len(x) == len(y) and all(map(compatible, x, y))
        return tuple(r for r in self._lahn if any(same(form, w) for w in r.wrong) and not same(form, r.say))

    def pairs(self, root: str) -> Tuple[Pair, ...]:
        return tuple(p for p in self._pairs if root_of(p.root) == root_of(root))

    def bab_table(self) -> Dict[str, str]:
        """(v490) What the page looks up before its model guesses: a three-letter root → its bābs, the best attested first, each with one place for
        every voice that states it (or prints its vowels). «عوج» → «4M2:435,R220,D3:414;1R221,D3:390»; read back by ``BabRow.read``."""
        found: Dict[str, Dict[str, List[Witness]]] = {}
        for e in self.entries:
            root = root_of(e.root)
            if e.pos != "verb" or len(root) != 3:
                continue
            for f in e.of("bab"):
                found.setdefault(root, {}).setdefault(f.value, []).extend(w for w in f.witnesses if w.how != "inferred")
        out: Dict[str, str] = {}
        for root in sorted(found):
            rows = []
            for value, ws in found[root].items():
                places: Dict[str, str] = {}
                for w in sorted(ws, key=lambda w: (w.how != "stated", PAGE_ORDER.find(w.source.code), w.vol or 0, w.page)):
                    places.setdefault(w.source.voice, f"{w.source.code}{f'{w.vol}:' if w.vol else ''}{w.page}")
                if places:
                    rows.append((-len(places), int(value), value + ",".join(sorted(places.values(), key=lambda x: PAGE_ORDER.find(x[0])))))
            if rows:
                out[root] = ";".join(r[2] for r in sorted(rows))
        return out


@dataclass(frozen=True)
class BabRow:
    """One bāb of the page's table with its places."""

    bab: int
    places: Tuple[Tuple[str, Optional[int], int], ...]

    @property
    def agreed(self) -> bool:
        return len(self.places) > 1

    @classmethod
    def read(cls, text: str) -> Tuple["BabRow", ...]:
        def place(x: str) -> Tuple[str, Optional[int], int]:
            vol, _, page = x[1:].rpartition(":")
            return x[0], int(vol) if vol else None, int(page)
        return tuple(cls(int(part[0]), tuple(place(x) for x in part[1:].split(","))) for part in text.split(";") if part)


__all__ = ["Answer", "BabRow", "Entry", "Fact", "Lahn", "Mujam", "Pair", "Source", "Witness", "bare", "compatible", "claims", "disagree", "root_of", "units", "without_article"]
