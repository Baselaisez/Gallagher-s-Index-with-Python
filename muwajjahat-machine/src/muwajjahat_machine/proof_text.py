"""Writes a proof from `universal_proof` as numbered lines in Turkish and English."""

from __future__ import annotations

from typing import Any

from .universal_proof import ACTUAL, Closed, Fact, Formula, Prop, _neg, prove

SOURCES = {
    "minor": ("suğrâ", "minor premise"), "major": ("kübrâ", "major premise"), "premise": ("öncül", "premise"),
    "denial": ("netîce yanlış farz edildiği için", "because the conclusion is supposed false"), "given": ("verilen", "given"),
}
_QUIET = {"instance", "part", "time", "world"}


def _claim(lit: Formula, how: dict[str, str], lang: str, *, cond: bool = False, subject: bool = True, then: bool = False) -> str:
    """One atomic statement. `how` says for a bound variable whether it runs over all or some."""
    _, term, w, t, yes = lit
    if lang == "en":
        world = {"all": "in every world" if yes else "in any world", "some": "in some world", "same": "there"}.get(how.get(w, ""), f"in world {w}")
        time = {"all": "at every time" if yes else "at any time", "some": "at some time", "same": "at that time"}.get(how.get(t, ""), f"at {t}")
        real = w == ACTUAL
        if not yes and subject and how.get(t) == "some":  # "is not P at some time" could be heard as "never P"
            at = time if real or how.get(w) != "some" else f"{time} and {world}"
            tail = "" if real or how.get(w) == "some" else f" {world}"
            return f"{at} d is not {'actually ' if real else ''}“{term}”{tail}"
        words = [("d is" if subject else "it is") if yes else ("d is not" if subject else "it is not")]
        words += ["actually"] if real else []
        words += [f"“{term}”", time] + ([] if real else [world])
        return " ".join(words)
    world = "fiilen" if w == ACTUAL else {"all": "her âlemde" if yes else "hiçbir âlemde", "some": "bir âlemde", "same": "orada"}.get(how.get(w, ""), f"{w} âleminde")
    time = {"all": "her vakit" if yes else "hiçbir vakit", "some": "bir vakit", "same": "o vakit"}.get(how.get(t, ""), f"{t} vaktinde")
    verb = ("olursa" if yes else "olmazsa") if cond else ("olur" if yes else "olmaz")
    return " ".join((["d"] if subject else []) + [time, world, f"“{term}”", verb])


def _prefix(f: Formula) -> tuple[dict[str, str], Formula]:
    how: dict[str, str] = {}
    while f[0] in ("all", "some"):
        how[f[2]] = f[0]
        f = f[3]
    return how, f


def _if_side(f: Formula) -> bool:
    """`never S` on the left of an `or` reads better as "if it is ever S"."""
    how, body = _prefix(f)
    return body[0] == "lit" and not body[4] and set(how.values()) <= {"all"}


def phrase(f: Formula, lang: str, cond: bool = False) -> str:
    """The formula in words. `cond` asks for the form that stands after "if"."""
    en = lang == "en"
    how, body = _prefix(f)
    kinds = set(how.values())
    if body[0] == "lit":
        if len(kinds) < 2:
            return _claim(body, how, lang, cond=cond)
        if how["t"] == "some":  # some time, every world
            inner = _claim(body, {"w": "all", "t": "same"}, lang)
            return f"there is a time such that {inner}" if en else f"öyle bir vakit vardır ki {inner}"
        inner = _claim(body, {"w": "same", "t": "same"}, lang)
        return f"for every time there is a world such that {inner}" if en else f"her vakit için öyle bir âlem vardır ki {inner}"
    if body[0] == "or" and body[1][0] == body[2][0] == "lit" and not body[1][4] and kinds <= {"all"}:
        a, b = _neg(body[1]), body[2]
        both_worlds = a[2] == b[2] == "w"
        rest = {"t": "same", "w": "same" if both_worlds else "all"}
        first = _claim(a, {"t": "some", "w": "some"}, lang, cond=True)
        second = _claim(b, rest, lang, subject=False)
        if "t" in how:
            if en:
                where = "in any world" if both_worlds else "actually"
                return f"whenever d is {where} “{a[1]}”, {second}" if not both_worlds else f"whenever and in whichever world d is “{a[1]}”, {second}"
            return f"d ne vakit {'ve hangi âlemde' if both_worlds else 'fiilen'} “{a[1]}” olursa, {second}"
        return f"if {first}, {second}" if en else f"eğer {first}, {second}"
    if body[0] == "and" and body[1][0] == body[2][0] == "lit" and how and kinds <= {"some"}:
        a, b = body[1], body[2]
        both_worlds = a[2] == b[2] == "w"
        first = _claim(a, how, lang)
        second = _claim(b, {"t": "same", "w": "same" if both_worlds else "some"}, lang, subject=False)
        return f"{first}, and {second}" if en else f"{first} ve {second}"
    if how:
        raise ValueError(f"no wording for {f}")
    if body[0] == "and":
        return f"{phrase(body[1], lang)}; and {phrase(body[2], lang)}" if en else f"{phrase(body[1], lang)}; ayrıca {phrase(body[2], lang)}"
    if _if_side(body[1]):
        a, b = phrase(_neg(body[1]), lang, True), phrase(body[2], lang)
        return f"if {a}, then {b}" if en else f"eğer {a}, {b}"
    a, b = phrase(body[1], lang), phrase(body[2], lang)
    return f"either {a}, or {b}" if en else f"ya {a}, ya da {b}"


