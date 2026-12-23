"""Regression tests for the rules corrected in v1.8, and for the engine as a whole."""
import pytest

from muwajjahat_machine.immediate import ImmediateInferenceEngine
from muwajjahat_machine.independent_audit import (
    audit_contradiction, audit_contraposition, audit_conversion_soundness, audit_lattice,
    audit_moods, check_mood, get_checker, load_audit,
)
from muwajjahat_machine.modalities import MODALITIES, ModalityLattice
from muwajjahat_machine.propositions import Form, Proposition
from muwajjahat_machine.semantics import VectorizedSemanticAuditor
from muwajjahat_machine.syllogism import Figure, LogicSchool, QiyasEngine, Syllogism

NEC, PERP = "daruriyya_mutlaqa", "daima_mutlaqa"
DEFAULT = "shamsiyya_gelenbevi"


def convert(school, form, modality):
    return ImmediateInferenceEngine(school=school).convert_simple(
        Proposition.make("S", "P", form, modality)).converse


@pytest.mark.parametrize("wasf", ["ma_dama", "bi_shart"])
def test_lattice_has_no_false_entailment(wasf):
    assert audit_lattice(get_checker(2, 2, "actual", wasf))["false_entailments"] == []


def test_possibility_edges_point_the_right_way():
    lat = ModalityLattice()
    for m in ("daima_mumkina", "waqtiyya_mumkina", "hiniyya_mumkina"):
        assert lat.entails(m, "mumkina_amma")
        assert not lat.entails("mumkina_amma", m)
    assert not lat.entails("waqtiyya_mumkina", "hiniyya_mumkina")


def test_strength_rank_agrees_with_the_lattice():
    lat = ModalityLattice()
    for a in MODALITIES:
        for b in MODALITIES:
            if a != b and lat.entails(a, b):
                assert MODALITIES[a].strength_rank > MODALITIES[b].strength_rank, (a, b)


def test_necessary_e_converse_depends_on_the_school():
    assert convert(DEFAULT, Form.E, NEC).modality.id == PERP
    assert convert("qudama", Form.E, NEC).modality.id == NEC
    assert convert("farabi_imkan", Form.E, NEC).modality.id == NEC


@pytest.mark.parametrize("frame", [(2, 2), (2, 3)])
def test_default_school_conversions_are_sound(frame):
    assert audit_conversion_soundness(get_checker(*frame), DEFAULT) == []


def test_contradictories_are_exact():
    assert audit_contradiction(get_checker()) == []


def test_contraposition_of_default_school_needs_at_most_an_existing_subject():
    assert all(r["sound_if_subject_exists"] for r in audit_contraposition(get_checker(), DEFAULT))


def test_all_14400_moods_of_the_default_school():
    rep = audit_moods(get_checker(), DEFAULT, conclusions=False)
    assert rep["productive"] == 2944
    assert rep["unsound"] == []
    assert len(rep["clashing_premises"]) == 32


def test_older_doctrine_is_kept_and_reported():
    rep = audit_moods(get_checker(), "qudama", conclusions=False)
    assert {tuple(r["mood"]) for r in rep["unsound"]} == {
        (2, "A", NEC, "E", NEC), (2, "E", NEC, "A", NEC), (2, "I", NEC, "E", NEC), (4, "E", NEC, "A", NEC)}


def test_figure_two_with_two_necessary_premises():
    syl = Syllogism(Figure.SECOND, Proposition.make("S", "M", Form.A, NEC), Proposition.make("P", "M", Form.E, NEC))
    assert QiyasEngine(school=DEFAULT).evaluate(syl).conclusion.modality.id == PERP
    assert QiyasEngine(school="farabi_imkan").evaluate(syl).conclusion.modality.id == NEC


def test_derived_counts_of_modal_mixes():
    """195 / 100 mixes with the 15 modalities here; 143 / 84 with the usual 13."""
    eng, extra = QiyasEngine(school=DEFAULT), {"waqtiyya_mutlaqa", "muntashira_mutlaqa"}
    from muwajjahat_machine.modalities import ALL_CORE_MODALITY_IDS as core
    for fig, major_form, all15, usual13 in ((Figure.FIRST, Form.A, 195, 143), (Figure.SECOND, Form.E, 100, 84)):
        pairs = []
        for m1 in core:
            for m2 in core:
                a, b = (("S", "M"), ("M", "P")) if fig == Figure.FIRST else (("S", "M"), ("P", "M"))
                syl = Syllogism(fig, Proposition.make(*a, Form.A, m1), Proposition.make(*b, major_form, m2))
                if eng.evaluate(syl).is_productive:
                    pairs.append((m1, m2))
        assert len(pairs) == all15
        assert len([p for p in pairs if not extra & set(p)]) == usual13


def test_two_waqtiyya_premises_need_the_same_time():
    r = check_mood(DEFAULT, 2, "A", "waqtiyya", "E", "waqtiyya")
    assert r["verdict"] == "not_listed_but_valid"
    assert r["readings"]["actual"]["source_of_unlisted"] == "same_designated_time"


def test_second_opinion_verdicts():
    assert check_mood(DEFAULT, 1, "A", "mutlaqa_amma", "A", NEC)["verdict"] == "agree"
    assert check_mood("qudama", 2, "A", NEC, "E", NEC)["verdict"] == "refuted"


def test_builtin_auditor_no_longer_hides_the_dispute():
    aud = VectorizedSemanticAuditor()
    assert aud.audit_engine(QiyasEngine(school=DEFAULT))["counterexamples_found"] == 0
    assert aud.audit_engine(QiyasEngine(school=LogicSchool.QUDAMA))["counterexamples_found"] > 0


def test_saved_audit_matches_a_fresh_one():
    saved = load_audit()["schools"][DEFAULT]
    assert (saved["productive"], saved["unsound_count"]) == (2944, 0)
    assert saved["larger_frames"]["2x3"]["unsound_moods"] == 0
    fresh = audit_moods(get_checker(), DEFAULT)
    assert saved["not_listed_but_valid"] == fresh["not_listed_but_valid"]
