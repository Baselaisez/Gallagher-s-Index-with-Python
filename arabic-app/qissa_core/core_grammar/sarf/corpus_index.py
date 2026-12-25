"""The shelf's verb index — ``RootFinder.corpusIndex`` and ``RootFinder.fromCorpus`` of prototype/reader.html (v380-OOP).

Every engine of the page asks one question before it decides anything about a word: *is this a verb of the shelf, which one, and which
cell of it?* ``VerbIndex.from_stories(stories, nouns)`` reads the paradigms of the story packages (as tools/build_prototype.py builds them)
into one index keyed by bare letters; ``lookup(word)`` answers a :class:`VerbHit` — lemma, root, form, bāb, gloss, and the
:class:`~.paradigm.Cell` with its tense, person and voice — or ``None``. It is the verb's half of what
:class:`~qissa_core.core_grammar.nahw.noun_lexicon.NounLexicon` is for the noun, and it asks that lexicon where a noun may own the word.

**A word that is no verb** is turned away at the door (:data:`NEVER_A_VERB`): it wears a tanwīn, it is the jārr «فِي» with its pronoun, it is the
dual demonstrative typed bare.

**The walk** (:class:`_Walk`) goes over the verbs that own the word's letters in six :data:`PASSES`, the surest first: the word whole, the word
behind its joiner, an exact spelling, the word whole but for its last vowel (and so behind one joiner), the letters alone. A verb found in an
earlier pass is never given up for one of a later. In each pass a verb must get past the :data:`REFUSALS`.

**A tie between two verbs of one pass** is broken so, in the page's order:

1. the dual behind a joiner is the marked reading: وَدَعَا is «and he called», not «they two left» (wave 157);
2. typed with no vowel, a doubled past (رَكَّبَ) yields to a plain one (رَكِبَ), and so does a passive built by rule (waves 180, v378);
3. a command yields to a past or a present, whichever package was walked first (wave 157);
4. THE SHELF'S WEIGHT (:class:`ShelfWeight`): a verb the shelf writes at most twice yields to one it writes at least twenty times and ten times
   as often — by the same cell, or by that cell with its ḍamma turned into the governor's fatḥa or sukūn (v333, v335);
5. where the sentence expects a tense, the first cell in it stands before the rest of its pass (wave 112);
   and a verb met seldom leaves a word whose ending is unsaid to the noun of the same letters (v489, ``rare-verb-of-a-noun``);
6. otherwise the first verb in the ORDER of the index — and what that order is, is one object, :class:`VerbOrder`:
   :class:`ShelfOrder` (the packages' order; the page up to v378) or :class:`MostRecitedFirst` (the verb most stories recite; v378-FIX).

**An unmarked word is asked once more** (v380-RUL): a present behind a pronoun is not given to a verb on فَعُلَ, and a lone jussive with no governor yields to a full
present of the same letters (:meth:`VerbIndex._unmarked`).

Rules 1–3 and 5 rest on what the books call the root and the branch of a form (the singular before the dual, the past before the command);
4 and 6 are no rule of grammar but the habit of these texts, and are kept apart for that reason.

Held to the page by tools/verb_page380.js → tools/verb_agree380.py (every written word of the shelf, the paradigms' own cells, the words
turned) and by qissa_core/tests/test_verb_index.py.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from functools import cmp_to_key
from typing import Any, Callable, Dict, FrozenSet, Iterable, List, Mapping, Optional, Protocol, Sequence, Set, Tuple

from ..nahw.lazim import TransitivityLedger
from ..nahw.noun_lexicon import NounLexicon
from ..nahw.oracle import GateOracle
from ..nahw.text import js_str, nfc, strip_ar
from .bab import attested
from .paradigm import Cell, Paradigm
from .shelf_age import by_arrival, told, vote
from .written_word import MARK, NOT_MARK, WrittenWord, letters_of, rx

_HEAD = re.compile("[()\\s\ufeff،]")
_CLOSED_POS = re.compile("verb|part|pron|prep|conj")
_VOWEL_OR_SUKUN = re.compile("[\u064b-\u0652]")
_ANY_WRITTEN = re.compile("[\u064b-\u0652\u0670]")
_SKELETON = re.compile("[^\u0621-\u064a\u0671]")
_JOINER = rx("^[وف]" + MARK + "*(?=" + NOT_MARK + ")")
_RADICAL_JOINER = rx("^[وف]" + MARK + "*[\u064c\u064d\u064f\u0650\u0651\u0652]")


def _letters_and_marks(s: str) -> List[Tuple[str, str]]:
    """The page's ``sjMarks``: each letter with the marks written on it."""
    out: List[Tuple[str, str]] = []
    for ch in s:
        if "\u0621" <= ch <= "\u064a" or ch == "\u0671":
            out.append((ch, ""))
        elif ("\u064b" <= ch <= "\u0670" or ch == "\u0655") and out:
            out[-1] = (out[-1][0], out[-1][1] + ch)
    return out


def _skeleton(s: str) -> str:
    return _SKELETON.sub("", strip_ar(s))


def _head(lemma: Any) -> str:
    return nfc(_HEAD.split(js_str(lemma))[0])


# ------------------------------------------------------------------------------------------------------------------ the entries
@dataclass(eq=False)
class VerbEntry:
    """One verb of the shelf: its lexeme, what the glossary says of it, and its paradigm. Compared by identity, as the page compares objects."""

    lex: str
    root: str
    lemma: str
    form: Optional[str]
    bab: Optional[str]
    gloss: Any
    paradigm: Paradigm
    stories: int = 1                    # how many stories recite its paradigm


@dataclass(frozen=True)
class VerbHit:
    """The answer of ``fromCorpus``: the verb, and the cell of it that the word is."""

    entry: VerbEntry
    cell: Cell
    refused_passive: bool = False       # (v378) a passive was refused for the pronoun behind the word (the page's ``ref378``)

    @property
    def lemma(self) -> str:
        return self.entry.lemma

    @property
    def root(self) -> str:
        return self.entry.root

    @property
    def form(self) -> Optional[str]:
        return self.entry.form

    @property
    def tense(self) -> str:
        return self.cell.tense

    @property
    def person(self) -> int:
        return self.cell.person_index

    @property
    def voice(self) -> str:
        return self.cell.voice

    def as_page(self) -> Dict[str, Any]:
        e = self.entry
        o = {"root": e.root, "via": "corpus", "lemma": e.lemma, "form": e.form, "bab": e.bab, "gloss": e.gloss, "cell": self.cell.as_page()}
        if self.refused_passive:
            o["ref378"] = True
        return o


