"""Compare every rule of the machine with the independent checker and list every disagreement."""

from __future__ import annotations

import json
from collections import Counter
from collections.abc import Sequence
from functools import lru_cache
from itertools import product
from pathlib import Path
from typing import Any

from .immediate import ImmediateInferenceEngine
from .independent_check import (
    ALL_MODALITIES, COMPOUNDS, CORE, FORMS, PARTIAL_LA_DAIMA, WASF_READINGS,
    IndependentChecker, Prop, opposite_quality,
)
from .modalities import ModalityLattice
from .propositions import Form, Proposition
from .proof_text import written_proof
from .syllogism import Figure, LogicSchool, QiyasEngine, Syllogism
from .universal_proof import EverySize, complement, prove

DEFAULT_AUDIT_PATH = Path(__file__).resolve().parents[2] / "data" / "independent_audit.json"
TIMED = frozenset({"waqtiyya_mutlaqa", "waqtiyya"})
WASFI = frozenset({"mashruta_amma", "urfiyya_amma", "mashruta_khassa", "urfiyya_khassa"})
DEFAULT_FRAMES: tuple[tuple[int, int], ...] = ((2, 2), (2, 3), (3, 2))

# al-Fārābī is reported to take the subject as possibly S; the later school as actually S.
SCHOOL_READING = {
    LogicSchool.SHAMSIYYA_GELENBEVI.value: "actual",
    LogicSchool.QUDAMA.value: "actual",
    LogicSchool.FARABI_IMKAN.value: "possible",
}


@lru_cache(maxsize=12)
def get_checker(worlds: int = 2, times: int = 2, reading: str = "actual", wasf: str = "ma_dama") -> IndependentChecker:
    return IndependentChecker(worlds, times, reading=reading, wasf=wasf)


def to_prop(p: Proposition, names: dict[str, str] | None = None) -> Prop:
    names = names or {}
    return (names.get(p.subject.name, p.subject.name), names.get(p.predicate.name, p.predicate.name),
            p.form.value, p.modality.id)


def restriction_propositions(prop: Prop) -> list[Prop]:
    """The parts a compound proposition is made of (a simple one is its own only part)."""
    s, p, form, modality = prop
    if modality not in COMPOUNDS:
        return [prop]
    base, rest = COMPOUNDS[modality]
    return [(s, p, form, base), (s, p, opposite_quality(form), rest)]


def audit_lattice(chk: IndependentChecker) -> dict[str, Any]:
    lattice = ModalityLattice()
    false, missing = [], []
    for a in ALL_MODALITIES:
        for b in ALL_MODALITIES:
            if a == b:
                continue
            claimed, real = lattice.entails(a, b), chk.modality_entails(a, b)
            if claimed and not real:
                false.append([a, b])
            elif real and not claimed:
                missing.append([a, b])
    return {"false_entailments": false, "missing_entailments": missing}


def audit_conversion(chk: IndependentChecker, school: str) -> dict[str, Any]:
    imm = ImmediateInferenceEngine(school=school)
    unsound, weaker, missed = [], [], []
    for m in ALL_MODALITIES:
        for f in FORMS:
            if m == PARTIAL_LA_DAIMA and f != "E":
                continue
            src: Prop = ("S", "P", f, m)
            res = imm.convert_simple(Proposition.make("S", "P", Form(f), m))
            found = chk.strongest(chk.valid_conclusions([src], "P", "S"), "P", "S")
            same_quality = [c for c in found if c[0] in ("AI" if f in "AI" else "EO")]
            if res.converse is None:
                if same_quality:
                    missed.append({"form": f, "modality": m, "valid": same_quality})
                continue
            got = to_prop(res.converse)
            if not chk.valid([src], got):
                unsound.append({"form": f, "modality": m, "claimed": list(got[2:]),
                                "valid": same_quality, "countermodel": chk.countermodel([src], got)})
            elif tuple(got[2:]) not in found and not any(
                chk.valid([("P", "S", *got[2:])], ("P", "S", *c)) for c in same_quality
            ):
                weaker.append({"form": f, "modality": m, "claimed": list(got[2:]), "valid": same_quality})
    return {"unsound": unsound, "weaker_than_possible": weaker, "missed": missed}


