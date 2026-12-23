import json

import pytest

from muwajjahat_machine.kalam_critique import CLASSICAL_CASES
from muwajjahat_machine.corpus import SOURCE_STATUS
from muwajjahat_machine.umur_amme import (
    CHAPTERS, DEFAULT_QUOTES_PATH, QUESTIONS, QUOTE_TRANSLATIONS, _istisnai_valid, evaluate_argument, get_question,
    list_questions, weaken_premises,
)

ARGS = [(q["id"], a) for q in QUESTIONS for a in q["arguments"]]


@pytest.mark.parametrize("qid,arg", ARGS, ids=[f"{q}:{a['id']}" for q, a in ARGS])
def test_every_argument_is_productive_and_confirmed(qid, arg):
    r = evaluate_argument(arg)
    assert r["productive"] and r["verdict"] == "agree"


def test_every_question_is_complete_and_bilingual():
    assert {q["chapter"] for q in QUESTIONS} == {c["id"] for c in CHAPTERS}
    for q in QUESTIONS:
        full = get_question(q["id"])
        sides = {p["id"] for p in q["positions"]}
        ids = {a["id"] for a in q["arguments"]}
        assert all(a["for"] in sides for a in q["arguments"])
        assert q["objections"] and all(o["against"] in ids for o in q["objections"])
        for block in (q["modern"]["counterpart"], q["modern"]["breaks"], q["title"], *(o["text"] for o in q["objections"])):
            assert block["tr"] and block["en"]
        for thing in full["positions"] + full["arguments"] + full["objections"]:
            assert thing["source"]["status"] in SOURCE_STATUS
        for case in q["machine"]["cases"]:
            assert case in CLASSICAL_CASES
    assert sum(len(c["questions"]) for c in list_questions()) == len(QUESTIONS)


def test_quoted_claims_have_a_page_and_a_link():
    raw = json.loads(DEFAULT_QUOTES_PATH.read_text(encoding="utf-8"))
    used = set()
    for q in QUESTIONS:
        for item in q["positions"] + q["arguments"] + q["objections"]:
            for src in (item["source"], item.get("reply_source")):
                if src and src["status"] == "quoted":
                    assert src["quote"], q["id"]
                    used.add(src["quote"])
                elif src:
                    assert not src["quote"]
    assert used <= set(raw) & set(QUOTE_TRANSLATIONS)
    assert all(raw[k]["page"] > 0 and raw[k]["url"].startswith("https://shamela.ws/book/") for k in used)


def test_conditional_steps():
    assert _istisnai_valid("affirm_antecedent") and _istisnai_valid("deny_consequent")
    assert not _istisnai_valid("affirm_consequent") and not _istisnai_valid("deny_antecedent")


def test_weakening_a_premise_changes_the_conclusion():
    arg = next(a for q, a in ARGS if q == "huduth_alam" and a["id"] == "la_yakhlu")
    rows = {(r["premise"], r["modality"]): r for r in weaken_premises(arg)}
    assert rows["major", "daruriyya_mutlaqa"]["conclusion_modality"] == "daruriyya_mutlaqa"
    assert rows["major", "mumkina_amma"]["conclusion_modality"] == "mumkina_amma"
    assert rows["minor", "mumkina_amma"]["conclusion_form"] is None


def test_every_argument_can_be_read_as_sentences():
    for q in QUESTIONS:
        for a in get_question(q["id"])["arguments"]:
            for lang in ("tr", "en"):
                assert all(a["sentences"][lang][k] for k in ("minor", "major", "conclusion")), (q["id"], a["id"])