def _rename(f: Formula, names: dict[str, str]) -> Formula:
    if f[0] == "lit":
        return ("lit", f[1], names.get(f[2], f[2]), names.get(f[3], f[3]), f[4])
    if f[0] in ("and", "or"):
        return (f[0], _rename(f[1], names), _rename(f[2], names))
    return (*f[:3], _rename(f[3], names))


class _Writer:
    def __init__(self, proof: Closed) -> None:
        self.lines: list[dict[str, Any]] = []
        self.number: dict[int, int] = {}
        self.names: dict[str, str] = {}
        self.facts: dict[int, Fact] = {}
        self.uses: dict[int, int] = {}
        self._gather(proof)
        for f in self.facts.values():
            for p in (*f.parents, *((f.point_from,) if f.point_from else ())):
                self.uses[id(p)] = self.uses.get(id(p), 0) + 1
        self._tree(proof, 0)

    def _gather(self, c: Closed) -> None:
        heads = list(c.clash or ()) + ([c.split] if c.split else []) + [a for a, _ in c.sides]
        for h in heads:
            self.uses[id(h)] = self.uses.get(id(h), 0) + 2  # a line that is referred to by number is always written
        while heads:
            f = heads.pop()
            if id(f) not in self.facts:
                self.facts[id(f)] = f
                heads += [*f.parents, *((f.point_from,) if f.point_from else ())]
        for _, sub in c.sides:
            self._gather(sub)

    def _merged(self, f: Fact) -> bool:
        """A step a reader does not need to see alone: its single use is another small step."""
        return f.rule in _QUIET and self.uses.get(id(f), 0) == 1 and any(
            g.rule in _QUIET and g.parents and g.parents[0] is f for g in self.facts.values())

    def _add(self, depth: int, text: tuple[str, str], why: tuple[str, str], end: bool = False) -> int:
        n = len(self.lines) + 1
        text = tuple(x[0].upper() + x[1:] + ("" if x.endswith(".") else ".") if not x.startswith("d ") else x + "." for x in text)
        self.lines.append({"n": n, "depth": depth, "text": {"tr": text[0], "en": text[1]}, "why": {"tr": why[0], "en": why[1]}, "end": end})
        return n

    def _name(self, raw: str) -> str:
        if raw == ACTUAL or raw.startswith("t0"):
            return raw
        if raw not in self.names:
            self.names[raw] = f"{raw[0]}{sum(n[0] == raw[0] for n in self.names.values()) + 1}"
        return self.names[raw]

    def _write(self, f: Fact, depth: int) -> None:
        root, steps = f, [f]
        while root.rule in _QUIET and self._merged(root.parents[0]):
            root = root.parents[0]
            steps.insert(0, root)
        named = [self._name(x.note) for x in steps if x.rule in ("time", "world")]
        applied = [self._name(x.note) for x in steps if x.rule == "instance" and x.note != ACTUAL]
        text = tuple(phrase(_rename(f.formula, self.names), lang) for lang in ("tr", "en"))
        if f.rule == "given":
            why = SOURCES[f.source]
        elif f.rule == "rest":
            a, b = sorted(self.number[id(p)] for p in f.parents)
            why = (f"{a} ve {b}", f"{a} and {b}")
        else:
            n = self.number[id(root.parents[0])]
            tr, en = str(n), str(n)
            if named:
                tr, en = f"{tr}; ona {', '.join(named)} diyelim", f"{en}; call it {', '.join(named)}"
            if applied:
                tr, en = f"{tr}, {', '.join(applied)} için", f"{en}, for {', '.join(applied)}"
            why = (tr, en)
        self.number[id(f)] = self._add(depth, text, why)  # type: ignore[arg-type]

    def _tree(self, c: Closed, depth: int) -> None:
        wanted = c.used
        limit = c.sides[0][0].serial if c.sides else None
        for f in sorted((self.facts[i] for i in wanted if i in self.facts), key=lambda f: f.serial):
            if f.rule != "split" and id(f) not in self.number and (limit is None or f.serial < limit) and not self._merged(f):
                self._write(f, depth)
        if c.clash:
            a, b = sorted(self.number[id(f)] for f in c.clash)
            self._add(depth, ("Bu bir çelişkidir.", "This is a contradiction."), (f"{a} ve {b}", f"{a} and {b}"), end=True)
            return
        assert c.split is not None
        n = self.number[id(c.split)]
        for i, (assumed, sub) in enumerate(c.sides, 1):
            before, names = dict(self.number), dict(self.names)
            text = tuple(phrase(_rename(assumed.formula, self.names), lang) for lang in ("tr", "en"))
            self.number[id(assumed)] = self._add(depth + 1, text, (f"{n}, {i}. ihtimâl", f"{n}, case {i}"))  # type: ignore[arg-type]
            self._tree(sub, depth + 1)
            self.number, self.names = before, names  # nothing derived inside one case may be used in the next


def written_proof(premises: list[Prop], conclusion: Prop, *, reading: str = "actual", wasf: str = "ma_dama") -> dict[str, Any] | None:
    """The whole proof by contradiction, or None if the inference does not hold in every model."""
    found = prove(premises, conclusion, reading=reading, wasf=wasf)
    if found is None:
        return None
    cases = []
    for lines in (_Writer(c).lines for c in found):
        if lines not in cases:
            cases.append(lines)
    return {"cases": cases, "reading": reading, "wasf": wasf}
