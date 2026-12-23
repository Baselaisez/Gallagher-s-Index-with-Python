"""The rule witnesses, the conversion rules corrected in v1.9, and the live Shamela search (no network)."""

import json
import re
import urllib.error

import pytest
from fastapi.testclient import TestClient

from muwajjahat_machine import shamela_live, witnesses
from muwajjahat_machine.immediate import ImmediateInferenceEngine
from muwajjahat_machine.umur_amme import quotes as load_quotes
from muwajjahat_machine.independent_audit import SCHOOL_READING, audit_conversion_soundness, get_checker, to_prop
from muwajjahat_machine.meaning_search import BOOKS
from muwajjahat_machine.propositions import Form, Proposition
from muwajjahat_machine.syllogism import Figure, LogicSchool, QiyasEngine, Syllogism
from muwajjahat_machine.web.app import app

client = TestClient(app)


def _pos(rule, i):
    return next(r for r in witnesses.compare() if r["id"] == rule)["positions"][i]


def _subjects(pos):
    return {h["subject"] for h in pos["holds_on"]}


def test_every_quotation_is_sourced_and_translated():
    for q in witnesses.rule_quotes().values():
        assert re.fullmatch(r"https://shamela\.ws/book/\d+/\d+", q["url"])
        assert q["text"] and q["tr"] and q["en"] and q["shamela_page"]
        assert q["page"] is None  # these editions are paginated by the library, not by a printed book
    used = {p["quote"] for r in witnesses.RULES for p in r["positions"]} | {r["why"] for r in witnesses.RULES if "why" in r}
    assert used <= set(witnesses.rule_quotes())


def test_historical_dispute_is_a_dispute_about_the_subject():
    """Each party is right on its own reading of "S", and wrong on the other."""
    assert _pos("nec_e", 0)["holds_everywhere"] and _pos("nec_e", 0)["agrees"] == ["shamsiyya_gelenbevi"]
    assert _subjects(_pos("nec_e", 1)) == {"possible"} and "shamsiyya_gelenbevi" not in _pos("nec_e", 1)["agrees"]
    assert _subjects(_pos("possible_a", 0)) == {"possible"} and _subjects(_pos("possible_a", 1)) == {"actual"}
    assert _subjects(_pos("f1_possible", 0)) == {"possible"} and _subjects(_pos("f1_possible", 2)) == {"actual"}


def test_mashruta_result_needs_the_proviso_the_text_states():
    assert _pos("f2_mashruta", 0)["holds_on"] == [{"subject": "possible", "wasf": "bi_shart"}]


def test_default_column_never_differs_from_a_result_valid_on_every_reading():
    for r in witnesses.compare():
        if r["id"] == "f1_actual":
            for p in r["positions"]:
                assert "shamsiyya_gelenbevi" in p["agrees"], p["result"]["en"]


@pytest.mark.parametrize("modality", ["mumkina_amma", "mumkina_khassa"])
@pytest.mark.parametrize("form", ["A", "I"])
def test_possible_affirmative_converts_only_on_farabis_view(modality, form):
    prop = Proposition.make("S", "P", Form(form), modality)
    got = ImmediateInferenceEngine(school="farabi_imkan").convert_simple(prop).converse
    assert (got.form, got.modality.id) == (Form.I, "mumkina_amma")
    for school in ("shamsiyya_gelenbevi", "qudama"):
        assert ImmediateInferenceEngine(school=school).convert_simple(prop).converse is None


def test_no_plain_conversion_in_the_farabi_column_is_refuted():
    """Only the descriptional modes and the perpetual negative are left, and the audit reports them."""
    for wasf in ("ma_dama", "bi_shart"):
        bad = audit_conversion_soundness(get_checker(2, 2, "possible", wasf), "farabi_imkan")
        assert {m for f, m in bad if f in "AI"} <= {"mashruta_amma", "urfiyya_amma", "mashruta_khassa", "urfiyya_khassa"}


