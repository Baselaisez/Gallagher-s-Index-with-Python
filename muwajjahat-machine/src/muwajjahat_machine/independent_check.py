"""Independent, exact check of the muwajjahāt.

This module deliberately imports nothing from `syllogism`, `immediate` or `semantics`.
It starts from the *stated truth-conditions* of the modal propositions and decides
entailment by exhaustive search, so that its verdicts can disagree with the engine's rules.

Method
------
A frame has W worlds (world 0 is actual) and T times (time 0 is the designated time).
On a fixed frame, everything a proposition says about one individual is settled by the
individual's *profile*: at which (world, time) points it is S, M and P. There are only
2**(3*W*T) profiles, and each proposition is a combination of
"every individual has a profile in X" and "some individual has a profile in Y".
A countermodel with ANY number of individuals therefore exists iff every "some" can be
met by a profile that respects all the "every" conditions. That is checked completely.

What this does and does not establish
-------------------------------------
* A countermodel found here refutes the inference outright (for the reading chosen).
* "Valid" means: no countermodel on the frame that was searched, for every domain size.
  It is not a proof for all larger frames. The published audit uses 2x2, 2x3 and 3x2.
* The answer is relative to the reading of the subject term (actual / possible) and of
  the description (`ma_dama` / `bi_shart`), which the classical authors dispute.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from functools import lru_cache
from itertools import product
from typing import Any

TERMS = ("S", "M", "P")
FORMS = ("A", "E", "I", "O")
READINGS = ("actual", "possible")
WASF_READINGS = ("ma_dama", "bi_shart")

# compound modality -> (base, restriction); the restriction has the opposite quality.
COMPOUNDS: dict[str, tuple[str, str]] = {
    "mashruta_khassa": ("mashruta_amma", "mutlaqa_amma"),
    "urfiyya_khassa": ("urfiyya_amma", "mutlaqa_amma"),
    "wujudiyya_la_daruriyya": ("mutlaqa_amma", "mumkina_amma"),
    "wujudiyya_la_daima": ("mutlaqa_amma", "mutlaqa_amma"),
    "waqtiyya": ("waqtiyya_mutlaqa", "mutlaqa_amma"),
    "muntashira": ("muntashira_mutlaqa", "mutlaqa_amma"),
    "mumkina_khassa": ("mumkina_amma", "mumkina_amma"),
    "hiniyya_la_daima": ("hiniyya_mutlaqa", "mutlaqa_amma"),
}
PARTIAL_LA_DAIMA = "urfiyya_la_daima_fil_bad"  # E only: ʿurfiyya + "some S is P at some time"

SIMPLES = (
    "daruriyya_mutlaqa", "daima_mutlaqa", "mashruta_amma", "urfiyya_amma",
    "waqtiyya_mutlaqa", "muntashira_mutlaqa", "mutlaqa_amma", "mumkina_amma",
    "hiniyya_mutlaqa", "hiniyya_mumkina", "waqtiyya_mumkina", "daima_mumkina",
)
CORE = (
    "daruriyya_mutlaqa", "daima_mutlaqa", "mashruta_amma", "urfiyya_amma",
    "waqtiyya_mutlaqa", "muntashira_mutlaqa", "mutlaqa_amma", "mumkina_amma",
    "mashruta_khassa", "urfiyya_khassa", "wujudiyya_la_daruriyya", "wujudiyya_la_daima",
    "waqtiyya", "muntashira", "mumkina_khassa",
)
ALL_MODALITIES = SIMPLES + tuple(COMPOUNDS) + (PARTIAL_LA_DAIMA,)

# figure -> ((minor subject, minor predicate), (major subject, major predicate))
FIGURE_TERMS = {
    1: (("S", "M"), ("M", "P")),
    2: (("S", "M"), ("P", "M")),
    3: (("M", "S"), ("M", "P")),
    4: (("M", "S"), ("P", "M")),
}

# (subject, predicate, form, modality)
Prop = tuple[str, str, str, str]
# one alternative of a proposition: (every-individual sets, some-individual sets)
Alternative = tuple[tuple[int, ...], tuple[int, ...]]


def opposite_quality(form: str) -> str:
    return {"A": "E", "E": "A", "I": "O", "O": "I"}[form]


def split_time(modality: str) -> tuple[str, int]:
    """`waqtiyya@1` is waqtiyya with its own designated time (index 1). Without a suffix all
    waqtiyya propositions share time 0, which two independent premises need not do."""
    name, _, t = modality.partition("@")
    return name, int(t or 0)


def is_affirmative(form: str) -> bool:
    return form in "AI"


def is_universal(form: str) -> bool:
    return form in "AE"


class IndependentChecker:
    """Exact decision procedure on one frame, for one reading of subject and description."""

    def __init__(
        self,
        worlds: int = 2,
        times: int = 2,
        *,
        reading: str = "actual",
        wasf: str = "ma_dama",
    ) -> None:
        if reading not in READINGS:
            raise ValueError(f"reading must be one of {READINGS}")
        if wasf not in WASF_READINGS:
            raise ValueError(f"wasf must be one of {WASF_READINGS}")
        if worlds < 1 or times < 1 or worlds * times > 6:
            raise ValueError("frame must have between 1 and 6 points")
        self.worlds, self.times = worlds, times
        self.reading, self.wasf = reading, wasf
        self.points = worlds * times
        self.bits = len(TERMS) * self.points
        self.size = 1 << self.bits
        self.full = (1 << self.size) - 1
        self._atoms = [self._truth_table(i) for i in range(self.bits)]
        self._simple = lru_cache(maxsize=None)(self._simple_uncached)
        self._alternatives = lru_cache(maxsize=None)(self._alternatives_uncached)
        self._denials = lru_cache(maxsize=None)(self._denials_uncached)

    # -- sets of profiles, as integers with one bit per profile ----------------
    def _truth_table(self, i: int) -> int:
        """Set of profiles whose i-th bit is on (the usual truth-table column)."""
        block = ((1 << (1 << i)) - 1) << (1 << i)
        width = 1 << (i + 1)
        while width < self.size:
            block |= block << width
            width *= 2
        return block

    def _at(self, term: str, w: int, t: int) -> int:
        return self._atoms[TERMS.index(term) * self.points + w * self.times + t]

    def _not(self, x: int) -> int:
        return self.full & ~x

    def _all(self, xs: Iterable[int]) -> int:
        out = self.full
        for x in xs:
            out &= x
        return out

    @staticmethod
    def _any(xs: Iterable[int]) -> int:
        out = 0
        for x in xs:
            out |= x
        return out

    # -- truth conditions for one individual -----------------------------------
    def subject_set(self, term: str) -> int:
        """Who falls under the subject: what is it at some actual time (Ibn Sīnā, bi-l-fiʿl)
        or what is it at some point of some world (al-Fārābī, bi-l-imkān)."""
        worlds = range(1) if self.reading == "actual" else range(self.worlds)
        return self._any(self._at(term, w, t) for w in worlds for t in range(self.times))

    def _simple_uncached(self, s: str, p: str, modality: str, affirmative: bool) -> int:
        W, T = range(self.worlds), range(self.times)
        modality, designated = split_time(modality)
        if designated >= self.times:
            raise ValueError("designated time lies outside the frame")

        def P(w: int, t: int) -> int:
            x = self._at(p, w, t)
            return x if affirmative else self._not(x)

        def S(w: int, t: int) -> int:
            return self._at(s, w, t)

        def implies(a: int, b: int) -> int:
            return self._not(a) | b

        if modality == "daruriyya_mutlaqa":   # in every world, at every time
            return self._all(P(w, t) for w in W for t in T)
        if modality == "daima_mutlaqa":       # at every actual time
            return self._all(P(0, t) for t in T)
        if modality == "mashruta_amma":       # necessary while it is S
            during = self._all(implies(S(0, t), P(w, t)) for w in W for t in T)
            if self.wasf == "ma_dama":
                return during
            return self._all(implies(S(w, t), P(w, t)) for w in W for t in T)
        if modality == "urfiyya_amma":        # always while it is S
            return self._all(implies(S(0, t), P(0, t)) for t in T)
        if modality == "waqtiyya_mutlaqa":    # necessary at the designated time
            return self._all(P(w, designated) for w in W)
        if modality == "muntashira_mutlaqa":  # necessary at some time
            return self._any(self._all(P(w, t) for w in W) for t in T)
        if modality == "mutlaqa_amma":        # at some actual time
            return self._any(P(0, t) for t in T)
        if modality == "mumkina_amma":        # at some point of some world
            return self._any(P(w, t) for w in W for t in T)
        if modality == "hiniyya_mutlaqa":     # at some time while it is S
            return self._any(S(0, t) & P(0, t) for t in T)
        if modality == "hiniyya_mumkina":     # possible at some time while it is S
            if self.wasf == "ma_dama":
                return self._any(S(0, t) & P(w, t) for w in W for t in T)
            return self._any(S(w, t) & P(w, t) for w in W for t in T)
        if modality == "waqtiyya_mumkina":    # possible at the designated time
            return self._any(P(w, designated) for w in W)
        if modality == "daima_mumkina":       # possible at every time
            return self._all(self._any(P(w, t) for w in W) for t in T)
        raise ValueError(f"Unknown modality: {modality}")

    # -- whole propositions -----------------------------------------------------
    def _alternatives_uncached(self, prop: Prop) -> tuple[Alternative, ...]:
        """The proposition as a disjunction of (every, some) conditions."""
        s, p, form, modality = prop
        subj = self.subject_set(s)
        none = self._not(subj)
        if modality == PARTIAL_LA_DAIMA:
            if form != "E":
                raise ValueError(f"{PARTIAL_LA_DAIMA} is defined for E propositions only")
            every = none | self._simple(s, p, "urfiyya_amma", False)
            return (((every,), (subj & self._simple(s, p, "mutlaqa_amma", True),)),)
        aff = is_affirmative(form)
        name, _, at = modality.partition("@")
        if name in COMPOUNDS:
            base, restriction = COMPOUNDS[name]
            if at:
                base += "@" + at
            both = self._simple(s, p, base, aff) & self._simple(s, p, restriction, not aff)
            # One of the two parts is affirmative, so the subject must exist either way.
            if is_universal(form):
                return (((none | both,), (subj,)),)
            return (((), (subj & both,)),)
        holds = self._simple(s, p, modality, aff)
        if form == "A":
            return (((none | holds,), (subj,)),)
        if form == "E":
            return (((none | holds,), ()),)
        if form == "I":
            return (((), (subj & holds,)),)
        # A simple negative is also true when nothing falls under the subject.
        return (((), (subj & holds,)), ((none,), ()))

    def _denials_uncached(self, prop: Prop) -> tuple[Alternative, ...]:
        """The denial of the proposition, again as a disjunction of (every, some)."""
        per_alternative = []
        for every, some in self._alternatives(prop):
            broken = [((), (self._not(x),)) for x in every]
            broken += [((self._not(x),), ()) for x in some]
            per_alternative.append(broken)
        out = []
        for combo in product(*per_alternative):
            out.append((
                tuple(x for every, _ in combo for x in every),
                tuple(x for _, some in combo for x in some),
            ))
        return tuple(out)

    def complement(self, a: str, b: str) -> int:
        """Profiles in which term `a` is exactly non-`b` at every point (for contraposition)."""
        return self._all(
            self._at(a, w, t) ^ self._at(b, w, t)
            for w in range(self.worlds) for t in range(self.times)
        )

    def _witnesses(self, parts: Sequence[Alternative], given: int | None = None) -> list[int] | None:
        """Profiles meeting all the conditions together, or None if they clash."""
        allowed = self._all(x for every, _ in parts for x in every)
        if given is not None:
            allowed &= given
        if not allowed:
            return None
        chosen: list[int] = []
        for _, some in parts:
            for need in some:
                hit = allowed & need
                if not hit:
                    return None
                chosen.append(hit)
        return chosen or [allowed]

    # -- questions one can ask --------------------------------------------------
    def countermodel(
        self, premises: Sequence[Prop], conclusion: Prop, *, given: int | None = None
    ) -> dict[str, Any] | None:
        """A model where all premises hold and the conclusion fails, or None."""
        for combo in product(*(self._alternatives(p) for p in premises), self._denials(conclusion)):
            hits = self._witnesses(combo, given)
            if hits is not None:
                return self._describe([(h & -h).bit_length() - 1 for h in hits], premises, conclusion)
        return None

    def valid(self, premises: Sequence[Prop], conclusion: Prop, *, given: int | None = None) -> bool:
        return not any(
            self._witnesses(combo, given) is not None
            for combo in product(*(self._alternatives(p) for p in premises), self._denials(conclusion))
        )

    def consistent(self, premises: Sequence[Prop]) -> bool:
        return any(
            self._witnesses(combo) is not None
            for combo in product(*(self._alternatives(p) for p in premises))
        )

    def valid_conclusions(
        self, premises: Sequence[Prop], subject: str, predicate: str, modalities: Iterable[str] = ALL_MODALITIES
    ) -> list[tuple[str, str]]:
        """Every (form, modality) that follows; empty also when the premises clash."""
        live = [c for c in product(*(self._alternatives(p) for p in premises)) if self._witnesses(c) is not None]
        if not live:
            return []
        out = []
        for form in FORMS:
            for modality in modalities:
                if modality == PARTIAL_LA_DAIMA and form != "E":
                    continue
                denials = self._denials((subject, predicate, form, modality))
                if not any(self._witnesses((*c, d)) is not None for c in live for d in denials):
                    out.append((form, modality))
        return out

    def strongest(self, conclusions: Iterable[tuple[str, str]], subject: str = "S", predicate: str = "P") -> list[tuple[str, str]]:
        """Keep only conclusions that no other listed conclusion already contains."""
        cs = list(conclusions)
        keep = []
        for c in cs:
            weaker = False
            for d in cs:
                if d != c and self._entails(d, c, subject, predicate):
                    if not self._entails(c, d, subject, predicate) or cs.index(d) < cs.index(c):
                        weaker = True
                        break
            if not weaker:
                keep.append(c)
        return keep

    def _entails(self, a: tuple[str, str], b: tuple[str, str], s: str, p: str) -> bool:
        key = (a, b, s, p)
        cache = self.__dict__.setdefault("_entail_cache", {})
        if key not in cache:
            cache[key] = self.valid([(s, p, *a)], (s, p, *b))
        return cache[key]

    def modality_entails(self, stronger: str, weaker: str) -> bool:
        """Does the first modality contain the second for every form (same terms)?"""
        forms = "E" if PARTIAL_LA_DAIMA in (stronger, weaker) else FORMS
        return all(self.valid([("S", "P", f, stronger)], ("S", "P", f, weaker)) for f in forms)

    def contradictory(self, a: Prop, b: Prop) -> bool:
        """Exactly one of the two is true in every model."""
        never_both = not self.consistent([a, b])
        never_neither = not any(
            self._witnesses(c) is not None for c in product(self._denials(a), self._denials(b))
        )
        return never_both and never_neither

    def mood(self, figure: int, minor_form: str, minor_modality: str, major_form: str, major_modality: str) -> list[Prop]:
        (s1, p1), (s2, p2) = FIGURE_TERMS[figure]
        return [(s1, p1, minor_form, minor_modality), (s2, p2, major_form, major_modality)]

    # -- readable countermodels ---------------------------------------------------
    def _describe(self, profiles: list[int], premises: Sequence[Prop], conclusion: Prop) -> dict[str, Any]:
        used = {t for s, p, _, _ in [*premises, conclusion] for t in (s, p)}
        individuals = []
        for i, prof in enumerate(dict.fromkeys(profiles)):
            is_at = {
                term: [
                    {"world": w, "time": t}
                    for w in range(self.worlds) for t in range(self.times)
                    if (prof >> (TERMS.index(term) * self.points + w * self.times + t)) & 1
                ]
                for term in TERMS if term in used
            }
            individuals.append({"name": f"d{i + 1}", "is": is_at})
        return {
            "worlds": self.worlds,
            "times": self.times,
            "actual_world": 0,
            "designated_time": 0,
            "reading": self.reading,
            "individuals": individuals,
        }
