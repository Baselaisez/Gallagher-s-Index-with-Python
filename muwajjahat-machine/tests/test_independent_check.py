"""The checker is tested against results that can be verified by hand."""
import itertools

import pytest

from muwajjahat_machine.independent_check import (
    COMPOUNDS, FORMS, IndependentChecker, SIMPLES, opposite_quality,
)

NEC, PERP, GEN, POSS = "daruriyya_mutlaqa", "daima_mutlaqa", "mutlaqa_amma", "mumkina_amma"


@pytest.fixture(scope="module")
def actual():
    return IndependentChecker(2, 2)


@pytest.fixture(scope="module")
def possible():
    return IndependentChecker(2, 2, reading="possible")


def holds(model, prop):
    """Naive evaluation of simple propositions, written separately from the checker."""
    s, p, form, mod = prop
    W, T = range(model["worlds"]), range(model["times"])
    def at(d, term, w, t):
        return {"world": w, "time": t} in d["is"][term]
    subj = [d for d in model["individuals"]
            if any(at(d, s, w, t) for w in ([0] if model["reading"] == "actual" else W) for t in T)]
    aff = form in "AI"
    def ok(d):
        q = lambda w, t: at(d, p, w, t) == aff
        return {NEC: all(q(w, t) for w in W for t in T), PERP: all(q(0, t) for t in T),
                GEN: any(q(0, t) for t in T), POSS: any(q(w, t) for w in W for t in T)}[mod]
    if form == "A":
        return bool(subj) and all(map(ok, subj))
    if form == "E":
        return all(map(ok, subj))
    if form == "I":
        return any(map(ok, subj))
    return not subj or any(map(ok, subj))


def test_barbara_and_its_limits(actual):
    assert actual.valid(actual.mood(1, "A", GEN, "A", NEC), ("S", "P", "A", NEC))
    # The two Barbaras: a necessary minor does not make the conclusion necessary.
    assert not actual.valid(actual.mood(1, "A", NEC, "A", GEN), ("S", "P", "A", NEC))
    assert not actual.valid(actual.mood(2, "A", GEN, "A", GEN), ("S", "P", "I", POSS))


def test_possible_minor_depends_on_reading_of_the_subject(actual, possible):
    mood = actual.mood(1, "A", POSS, "A", NEC)
    assert not actual.valid(mood, ("S", "P", "A", NEC))
    assert possible.valid(mood, ("S", "P", "A", NEC))


def test_e_necessary_converts_to_perpetual_only_on_the_actual_reading(actual, possible):
    e = [("S", "P", "E", NEC)]
    assert actual.valid(e, ("P", "S", "E", PERP))
    assert not actual.valid(e, ("P", "S", "E", NEC))
    assert possible.valid(e, ("P", "S", "E", NEC))


def test_countermodels_really_are_countermodels(actual, possible):
    mods, seen = (NEC, PERP, GEN, POSS), 0
    for chk in (actual, possible):
        for f1, m1, f2, m2, cf, cm in itertools.product(FORMS, mods, FORMS, mods, FORMS, mods):
            prem = chk.mood(2, f1, m1, f2, m2)
            conc = ("S", "P", cf, cm)
            model = chk.countermodel(prem, conc)
            assert (model is None) == chk.valid(prem, conc)
            if model:
                seen += 1
                assert all(holds(model, p) for p in prem), (prem, model)
                assert not holds(model, conc), (conc, model)
    assert seen > 1000


@pytest.mark.parametrize("wasf", ["ma_dama", "bi_shart"])
def test_simple_contradictories(wasf):
    chk = IndependentChecker(2, 2, wasf=wasf)
    dual = {NEC: POSS, PERP: GEN, "mashruta_amma": "hiniyya_mumkina", "urfiyya_amma": "hiniyya_mutlaqa",
            "waqtiyya_mutlaqa": "waqtiyya_mumkina", "muntashira_mutlaqa": "daima_mumkina"}
    flip = {"A": "O", "O": "A", "E": "I", "I": "E"}
    for a, b in dual.items():
        for f in FORMS:
            assert chk.contradictory(("S", "P", f, a), ("S", "P", flip[f], b)), (f, a, b)


def test_compound_contains_both_parts(actual):
    for name, (base, rest) in COMPOUNDS.items():
        for f in FORMS:
            whole = [("S", "P", f, name)]
            assert actual.valid(whole, ("S", "P", f, base))
            assert actual.valid(whole, ("S", "P", opposite_quality(f), rest))


def test_all_simple_modalities_are_contingent(actual):
    for m in SIMPLES:
        assert actual.consistent([("S", "P", "A", m)])
        assert actual.countermodel([], ("S", "P", "A", m)) is not None