def test_fourth_figure_keeps_its_strength_under_a_mashruta_major():
    """Weakening the converse of the minor must not weaken a conclusion that follows from the major."""
    syl = Syllogism(Figure(4), Proposition.make("M", "S", Form.A, "mutlaqa_amma"), Proposition.make("P", "M", Form.E, "mashruta_amma"))
    got = QiyasEngine(school="farabi_imkan").evaluate(syl).conclusion
    assert (got.form, got.modality.id) == (Form.O, "mutlaqa_amma")


@pytest.mark.parametrize("school", [s.value for s in LogicSchool])
def test_the_rider_of_some_is_not_carried_into_a_conclusion(school):
    major = Proposition.make("M", "P", Form.E, "urfiyya_la_daima_fil_bad")
    chk = get_checker(2, 2, SCHOOL_READING[school])
    for form in "AI":
        syl = Syllogism(Figure(1), Proposition.make("S", "M", Form(form), "mutlaqa_amma"), major)
        res = QiyasEngine(school=school).evaluate(syl)
        assert res.is_productive and res.major is major and res.conclusion.modality.id != "urfiyya_la_daima_fil_bad"
        if school != "farabi_imkan":  # there a descriptional major is a known open case
            assert chk.valid([to_prop(syl.minor), to_prop(major)], to_prop(res.conclusion))


@pytest.mark.parametrize("modality", ["mashruta_khassa", "urfiyya_khassa"])
def test_earliest_logicians_do_not_convert_the_particular_negative(modality):
    prop = Proposition.make("S", "P", Form.O, modality)
    assert ImmediateInferenceEngine(school="qudama").convert_simple(prop).converse is None
    assert ImmediateInferenceEngine().convert_simple(prop).converse is not None


def test_every_quoted_kalam_book_has_a_name_for_search():
    assert {q["book"] for q in load_quotes().values() if "book" in q} <= set(BOOKS)


def _server(sources, seen):
    def transport(body, session):
        seen.append(body)
        if body["method"] == "tools/call":
            data = {"evidence": {"sources": sources}} if sources is not None else {}
            return {"result": {"content": [{"type": "text", "text": json.dumps(data)}]}}, "s1"
        return {"result": {}}, "s1"
    return transport


def _src(book, page, text, url="https://example.com/x"):
    return {"book_id": book, "page_id": page, "text": text, "citation": {"markdown": f"[كتاب (ص {page})]({url})"}}


def test_shamela_sends_only_arabic_phrases_and_filters_the_books():
    seen = []
    res = shamela_live.search("my private note الواحِدُ لا يَصدُر", "kalam", transport=_server(
        [_src(11055, 53, "لا يَصْدُر من الواحد إلا شيء واحد"), _src(2864, 55, "الواحد لا يصدر")], seen))
    assert res["sent"] == ["الواحد لا يصدر"]
    assert "private" not in json.dumps(seen, ensure_ascii=False)
    assert [h["url"] for h in res["hits"]] == ["https://shamela.ws/book/11055/53"]  # built here, not taken from the reply


def test_shamela_sends_nothing_without_a_known_term():
    seen = []
    assert shamela_live.search("xyzzy", transport=_server([], seen))["sent"] == [] and not seen


def test_shamela_phrases_for_a_turkish_question():
    assert shamela_live.phrases_for("zarûriyye sâlibesinin aksi")[0].startswith("انعكاس")


def test_shamela_with_no_evidence_and_with_failures():
    assert shamela_live.search("التناقض", transport=_server(None, []))["hits"] == []

    def down(body, session):
        raise urllib.error.URLError("no route")
    with pytest.raises(shamela_live.ShamelaUnavailable):
        shamela_live.search("التناقض", transport=down)
    with pytest.raises(shamela_live.ShamelaUnavailable):
        shamela_live.search("التناقض", transport=lambda b, s: ({"error": {}}, None))


def test_api(monkeypatch):
    rules = client.get("/api/witnesses").json()["rules"]
    assert len(rules) == len(witnesses.RULES)
    assert client.get("/api/shamela", params={"q": "التناقض", "scope": "nope"}).status_code == 400
    monkeypatch.setattr(shamela_live, "search", lambda q, scope: (_ for _ in ()).throw(shamela_live.ShamelaUnavailable("x")))
    assert client.get("/api/shamela", params={"q": "التناقض"}).status_code == 502
