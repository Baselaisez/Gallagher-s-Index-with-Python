"""FastAPI backend for the Muwajjahāt / Müveccehât Machine Web Playground."""

from __future__ import annotations

import json
from pathlib import Path
import sys

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse, HTMLResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from ..analytics import DEFAULT_DATA_DIR, DEFAULT_SCHOOL_DIFF_PATH, DEFAULT_SUMMARY_PATH, run_exhaustive_sweep, run_school_comparison
from ..art_studio import (
    AvicennianCountermodelArtist,
    MLAnalyticsArtist,
    ModalOppositionPolygonArtist,
    ProofTreeArtist,
)
from ..chain_prover import QiyasMurakkabProver, get_chain_presets
from ..classical_mantiq import (
    DalalaAndOppositionsEngine,
    ExistenceReading,
    IftiradProver,
    MadulaEngine,
    MadulaProposition,
    ShartiAlgebraEngine,
    TamthilIstiqraEngine,
    TermStatus,
)
from ..corpus import SourceCorpus
from ..epistemology import MATTER_REGISTRY, BurhanAnalyzer, CausalRole, EpistemicMatter
from ..exam import LogicExamEngine
from ..exporter import export_full_compendium_markdown, export_heatmap_latex, export_syllogism_html_dossier, export_syllogism_latex, export_syllogism_markdown
from ..immediate import ImmediateInferenceEngine
from ..kalam_critique import CASE_CATEGORIES, CLASSICAL_CASES, DeepMuwajjahatCritic, get_classical_cases
from ..lawahiq import (
    ENTHYMEME_PRESETS,
    TAMTHIL_PRESETS,
    HasriyyaExclusiveEngine,
    MudmarEnthymemeEngine,
    TamthilUsuliEngine,
)
from ..ml_engine import DEFAULT_ML_REPORT_PATH, explain_syllogism_ml_path, extract_ml_qanuns, train_and_analyze
from ..modalities import ALL_CORE_MODALITY_IDS, MODALITIES, _ENTAILMENT_EDGES
from ..modern_bridge import ModernModalBridge
from ..mugalata import LOGIC_GLOSSARY, MUGALATA_CATALOG, MugalataDetector, _norm_search, search_glossary
from ..munazara import MunazaraEngine, MunazaraMoveKind
from ..packager import DEFAULT_DIST_DIR, PACKAGE_VERSION, MachinePackager
from ..zabt import ZabtVecihleriEngine
from ..parser import ArgumentParser, get_parser_samples
from ..propositions import Form, Proposition
from ..proof_engines import KhulfProver, MusawatEngine
from ..reduction import FigureReductionEngine, compare_syllogism_across_schools
from ..sahaif_and_risaleler import (
    CurcaniMunazaraAndNisabEngine,
    DawrTasalsulEngine,
    SahaifOntologyEngine,
)
from ..semantics import SemanticModelChecker
from ..treatise import TREATISE_PRESETS, TreatiseAuditor
from ..vahdet_and_tahlil import (
    SyllogismDiagramEngine,
    TahlilEngine,
    VahdetiSemaniyeEngine,
)
from ..shartiyyat import (
    ConditionalProposition,
    ConditionalRelation,
    DisjunctionType,
    DisjunctiveHypothetical,
    IqtiraniShartiEngine,
    IstithnaiEngine,
    ShartiyyatImmediateEngine,
)
from ..syllogism import Figure, LogicSchool, QiyasEngine, Syllogism
from ..tasavvurat import ConceptTerm, Predicable, TasavvuratEngine
from ..terminology import FIGURES, FORMS, OPERATIONS, PROOF_METHODS
from ..umur_amme import QUESTIONS as UMUR_QUESTIONS
from .discussion_api import router as discussion_router

if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
    STATIC_DIR = Path(sys._MEIPASS) / "muwajjahat_machine" / "web" / "static"
else:
    STATIC_DIR = Path(__file__).resolve().parent / "static"

app = FastAPI(
    title="Muwajjahāt / Müveccehât Machine",
    description="Post-Classical Islamic Modal Logic, Lawāḥiq, Hypotheticals, Treatise Auditor, ML Kānūn & Live Studio",
    version="1.8.0",
)
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")
app.include_router(discussion_router)

_imm_engine = ImmediateInferenceEngine()
_sem_checker = SemanticModelChecker()
_istithnai_engine = IstithnaiEngine()
_iqtirani_sharti_engine = IqtiraniShartiEngine()
_sharti_imm_engine = ShartiyyatImmediateEngine()
_tasavvurat_engine = TasavvuratEngine()
_exam_engine = LogicExamEngine()
_kalam_critic = DeepMuwajjahatCritic()
_munazara_engine = MunazaraEngine()
_modern_bridge = ModernModalBridge()


class EvaluateRequest(BaseModel):
    figure: int = Field(..., ge=1, le=4)
    minor_form: str = Field(..., pattern="^[AEIOaeio]$")
    minor_modality: str
    major_form: str = Field(..., pattern="^[AEIOaeio]$")
    major_modality: str
    subject: str = "S"
    middle: str = "M"
    predicate: str = "P"
    school: str | None = None
    include_counterexample: bool = False
    include_repairs: bool = True
    include_mutaakhkhirin_f4: bool = True


class ImmediateRequest(BaseModel):
    subject: str = "S"
    predicate: str = "P"
    form: str = Field(..., pattern="^[AEIOaeio]$")
    modality: str
    school: str = "mutaakhkhirin"


class IstithnaiRequest(BaseModel):
    mode: str = Field(..., pattern="^(conditional|disjunctive)$")
    form: str = "A"
    relation: str = "luzumiyya"
    antecedent: str = "Güneş doğmuştur"
    consequent: str = "Gündüz mevcuttur"
    action: str = "assert_antecedent"
    branches: list[str] = ["Cevher", "Araz"]
    disj_type: str = "haqiqiyya"
    branch_index: int = 0
    asserted: bool = True


class IqtiraniShartiRequest(BaseModel):
    figure: int = Field(..., ge=1, le=4)
    minor_form: str = "A"
    minor_relation: str = "luzumiyya"
    minor_ant: str = "Güneş doğmuştur"
    minor_cons: str = "Gündüz mevcuttur"
    major_form: str = "A"
    major_relation: str = "luzumiyya"
    major_ant: str = "Gündüz mevcuttur"
    major_cons: str = "Yeryüzü aydınlıktır"


class MukassemRequest(BaseModel):
    subject: str = "Âlem"
    disj_type: str = "maniat_al_khuluww"
    branches: list[str]
    predicate: str = "Hâdis"
    form: str = "A"
    branch_modalities: list[str]


class PremiseSpec(BaseModel):
    subject: str
    predicate: str
    form: str
    modality: str


class ChainProveRequest(BaseModel):
    premises: list[PremiseSpec]
    target: PremiseSpec | None = None
    max_depth: int = Field(default=4, ge=1, le=6)
    use_aks_mustawi: bool = True
    school: str = "shamsiyya_gelenbevi"


@app.get("/")
def serve_index() -> FileResponse:
    return FileResponse(str(STATIC_DIR / "index.html"))


@app.get("/api/meta")
def get_meta() -> dict:
    return {
        "core_modalities": [MODALITIES[mid].as_dict() for mid in ALL_CORE_MODALITY_IDS],
        "all_modalities": {k: v.as_dict() for k, v in MODALITIES.items()},
        "figures": {str(k): v.as_dict() for k, v in FIGURES.items()},
        "forms": {k: v.as_dict() for k, v in FORMS.items()},
        "operations": {k: v.as_dict() for k, v in OPERATIONS.items()},
        "proof_methods": {k: v.as_dict() for k, v in PROOF_METHODS.items()},
        "schools": [
            {"id": LogicSchool.SHAMSIYYA_GELENBEVI.value, "label": "Shamsiyya / Burhān-ı Gelenbevî (8 Fig-4 moods)"},
            {"id": LogicSchool.QUDAMA.value, "label": "Qudamāʾ (5 classical Fig-4 moods)"},
            {"id": LogicSchool.FARABI_IMKAN.value, "label": "Al-Fārābī bi-l-Imkān (mumkina minors permitted)"},
        ],
        "epistemic_matters": [
            {
                "id": m.matter.value,
                "rank": m.rank,
                "art": m.art.value,
                "ar": m.ar,
                "tr": m.tr,
                "en": m.en,
            }
            for m in MATTER_REGISTRY.values()
        ],
    }