def audit_contraposition(chk: IndependentChecker, school: str) -> list[dict[str, Any]]:
    """Contraposition of the later logicians: S is P -> non-P is not S. M plays non-P."""
    imm, given = ImmediateInferenceEngine(school=school), chk.complement("M", "P")
    unsound = []
    for m in ALL_MODALITIES:
        for f in FORMS:
            if m == PARTIAL_LA_DAIMA:
                continue
            res = imm.convert_contraposition(Proposition.make("S", "P", Form(f), m), school="mutaakhkhirin")
            if res.converse is None:
                continue
            got: Prop = ("M", "S", res.converse.form.value, res.converse.modality.id)
            if not chk.valid([("S", "P", f, m)], got, given=given):
                exists: Prop = ("S", "S", "I", "mumkina_amma")
                unsound.append({"form": f, "modality": m, "claimed": list(got[2:]),
                                "sound_if_subject_exists": chk.valid([("S", "P", f, m), exists], got, given=given),
                                "countermodel": chk.countermodel([("S", "P", f, m)], got, given=given)})
    return unsound


def audit_contradiction(chk: IndependentChecker) -> list[dict[str, Any]]:
    imm, bad = ImmediateInferenceEngine(), []
    for m in ALL_MODALITIES:
        if m in COMPOUNDS or m == PARTIAL_LA_DAIMA:
            continue  # a compound's contradictory is a disjunction, not one categorical proposition
        for f in FORMS:
            src = Proposition.make("S", "P", Form(f), m)
            res = imm.contradict(src).contradictory
            if res is not None and not chk.contradictory(to_prop(src), to_prop(res)):
                bad.append({"form": f, "modality": m, "claimed": list(to_prop(res)[2:])})
    return bad


def why_sterile_but_valid(chk: IndependentChecker, premises: Sequence[Prop], valid: list[tuple[str, str]]) -> str:
    """Name the source of a conclusion the classical table does not list."""
    s, p = "S", "P"
    if all(prop[3] in TIMED for prop in premises):
        apart = [premises[0], (*premises[1][:3], premises[1][3] + "@1")]
        if not chk.valid_conclusions(apart, s, p):
            return "same_designated_time"  # follows only if both premises mean one and the same time
    parts = [restriction_propositions(p) for p in premises]
    base = [part[0] for part in parts]
    if set(chk.valid_conclusions(base, s, p)):
        return "base_parts"          # follows even without any restriction clause
    for i, choice in enumerate(parts):
        for part in choice[1:]:
            mixed = list(base)
            mixed[i] = part
            if chk.valid_conclusions(mixed, s, p):
                return "restriction_clause"  # one premise used through its lā-dawām / lā-ḍarūra
    if all(len(c) == 2 for c in parts) and chk.valid_conclusions([c[1] for c in parts], s, p):
        return "both_restriction_clauses"
    return "parts_combined"


def audit_moods(chk: IndependentChecker, school: str, *, conclusions: bool = True) -> dict[str, Any]:
    eng = QiyasEngine(school=school)
    productive = 0
    unsound, vacuous, weaker = [], [], []
    extra: Counter[tuple[int, str, str]] = Counter()
    per_figure: dict[str, dict[str, int]] = {}
    for fig in FIGURES:
        fig_prod = fig_unsound = 0
        for f1 in FORMS:
            for m1 in CORE:
                for f2 in FORMS:
                    for m2 in CORE:
                        prem = chk.mood(fig, f1, m1, f2, m2)
                        res = eng.evaluate(Syllogism(Figure(fig), *(Proposition.make(a, b, Form(f), m) for a, b, f, m in prem)))
                        key = [fig, f1, m1, f2, m2]
                        if res.is_productive and res.conclusion is not None:
                            productive += 1
                            fig_prod += 1
                            conc = to_prop(res.conclusion)
                            if not chk.consistent(prem):
                                vacuous.append(key)
                            elif not chk.valid(prem, conc):
                                fig_unsound += 1
                                unsound.append({"mood": key, "claimed": list(conc[2:]),
                                                "countermodel": chk.countermodel(prem, conc)})
                            elif conclusions:
                                best = chk.strongest(chk.valid_conclusions(prem, "S", "P"))
                                if not any(chk.valid([conc], ("S", "P", *b)) for b in best):
                                    weaker.append({"mood": key, "claimed": list(conc[2:]), "strongest": best})
                        elif conclusions:
                            found = chk.valid_conclusions(prem, "S", "P")
                            if found:
                                extra[(fig, f1 + f2, why_sterile_but_valid(chk, prem, found))] += 1
        per_figure[str(fig)] = {"productive": fig_prod, "unsound": fig_unsound}
    return {
        "school": school, "reading": chk.reading, "productive": productive,
        "sound": productive - len(unsound) - len(vacuous),
        "unsound": unsound, "clashing_premises": vacuous, "weaker_than_possible": weaker,
        "not_listed_but_valid": [
            {"figure": f, "forms": forms, "reason": why, "count": n} for (f, forms, why), n in sorted(extra.items())
        ],
        "per_figure": per_figure,
    }


FIGURES = (1, 2, 3, 4)