# ------------------------------------------------------------------------------------------------------------------ the shelf's weight
class ShelfWeight:
    """How often the shelf writes a verb (by lexeme) and a word (by lemma) — ``lexFreq333`` and ``lemFreq335``.

    The rule of v333: a verb met ONCE in a Level-6 poem (عَطَا «to reach», whose jussive is أَعْطُ) does not take أَعْطِنَا from أَعْطَى, met ninety times.
    """

    RARE, COMMON, TIMES = 2, 20, 10

    def __init__(self) -> None:
        self.lexemes: Dict[str, int] = {}
        self.lemmas: Dict[str, int] = {}

    def add_story(self, story: Mapping[str, Any]) -> None:
        glossary = story.get("glossary") or {}
        here: Dict[str, int] = {}
        for ch in story.get("chapters") or []:
            for sen in ch.get("sentences") or []:
                for tok in sen.get("tokens") or []:
                    lex = tok.get("lex")
                    if lex:
                        here[lex] = here.get(lex, 0) + 1
        share = vote(story)
        for lex, times in here.items():
            n = times * share
            self.lexemes[lex] = self.lexemes.get(lex, 0) + n
            e = glossary.get(lex)
            if e and e.get("lemma"):
                k = _head(e["lemma"])
                self.lemmas[k] = self.lemmas.get(k, 0) + n

    def settle(self) -> "ShelfWeight":
        """(v491) the last story is counted: a later story's share goes where an older story has the word (``shelf_age.told``)."""
        for counts in (self.lexemes, self.lemmas):
            for k, n in counts.items():
                counts[k] = told(n)
        return self

    def of(self, entry: VerbEntry) -> int:
        return self.lexemes.get(entry.lex, 0)

    def of_lemma(self, lemma: Any) -> int:
        return self.lemmas.get(_head(lemma), 0)

    def rare(self, entry: VerbEntry) -> bool:
        return self.of(entry) <= self.RARE

    def needed_against(self, entry: VerbEntry) -> int:
        """What another word must weigh to take a word from this verb."""
        return max(self.COMMON, self.TIMES * self.of(entry))

    def keeps_its_meaning(self, read: Any, shown: Any) -> bool:
        """(v379-QWD, the first of the three tests of ``FahmEngine.keepOld379``) the verb first read keeps its meaning against the one whose vowels are
        only a guess when the shelf writes it twice as often. No part of ``fromCorpus``: the meaning panel's rule, on the same weight."""
        return self.of_lemma(read) >= 2 * max(1, self.of_lemma(shown))


# ------------------------------------------------------------------------------------------------------------------ the order of the verbs
class VerbOrder(Protocol):
    """WHICH VERB IS ASKED FIRST, where several own a word's letters: the one replaceable rule of the index.

    ``gloss`` picks the gloss of a lexeme (its first story's ``own``, and those of every story that glosses it so); ``arrange`` orders the index once it is read; ``ask_first`` orders the verbs of one
    word.
    """

    name: str

    def gloss(self, own: Any, given: Sequence[Any]) -> Any: ...
    def arrange(self, entries: List[VerbEntry]) -> List[VerbEntry]: ...
    def ask_first(self, word: str, entries: List[VerbEntry], index: "VerbIndex") -> List[VerbEntry]: ...


class ShelfOrder:
    """The order of the packages: the samples, then the uploads, each by name (the page up to 73a92de0)."""

    name = "shelf"

    def gloss(self, own: Any, given: Sequence[Any]) -> Any:
        return own

    def arrange(self, entries: List[VerbEntry]) -> List[VerbEntry]:
        return entries

    def ask_first(self, word: str, entries: List[VerbEntry], index: "VerbIndex") -> List[VerbEntry]:
        return entries