def _build_premises(
    fig: Figure,
    mf: Form,
    m_mod: str,
    mjf: Form,
    mj_mod: str,
    s: str,
    m: str,
    p: str,
) -> tuple[Proposition, Proposition]:
    if fig == Figure.FIRST:
        return Proposition.make(s, m, mf, m_mod), Proposition.make(m, p, mjf, mj_mod)
    if fig == Figure.SECOND:
        return Proposition.make(s, m, mf, m_mod), Proposition.make(p, m, mjf, mj_mod)
    if fig == Figure.THIRD:
        return Proposition.make(m, s, mf, m_mod), Proposition.make(m, p, mjf, mj_mod)
    return Proposition.make(m, s, mf, m_mod), Proposition.make(p, m, mjf, mj_mod)


@app.post("/api/evaluate")
def evaluate_syllogism(req: EvaluateRequest) -> dict:
    if req.minor_modality not in MODALITIES or req.major_modality not in MODALITIES:
        raise HTTPException(status_code=400, detail="Unknown modality id")

    fig = Figure(req.figure)
    mf = Form(req.minor_form.upper())
    mjf = Form(req.major_form.upper())
    minor, major = _build_premises(
        fig, mf, req.minor_modality, mjf, req.major_modality, req.subject, req.middle, req.predicate
    )

    if req.school is not None:
        engine = QiyasEngine(school=req.school)
    else:
        engine = QiyasEngine(include_mutaakhkhirin_f4=req.include_mutaakhkhirin_f4)

    syl = Syllogism(fig, minor, major)
    res = engine.evaluate(syl)
    out = res.as_dict()
    out["school"] = engine.school.value

    if not res.is_productive and req.include_repairs:
        out["repairs"] = engine.suggest_repairs(syl, max_suggestions=5)
    else:
        out["repairs"] = []

    if not res.is_productive and req.include_counterexample:
        target_form = Form.I if (mf.is_particular or mjf.is_particular) else Form.A
        if mf.is_negative or mjf.is_negative:
            target_form = Form.O if (mf.is_particular or mjf.is_particular) else Form.E
        target = Proposition.make(req.subject, req.predicate, target_form, "mutlaqa_amma")
        ce = _sem_checker.find_syllogism_counterexample(minor, major, target, max_models_2ind=12000)
        out["counterexample"] = ce.as_dict() if ce else None

    corpus = SourceCorpus()
    out["citations"] = [c.as_dict() for c in corpus.get_citations(f"mukhtalitat_f{fig.value}")]
    return out


@app.post("/api/immediate")
def compute_immediate(req: ImmediateRequest) -> dict:
    if req.modality not in MODALITIES:
        raise HTTPException(status_code=400, detail="Unknown modality id")
    prop = Proposition.make(req.subject, req.predicate, Form(req.form.upper()), req.modality)
    tanaqud = _imm_engine.contradict(prop).as_dict()
    aks_mustawi = _imm_engine.convert_simple(prop).as_dict()
    aks_naqid_mk = _imm_engine.convert_contraposition(prop, school="mutaakhkhirin").as_dict()
    aks_naqid_mw = _imm_engine.convert_contraposition(prop, school="qudama").as_dict()
    corpus = SourceCorpus()
    return {
        "source": prop.as_dict(),
        "tanaqud": tanaqud,
        "tanaqud_three_part": _imm_engine.contradict_particular_three_part(prop),
        "aks_mustawi": aks_mustawi,
        "aks_naqid_mukhalif": aks_naqid_mk,
        "aks_naqid_muwafiq": aks_naqid_mw,
        "citations": {
            "modality": [c.as_dict() for c in corpus.get_citations(req.modality)],
            "tanaqud": [c.as_dict() for c in corpus.get_citations("tanaqud")],
            "aks_mustawi": [c.as_dict() for c in corpus.get_citations("aks_mustawi")],
            "aks_naqid": [c.as_dict() for c in corpus.get_citations("aks_naqid")],
        },
    }


@app.get("/api/heatmap/{figure}/{minor_form}/{major_form}")
def get_heatmap(
    figure: int,
    minor_form: str,
    major_form: str,
    school: str = Query(default="shamsiyya_gelenbevi"),
) -> dict:
    if figure not in (1, 2, 3, 4):
        raise HTTPException(status_code=400, detail="Figure must be 1..4")
    mf = Form(minor_form.upper())
    mjf = Form(major_form.upper())
    fig = Figure(figure)
    engine = QiyasEngine(school=school)

    grid: list[list[dict]] = []
    productive_count = 0
    for m_mod in ALL_CORE_MODALITY_IDS:
        row: list[dict] = []
        for mj_mod in ALL_CORE_MODALITY_IDS:
            minor, major = _build_premises(fig, mf, m_mod, mjf, mj_mod, "S", "M", "P")
            res = engine.evaluate(Syllogism(fig, minor, major))
            if res.is_productive:
                productive_count += 1
            row.append({
                "minor_modality": m_mod,
                "major_modality": mj_mod,
                "is_productive": res.is_productive,
                "conclusion_form": res.conclusion.form.value if res.conclusion else None,
                "conclusion_modality": res.conclusion.modality.id if res.conclusion else None,
                "conclusion_label": res.conclusion.modality.label.as_dict() if res.conclusion else None,
                "proof_method": res.proof_method,
                "fallacy_code": res.fallacy_code,
            })
        grid.append(row)
    return {
        "school": engine.school.value,
        "figure": figure,
        "minor_form": mf.value,
        "major_form": mjf.value,
        "modalities": [MODALITIES[m].as_dict() for m in ALL_CORE_MODALITY_IDS],
        "productive_count": productive_count,
        "total_cells": len(ALL_CORE_MODALITY_IDS) ** 2,
        "grid": grid,
    }


@app.post("/api/shartiyyat/istithnai")
def eval_istithnai(req: IstithnaiRequest) -> dict:
    corpus = SourceCorpus()
    if req.mode == "conditional":
        cond = ConditionalProposition(
            antecedent=req.antecedent,
            consequent=req.consequent,
            form=Form(req.form.upper()),
            relation=ConditionalRelation(req.relation),
        )
        res = _istithnai_engine.evaluate_conditional(cond, req.action)
        res["major"] = cond.as_dict()
    else:
        disj = DisjunctiveHypothetical(
            branches=tuple(req.branches),
            form=Form(req.form.upper()),
            disj_type=DisjunctionType(req.disj_type),
        )
        res = _istithnai_engine.evaluate_disjunctive(disj, req.branch_index, req.asserted)
        res["major"] = disj.as_dict()
    res["citations"] = [c.as_dict() for c in corpus.get_citations("qiyas_istisnai")]
    return res


@app.post("/api/shartiyyat/iqtirani")
def eval_iqtirani_sharti(req: IqtiraniShartiRequest) -> dict:
    minor = ConditionalProposition(
        req.minor_ant, req.minor_cons, Form(req.minor_form.upper()), ConditionalRelation(req.minor_relation)
    )
    major = ConditionalProposition(
        req.major_ant, req.major_cons, Form(req.major_form.upper()), ConditionalRelation(req.major_relation)
    )
    res = _iqtirani_sharti_engine.evaluate_muttasilatayn(Figure(req.figure), minor, major)
    res["minor"] = minor.as_dict()
    res["major"] = major.as_dict()
    res["citations"] = [c.as_dict() for c in SourceCorpus().get_citations("iktirani_sharti")]
    return res


