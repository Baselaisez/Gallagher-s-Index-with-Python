import random

import pytest

from muwajjahat_machine.independent_audit import DEFAULT_FRAMES, get_checker
from muwajjahat_machine.study import (
    GENERATORS, LESSONS, MASTERED, MISTAKES, _generate, grade, mastery, next_question, next_skill, path, public_question,
)

SEEDS = range(60)


@pytest.mark.parametrize("skill", GENERATORS)
def test_questions_are_well_formed(skill):
    for seed in SEEDS:
        q = _generate(skill, seed)
        ids = [o[0] for o in q["options"]]
        assert len(ids) == len(set(ids)) >= 2
        assert [o[0] for o in q["options"] if not o[2]] == [q["answer"]]
        assert all(o[2] in MISTAKES for o in q["options"] if o[2])
        for text in (q["prompt"], q["why"], *q["given"]):
            assert text["tr"].strip() and text["en"].strip()


def _source(q):
    """The given proposition(s) as the checker's tuples, read back from the rendered text."""
    from muwajjahat_machine.modalities import MODALITIES
    by_name = {m.label.en: k for k, m in MODALITIES.items()}
    out = []
    for g in q["given"]:
        body, mode = g["en"].rsplit(" [", 1)
        words = body.split()
        form = {"Every": "A", "All": "A", "No": "E"}.get(words[0]) or ("O" if "not" in words else "I")
        terms = [w.strip(",.") for w in words if w.strip(",.") in ("S", "M", "P")]
        out.append((terms[0], terms[1], form, by_name[mode.rstrip("]")]))
    return out


class AllFrames:
    """Right only if no frame says otherwise. One 2x2 frame alone lets through a few false conclusions."""

    def __getattr__(self, name):
        return lambda *a: all(getattr(get_checker(w, t), name)(*a) for w, t in DEFAULT_FRAMES)


@pytest.mark.parametrize("skill", ["simple", "contradiction", "conversion", "mixed1", "mixed2", "mixed34"])
def test_exactly_one_option_is_right_for_the_independent_checker(skill):
    chk = AllFrames()
    for seed in SEEDS:
        q = _generate(skill, seed)
        src = _source(q)
        for oid, _, mistake in q["options"]:
            if oid == "none":
                continue
            if skill == "simple":
                assert chk.valid(src, ("S", "P", "A", oid)) == (not mistake), (seed, oid)
            elif skill == "contradiction":
                form, mode = oid.split(":")
                assert chk.contradictory(src[0], ("S", "P", form, mode)) == (not mistake), (seed, oid)
            elif skill == "conversion":
                form, mode = oid.split(":")
                if mistake != "too_weak":
                    assert chk.valid(src, ("P", "S", form, mode)) == (not mistake), (seed, oid)
            elif q["answer"] != "none" and mistake != "too_weak":
                form = next(f for f in "AEIO" if chk.valid(src, ("S", "P", f, q["answer"])))
                assert chk.valid(src, ("S", "P", form, oid)) == (not mistake), (seed, oid)


def test_question_does_not_give_the_answer_away():
    q = public_question("mixed1", 3)
    assert "answer" not in q and all(set(o) == {"id", "label"} for o in q["options"])


def test_grading_names_the_mistake():
    q = _generate("contradiction", 0)
    wrong = next(o for o in q["options"] if o[2] == "kept_quantity")
    g = grade("contradiction", 0, wrong[0])
    assert not g["right"] and g["mistake"] == "kept_quantity" and g["mistake_text"]["tr"]
    assert grade("contradiction", 0, q["answer"])["right"]


def test_a_mistake_comes_back():
    history = [{"skill": "simple", "right": False, "mistake": "wrong_direction"}, {"skill": "conditions", "right": True}]
    q = next_question(history, seed=5)
    assert q["skill"] == "simple" and q["reason"] == "repeat"
    assert any(o[2] == "wrong_direction" for o in _generate("simple", q["seed"])["options"])


def test_right_answers_open_the_next_lesson_and_wrong_ones_do_not():
    rng, history = random.Random(1), []
    for _ in range(150):
        skill, _ = next_skill(history, rng)
        needs = next(x["needs"] for x in LESSONS if x["id"] == skill)
        assert all(mastery(history)[n] >= MASTERED for n in needs)
        history.append({"skill": skill, "right": True})
    assert all(v >= MASTERED for v in mastery(history).values())
    stuck = [{"skill": "simple", "right": False, "mistake": "wrong_direction"}] * 10
    assert mastery(stuck)["simple"] < 0.3
    assert not next(x for x in path(stuck)["lessons"] if x["id"] == "compound")["open"]


def test_guessing_does_not_master_a_lesson():
    rng = random.Random(0)
    reached = 0
    for _ in range(200):
        history = [{"skill": "simple", "right": rng.random() < 0.25} for _ in range(12)]
        reached += mastery(history)["simple"] >= MASTERED
    assert reached / 200 < 0.1


def test_bad_input():
    with pytest.raises(KeyError):
        next_question([], lesson="nope")
    with pytest.raises(KeyError):
        grade("simple", 0, "nope")
    assert next_question([{"skill": "??"}, {}], seed=1)["skill"] == "simple"


def test_lessons_cite_only_attested_pages():
    import re

    from muwajjahat_machine.corpus import _SAHAIF_SECTIONS, _TAHDHIB_SECTIONS
    from muwajjahat_machine.meaning_search import index
    pages = {"Burhân": {r["page"] for r in index().rows if r["book"] == "gelenbevi"},
             "Tehzîb": {p for p, *_ in _TAHDHIB_SECTIONS}, "es-Sahâif": {p for p, *_ in _SAHAIF_SECTIONS}}
    for lesson in LESSONS:
        for book, cited in re.findall(r"(Burhân|Tehzîb|es-Sahâif) s\. ([\d–, ]+)", lesson["books"]):
            assert set(map(int, re.findall(r"\d+", cited))) <= pages[book], (lesson["id"], book, cited)
