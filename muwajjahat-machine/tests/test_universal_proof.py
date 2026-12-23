from itertools import product

import pytest

from muwajjahat_machine.independent_audit import DEFAULT_FRAMES, SCHOOL_READING, check_mood, get_checker, load_audit, prove_mood
from muwajjahat_machine.independent_check import ALL_MODALITIES, CORE, FORMS, PARTIAL_LA_DAIMA, READINGS, WASF_READINGS
from muwajjahat_machine.proof_text import written_proof
from muwajjahat_machine.universal_proof import MODES, Closed, EverySize, Fact, _cases, prove, replay, smtlib

HIN, URF, MSH = "hiniyya_la_daima", "urfiyya_khassa", "mashruta_khassa"


def test_the_two_modules_know_the_same_modalities():
    assert set(MODES) == set(ALL_MODALITIES)


@pytest.mark.parametrize("reading,wasf", list(product(READINGS, WASF_READINGS)))
def test_every_one_premise_inference_agrees_with_the_finite_search(reading, wasf):
    """The definitions are written twice; a slip in either copy would show here."""
    kinds = [(f, m) for f in FORMS for m in ALL_MODALITIES if m != PARTIAL_LA_DAIMA or f == "E"]
    frames, size = [get_checker(w, t, reading, wasf) for w, t in DEFAULT_FRAMES], EverySize(reading, wasf)
    for a, b, terms in product(kinds, kinds, ("SP", "PS")):
        q = ([("S", "P", *a)], (*terms, *b))
        assert size.valid(*q) == all(c.valid(*q) for c in frames), q


def test_a_small_frame_alone_was_not_enough():
    q = ([("S", "P", "A", MSH)], ("P", "S", "I", URF))
    assert get_checker(2, 2).valid(*q) and not EverySize().valid(*q)
    best = EverySize().strongest(EverySize().valid_conclusions(q[0], "P", "S"), "P", "S")
    assert ("I", HIN) in best and ("I", URF) not in best  # the books' converse is exactly the strongest


def test_every_rule_of_the_default_column_is_proved():
    s = load_audit()["schools"]
    for wasf in WASF_READINGS:
        assert s["shamsiyya_gelenbevi"]["every_size"]["moods"][wasf] == {"proved": 2912, "clashing": 32}
    assert "refuted" not in s["shamsiyya_gelenbevi"]["every_size"]["conversion"]
    for name, rep in s.items():
        tally = rep["every_size"]["moods"]["ma_dama"]
        assert (tally["proved"], tally.get("refuted", 0)) == (rep["sound"], rep["unsound_count"]), name


def test_proofs_survive_a_second_look_and_can_be_written():
    n = 0
    for fig, f1, f2 in product((1, 2, 3, 4), FORMS, FORMS):
        for i, m1 in enumerate(CORE):
            m2 = CORE[(i * 4 + fig) % len(CORE)]
            res = prove_mood("shamsiyya_gelenbevi", fig, f1, m1, f2, m2)
            if not res["proof"]:
                continue
            prem, conc = [tuple(p) for p in res["premises"]], ("S", "P", *res["conclusion"])
            given = [f for every, some in _cases(prem, conc, "actual", "ma_dama", ()) for f, _ in every + some]
            assert all(replay(p, given) for p in prove(prem, conc))
            for lines in res["proof"]["cases"]:
                assert [x["n"] for x in lines] == list(range(1, len(lines) + 1)) and lines[-1]["end"]
                assert all(x[k][lang].strip() for x in lines for k in ("text", "why") for lang in ("tr", "en"))
            n += 1
    assert n > 200


def test_replay_rejects_a_broken_proof():
    good, bad = ("lit", "S", "w0", "t0", True), ("lit", "S", "w0", "t0", False)
    assert replay(Closed(clash=(Fact(good, "given"), Fact(bad, "given"))), [good, bad])
    assert not replay(Closed(clash=(Fact(good, "given"), Fact(bad, "given"))), [good])  # used something not given
    some = ("some", "t", "t", ("lit", "S", "w0", "t", True))
    named = Fact(good, "time", (Fact(some, "given"),), note="t0")
    assert not replay(Closed(clash=(named, Fact(bad, "given"))), [some, bad])  # t0 was already in use


def test_what_does_not_follow_has_no_proof():
    prem = get_checker().mood(1, "A", "mumkina_amma", "A", "mutlaqa_amma")
    assert written_proof(prem, ("S", "P", "A", "mutlaqa_amma")) is None
    assert prove_mood("shamsiyya_gelenbevi", 2, "A", "mutlaqa_amma", "A", "mutlaqa_amma")["source"] == "none"


def test_no_false_stronger_conclusion_is_offered():
    """v1.9 offered an urfiyya khassa here, from the 2x2 frame."""
    mood = (1, "E", MSH, "A", MSH)
    for school, reading in SCHOOL_READING.items():
        found = check_mood(school, *mood)["readings"][reading]["strongest_conclusions"]
        assert found and ("E", URF) not in found
        assert all(c.valid(c.mood(*mood), ("S", "P", *x)) for x in found for c in (get_checker(w, t, reading) for w, t in DEFAULT_FRAMES))


def test_smtlib_text_is_balanced_and_declares_what_it_uses():
    text = smtlib(get_checker().mood(3, "A", "waqtiyya", "O", "mumkina_amma"), ("S", "P", "O", "mumkina_amma"))
    code = "\n".join(x for x in text.splitlines() if not x.startswith(";"))
    assert code.count("(") == code.count(")") and code.count("(assert") == 3 and code.strip().endswith("(check-sat)")
    assert all(f"(declare-fun {t} " in code for t in "SMP")


def test_an_outside_prover_agrees():
    """Runs only where Z3 is installed (pip install z3-solver); the program itself does not need it."""
    z3 = pytest.importorskip("z3")
    mood = (1, "E", MSH, "A", MSH)
    prem, seen = get_checker().mood(*mood), set()
    for f, m in product(FORMS, CORE):
        solver = z3.Solver()
        solver.from_string(smtlib(prem, ("S", "P", f, m)))
        holds = EverySize().valid(prem, ("S", "P", f, m))
        seen.add(holds)
        assert str(solver.check()) == ("unsat" if holds else "sat"), (f, m)
    assert seen == {True, False}