@app.post("/api/shartiyyat/mukassem")
def eval_mukassem(req: MukassemRequest) -> dict:
    if len(req.branches) != len(req.branch_modalities):
        raise HTTPException(status_code=400, detail="branches and branch_modalities lengths must match")
    majors = [
        Proposition.make(b, req.predicate, Form(req.form.upper()), mid)
        for b, mid in zip(req.branches, req.branch_modalities)
    ]
    res = _iqtirani_sharti_engine.evaluate_qiyas_mukassem(
        req.subject, req.branches, DisjunctionType(req.disj_type), majors
    )
    res["citations"] = [c.as_dict() for c in SourceCorpus().get_citations("qiyas_mukassem")]
    return res


@app.get("/api/chain/presets")
def chain_presets() -> dict:
    return {"presets": get_chain_presets()}


@app.post("/api/chain/prove")
def chain_prove(req: ChainProveRequest) -> dict:
    premises = [
        Proposition.make(p.subject, p.predicate, Form(p.form.upper()), p.modality)
        for p in req.premises
    ]
    target = (
        Proposition.make(req.target.subject, req.target.predicate, Form(req.target.form.upper()), req.target.modality)
        if req.target
        else None
    )
    prover = QiyasMurakkabProver(QiyasEngine(school=req.school))
    res = prover.prove(premises, target, max_depth=req.max_depth, use_aks_mustawi=req.use_aks_mustawi)
    out = res.as_dict()
    out["proof_tree_svg"] = ProofTreeArtist.render_chain_svg(res)
    out["citations"] = [c.as_dict() for c in SourceCorpus().get_citations("qiyas_murekkeb")]
    return out


@app.get("/api/schools/compare")
def compare_schools() -> dict:
    if not DEFAULT_SCHOOL_DIFF_PATH.exists():
        return run_school_comparison()
    return json.loads(DEFAULT_SCHOOL_DIFF_PATH.read_text(encoding="utf-8"))


@app.get("/api/analytics")
def get_analytics() -> dict:
    if not DEFAULT_SUMMARY_PATH.exists():
        return run_exhaustive_sweep()
    return json.loads(DEFAULT_SUMMARY_PATH.read_text(encoding="utf-8"))


@app.get("/api/ml")
def get_ml_report() -> dict:
    if not DEFAULT_ML_REPORT_PATH.exists():
        return train_and_analyze()
    data = json.loads(DEFAULT_ML_REPORT_PATH.read_text(encoding="utf-8"))
    if "modality_embeddings" not in data or "fallacy_classification" not in data or "model_benchmark" not in data:
        return train_and_analyze()
    return data


@app.get("/api/ml/embeddings")
def get_ml_embeddings() -> dict:
    rep = get_ml_report()
    return rep["modality_embeddings"]


@app.get("/api/lattice")
def get_lattice() -> dict:
    nodes = [
        {
            "id": mid,
            "code": mod.label.code,
            "ar": mod.label.ar,
            "tr": mod.label.tr,
            "en": mod.label.en,
            "kind": mod.kind.value,
            "strength_rank": mod.strength_rank,
        }
        for mid, mod in MODALITIES.items()
    ]
    edges = [
        {"from": src, "to": dst}
        for src, targets in _ENTAILMENT_EDGES.items()
        for dst in targets
    ]
    return {"nodes": nodes, "edges": edges}


class EpistemologyRequest(BaseModel):
    figure: int = Field(..., ge=1, le=4)
    minor_form: str = Field(..., pattern="^[AEIOaeio]$")
    minor_modality: str
    major_form: str = Field(..., pattern="^[AEIOaeio]$")
    major_modality: str
    subject: str = "S"
    middle: str = "M"
    predicate: str = "P"
    minor_matter: str = "nazariyyat"
    major_matter: str = "evveliyat"
    causal_role: str = "cause_reality_and_mind"
    equivocal_middle: bool = False
    school: str = "shamsiyya_gelenbevi"


@app.post("/api/epistemology/evaluate")
def evaluate_epistemology(req: EpistemologyRequest) -> dict:
    fig = Figure(req.figure)
    minor, major = _build_premises(
        fig, Form(req.minor_form.upper()), req.minor_modality,
        Form(req.major_form.upper()), req.major_modality,
        req.subject, req.middle, req.predicate,
    )
    res = BurhanAnalyzer().evaluate(
        Syllogism(fig, minor, major),
        minor_matter=req.minor_matter,
        major_matter=req.major_matter,
        causal_role=req.causal_role,
        equivocal_middle=req.equivocal_middle,
        school=req.school,
    )
    res["citations"] = [c.as_dict() for c in SourceCorpus().get_citations("burhan_limmi_inni")]
    return res


@app.post("/api/proof/khulf")
def proof_khulf(req: EvaluateRequest) -> dict:
    fig = Figure(req.figure)
    minor, major = _build_premises(
        fig, Form(req.minor_form.upper()), req.minor_modality,
        Form(req.major_form.upper()), req.major_modality,
        req.subject, req.middle, req.predicate,
    )
    prover = KhulfProver(school=req.school or LogicSchool.SHAMSIYYA_GELENBEVI)
    return prover.prove_by_khulf(Syllogism(fig, minor, major))


class MusawatRequest(BaseModel):
    a: str = "A"
    b: str = "B"
    c: str = "C"
    relation: str = "equals"


@app.post("/api/proof/musawat")
def proof_musawat(req: MusawatRequest) -> dict:
    res = MusawatEngine().evaluate(req.a, req.b, req.c, req.relation)
    res["citations"] = [c.as_dict() for c in SourceCorpus().get_citations("qiyas_musawat")]
    return res


class ParseRequest(BaseModel):
    text: str
    school: str = "shamsiyya_gelenbevi"


@app.get("/api/parse/samples")
def parse_samples() -> dict:
    return {"samples": get_parser_samples()}


@app.post("/api/parse/analyze")
def parse_and_analyze(req: ParseRequest) -> dict:
    try:
        return ArgumentParser().analyze_text(req.text, school=req.school)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


class ExportRequest(BaseModel):
    figure: int = Field(..., ge=1, le=4)
    minor_form: str = Field(..., pattern="^[AEIOaeio]$")
    minor_modality: str
    major_form: str = Field(..., pattern="^[AEIOaeio]$")
    major_modality: str
    subject: str = "S"
    middle: str = "M"
    predicate: str = "P"
    school: str = "shamsiyya_gelenbevi"
    fmt: str = "latex"


@app.post("/api/export/syllogism")
def export_syllogism(req: ExportRequest) -> dict:
    fig = Figure(req.figure)
    minor, major = _build_premises(
        fig, Form(req.minor_form.upper()), req.minor_modality,
        Form(req.major_form.upper()), req.major_modality,
        req.subject, req.middle, req.predicate,
    )
    res = QiyasEngine(school=req.school).evaluate(Syllogism(fig, minor, major))
    content = export_syllogism_latex(res) if req.fmt == "latex" else export_syllogism_markdown(res)
    heatmap_tex = export_heatmap_latex(req.figure, req.minor_form, req.major_form, school=req.school)
    return {"format": req.fmt, "content": content, "heatmap_latex": heatmap_tex}


@app.get("/api/citations/{topic}")
def get_citations(topic: str) -> dict:
    corpus = SourceCorpus()
    hits = [c.as_dict() for c in corpus.get_citations(topic)]
    return {"topic": topic, "count": len(hits), "citations": hits}


class FourRelationsRequest(BaseModel):
    a_name: str = "İnsan"
    a_items: list[str]
    b_name: str = "Hayevân"
    b_items: list[str]
    universe_items: list[str] | None = None


