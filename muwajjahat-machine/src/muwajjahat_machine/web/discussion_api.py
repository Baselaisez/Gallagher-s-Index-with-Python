"""Routes for the general questions, the search by meaning, the study path and the independent audit."""

from __future__ import annotations

from functools import lru_cache
from typing import Any

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

from .. import meaning_search, shamela_live, study
from ..independent_audit import SCHOOL_READING, audit_moods, check_mood, get_checker, load_audit, prove_mood
from ..modalities import ALL_CORE_MODALITY_IDS
from ..syllogism import LogicSchool
from ..umur_amme import STATUS_NOTE, get_question, list_questions
from ..witnesses import compare

router = APIRouter()
DEFAULT_SCHOOL = LogicSchool.SHAMSIYYA_GELENBEVI.value


def _school(name: str) -> str:
    if name not in {s.value for s in LogicSchool}:
        raise HTTPException(status_code=400, detail="Unknown school")
    return name


@router.get("/api/umur")
def umur_index() -> dict[str, Any]:
    return {"chapters": list_questions(), "note": STATUS_NOTE}


@router.get("/api/umur/{question_id}")
def umur_question(question_id: str, school: str = DEFAULT_SCHOOL) -> dict[str, Any]:
    try:
        return get_question(question_id, _school(school))
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Unknown question") from exc


@router.get("/api/ask")
def ask(q: str = Query(default="", max_length=400), per_book: int = Query(default=3, ge=1, le=10)) -> dict[str, Any]:
    return meaning_search.search(q, per_book)


@router.get("/api/shamela")
def shamela(q: str = Query(min_length=1, max_length=400), scope: str = "mantiq") -> dict[str, Any]:
    """Sends the Arabic search phrases to mcp.shamela.ws. Called only when the user presses the button."""
    try:
        return shamela_live.search(q, scope)
    except KeyError as exc:
        raise HTTPException(status_code=400, detail="Unknown scope") from exc
    except shamela_live.ShamelaUnavailable as exc:
        raise HTTPException(status_code=502, detail="The library could not be reached") from exc


class HistoryItem(BaseModel):
    skill: str = Field(max_length=40)
    right: bool
    mistake: str | None = Field(default=None, max_length=40)


class StudyRequest(BaseModel):
    history: list[HistoryItem] = Field(default_factory=list, max_length=1000)
    lesson: str | None = None


class GradeRequest(BaseModel):
    skill: str
    seed: int = Field(ge=0, lt=1 << 31)
    answer: str = Field(max_length=80)


@router.post("/api/study/path")
def study_path(req: StudyRequest) -> dict[str, Any]:
    return study.path([h.model_dump() for h in req.history])


@router.post("/api/study/next")
def study_next(req: StudyRequest) -> dict[str, Any]:
    try:
        return study.next_question([h.model_dump() for h in req.history], lesson=req.lesson)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Unknown lesson") from exc


@router.post("/api/study/grade")
def study_grade(req: GradeRequest) -> dict[str, Any]:
    try:
        return study.grade(req.skill, req.seed, req.answer)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Unknown lesson or answer") from exc


@lru_cache(maxsize=1)
def _audit() -> dict[str, Any]:
    return load_audit()


@router.get("/api/audit")
def audit_summary() -> dict[str, Any]:
    rep = _audit()
    schools = {}
    for name, s in rep["schools"].items():
        by_reason: dict[str, int] = {}
        for row in s["not_listed_but_valid"]:
            by_reason[row["reason"]] = by_reason.get(row["reason"], 0) + row["count"]
        schools[name] = {
            "reading": s["reading"], "productive": s["productive"], "confirmed": s["sound"],
            "refuted": s["unsound_count"], "refuted_without_wasfi": s["unsound_without_wasfi"],
            "clashing": len(s["clashing_premises"]), "weaker": len(s["weaker_than_possible"]),
            "weaker_reading_only": sum(r["depends_on_mashruta_reading"] for r in s["weaker_than_possible"]),
            "unlisted": sum(by_reason.values()), "unlisted_by_reason": by_reason,
            "refuted_conversions": [{k: r[k] for k in ("form", "modality", "claimed", "valid")} for r in s["conversion"]["unsound"]],
            "refuted_contrapositions": len(s["contraposition_unsound"]),
            "contrapositions_sound_if_subject_exists": sum(r["sound_if_subject_exists"] for r in s["contraposition_unsound"]),
            "per_figure": s["per_figure"], "every_size": s["every_size"],
        }
    return {"frames": rep["frames"], "wasf_reading": rep["wasf_reading"], "schools": schools,
            "lattice": rep["lattice"], "contradiction_errors": len(rep["contradiction"])}


@router.get("/api/witnesses")
def witnesses() -> dict[str, Any]:
    return {"rules": compare()}


@lru_cache(maxsize=3)
def _refuted(school: str) -> list[dict[str, Any]]:
    """The file keeps 40 examples per school; the page lists them all."""
    return audit_moods(get_checker(reading=SCHOOL_READING[school]), school, conclusions=False)["unsound"]


KINDS = {"refuted": "unsound", "clashing": "clashing_premises", "weaker": "weaker_than_possible"}


@router.get("/api/audit/list")
def audit_list(school: str = DEFAULT_SCHOOL, kind: str = "weaker", figure: int = Query(default=0, ge=0, le=4),
               offset: int = Query(default=0, ge=0), limit: int = Query(default=40, ge=1, le=200)) -> dict[str, Any]:
    if kind not in KINDS:
        raise HTTPException(status_code=400, detail="Unknown kind")
    rows = []
    _school(school)
    for r in _refuted(school) if kind == "refuted" else _audit()["schools"][school][KINDS[kind]]:
        row = {"mood": r} if isinstance(r, list) else {k: r[k] for k in ("mood", "claimed", "strongest", "depends_on_mashruta_reading") if k in r}
        if figure in (0, row["mood"][0]):
            rows.append(row)
    return {"total": len(rows), "rows": rows[offset:offset + limit]}


class MoodRequest(BaseModel):
    school: str = DEFAULT_SCHOOL
    figure: int = Field(ge=1, le=4)
    minor_form: str = Field(pattern="^[AEIO]$")
    minor_modality: str
    major_form: str = Field(pattern="^[AEIO]$")
    major_modality: str


@router.post("/api/audit/mood")
def audit_mood(req: MoodRequest) -> dict[str, Any]:
    if req.minor_modality not in ALL_CORE_MODALITY_IDS or req.major_modality not in ALL_CORE_MODALITY_IDS:
        raise HTTPException(status_code=400, detail="Unknown modality id")
    mood = (_school(req.school), req.figure, req.minor_form, req.minor_modality, req.major_form, req.major_modality)
    return {**check_mood(*mood), "written": prove_mood(*mood)}