def _confirm_weaker(rep: dict[str, Any], frames: Sequence[tuple[int, int]], reading: str, wasf: str) -> None:
    """Drop "stronger" conclusions that a larger frame refutes, and mark the ones that turn on
    how a mashrūṭa is read ("while it is S" / "on condition that it is S")."""
    checkers = [get_checker(w, t, reading, wasf) for w, t in frames]
    other = get_checker(*frames[0], reading, next(w for w in WASF_READINGS if w != wasf))
    kept, dropped = [], 0
    for row in rep["weaker_than_possible"]:
        prem = checkers[0].mood(*row["mood"])
        conc: Prop = ("S", "P", *row["claimed"])
        best = [b for b in row["strongest"]
                if all(c.valid(prem, ("S", "P", *b)) for c in checkers)
                and not all(c.valid([conc], ("S", "P", *b)) for c in checkers)]
        if not best:
            dropped += 1
            continue
        kept.append({**row, "strongest": best, "depends_on_mashruta_reading":
                     not any(other.valid(prem, ("S", "P", *b)) for b in best)})
    rep["weaker_than_possible"] = kept
    rep["small_frame_artefacts_dropped"] = dropped


def audit_proofs(school: str) -> dict[str, Any]:
    """The same rules, for models of every size: `proved` has a proof, `refuted` a finite countermodel."""
    reading, eng, imm = SCHOOL_READING[school], QiyasEngine(school=school), ImmediateInferenceEngine(school=school)
    moods: dict[str, Counter[str]] = {w: Counter() for w in WASF_READINGS}
    chk, rules = get_checker(), []
    for fig in FIGURES:
        for f1, m1, f2, m2 in product(FORMS, CORE, FORMS, CORE):
            prem = chk.mood(fig, f1, m1, f2, m2)
            res = eng.evaluate(Syllogism(Figure(fig), *(Proposition.make(a, b, Form(f), m) for a, b, f, m in prem)))
            if res.is_productive and res.conclusion is not None:
                rules.append((prem, to_prop(res.conclusion)))
    for wasf, tally in moods.items():
        size = EverySize(reading, wasf)
        for prem, conc in rules:
            tally["clashing" if not size.consistent(prem) else "proved" if size.valid(prem, conc) else "refuted"] += 1
    out: dict[str, Any] = {"moods": {w: dict(c) for w, c in moods.items()}}
    size, others = EverySize(reading), complement("M", "P")
    for name in ("conversion", "contraposition"):
        tally = Counter()
        for m, f in product(ALL_MODALITIES, FORMS):
            if m == PARTIAL_LA_DAIMA and (f != "E" or name == "contraposition"):
                continue
            src = Proposition.make("S", "P", Form(f), m)
            res = imm.convert_simple(src) if name == "conversion" else imm.convert_contraposition(src, school="mutaakhkhirin")
            if res.converse is None:
                continue
            if name == "conversion":
                ok = size.valid([to_prop(src)], to_prop(res.converse))
            else:
                ok = prove([to_prop(src)], ("M", "S", res.converse.form.value, res.converse.modality.id), reading=reading, given=[others]) is not None
            tally["proved" if ok else "refuted"] += 1
        out[name] = dict(tally)
    return out


def run_full_audit(frames: Sequence[tuple[int, int]] = DEFAULT_FRAMES, *, wasf: str = "ma_dama") -> dict[str, Any]:
    """The published audit. A rule counts as confirmed only if no frame refutes it."""
    out: dict[str, Any] = {"wasf_reading": wasf, "frames": [list(f) for f in frames], "schools": {}}
    main = get_checker(*frames[0], "actual", wasf)
    out["lattice"] = audit_lattice(main)
    out["contradiction"] = audit_contradiction(main)
    for school, reading in SCHOOL_READING.items():
        first = get_checker(*frames[0], reading, wasf)
        rep = audit_moods(first, school)
        _confirm_weaker(rep, frames, reading, wasf)
        rep["conversion"] = {"unsound": audit_conversion(first, school)["unsound"]}
        rep["contraposition_unsound"] = audit_contraposition(first, school)
        rep["unsound_without_wasfi"] = sum(
            1 for r in rep["unsound"] if not WASFI & {r["mood"][2], r["mood"][4]}
        )
        larger = {}
        for w, t in frames[1:]:
            chk = get_checker(w, t, reading, wasf)
            r = audit_moods(chk, school, conclusions=False)
            larger[f"{w}x{t}"] = {"unsound_moods": len(r["unsound"]), "clashing_premises": len(r["clashing_premises"]),
                                  "unsound_conversions": len(audit_conversion_soundness(chk, school))}
        rep["larger_frames"] = larger
        rep["every_size"] = audit_proofs(school)
        out["schools"][school] = rep
    return out