@app.post("/api/tasavvurat/relations")
def tasavvurat_relations(req: FourRelationsRequest) -> dict:
    try:
        res = _tasavvurat_engine.analyze_four_relations(
            ConceptTerm.from_list(req.a_name, req.a_items),
            ConceptTerm.from_list(req.b_name, req.b_items),
            universe=set(req.universe_items) if req.universe_items else None,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    res["citations"] = [c.as_dict() for c in SourceCorpus().get_citations("nisab_erbaa")]
    return res


class DefinitionComponent(BaseModel):
    term: str
    predicable: str
    proximate: bool = True


class DefinitionRequest(BaseModel):
    definiendum: str = "İnsan"
    components: list[DefinitionComponent]
    is_coextensive: bool = True
    more_obscure: bool = False
    contains_definiendum: bool = False
    equivocal_terms: bool = False


@app.post("/api/tasavvurat/define")
def tasavvurat_define(req: DefinitionRequest) -> dict:
    res = _tasavvurat_engine.validate_definition(
        req.definiendum,
        [c.model_dump() for c in req.components],
        is_coextensive=req.is_coextensive,
        more_obscure_than_definiendum=req.more_obscure,
        contains_definiendum=req.contains_definiendum,
        shared_terms_equivocal=req.equivocal_terms,
    )
    res["citations"] = [c.as_dict() for c in SourceCorpus().get_citations("kavl_sarih")]
    return res


class ShartiImmediateRequest(BaseModel):
    antecedent: str = "Güneş doğmuştur"
    consequent: str = "Gündüz mevcuttur"
    form: str = "A"
    relation: str = "luzumiyya"


@app.post("/api/shartiyyat/immediate")
def sharti_immediate(req: ShartiImmediateRequest) -> dict:
    cond = ConditionalProposition(
        req.antecedent, req.consequent, Form(req.form.upper()), ConditionalRelation(req.relation)
    )
    return {
        "tanaqud": _sharti_imm_engine.contradict_conditional(cond),
        "aks_mustawi": _sharti_imm_engine.convert_conditional(cond),
        "aks_naqid": _sharti_imm_engine.contrapose_conditional(cond),
    }


@app.get("/api/exam/question")
def exam_question(category: str = Query(default="mixed")) -> dict:
    return _exam_engine.generate_question(category=category)


class ExamAnswerRequest(BaseModel):
    question_id: str
    selected_id: str


@app.post("/api/exam/answer")
def exam_answer(req: ExamAnswerRequest) -> dict:
    try:
        return _exam_engine.check_answer(req.question_id, req.selected_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@app.get("/api/critique/cases")
def critique_cases(
    category: str | None = Query(None),
    modality: str | None = Query(None),
) -> dict:
    all_cases = get_classical_cases()
    filtered = get_classical_cases(category=category, modality=modality)
    cat_counts: dict[str, int] = {k: 0 for k in CASE_CATEGORIES}
    mods_covered: set[str] = set()
    for c in all_cases:
        cat = c.get("category", "kalam")
        cat_counts[cat] = cat_counts.get(cat, 0) + 1
        mods_covered.add(c["minor_modality"])
        mods_covered.add(c["major_modality"])
    return {
        "cases": filtered,
        "total_count": len(all_cases),
        "filtered_count": len(filtered),
        "categories": CASE_CATEGORIES,
        "category_counts": cat_counts,
        "modality_coverage_count": len(mods_covered & set(ALL_CORE_MODALITY_IDS)),
    }


class CritiqueRunRequest(BaseModel):
    figure: int = Field(default=1, ge=1, le=4)
    subject: str = "Allah"
    middle: str = "Mevcut"
    predicate: str = "Mer'î (Görülen)"
    minor_form: str = Field(default="A", pattern="^[AEIOaeio]$")
    minor_modality: str = "daruriyya_mutlaqa"
    major_form: str = Field(default="A", pattern="^[AEIOaeio]$")
    major_modality: str = "mumkina_amma"
    minor_matter: str = "evveliyat"
    major_matter: str = "nazariyyat"
    causal_role: str = "cause_reality_and_mind"
    equivocal_middle: bool = False
    case_id: str | None = None


@app.post("/api/critique/run")
def critique_run(req: CritiqueRunRequest) -> dict:
    if req.minor_modality not in MODALITIES or req.major_modality not in MODALITIES:
        raise HTTPException(status_code=400, detail="Unknown modality id")
    return _kalam_critic.critique(
        figure=req.figure,
        subject=req.subject,
        middle=req.middle,
        predicate=req.predicate,
        minor_form=req.minor_form,
        minor_modality=req.minor_modality,
        major_form=req.major_form,
        major_modality=req.major_modality,
        minor_matter=req.minor_matter,
        major_matter=req.major_matter,
        causal_role=req.causal_role,
        equivocal_middle=req.equivocal_middle,
        case_id=req.case_id,
    )


class MunazaraSimulateRequest(BaseModel):
    case_id: str | None = None
    figure: int = Field(default=1, ge=1, le=4)
    subject: str = "S"
    middle: str = "M"
    predicate: str = "P"
    minor_form: str = Field(default="A", pattern="^[AEIOaeio]$")
    minor_modality: str = "mutlaqa_amma"
    major_form: str = Field(default="A", pattern="^[AEIOaeio]$")
    major_modality: str = "daruriyya_mutlaqa"
    minor_matter: str = "nazariyyat"
    major_matter: str = "evveliyat"
    causal_role: str = "cause_reality_and_mind"
    equivocal_middle: bool = False


class MunazaraMoveRequest(MunazaraSimulateRequest):
    move: str
    target: str = "major"
    turn_number: int = Field(default=1, ge=1)


@app.post("/api/munazara/simulate")
def munazara_simulate(req: MunazaraSimulateRequest) -> dict:
    if not req.case_id and (req.minor_modality not in MODALITIES or req.major_modality not in MODALITIES):
        raise HTTPException(status_code=400, detail="Unknown modality id")
    return _munazara_engine.simulate_disputation(
        case_id=req.case_id,
        figure=req.figure,
        subject=req.subject,
        middle=req.middle,
        predicate=req.predicate,
        minor_form=req.minor_form,
        minor_modality=req.minor_modality,
        major_form=req.major_form,
        major_modality=req.major_modality,
        minor_matter=req.minor_matter,
        major_matter=req.major_matter,
        causal_role=req.causal_role,
        equivocal_middle=req.equivocal_middle,
    )


@app.post("/api/munazara/move")
def munazara_move(req: MunazaraMoveRequest) -> dict:
    try:
        mv = MunazaraMoveKind(req.move.upper())
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=f"Unknown munazara move: {req.move}") from exc
    if not req.case_id and (req.minor_modality not in MODALITIES or req.major_modality not in MODALITIES):
        raise HTTPException(status_code=400, detail="Unknown modality id")
    return _munazara_engine.apply_move(
        move=mv,
        target=req.target,
        turn_number=req.turn_number,
        case_id=req.case_id,
        figure=req.figure,
        subject=req.subject,
        middle=req.middle,
        predicate=req.predicate,
        minor_form=req.minor_form,
        minor_modality=req.minor_modality,
        major_form=req.major_form,
        major_modality=req.major_modality,
        minor_matter=req.minor_matter,
        major_matter=req.major_matter,
        causal_role=req.causal_role,
        equivocal_middle=req.equivocal_middle,
    )


class MLExplainRequest(BaseModel):
    figure: int = Field(..., ge=1, le=4)
    minor_form: str = Field(..., pattern="^[AEIOaeio]$")
    minor_modality: str
    major_form: str = Field(..., pattern="^[AEIOaeio]$")
    major_modality: str


@app.post("/api/ml/explain")
def ml_explain(req: MLExplainRequest) -> dict:
    if req.minor_modality not in MODALITIES or req.major_modality not in MODALITIES:
        raise HTTPException(status_code=400, detail="Unknown modality id")
    return explain_syllogism_ml_path(
        figure=req.figure,
        minor_form=req.minor_form,
        minor_modality=req.minor_modality,
        major_form=req.major_form,
        major_modality=req.major_modality,
    )


@app.get("/api/corpus/search")
def corpus_search(
    q: str = Query(..., min_length=2),
    book_id: str = Query("gelenbevi"),
    max_hits: int = Query(8, ge=1, le=30),
) -> dict:
    hits = SourceCorpus().search_live(q, book_id=book_id, max_hits=max_hits)
    return {"query": q, "book_id": book_id, "count": len(hits), "hits": [h.as_dict() for h in hits]}


@app.get("/api/export/compendium")
def export_compendium(raw: bool = Query(False)):
    dest = DEFAULT_DATA_DIR / "muwajjahat_compendium.md"
    md = export_full_compendium_markdown(dest)
    if raw:
        return PlainTextResponse(md, media_type="text/markdown; charset=utf-8")
    return {
        "path": str(dest),
        "chars": len(md),
        "lines": md.count("\n") + 1,
        "markdown": md,
    }


@app.get("/api/modern/modalities")
def modern_modalities() -> dict:
    return {"mappings": _modern_bridge.get_all_mappings()}


class ModernBridgeRequest(BaseModel):
    figure: int = Field(..., ge=1, le=4)
    minor_form: str = Field(..., pattern="^[AEIOaeio]$")
    minor_modality: str
    major_form: str = Field(..., pattern="^[AEIOaeio]$")
    major_modality: str
    subject: str = "S"
    middle: str = "M"
    predicate: str = "P"


@app.post("/api/modern/bridge")
def modern_bridge_analyze(req: ModernBridgeRequest) -> dict:
    if req.minor_modality not in MODALITIES or req.major_modality not in MODALITIES:
        raise HTTPException(status_code=400, detail="Unknown modality id")
    fig = Figure(req.figure)
    minor, major = _build_premises(
        fig,
        Form(req.minor_form.upper()),
        req.minor_modality,
        Form(req.major_form.upper()),
        req.major_modality,
        req.subject,
        req.middle,
        req.predicate,
    )
    return _modern_bridge.analyze_syllogism(Syllogism(fig, minor, major))


class MadulaEvalRequest(BaseModel):
    subject: str = "Ankâ (Phoenix)"
    predicate: str = "Basîr (Seeing)"
    affirmative: bool = True
    subject_status: str = "muhassal"
    predicate_status: str = "madul"
    existence_reading: str = "kharijiyya"
    subject_exists: bool = False
    subject_has_pred: bool = False
    compare_predicate_status: str | None = "muhassal"
    compare_affirmative: bool | None = False


@app.post("/api/classical/madula")
def classical_madula(req: MadulaEvalRequest) -> dict:
    p1 = MadulaProposition(
        subject=req.subject,
        predicate=req.predicate,
        affirmative=req.affirmative,
        subject_status=TermStatus(req.subject_status),
        predicate_status=TermStatus(req.predicate_status),
        existence_reading=ExistenceReading(req.existence_reading),
    )
    res = MadulaEngine.evaluate_truth(
        p1, subject_exists=req.subject_exists, subject_has_pred=req.subject_has_pred
    )
    if req.compare_predicate_status is not None and req.compare_affirmative is not None:
        p2 = MadulaProposition(
            subject=req.subject,
            predicate=req.predicate,
            affirmative=req.compare_affirmative,
            subject_status=TermStatus(req.subject_status),
            predicate_status=TermStatus(req.compare_predicate_status),
            existence_reading=ExistenceReading(req.existence_reading),
        )
        res["pair_analysis"] = MadulaEngine.analyze_pair(p1, p2)
    return res


class ShartiAlgebraRequest(BaseModel):
    kind: str = Field(..., pattern="^(muttasila|haqiqiyya|maniat_al_jam|maniat_al_khuluww)$")
    antecedent: str = "Şems tâli‘dir (Sun rises)"
    consequent: str = "Nehâr mevcuttur (Day exists)"


@app.post("/api/classical/sharti-algebra")
def classical_sharti_algebra(req: ShartiAlgebraRequest) -> dict:
    return ShartiAlgebraEngine.inter_entailments(req.kind, req.antecedent, req.consequent)


class IftiradRequest(BaseModel):
    figure: int = Field(..., ge=1, le=4)
    minor_form: str = Field(..., pattern="^[AEIOaeio]$")
    minor_modality: str
    major_form: str = Field(..., pattern="^[AEIOaeio]$")
    major_modality: str
    subject: str = "S"
    middle: str = "M"
    predicate: str = "P"
    witness: str = "D"
    school: str = "shamsiyya_gelenbevi"


@app.post("/api/classical/iftirad")
def classical_iftirad(req: IftiradRequest) -> dict:
    if req.minor_modality not in MODALITIES or req.major_modality not in MODALITIES:
        raise HTTPException(status_code=400, detail="Unknown modality id")
    fig = Figure(req.figure)
    minor, major = _build_premises(
        fig,
        Form(req.minor_form.upper()),
        req.minor_modality,
        Form(req.major_form.upper()),
        req.major_modality,
        req.subject,
        req.middle,
        req.predicate,
    )
    return IftiradProver(school=req.school).prove_by_iftirad(
        Syllogism(fig, minor, major), witness_name=req.witness
    )


class DawaranRequest(BaseModel):
    target: str
    observations: list[dict[str, bool]]


@app.post("/api/classical/dawaran")
def classical_dawaran(req: DawaranRequest) -> dict:
    try:
        return TamthilIstiqraEngine.run_dawaran(req.observations, req.target)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/classical/imkan-taxonomy")
def classical_imkan_taxonomy() -> dict:
    return {
        "imkan_kinds": DalalaAndOppositionsEngine.get_imkan_taxonomy(),
        "four_oppositions": DalalaAndOppositionsEngine.get_four_oppositions(),
    }


_MUGALATA = MugalataDetector()


class MugalataDiagnoseRequest(BaseModel):
    text: str | None = None
    figure: int | None = Field(default=None, ge=1, le=4)
    minor_form: str | None = Field(default=None, pattern="^[AEIOaeio]$")
    minor_modality: str | None = None
    major_form: str | None = Field(default=None, pattern="^[AEIOaeio]$")
    major_modality: str | None = None
    subject: str = "S"
    middle: str = "M"
    predicate: str = "P"
    minor_matter: str = "nazariyyat"
    major_matter: str = "evveliyat"
    causal_role: str = "unspecified"
    equivocal_middle: bool = False
    school: str = "shamsiyya_gelenbevi"


@app.get("/api/mugalata/catalog")
def mugalata_catalog(family: str | None = Query(default=None)) -> dict:
    items = _MUGALATA.get_catalog(family=family)
    return {"items": items, "count": len(items)}


@app.post("/api/mugalata/diagnose")
def mugalata_diagnose(req: MugalataDiagnoseRequest) -> dict:
    if req.text and req.text.strip():
        try:
            return _MUGALATA.diagnose_text(req.text, school=req.school)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    if (
        req.figure is not None
        and req.minor_form
        and req.minor_modality
        and req.major_form
        and req.major_modality
    ):
        if req.minor_modality not in MODALITIES or req.major_modality not in MODALITIES:
            raise HTTPException(status_code=400, detail="Unknown modality id")
        fig = Figure(req.figure)
        minor, major = _build_premises(
            fig,
            Form(req.minor_form.upper()),
            req.minor_modality,
            Form(req.major_form.upper()),
            req.major_modality,
            req.subject,
            req.middle,
            req.predicate,
        )
        return _MUGALATA.diagnose_syllogism(
            Syllogism(fig, minor, major),
            equivocal_middle=req.equivocal_middle,
            minor_matter=req.minor_matter,
            major_matter=req.major_matter,
            causal_role=req.causal_role,
            school=req.school,
        )
    raise HTTPException(status_code=400, detail="Provide either 'text' or syllogism parameters.")


@app.get("/api/glossary")
def glossary_search(q: str = Query(default=""), category: str | None = Query(default=None)) -> dict:
    items = search_glossary(query=q, category=category)
    return {"items": items, "count": len(items)}


_ZABT = ZabtVecihleriEngine()


@app.get("/api/zabt/trees")
def zabt_trees() -> dict:
    trees = _ZABT.list_trees()
    return {"trees": trees, "count": len(trees)}


@app.get("/api/zabt/tree/{tree_id}")
def zabt_tree(tree_id: str) -> dict:
    try:
        return _ZABT.get_tree_dict(tree_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


class ZabtClassifyRequest(BaseModel):
    tree_id: str
    path: list[str] = Field(default_factory=list)


@app.post("/api/zabt/classify")
def zabt_classify(req: ZabtClassifyRequest) -> dict:
    try:
        return _ZABT.classify_interactive(req.tree_id, req.path)
    except (KeyError, ValueError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/zabt/muwajjahat-matrix")
def zabt_muwajjahat_matrix() -> dict:
    return _ZABT.compute_muwajjahat_zabt_matrix()


@app.get("/api/zabt/figure/{figure}")
def zabt_figure_table(
    figure: int,
    school: str = Query(default="shamsiyya_gelenbevi"),
    modality: str = Query(default="daruriyya_mutlaqa"),
) -> dict:
    if figure not in (1, 2, 3, 4):
        raise HTTPException(status_code=400, detail="Figure must be 1..4")
    try:
        return _ZABT.compute_dynamic_figure_zabt(figure, school=school, modality=modality)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


# ---------------------------------------------------------------------------
# v1.1: al-Ṣaḥāʾif al-Ilāhiyya, Mantık Risâleleri & Downloadable Machine
# ---------------------------------------------------------------------------

class CausalAuditRequest(BaseModel):
    edges: list[list[str]] = Field(default_factory=list)
    infinite_chain: bool = False
    independent_causes: list[list[str]] | None = None


@app.post("/api/sahaif/causal-audit")
def sahaif_causal_audit(req: CausalAuditRequest) -> dict:
    edges = [(pair[0], pair[1]) for pair in req.edges if len(pair) == 2]
    ind = (
        [(pair[0], pair[1]) for pair in req.independent_causes if len(pair) == 2]
        if req.independent_causes is not None
        else None
    )
    return DawrTasalsulEngine.audit_causal_graph(
        edges,
        infinite_chain=req.infinite_chain,
        independent_causes=ind,
    )


class TarjihRequest(BaseModel):
    alternatives: list[str]
    preponderator: str | None = None
    voluntary_agent: bool = False


@app.post("/api/sahaif/tarjih")
def sahaif_tarjih(req: TarjihRequest) -> dict:
    return DawrTasalsulEngine.evaluate_tarjih(
        req.alternatives,
        preponderator=req.preponderator,
        voluntary_agent=req.voluntary_agent,
    )


class OntologyStatusRequest(BaseModel):
    exists_externally: bool = True
    positive_conceptual_attribute: bool = True
    mental_only: bool = False
    intermediary_hal: bool = False


@app.post("/api/sahaif/ontology")
def sahaif_ontology(req: OntologyStatusRequest) -> dict:
    return SahaifOntologyEngine.classify_ontological_status(
        exists_externally=req.exists_externally,
        positive_conceptual_attribute=req.positive_conceptual_attribute,
        mental_only=req.mental_only,
        intermediary_hal=req.intermediary_hal,
    )


@app.get("/api/sahaif/taxonomy")
def sahaif_taxonomy() -> dict:
    items = SahaifOntologyEngine.get_sahaif_umuri_amme_taxonomy()
    return {"items": items, "count": len(items)}


class TakribAuditRequest(BaseModel):
    claimed_form: str = Field(..., pattern="^[AEIOaeio]$")
    claimed_modality: str
    derived_form: str | None = None
    derived_modality: str | None = None
    move: str = "men"
    has_sened: bool = False
    attacks_before_proof: bool = False


@app.post("/api/risaleler/takrib")
def risaleler_takrib(req: TakribAuditRequest) -> dict:
    return CurcaniMunazaraAndNisabEngine.audit_takrib_and_munazara_rules(
        req.claimed_form,
        req.claimed_modality,
        req.derived_form,
        req.derived_modality,
        move=req.move,
        has_sened=req.has_sened,
        attacks_before_proof=req.attacks_before_proof,
    )


@app.get("/api/risaleler/square")
def risaleler_square(form_a: str = Query(default="A"), form_b: str = Query(default="O")) -> dict:
    if form_a.upper() not in ("A", "E", "I", "O") or form_b.upper() not in ("A", "E", "I", "O"):
        raise HTTPException(status_code=400, detail="Forms must be A, E, I, or O")
    return CurcaniMunazaraAndNisabEngine.proposition_square_relations(form_a, form_b)


_PACKAGER = MachinePackager()


@app.get("/api/download/portable-zip")
def download_portable_zip() -> FileResponse:
    path = DEFAULT_DIST_DIR / f"Muwajjahat-Machine-v{PACKAGE_VERSION}-Portable.zip"
    if not path.exists():
        path = _PACKAGER.build_portable_zip(path)
    return FileResponse(path, media_type="application/zip", filename=path.name)


@app.get("/api/download/offline-html")
def download_offline_html() -> FileResponse:
    path = DEFAULT_DIST_DIR / f"Muwajjahat_Offline_Machine_v{PACKAGE_VERSION}.html"
    if not path.exists():
        path = _PACKAGER.build_offline_html(path)
    return FileResponse(path, media_type="text/html; charset=utf-8", filename=path.name)


@app.get("/api/download/compendium")
def download_compendium_file() -> FileResponse:
    path = DEFAULT_DIST_DIR / f"Muwajjahat_Kulliyati_v{PACKAGE_VERSION}.md"
    if not path.exists():
        path = _PACKAGER.build_compendium_file(path)
    return FileResponse(path, media_type="text/markdown; charset=utf-8", filename=path.name)


# ---------------------------------------------------------------------------
# v1.2: Vahdet-i Semâniye, Tahlîl-i Kıyâs & 3-Circle Venn SVG Diagram
# ---------------------------------------------------------------------------

_TAHLIL = TahlilEngine()


@app.post("/api/diagram/venn")
def diagram_venn(req: EvaluateRequest) -> dict:
    if req.minor_modality not in MODALITIES or req.major_modality not in MODALITIES:
        raise HTTPException(status_code=400, detail="Unknown modality id")
    fig = Figure(req.figure)
    minor, major = _build_premises(
        fig,
        Form(req.minor_form.upper()),
        req.minor_modality,
        Form(req.major_form.upper()),
        req.major_modality,
        req.subject,
        req.middle,
        req.predicate,
    )
    school = req.school or "shamsiyya_gelenbevi"
    return SyllogismDiagramEngine.generate_venn_svg(Syllogism(fig, minor, major), school=school)


class TahlilRequest(BaseModel):
    subject: str = "İnsan"
    predicate: str = "Hâdis"
    middle: str = "Mümkin"
    target_form: str = Field(..., pattern="^[AEIOaeio]$")
    target_modality: str
    school: str = "shamsiyya_gelenbevi"
    exact_modality: bool = False
    max_results: int = Field(default=12, ge=1, le=60)


@app.post("/api/tahlil/synthesize")
def tahlil_synthesize(req: TahlilRequest) -> dict:
    try:
        return _TAHLIL.synthesize_proofs(
            req.subject,
            req.predicate,
            req.middle,
            req.target_form,
            req.target_modality,
            school=req.school,
            exact_modality=req.exact_modality,
            max_results=req.max_results,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/vahdet/presets")
def vahdet_presets() -> dict:
    presets = VahdetiSemaniyeEngine.get_presets()
    return {"presets": presets, "count": len(presets)}


class VahdetAuditRequest(BaseModel):
    p1: dict
    p2: dict


@app.post("/api/vahdet/audit")
def vahdet_audit(req: VahdetAuditRequest) -> dict:
    return VahdetiSemaniyeEngine.audit_contradiction(req.p1, req.p2)


# ---------------------------------------------------------------------------
# v1.3: Figure 1 Reduction Routes, 3-School Comparison & HTML Academic Dossier
# ---------------------------------------------------------------------------


@app.post("/api/proof/reduce")
def proof_reduce(req: EvaluateRequest) -> dict:
    if req.minor_modality not in MODALITIES or req.major_modality not in MODALITIES:
        raise HTTPException(status_code=400, detail="Unknown modality id")
    fig = Figure(req.figure)
    minor, major = _build_premises(
        fig,
        Form(req.minor_form.upper()),
        req.minor_modality,
        Form(req.major_form.upper()),
        req.major_modality,
        req.subject,
        req.middle,
        req.predicate,
    )
    syl = Syllogism(fig, minor, major)
    school = req.school or "shamsiyya_gelenbevi"
    return {
        "reduction": FigureReductionEngine(school=school).reduce_to_figure1(syl),
        "school_comparison": compare_syllogism_across_schools(syl),
    }


@app.post("/api/export/dossier")
def export_dossier(req: EvaluateRequest) -> HTMLResponse:
    if req.minor_modality not in MODALITIES or req.major_modality not in MODALITIES:
        raise HTTPException(status_code=400, detail="Unknown modality id")
    fig = Figure(req.figure)
    minor, major = _build_premises(
        fig,
        Form(req.minor_form.upper()),
        req.minor_modality,
        Form(req.major_form.upper()),
        req.major_modality,
        req.subject,
        req.middle,
        req.predicate,
    )
    syl = Syllogism(fig, minor, major)
    school = req.school or "shamsiyya_gelenbevi"
    html_doc = export_syllogism_html_dossier(syl, school=school)
    return HTMLResponse(
        content=html_doc,
        headers={"Content-Disposition": 'attachment; filename="Muwajjahat_Dossier.html"'},
    )


# ---------------------------------------------------------------------------
# v1.4: Illuminated Logic Art Studio (Countermodels, Square Polygon, Proof Tree)
# ---------------------------------------------------------------------------


class CountermodelArtRequest(EvaluateRequest):
    claimed_form: str | None = None
    claimed_modality: str | None = None
    lang: str = "tr"


@app.post("/api/art/countermodel")
def art_countermodel(req: CountermodelArtRequest) -> dict:
    if req.minor_modality not in MODALITIES or req.major_modality not in MODALITIES:
        raise HTTPException(status_code=400, detail="Unknown modality id")
    if req.claimed_modality and req.claimed_modality not in MODALITIES:
        raise HTTPException(status_code=400, detail="Unknown claimed modality id")
    fig = Figure(req.figure)
    minor, major = _build_premises(
        fig,
        Form(req.minor_form.upper()),
        req.minor_modality,
        Form(req.major_form.upper()),
        req.major_modality,
        req.subject,
        req.middle,
        req.predicate,
    )
    syl = Syllogism(fig, minor, major)
    school = req.school or "shamsiyya_gelenbevi"
    return AvicennianCountermodelArtist.analyze_and_render(
        syl,
        school=school,
        claimed_form=req.claimed_form,
        claimed_modality=req.claimed_modality,
        lang=req.lang,
    )


class OppositionSquareRequest(BaseModel):
    modality: str
    subject: str = "Kâtib"
    predicate: str = "Müteharrik"
    lang: str = "tr"


@app.post("/api/art/opposition-square")
def art_opposition_square(req: OppositionSquareRequest) -> dict:
    if req.modality not in MODALITIES:
        raise HTTPException(status_code=400, detail="Unknown modality id")
    return ModalOppositionPolygonArtist.render_svg(
        req.modality,
        subject=req.subject,
        predicate=req.predicate,
        lang=req.lang,
    )


@app.post("/api/art/proof-tree")
def art_proof_tree(req: ChainProveRequest) -> dict:
    premises = [
        Proposition.make(p.subject, p.predicate, Form(p.form.upper()), p.modality)
        for p in req.premises
    ]
    target = (
        Proposition.make(req.target.subject, req.target.predicate, Form(req.target.form.upper()), req.target.modality)
        if req.target
        else None
    )
    prover = QiyasMurakkabProver(QiyasEngine(school=req.school))
    res = prover.prove(premises, target, max_depth=req.max_depth, use_aks_mustawi=req.use_aks_mustawi)
    return {
        "found": res.found,
        "node_count": len(res.mawsul_steps),
        "svg": ProofTreeArtist.render_chain_svg(res),
    }


# ---------------------------------------------------------------------------
# v1.5: Complete Hypotheticals, ML Qanun Extractor & Multi-Paragraph Treatise
# ---------------------------------------------------------------------------


class HamliyyaMuttasilaRequest(BaseModel):
    cond_ant: str = "Güneş doğmuştur"
    cond_cons: str = "Âlem Aydınlıktır"
    cond_form: str = "A"
    cond_relation: str = "luzumiyya"
    cat_subject: str = "Aydınlık"
    cat_predicate: str = "Hâdis"
    cat_form: str = "A"
    cat_modality: str = "daruriyya_mutlaqa"


@app.post("/api/shartiyyat/hamliyya-muttasila")
def sharti_hamliyya_muttasila(req: HamliyyaMuttasilaRequest) -> dict:
    if req.cat_modality not in MODALITIES:
        raise HTTPException(status_code=400, detail="Unknown modality id")
    cond = ConditionalProposition(
        req.cond_ant, req.cond_cons, Form(req.cond_form.upper()), ConditionalRelation(req.cond_relation)
    )
    cat = Proposition.make(req.cat_subject, req.cat_predicate, Form(req.cat_form.upper()), req.cat_modality)
    return _iqtirani_sharti_engine.evaluate_hamliyya_muttasila(cond, cat)


class MunfasilataynRequest(BaseModel):
    branches_1: list[str] = ["Sayı Çifttir", "Sayı Tektir"]
    type_1: str = "haqiqiyya"
    relation_1: str = "luzumiyya"
    branches_2: list[str] = ["not Sayı Tektir", "Sayı Asaldır"]
    type_2: str = "maniat_al_khuluww"
    relation_2: str = "luzumiyya"


@app.post("/api/shartiyyat/munfasilatayn")
def sharti_munfasilatayn(req: MunfasilataynRequest) -> dict:
    d1 = DisjunctiveHypothetical(
        tuple(req.branches_1), form=Form.A, disj_type=DisjunctionType(req.type_1), relation=ConditionalRelation(req.relation_1)
    )
    d2 = DisjunctiveHypothetical(
        tuple(req.branches_2), form=Form.A, disj_type=DisjunctionType(req.type_2), relation=ConditionalRelation(req.relation_2)
    )
    return _iqtirani_sharti_engine.evaluate_munfasilatayn(d1, d2)


class MixedCondDisjRequest(BaseModel):
    antecedent: str = "Bu Cisim İnsandır"
    consequent: str = "Bu Cisim Canlıdır"
    cond_relation: str = "luzumiyya"
    branches: list[str] = ["Bu Cisim Canlıdır", "Bu Cisim Taştır"]
    disj_type: str = "maniat_al_jam"
    disj_relation: str = "luzumiyya"


@app.post("/api/shartiyyat/mixed-cond-disj")
def sharti_mixed_cond_disj(req: MixedCondDisjRequest) -> dict:
    cond = ConditionalProposition(
        req.antecedent, req.consequent, form=Form.A, relation=ConditionalRelation(req.cond_relation)
    )
    disj = DisjunctiveHypothetical(
        tuple(req.branches), form=Form.A, disj_type=DisjunctionType(req.disj_type), relation=ConditionalRelation(req.disj_relation)
    )
    return _iqtirani_sharti_engine.evaluate_muttasila_plus_munfasila(cond, disj)


@app.get("/api/ml/qanuns")
def ml_qanuns(
    min_support: int = Query(default=40, ge=10, le=500),
    lang: str = Query(default="tr"),
) -> dict:
    qanuns = extract_ml_qanuns(min_support=min_support)
    ml_rep = get_ml_report()
    return {
        **qanuns,
        "feature_svg": MLAnalyticsArtist.render_feature_svg(ml_rep, lang=lang),
    }


@app.get("/api/treatise/presets")
def treatise_presets() -> dict:
    return {"presets": TREATISE_PRESETS, "count": len(TREATISE_PRESETS)}


class TreatiseAnalyzeRequest(BaseModel):
    text: str
    school: str = "shamsiyya_gelenbevi"
    lang: str = "tr"


@app.post("/api/treatise/analyze")
def treatise_analyze(req: TreatiseAnalyzeRequest) -> dict:
    try:
        return TreatiseAuditor(school=req.school).analyze(req.text, lang=req.lang)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


# ---------------------------------------------------------------------------
# v1.6: Lawāḥiq al-Qiyās (Kıyâs-ı Muzmar, Temsîl-i Usûlî & Hasriyye)
# ---------------------------------------------------------------------------


@app.get("/api/lawahiq/presets")
def lawahiq_presets() -> dict:
    return {
        "enthymeme_presets": ENTHYMEME_PRESETS,
        "tamthil_presets": TAMTHIL_PRESETS,
        "qawadih_catalog": TamthilUsuliEngine.get_qawadih_catalog(),
    }


class MudmarRequest(BaseModel):
    stated_subject: str = "Zeyd"
    stated_predicate: str = "Mütegayyir"
    stated_form: str = Field(default="A", pattern="^[AEIOaeio]$")
    stated_modality: str = "mutlaqa_amma"
    conclusion_subject: str = "Zeyd"
    conclusion_predicate: str = "Hâdis"
    conclusion_form: str = Field(default="A", pattern="^[AEIOaeio]$")
    conclusion_modality: str = "daruriyya_mutlaqa"
    school: str = "shamsiyya_gelenbevi"
    exact_modality: bool = False
    max_results: int = Field(default=12, ge=1, le=60)
    lang: str = "tr"


@app.post("/api/lawahiq/mudmar")
def lawahiq_mudmar(req: MudmarRequest) -> dict:
    if req.stated_modality not in MODALITIES or req.conclusion_modality not in MODALITIES:
        raise HTTPException(status_code=400, detail="Unknown modality id")
    stated = Proposition.make(req.stated_subject, req.stated_predicate, Form(req.stated_form.upper()), req.stated_modality)
    conc = Proposition.make(req.conclusion_subject, req.conclusion_predicate, Form(req.conclusion_form.upper()), req.conclusion_modality)
    try:
        return MudmarEnthymemeEngine().reconstruct(
            stated, conc, school=req.school, exact_modality=req.exact_modality, max_results=req.max_results, lang=req.lang
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


class TamthilRequest(BaseModel):
    asl: str = "Hamr (Üzüm Şarabı)"
    far: str = "Nebîz (Hurma/Arpa İçkisi)"
    illa: str = "Müskir (Sarhoş Edici)"
    hukm: str = "Haram"
    illa_proven_by: str = "dawaran"
    qawadih: list[str] = Field(default_factory=list)
    lang: str = "tr"


@app.post("/api/lawahiq/tamthil")
def lawahiq_tamthil(req: TamthilRequest) -> dict:
    return TamthilUsuliEngine().evaluate(
        req.asl, req.far, req.illa, req.hukm,
        illa_proven_by=req.illa_proven_by, qawadih=req.qawadih, lang=req.lang,
    )


class HasriyyaRequest(BaseModel):
    subject: str = "İnsan"
    predicate: str = "Nâtık"
    kind: str = "only_subject"
    modality: str = "daruriyya_mutlaqa"


@app.post("/api/lawahiq/hasriyya")
def lawahiq_hasriyya(req: HasriyyaRequest) -> dict:
    if req.modality not in MODALITIES:
        raise HTTPException(status_code=400, detail="Unknown modality id")
    try:
        return HasriyyaExclusiveEngine().analyze(
            req.subject, req.predicate, kind=req.kind, modality=req.modality
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


# ---------------------------------------------------------------------------
# v1.7: System Overview & Global Ctrl+K Search API
# ---------------------------------------------------------------------------


@app.get("/api/system/overview")
def system_overview() -> dict:
    from ..treatise import TREATISE_PRESETS
    from ..vahdet_and_tahlil import VAHDET_PRESETS

    return {
        "version": "1.8.0",
        "books": 6,
        "modalities": len(ALL_CORE_MODALITY_IDS),
        "verdicts_total": 14400 * 3,
        "cases": len(CLASSICAL_CASES),
        "mugalata": len(MUGALATA_CATALOG),
        "glossary": len(LOGIC_GLOSSARY),
        "zabt_trees": len(ZabtVecihleriEngine().list_trees()),
        "vahdet_presets": len(VAHDET_PRESETS),
        "treatise_presets": len(TREATISE_PRESETS),
        "enthymeme_presets": len(ENTHYMEME_PRESETS),
        "tamthil_presets": len(TAMTHIL_PRESETS),
        "umur_questions": len(UMUR_QUESTIONS),
    }


@app.get("/api/search/global")
def global_search(
    q: str = Query(default=""),
    limit: int = Query(default=15, ge=1, le=50),
) -> dict:
    norm_q = _norm_search(q.strip())
    hits: list[dict] = []

    def _matches(*fields: str) -> bool:
        if not norm_q:
            return True
        return any(norm_q in _norm_search(f or "") for f in fields)

    # 1. Classical & Modern Cases
    for c in CLASSICAL_CASES.values():
        if _matches(c.id, c.title_tr, c.title_en, c.title_ar, c.context_tr, c.subject, c.middle, c.predicate):
            hits.append({
                "kind": "case",
                "id": c.id,
                "title_tr": c.title_tr,
                "title_en": c.title_en,
                "snippet_tr": f"Şekl-{c.figure} · {c.subject} / {c.middle} / {c.predicate}",
                "tab": "critique",
            })

    # 2. Core 15 Modalities
    for mid in ALL_CORE_MODALITY_IDS:
        m = MODALITIES[mid]
        if _matches(mid, m.label.code, m.label.tr, m.label.en, m.label.ar, m.definition_tr):
            hits.append({
                "kind": "modality",
                "id": mid,
                "title_tr": f"{m.label.code} — {m.label.tr}",
                "title_en": f"{m.label.code} — {m.label.en}",
                "snippet_tr": m.definition_tr,
                "tab": "immediate",
            })

    # 3. 14 Mugalata / Fallacies
    for e in MUGALATA_CATALOG:
        if _matches(e.code, e.tr, e.en, e.ar, e.desc_tr):
            hits.append({
                "kind": "mugalata",
                "id": e.code,
                "title_tr": f"{e.tr} ({e.code})",
                "title_en": f"{e.en} ({e.code})",
                "snippet_tr": e.desc_tr,
                "tab": "classical",
            })

    # 4. 37 Glossary Terms
    for g in LOGIC_GLOSSARY:
        def_tr = g.get("definition_tr", "")
        def_en = g.get("definition_en", "")
        if _matches(g["tr"], g["en"], g["ar"], def_tr, def_en, g.get("category", "")):
            hits.append({
                "kind": "glossary",
                "id": g["tr"],
                "title_tr": f"{g['tr']} ({g['ar']})",
                "title_en": f"{g['en']} ({g['ar']})",
                "snippet_tr": def_tr,
                "tab": "classical",
            })

    # 5. 7 Zabt Vecihleri Trees
    for t in ZabtVecihleriEngine().list_trees():
        if _matches(t["id"], t["title_tr"], t["title_en"], t["title_ar"], t.get("summary_tr", "")):
            hits.append({
                "kind": "zabt",
                "id": t["id"],
                "title_tr": f"{t['title_tr']} ({t['expected_leaves']})",
                "title_en": f"{t['title_en']} ({t['expected_leaves']})",
                "snippet_tr": t.get("summary_tr", ""),
                "tab": "zabt",
            })

    # 6. The general questions of kalām (al-umūr al-ʿāmma)
    for u in UMUR_QUESTIONS:
        if _matches(u["id"], *u["title"].values(), *u["machine"]["concepts"]):
            hits.append({
                "kind": "umur",
                "id": u["id"],
                "title_tr": f"{u['title']['tr']} ({u['title']['ar']})",
                "title_en": f"{u['title']['en']} ({u['title']['ar']})",
                "snippet_tr": " / ".join(x["name"]["tr"] for x in u["positions"]),
                "tab": "umur",
            })

    return {"query": q, "total": len(hits), "results": hits[:limit]}