class MostRecitedFirst:
    """The verb most STORIES recite (v378-FIX, branch tmp/fix378q: ``order378``, ``cells378``, ``gloss378``): the packages' order is the alphabet's, and one new
    tale at its head gave every «عاد» the sense «to visit the sick».

    * two senses of one verb (one lemma, root and form) stand by how many stories recite them; of equals the plain name before the one made from it (ada, ada-visit);
    * a word typed with NO mark asks first the verb most stories recite («يدعون» is دَعَا's, in 38 stories, not وَدَعَ's, in one) — but only with a cell as
      plain as the plainest at hand (a past, then a full present, then a shortened or a dual one), and not when the shelf holds the word as a noun and
      writes that noun more often («للأسد» is no «I block»);
    * a lexeme's gloss is the one most stories write — of those that call the word a maṣdar or a participle where its first gloss does, or do not where it
      does not (commit 9501df3a: such a note steers the engines' reading and is no mere wording).
    """

    name = "most-recited"
    _DUALS = (1, 4, 7, 10)
    _DERIVED_NOUN = re.compile("masdar|ism fa'il|ism maf'ul", re.I)

    def gloss(self, own: Any, given: Sequence[Any]) -> Any:
        count: Dict[Any, List[Any]] = {}
        for g in given:
            count.setdefault(g.get("en"), [0, g])[0] += 1
        kinds = {en: self._DERIVED_NOUN.search(js_str(en)) is not None for en in count}
        kind = kinds[next(iter(count))]
        return max((x for en, x in count.items() if kinds[en] == kind), key=lambda x: x[0])[1]      # of equals the first

    def arrange(self, entries: List[VerbEntry]) -> List[VerbEntry]:
        out, places = list(entries), {}                        # type: ignore[var-annotated]
        for i, e in enumerate(entries):
            places.setdefault((e.lemma, e.root, e.form), []).append(i)
        for at in places.values():
            if len(at) > 1:
                for i, e in zip(at, sorted((entries[i] for i in at), key=cmp_to_key(self._before))):
                    out[i] = e
        return out

    @staticmethod
    def _before(p: VerbEntry, q: VerbEntry) -> int:
        return q.stories - p.stories or (-1 if q.lex.startswith(p.lex + "-") else 1 if p.lex.startswith(q.lex + "-") else 0)

    def ask_first(self, word: str, entries: List[VerbEntry], index: "VerbIndex") -> List[VerbEntry]:
        if len(entries) < 2 or _ANY_WRITTEN.search(word):
            return entries
        behind = _JOINER.sub("", word)
        own = {_skeleton(word), _skeleton(behind)}
        top = entries[0]
        if any(e.stories > top.stories for e in entries):
            ranks = [self._rank(e, own) for e in entries]
            for e, r in zip(entries, ranks):
                if e.stories > top.stories and r == min(ranks):
                    top = e
        if top is entries[0]:
            top = self._plainest(entries, own) or top
        if top is entries[0] or self._noun_first(behind, top, index):
            return entries
        return [top] + [e for e in entries if e is not top]

    def _plainest(self, entries: List[VerbEntry], own: Set[str]) -> Optional[VerbEntry]:
        """(v489) «يصح» is صَحَّ's full present and صَاحَ's shortened one: told in fewer than twice as many stories, the verb in front with a shortened cell
        yields to the plainest (``offPlain489``)."""
        ranks = [self._rank(e, own) for e in entries]
        if ranks[0] != 2 or min(ranks) == 2:
            return None
        best = max((e for e, r in zip(entries, ranks) if r == min(ranks)), key=lambda e: e.stories)
        return best if best.stories and entries[0].stories < 2 * best.stories else None

    def _rank(self, e: VerbEntry, own: Set[str]) -> int:
        def full(tense: str) -> bool:
            return any(i not in self._DUALS and f and _skeleton(f) in own for i, f in enumerate(e.paradigm.tables[tense] or ()))
        return 0 if full("mazi") else 1 if full("mudari") else 2

    @staticmethod
    def _noun_first(word: str, top: VerbEntry, index: "VerbIndex") -> bool:
        n = index.nouns.noun_from_corpus(word)
        return n is not None and index.weight.of_lemma(n.lemma) > index.weight.of_lemma(top.lemma)


# ------------------------------------------------------------------------------------------------------------------ at the door
@dataclass(frozen=True)
class NotAVerb:
    name: str
    rule: str
    cite: str
    test: Callable[[str], bool]


_FI = rx("^في(ه|ها|هما|هم|هن|ك|كما|كم|كن|نا|ي|ما|من)?$")
_HADHAN = rx("^[وف]?هذ(ان|ين)$")
NEVER_A_VERB: Tuple[NotAVerb, ...] = (
    NotAVerb("the jarr letter fī", "«فِي» with its pronouns, مَا and مَنْ, is a closed-class word; the shelf holds وَفَى, whose command to a woman is spelt so", "print",
             lambda w: _FI.search(letters_of(w)) is not None),
    NotAVerb("tanwin", "بِالْجَرِّ وَالتَّنْوِينِ وَالنِّدَا وَأَلْ … لِلِاسْمِ تَمْيِيزٌ حَصَلْ: the tanwīn is the noun's own sign (حَيًّا is no حَيَّا)", "ibn-aqil:L142 · qatr:L29",
             lambda w: re.search("[\u064b-\u064d]", nfc(w)) is not None),
    NotAVerb("the dual demonstrative", "هَذَانِ، هَذَيْنِ typed bare: never هَذَى's «هَذَيْنَ»", "print",
             lambda w: not _VOWEL_OR_SUKUN.search(w) and _HADHAN.search(letters_of(w)) is not None),
)


# ------------------------------------------------------------------------------------------------------------------ the passes
@dataclass(frozen=True)
class Pass:
    """One round of the walk: which paradigms it opens, and whether the matcher may read by letters."""

    name: str
    why: str
    opens: Callable[["_Walk", Paradigm], bool]
    exact: bool


PASSES: Tuple[Pass, ...] = (
    Pass("whole", "a cell that IS the written word outranks, over the whole shelf, a cell reached through a respelling (تَقْرِنَّ is قَرَنَ's)", lambda w, p: w.w0 in p.whole_cells, True),
    Pass("behind-joiner", "the word behind its joining wāw or fāʾ", lambda w, p: w.w1 != w.w0 and w.w1 in p.whole_cells, True),
    Pass("exact", "any respelling that is a cell letter and vowel", lambda w, p: True, True),
    Pass("whole-but-ending", "the word whole, its last vowel (or its pronoun) unsaid: the mithāl's wāw is a radical before it is a joiner (وَعَدَ زَيْدٌ)",
         lambda w, p: w.may_miss_ending and w.owned_but_ending(p, w.host0), False),
    Pass("joiner-but-ending", "the same behind ONE joiner (فَوَعَدَهُمْ)", lambda w, p: w.may_miss_ending and w.w1[:2] in ("وَ", "فَ") and w.owned_but_ending(p, w.host1), False),
    Pass("letters", "the letters alone, the vowels of ṣarf agreeing", lambda w, p: True, False),
)


# ------------------------------------------------------------------------------------------------------------------ the refusals
@dataclass(frozen=True)
class Refusal:
    """Why a verb whose paradigm holds the word does not get it."""

    name: str
    rule: str
    cite: str
    test: Callable[["_Walk", VerbEntry, Cell, Pass], bool]


_AMR_WASL_FATHA = rx("^[وف]َ(?=ا)")
_FIRST_VOWEL = rx("^(.)[\u064b-\u0650\u0652]")
_LAST_VOWEL = rx("[\u064e\u064f\u0650\u0652]$")
_PRONOUN = rx("(?:هُمَا|كُمَا|هُمْ|هِمْ|هُنَّ|كُمْ|كُنَّ|هَا|نَا|نِي|هُ|هِ|كَ|كِ)$")


