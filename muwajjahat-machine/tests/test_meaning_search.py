"""A small retrieval test: questions in three languages, and the pages that answer them.

The expected pages come from the section titles. The lexicon was adjusted while looking at about a third
of these questions, so this guards against regressions; it is not an independent measure of quality.
"""
import pytest

from muwajjahat_machine.corpus import _TAHDHIB_SECTIONS, _normalize_arabic, _normalize_turkish
from muwajjahat_machine.meaning_search import MAIN_BOOKS, concepts_in, norm, related_questions, search

CASES = [  # question, book, any of these pages (Taḥrīr has no pages: words of the section title)
    ("can two things cause each other", "tahdhib", {31, 33}),
    ("iki şey birbirinin sebebi olabilir mi", "tahdhib", {31, 33}),
    ("هل يجوز الدور", "tahdhib", {33}),
    ("does an infinite chain of causes come to an end", "tahdhib", {33}),
    ("sebepler sonsuza kadar gidebilir mi", "tahdhib", {33}),
    ("is the nonexistent a thing", "tahdhib", {19}),
    ("zihinde varlık", "tahdhib", {19}),
    ("choosing between equal options without a reason", "tahdhib", {24}),
    ("iki eşit yoldan birini seçmek", "tahdhib", {24}),
    ("existential import of affirmative propositions", "tahdhib", {8}),
    ("indivisible atoms", "tahdhib", {57}),
    ("free will and the creation of acts", "tahdhib", {88}),
    ("contraries and correlatives", "tahdhib", {30}),
    ("how do modal propositions convert", "tahdhib", {10}),
    ("öncüllerin yer değiştirmesi: aks-i müstevî", "tahdhib", {10}),
    ("conditions of the second figure", "gelenbevi", {541}),
    ("ikinci şeklin şartları", "gelenbevi", {541}),
    ("must the minor premise be actual in the first figure", "gelenbevi", {534, 535, 536}),
    ("birinci şekilde netice hangi cihete tâbidir", "gelenbevi", {534, 535, 536}),
    ("الضرورية المطلقة", "gelenbevi", {330, 331}),
    ("what does one-sided possibility deny", "gelenbevi", {345, 348, 358}),
    ("contradictory of a compound modal", "tahrir", {"التناقض"}),
    ("mümkün öncül ikinci şekilde", "tahrir", {"الشكل الثاني"}),
    ("demonstration of the cause and demonstration of the fact", "tahrir", {"البرهان اللمي"}),
    ("genus and differentia in a definition", "tahrir", {"القول الشارح", "القول"}),
]


def _hit(question, book, wanted):
    hits = next(c["hits"] for c in search(question, per_book=3)["main"] if c["book"] == book)
    if all(isinstance(w, int) for w in wanted):
        return any(h["page"] in wanted for h in hits)
    return any(w in h["title"] for h in hits for w in wanted)


def test_finds_the_right_section_in_the_first_three():
    missed = [q for q, b, w in CASES if not _hit(q, b, w)]
    assert len(missed) <= 2, missed


def test_literal_search_cannot_do_this():
    """The v1.7 search looks for the question's own letters, so it finds almost none of these."""
    asked = [(q, w) for q, b, w in CASES if b == "tahdhib"]
    found = 0
    for q, wanted in asked:
        for page, title, body in _TAHDHIB_SECTIONS:
            text = f"{title} — {body}"
            if page in wanted and (_normalize_arabic(q) in _normalize_arabic(text) or _normalize_turkish(q) in _normalize_turkish(text)):
                found += 1
                break
    assert found <= 2


@pytest.mark.parametrize("same", [("devir", "الدور", "circular"), ("mümkin", "الممكن", "possible"), ("hudûs", "الحدوث", "origination")])
def test_three_languages_share_a_concept(same):
    first, *rest = (set(concepts_in(x)) for x in same)
    assert all(first & other for other in rest)


def test_unrelated_and_empty_questions_return_nothing():
    for q in ("capital of France", "", "   "):
        r = search(q)
        assert not any(c["hits"] for c in r["main"]) and not r["others"]


def test_every_hit_says_how_close_it_is_to_the_book():
    r = search("imkân")
    assert [c["book"] for c in r["main"]] == list(MAIN_BOOKS)
    for c in r["main"] + r["others"]:
        for h in c["hits"]:
            assert h["status"] in ("quoted", "catalogue", "paraphrase") and h["shared_concepts"]
            assert (h["page"] == 0) == (h["status"] == "paraphrase")


def test_related_questions():
    assert related_questions("does the world have a beginning")[0]["id"] == "huduth_alam"
    assert related_questions("teselsül")[0]["id"] == "tasalsul"


def test_normalisation():
    assert norm("Zarûriyye-i Mutlaka") == "zaruriyye i mutlaka"
    assert norm("الضَّرُورِيَّةُ") == norm("الضرورية")


def test_unreadable_arabic_is_marked_not_shown():
    from muwajjahat_machine.corpus import clean_gelenbevi
    assert clean_gelenbevi("isbâtda ([ )اĤđאĤħ ĤįÝ Ĩɔĥó Âlemin, bir müessiri et- mekliğe") == "isbâtda [Arapça ibâre] Âlemin, bir müessiri etmekliğe"
    for q in ("devir", "zarûriyye", "sebep", "kıyâs", "mümkin", "aks", "şekil"):
        for h in search(q, per_book=10)["main"][2]["hits"]:
            assert not any("\u0590" <= c <= "\u05ff" or c in "ĤđĨĬĺģĥ" for c in h["text"]), h["text"]
