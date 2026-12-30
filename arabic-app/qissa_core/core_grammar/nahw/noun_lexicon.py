"""The shelf's noun lexicon — ``RootFinder.nounIndex`` and ``RootFinder.nounFromCorpus`` of prototype/reader.html (v373-TWIN).

The page keeps no noun dictionary of its own: it READS the glossaries of the stories (``STORIES``, as tools/build_prototype.py builds
them) into one index keyed by a word's bare letters, and every naḥw and ṣarf engine asks that index what a written word is. The gates
(v372-OOP) and the case twin (v371-P) asked it through a recorded oracle (``nn``); this class answers the same question itself.

**The index** (``RootFinder.nounGen341``), story by story, entry by entry in the glossary's own order:
* a verb's entry is left out (verbs answer from their paradigm); an entry with no gloss is left out;
* a NOUN's lemma may carry its definite twin in brackets («خَالٍ (الْخَالِي)»): the head is keyed, and the bracketed word only when it
  is the same word wearing ال; a bracketed key is WEAK — a plain lemma later in the walk takes it over; a closed-class entry is keyed whole;
* an entry's recited plurals are weak keys too (أُسُود the lions does not take أَسْوَد's key) and say ``viaPlural``;
* a key already held keeps its word; the newcomer becomes an ALTERNATE (``alts``) when its lemma differs — a refused homograph stays
  reachable (قَسَم beside قِسْم, جَارٍ beside جَار) — or the TWIN (``twin337``) when the lemma is the same and one of the two is a name;
* of the common nouns that share a key, the lemma and the sense most stories recite holds it (v378-FIX, ``order378``);
* last, the grammarians' words no glossary owns (``Istilah372.feed``, v372-QWD) fill keys the shelf left empty.

**The look-up** (``nounFromCorpus``): the written word, then without the article, without one joiner or jarr letter (no jarr letter
lands on a particle), without «لل»; every try again without an attached pronoun (the alif maqṣūra and the opened tāʾ given back);
a final hamza seat folded; the dual's stem (ـَانِ / ـَيْنِ, never where a kasra before the yāʾ writes the sound plural the corpus knows),
the annexed dual in ـتَا of a noun in ة, the plural in ـِينَ of a lemma on ـُونَ — most specific first. Where the page WRITES vowels they
choose among the homographs a key holds (the inner vowels; the kasratān of a manqūṣ; the shadda on the last radical), and after the
look-up the written vowels may still give the word to another entry (wave 193: a joiner and another word, the feminine of another lemma,
the word with its tāʾ, a homograph of the glossaries, a plural that lent a lemma its letters), take a NAME from a word whose inner
vowels contradict it (v362), choose between a name and a common noun of one spelling in ة by the written ending (v337), and refuse a
whole word whose last letter wears a shadda the lemma lacks (wave 174, وَجَلَّ — the joiner's reading then owed its own look-up).

``NounLexicon.from_stories(stories, istilah)`` builds it; ``lookup(word)`` answers a :class:`NounHit` (``as_page()`` = the page's object
as the record writes it) or None. The look-up is a pure function of the index and the word, as the page's memo assumes.

Held to the page by «v373-TWIN — the noun lexicon's twin agrees» (tools/noun_page373.js → tools/noun_agree373.py): every written word of
the shelf, its bare letters, and the word turned (a joiner, a jarr letter, a pronoun, the ending dropped).
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field, replace
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Set

from .text import JS_WS, js_str, letters, nfc, strip_ar, trim

_PUNCT = re.compile("[«»،:.!؟" + JS_WS + "]")
_HEAD_SPLIT = re.compile("[()" + JS_WS + "]")
_LEMMA_PARTS = re.compile("[()" + JS_WS + "،]+")
_PLURAL_SPLIT = re.compile("[/،,]")
_VERBAL = re.compile("masdar|ism fa'il|ism maf'ul|ism-i fâil|ism-i mef'ûl", re.I)
_LETTER = re.compile("[ء-ي]")
_LAST_VOWEL = re.compile("[\u064E-\u0650\u0652]\\Z")
_PLACE493 = re.compile(r"(?:—|;|:) here\b")   # a gloss of one place («Yūsuf — here in «Abū Yūsuf», the judge») never stands before the word's own (v493)
_VERBAL378 = re.compile("masdar|ism fa'il|ism maf'ul", re.I)
_ENC = ("هما", "كما", "هم", "هن", "كم", "كن", "نا", "ها", "ه", "ك", "ي")
_SHADDA = "\u0651"


@dataclass(eq=False)
class Entry:
    """One record of the index — the page's ``rec`` object. Mutable as the page's is (``alts`` and ``twin`` are set while the index is
    walked); compared by identity, as the page compares objects."""

    lemma: Any
    gloss: Any
    root: Any
    pos: Any
    verbal: bool
    via: str
    via_plural: bool = False
    plural: Optional[str] = None
    via_dual: bool = False
    wazn: Optional[str] = None
    alts: Optional[List["Entry"]] = None
    twin: Optional["Entry"] = None
    common: Optional["Entry"] = None   # v380-RUL (d): the common noun that has the unmarked word


@dataclass(frozen=True)
class NounHit:
    """The answer of ``nounFromCorpus``: the entry's own fields, and the lemmas of its alternates and twin."""

    lemma: Any
    gloss: Any
    root: Any
    pos: Any
    verbal: bool
    via: str
    via_plural: bool
    plural: Optional[str]
    via_dual: bool
    wazn: Optional[str]
    alts: tuple = ()
    twin: Optional[str] = None

    @classmethod
    def of(cls, e: Entry) -> "NounHit":
        return cls(e.lemma, e.gloss, e.root, e.pos, e.verbal, e.via, e.via_plural, e.plural, e.via_dual, e.wazn,
                   tuple(js_str(a.lemma) for a in (e.alts or [])), js_str(e.twin.lemma) if e.twin is not None else None)

    def as_page(self) -> Dict[str, Any]:
        """The page's object as tools/noun_page373.js records it (an unset field left out)."""
        o: Dict[str, Any] = {}
        for k, v in (("lemma", self.lemma), ("gloss", self.gloss), ("root", self.root), ("pos", self.pos)):
            if v is not None:
                o[k] = v
        o["verbal"] = self.verbal
        o["via"] = self.via
        if self.via_plural:
            o["viaPlural"] = True
        if self.plural is not None:
            o["plural"] = self.plural
        if self.via_dual:
            o["viaDual"] = True
        if self.wazn is not None:
            o["wazn"] = self.wazn
        if self.alts:
            o["alts"] = list(self.alts)
        if self.twin is not None:
            o["twin"] = self.twin
        return o