def _rare_command_of_a_noun(w: "_Walk", v: VerbEntry, cell: Cell, _: Pass) -> bool:
    if cell.tense != "amr" or not w.weight.rare(v):
        return False

    def frame(s: str) -> str:
        return _FIRST_VOWEL.sub(lambda m: m[1], _AMR_WASL_FATHA.sub("", nfc(s)))

    form = _LAST_VOWEL.sub("", frame(cell.form))
    if _LAST_VOWEL.sub("", frame(w.w0)) != form and _LAST_VOWEL.sub("", _PRONOUN.sub("", frame(w.w0))) != form:
        return False                                       # only the word that IS the cell; an ending the cell refuses is left to that refusal
    bare_end = _LAST_VOWEL.sub("", w.w0)
    n = w.index.nouns.noun_from_corpus(bare_end)
    if n is None and re.match("[وف]َ", bare_end):
        n = w.index.nouns.noun_from_corpus(bare_end[2:])
    if n is None or _CLOSED_POS.search(js_str(n.pos)):
        return False
    return w.weight.of_lemma(n.lemma) >= w.weight.needed_against(v)


def _noun_and_its_pronoun(w: "_Walk", v: VerbEntry, cell: Cell, _: Pass) -> bool:
    if _VOWEL_OR_SUKUN.search(w.w0) or not w.weight.rare(v):
        return False
    if w.w0.endswith("ي") and re.search("ي\u064e?\\Z", nfc(cell.form)):
        return False                                       # «عمي» is عَمِيَ whole: that yāʾ is the verb's own letter
    return w.index.noun_behind_pronoun(w.w0) >= w.weight.needed_against(v)


_STEM_AND_PRONOUN = rx("^(.{2,}?)(هما|كما|هم|هن|كم|كن|ها|نا|ه|ك)$")
_SHORT = rx("[^\u064e-\u0650]")


def _short(marks: str) -> str:
    return _SHORT.sub("", marks)


def _rare_verb_of_a_noun(w: "_Walk", v: VerbEntry, cell: Cell, _: Pass) -> bool:
    """(v489) ``nounRare489``: a verb met at most twice leaves a word whose ending is unsaid to the noun of the same letters met three times and twice as often; one
    met up to twenty times leaves it to a noun met ten times as often, when the word says no mark or only the verb's shortened cell has these letters."""
    if re.search("\u064eى$", w.w0) or re.fullmatch("[وف]?غير", re.sub("[^ء-ي]", "", w.w0)):   # «إِذَا هَوَى»: the noun alone would wear its tanwīn, هَوًى; «غير» has rules of its own
        return False
    told = w.weight.of(v)
    common = told > w.weight.RARE
    if common and (told > w.weight.COMMON or not (cell.tense.startswith("majzum") or _VOWEL_OR_SUKUN.search(w.w0) is None)):
        return False
    n = w.index.noun_of_letters(w.w0)
    return n >= (w.weight.needed_against(v) if common else max(3, 2 * told))


def _passive_with_an_object(w: "_Walk", v: VerbEntry, cell: Cell, _: Pass) -> bool:
    if not w.behind_pronoun or cell.voice != "passive" or _ANY_WRITTEN.search(w.w0) or w.index.takes_two_objects(v):
        return False
    w.refused_passive = True
    return True


def _doubled_without_shadda(w: "_Walk", v: VerbEntry, cell: Cell, p: Pass) -> bool:
    return (p.name == "letters" and cell.tense in ("mudari", "majzum", "majzum2", "mansub") and _ENDS_DOUBLED.search(nfc(cell.form)) is not None
            and "\u0651" not in w.w0 and _VOWEL_OR_SUKUN.search(w.w0) is not None and w.weight.rare(v))


_ENDS_DOUBLED = rx("\u0651[\u064b-\u0652]*$")


def _jarr_before_a_verb(w: "_Walk", v: VerbEntry, cell: Cell, _: Pass) -> bool:
    if w.w0[:2] not in ("بِ", "كَ"):
        return False
    word, form = letters_of(w.w0), letters_of(cell.form)
    if len(word) != len(form) + 1 or word[1:] != form:
        return False
    n = w.index.nouns.noun_from_corpus(w.w0[2:])           # the lexicon's own noun behind the letter (بِأَحْمَدَ) is left to the analyzer's fused reading
    return n is None or _CLOSED_POS.search(js_str(n.pos)) is not None


REFUSALS: Tuple[Refusal, ...] = (
    Refusal("rare-command-of-a-noun", "«اسْمُ الْإِشَارَةِ» is the noun اِسْم, met 277 times, not the command of Labīd's سَمَا, met once (v335)", "the shelf's weight", _rare_command_of_a_noun),
    Refusal("noun-and-its-pronoun", "«ربك» typed bare is رَبّ and its pronoun, not رَبَكَ «to mix food» (v378)", "the shelf's weight", _noun_and_its_pronoun),
    Refusal("rare-verb-of-a-noun", "«شرها», «قَدَم» with the ending unsaid are شَرّ and قَدَم, not the verbs one tale brought (شَرَّ «to spread in the sun», قَدَمَ «to go before») (v489)", "the shelf's weight",
            _rare_verb_of_a_noun),
    Refusal("passive-with-an-object", "يَنُوبُ مَفْعُولٌ بِهِ عَنْ فَاعِلِ: the object has become the deputy, so behind the passive of a verb of one object no pronoun of naṣb is left («أعاده» is أَعَادَهُ)", "ibn-aqil:L4943",
            _passive_with_an_object),
    Refusal("doubled-without-shadda", "the two likes of a doubled root merge or stand apart (يَمُدُّ، يَمْدُدْ), never one bare letter («نُجِدْ» is no أَجَدَّ)", "izzi:L150", _doubled_without_shadda),
    Refusal("jarr-before-a-verb", "مُخْتَصٌّ بِالْأَسْمَاءِ كَفِي: a jarr letter stands before a noun alone («بِبَاءِ» is no بَاءَ)", "ibn-aqil:L226", _jarr_before_a_verb),
)


