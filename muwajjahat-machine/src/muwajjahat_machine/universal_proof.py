"""Proofs that hold for every number of worlds, times and individuals.

`independent_check` searches small frames. A countermodel it finds is final, but "valid" there only means
that no countermodel exists on the frames searched. This module closes that gap. It assumes the premises
and the denial of the conclusion, and derives a contradiction (burhān al-khulf) without fixing any size.

Why the search always ends
--------------------------
Write a proposition out and its quantifiers run: individual, then time, then world. A "some time" never
stands under "every world" or under "every time"; only a "some world" can stand under "every time". So new
times come only from a fixed list of conditions, new worlds only from those and from finitely many times,
and no condition ever asks for a further individual. After finitely many steps nothing new can be added:
either every branch has closed, which is a proof, or an open branch is itself a finite countermodel.

Individuals can be treated one at a time. The conditions "every S ..." speak of each individual alone, and
two models with different frames can be put on one larger frame by repeating worlds and times, which changes
no "some" and no "every".

The truth-conditions are written out again here, as formulas, rather than imported: the two modules then
check each other.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from functools import lru_cache
from itertools import count, product
from typing import Any

Prop = tuple[str, str, str, str]  # subject term, predicate term, form, modality
# Formulas about one individual, in negation normal form:
#   ("lit", term, world, time, positive) ("and", a, b) ("or", a, b)
#   ("all"|"some", "w"|"t", variable, body)
Formula = tuple[Any, ...]

ACTUAL, NOW = "w0", "t0"
RESTRICTED = {
    "mashruta_khassa": ("mashruta_amma", "mutlaqa_amma"), "urfiyya_khassa": ("urfiyya_amma", "mutlaqa_amma"),
    "wujudiyya_la_daruriyya": ("mutlaqa_amma", "mumkina_amma"), "wujudiyya_la_daima": ("mutlaqa_amma", "mutlaqa_amma"),
    "waqtiyya": ("waqtiyya_mutlaqa", "mutlaqa_amma"), "muntashira": ("muntashira_mutlaqa", "mutlaqa_amma"),
    "mumkina_khassa": ("mumkina_amma", "mumkina_amma"), "hiniyya_la_daima": ("hiniyya_mutlaqa", "mutlaqa_amma"),
}
PARTIAL = "urfiyya_la_daima_fil_bad"
MODES = ("daruriyya_mutlaqa", "daima_mutlaqa", "mashruta_amma", "urfiyya_amma", "waqtiyya_mutlaqa", "muntashira_mutlaqa", "mutlaqa_amma",
         "mumkina_amma", "hiniyya_mutlaqa", "hiniyya_mumkina", "waqtiyya_mumkina", "daima_mumkina", *RESTRICTED, PARTIAL)


def _neg(f: Formula) -> Formula:
    k = f[0]
    if k == "lit":
        return (*f[:4], not f[4])
    if k in ("and", "or"):
        return ("or" if k == "and" else "and", _neg(f[1]), _neg(f[2]))
    return ("some" if k == "all" else "all", f[1], f[2], _neg(f[3]))


def _subject(s: str, reading: str) -> Formula:
    if reading == "actual":
        return ("some", "t", "t", ("lit", s, ACTUAL, "t", True))
    return ("some", "t", "t", ("some", "w", "w", ("lit", s, "w", "t", True)))


def _simple(s: str, p: str, modality: str, yes: bool, wasf: str) -> Formula:
    modality, _, at = modality.partition("@")
    designated = f"t0{chr(39) * int(at)}" if at and int(at) else NOW

    def P(w: str, t: str) -> Formula:
        return ("lit", p, w, t, yes)

    def always(body: Formula) -> Formula:
        return ("all", "t", "t", body)

    def once(body: Formula) -> Formula:
        return ("some", "t", "t", body)

    def must(body: Formula) -> Formula:
        return ("all", "w", "w", body)

    def may(body: Formula) -> Formula:
        return ("some", "w", "w", body)

    S0 = ("lit", s, ACTUAL, "t", True)
    Sw = S0 if wasf == "ma_dama" else ("lit", s, "w", "t", True)
    table = {
        "daruriyya_mutlaqa": lambda: always(must(P("w", "t"))),
        "daima_mutlaqa": lambda: always(P(ACTUAL, "t")),
        "mashruta_amma": lambda: always(must(("or", _neg(Sw), P("w", "t")))),
        "urfiyya_amma": lambda: always(("or", _neg(S0), P(ACTUAL, "t"))),
        "waqtiyya_mutlaqa": lambda: must(P("w", designated)),
        "muntashira_mutlaqa": lambda: once(must(P("w", "t"))),
        "mutlaqa_amma": lambda: once(P(ACTUAL, "t")),
        "mumkina_amma": lambda: once(may(P("w", "t"))),
        "hiniyya_mutlaqa": lambda: once(("and", S0, P(ACTUAL, "t"))),
        "hiniyya_mumkina": lambda: once(may(("and", Sw, P("w", "t")))),
        "waqtiyya_mumkina": lambda: may(P("w", designated)),
        "daima_mumkina": lambda: always(may(P("w", "t"))),
    }
    return table[modality]()


# A proposition is a list of alternatives; each is (conditions on every individual, conditions some individual meets).
Alternative = tuple[tuple[Formula, ...], tuple[Formula, ...]]


@lru_cache(maxsize=None)
def _alternatives(prop: Prop, reading: str, wasf: str) -> tuple[Alternative, ...]:
    s, p, form, modality = prop
    subj, yes = _subject(s, reading), form in "AI"
    none = _neg(subj)
    if modality == PARTIAL:
        if form != "E":
            raise ValueError(f"{PARTIAL} is defined for E propositions only")
        return (((("or", none, _simple(s, p, "urfiyya_amma", False, wasf)),), (("and", subj, _simple(s, p, "mutlaqa_amma", True, wasf)),)),)
    name, _, at = modality.partition("@")
    if name in RESTRICTED:
        base, rest = RESTRICTED[name]
        holds: Formula = ("and", _simple(s, p, base + (f"@{at}" if at else ""), yes, wasf), _simple(s, p, rest, not yes, wasf))
        needs_subject = True
    else:
        holds, needs_subject = _simple(s, p, modality, yes, wasf), yes
    if form in "AE":
        return (((("or", none, holds),), (subj,) if needs_subject else ()),)
    out: list[Alternative] = [((), (("and", subj, holds),))]
    if not needs_subject:
        out.append(((none,), ()))
    return tuple(out)


@lru_cache(maxsize=None)
def _denials(prop: Prop, reading: str, wasf: str) -> tuple[Alternative, ...]:
    broken = [[((), (_neg(x),)) for x in every] + [((_neg(x),), ()) for x in some] for every, some in _alternatives(prop, reading, wasf)]
    return tuple((tuple(x for e, _ in c for x in e), tuple(x for _, s in c for x in s)) for c in product(*broken))


# -- the search for a contradiction about one individual ----------------------------------------------------

@dataclass(eq=False)
class Fact:
    """One line of a proof."""
    formula: Formula
    rule: str                       # given | split | time | world | instance | part | rest
    parents: tuple["Fact", ...] = ()
    source: str = ""                # for `given`: minor | major | premise | denial
    note: str = ""
    point_from: "Fact | None" = None  # for `instance`: the line that introduced the point used
    serial: int = field(default_factory=count().__next__)


@dataclass(eq=False)
class Closed:
    """A finished proof: two clashing lines, or a split both of whose sides are finished."""
    clash: tuple[Fact, Fact] | None = None
    split: Fact | None = None
    sides: tuple[tuple[Fact, "Closed"], ...] = ()
    used: frozenset[int] = frozenset()


def _put(f: Formula, var: str, value: str) -> Formula:
    k = f[0]
    if k == "lit":
        return ("lit", f[1], value if f[2] == var else f[2], value if f[3] == var else f[3], f[4])
    if k in ("and", "or"):
        return (k, _put(f[1], var, value), _put(f[2], var, value))
    return f if f[2] == var else (k, f[1], f[2], _put(f[3], var, value))


@dataclass
class _Branch:
    literals: dict[tuple[str, str, str], Fact] = field(default_factory=dict)
    seen: dict[Formula, Fact] = field(default_factory=dict)
    alls: list[Fact] = field(default_factory=list)
    ors: list[Fact] = field(default_factory=list)
    points: dict[str, list[str]] = field(default_factory=lambda: {"t": [NOW], "w": [ACTUAL]})
    done: set[tuple[int, str]] = field(default_factory=set)
    born: dict[str, Fact] = field(default_factory=dict)

    def copy(self) -> "_Branch":
        return _Branch(dict(self.literals), dict(self.seen), list(self.alls), list(self.ors),
                       {k: list(v) for k, v in self.points.items()}, set(self.done), dict(self.born))


def _ancestors(*facts: Fact) -> frozenset[int]:
    out: set[int] = set()
    todo = list(facts)
    while todo:
        f = todo.pop()
        if id(f) not in out:
            out.add(id(f))
            todo.extend(f.parents)
            if f.point_from is not None:
                todo.append(f.point_from)
    return frozenset(out)


def _search(b: _Branch, queue: list[Fact]) -> Closed | _Branch:
    """A closed proof, or the open branch, which describes a countermodel."""
    while True:
        while queue:
            f = queue.pop()
            g = f.formula
            if g in b.seen:
                continue
            b.seen[g] = f
            kind = g[0]
            if kind == "lit":
                key = g[1:4]
                old = b.literals.get(key)
                if old is not None:  # the same literal would have been in `seen`, so this one is its opposite
                    return Closed(clash=(old, f), used=_ancestors(old, f))
                b.literals[key] = f
            elif kind == "and":
                queue += [Fact(g[2], "part", (f,)), Fact(g[1], "part", (f,))]
            elif kind == "or":
                b.ors.append(f)
            elif kind == "all":
                b.alls.append(f)
            else:
                name = f"{g[1]}{len(b.points[g[1]])}"
                b.points[g[1]].append(name)
                b.born[name] = Fact(_put(g[3], g[2], name), "time" if g[1] == "t" else "world", (f,), note=name)
                queue.append(b.born[name])
        # Cheap steps first: a disjunction with a refuted side leaves the other side.
        for f in list(b.ors):
            left, right = f.formula[1], f.formula[2]
            if left in b.seen or right in b.seen:
                b.ors.remove(f)
                continue
            for side, other in ((left, right), (right, left)):
                against = b.seen.get(_neg(side))
                if against is not None:
                    b.ors.remove(f)
                    queue.append(Fact(other, "rest", (f, against)))
                    break
            if queue:
                break
        if queue:
            continue
        for f in b.alls:
            sort = f.formula[1]
            for point in b.points[sort]:
                if (id(f), point) not in b.done:
                    b.done.add((id(f), point))
                    queue.append(Fact(_put(f.formula[3], f.formula[2], point), "instance", (f,), note=point, point_from=b.born.get(point)))
                    break
            if queue:
                break
        if queue:
            continue
        if not b.ors:
            return b
        f = b.ors.pop(0)
        sides = []
        for g in f.formula[1:3]:
            assumed = Fact(g, "split", (f,))
            found = _search(b.copy(), [assumed])
            if isinstance(found, _Branch):
                return found
            if id(assumed) not in found.used:  # the case was not needed
                return found
            sides.append((assumed, found))
        used = frozenset().union(*(s.used for _, s in sides), _ancestors(f))
        return Closed(split=f, sides=tuple(sides), used=used)


def _refute(conditions: Sequence[tuple[Formula, str]], times: Sequence[str]) -> Closed | _Branch:
    b = _Branch()
    b.points["t"] += [t for t in times if t != NOW]
    return _search(b, [Fact(f, "given", source=src) for f, src in reversed(conditions)])


# -- questions one can ask ----------------------------------------------------------------------------------

def _designated(props: Sequence[Prop]) -> list[str]:
    return sorted({f"t0{chr(39) * int(m.partition('@')[2])}" for *_, m in props if int(m.partition("@")[2] or 0)})


def complement(a: str, b: str) -> Formula:
    """Term `a` is exactly non-`b`, in every world at every time. For contraposition; pass it as `given`."""
    x, y = ("lit", a, "w", "t", True), ("lit", b, "w", "t", True)
    return ("all", "t", "t", ("all", "w", "w", ("and", ("or", _neg(x), _neg(y)), ("or", x, y))))


def _cases(premises: Sequence[Prop], conclusion: Prop | None, reading: str, wasf: str, given: Sequence[Formula], either: Sequence[Prop] = ()):
    names = ("minor", "major") if len(premises) == 2 else tuple("premise" for _ in premises)
    parts = [[(a, n) for a in _alternatives(p, reading, wasf)] for p, n in zip(premises, names)]
    for c in (*([conclusion] if conclusion else []), *either):
        parts.append([(a, "denial") for a in _denials(c, reading, wasf)])
    for combo in product(*parts):
        every = [(f, n) for (e, _), n in combo for f in e] + [(f, "given") for f in given]
        yield every, [(f, n) for (_, s), n in combo for f in s]


def prove(premises: Sequence[Prop], conclusion: Prop | None, *, reading: str = "actual", wasf: str = "ma_dama",
          given: Sequence[Formula] = (), either: Sequence[Prop] = ()) -> list[Closed] | None:
    """One refutation per case if the inference holds in every model of every size, else None.

    With `conclusion=None` this asks whether the premises clash. `either` lists further conclusions, of
    which it is enough that one holds.
    """
    times, proofs = _designated([*premises, *([conclusion] if conclusion else []), *either]), []
    for every, some in _cases(premises, conclusion, reading, wasf, given, either):
        for need in some or [None]:
            found = _refute(([need] if need else []) + every, times)
            if isinstance(found, Closed):
                proofs.append(found)
                break
        else:
            return None  # every "some" of this case can be met: a countermodel exists
    return proofs


def valid_everywhere(premises: Sequence[Prop], conclusion: Prop, *, reading: str = "actual", wasf: str = "ma_dama") -> bool:
    return prove(premises, conclusion, reading=reading, wasf=wasf) is not None


def countermodel_size(premises: Sequence[Prop], conclusion: Prop, *, reading: str = "actual", wasf: str = "ma_dama") -> tuple[int, int] | None:
    """(worlds, times) of the countermodel the search leaves open, or None if there is none. Not always the smallest."""
    times = _designated([*premises, conclusion])
    for every, some in _cases(premises, conclusion, reading, wasf, ()):
        size = [1, 1]
        for need in some or [None]:
            found = _refute(([need] if need else []) + every, times)
            if isinstance(found, Closed):
                break
            size = [max(size[0], len(found.points["w"])), max(size[1], len(found.points["t"]))]
        else:
            return size[0], size[1]
    return None


@lru_cache(maxsize=200_000)
def _proved(premises: tuple[Prop, ...], conclusion: Prop, reading: str, wasf: str) -> bool:
    return prove(premises, conclusion, reading=reading, wasf=wasf) is not None


class EverySize:
    """Answers the questions `IndependentChecker` answers, but for models of every size."""

    def __init__(self, reading: str = "actual", wasf: str = "ma_dama") -> None:
        self.reading, self.wasf = reading, wasf

    def valid(self, premises: Sequence[Prop], conclusion: Prop) -> bool:
        return _proved(tuple(premises), conclusion, self.reading, self.wasf)

    def consistent(self, premises: Sequence[Prop]) -> bool:
        return prove(premises, None, reading=self.reading, wasf=self.wasf) is None

    def contradictory(self, a: Prop, b: Prop) -> bool:
        kw = {"reading": self.reading, "wasf": self.wasf}
        return prove([a, b], None, **kw) is not None and prove([], a, either=[b], **kw) is not None

    def valid_conclusions(self, premises: Sequence[Prop], subject: str, predicate: str) -> list[tuple[str, str]]:
        """Every (form, modality) that follows. Nothing is listed if the premises clash."""
        if not self.consistent(premises):
            return []
        return [(f, m) for f in "AEIO" for m in MODES if (m != PARTIAL or f == "E") and self.valid(premises, (subject, predicate, f, m))]

    def strongest(self, found: Sequence[tuple[str, str]], subject: str = "S", predicate: str = "P") -> list[tuple[str, str]]:
        def contains(a: tuple[str, str], b: tuple[str, str]) -> bool:
            return self.valid([(subject, predicate, *a)], (subject, predicate, *b))

        return [c for i, c in enumerate(found)
                if not any(d != c and contains(d, c) and (not contains(c, d) or j < i) for j, d in enumerate(found))]


# -- the same question for an outside prover ----------------------------------------------------------------

def _smt(f: Formula, i: str) -> str:
    k = f[0]
    if k == "lit":
        atom = f"({f[1]} {i} {f[2]} {f[3]})".replace("'", "x")
        return atom if f[4] else f"(not {atom})"
    if k in ("and", "or"):
        return f"({k} {_smt(f[1], i)} {_smt(f[2], i)})"
    return f"({'forall' if k == 'all' else 'exists'} (({f[2]} {'World' if f[1] == 'w' else 'Time'})) {_smt(f[3], i)})"


def smtlib(premises: Sequence[Prop], conclusion: Prop, *, reading: str = "actual", wasf: str = "ma_dama") -> str:
    """The premises and the denial of the conclusion in SMT-LIB 2, for Z3, cvc5 and others. `unsat` means valid."""
    def whole(prop: Prop) -> str:
        alts = []
        for every, some in _alternatives(prop, reading, wasf):
            parts = [f"(forall ((x Thing)) {_smt(f, 'x')})" for f in every] + [f"(exists ((x Thing)) {_smt(f, 'x')})" for f in some]
            alts.append(parts[0] if len(parts) == 1 else f"(and {' '.join(parts)})")
        return alts[0] if len(alts) == 1 else f"(or {' '.join(alts)})"

    terms = sorted({t for p in (*premises, conclusion) for t in p[:2]})
    consts = [NOW, *(t for t in _designated([*premises, conclusion]) if t != NOW)]
    return "\n".join([
        "(set-logic UF)", *(f"(declare-sort {s} 0)" for s in ("Thing", "World", "Time")), f"(declare-const {ACTUAL} World)",
        *(f"(declare-const {c} Time)".replace("'", "x") for c in consts), *(f"(declare-fun {t} (Thing World Time) Bool)" for t in terms),
        *(f"; {' '.join(p)}\n(assert {whole(p)})" for p in premises),
        f"; the denial of {' '.join(conclusion)}\n(assert (not {whole(conclusion)}))", "(check-sat)", ""])


# -- a second look at a finished proof ----------------------------------------------------------------------

def _points(f: Formula) -> set[str]:
    if f[0] == "lit":
        return {f[2], f[3]}
    if f[0] in ("and", "or"):
        return _points(f[1]) | _points(f[2])
    return _points(f[3]) - {f[2]}


def replay(proof: Closed, given: Sequence[Formula], designated: Sequence[str] = ()) -> bool:
    """Checks a proof line by line, using nothing of how it was found. False if any step does not follow."""
    allowed = set(given)

    def follows(f: Fact, assumed: list[Fact], fresh: dict[str, Fact]) -> bool:
        g = f.formula
        if f.rule == "given":
            return g in allowed
        if f.rule == "split":
            return any(f is a for a in assumed)
        if not all(follows(p, assumed, fresh) for p in f.parents):
            return False
        p = f.parents[0].formula
        if f.rule == "part":
            return p[0] == "and" and g in p[1:3]
        if f.rule == "rest":
            return p[0] == "or" and any(g == a and _neg(b) == f.parents[1].formula for a, b in (p[1:3], p[2:0:-1]))
        if f.rule == "instance":
            return p[0] == "all" and f.note[0] == p[1] and g == _put(p[3], p[2], f.note)
        if f.rule in ("time", "world"):  # a new name must be new: one line only may introduce it
            known = {ACTUAL, NOW, *designated}
            return (p[0] == "some" and f.note[0] == p[1] and g == _put(p[3], p[2], f.note) and f.note not in known | _points(p)
                    and fresh.setdefault(f.note, f) is f)
        return False

    def walk(c: Closed, assumed: list[Fact], fresh: dict[str, Fact]) -> bool:
        if c.clash:
            a, b = c.clash
            return a.formula == _neg(b.formula) and follows(a, assumed, fresh) and follows(b, assumed, fresh)
        if c.split is None or not follows(c.split, assumed, fresh) or c.split.formula[0] != "or":
            return False
        return [a.formula for a, _ in c.sides] == list(c.split.formula[1:3]) and all(
            a.parents == (c.split,) and walk(sub, [*assumed, a], dict(fresh)) for a, sub in c.sides)

    return walk(proof, [], {})