def _head(lemma: Any) -> str:
    """``String(lemma || "").split(/[()\\s]/)[0]``."""
    return _HEAD_SPLIT.split(js_str(lemma))[0]


def _clean(w: str) -> str:
    """``w.replace(/[«»،:.!؟\\s]/g, "")``."""
    return _PUNCT.sub("", w)


def _at(xs: Sequence[List[str]], i: int) -> List[str]:
    """``(xs[i] || ["", ""])`` — JavaScript reads a negative index as nothing."""
    return xs[i] if 0 <= i < len(xs) else ["", ""]


def _units(x: str, marks: str) -> List[List[str]]:
    """A word as [letter, its marks] pairs: the letters ء-ي, a mark of ``marks`` appended to the letter before it."""
    out: List[List[str]] = []
    mk = re.compile("[" + marks + "]")
    for ch in nfc(x):
        if _LETTER.match(ch):
            out.append([ch, ""])
        elif out and mk.match(ch):
            out[-1][1] += ch
    return out


def _gloss_text(g: Any) -> str:
    en = g.get("en") if isinstance(g, Mapping) else None
    tr = g.get("tr") if isinstance(g, Mapping) else None
    return js_str(en) + " " + js_str(tr)


def _js_truthy(x: Any) -> bool:
    """JavaScript's truthiness: an empty object or array is true."""
    return not (x is None or x is False or x == "" or (isinstance(x, (int, float)) and not isinstance(x, bool) and (x == 0 or x != x)))


class _Use:
    """How many stories recite a lemma, and each of its senses (with the sense's first record)."""

    def __init__(self) -> None:
        self.n: float = 0
        self.last: Any = None
        self.lex: Dict[str, List[Any]] = {}