# ------------------------------------------------------------------------------------------------------------------ the walk
_GOVERNED_PRESENT, _PRESENT_NOT_I = ("mudari", "majzum", "mansub"), rx("^[وف]?[يتن]")      # (v380-RUL (f), (h))
_MOOD_END, _PRESENT = rx("[^اىو][\u064e\u0652]$"), ("mudari", "mansub", "majzum", "majzum2", "majhulMudari")


class _Walk:
    """One word's way through the verbs that own its letters."""

    _HOST = rx("(?:هُمَا|كُمَا|هُمْ|هُنَّ|كُمْ|كُنَّ|هَا|نَا|نِي|هُ|هِ|كَ|كِ)$")

    def __init__(self, index: "VerbIndex", word: str, expected: Optional[str], behind_pronoun: bool, free_ending: bool = False, inner: bool = False) -> None:
        self.index, self.weight = index, index.weight
        self.word = index.written(word)
        self.expected, self.behind_pronoun, self.free_ending, self.inner = expected, behind_pronoun, free_ending, inner
        self.w0 = nfc(word)
        self.w1 = self.w0 if _RADICAL_JOINER.search(self.w0) else _JOINER.sub("", self.w0)      # (wave 28c) a joiner wears its fatḥa
        self.may_miss_ending = self.w1 != self.w0 and _VOWEL_OR_SUKUN.search(self.w0[1:]) is not None and not re.search("[\u064b-\u064d]", self.w0)
        self.host0, self.host1 = (self._host(self.w0), self._host(self.w1)) if self.may_miss_ending else ("", "")
        self.verbs = index.candidates(word)
        self.refused_passive = False

    @classmethod
    def _host(cls, w: str) -> str:
        return _LAST_VOWEL.sub("", cls._HOST.sub("", w))

    @staticmethod
    def owned_but_ending(p: Paradigm, host: str) -> bool:
        return bool(host) and re.search("[\u064e-\u0652]", host) is not None and host in p.without_ending

    def _cell(self, v: VerbEntry, exact: bool, word: Optional[WrittenWord] = None) -> Optional[Cell]:
        return v.paradigm.find(word or self.word, exact, self.index.is_noun, self.free_ending)

    def run(self) -> Optional[VerbHit]:
        for p in PASSES:
            hit = self._pass(p)
            if hit is not None:
                return hit
        return None

    def _pass(self, p: Pass) -> Optional[VerbHit]:
        first: Optional[VerbHit] = None
        for v in self.verbs:
            if not p.opens(self, v.paradigm):
                continue
            cell = self._cell(v, p.exact)
            if cell is None or any(r.test(self, v, cell, p) for r in REFUSALS):
                continue
            hit, command = VerbHit(v, cell, self.refused_passive), cell.tense == "amr"
            settled = self._joiner_before_a_dual(cell, p) or self._plain_before_marked(hit, p)
            if settled is not None:
                return settled
            if self.expected is None:
                if not command:
                    return self._by_weight(hit, p)
                first = first or hit                       # the command is the marked reading: a past or a present further on takes the word
                continue
            if self.expected == "mudari" and p.name in ("whole", "behind-joiner"):
                m = self._mood_of_a_common_verb(hit)
                if m is not hit:
                    return m
            if self._is_expected(cell):
                return hit
            if first is None or first.cell.tense == "amr" and not command:
                first = hit
        return first

    def _is_expected(self, cell: Cell) -> bool:
        return cell.tense in _PRESENT if self.expected == "mudari" else cell.tense == self.expected

    # ---- the ties --------------------------------------------------------------------------------------------------------------------
    def _joiner_before_a_dual(self, cell: Cell, p: Pass) -> Optional[VerbHit]:
        if p.name != "whole" or self.w1 == self.w0 or not cell.dual or self.inner:
            return None
        alt = _Walk(self.index, self.w1, self.expected, False, self.free_ending, inner=True).run()
        return alt if alt is not None and not alt.cell.dual else None

    def _plain_before_marked(self, hit: VerbHit, p: Pass) -> Optional[VerbHit]:
        """A word with no vowel written, read by its letters: a doubled past, or a passive the rule built for «I» or «we», yields to a plain past."""
        cell = hit.cell
        if p.name != "letters" or self.expected is not None or _ANY_WRITTEN.search(self.w0):
            return None
        doubled = cell.tense != "amr" and "\u0651" in cell.form
        built = cell.derived and cell.tense == "majhulMudari" and cell.person is not None and cell.person >= 12
        if not doubled and not built:
            return None
        for v in self.verbs:
            if v is hit.entry:
                continue
            c = self._cell(v, False)
            if c is not None and c.tense == "mazi" and not c.derived and "\u0651" not in c.form:
                return VerbHit(v, c)
        return hit if doubled else None

    def _by_weight(self, hit: VerbHit, p: Pass) -> VerbHit:
        got = self._common_verb(hit, p)
        return self._mood_of_a_common_verb(hit) if got is hit and p.name in ("whole", "behind-joiner") else got

    def _heavier(self, hit: VerbHit, cell_of: Callable[[VerbEntry], Optional[Cell]]) -> VerbHit:
        """Among the verbs heavy enough to take the word from a rare one, the heaviest whose cell will do (of equals the later)."""
        if not self.weight.rare(hit.entry):
            return hit
        best, need = hit, self.weight.needed_against(hit.entry)
        for v in self.verbs:
            if v is hit.entry or self.weight.of(v) < need:
                continue
            c = cell_of(v)
            if c is not None:
                best, need = VerbHit(v, c), self.weight.of(v)
        return best

    def _common_verb(self, hit: VerbHit, p: Pass) -> VerbHit:
        def cell_of(v: VerbEntry) -> Optional[Cell]:
            c = self._cell(v, p.exact)
            return None if c is None or c.dual else c      # the weight never hands a word to a dual: عَدَا is no عِدَا
        return self._plain_verb_of_the_speaker(hit, p, cell_of) or self._heavier(hit, cell_of)

    def _plain_verb_of_the_speaker(self, hit: VerbHit, p: Pass, cell_of: Callable[[VerbEntry], Optional[Cell]]) -> Optional[VerbHit]:
        """«وأشهد أن محمدا رسول الله» typed bare (v381-HOM, the page's ``one381``): «أشهد» is the speaker's present of شَهِدَ and the past أَشْهَدَ alike. Between two verbs
        of ONE root in these two cells the plain one takes the word when the shelf writes the Form IV three to five times and the plain verb five times as often."""
        told, cell = self.weight.of(hit.entry), hit.cell
        if p.name != "letters" or not 2 < told <= 5 or (cell.tense, cell.i) != ("mazi", 0) or not cell.form.startswith("\u0623\u064e") or _VOWEL_OR_SUKUN.search(self.w0):
            return None
        best, need = None, max(self.weight.COMMON, 5 * told)
        for v in self.verbs:
            if v is hit.entry or self.weight.of(v) < need or not v.root or v.root != hit.entry.root:
                continue
            c = cell_of(v)
            if c is not None and (c.tense, c.i) == ("mudari", 12):
                best, need = VerbHit(v, c), self.weight.of(v)
        return best

    def _mood_of_a_common_verb(self, hit: VerbHit) -> VerbHit:
        """«أُرِيدُ أَنْ أَذْهَبَ»: whole, the past of a rare أَذْهَبَ; but for its mood vowel, the present of ذَهَبَ — «فَيُبْدِلُ مِنَ الضَّمَّةِ فَتْحَةً» (ʿIzzī L83)."""
        if not _MOOD_END.search(self.w0):
            return hit
        raf, word = self.w0[:-1] + "\u064f", self.index.written(self.w0)

        def cell_of(v: VerbEntry) -> Optional[Cell]:
            c = self._cell(v, False, word)
            return c if c is not None and c.tense == "mudari" and nfc(c.form) == raf else None
        return self._heavier(hit, cell_of)