def audit_conversion_soundness(chk: IndependentChecker, school: str) -> list[list[str]]:
    imm, bad = ImmediateInferenceEngine(school=school), []
    for m in ALL_MODALITIES:
        for f in FORMS:
            if m == PARTIAL_LA_DAIMA and f != "E":
                continue
            res = imm.convert_simple(Proposition.make("S", "P", Form(f), m))
            if res.converse is not None and not chk.valid([("S", "P", f, m)], to_prop(res.converse)):
                bad.append([f, m])
    return bad


def save_audit(path: Path = DEFAULT_AUDIT_PATH, **kw: Any) -> dict[str, Any]:
    rep = run_full_audit(**kw)
    for school in rep["schools"].values():
        for key in ("unsound", "weaker_than_possible"):  # full lists are recomputable; keep the file small
            school[f"{key}_count"] = len(school[key])
        school["weaker_depends_on_reading_count"] = sum(r["depends_on_mashruta_reading"] for r in school["weaker_than_possible"])
        school["unsound"] = school["unsound"][:40]
    path.write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    return rep


def load_audit(path: Path = DEFAULT_AUDIT_PATH) -> dict[str, Any] | None:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def _any_countermodel(prem: Sequence[Prop], conclusion: Prop, reading: str) -> dict[str, Any] | None:
    return next((m for w, t in DEFAULT_FRAMES if (m := get_checker(w, t, reading).countermodel(prem, conclusion))), None)


def prove_mood(school: str, figure: int, minor_form: str, minor_modality: str, major_form: str, major_modality: str,
               *, conclusion: tuple[str, str] | None = None, wasf: str = "ma_dama") -> dict[str, Any]:
    """The written proof of one mood. Without `conclusion`: the machine's own, or the strongest that follows."""
    school, chk = LogicSchool(school).value, get_checker()
    reading, prem = SCHOOL_READING[school], chk.mood(figure, minor_form, minor_modality, major_form, major_modality)
    source = "asked"
    if conclusion is None:
        res = QiyasEngine(school=school).evaluate(Syllogism(Figure(figure), *(Proposition.make(a, b, Form(f), m) for a, b, f, m in prem)))
        source = "machine"
        if res.conclusion is not None:
            conclusion = to_prop(res.conclusion)[2:]
        else:
            size = EverySize(reading, wasf)
            best = size.strongest(size.valid_conclusions(prem, "S", "P"))
            conclusion, source = (best[0], "strongest") if best else (None, "none")
    proof = written_proof(prem, ("S", "P", *conclusion), reading=reading, wasf=wasf) if conclusion else None
    return {"school": school, "premises": [list(p) for p in prem], "conclusion": list(conclusion) if conclusion else None,
            "source": source, "proof": proof}


def check_mood(school: str, figure: int, minor_form: str, minor_modality: str, major_form: str, major_modality: str) -> dict[str, Any]:
    """Second opinion on one mood, under both readings of the subject."""
    res = QiyasEngine(school=school).evaluate(Syllogism(Figure(figure), *(
        Proposition.make(a, b, Form(f), m)
        for a, b, f, m in get_checker().mood(figure, minor_form, minor_modality, major_form, major_modality))))
    claimed = to_prop(res.conclusion) if res.conclusion is not None else None
    readings = {}
    for reading in ("actual", "possible"):
        chk, size = get_checker(2, 2, reading), EverySize(reading)
        prem = chk.mood(figure, minor_form, minor_modality, major_form, major_modality)
        # The small frame alone lets through a few conclusions that fail in larger ones.
        found = size.valid_conclusions(prem, "S", "P")
        ok = claimed is not None and size.valid(prem, claimed)
        readings[reading] = {
            "premises_consistent": size.consistent(prem),
            "claimed_is_valid": ok if claimed else None,
            "countermodel": _any_countermodel(prem, claimed, reading) if claimed and not ok else None,
            "strongest_conclusions": size.strongest(found),
            "source_of_unlisted": why_sterile_but_valid(chk, prem, found) if found and claimed is None else None,
        }
    own = SCHOOL_READING[LogicSchool(school).value]
    r = readings[own]
    if not r["premises_consistent"]:
        verdict = "premises_clash"
    elif claimed:
        verdict = "agree" if r["claimed_is_valid"] else "refuted"
    else:
        verdict = "not_listed_but_valid" if r["strongest_conclusions"] else "agree"
    return {"school": LogicSchool(school).value, "school_reading": own, "verdict": verdict,
            "machine_conclusion": list(claimed[2:]) if claimed else None, "readings": readings,
            "frame": [2, 2]}