class NounLexicon:
    """``RootFinder``'s noun index and its look-up."""

    def __init__(self) -> None:
        self.index: Dict[str, Entry] = {}
        self._weak: Set[str] = set()
        self._homo: Dict[str, List[Entry]] = {}
        self._memo: Dict[str, Optional[Entry]] = {}
        self._held: Dict[str, List[int]] = {}
        self._use: Dict[str, Dict[str, "_Use"]] = {}
        self._gloss: Dict[str, Dict[str, List[Any]]] = {}
        self._recs: List[Any] = []
        self._known: Dict[str, List[Any]] = {}

    # ---- the index ------------------------------------------------------------------------------------------------------------
    def put(self, k: Any, v: Entry, is_weak: bool = False) -> None:
        """The page's ``put``: a key held keeps its word; the newcomer is its alternate or its twin."""
        b = letters(js_str(k))
        if not b:
            return
        m, weak = self.index, self._weak
        if not is_weak:
            self._held.setdefault(b + "|" + nfc(js_str(v.lemma)), [0, 0])[0 if v.pos == "propn" else 1] += 1
        if b not in m or (b in weak and not is_weak):
            old = m.get(b)
            if old is not None and old is not v:
                v.alts = list(old.alts or []) + [old]
            m[b] = v
            if is_weak:
                weak.add(b)
            else:
                weak.discard(b)
        elif b not in weak:
            old = m.get(b)
            if old is not None and old is not v and nfc(js_str(old.lemma)) == nfc(js_str(v.lemma)) and (old.pos == "propn") != (v.pos == "propn") \
                    and old.twin is None:
                old.twin = v
            if old is not None and old is not v and nfc(js_str(old.lemma)) != nfc(js_str(v.lemma)) and not any(a is v for a in (old.alts or [])):
                old.alts = list(old.alts or []) + [v]

    def majority373(self) -> None:
        """The page's v373-INT pass: a participle or a maṣdar the glossaries hold more often than the NAME of the same spelling keeps the
        key, whatever package was walked first; the name is its twin."""
        for b, v in list(self.index.items()):
            t = v.twin
            if t is None or v.pos != "propn" or not t.verbal:
                continue
            names, commons = self._held.get(b + "|" + nfc(js_str(v.lemma)), [0, 0])
            if commons > names:
                t.twin, t.alts = v, v.alts
                v.twin = v.alts = None
                self.index[b] = t

    def common380(self) -> None:
        """The page's v380-RUL (d): a name of at most five glossaries that is a common noun with «ال» (الْفَتْح the man, فَتْح; vowel for vowel, not الصِّدِّيق) gives the UNMARKED
        word to that noun, when eight times as many glossaries hold it (الْمَلِك 4, مَلِك 32)."""
        for b, v in self.index.items():
            if v.pos != "propn" or not b.startswith("ال"):
                continue
            c = self.index.get(b[2:])
            if c is None or c.via_plural or not re.match("noun|adj", js_str(c.pos or "")):
                continue
            names = self._held.get(b + "|" + nfc(js_str(v.lemma)), [0, 0])[0]
            if names <= 5 and self._held.get(b[2:] + "|" + nfc(js_str(c.lemma)), [0, 0])[1] >= 8 * max(1, names) \
                    and re.sub("^[اٱ]ل\u0652?", "", nfc(js_str(v.lemma))) == nfc(js_str(c.lemma)):
                v.common = c

    def _held378(self, word: Any, lex: str, rec: Entry, story: Any) -> None:
        """One story recites the lemma, in this sense. (v495-ULA) A story that came after ``shelf_age.NOUNS`` has next to no vote, as in the verbs' counts: it adds its words and takes none."""
        from ..sarf.shelf_age import NOUNS, vote      # here, not above: the sarf package reads this module
        b = letters(js_str(word))
        if not b:
            return
        share = vote(story, NOUNS)
        u = self._use.setdefault(b, {}).setdefault(nfc(js_str(rec.lemma)), _Use())
        if u.last is not story:
            u.n, u.last = u.n + share, story
        u.lex.setdefault(lex, [0, rec, lex])[0] += share

    def gloss378(self) -> None:
        """One lexeme, several glosses: the one most stories write (``RootFinder.gloss378``); on equal counts the first."""
        for k, rec in self._recs:
            all_ = list(self._gloss[k].values())
            v = bool(_VERBAL378.search(js_str(all_[0][1].get("en") or "")))   # a gloss that calls the word a maṣdar where the oldest does not is no mere wording
            rec.gloss = max((q for q in all_ if bool(_VERBAL378.search(js_str(q[1].get("en") or ""))) == v), key=lambda q: (not _PLACE493.search(js_str(q[1].get("en") or "")), q[0]))[1]

    def order378(self) -> int:
        """The page's v378-FIX pass (``RootFinder.orderNouns378``): of the common nouns that share a key, the lemma — and of its senses, the
        one — that most stories recite holds it; on equal counts the sense with the plain name, then the older holder. Returns how many keys changed hands."""
        from ..sarf.shelf_age import told
        moved = 0
        for b, by_lemma in self._use.items():
            v = self.index.get(b)
            if v is None or b in self._weak or v.pos == "propn":
                continue
            l0 = nfc(js_str(v.lemma))
            if l0 not in by_lemma:
                continue
            lem = l0
            for k, u in by_lemma.items():
                if told(u.n) > told(by_lemma[lem].n) and _LAST_VOWEL.sub("", k) != _LAST_VOWEL.sub("", l0):   # حِينَ / حِين is one word
                    lem = k
            senses = list(by_lemma[lem].lex.values())
            best = senses[0]
            for q in senses[1:]:   # on equal counts the plain name (hafir) stands before the one made from it (hafir-digger)
                if told(q[0]) > told(best[0]) or (told(q[0]) == told(best[0]) and best[2].startswith(q[2] + "-")):
                    best = q
            if lem == l0 and best is senses[0]:
                continue
            t = best[1]
            if lem == l0:
                t.verbal = t.verbal or v.verbal   # كَفّ «refraining (masdar)» and كَفّ «the palm» are one written word: a governor's word it stays
                t.alts, t.twin = v.alts, v.twin
            else:
                t.alts = [v] + [a for a in (v.alts or []) if a is not t and nfc(js_str(a.lemma)) != lem]
            v.alts = None
            self.index[b] = t
            moved += 1
        return moved

    def add_story(self, story: Mapping[str, Any]) -> None:
        """One story's glossary into the index (and into the homographs' table), in its own order."""
        gl = story.get("glossary") or {}
        for lex in gl:
            e = gl[lex]
            if isinstance(e, Mapping) and e.get("lahn"):   # (v491-STA) a word made up for a joke is no word of the language
                continue
            self._homograph(e)
            if not _js_truthy(e) or not _js_truthy(e.get("gloss")):
                continue
            if e.get("pos") and "verb" in js_str(e.get("pos")):
                continue
            g = e.get("gloss") if isinstance(e.get("gloss"), Mapping) else {}
            same = (e.get("lemma"), e.get("root"), e.get("pos"), str(e.get("plural")), g.get("en"), g.get("tr"))
            again = next((q for q in self._known.get(lex, ()) if q[0] == same), None)
            if again is not None:   # (v378-FIX, RootFinder.same378) an entry an earlier story already brought raises the counts and no more
                self._again378(again, lex, e, story)
                continue
            weak_keys: List[List[Any]] = []
            rec = Entry(e.get("lemma"), e.get("gloss"), e.get("root"), e.get("pos"), bool(_VERBAL.search(_gloss_text(e.get("gloss")))), "corpus")
            gk = lex + "|" + nfc(js_str(e.get("lemma")))
            self._gloss.setdefault(gk, {}).setdefault(js_str((e.get("gloss") or {}).get("en")), [0, e.get("gloss")])[0] += 1
            self._recs.append((gk, rec))
            pos = e.get("pos")
            nounish = not pos or re.match("^(noun|adj|propn)", js_str(pos)) is not None
            parts = [p for p in _LEMMA_PARTS.split(js_str(e.get("lemma")))] if nounish else []
            parts = [p for p in parts if p]
            if not nounish:
                self.put(e.get("lemma"), rec)
            else:
                self.put(parts[0] if parts else e.get("lemma"), rec, len(parts) > 1)
                if len(parts) > 1:
                    weak_keys.append([parts[0], rec, False])
                if len(parts) <= 1 and pos != "propn":
                    self._held378(parts[0] if parts else e.get("lemma"), lex, rec, story)
                hb = letters(parts[0] if parts else "")
                for v in parts[1:]:
                    vb = letters(v)
                    if vb.startswith("ال") and len(hb) >= 2 and vb[2:].startswith(hb[:2]):
                        self.put(v, rec, True)
                        weak_keys.append([v, rec, False])
            if e.get("plural"):
                for pl in _PLURAL_SPLIT.split(js_str(e.get("plural"))):
                    p = trim(pl)
                    rp = replace(rec, via_plural=True, plural=p)
                    self._recs.append((gk, rp))
                    self.put(p, rp, True)
                    weak_keys.append([p, rp, False])
            for z in weak_keys:
                z[2] = letters(js_str(z[0])) not in self._weak
            self._known.setdefault(lex, []).append((same, rec, None if nounish and len(parts) > 1 else (parts[0] if nounish and parts else e.get("lemma")), nounish, weak_keys))

    def _again378(self, q: Any, lex: str, e: Mapping[str, Any], story: Any) -> None:
        """The counts a repeated entry raises; its weak keys are laid once more only when a plain word has meanwhile taken the key."""
        _, rec, head, nounish, weak_keys = q
        if head is not None and letters(js_str(head)):
            self._held.setdefault(letters(js_str(head)) + "|" + nfc(js_str(rec.lemma)), [0, 0])[0 if rec.pos == "propn" else 1] += 1
            if nounish and rec.pos != "propn":
                self._held378(head, lex, rec, story)
        self._gloss[lex + "|" + nfc(js_str(e.get("lemma")))][js_str((e.get("gloss") or {}).get("en"))][0] += 1
        for z in weak_keys:
            if not z[2] and letters(js_str(z[0])) not in self._weak:
                z[2] = True
                self.put(z[0], z[1], True)

    def _homograph(self, e: Any) -> None:
        """``RootFinder.homographs194``: every non-verb entry by its head word's letters, the hamza seats folded."""
        if not _js_truthy(e) or not _js_truthy(e.get("gloss")) or not _js_truthy(e.get("lemma")) or (_js_truthy(e.get("pos")) and "verb" in js_str(e.get("pos"))):
            return
        kb = re.sub("[أإآ]", "ا", letters(_head(e.get("lemma"))))
        if not kb:
            return
        arr = self._homo.setdefault(kb, [])
        lem = e.get("lemma")
        if not any(js_str(x.lemma) == js_str(lem) for x in arr):
            arr.append(Entry(lem, e.get("gloss"), e.get("root"), e.get("pos"), bool(_VERBAL.search(_gloss_text(e.get("gloss")))), "corpus"))

    def feed_istilah(self, istilah: Any) -> int:
        """``Istilah372.feed``: the grammarians' heads (neither noIndex nor held), their masculine and recited-plural keys, where the
        shelf left the key empty."""
        n = 0
        for h in istilah.heads:
            if h.no_index or h.hold:
                continue
            rec = Entry(h.lemma, dict(h.gloss), h.root, h.pos, h.verbal, "istilah372", wazn=h.wazn)
            for k, form, written in h.forms:
                if form not in ("masc", "pl") or k in self.index:
                    continue
                self.put(written, replace(rec, via_plural=True, plural=written) if form == "pl" else rec, form == "pl")
                n += 1
        return n

    @classmethod
    def from_stories(cls, stories: Iterable[Mapping[str, Any]], istilah: Any = None) -> "NounLexicon":
        from ..sarf.shelf_age import by_arrival      # here, not above: the sarf package reads this module
        lx = cls()
        for st in by_arrival(list(stories)):
            lx.add_story(st)
        lx.majority373()
        lx.order378()
        lx.common380()
        lx.gloss378()
        if istilah is not None:
            lx.feed_istilah(istilah)
        return lx

    def homographs(self, b: str) -> List[Entry]:
        return self._homo.get(re.sub("[أإآ]", "ا", b), [])

    # ---- the look-up ----------------------------------------------------------------------------------------------------------
    def lookup(self, word: Any) -> Optional[NounHit]:
        e = self.noun_from_corpus(word)
        return NounHit.of(e) if e is not None else None

    def noun_from_corpus(self, word: Any) -> Optional[Entry]:
        """``RootFinder.nounFromCorpus`` — the entry itself (a dual's answer is a fresh copy, as the page hands it out)."""
        key = js_str(word)
        if key in self._memo:
            r = self._memo[key]
            return replace(r) if (r is not None and r.via_dual) else r
        r = self._plain0(key)
        if r is not None and r.common is not None and not re.search("[\u064b-\u0652\u0670]", key):
            r = r.common   # v380-RUL (d)
        if r is not None and r.alts and not r.via_plural and re.match("[وفبك]?ال", strip_ar(key)) and nfc(js_str(r.lemma)) == "مِثْل":
            r = next((a for a in r.alts if nfc(js_str(a.lemma)) == "مَثَل"), r)   # (v378-FIX) مِثْل takes no article: «الْمَثَلُ» is the proverb
        if r is not None and not r.via_plural and not r.via_dual:
            r193 = self._vowel_alt193(key, r)
            if r193 is not None:
                r = r193
        if r is not None and not r.via_plural and not r.via_dual:
            r = self._name_clash362(key, r)
        if r is not None and r.twin is not None and not r.via_plural and not r.via_dual:
            r = self._twin337(key, r)
        if r is not None and not r.via_plural and not r.via_dual:
            r = self._shadda174(key, r)
        r = self._manqus489(key, r)
        self._memo[key] = r
        return r

    @staticmethod
    def _manqus489(word: str, r: Optional[Entry]) -> Optional[Entry]:
        """``RootFinder.manqus489`` (v489): «لَاهِيًا», «لَاهِي» are of the manqūṣ لَاهٍ, not of «لَاهٌ», which shares its key."""
        if r is None or r.via_plural or r.via_dual or not r.alts or not re.search("[ء-ي]\u0650ي\u064b?ا?\u064b?$", nfc(word)):
            return r

        def bare(x: Entry) -> str:
            return re.sub("[^ء-ي]", "", strip_ar(nfc(_head(x.lemma))))
        if nfc(_head(r.lemma)).endswith("\u064d"):
            return r
        return next((x for x in r.alts if nfc(_head(x.lemma)).endswith("\u064d") and bare(x) == bare(r)), r)

    @staticmethod
    def _name_clash362(word: str, r: Entry) -> Optional[Entry]:
        """(v362) a NAME whose inner vowels the written word contradicts is another word (مَالُكَ is not مَالِك)."""
        def seg(x: str) -> List[List[str]]:
            o: List[List[str]] = []
            for ch in re.sub("[^ء-يً-ْٰ]", "", nfc(js_str(x))):
                if _LETTER.match(ch):
                    o.append([ch, ""])
                elif o:
                    o[-1][1] += ch
            return o

        def sv(m: str) -> str:
            g = re.search("[َُِ]", m)
            return g.group(0) if g else ""

        def clash(lemma: Any) -> bool:
            A, B = seg(word), seg(_head(lemma))
            if len(A) != len(B) or len(A) < 3:
                return False
            if any(A[i][0] != B[i][0] for i in range(len(A))):
                return False
            return any(sv(A[i][1]) and sv(B[i][1]) and sv(A[i][1]) != sv(B[i][1]) for i in range(len(A) - 1))

        if r.pos == "propn" and clash(r.lemma):
            if r.twin is not None and r.twin.pos != "propn" and not clash(r.twin.lemma):
                return r.twin
            if re.search("(?:كَ|كِ|هُ|هِ|هَا|نَا)$", nfc(word)):
                return None
        return r

    @staticmethod
    def _twin337(word: str, r: Entry) -> Entry:
        """(v337) one spelling in ة, a name and a common noun: the name's bare fatḥa, the common noun's tanwīn."""
        nm, cm = (r, r.twin) if r.pos == "propn" else (r.twin, r)
        assert nm is not None and cm is not None
        wN = _clean(nfc(word))
        bw, bl = letters(wN), letters(_head(nm.lemma))
        if bw == bl and bl.endswith("ة"):
            if re.search("ةَ$", wN):
                return nm
            if re.search("ة[ًٌٍ]$", wN):
                return cm
        return r

    def _shadda174(self, word: str, r: Entry) -> Optional[Entry]:
        """(wave 174) عَزَّ وَجَلَّ: a shadda on the last letter is ṣarf; the lexicon's وَجَل, written without one, is another word."""
        wN = _clean(nfc(word))
        lN = nfc(_head(r.lemma))

        def tl(x: str) -> str:
            g = re.search("[ء-ي]([ً-ْٰ]*)$", x)
            return g.group(1) if g else ""

        if _SHADDA in tl(wN) and re.search("[ً-ْٰ]", lN) and _SHADDA not in tl(lN) and letters(wN) == letters(lN):
            out: Optional[Entry] = None
            rest = re.sub("^[وف]َ", "", wN, count=1) if re.match("^[وف]َ(?=[ء-ي])", wN) else ""
            if rest and len(letters(rest)) >= 2:
                r2 = self._plain0(rest)
                l2 = nfc(_head(r2.lemma)) if r2 is not None else ""
                if r2 is not None and not r2.via_plural and not r2.via_dual and (not re.search("[ً-ْٰ]", l2) or _SHADDA in tl(l2)):
                    out = r2
            return out
        return r

    @staticmethod
    def _agree193(word: str, lemma: Any) -> Optional[bool]:
        """(wave 193) do the inner vowels written agree with a lemma's? True / False / None (nothing to compare)."""
        def U(x: str) -> List[List[str]]:
            o: List[List[str]] = []
            for ch in nfc(js_str(x)).replace("\u0670", ""):
                if _LETTER.match(ch):
                    o.append([re.sub("[أإآ]", "ا", ch, count=1), ""])
                elif o and re.match("[\u064e-\u0652]", ch):
                    o[-1][1] += ch
            return o

        W, L = U(word), U(_head(lemma))
        if len(L) > 2 and L[0][0] == "ا" and L[1][0] == "ل" and not (len(W) > 1 and W[0][0] == "ا" and W[1][0] == "ل"):
            L = L[2:]
        if len(L) < 2 or len(L) > len(W):
            return None
        off, o = -1, 0
        while o + len(L) <= len(W) and o <= 4:
            if all(W[o + q][0] == L[q][0] for q in range(len(L))):
                off = o
                break
            o += 1
        if off < 0:
            return None
        seen = False
        for q in range(len(L) - 1):
            a0, b0 = W[off + q][1], L[q][1]
            a, b = a0.replace(_SHADDA, ""), b0.replace(_SHADDA, "")
            if a and b:
                seen = True
                if a != b:
                    return False
                if q > 0 and (_SHADDA in a0) != (_SHADDA in b0):
                    return False
        return True if seen else None

    def _vowel_alt193(self, word: str, r: Entry) -> Optional[Entry]:
        """(wave 193) the answer's inner vowels contradict the page: another word here whose vowels agree."""
        w = _clean(nfc(word))
        if not re.search("[\u064e-\u0652]", w) or self._agree193(w, r.lemma) is not False:
            return None

        def other(n: Optional[Entry]) -> bool:
            return n is not None and not n.via_plural and js_str(n.lemma) != js_str(r.lemma)

        m = re.match("^(?:وَ|فَ|بِ|لِ|كَ)", w)
        if m:
            rest = w[len(m.group(0)):]
            if len(re.sub("[^ء-ي]", "", rest)) >= 3 and not re.match("^[ء-ي][\u064b-\u0650\u0652]*\u0651", rest):
                n = self.noun_from_corpus(rest)
                if other(n) and self._agree193(rest, n.lemma) is True:
                    return n
        if re.search("ة[\u064b-\u0652]*$", w):
            masc = re.sub("\u064e?ة[\u064b-\u0652]*$", "", w, count=1)
            n = self.noun_from_corpus(masc)
            if other(n) and not n.via_dual and not re.search("verb|part|pron|propn|prep|conj", js_str(n.pos)) \
                    and self._agree193(masc + "\u064eة", n.lemma) is True:
                return n
        b = letters(w)
        n2 = self.index.get(b + "ة")
        if other(n2) and re.search("part|conj", js_str(r.pos)) and re.search("ة\u064e$", nfc(_head(n2.lemma))) \
                and self._agree193(w + "ة", n2.lemma) is True:
            return n2
        for c in self.homographs(letters(w)):
            if other(c) and self._agree193(w, c.lemma) is True:
                return c
        for a in (r.alts or []):
            if a is not None and a.via_plural and a.plural and self._agree193(w, a.plural) is True:
                return a
        return None

    def _plain0(self, word: str) -> Optional[Entry]:
        """``_nounFromCorpus0``: the plain look-up, then the noun behind a joiner, a jarr letter and the article (v333 · A58)."""
        r = self._plain00(word)
        if r is not None:
            return r
        wd = nfc(word)
        dbl = re.match("^[وف]َ?(?=(?:بِ|كَ)[اٱ]ل(?:ْ[ء-ي]|[ء-ي][ً-ِ]*ّ)|لِل(?:ْ[ء-ي]|[ء-ي]?[ً-ِ]*ّ))", wd)
        return self._plain00(wd[len(dbl.group(0)):]) if dbl else r

    def _plain00(self, word: str) -> Optional[Entry]:
        m = self.index
        cleaned = _clean(word)
        raw = letters(cleaned)
        wnfc = nfc(word)
        tries: List[str] = [raw, re.sub("^ال", "", raw, count=1)]
        if "\u0670" in word:
            rawD = re.sub("[^ء-ي]", "", strip_ar(_clean(word.replace("\u0670", "ا"))))
            if rawD and rawD != raw:
                tries[0:0] = [rawD, re.sub("^ال", "", rawD, count=1)]
        if "\u064b" in wnfc and raw.endswith("ا"):
            tries.append(raw[:-1])
        elif re.search("َا$", wnfc) and raw.endswith("ا") and len(raw) >= 4 and not raw.startswith("ال") and raw not in m \
                and raw[:-1] in m and raw[:-2] not in m:
            tries.append(raw[:-1])
        via_bkl: Set[str] = set()
        if raw[:1] and raw[0] in "وفبلك":
            tries += [raw[1:], re.sub("^ال", "", raw[1:], count=1)]
            if raw[0] in "بلك":
                via_bkl.add(raw[1:])
                via_bkl.add(re.sub("^ال", "", raw[1:], count=1))
            if raw.startswith("لل"):
                tries += [raw[2:], "ال" + raw[2:]]
        for t in list(tries):
            for e in _ENC:
                if len(t) - len(e) >= 3 and t.endswith(e):
                    s = t[:-len(e)]
                    tries.append(s)
                    if s.endswith("ا") and len(t) - len(e) >= 4:
                        tries.append(s[:-1] + "ى")
                    if s.endswith("ت") and len(t) - len(e) >= 4:
                        tries.append(s[:-1] + "ة")
                    break
        for t in list(tries):
            if re.search("[ؤئ]$", t) and len(t) >= 3:
                tries.append(t[:-1] + "ء")
        via_dual: Set[str] = set()
        if re.search("(ان|ين)$", raw) and len(raw) >= 5 and not (re.search("ِينَ?$", _clean(wnfc)) and (raw in m or re.sub("^ال", "", raw, count=1) in m)):
            st0 = re.sub("^ال", "", raw, count=1)[:-2]
            for x in (st0, re.sub("ت$", "ة", st0, count=1), re.sub("ي$", "ى", st0, count=1)):
                if len(x) >= 3 and x not in tries:
                    tries.append(x)
                    via_dual.add(x)
        via190: Set[str] = set()
        if raw.endswith("تا") and len(raw) >= 5:
            st190 = re.sub("^ال", "", raw, count=1)[:-2] + "ة"
            if len(st190) >= 3 and st190 not in tries and st190 in m and raw not in m and re.sub("^ال", "", raw, count=1) not in m:
                tries.append(st190)
                via_dual.add(st190)
                via190.add(st190)
        fallback54: Optional[Entry] = None
        via_yin177: Set[str] = set()
        for t0 in list(tries):
            if t0.endswith("ين") and len(t0) >= 5 and t0 not in m:
                t1 = t0[:-2] + "ون"
                if t1 not in tries and t1 in m:
                    tries.append(t1)
                    via_yin177.add(t1)

        def dual(e: Entry, t: str) -> Entry:
            return replace(e, via_dual=True) if t in via_dual else e

        vowelled = re.search("[َُِ]", wnfc) is not None
        for t in tries:
            if len(t) < 2 or t not in m:
                continue
            hit = m[t]
            if t in via_yin177 and not (hit.via_plural or re.search("ُو[ً-ٰ]*ن[ً-ٰ]*$", nfc(_head(hit.lemma)))):
                continue
            if t in via_dual and re.search("verb|part|prep|conj|pron", js_str(hit.pos)):
                continue
            if t in via190 and vowelled:
                wu190, lu190 = _units(cleaned, "َُِّْ"), _units(_head(hit.lemma), "َُِّْ")
                o190 = 2 if raw.startswith("ال") else 0
                bad = False
                for q in range(len(t) - 1):
                    a1 = _at(wu190, o190 + q)[1].replace(_SHADDA, "")
                    b1 = _at(lu190, q)[1].replace(_SHADDA, "")
                    if a1 and b1 and a1 != b1:
                        bad = True
                        break
                if bad:
                    continue
            if t in via_bkl and re.match("^(part|prep|conj)", js_str(hit.pos)):
                continue
            if hit.alts is not None and "\u064d" in wnfc and "\u064d" not in _head(hit.lemma):
                a = next((x for x in hit.alts if "\u064d" in _head(x.lemma)), None)
                if a is not None:
                    return a
            if vowelled:
                wu = _units(cleaned, "َُِّْ")
                off = raw.find(t)

                def agrees(e: Entry) -> Optional[bool]:
                    lu = _units(_head(e.lemma), "َُِّْ")
                    if off < 0 or len(lu) != len(t):
                        return None
                    seen = False
                    for q in range(len(t) - 1):
                        a = _at(wu, off + q)[1].replace(_SHADDA, "")
                        b2 = _at(lu, q)[1].replace(_SHADDA, "")
                        if a and b2:
                            seen = True
                            if a != b2:
                                return False
                    return True if seen else None

                cands = [hit] + [x for x in (hit.alts or []) if not x.via_plural]
                h0 = agrees(hit)
                u2w = _units(cleaned, "ً-ٰ")
                last = _at(u2w, off + len(t) - 1)

                def shL(e: Entry) -> bool:
                    return _SHADDA in _at(_units(_head(e.lemma), "ً-ٰ"), len(t) - 1)[1]

                shW = _SHADDA in last[1]
                if off >= 0 and last[1] and h0 is not False and shL(hit) != shW:
                    alt = next((e for e in cands if e is not hit and shL(e) == shW and agrees(e) is not False
                                and ("\u064d" in last[1] or "\u064d" not in _head(e.lemma))), None)
                    if alt is not None:
                        return dual(alt, t)
                    if fallback54 is None:
                        fallback54 = dual(hit, t)
                    continue
                if h0 is not True:
                    alt = next((e for e in cands if agrees(e) is True), None)
                    if alt is not None:
                        return dual(alt, t)
            return dual(hit, t)
        return fallback54