# ------------------------------------------------------------------------------------------------------------------ the index
#: the verbs of two objects the page lists (``DabtEngine.DITRANS``, ``TWO_OBJ``, ``MAFULAYN``, ``QULUB_VERBS``), by the lemma's letters; the shelf's own ledger adds to them
TWO_OBJECTS: FrozenSet[str] = frozenset((
    "استاذن استأذن قرى قرا اعطى أعطى آتى منح هدى كسا سأل سال اطعم أطعم سقى البس ألبس وهب منع زود علم ارى أرى انبأ أنبأ نبأ اخبر أخبر خبر حدث رزق ورث اورث أورث "
    "سمى جعل ظن حسب وجد زعم خال عد اتخذ صير رد ترك اسقى أسقى كلف سمي رأى راى دعا دعى توهم تخيل تصور حجا هب ألفى الفى درى").split())
_PRONOUN_BARE = rx("^(.{2,}?)(?:هما|كما|هم|هن|كم|كن|ها|نا|ه|ك|ي)$")
_JOINED_LONG = rx("^[وف]....|^[وف]..(?:هما|كما|هم|هن|كم|كن|ها|نا|ه|ك|ي)$")


class VerbIndex:
    """``RootFinder``'s verb index and its look-up."""

    def __init__(self, entries: Sequence[VerbEntry], weight: ShelfWeight, nouns: Optional[NounLexicon] = None, order: Optional[VerbOrder] = None,
                 ledger: Optional[Callable[[], TransitivityLedger]] = None) -> None:
        self.order: VerbOrder = order or ShelfOrder()
        self.entries: List[VerbEntry] = self.order.arrange(list(entries))
        self.weight, self.nouns = weight, nouns or NounLexicon()
        self._ledger_of, self._ledger = ledger, None                   # type: Optional[Callable[[], TransitivityLedger]], Optional[TransitivityLedger]
        self._by_letters: Dict[str, List[int]] = {}
        for i, e in enumerate(self.entries):
            for b in e.paradigm.skeletons():
                self._by_letters.setdefault(b, []).append(i)
        self._written: Dict[str, WrittenWord] = {}
        self._answers: Dict[Tuple[str, Optional[str], bool], Optional[VerbHit]] = {}
        self._pronoun_nouns: Dict[str, int] = {}
        self._letter_nouns: Dict[str, int] = {}

    @classmethod
    def from_stories(cls, stories: Iterable[Mapping[str, Any]], nouns: Optional[NounLexicon] = None, order: Optional[VerbOrder] = None) -> "VerbIndex":
        """The shelf's paradigms, one a lexeme, the first that recites it; a lexeme whose glossary gives no root there is left out."""
        order = order or ShelfOrder()
        stories = by_arrival(list(stories))
        weight, found, times, glosses = ShelfWeight(), {}, {}, {}      # type: ignore[var-annotated]
        for st in stories:
            weight.add_story(st)
            share = vote(st)
            glossary = st.get("glossary") or {}
            for lex, m in (st.get("morph") or {}).items():
                e = glossary.get(lex)
                if e and e.get("gloss"):
                    glosses.setdefault((lex, e.get("lemma")), []).append(e["gloss"])
                first = lex not in times
                times[lex] = times.get(lex, 0) + share
                if not first or not e or not e.get("root"):
                    continue
                form = e.get("form")
                if not form:                                           # (wave 129) the morphology recites the form the glossary left out
                    at = attested(m)
                    form = at.form if at else None
                found[lex] = VerbEntry(lex, e["root"], e.get("lemma"), form, m.get("bab") or None, e.get("gloss"), Paradigm(m))
        for lex, v in found.items():
            v.stories = told(times[lex])
            v.gloss = order.gloss(v.gloss, glosses[lex, v.lemma]) if (lex, v.lemma) in glosses else v.gloss
        ix = cls(list(found.values()), weight.settle(), nouns, order)
        ix._ledger_of = lambda: TransitivityLedger.from_stories(stories, ix.root_of)
        return ix

    def __len__(self) -> int:
        return len(self.entries)

    # ---- what the walk asks -------------------------------------------------------------------------------------------------------------
    def written(self, word: str) -> WrittenWord:
        w = self._written.get(word)
        if w is None:
            if len(self._written) > 4000:
                self._written.clear()
            w = self._written[word] = WrittenWord(word)
        return w

    def candidates(self, word: str) -> List[VerbEntry]:
        """The verbs that own the word's letters under any respelling (``walkCandidates``), in the order they are asked."""
        w0 = nfc(word)
        keys = {_skeleton(c) for c in self.written(word).spellings} | {_skeleton(w0), _skeleton(_JOINER.sub("", w0))}
        at = sorted({i for k in keys if k for i in self._by_letters.get(k, ())})
        return self.order.ask_first(w0, [self.entries[i] for i in at], self)

    def is_noun(self, word: str) -> bool:
        return self.nouns.noun_from_corpus(word) is not None

    def takes_two_objects(self, v: VerbEntry) -> bool:
        if letters_of(js_str(v.lemma)) in TWO_OBJECTS:
            return True
        if self._ledger is None and self._ledger_of is not None:
            self._ledger = self._ledger_of()
        return self._ledger is not None and self._ledger.ditransitive(js_str(v.lemma))

    def noun_behind_pronoun(self, word: str) -> int:
        """How often the shelf writes the noun that an unmarked word is with its pronoun («ربك» → رَبّ); 0 when it is none (``pronN378``)."""
        w = nfc(word)
        if w in self._pronoun_nouns:
            return self._pronoun_nouns[w]
        n = 0
        for x in (w, w[1:]) if _JOINED_LONG.search(w) else (w,):
            m = _PRONOUN_BARE.match(x)
            if not m:
                continue
            for k in (m[1], m[1][:-1] + "ة") if m[1].endswith("ت") else (m[1],):
                e = self.nouns.noun_from_corpus(k)
                if e is not None and not _CLOSED_POS.search(js_str(e.pos)) and letters_of(js_str(e.lemma)) == k:
                    n = max(n, self.weight.of_lemma(e.lemma))
        self._pronoun_nouns[w] = n
        return n

    def noun_of_letters(self, word: str) -> int:
        """How often the shelf writes the noun an unfinished word is: the word itself, less its seat alif, or less its pronoun; 0 when a written vowel or a doubling
        speaks against it, or when the word says its last vowel."""
        w = nfc(word)
        if w in self._letter_nouns:
            return self._letter_nouns[w]
        at = _letters_and_marks(w)
        whole, n = "".join(c for c, _ in at), 0
        tries = [whole]
        if len(whole) >= 3 and re.search("[^ا]ا$", whole):
            tries.append(whole[:-1])
        m = _STEM_AND_PRONOUN.match(whole)
        if m:
            tries.append(m[1])
        for b in tries:
            if not b or re.search("[\u064b-\u0650\u0652]", at[len(b) - 1][1]):
                continue
            e = self.nouns.noun_from_corpus(b)
            if e is None or re.search("verb|part|pron|prep|conj|propn", js_str(e.pos)):
                continue
            lm = _letters_and_marks(nfc(re.split("[()\\s]", js_str(e.lemma))[0]))
            if "".join(c for c, _ in lm) == b and not self._refuted(at[:len(b)], lm, _VOWEL_OR_SUKUN.search(w) is not None):
                n = max(n, self.weight.of_lemma(e.lemma))
        self._letter_nouns[w] = n
        return n

    @staticmethod
    def _refuted(said: Sequence[Tuple[str, str]], lemma: Sequence[Tuple[str, str]], vowelled: bool) -> bool:
        for (_, a), (_, c) in zip(said[:-1], lemma):
            x, y = _short(a), _short(c)
            if x and y and x != y or x and "\u0652" in c or y and "\u0652" in a:
                return True
        return vowelled and any(("\u0651" in a) != ("\u0651" in c) for (_, a), (_, c) in list(zip(said, lemma))[1:])

    # ---- the look-up --------------------------------------------------------------------------------------------------------------------
    def lookup(self, word: Any, expected: Optional[str] = None, behind_pronoun: bool = False) -> Optional[VerbHit]:
        """``RootFinder.fromCorpus(word, prefer, pron)``. ``expected``: the tense the sentence asks for (``mazi``, ``mudari`` — its governed forms too —, ``amr``);
        ``behind_pronoun``: a pronoun was already taken off the word."""
        w = js_str(word)
        key = (w, expected or None, behind_pronoun)
        if key not in self._answers:
            self._answers[key] = None if self.never_a_verb(w) else self._unmarked(w, expected or None, behind_pronoun, _Walk(self, w, expected or None, behind_pronoun).run())
        return self._answers[key]

    def _unmarked(self, w: str, expected: Optional[str], behind_pronoun: bool, hit: Optional[VerbHit]) -> Optional[VerbHit]:
        """The two rules of v380-RUL for a word with no vowel on it. (f) A verb on فَعُلَ takes no object, so a present behind a pronoun goes to another verb of these
        letters («يقربه»: قَرِبَ). (h) The jussive stands only behind what governs it, so with no tense asked for the word goes to a verb whose full present has these
        letters («يجب»: وَجَبَ, not أَجَابَ), unless the lexicon has a noun of them («تسع») or it is the first person."""
        if hit is None or _ANY_WRITTEN.search(w) is not None:
            return hit

        def without(keep: Callable[[VerbEntry], bool]) -> Optional[VerbHit]:
            walk = _Walk(self, w, expected, behind_pronoun)
            walk.verbs = [v for v in walk.verbs if keep(v)]
            return walk.run()

        if behind_pronoun and hit.cell.tense in _GOVERNED_PRESENT and TransitivityLedger.faula(hit.lemma):
            other = without(lambda v: not TransitivityLedger.faula(v.lemma))
            if other is not None and other.cell.tense in _GOVERNED_PRESENT:
                hit = other
        if expected is None and hit.cell.tense.startswith("majzum") and _PRESENT_NOT_I.search(w) is not None and not self.is_noun(w):
            lemma = hit.lemma
            other = without(lambda v: v.lemma != lemma)
            if other is not None and other.cell.tense == "mudari":
                hit = other
        return hit

    def root_of(self, word: Any) -> Optional[str]:
        """``fromCorpus(word).root``: what the transitivity ledger asks for a verb whose analysis names no root."""
        hit = self.lookup(word)
        return hit.root if hit is not None else None

    @staticmethod
    def never_a_verb(word: str) -> Optional[NotAVerb]:
        return next((r for r in NEVER_A_VERB if r.test(word)), None)

    def refused_past(self, word: Any) -> Optional[VerbHit]:
        """``builtShadow168``: the māḍī a word shares its letters and inner vowels with, refused only because the built verb's last vowel cannot move
        (طَلَبُ ~ طَلَبَ). The analyzer names it in its note; no verdict is taken from it."""
        w = js_str(word)
        if self.lookup(w) is not None:
            return None
        hit = _Walk(self, w, None, False, free_ending=True).run()
        return hit if hit is not None and hit.cell.tense in ("mazi", "majhulMazi") else None


@dataclass(frozen=True)
class PageFault:
    """A word the page answers wrongly, and the twin with it: what it is given, what it is, and the rule the page breaks."""

    word: str
    given: Optional[Tuple[str, str, str]]   # lemma, tense, the cell's form; None: not found
    right: str
    rule: str
    cite: str


#: kept on purpose (a twin answers as its page does); test_verb_index holds each, so a mended page shows here first
FAULTS_KEPT: Tuple[PageFault, ...] = (
    PageFault("أَجِدْ", ("أَجَادَ", "amr", "أَجِدْ"), "وَجَدَ, «I» of the jussive (لَمْ أَجِدْ)",
              "لَمْ أَصُنْ لَمْ نَصُنْ: a command yields to a present only inside its own pass, and the «I» of the jussive is built, not stored, so it comes a pass too late", "izzi:L192"),
    PageFault("نَنْصُرْ", ("نَصَرَ", "mudari", "نَنْصُرُ"), "نَصَرَ, «we» of the jussive",
              "لَمْ أَصُنْ لَمْ نَصُنْ: the page builds «we» with two fatḥas on its nūn, so the sukūn is never matched exactly", "izzi:L192"),
    PageFault("ابْنُ", ("بَنَى", "amr", "اِبْنِ"), "the noun اِبْن",
              "فعل الْأَمر … يبْنى على مَا يجْزم بِهِ مضارعه: the command is built, its end takes no ḍamma; the page asks this of the past alone (طَالِبُ، صَالِحُ too)", "shudhur:L333"),
    PageFault("خَافُوا", ("خَافَ", "amr", "خَافُوا"), "خَافَ, «they» of the past (as well as «you (pl)» of the command)",
              "بَاعَتْ بَاعَتَا بِعْنَ … بِيعِي بِيعَا بِعْنَ: one spelling stands in both tables; inside ONE paradigm the page asks the command first, though between two verbs, and for "
              "a doubled one (وَدُّوا), it lets the past stand (بِعْنَ، قُلْنَ، تَكَلَّمُوا too)", "izzi:L185, L198"),
    PageFault("اُنْصُرُنَّ", None, "نَصَرَ, «you (pl)» of the command with the heavy nūn",
              "اُنْصُرَنَّ اُنْصُرَانِّ اُنْصُرُنَّ، اُنْصُرِنَّ: the page gives the fallen wāw or yāʾ back with the nūn of the indicative (اُنْصُرُونَ), which no command has", "izzi:L120"),
    PageFault("سَبَقُونَا", ("بَقِيَ", "mazi", "بَقُوا"), "سَبَقَ, «they» of the past",
              "يَخْتَصُّ «يَضْرِبُ» بِسَوْفَ وَالسِّينِ: the page takes the sīn of the future off a past", "marah:L247 · izzi:L65"),
    PageFault("وَفَتَرَ", ("رَأَى", "majzum2", "تَرَ"), "فَتَرَ, «he» of the past", "two joiners are taken off one word", "print"),
    PageFault("لَهُ", ("وَلِيَ", "amr", "لِ"), "the jarr letter and its pronoun",
              "قِ، فَيَصِيرُ عَلَى حَرْفٍ وَاحِدٍ: the kasra is the letter's own vowel, and the page holds it free as if it were an ending", "izzi:L279"),
    PageFault("أَنْ", ("وَنَى", "majzum", "أَنِ"), "the particle of naṣb", "the same: the kasra of أَنِ is the ʿayn's own, no ending a sukūn could stand for", "izzi:L279"),
    PageFault("تُجْزَوْنَ", None, "جَزَى, «you (pl)» of the passive present",
              "يُغْزَى … يُغْزَوْنَ: the group's cell is built from a stored passive only where that ends in a ḍamma, never from a nāqiṣ", "maqsud:L707"),
    PageFault("اقْرَؤُوا", None, "قَرَأَ, «you (pl)» of the command", "a hamza on its wāw is tried on the line (ءُوا) and not on the alif the shelf prints (اِقْرَأُوا)", "print"),
)


class VerbGateOracle:
    """A :class:`~qissa_core.core_grammar.nahw.oracle.GateOracle` whose verbs are this index's: ``corpus_tense`` is answered by the twin, the rest by ``inner``."""

    def __init__(self, inner: GateOracle, verbs: VerbIndex) -> None:
        self.inner, self.verbs = inner, verbs
        self.asked: Dict[str, int] = {}

    def corpus_tense(self, word: str) -> Tuple[bool, Optional[str]]:
        self.asked["fc"] = self.asked.get("fc", 0) + 1
        hit = self.verbs.lookup(word)
        return (hit is not None, hit.tense if hit is not None else None)

    def noun(self, word: str) -> Optional[Mapping[str, Any]]:
        return self.inner.noun(word)

    def sifa_shape(self, i: int, w: str) -> bool:
        return self.inner.sifa_shape(i, w)

    def law_tamanni(self, i: int) -> bool:
        return self.inner.law_tamanni(i)

    def fused_jarr(self, s: str) -> bool:
        return self.inner.fused_jarr(s)


__all__ = ["FAULTS_KEPT", "MostRecitedFirst", "NEVER_A_VERB", "PASSES", "PageFault", "REFUSALS", "ShelfOrder", "ShelfWeight", "VerbEntry", "VerbGateOracle", "VerbHit", "VerbIndex", "VerbOrder"]
